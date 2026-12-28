# deckerweb Abilities

[English](README.md)

![deckerweb Abilities](assets-github/banner-de.png)

## Kurzvorstellung

Gemeinsame WordPress-Abilities für ausdrücklich freigegebene Pluginfunktionen.

deckerweb Abilities verbindet klar definierte Pluginfunktionen mit der nativen WordPress Abilities API. Das Host-Plugin bestimmt, was gelesen oder verändert werden darf; die Komponente übernimmt gemeinsame Registrierung, wiederholte Rechteprüfung und den Ablauf bestätigter Änderungsvorschläge.

Die Komponente wird in ein Host-Plugin eingebettet. Sie ist kein eigenständig aktivierbares Plugin, kein KI-Provider und kein zusätzlicher MCP-Server.

Quellversion **0.3.0** · WordPress **6.9+** · PHP **8.2+** · [GPL v2 oder höher](LICENSE.txt).

**Einsatzstand:** Die produktive Abnahme gilt für den ausdrücklich freigegebenen rein lesenden Hostvertrag. Vorschau und bestätigte Änderungen sind implementiert und dokumentiert; ihre Verwendung benötigt die Abnahme der jeweiligen Fachoperation im Host. [Download 0.2.0](https://github.com/deckerweb/deckerweb-abilities/releases/tag/v0.2.0).

[Wiki](https://github.com/deckerweb/deckerweb-abilities/wiki) · [Repository](https://github.com/deckerweb/deckerweb-abilities) · [Dokumentation](docs/README-de.md)

[Auf einen Blick](#auf-einen-blick) · [Einstieg](#einstieg) · [Dokumentation](#dokumentation) · [FAQ](#faq) · [Änderungen](#änderungen) · [Hilfe](#hilfe-und-sicherheit)

## Auf einen Blick

- Native Abilities mit getrennten REST-/MCP-Sichtbarkeitswerten.
- Explizite Funktionsfreigaben und erneute Benutzer-, Objekt- und Kontextprüfung.
- Reine Vorschau und getrennte, ablaufende Änderungsvorschläge.
- Hostgesteuerte Agenten-, Chat- oder Browserfreigabe, bedingtes Anwenden und Ergebnisabgleich.
- Gemeinsame Runtime für mehrere Hosts mit kontrollierter Versionsauswahl.
- Englische Quelle und deutsche Du-/Sie-Übersetzungen über die Host-Textdomain.

## Einstieg

Websitebetreiber: KI-/Assistenzfreigabe im Host prüfen und nur die benötigte Lesefunktion einschalten. Entwickler: vollständige Runtime einbetten, Host vor `plugins_loaded` anmelden und Rechte am konkreten Ziel prüfen. Die [Erste-Schritte-Anleitung](docs/GETTING-STARTED-de.md) führt beide Wege getrennt aus.

## Dokumentation

- [Erste Schritte](docs/GETTING-STARTED-de.md)
- [Lesen, Vorschau und bestätigte Änderungen](docs/USAGE-de.md)
- [Agentenänderungen und Chatbestätigung](docs/AGENT-WRITES-de.md)
- [Fragen nach Themen](docs/FAQ-de.md)
- [Integrationsvertrag](docs/INTEGRATION-de.md)
- [Bestehende Website-Einstellungen](docs/SETTINGS-ADAPTER-de.md)
- [Hostintegration und Abnahme](docs/HOST-ACCEPTANCE-de.md)
- [Website-Zustand und Hostübersetzungen](docs/SITE-HEALTH-de.md)
- [Verbindungen und Diagnose](docs/TRANSPORTS-de.md)
- [Probleme lösen](docs/TROUBLESHOOTING-de.md)
- [Änderungen](docs/CHANGELOG-de.md)

## Funktionen im Überblick

**Klare Fachschnittstelle.** Erlaubte Eingaben und Ausgaben stehen im jeweiligen Schema; keine beliebigen Datei-, SQL- oder PHP-Werkzeuge.

**Kontrollierter Zugang.** Der Host prüft Konto und Zielobjekt. Metadaten machen eine Funktion sichtbar, erteilen aber keine Berechtigung.

**Nachvollziehbare Änderungen.** Normale delegierte Änderungen erfolgen ohne zusätzliche Bestätigung; riskante Änderungen nach Vorschau und Chatbestätigung. Der Browsermodus bleibt verfügbar. Unklare Ausgänge werden nicht automatisch wiederholt.

## FAQ

### Wie installiere ich das?

Verwende ein unterstützendes Host-Plugin. Dieses Repository wird nicht als eigenständiges Plugin hochgeladen. Entwickler beginnen mit dem [Leseadapter](examples/read-only-host.php).

### Brauche ich WPVibe oder MCP Adapter?

Die Komponente legt native Abilities an. WPVibe und der offizielle MCP Adapter sind separate Zugänge; keiner wird automatisch installiert oder verbunden.

### Erlaubt ein Leseschalter auch Schreiben?

Nein. Nur die vom Host angebotenen und ausdrücklich freigegebenen Funktionen sind zugänglich. Sichtbarkeit allein erlaubt keine Ausführung.

### Ist eine Bestätigung schon die Änderung?

Nein. Sie gilt nur für den konkreten Vorschlag; ein getrennter Aufruf wendet ihn nach erneuter Prüfung an. Eine pauschale Rücknahme ist nicht garantiert.

### Wo finde ich Beispiele und Hilfe?

Unter [Erste Schritte](docs/GETTING-STARTED-de.md), im [Integrationsvertrag](docs/INTEGRATION-de.md) und in [Fragen nach Themen](docs/FAQ-de.md).

## Änderungen

### 0.3.0

**Neu:** Delegierte Agentenänderungen und an Vorschläge gebundene Chatbestätigung für riskante Aktionen.

**Verbessert:** Getrennte Vorschlagsspeicherung schützt das Verhalten bei Rollbacks und erhält bestehende Browserabläufe.

**Verbessert:** Vorbereitete Änderungen und Bestätigungen gelten 30 Minuten ab Erstellung, ohne bestehende Ablaufzeiten zu verlängern.

### 0.2.0

**Neu:** Gemeinsamer Bericht zum Website-Zustand mit berechtigungsabhängigen Hostdetails und kopierbarer lokaler Diagnose.

**Neu:** Feste Website-Einstellungsintegration für Lesen, reine Vorschau und bestätigte Änderungen.

**Verbessert:** Der Hostübersetzungsexport enthält deutsche PHP-Kataloge und gemeinsame Diagnosebeschriftungen.

**Verbessert:** Native Leseanfragen ohne Eingabefelder erhalten den passenden Standardwert für ein leeres Objekt.

### 0.1.0

**Neu:** Gemeinsame native Ability-Registrierung und Autorisierung für Lesen, reine Vorschauen und getrennt bestätigte Änderungen. Hostgebundene Übersetzungen und Integrationsbeispiele.

**Verbessert:** Die lokale Diagnose unterscheidet vorgesehene und registrierte REST-/MCP-Sichtbarkeit, einschließlich WPVibe-Sichtbarkeit und Registrierungskonflikten.

Die Quellversion bezeichnet den Komponentenstand im Repository. [Release 0.2.0](https://github.com/deckerweb/deckerweb-abilities/releases/tag/v0.2.0) enthält Runtime und Entwicklerkit. Die aktuelle produktive Abnahme gilt ausschließlich für den freigegebenen rein lesenden Hostvertrag; dokumentierte Schreibverfahren benötigen eine konkrete Host-Abnahme.

## Zum Projekt

Entwickelt und gepflegt von David Decker – DECKERWEB. Die gemeinsame Grundlage hält Fachfunktionen im jeweiligen Plugin und macht wiederkehrende Zugangs- und Prüfverfahren wiederverwendbar.

## Hilfe und Sicherheit

Sicherheitsprobleme bitte [privat melden](SECURITY-de.md). Für nicht vertrauliche Fehler stehen [Issues](https://github.com/deckerweb/deckerweb-abilities/issues) bereit, für Fragen [Discussions](https://github.com/deckerweb/deckerweb-abilities/discussions).

[Newsletter](https://deckerwebplugins.com/newsletter/?source=deckerweb-abilities&platform=github&lang=de)

Unterstützung: [Ko-fi](https://ko-fi.com/deckerweb) · [Buy Me a Coffee](https://buymeacoffee.com/daveshine) · [PayPal](https://paypal.me/deckerweb).

© 2026 David Decker – DECKERWEB. Komponente und eigene Grafikformen: GPL v2 oder höher. Schrift: Nunito Sans, SIL OFL 1.1; [Lizenz](assets-github/FONT-LICENSE.txt).
