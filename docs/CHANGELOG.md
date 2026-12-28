# Changelog

[Deutsch](CHANGELOG-de.md) · [Documentation](README.md)

## 0.3.0

**New:** Delegated agent writes and proposal-bound chat confirmation for risky changes.

**Improved:** Separate proposal storage protects rollback behavior and retains browser-only workflows.

**Improved:** Prepared changes and confirmation remain valid for 30 minutes from creation without extending existing deadlines.

## 0.2.0

**New:** Shared Site Health report with permission-aware host details and copyable local diagnostics.

**New:** Fixed site-settings integration for reads, pure previews and confirmed changes.

**Improved:** Host translation exports include German PHP catalogs and shared diagnostic labels.

**Improved:** Native read requests without input fields receive the matching empty-object default.

## 0.1.0

**New:** Shared native ability registration and authorization for reads, pure previews and separately confirmed changes. Host-bound translations and integration examples.

**Improved:** Local diagnostics distinguish declared exposure from registered REST/MCP visibility, including WPVibe visibility and registration conflicts.

The source version identifies this repository's component code. [Release 0.2.0](https://github.com/deckerweb/deckerweb-abilities/releases/tag/v0.2.0) provides the runtime and developer kit. The current production acceptance is limited to the approved read-only host contract; documented write mechanisms require concrete host acceptance.
