# Getting started

[Deutsch](GETTING-STARTED-de.md) · [Documentation](README.md)

## Choose your starting point

**You manage a website:** use a plugin that already embeds deckerweb Abilities. Its settings determine which functions exist and whether assistants can use them. Do not upload this repository as a standalone WordPress plugin.

**You develop a plugin:** embed the runtime, define a host adapter and keep the existing permission model. The [integration contract](INTEGRATION.md) is the authoritative technical reference.

## Website operators: first read test

1. Confirm that your host plugin offers the feature you need. WordPress 6.9+ and PHP 8.2+ are required by the component; your host can have higher requirements.
2. Open that plugin's AI/assistant settings and explicitly enable the intended **read** function. The exact menu path belongs to the host.
3. Connect an appropriate WordPress account through a separate transport such as WPVibe or the official MCP Adapter. Enabling a host switch does not create that connection.
4. Discover the offered abilities and inspect the input schema. Run the exact host ability with the smallest valid input.
5. Check the actual tool response. Disable the host grant and repeat: execution must be denied. Also test a user without the required permissions on a test site.

A useful request is: “Find the abilities offered by this plugin. Read the selected ability's schema and run only that read operation. Show the real result; do not use files, SQL or other tools as a fallback.”

Use a separate test website for negative tests. The host's read setting does not restrict every other tool offered by a connector.

## Developers: embed the runtime

Copy these files into a dedicated directory, for example `includes/deckerweb-abilities/`:

```text
bootstrap.php
compatibility.json
LICENSE.txt
runtime.php
src/                 # the six runtime classes
assets/confirmation.css
```

Keep the entire matching runtime set. Documentation, artwork, source fonts, examples and development tools do not belong in the embedded runtime directory. The manifest contains hashes of the runtime files; partial copies fail closed.

## Register a read-only host

Start with [examples/read-only-host.php](../examples/read-only-host.php). Copy that builder to `includes/abilities-contract.php`, replace the sample namespace, option name, capability and host textdomain, and generate the translator from your checkout:

```sh
python3 tools/export-host-strings.py my-plugin /path/to/host/includes/abilities-language
```

Merge the generated entries into your host's English/German catalogs. From the host's **main plugin file**, before `plugins_loaded`:

```php
require_once __DIR__ . '/includes/deckerweb-abilities/bootstrap.php';
$builder = require __DIR__ . '/includes/abilities-contract.php';
$translate = require __DIR__ . '/includes/abilities-language/translate.php';

$accepted = deckerweb_abilities_register_v1(
    __FILE__,
    $builder( $translate ),
    __DIR__ . '/includes/deckerweb-abilities'
);
```

The sample grants are an array stored in `my_plugin_assistance_grants`, with an explicit boolean at `['my-plugin/read-status']['read']`. Missing entries remain off. The host supplies the authorized settings form; do not enable access automatically from a constructor or activation hook. Store only fixed, validated host fields.

This sample reads a **site-local** setting. It does not grant network administration. An ability that touches an actual post or navigation object also needs the appropriate singular object capability, such as `edit_post` for that specific ID.

## Verify before enabling

Check authenticated and anonymous calls, missing grants, revoked permissions, foreign objects, site switches and network boundaries. Confirm that a read/preview callback performs no domain writes. A successful registration is not permission to execute. The repository's write example is a contract illustration, not a production-ready migration for every host.

## Enable prepared changes

When the host offers writes, explicitly authorize the intended account and operations. Agent and chat modes also require the host’s separate delegated-agent opt-in; a read grant or application password alone does not grant writes. Ordinary agent changes need no extra confirmation. Risky chat changes require the assistant to show the preview and ask before applying it. Browser mode uses the review link instead. New proposals expire 30 minutes from creation in every mode; follow the stored expires value. See [Agent writes](AGENT-WRITES.md) and [host acceptance](HOST-ACCEPTANCE.md).
