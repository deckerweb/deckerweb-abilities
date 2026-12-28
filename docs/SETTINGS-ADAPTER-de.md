# Bestehende Website-Einstellungen

[English](SETTINGS-ADAPTER.md) · [Dokumentation](README-de.md)

Die optionale [Site-Option-Factory](../integration/site-option.php) erzeugt Definitionen für Lesen, reine Vorschau und bestätigte Änderungen einer **festen, bestehenden, websitebezogenen Option mit assoziativem Array**. Sie verwendet das unveränderte Runtimeprotokoll. Die Factory nur zusammen mit der Runtime in den Host übernehmen, wenn dieses Speichermodell passt.

Die feste Konfiguration kommt aus dem PHP-Code des Hosts, niemals aus Werkzeugeingaben:

| Konfiguration | Aufgabe des Hosts |
| --- | --- |
| `option` | Fester eigener Optionsname, nicht durch Benutzer auswählbar |
| `ability` | Basisname `host/change-settings`; erzeugt Vorschlag, `-apply`, `-result` sowie `-read` und `-preview` |
| `contract_version` | Fachrevision; bei anderen Prüfungen, Zielen, Schemata oder Wirkungen ändern |
| `label`, `description` | Vom Host bei der Registrierung übersetzte Texte |
| `input_schema`, `output_schema` | Objekt-Feldlisten mit Pflichtfeldern und `additionalProperties=false` |
| `select($state)` | Nur öffentliche Schemafelder ausgeben, keine Geheimnisse oder `_ddwa_receipt` |
| `validate($input, $before)` | Reine Fachvalidierung/Normierung; unzulässige Änderung durch Exception ablehnen |
| `merge($before, $payload)` | Neuen vollständigen Zustand rein berechnen; andere Felder erhalten |
| `view($before_public, $after_public)` | Übersetzter Titel, Vorher-/Nachher-Zeilen, Auswirkungen und Hinweise im Standardformat |
| `authorize($context)` | Frisches konkretes Einstellungsrecht; ausschließlich `true` erlaubt den Zugriff |

Factory im bestehenden verzögerten Hostcallback `definitions` aufrufen und mit weiteren Definitionen verbinden. Pflichtcallbacks `enabled`, `authorize`, `authorize_target`, `translate` sowie optionale Diagnose/Wartung bleiben beim Host. Lesen, Vorschau, Vorschlag, Bestätigung, Anwenden und Ergebnisabgleich getrennt freigeben; fehlende Freigaben bleiben aus. `authorize_target` prüft tatsächliche Website und festes Ziel. Websiteverwaltung erteilt keine Netzwerkrechte.

```php
$factory = require __DIR__ . '/abilities-integration/site-option.php';
// $config ist die oben beschriebene feste Konfiguration des Hosts.
$definitions = $factory( $config );
```

Lesen gibt ausgewählte öffentliche Werte aus. Die Vorschau berechnet Werte, ohne einen Vorschlag zu speichern. Eine Änderungsanfrage erzeugt den üblichen Zehn-Minuten-Vorschlag mit menschlichem Prüfzugang. Erst separates bestätigtes Anwenden speichert Werte. Der bedingte Schreibzugriff vergleicht die vollständige rohe Optionsrevision und speichert `_ddwa_receipt` mit exakter Vorschlags-ID und öffentlichem Ergebnis **in derselben Zeile**. Veraltete Änderungen können auch parallele Änderungen versteckter Felder nicht überschreiben. Wiederholtes Anwenden mit gleicher Anfragekennung gibt das gespeicherte Ergebnis zurück.

Der Ergebnisabgleich verwendet diesen exakten Beleg. Fehlt er oder wurde er ersetzt, bleibt das Ergebnis `indeterminate`, selbst wenn die Einstellung zufällig schon dem Vorschlag entspricht. Es wird niemals erneut geschrieben. Normale Hostspeicherungen müssen den Beleg für die nötige Aufbewahrungszeit erhalten; andernfalls eigenen dauerhaften Belegspeicher und passende Transaktion verwenden. Ein späterer Vorschlag kann den Beleg ersetzen; ein älteres noch nicht aufgeklärtes Ergebnis kann dann unklar bleiben. Das ist sichere Ungewissheit, keine garantierte dauerhafte Rekonstruktion jeder Änderung.

**Speichergrenzen beachten:** Die Factory initialisiert keine Optionen, führt keine `update_option`-Filter/-Hooks aus und unterstützt weder Netzwerkoptionen noch gemeinsame Transaktionen für Beiträge, Dateien, externe APIs oder mehrere Zeilen. Bei solchen Wirkungen den bestehenden eigenen Vertrag mit `plan`/`revision`/`commit`/`recover` und passender Transaktion oder idempotentem Fachdienst verwenden. Vor der Adapterwahl vorhandene Speicherhooks und Cacheinvalidierung des Hosts prüfen; normale Optionscaches invalidiert die Runtime nach CAS.

Nur tatsächlich über diesen Weg änderbare Einstellungen in das Schema aufnehmen. Passwörter, Tokens, Zugangsfreigaben, gefährliche Wartung und Installationsaktionen benötigen eine eigene ausdrückliche Fachgestaltung. Eine allgemeine Ability zum beliebigen Optionsschreiben ist nicht erforderlich.

Vor Schreibfreigabe den [Leitfaden zur Hostabnahme](HOST-ACCEPTANCE-de.md) verwenden.

Die feste Konfiguration `confirmation` wählt `agent`, `chat` oder `browser` (Standard). Agenten- und Chatmodus benötigen zusätzlich exakt true vom Hostcallback `authorize_agent(name, context)`. Normale Agentenvorschläge liefern keinen Prüflink, Chatvorschläge liefern confirm_token. Alle Modi verwenden dieselbe feste Frist von 30 Minuten. Siehe [Agentenänderungen](AGENT-WRITES-de.md).
