# Agentenänderungen und Chatbestätigung

[English](AGENT-WRITES.md) · [Dokumentation](README-de.md)

## Hostvorgabe und Vertrauen

Ein authentifizierter, ausdrücklich schreibberechtigter Assistent darf innerhalb seiner delegierten Rechte handeln. Die Chatbestätigung vertraut darauf, dass der Assistent den Nutzer fragt; sie ist kein unabhängiger Nachweis eines menschlichen Klicks. Pro Änderung sind weder WordPress-Browsercookie noch Backendbesuch erforderlich. Elicitation ist optional.

Jede feste Schreibdefinition wählt `confirmation`: `agent` für normale Änderungen, `chat` für riskante Änderungen oder `browser` für den bestehenden Browserablauf. Ohne Angabe bleibt `browser` bestehen. Werkzeugeingaben können diese Vorgabe nicht wählen oder herabstufen. Die Factory für feste Website-Einstellungen nimmt dasselbe Konfigurationsfeld an.

Zusätzlich stellt der Host `authorize_agent(name, context)` bereit. Nur ein ausdrücklich freigegebenes Konto auf der aktuellen Website darf genau true erhalten. Fehlender Callback, false und Ausnahmen sperren den Agentenmodus. Diese Freigabe gesondert speichern und zunächst ausschalten. Anmeldung oder Anwendungspasswort allein reichen nicht. Schreib-, Anwende- und Objektrechte gelten weiter; riskante Aktionen benötigen zusätzlich das Bestätigungsrecht.

## Normale Änderungen

Der Schreibaufruf erstellt einen unveränderlichen Vorschlag mit Zustand `confirmed`, ohne review_url. Fachdaten ändern sich dabei noch nicht. Der Assistent darf danach sofort die passende `-apply`-Ability mit proposal_id und einer stabilen request_id aus 32 hexadezimalen Zeichen aufrufen. Die Komponente fordert keine zusätzliche Rückfrage. Die zwei Werkzeugaufrufe erhalten Zustandsvergleich und sichere Ergebnisabfrage.

## Riskante Änderungen

Der erste Aufruf liefert die genaue view, proposal_id, Ablaufzeit, Zustand `pending` und confirm_token. Diese Vorschau zeigen und im Chat nachfragen. Erst nach Zustimmung `-apply` mit proposal_id, stabiler request_id und confirm_token aufrufen. Codes nicht protokollieren und nicht als Nachweis menschlicher Interaktion darstellen. Bei Ablehnung nicht anwenden; der Vorschlag läuft nach 30 Minuten ab.

Fehlende, falsche, abgelaufene oder fremde Codes verändern keine Fachdaten. Der Code ist an den genauen gespeicherten Inhalt, Benutzer, Website und Vorschlag gebunden. Die atomare Bestätigung bindet den anschließenden Ausführungsauftrag. Nach Erfolg liefert dieselbe request_id das gespeicherte Ergebnis, auch ohne erneuten Code. Eine andere request_id kann die Zustimmung nicht wiederverwenden.

## Rechte und Ergebnisbehandlung

Hostfreigabe, Kontorechte, konkrete Objektrechte und Fachzustand werden erneut geprüft. Widerruf sperrt weitere Aktionen. Nach ungewissem Ausgang keinen Ersatzvorschlag blind anwenden, sondern `-result` abfragen. Hostcallbacks müssen weiterhin atomaren Fachzustandsvergleich und verlässliche Ergebnisbelege garantieren. Dies ist keine universelle Undo-Funktion.

Neue Vorschläge liegen unter einem getrennten Speicherpräfix. Ein Rollback auf0.2.0 kann neue Agentenvorschläge nicht als browserbestätigt auswerten.0.3.0 kann bestehende Browservorschläge und gespeicherte Ergebnisse unter deren ursprünglichen Bindungen und Rechten lesen.

MCP oder einen passenden JSON-Connector bevorzugen. Native REST-DELETE-Routen übergeben Eingaben je WordPress-Stand gegebenenfalls im Querystring; Bestätigungseingaben deshalb nicht protokollieren. Konkrete Hostaktionen und Clientversionen vor Freigabe prüfen. Eine Registrierung allein belegt keine funktionierende externe Clientverbindung.


## Feste Gültigkeitsdauer

Neue Vorschläge einschließlich ihrer Bestätigung gelten im Browser-, Agenten- und Chatmodus 30 Minuten (1800 Sekunden) ab Erstellung. Lesen, Bestätigen oder Wiederholen verlängert den gespeicherten Ablauf nicht. Ab diesem Zeitpunkt kann der Vorschlag weder bestätigt noch angewendet werden. Bestehende Vorschläge behalten ihre gespeicherte Ablaufzeit, auch ältere Zehn-Minuten-Vorschläge; abgelaufene Vorschläge werden nicht wiederbelebt. Berechtigte Ergebnisabfrage und Ergebnisaufbewahrung bleiben unverändert.

