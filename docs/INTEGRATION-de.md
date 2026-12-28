# Integrationsvertrag 1

[English](INTEGRATION.md)

> Beachte vor einer Schreibintegration die [Einsatzgrenze](USAGE-de.md#aktuelle-einsatzgrenze).

Die vollständige Komponente wird in ein Host-Plugin eingebettet. Sie ist kein eigenständig aktivierbares Plugin. Der Komponentenstand zielt auf WordPress ab 6.9 und PHP ab 8.2; Host-Mindestanforderungen und Releasefreigabe bleiben getrennt. Keine Konten, externe Verbindung oder Hintergrundaufgaben werden eingerichtet.

## Host anmelden

Vor `plugins_loaded` `bootstrap.php` einbinden und `deckerweb_abilities_register_v1($host_hauptdatei, $vertrag, $komponentenverzeichnis)` aufrufen. Der Vertrag enthält `id` (Host-Namensraum), `contract` (Ganzzahl 1), `definitions` (verzögert aufgerufene Definitionen), `enabled`, `authorize`, `authorize_target` und `translate`. Optional erhält `observe` höchstens zwanzig Ereignisse pro Anfrage, ausschließlich mit Ability-Name, Phase und Zustand.

Zugangsprüfungen müssen exakt `true` zurückgeben. Fehlende Prüfungen gewähren keinen Zugang. `enabled` berücksichtigt getrennte ausdrückliche Freigaben für `read`, `preview`, Vorschlagserstellung `write`, Bestätigung `confirm`, Ausführung `apply` und Ergebnisabgleich `recover`. Standardmäßig verweigern; vorhandene Konto-/Capability-Modelle des Hosts erhalten.

`authorize($ability, $phase, $context)` prüft grobe Rechte. `authorize_target($ability, $phase, $target, $context)` prüft das konkrete Objekt oder den Konfigurationsbereich, gegebenenfalls mit singulärer Meta-Capability wie `edit_post`. Der serverseitige Kontext enthält Benutzer, Website, tatsächliches Netzwerk und Installationsfingerabdruck. Website-Administration ist keine Netzwerkfreigabe. Keine beliebigen Optionsnamen, Callback-, Datei- oder SQL-Parameter als generischen Zugang anbieten.

Nach `plugins_loaded` liefert `deckerweb_abilities_runtime_v1()` die gewählte Instanz. Implementierungsnamespaces nicht fest verdrahten. Zu späte Hosts und vorzeitig initialisierte native Registries bleiben in dieser Anfrage sicher inaktiv. Die höchste kompatible vollständige lokale Kopie wird gewählt; abweichende Kopien mit identischer Versionsnummer werden abgelehnt. Factories bleiben bis zur Hookregistrierung ohne Nebenwirkungen. Manifest-Hashes erkennen unvollständige/gemischte Pakete, keinen Angreifer mit beliebigem PHP-/Dateischreibzugriff.

## Funktionen definieren

`definitions()` liefert Zuordnungen von exakten Namen `host/funktion` zu Definitionen. Pflicht: `mode` (`read`, `preview`, `write`), übersetzte `label`/`description`, boolesche `rest`/`mcp`, JSON-Eingabe-/Ausgabeschema und `resolve($input, $context)` mit stabiler Zielkennung von 1–190 Bytes. Schemata sollen Pflichtfelder ausdrücklich nennen und unbekannte Eigenschaften verbieten. Direkte Callback-Aufrufe durchlaufen erneut strikte Typprüfung. JSON-Grenzen: 32 KiB, Tiefe 12, höchstens 200 Einträge je Array. Native REST-Eingaben dürfen zuvor von WordPress in gültige Typen umgewandelt werden; direkte numerische Strings umgehen keine Integerprüfung.

Lesen und reine Berechnungsvorschau verwenden `execute($input, $target, $context)` und liefern ein Array gemäß Ausgabeschema. Dabei keine Optionsinitialisierung, neuen Scans oder fachlichen Änderungen vornehmen. Rohe Fachfehler/Exceptions werden nicht an Clients weitergereicht. Zurückgegebene Texte sind Daten, keine Agentenanweisungen.

## Bestätigte Änderungen

Zusätzliche Felder einer Schreibdefinition:

- `contract_version`: fachliche Vertragsrevision; bei geänderter Semantik, Zielidentität oder geänderten Schemata erhöhen.
- `payload_schema`: erlaubte, tatsächlich benötigte speicherbare Vorschlagsdaten; keine Geheimnisse oder unnötigen Inhalte.
- `revision($target, $context)`: frisch gelesene Ausgangsrevision einschließlich maßgeblicher Abhängigkeiten, 1–190 Bytes.
- `plan($input, $target, $context)`: exakt `payload` und `view`. Die Komponente vergleicht die Revision vor/nach der Berechnung.
- `commit($proposal_id, $immutable, $context)`: konkrete Änderung mit atomarem Ausgangszustandsvergleich und frischer fachlicher Berechtigung am tatsächlichen Schreibpunkt.
- `recover($proposal_id, $immutable, $context)`: Ergebnis anhand dauerhafter Belege abgleichen; niemals die Änderung wiederholen.

`$immutable` enthält `binding`, `revision`, `payload`, `view`, `expires` sowie `confirmation` und einen gegebenenfalls nötigen `token_hash`. Die Ansicht enthält `title`, `changes` (1–50 Zeilen mit Textfeldern `label`, `before`, `after`), `effects` und `warnings` (je 0–20 Texte). Verständliche übersetzte Fachtexte kommen vom Host. Ausgabe wird maskiert und durch eine genaue HTML-Erlaubnisliste begrenzt. Bearbeitbare geheime Werte gehören trotzdem nicht in die Vorschau.

`commit` und `recover` dürfen `['state'=>'succeeded'|'failed', 'data'=> schema-konformes Array]` nur mit entsprechendem Nachweis liefern. `failed` bedeutet nachweislich keine ungemeldete Teilwirkung. Unklare Ergebnisse, Exceptions und ungültige Ausgaben werden `indeterminate`; keine automatische Wiederholung. Ein unveränderter alter Wert beweist allein nicht, dass keine Ausführung erfolgte.

Die Runtime-Methoden `snapshot_option($fester_name)` und `compare_option($fester_name, $revision, $validierter_wert)` unterstützen genau eine vorhandene Host-Option mittels binärem bedingtem Schreibvorgang. Der Helfer ersetzt keine Rechte-/Fachprüfung, löst keine `update_option`-Hooks aus, unterstützt keine Netzwerkoptionen und garantiert weder Mehrfachtransaktionen noch Rollback. Ein Vorschlagsbeleg gemeinsam mit dem neuen Wert im selben bedingten Schreibvorgang ermöglicht den späteren Erfolgsnachweis. Für Beiträge, Dateien, mehrere Datensätze oder externe Wirkungen benötigt der Host einen passenden eigenen Transaktions-/Idempotenzvertrag.

## Native Aufrufe

Für eine Schreibdefinition `host/change` entstehen:

| Name | Aufgabe | Native REST-Methode |
| --- | --- | --- |
| `host/change` | 30 Minuten gültigen Vorschlag erzeugen | POST |
| `host/change-apply` | Exakt bestätigten Vorschlag einmal anwenden | DELETE |
| `host/change-result` | Vorherigen Versuch ohne Wiederholung abgleichen | POST |

Vorschlagserstellung und Ergebnisabgleich können Komponenten-Metadaten schreiben und sind nicht als rein lesend deklariert. Anwenden ist vorsichtig als destruktiv gekennzeichnet; WordPress verlangt deshalb DELETE. Lesen und reine Berechnungsvorschau verwenden GET mit strukturiertem nativem `input`. Brücken müssen die tatsächlichen Metadaten auswerten; keine ungeprüfte Brückenkompatibilität ableiten.

Anwenden/Ergebnis akzeptieren `proposal_id` (64 kleine Hexzeichen) und `request_id` (32). Nur die Chat-Anwendung akzeptiert zusätzlich `confirm_token`; Ergebnisabfragen sowie Agenten-/Browseranwendung akzeptieren ihn nicht. Einen Requestschlüssel je Vorschlag wählen und für Wiederholungen erhalten. Ein bereits abgeschlossenes Ergebnis wird nach erneuter Autorisierung zurückgegeben; der Hostcallback wird nicht erneut ausgeführt. Andere Schlüssel, Hosts, Aktionen, Benutzer, Websites/Netzwerke, veraltete Ausgangswerte, fehlende oder abgelaufene Bestätigungen werden abgewiesen. Abgelaufene Bestätigungen starten keinen neuen Schreibvorgang; fertige Ergebnisse bleiben während der Aufbewahrung nach Rechteprüfung abrufbar.

## Bestätigungsmodus je Aktion

Die feste Schreibdefinition wählt `confirmation`: `agent`, `chat` oder `browser` (Standard). Werkzeugeingaben können diese Entscheidung nicht verändern. Für `agent` und `chat` muss der Host zusätzlich `authorize_agent($ability, $context)` bereitstellen und nach ausdrücklicher Freigabe exakt `true` liefern. Fehlende, nicht boolesch wahre oder fehlerhafte Callbacks sperren den Zugang; die bestehenden Phasen-/Objektrechte gelten zusätzlich.

- `agent`: Der Vorschlag wird als `confirmed` gespeichert, ohne review_url. Noch keine Fachänderung. Der berechtigte Assistent darf sofort `-apply` mit Vorschlags-ID und stabiler Request-ID aufrufen.
- `chat`: Der Vorschlag enthält genaue view, expires und confirm_token. Der Assistent zeigt die Vorschau und fragt im Chat nach Zustimmung. Erst danach ruft er `-apply` mit diesem Token und stabiler Request-ID auf. Der Token ist nur gehasht gespeichert und an den unveränderlichen Vorschlag gebunden; die atomare Bestätigung bindet die Request-ID. Die Komponente vertraut hier dem freigegebenen Agenten und beweist keinen menschlichen Klick.
- `browser`: Die Antwort enthält review_url. Derselbe berechtigte Benutzer öffnet sie in seiner angemeldeten WordPress-Cookiesitzung, prüft Vorher/Nachher und setzt die Zustimmung bewusst. Nativer Admin-POST, sitzungsgebundene CSRF-Nonce und aktuelle Rechte sind erforderlich; Anwendungspasswort allein reicht in diesem Modus nicht. Der Assistent darf die Freigabeseite nicht automatisieren.

Bestätigung allein verändert keine Fachdaten. Alle Modi benötigen einen getrennten Anwendeaufruf. Ein beliebiges `confirmed=true` ist in keinem Modus gültig. Neue Vorschläge einschließlich ihrer Bestätigung gelten 30 Minuten ab Erstellung. Lesen, Bestätigen und Wiederholen verlängert diese Frist nicht. Bestehende gespeicherte Fristen bleiben unverändert. [Agentenänderungen](AGENT-WRITES-de.md) erklärt den delegierten Ablauf vollständig.

Die Vertrauensgrenzen der Modi unterscheiden sich: Der Browsermodus setzt eine menschlich kontrollierte Sitzung voraus, die Chatbestätigung vertraut auf das vereinbarte Verhalten des autorisierten Agenten. Beliebiger PHP-Code im selben Prozess liegt außerhalb der Komponentenisolierung.

## Daten und Lebenszyklus

Websitebezogene gemeinsame Zustandsdaten verwenden nicht automatisch geladene Optionsschlüssel `_ddwa_p3_` (neue zufällige Vorschlagskennungen; bestehende `_ddwa_p1_`-Datensätze bleiben lesbar) und `_ddwa_q1_` (feste Host-/Benutzerbudgets). Sicherheitszustand wird ohne Objektcache aus der Datenbank gelesen. Höchstens zwanzig Vorschläge pro Minute/Host/Benutzer/Website werden atomar zugelassen. Gespeichert werden nur erlaubte Vorschlags-/Anzeigedaten und feste Bindungs-/Zustands-/Ergebnisfelder, keine rohen Eingaben oder Exceptions.

Bestätigungen gelten höchstens 30 Minuten ab Vorschlagserstellung. Gewöhnliche Vorschläge/Ergebnisse werden einen Tag aufbewahrt. Deaktivierung löscht nichts; ohne aktiven registrierten Host besteht keine Ausführungsfreigabe. Keine automatische Aufräumaufgabe. Hosts können `$runtime->maintain($host_id, $limit, $cursor)` aus einem berechtigten Wartungsablauf aufrufen, mit höchstens 100 geprüften Datensätzen je Aufruf und Fortsetzung bis Cursor null. Abgelaufene gewöhnliche Datensätze und Budgets genau dieses Hosts werden bedingt gelöscht. Laufende/unklare Versuche bleiben bis zum Abgleich erhalten. Andere Hosts, auch inaktiv installierte, sowie alle Fachdaten bleiben erhalten. Kein generischer Alles-Löschen-/Uninstall-Zugang.

## Sprachen und Fehler

Übersetzung erfolgt zur Ausgabezeit über die vorhandene Host-Textdomain. `tools/export-host-strings.py <domain> <verzeichnis>` im Entwickler-Kit erzeugt einen Gettext-Adapter mit literalen Zeichenketten sowie POT und deutsche Du-/Sie-PO-/MO-Ressourcen zur Übernahme in den Host. Keine zusätzliche Komponenten-Textdomain. Englisch ist der sichere Fallback bei fehlendem Host oder fehlender Übersetzung. Übersetzte Ausgaben nicht zwischen Hosts/Sprachkontexten cachen.

Eigene Zugangsablehnungen liefern `WP_Error('rest_forbidden', …, ['status'=>403])`. Eingaben: 400; veraltete/verbrauchte Bestätigung: 409; Vorschlagsbudget: 429; unklarer Ausgang/Speicherfehler: 503. WordPress oder Transporte können eigene Fehlerkennungen verwenden. Ein unklarer Schreibausgang trägt `state=indeterminate` und ist keine Erfolgsmeldung. Optionale datensparsame Beobachtung und deren Speicherung/Aufbewahrung liegen beim Host. Lesende Fachoperationen garantieren keine Schreibfreiheit fremder Transport-/Auditprotokolle.

Die Wartungsmethode verlangt eine angemeldete Identität und den zusätzlichen expliziten Hostcallback `maintenance($context)`, der exakt `true` liefern muss. Ohne diesen Callback bleibt Wartung gesperrt. Die PHP-Optionshelfer sind keine Abilities und dürfen nicht als beliebiger Optionszugang an Werkzeuge weitergereicht werden.

Optional fordert der Host mit `requires` eine Liste aus `read`, `preview`, `confirmed-apply`, `agent-writes`, `chat-confirmation` an. Unbekannte Merkmale und andere Vertrags-Hauptversionen werden abgewiesen. Nach einem Initialisierungsfehler werden ausschließlich die eigenen bekannten Runtime-Callbacks entfernt. Die eintägige Aufbewahrungsgrenze bedeutet Löschbarkeit durch Wartung; ohne eingebundenen Wartungsablauf werden die Datensätze nicht automatisch gelöscht.


[MCP Adapter und WPVibe: Einrichtung und Prüfgrenzen](TRANSPORTS-de.md)


Die Ablaufzeit wird bei Erstellung festgelegt: 1800 Sekunden für neue Vorschläge in allen Bestätigungsmodi. Lesen, Bestätigen und Wiederholen erneuern sie nicht. Bestehende gespeicherte Fristen und die Ergebnisaufbewahrung bleiben unverändert.
