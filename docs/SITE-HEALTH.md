# Site Health and host translations

[Deutsch](SITE-HEALTH-de.md) · [Documentation](README.md)

The shared report appears under **Tools → Site Health → Info**. It contains the elected component version/status, local Abilities API availability, loaded MCP Adapter/WPVibe versions and authorized host function/grant/exposure summaries. It never tests or claims an external cloud connection. An intentionally disabled grant is information, not a health failure.

## Connect the host

Embed `integration/site-health.php` alongside the matching runtime. After registering the host, opt it into the shared report with its normal translator:

```php
$site_health = require __DIR__ . '/abilities-integration/site-health.php';
$site_health( 'my-plugin', $translate );
```

The normal host contract must supply `diagnostics($context)` returning exactly `true` for administrators permitted to see its function inventory. Without it, that host's details are omitted. The report additionally requires WordPress's `view_site_health_checks` capability. It uses only the current site/network context and never enumerates other sites or user accounts.

Several embedded copies register one shared filter and produce one section. Duplicate host IDs cannot replace another host's translator. Common labels use the first authorized host's translator in deterministic host-ID order, with an English fallback. If no host is authorized or the runtime cannot load, only generic local facts are shown. Version conflicts and unavailable runtimes remain visible without disclosing host names or filesystem paths.

Visible labels and function phase summaries are translated. Copied support data uses stable technical field IDs/values. It contains no endpoint URLs, credentials, personal account information, proposal payloads, confirmation links or raw exceptions. Function names appear only for hosts whose diagnostics permit them. Discovery and coarse grants never prove permission on a particular target.

## One host textdomain

The component keeps English source strings and German Du/Sie translation templates. Its exporter produces entries to **merge into the host's catalogs**:

```sh
python3 tools/export-host-strings.py my-plugin /path/to/temporary-host-strings
```

The export includes `translate.php`, a POT, German Du/Sie PO/MO files and `my-plugin-de_DE.l10n.php` / `my-plugin-de_DE_formal.l10n.php`. Site Health labels are included automatically. Export to a temporary directory, merge with all the host's own strings, then compile the **complete host catalogs**. Do not replace an existing host catalog with component-only entries.

The host loads its normal textdomain and supplies the translator. No independent component textdomain, component-specific `load_textdomain` call or separate component language directory is required. English remains the source fallback. The component's JSON source/templates are build inputs, not independently loaded translation catalogs.

WordPress supports `.l10n.php` catalogs as an alternative to MO and prefers the corresponding PHP catalog when available. They belong to the host's language resources just like its other translations. Keeping MO as a fallback is valid; a PHP translation file is not a separate translation domain. Generate it from the merged catalog, for example with `wp i18n make-php`.
