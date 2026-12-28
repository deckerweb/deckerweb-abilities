# Troubleshooting

[Deutsch](TROUBLESHOOTING-de.md) · [Documentation](README.md)

## The ability is listed but returns 403

Discovery and execution are separate. Check the host's AI/assistant read switch, the WordPress account used by the connector, the required capability and the concrete source object. The browser account can differ from the account stored in the connector. On Multisite, also check the network and source-site scope.

A message such as `rest_forbidden` deliberately avoids revealing private object details. Do not respond by granting broad privileges or using another tool to bypass the denial.

## The ability does not appear

Confirm the component's WordPress/PHP requirements, complete matching runtime files, early registration from the host main file and the host's exact ability namespace. A late host or a registry initialized too early remains inactive for that request. Same-version copies with different runtime hashes conflict deliberately. Replace every affected embedded copy with the same reviewed set.

Then distinguish a missing registration from hidden transport metadata: `rest` and `mcp` are different channels, and filters can change the stored metadata. A host diagnostic grant is required to inspect `effective_exposure`.

## WPVibe cannot reach a local site

A `.local` address is not publicly reachable. WPVibe's cloud service needs a designated public HTTPS staging address or an explicitly prepared temporary tunnel. Use its account and WordPress application-password authorization flow. Never paste passwords into chat or automatically expose an existing private site. See [connections](TRANSPORTS.md).

## MCP is hidden but WPVibe still sees the function

WPVibe can expose the union of REST-visible and MCP-visible abilities. Setting only `mcp=false` while keeping `rest=true` does not hide a function from WPVibe. Host execution grants and concrete rights remain the actual execution boundary.

## Confirmation fails

Check the host-selected mode and current grants. Agent/chat modes require additional authorize_agent approval. Chat requires the token for this exact proposal after agreement; browser mode requires review_url, the same WordPress user, a logged-in cookie session and CSRF validation. Do not automate the browser approval page. New proposals expire after 30 minutes from creation, without renewal through reading or confirmation. Older proposals keep their stored deadline; create a new proposal after expiry and review the current state again.

## A change outcome is uncertain

Keep the proposal and request IDs. Read/reconcile its result; never assume that an exception proves nothing happened. The host needs durable evidence to resolve the outcome. Do not remove unresolved records or repeat the change automatically.

## Where to ask for help

Use [Issues](https://github.com/deckerweb/deckerweb-abilities/issues) for reproducible non-sensitive bugs and [Discussions](https://github.com/deckerweb/deckerweb-abilities/discussions) for usage questions. Include versions, host scope and sanitized steps. Report security issues through the [private security channel](../SECURITY.md).
