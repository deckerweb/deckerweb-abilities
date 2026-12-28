# Security

[Deutsch](SECURITY-de.md)

Please report vulnerabilities privately through [GitHub private vulnerability reporting](https://github.com/deckerweb/deckerweb-abilities/security/advisories/new). Do not open a public Issue containing an unpatched vulnerability, credentials, personal data or an exploitable proof against a live website.

Include the component and host versions, WordPress/PHP versions, the affected operation and sanitized reproduction steps. Describe which account, object and website/network scope are involved, without sending passwords or tokens.

For a host-specific permission or domain-action issue, use that host's established private security channel as well. A host owns its capabilities, target validation, mutation and recovery logic. This component does not isolate malicious PHP running inside the same WordPress process.

Version 0.3.0 supports delegated agent writes, proposal-bound chat confirmation and browser confirmation. These modes have different trust boundaries; see [Agent writes](docs/AGENT-WRITES.md). Host-specific operations and current permissions still require their own acceptance.

For non-sensitive bugs use [Issues](https://github.com/deckerweb/deckerweb-abilities/issues); usage questions belong in [Discussions](https://github.com/deckerweb/deckerweb-abilities/discussions).
