# Erste Schritte

[English](GETTING-STARTED.md) · [Dokumentation](README-de.md)

## Den passenden Einstieg wählen

**Du betreibst eine Website:** Verwende ein Plugin, das deckerweb Abilities bereits einbettet. Dessen Einstellungen bestimmen die angebotenen Funktionen und den erlaubten KI-Zugriff. Dieses Repository wird nicht als eigenständiges WordPress-Plugin installiert.

**Du entwickelst ein Plugin:** Bette die Runtime ein, definiere den Host-Adapter und erhalte das bestehende Rechtemodell. Der [Integrationsvertrag](INTEGRATION-de.md) enthält die verbindlichen technischen Details.

## Für Websitebetreiber: erster Lesetest

1. Prüfe, ob dein Host-Plugin die gewünschte Funktion anbietet. Die Komponente benötigt WordPress ab 6.9 und PHP ab 8.2; der Host darf höhere Anforderungen haben.
2. Öffne dessen Einstellungen für KI-/Assistenzzugang und aktiviere ausdrücklich die gewünschte **Lesefunktion**. Der konkrete Menüpfad gehört zum Host.
3. Verbinde einen passenden WordPress-Benutzer über einen separaten Zugang wie WPVibe oder den offiziellen MCP Adapter. Der Hostschalter legt diese Verbindung nicht an.
4. Ermittle die angebotenen Abilities und lies das Eingabeschema. Rufe genau die gewünschte Host-Ability mit der kleinsten gültigen Eingabe auf.
5. Prüfe die tatsächliche Werkzeugantwort. Schalte die Hostfreigabe wieder aus und wiederhole den Aufruf: Er muss abgelehnt werden. Prüfe auf einer Testwebsite zusätzlich einen unberechtigten Benutzer.

Passende Anfrage: „Suche die Abilities dieses Plugins. Lies das Schema der gewählten Lesefunktion und führe ausschließlich diese aus. Zeige das echte Ergebnis. Verwende Dateien, SQL oder andere Werkzeuge nicht als Ersatz.“

Negativtests gehören auf eine getrennte Testwebsite. Die lesende Hostfreigabe begrenzt nicht sämtliche anderen Werkzeuge eines Connectors.

## Für Entwickler: Runtime einbetten

Kopiere diese Dateien in ein eigenes Verzeichnis, etwa `includes/deckerweb-abilities/`:

```text
bootstrap.php
compatibility.json
LICENSE.txt
runtime.php
src/                 # die sechs Runtime-Klassen
assets/confirmation.css
```

Übernimm den zusammengehörigen Satz vollständig. Dokumentation, Grafiken, Schriftquellen, Beispiele und Entwicklungswerkzeuge gehören nicht ins eingebettete Runtime-Verzeichnis. Das Manifest enthält die Dateihashes; unvollständige Kopien bleiben sicher inaktiv.

## Einen rein lesenden Host anmelden

Beginne mit [examples/read-only-host.php](../examples/read-only-host.php). Kopiere den Builder nach `includes/abilities-contract.php` und passe Namensraum, festen Optionsnamen, Berechtigung und Host-Textdomain an. Erzeuge den Übersetzer aus deinem Checkout:

```sh
python3 tools/export-host-strings.py my-plugin /pfad/zum/host/includes/abilities-language
```

Übernimm die erzeugten Einträge in die englischen und deutschen Host-Sprachkataloge. In der **Hauptdatei des Host-Plugins**, vor `plugins_loaded`:

```php
require_once __DIR__ . '/includes/deckerweb-abilities/bootstrap.php';
$builder = require __DIR__ . '/includes/abilities-contract.php';
$translate = require __DIR__ . '/includes/abilities-language/translate.php';

$accepted = deckerweb_abilities_register_v1(
    __FILE__,
    $builder( $translate ),
    __DIR__ . '/includes/deckerweb-abilities'
);
```

Die Beispiel-Freigaben stehen als Array in `my_plugin_assistance_grants`, mit einem ausdrücklichen booleschen Wert unter `['my-plugin/read-status']['read']`. Fehlende Einträge bleiben aus. Das berechtigte Einstellungsformular liefert der Host. Zugriff nicht automatisch im Konstruktor oder bei der Aktivierung einschalten. Ausschließlich feste, validierte Hostfelder speichern.

Dieses Beispiel liest eine **websitebezogene** Einstellung und erteilt keine Netzwerkverwaltung. Beim Zugriff auf einen Beitrag oder eine Navigation braucht die Ability zusätzlich die passende singuläre Objektberechtigung, etwa `edit_post` für genau diese ID.

## Vor Freischaltung prüfen

Angemeldete und anonyme Aufrufe, fehlende Freigaben, Rechteentzug, fremde Objekte, Websitewechsel und Netzwerkgrenzen prüfen. Lese-/Vorschau-Callbacks dürfen keine Fachdaten verändern. Erfolgreiche Registrierung erlaubt noch keine Ausführung. Das Schreibbeispiel illustriert einen Vertrag; es ist keine pauschal produktionsfertige Migration für beliebige Hosts.

## Vorbereitete Änderungen freigeben

Wenn der Host Schreibfunktionen anbietet, gib das gewünschte Konto und die jeweiligen Aktionen ausdrücklich frei. Agenten- und Chatmodus benötigen zusätzlich die getrennte Agentenfreigabe des Hosts; Lesefreigabe oder Anwendungspasswort allein erlauben kein Schreiben. Normale Agentenänderungen brauchen keine zusätzliche Bestätigung. Bei riskanten Chatänderungen muss der Assistent die Vorschau zeigen und vor dem Anwenden nachfragen. Der Browsermodus verwendet stattdessen den Prüflink. Neue Vorschläge laufen in allen Modi 30 Minuten ab Erstellung ab; maßgeblich ist das gespeicherte expires. Siehe [Agentenänderungen](AGENT-WRITES-de.md) und [Hostabnahme](HOST-ACCEPTANCE-de.md).
