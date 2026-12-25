# Fragen nach Themen

[English](FAQ.md) · [Dokumentation](README-de.md)

## Einrichtung

### Ist das ein aktivierbares Plugin?

Nein. Die Komponente steckt im Host-Plugin. Installiere den Host und nutze dessen vorgesehene Oberfläche. Entwickler übernehmen den zusammengehörigen Runtime-Satz und melden einen Adapter an.

### Brauche ich einen Provider-Schlüssel oder ein bestimmtes KI-Abo?

Die Komponente selbst speichert keinen Provider-Schlüssel und legt kein Konto an. Ein gewählter externer Connector hat eigene Anforderungen an Konto, Tarif und Datenverarbeitung.

### Brauche ich MCP Adapter und WPVibe gleichzeitig?

Nein. Beide bieten getrennte Zugänge zu nativen Abilities. Prüfe jeden tatsächlich verwendeten Weg; die Komponente installiert keinen davon.

## Berechtigungen

### Erlaubt das Einschalten sämtliche Aktionen?

Nein. Der Host legt getrennte Freigaben pro Funktion und Phase fest. Neue Funktionen bleiben ausgeschaltet. Sichtbarkeitskennzeichen ersetzen keine Benutzer-, Objekt- oder Website-/Netzwerkrechte.

### Darf ein Website-Administrator im ganzen Netzwerk handeln?

Nicht automatisch. Der Host muss den tatsächlichen Netzwerkbereich und die Netzwerkberechtigung prüfen. Websitebezogene und netzwerkweite Konfigurationen sind unterschiedliche Ressourcen.

## Vorschau und Änderungen

### Speichert eine Vorschau etwas?

Eine reine Vorschau darf keine Fachdaten speichern. Ein Änderungsvorschlag speichert Komponentenmetadaten und ist ein anderer Vorgang. Ein Connector oder unabhängiges Auditprotokoll kann trotzdem eigene Aufzeichnungen führen.

### Darf der Assistent für mich bestätigen?

Der Host wählt den Modus. Normale delegierte Änderungen benötigen keine zusätzliche Bestätigung. Riskante delegierte Änderungen liefern Vorschau und Code: Der Assistent fragt im Chat nach und wendet anschließend genau diesen Vorschlag an. Dabei wird dem Assistenten vertraut, kein menschlicher Klick unabhängig nachgewiesen. Der bestehende Browsermodus verwendet weiterhin eine getrennte WordPress-Sitzung. Siehe [Agentenänderungen](AGENT-WRITES-de.md).

### Werden Änderungen automatisch zurückgerollt?

Nein. Transaktionen, bedingte Änderungen und Wiederherstellungsnachweise gehören zum Host. Unklare Ausgänge werden nicht automatisch wiederholt.

## Wartung und Übersetzungen

### Erfolgt die Bereinigung automatisch?

Es wird kein automatischer Cronjob angelegt. Berechtigte Hosts können begrenzte Wartung ausführen. Reguläre abgelaufene Datensätze werden zur Löschung berechtigt; ungeklärte Ausführungen und Ergebnisse bleiben zum Abgleich erhalten.

### Woher kommen die Übersetzungen?

Aus der Host-Textdomain: englische Quelle und deutsche Ressourcen mit Du-/Sie-Anrede. Der Exporter liefert Einträge zur Übernahme in die Host-Kataloge; es gibt keine zusätzliche Komponenten-Textdomain.
