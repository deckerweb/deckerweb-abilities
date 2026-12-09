# Website-Zustand und Hostübersetzungen

[English](SITE-HEALTH.md) · [Dokumentation](README-de.md)

Der gemeinsame Bericht erscheint unter **Werkzeuge → Website-Zustand → Bericht**. Er zeigt gewählte Komponentenversion/-status, lokale Verfügbarkeit der Abilities API, geladene MCP-Adapter-/WPVibe-Versionen und erlaubte Hostfunktionen samt Phasenfreigaben/Sichtbarkeit. Er prüft und behauptet keine externe Cloudverbindung. Bewusst ausgeschaltete Freigaben sind eine Information, kein Zustandsfehler.

## Host anbinden

`integration/site-health.php` neben der passenden Runtime einbetten. Nach der Hostregistrierung den gemeinsamen Bericht mit dessen normalem Übersetzer anmelden:

```php
$site_health = require __DIR__ . '/abilities-integration/site-health.php';
$site_health( 'my-plugin', $translate );
```

Der normale Hostvertrag benötigt `diagnostics($context)`, der für zur Funktionsübersicht berechtigte Administratoren exakt `true` liefert. Ohne diesen Callback bleiben die Hostdetails verborgen. Zusätzlich verlangt der Bericht die WordPress-Capability `view_site_health_checks`. Er berücksichtigt nur aktuelle Website/Netzwerkkontext und listet keine anderen Websites oder Benutzerkonten auf.

Mehrere eingebettete Kopien registrieren einen gemeinsamen Filter und erzeugen einen Abschnitt. Doppelte Hostkennungen können keinen anderen Übersetzer ersetzen. Gemeinsame Beschriftungen verwenden den Übersetzer des ersten erlaubten Hosts in stabiler Kennungsreihenfolge, mit englischem Fallback. Ist kein Host erlaubt oder kann die Runtime nicht laden, bleiben nur allgemeine lokale Angaben. Versionskonflikte und fehlende Runtime werden ohne Hostnamen oder Dateipfade erkennbar.

Beschriftungen und Phasenübersichten sind übersetzt; kopierte Supportdaten verwenden stabile technische Feldkennungen/-werte. Enthalten sind weder Endpunkt-URLs noch Zugangsdaten, persönliche Kontoangaben, Vorschlagsnutzdaten, Bestätigungslinks oder Rohfehler. Funktionsnamen erscheinen nur bei erlaubter Hostdiagnose. Sichtbarkeit und grobe Phasenfreigaben beweisen keine Berechtigung am konkreten Ziel.

## Eine Host-Textdomain

Die Komponente pflegt englische Quelltexte und deutsche Du-/Sie-Vorlagen. Der Export liefert Einträge zur **Zusammenführung mit den Hostkatalogen**:

```sh
python3 tools/export-host-strings.py my-plugin /pfad/zu/temporaeren-hosttexten
```

Enthalten sind `translate.php`, POT, deutsche Du-/Sie-PO-/MO-Dateien sowie `my-plugin-de_DE.l10n.php` und `my-plugin-de_DE_formal.l10n.php`. Site-Health-Beschriftungen sind automatisch dabei. In einen temporären Ordner exportieren, mit sämtlichen eigenen Hosttexten zusammenführen und anschließend die **vollständigen Hostkataloge** kompilieren. Vorhandene Hostkataloge nicht durch reine Komponenteneinträge ersetzen.

Der Host lädt seine normale Textdomain und stellt den Übersetzer bereit. Keine eigene Komponenten-Textdomain, kein zusätzliches `load_textdomain` der Komponente und kein separates Komponenten-Sprachverzeichnis erforderlich. Englisch bleibt der Quell-Fallback. JSON-Quellen/Vorlagen der Komponente sind Buildgrundlagen, keine eigenständig geladenen Sprachkataloge.

WordPress unterstützt `.l10n.php` als Alternative zu MO und bevorzugt den passenden PHP-Katalog, wenn vorhanden. Diese Dateien gehören wie die übrigen Übersetzungen in die Sprachressourcen des Hosts. MO als Fallback ist weiterhin möglich; ein PHP-Sprachkatalog ist keine zusätzliche Textdomain. Aus dem zusammengeführten Katalog beispielsweise mit `wp i18n make-php` erzeugen.
