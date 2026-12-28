# Verbindungen und Diagnose

[English](TRANSPORTS.md) · [Dokumentation](README-de.md)

## Den Zugang wählen

Die Komponente registriert native WordPress-Abilities. **WPVibe** und der offizielle **MCP Adapter** sind getrennte Zugänge. Die Komponente liefert, installiert oder verbindet keinen davon. Sie selbst verwaltet keinen Provider-Schlüssel und öffnet keine externe Verbindung.

| Zugang | Einrichtung | Verbindungsweg |
| --- | --- | --- |
| WPVibe | WPVibe-Konto, unterstützter KI-Client, Website-Autorisierung und separates Plugin `vibe-ai` für dessen Ability-Werkzeuge | Über den WPVibe-Dienst zur REST API der Website |
| Offizieller MCP Adapter | Separates Adapter-Plugin und passend authentifizierter MCP-Client | Zum Adapter-Endpunkt der WordPress-Website |
| Native WordPress REST API | Authentifizierter Client mit Unterstützung für das tatsächliche Schema und die Aufrufmethode | Zur nativen Abilities API der Website |

Verwende die [WPVibe-Verbindungsanleitung](https://wpvibe.ai/docs/connect-a-wordpress-site/) und die [Dokumentation des offiziellen MCP Adapters](https://github.com/WordPress/mcp-adapter). Beachte die konkrete Authentifizierung des Connectors. WordPress-Anwendungspasswörter besitzen die Rechte ihres WordPress-Benutzers, nicht automatisch die Rechte des gerade geöffneten Browsers.

## WPVibe: erster Leseaufruf

1. Installiere das separate Plugin Vibe AI (`vibe-ai`) auf der vorgesehenen Website.
2. Nutze dessen Verbindungstest, füge WPVibe dem gewünschten KI-Client hinzu und melde dich am WPVibe-Konto an.
3. Bitte den Client, die genaue Website-URL zu verbinden. Öffne den erhaltenen WordPress-Autorisierungslink selbst und bestätige den Zugang als vorgesehener WordPress-Benutzer.
4. Prüfe die Website-Identität und aktiviere danach ausdrücklich die benötigte Lesefreigabe im Host-Plugin.
5. Ermittle die Host-Ability, lies ihr Eingabeschema und führe ausschließlich diesen Leseaufruf aus. Prüfe das echte Werkzeugergebnis. Abschaltung auf einer getrennten Testwebsite testen.

Der Cloud-Dienst benötigt eine erreichbare HTTPS-Website. Eine private `.local`-Installation braucht eine bewusst vorbereitete öffentliche Testadresse; die Komponente legt sie nicht an. Datenverarbeitung und Berechtigungen des externen Dienstes gesondert prüfen. Der Leseschalter im Host begrenzt nicht sämtliche anderen WPVibe-Werkzeuge.

## Offizieller MCP Adapter

Der Standard-Endpunkt lautet `/wp-json/mcp/mcp-adapter-default-server`; `rest_url('mcp/mcp-adapter-default-server')` berücksichtigt die tatsächliche Permalinkkonfiguration. Eine Standardadresse beweist nicht, dass die Route geladen oder erreichbar ist.

MCP verwendet JSON-RPC mit `tools/list` und `tools/call`. Ermittle die tatsächlichen Werkzeugnamen und verwende die vom Server ausgehandelte Protokollversion. Die nativen REST-Kennzeichen GET/POST/DELETE sind nicht die HTTP-Methoden der MCP-Werkzeugaufrufe. Ergebnisinhalt prüfen: Auch eine gültige HTTP 200-JSON-RPC-Antwort kann einen Werkzeugfehler enthalten.

Für einen separaten WPVibe-Zugang muss der offizielle Adapter nicht zusätzlich installiert sein. Beide Wege getrennt testen, wenn der Host beide unterstützt.

## Sichtbarkeit ist keine Berechtigung

Setze `rest` und `mcp` bewusst pro Hostfunktion. Filter können die registrierten Metadaten ändern. Ein ausdrücklicher Wert in `meta.mcp.public` hat Vorrang; andernfalls gilt das allgemeine `public`-Kennzeichen. Fehlerhafte MCP-Metadaten bleiben gesperrt.

WPVibe kann sowohl REST-sichtbare als auch MCP-sichtbare Abilities anbieten. Deshalb verbirgt `mcp=false` bei weiterhin `rest=true` eine Funktion nicht vor WPVibe. Sichtbarkeit erlaubt keine Ausführung: Der Wrapper prüft weiterhin Hostfreigabe, aktuellen Benutzer sowie konkrete Objekt- und Kontextrechte.

## Lokale Diagnose

`$runtime->integration_status($host_id)` verlangt einen angemeldeten Benutzer und den eigenen Host-Callback `diagnostics($context)`, der ausdrücklich `true` liefert. Zurückgegeben werden nur der Katalog dieses Hosts und lokale Fakten, ohne Providerkontakt oder Zugangsdaten.

- `rest` und `mcp` je Katalogeintrag sind die Hostvorgaben.
- `effective_exposure` zeigt tatsächliche Registrierung und gefilterte REST-/MCP-/WPVibe-Metadaten je Route, einschließlich Konflikten und ersetzter Registry-Objekte.
- `grants` zeigt das grobe Host-Gate. Die konkrete Objektprüfung bei der Ausführung bleibt erforderlich.
- Plugin-Ladestatus und Standard-Endpunkt sind lokale Hinweise. `cloud_connection_verified` bleibt `false`: Eine lokale PHP-Prüfung kann keine entfernte Kontoverbindung nachweisen.

## Aussage der lokalen Prüfungen

Die Runtime wurde mit den Originalen MCP Adapter 0.7.2 und WPVibe 1.25.0 auf WordPress 7.2 geprüft, einschließlich authentifiziertem HTTP-Lesen und Host-Abschaltung. Frühere Integrationsprüfungen decken den implementierten Vorschlags-/Bestätigungs-/Anwendenablauf in isolierten Umgebungen ab. Das sind begrenzte Nachweise, keine Kompatibilitätsgarantie für jeden Client, jedes Netzwerk oder jede Fachfunktion. Tatsächliche Integration und unterstützte Plattformstände gesondert prüfen.

## Bestätigte Änderungen und Aktivitätsübersicht

Der Host legt je Aktion Agenten-, Chat- oder Browsermodus fest. Ausdrücklich freigegebene Agentenänderungen brauchen keine weitere Rückfrage; riskante Chatänderungen benötigen genaue Vorschau und Zustimmung vor Verwendung des confirm_token. Der Browsermodus verwendet review_url und eine getrennte Cookiesitzung. Eine Transportverbindung allein erlaubt weder Schreiben noch Agentenzugang. proposal_id und request_id transportübergreifend erhalten; die ursprüngliche Frist von 30 Minuten bleibt bestehen. Siehe [Agentenänderungen](AGENT-WRITES-de.md) und [Integrationsvertrag](INTEGRATION-de.md).

Der optionale Beispiel-Callback für Aktivität speichert nach Zustimmung höchstens 200 minimale Ereignisse und zeigt nur die letzten 90 Tage. Keine Eingaben oder Zugangsdaten. Entfernt wird beim nächsten Ereignis oder durch ausdrückliche Wartung, nicht automatisch per Zeitsteuerung. Das ist kein vollständiges, parallel schreibsicheres oder manipulationsgeschütztes Auditprotokoll. Speicherung und Aufbewahrung gehören zum Host.

