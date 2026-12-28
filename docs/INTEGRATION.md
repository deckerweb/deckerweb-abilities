# Integration contract 1

[Deutsch](INTEGRATION-de.md)

> Read the [use boundary](USAGE.md#current-use-boundary) before integrating write operations.

Embed the complete component directory in a host plugin. This is an include, not a standalone plugin. The component requires WordPress 6.9+ and PHP 8.2+; host minimums and operation acceptance remain separate. It creates no accounts, transport, external requests or jobs.

## Register a host

Before `plugins_loaded`, require `bootstrap.php` and call:

```php
require_once __DIR__ . '/includes/deckerweb-abilities/bootstrap.php';
$accepted = deckerweb_abilities_register_v1( __FILE__, $contract, __DIR__ . '/includes/deckerweb-abilities' );
```

The contract has `id` (host namespace), `contract` (integer 1), `definitions` (lazy callable), `enabled`, `authorize`, `authorize_target`, and `translate`. An optional `observe` receives only ability name, phase and state, at most twenty events per request. Missing access callbacks never imply access. Every authorization callback must return exactly `true` to permit the operation. `enabled` must implement separate explicit grants for read/preview, proposal creation (`write`), confirmation (`confirm`), application (`apply`) and result reconciliation (`recover`). Default to denied. Keep the host's existing account and capability model.

`authorize($ability, $phase, $context)` checks the coarse capability. `authorize_target($ability, $phase, $target, $context)` checks the concrete object or configuration scope, including its singular meta-capability where appropriate. Context is constructed by the component and includes `user`, `site`, actual `network`, and an installation fingerprint. Never derive identity or scope from user-supplied callback names or a generic option/file/SQL parameter. A network action needs its own host check; site administration must not imply network authority.

The runtime is available after `plugins_loaded` through `deckerweb_abilities_runtime_v1()`. Use the returned instance, not an implementation namespace. Late hosts and premature registry initialization fail closed for the request. A new request may register normally. One highest compatible complete local candidate runs; same-version divergent candidates are rejected. Factories are side-effect-free until hooks are registered. Local hashes detect incomplete/mixed packages, not malicious PHP with filesystem access.

## Define operations

`definitions()` returns an associative array keyed by exact `host/operation` names. Each definition requires `mode` (`read`, `preview`, `write`), translated `label`/`description`, boolean `rest` and `mcp` flags, JSON `input_schema`/`output_schema`, and `resolve($input, $context)` returning a stable target string (1–190 bytes). Both schemas should list explicit required fields and set `additionalProperties=false`. The wrapper repeats bounded strict type validation even for direct callback calls. Maximum JSON value size is 32 KiB, depth 12 and 200 entries per array. Numeric strings cannot bypass direct-wrapper integer validation; native REST may coerce valid wire values first.

Read and pure preview operations supply `execute($input, $target, $context)`. Return an array matching the output schema. Do not initialize options, run scans or change domain data in a read/preview callback. Known host errors become fixed component errors; arbitrary exception text never reaches clients. Host-provided returned text is data, never agent instructions.

## Write operations

A write definition additionally provides:

- `contract_version`: stable domain contract revision, changed whenever callback semantics, target identity or schemas change.
- `payload_schema`: explicit allowlist of data safe and necessary to persist for this exact proposal. No passwords, tokens or unrelated content.
- `revision($target, $context)`: fresh authoritative revision string (1–190 bytes), including all dependencies that affect the proposed change.
- `plan($input, $target, $context)`: returns exactly `payload` and `view`. The component reads the revision before and after planning and rejects a changed baseline.
- `commit($proposal_id, $immutable, $context)`: conditional domain mutation with an atomic baseline comparison and concrete fresh authorization at the actual write. The immutable record contains `binding`, `revision`, `payload`, `view`, `expires`, `confirmation` and an optional `token_hash`.
- `recover($proposal_id, $immutable, $context)`: reads authoritative durable evidence after interruption; it must never repeat the mutation.

The view has `title`, `changes` (1–50 rows with string `label`, `before`, `after`), `effects` and `warnings` (0–20 strings each). The host supplies human-readable, translated domain text. View strings are escaped and passed through an exact HTML allowlist. Do not expose secret values merely because an administrator can edit them.

`commit` and `recover` return `['state'=>'succeeded'|'failed', 'data'=> output-schema-array]` only with proof. `failed` means the host can prove no unreported/partial effect remains. Any unknown result, exception or invalid output becomes `indeterminate`; the component will not repeat the write. Recovering the old value alone does not prove the write never occurred. Return an unknown result when evidence is insufficient.

Runtime methods `snapshot_option($fixed_name)` and `compare_option($fixed_name, $revision, $validated_value)` support an existing single host-owned option using exact binary compare-and-swap. The helper does not authorize, validate domain semantics, fire `update_option` hooks, support network options, guarantee multi-option transactions or provide a general rollback. Store a proposal receipt with the domain value in the same conditional write to prove success after process death. For posts, files, remote side effects or multiple rows, supply a suitable host transaction/idempotency implementation instead.

## Native proposal and application routes

For `host/change`, the component registers:

| Native name | Purpose | Native REST method |
| --- | --- | --- |
| `host/change` | Validate and persist a 30-minute proposal | POST |
| `host/change-apply` | Apply the exact confirmed proposal once | DELETE |
| `host/change-result` | Read/reconcile a previous attempt without repeating it | POST |

Creation and reconciliation may write component metadata and are not annotated read-only. Application is conservatively marked destructive, so native WordPress requires DELETE. Read and pure preview abilities are read-only and use GET with native structured `input` parameters. A bridge must discover the actual metadata and implement the native operation; no bridge compatibility is inferred.

Application/result input uses `proposal_id` (64 lowercase hexadecimal characters) and `request_id` (32). Only chat application accepts the additional `confirm_token`; result lookup and agent/browser application reject it. The caller chooses one request key and retains it for retries of that proposal. Repeated successful/failed application with the same key returns the stored outcome after fresh authorization, without repeating `commit`. Another key, another host/action/principal/site/network, a changed baseline, missing confirmation or expiration is rejected. Expired confirmations cannot begin a new write. Completed results remain queryable during retention after fresh access checks.

## Confirmation mode per operation

A fixed write definition selects `confirmation`: `agent`, `chat` or `browser` (default). Tool input cannot change this policy. For `agent` and `chat`, the host must also provide `authorize_agent($ability, $context)` returning exactly `true` after explicit opt-in. Missing, non-true or throwing callbacks deny access; existing phase and target rights remain required.

- `agent`: The proposal is stored as `confirmed`, without review_url. No domain change occurs yet. The authorized assistant may immediately call `-apply` with the proposal ID and a stable request ID.
- `chat`: The proposal contains the exact view, expires and confirm_token. The assistant shows the preview and asks for agreement in chat before calling `-apply` with that token and a stable request ID. Only the token hash is stored; it is bound to the immutable proposal, and atomic confirmation binds the request ID. This trusts the authorized agent rather than independently proving a human click.
- `browser`: The response contains review_url. The same authorized user opens it in their logged-in WordPress cookie session, checks the exact before/after and explicitly consents. Native admin POST, session-bound CSRF nonce and current rights are required; an application password alone cannot confirm in this mode. The assistant must not automate that review page.

Confirmation alone changes no domain data. Every mode requires a separate application call. Arbitrary `confirmed=true` is never valid. New proposals and their confirmation remain valid for 30 minutes from creation; reads, confirmations and retries do not renew this deadline. Existing stored deadlines are unchanged. See [Agent writes](AGENT-WRITES.md) for the full delegated workflow.

The trust boundaries differ: browser mode needs a human-controlled session, while chat confirmation trusts the authorized agent to follow the agreed behavior. Arbitrary PHP in the same process is outside component isolation.

## Storage and lifecycle

All state is site-local and shared across component copies. New proposal keys use `_ddwa_p3_` and random IDs; existing `_ddwa_p1_` records remain readable; quota keys use `_ddwa_q1_` and fixed per-host/user hashes. Options are not autoloaded. Reads bypass object caches for security state. At most twenty proposals per minute per host/user/site can be created, with atomic budget reservation. Proposals store only the host-approved payload/view and fixed binding/state/result, not raw input or exception bodies.

Confirmation lasts at most 30 minutes from proposal creation. Normal proposal/results retention is one day. Deactivation does not delete data or allow pending writes without an active registered host. There are no automatic cleanup jobs. Hosts may call `$runtime->maintain($host_id, $limit, $cursor)` only from an authorized maintenance lifecycle. Continue through returned cursors until zero; each call scans at most 100 records. Expired ordinary records and expired quotas for that exact host are removed using conditional deletes. Executing/indeterminate records are preserved until reconciled; do not silently discard unresolved outcomes. Other host records and all domain data are preserved, including when other hosts are inactive. There is deliberately no generic all-host uninstall/delete entry point.

## Translation and errors

Use the existing host textdomain and a translator called at output time. `tools/export-host-strings.py <domain> <directory>` in the developer kit exports a literal gettext adapter plus POT, German Du/Sie PO/MO resources for merging into the host catalogs. There is no new component textdomain. English is the fallback when a host or translation is unavailable. Do not cache translated output across hosts/locales.

Own wrapper denials are `WP_Error('rest_forbidden', …, ['status'=>403])`. Input errors use 400, stale/consumed confirmation 409, proposal quota 429, and uncertain/storage errors 503. Native Core or transports may wrap a denial under another error code. An uncertain application returns a `state=indeterminate` result, not a success claim. Observations are optional and data-minimal; the host owns their storage and retention. A read-only domain operation does not promise that Core/transport/audit logs never write.

Maintenance requires a signed-in principal and the additional explicit host callback `maintenance($context)` returning exactly `true`. Without this callback it is denied. The PHP option helpers are not abilities and must not be exposed as an arbitrary option access tool.

A host may supply `requires`, a list selected from `read`, `preview`, `confirmed-apply`, `agent-writes`, `chat-confirmation`. Unknown features and other contract major versions are rejected. Initialization failure removes only known callbacks owned by the failed runtime. One-day retention is an eligibility deadline for maintenance, not an automatic deletion promise; the host must integrate bounded maintenance.


[MCP Adapter and WPVibe: setup and verification limits](TRANSPORTS.md)


Proposal expiry is fixed at creation: 1800 seconds for new proposals in all confirmation modes. Reading, confirming and retries do not renew it. Existing stored deadlines and result retention are unchanged.
