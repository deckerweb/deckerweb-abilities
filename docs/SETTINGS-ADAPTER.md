# Existing site settings

[Deutsch](SETTINGS-ADAPTER-de.md) · [Documentation](README.md)

The optional [site-option factory](../integration/site-option.php) creates read, pure-preview and confirmed-change definitions for **one fixed, existing, site-local associative option**. It uses the unchanged runtime protocol. Include the factory in the host, alongside the runtime, only when this storage model fits.

Supply fixed configuration from PHP, never from tool inputs:

| Configuration | Host responsibility |
| --- | --- |
| `option` | Constant host-owned option name; never a user-selected option |
| `ability` | Base `host/change-settings` name; creates that proposal route, `-apply`, `-result`, plus `-read` and `-preview` |
| `contract_version` | Domain revision; change it if validation, targets, schemas or effects change |
| `label`, `description` | Strings translated by the host at registration time |
| `input_schema`, `output_schema` | Explicit object allowlists, required fields and `additionalProperties=false` |
| `select($state)` | Return only public schema-covered fields; exclude secrets and `_ddwa_receipt` |
| `validate($input, $before)` | Pure domain validation/normalization; throw on an unacceptable change |
| `merge($before, $payload)` | Pure calculation of new complete state; preserve unrelated fields |
| `view($before_public, $after_public)` | Translated title, before/after rows, effects and warnings in the standard view format |
| `authorize($context)` | Fresh concrete setting permission; return exactly `true` to permit |

Call the factory inside the existing lazy host `definitions` callback and merge its definitions with the host's other functions. The host still supplies mandatory `enabled`, `authorize`, `authorize_target`, `translate` and optional diagnostics/maintenance callbacks. Use separate grants for read, preview, write, confirm, apply and recover. Missing grants remain off. Check the actual site and fixed target in `authorize_target`; do not infer network permissions from site administration.

```php
$factory = require __DIR__ . '/abilities-integration/site-option.php';
// $config is a fixed host-owned configuration assembled as above.
$definitions = $factory( $config );
```

A read selects public values. A preview calculates projected public values without storing a proposal. A change request creates the standard 30-minute proposal and, in default browser mode, the human review link. Only a separate confirmed apply can store values. The conditional write compares the complete raw option revision and stores an `_ddwa_receipt` with the exact proposal ID and public result **in the same row**. A stale revision cannot overwrite concurrent changes, including changes to hidden fields. Repeated application with the same request ID returns the saved result.

Recovery uses that exact receipt. A lost/replaced receipt produces `indeterminate`, even if the current setting happens to equal the proposed value. It never writes again. Keep the receipt intact in normal host saves for as long as recovery might need it, or use a custom durable receipt store/transaction instead. A later proposal can replace the receipt; if an older interrupted result has not been reconciled, it can remain uncertain. This is safe uncertainty, not guaranteed long-term recovery of every mutation.

**Storage limits matter:** the factory does not initialize options, run `update_option` filters/hooks, update network options, or coordinate posts, files, remote APIs and multiple rows. Do not use it when the host needs those effects. Use the existing custom `plan`/`revision`/`commit`/`recover` contract with a suitable transaction or idempotent domain service instead. Existing WordPress save hooks and cache invalidation must be assessed before choosing this adapter; the runtime invalidates normal option caches after CAS.

Only include a setting in the schema when the host supports changing it through this path. Passwords, tokens, access grants, dangerous maintenance and installation operations need a separate explicit domain design. A generic “write any option” ability is never needed.

Use the [host acceptance guide](HOST-ACCEPTANCE.md) before enabling writes.

Set fixed configuration `confirmation` to `agent`, `chat` or `browser` (default). Agent and chat modes also need the host callback `authorize_agent(name, context)` returning exactly true. Ordinary agent proposals return no review link; chat proposals return confirm_token. All modes use the same fixed 30-minute deadline. See [Agent writes](AGENT-WRITES.md).
