# deckerweb Abilities

[Deutsch](README-de.md)

![deckerweb Abilities](assets-github/banner-en.png)

## About

Shared WordPress Abilities for explicitly authorized plugin functions.

deckerweb Abilities connects clearly defined plugin functions to the native WordPress Abilities API. The host plugin decides which data and actions it exposes; the component supplies shared registration, repeated authorization and the protocol for confirmed change proposals.

It is embedded in a host plugin. It is not a standalone plugin to activate, an AI provider or an additional MCP server.

Source version **0.3.0** · WordPress **6.9+** · PHP **8.2+** · [GPL v2 or later](LICENSE.txt).

**Use status:** Production acceptance covers the explicitly approved read-only host contract. Preview and confirmed-change mechanisms are implemented and documented; using them requires acceptance of the concrete host operation. [Download 0.2.0](https://github.com/deckerweb/deckerweb-abilities/releases/tag/v0.2.0).

[Wiki](https://github.com/deckerweb/deckerweb-abilities/wiki) · [Repository](https://github.com/deckerweb/deckerweb-abilities) · [Documentation](docs/README.md)

[At a glance](#at-a-glance) · [Getting started](#getting-started) · [Documentation](#documentation) · [FAQ](#faq) · [Changelog](#changelog) · [Help](#help-and-security)

## At a glance

- Native abilities with separate REST/MCP visibility.
- Explicit function grants and repeated account, object and context checks.
- Pure previews and separate, expiring change proposals.
- Host-selected agent, chat or browser approval, conditional application and result reconciliation.
- Shared runtime for multiple hosts with controlled version selection.
- English source and informal/formal German translations through the host textdomain.

## Getting started

Website operators: inspect the host AI/assistant settings and enable only the intended read function. Developers: embed the complete runtime, register the host before `plugins_loaded` and check rights on the concrete target. [Getting started](docs/GETTING-STARTED.md) separates both paths.

## Documentation

- [Getting started](docs/GETTING-STARTED.md)
- [Reads, previews and confirmed changes](docs/USAGE.md)
- [Agent writes and chat confirmation](docs/AGENT-WRITES.md)
- [Questions by topic](docs/FAQ.md)
- [Integration contract](docs/INTEGRATION.md)
- [Existing site settings](docs/SETTINGS-ADAPTER.md)
- [Host integration and acceptance](docs/HOST-ACCEPTANCE.md)
- [Site Health and host translations](docs/SITE-HEALTH.md)
- [Connections and diagnostics](docs/TRANSPORTS.md)
- [Troubleshooting](docs/TROUBLESHOOTING.md)
- [Changelog](docs/CHANGELOG.md)

## Feature highlights

**Clear domain interface.** Allowed inputs and outputs are defined by schemas, without arbitrary file, SQL or PHP tools.

**Controlled access.** The host checks the account and target. Metadata makes a function visible; it does not authorize it.

**Explicit changes.** Ordinary delegated changes need no extra confirmation; risky changes use preview and chat confirmation. Browser mode remains available. Uncertain outcomes are not retried automatically.

## FAQ

### How do I install it?

Use a supporting host plugin. Do not upload this repository as a standalone plugin. Developers can start with the [read adapter](examples/read-only-host.php).

### Do I need WPVibe or MCP Adapter?

The component creates native abilities. WPVibe and the official MCP Adapter are separate access paths; neither is installed or connected automatically.

### Does a read switch enable writes?

No. Only functions offered and explicitly granted by the host are accessible. Visibility alone never grants execution.

### Is confirmation already the change?

No. It applies to one exact proposal. A separate call applies it after fresh checks. Universal rollback is not guaranteed.

### Where are the examples and help?

Start with [Getting started](docs/GETTING-STARTED.md), the [integration contract](docs/INTEGRATION.md) and [questions by topic](docs/FAQ.md).

## Changelog

### 0.3.0

**New:** Delegated agent writes and proposal-bound chat confirmation for risky changes.

**Improved:** Separate proposal storage protects rollback behavior and retains browser-only workflows.

**Improved:** Prepared changes and confirmation remain valid for 30 minutes from creation without extending existing deadlines.

### 0.2.0

**New:** Shared Site Health report with permission-aware host details and copyable local diagnostics.

**New:** Fixed site-settings integration for reads, pure previews and confirmed changes.

**Improved:** Host translation exports include German PHP catalogs and shared diagnostic labels.

**Improved:** Native read requests without input fields receive the matching empty-object default.

### 0.1.0

**New:** Shared native ability registration and authorization for reads, pure previews and separately confirmed changes. Host-bound translations and integration examples.

**Improved:** Local diagnostics distinguish declared exposure from registered REST/MCP visibility, including WPVibe visibility and registration conflicts.

The source version identifies this repository's component code. [Release 0.2.0](https://github.com/deckerweb/deckerweb-abilities/releases/tag/v0.2.0) provides the runtime and developer kit. The current production acceptance is limited to the approved read-only host contract; documented write mechanisms require concrete host acceptance.

## About the project

Developed and maintained by David Decker – DECKERWEB. The shared foundation keeps domain functions in their own plugins and makes common access and verification procedures reusable.

## Help and security

Report security problems [privately](SECURITY.md). Use [Issues](https://github.com/deckerweb/deckerweb-abilities/issues) for non-sensitive bugs and [Discussions](https://github.com/deckerweb/deckerweb-abilities/discussions) for questions.

[Newsletter](https://deckerwebplugins.com/newsletter/?source=deckerweb-abilities&platform=github&lang=en)

Support this work: [Ko-fi](https://ko-fi.com/deckerweb) · [Buy Me a Coffee](https://buymeacoffee.com/daveshine) · [PayPal](https://paypal.me/deckerweb).

© 2026 David Decker – DECKERWEB. Component and original graphic shapes: GPL v2 or later. Font: Nunito Sans, SIL OFL 1.1; [license](assets-github/FONT-LICENSE.txt).
