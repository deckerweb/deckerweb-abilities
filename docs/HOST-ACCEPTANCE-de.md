# Hostintegration und Abnahme

[English](HOST-ACCEPTANCE.md) · [Dokumentation](README-de.md)

Die Komponente liefert Registrierung, strikte Schemata, wiederholte Rechteprüfung, reine Vorschauen, gebundene Vorschläge, hostgesteuerte Agenten-/Chat-/Browserfreigabe, einmaliges Anwenden, Ergebnisabgleich und begrenzte Wartung. Der Host liefert die tatsächlich unterstützten Fachaktionen. Das Einbetten macht nicht automatisch jeden Adminscreen oder jede WordPress-Funktion aufrufbar.

## Funktionen vor dem Einbau erfassen

Je Hostfunktion nativen Namen, Zweck, Modus Lesen/Vorschau/Schreiben, exakte Feldliste, Ziel, erforderliche Rechte, Website-/Netzwerkbereich und Nebenwirkungen dokumentieren. Vorhandene Einstellungen, Inhaltsaktionen und relevante Lebenszyklusaktionen einbeziehen; begründete Ausschlüsse ausdrücklich festhalten. Diese Übersicht gehört zu den internen Hostunterlagen, nicht in öffentliche Pakete. Beliebige SQL-, Datei- oder PHP-Zugriffe ersetzen keine vollständige Fachintegration.

Status und Erklärungen erhalten eigene lesende Abilities. Eine reine Vorschau berechnet die erwartete Wirkung ohne Fachänderung. Eine schreibende Ability erzeugt einen Vorschlag; die Runtime ergänzt Anwendung und Ergebnisabfrage. Bei mehreren Objekten bestimmt der Host, ob die Aktion atomar ist oder getrennt bestätigte Operationen anbietet. Keine ungeprüfte Rückroll- oder Ganz-oder-gar-nicht-Garantie für mehrstufige Dienste.

## Speicheradapter wählen

| Fachänderung | Integration |
| --- | --- |
| Eine bestehende Website-Option ohne nötige Speicherhooks | Optionale feste [Einstellungsfactory](SETTINGS-ADAPTER-de.md) |
| Netzwerkeinstellungen | Eigener Vertrag mit Netzwerkrecht und passender Transaktion/Revision |
| Beiträge, Taxonomien oder mehrere Datenbankzeilen | Bestehender Fachdienst mit geeigneter Transaktion/Sperre und dauerhaftem Ergebnisbeleg |
| Dateien oder externe Dienste | Fachliche Idempotenzkennung und verlässlicher Ergebnisabgleich; unklare Wirkung nicht wiederholen |
| Plugininstallation, Zugangsfreigaben oder Zugangsdaten | Gesonderte eng begrenzte Fachgestaltung und ausdrückliche Abnahme |

## Vollständigen Ablauf integrieren

1. Host vor `plugins_loaded` mit benötigten Merkmalen und Übersetzer registrieren. Die normale Pluginfunktion bleibt ohne native Abilities oder Connector erhalten.
2. Opt-in und getrennte Phasenfreigaben vorsehen. Der Server prüft grobe Capability und konkretes Objekt/Website/Netzwerk vor dem Fachcallback sowie erneut bei der tatsächlichen Änderung. Bestehende Rechte bleiben maßgeblich.
3. Eingaben validieren, nur erlaubte nicht geheime Nutzdaten speichern und exakte alte/neue Werte, Auswirkungen und Hinweise anzeigen. Die Revision umfasst alle entscheidenden Abhängigkeiten.
4. `confirmation` je Aktion festlegen. Bei `agent` darf der freigegebene Assistent ohne weitere Rückfrage fortfahren. Bei `chat` die genaue Vorschau zeigen und im Chat nachfragen, danach den gebundenen confirm_token verwenden. Beide benötigen exakt true von `authorize_agent`. Bei `browser` review_url zurückgeben und Cookiesitzung desselben Kontos sowie CSRF-geschützte Prüfung verlangen. Ein Werkzeugboolean ist keine Bestätigung. In allen Modi bleibt die feste Frist von 30 Minuten ab Erstellung bestehen.
5. Dieselbe `request_id` für Anwendung und Wiederholungen verwenden. Fachänderung und dauerhaften Beleg gemeinsam bedingt speichern. Unklare Ausgänge ohne erneute Änderung abgleichen.
6. Begrenzte Hostwartung mit eigener ausdrücklicher Berechtigungsprüfung integrieren. Ungeklärte Vorgänge erhalten. Deaktivierung/Deinstallation und Belegaufbewahrung dokumentieren; gemeinsam benötigte Daten anderer Hosts erhalten.
7. Englische, deutsche Du- und Sie-Texte in die Hostdomain übernehmen. Diagnose und optionale Aktivitätsspeicherung datensparsam halten.

