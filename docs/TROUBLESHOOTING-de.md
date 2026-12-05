# Probleme lösen

[English](TROUBLESHOOTING.md) · [Dokumentation](README-de.md)

## Die Ability wird gefunden, liefert aber 403

Erkennung und Ausführung sind getrennt. Prüfe den KI-/Assistenz-Leseschalter im Host, den beim Connector hinterlegten WordPress-Benutzer, die nötige Berechtigung und das konkrete Quellobjekt. Der Benutzer im Browser kann ein anderer sein als der gespeicherte Connector-Benutzer. In Multisite zusätzlich Netzwerk und Quellwebsite prüfen.

Eine Meldung wie `rest_forbidden` vermeidet bewusst private Objektdetails. Nicht pauschal Rechte erweitern oder die Ablehnung mit einem anderen Werkzeug umgehen.

## Die Ability fehlt vollständig

Prüfe WordPress-/PHP-Anforderungen, vollständige zusammengehörige Runtime-Dateien, die frühe Anmeldung aus der Host-Hauptdatei und den genauen Ability-Namensraum. Zu spät angemeldete Hosts oder eine zu früh initialisierte Registry bleiben in dieser Anfrage inaktiv. Gleichversionierte Kopien mit unterschiedlichen Runtime-Hashes führen absichtlich zum Konflikt. Alle betroffenen eingebetteten Kopien durch denselben geprüften Satz ersetzen.

Unterscheide anschließend fehlende Registrierung und verborgene Transportmetadaten: `rest` und `mcp` sind verschiedene Kanäle; Filter können die gespeicherten Werte ändern. Für `effective_exposure` ist eine eigene Diagnosefreigabe des Hosts nötig.

## WPVibe erreicht eine lokale Website nicht

Eine `.local`-Adresse ist nicht öffentlich erreichbar. Der WPVibe-Cloud-Dienst braucht eine dafür vorgesehene HTTPS-Staging-Adresse oder einen ausdrücklich vorbereiteten temporären Tunnel. Verwende die Kontoanmeldung und WordPress-Autorisierung mit Anwendungspasswort. Keine Passwörter in den Chat kopieren und keine bestehende private Website automatisch freigeben. Siehe [Verbindungen](TRANSPORTS-de.md).

## MCP ist verborgen, WPVibe sieht die Funktion trotzdem

WPVibe kann sowohl REST-sichtbare als auch MCP-sichtbare Abilities anbieten. Nur `mcp=false` bei weiterhin `rest=true` verbirgt die Funktion deshalb nicht vor WPVibe. Die tatsächliche Ausführungsgrenze bleiben Hostfreigabe und konkrete Rechte.

## Die Bestätigung scheitert

Verwende die genaue Review-URL, denselben WordPress-Benutzer und eine echte angemeldete Browsersitzung. Der Vorschlag muss gültig und unverändert sein. Ein Anwendungspasswort allein, ein abgelaufener Vorschlag, fehlende Zustimmung oder die Sitzung eines anderen Benutzers können nicht bestätigen. Die Freigabeseite nicht automatisieren.

## Der Ausgang einer Änderung ist unklar

Vorschlags- und Request-ID erhalten. Ergebnis lesen beziehungsweise abgleichen; eine Exception beweist nicht, dass nichts passiert ist. Für die Auflösung braucht der Host einen dauerhaften Nachweis. Ungeklärte Datensätze nicht entfernen und Änderungen nicht automatisch wiederholen.

## Hilfe bekommen

Für reproduzierbare, nicht vertrauliche Fehler stehen [Issues](https://github.com/deckerweb/deckerweb-abilities/issues) bereit, für Fragen [Discussions](https://github.com/deckerweb/deckerweb-abilities/discussions). Versionen, Hostbereich und bereinigte Schritte angeben. Sicherheitsprobleme über den [privaten Meldeweg](../SECURITY-de.md) melden.