## Lokale Registrierungsprüfung

Optionalen Hostcallback `diagnostics` für berechtigte Administratoren vorsehen und aufrufen:

```sh
wp --user=<berechtigte-id> eval-file /pfad/zur/komponente/tools/check-host.php <host-id>
```

Geprüft werden eigene lokale Registrierung, tatsächliche Sichtbarkeit und grobe Phasenfreigaben. Das Werkzeug führt keine Fachfunktionen aus, bestätigt keine Vorschläge, prüft keine konkreten Zielrechte, verbindet keine Konten und beweist keine Cloudverbindung. Leere/konkurrierende Registrierungen und unberechtigter Diagnosezugriff schlagen fehl. Standardmäßig ausgeschaltete Freigaben können korrekt sein; sie werden angezeigt und nicht automatisch aktiviert.

## Abnahmefälle je Operation

| Bereich | Erforderlicher Nachweis |
| --- | --- |
| Registrierung | Exakte Namen/Schemata, REST-/MCP-Sichtbarkeit; fehlende API/Connector; Namenskonflikte und mehrere Komponentenstände |
| Zugang | Anonym/ohne Freigabe abweisen; eigenes/fremdes Objekt; Rechte-/Freigabeentzug; getrennte Websites/Netzwerke; direkter Wrapperaufruf |
| Vorschau | Richtige Werte und Auswirkungen; keine Fach-/Vorschlagsschreibzugriffe; keine geheimen Felder |
| Vorschlag | Keine Fachänderung; unveränderliche richtige Bindung; veralteter Zustand/Ablauf; Mengen-/Ratenlimit; unbekannte Felder ablehnen |
| Bestätigung | Je gewähltem Modus: ausdrückliche Agentenfreigabe; Chattoken an genaue Vorschau und Konto gebunden, fehlende/falsche/abgelaufene Tokens abweisen; Browsercookiesitzung und CSRF, bewusste Zustimmung und Abbruch. Keine Herabstufung durch Werkzeugeingaben |
| Anwenden | Nur exakt bestätigter Vorschlag; bedingter Zustandsvergleich; frische Rechte; höchstens eine Mutation bei Konkurrenz; gleiche Anfragekennung liefert altes Ergebnis |
| Fehler | Prozessabbruch vor/nach Fachwirkung; dauerhafter Beleg oder ausdrückliche Ungewissheit; kein automatischer Wiederholungsversuch; keine Rohfehler/Geheimnisse |
| Lebenszyklus | Begrenzte Bereinigung, ungeklärte Vorgänge erhalten, fremde Hosts unberührt; Deaktivierung/Deinstallation und Sprachwechsel |
| Transport | Native Route und echte MCP-/WPVibe-Aufrufe einschließlich Vorschlag→Anwendung→Ergebnis im gewählten Agenten-/Chat-/Browsermodus und transportübergreifender Wiederholung |
| Paket | Exaktes finales Host-ZIP, nötige Assets/Kataloge und Komponentenhashes; PCP und manuelle Sicherheits-/Performanceprüfung |

Beim Connectortest exaktes Abilityschema verwenden und echte Antwort auswerten. Allgemeine Werkzeuge dürfen eine fehlende Fachability nicht ersetzen. Ein Connector kann mehr Werkzeuge als die Hostfreigabe anbieten. Den gewählten Modus im konkreten Client prüfen, einschließlich Vorschau und Chatzustimmung beziehungsweise review_url beim Browsermodus; denselben Vorschlag/Request erhalten. Bei 601/1799 Sekunden prüfen, ab 1800 Sekunden abweisen und ursprüngliche Fristen alter Vorschläge erhalten.

Komponenten-/Core-/PHP-/Connectorversionen, tatsächliche Umgebungen und Fachprüflücken festhalten. Gemeinsame Komponententests ersetzen keine Abnahme des Hostschreibpfads, Cacheverhaltens oder externer Wirkungen. Eine spätere Corebereitstellung von MCP kann nach tatsächlicher Verfügbarkeit den Transportinstallationsschritt ersetzen; Hostdefinitionen, Rechte und Authentifizierung bleiben erforderlich.
