# Host integration and acceptance

[Deutsch](HOST-ACCEPTANCE-de.md) · [Documentation](README.md)

The component supplies registration, strict schemas, repeated access checks, pure-preview handling, proposal binding, browser confirmation, single-use application, reconciliation and bounded maintenance. The host supplies the actual supported actions. Embedding the component does not automatically make every admin screen or WordPress function callable.

## Inventory functions before implementation

For each host function, record the native name, purpose, read/preview/write mode, exact allowed fields, target, required capabilities, supported site/network scope and side effects. Include existing settings, content actions and relevant lifecycle operations; a justified exclusion must be explicit. Keep this inventory with the host's internal project records, outside public packages. Do not equate unrestricted SQL, file or PHP access with a complete domain integration.

Use a separate read ability for explanations/status. A pure preview calculates the prospective result without changing domain state. A write ability creates a proposal; the runtime adds application and result routes. For multiple objects, the host defines whether the operation is atomic or exposes separately confirmed operations. Never promise rollback or all-or-nothing behavior for an unproven multi-step service.

## Choose the storage adapter

| Domain change | Integration |
| --- | --- |
| One existing site option, no required save hooks | Optional fixed [settings factory](SETTINGS-ADAPTER.md) |
| Network settings | Custom contract with explicit network authority and transaction/revision handling |
| Posts, taxonomy or several database rows | Existing domain service plus suitable transaction/locking and durable result evidence |
| Files or external services | Domain-specific idempotency keys and authoritative reconciliation; do not retry an uncertain effect |
| Plugin installation, access grants or credentials | Separate narrowly scoped domain design and explicit acceptance |

## Implement the complete lifecycle

1. Register the host before `plugins_loaded`, with feature requirements and a translator. Preserve normal host operation if native abilities or a connector are absent.
2. Implement opt-in and separate phase grants. The server checks coarse capabilities and the exact object/site/network before calling domain callbacks. Recheck at the actual mutation. Existing permissions remain authoritative.
3. Validate input, persist only allowlisted non-secret payload, and display exact old/new values, effects and warnings. Revision covers every dependency affecting the change.
4. Return the review link to the user. The same account must review it in a human-controlled WordPress cookie session. Never implement confirmation as an ability, a tool boolean or a connector self-approval.
5. Retain the same `request_id` through application and retries. The host conditionally mutates the domain and saves durable evidence together. Uncertain outcomes are reconciled without repeating the mutation.
6. Integrate bounded host maintenance with an explicit maintenance gate. Preserve unresolved executions. Document deactivation/uninstall and receipt retention; shared state of other hosts must survive.
7. Merge English, German Du and German Sie strings into the host domain. Keep diagnostics and optional activity storage data-minimal.

## Local registration check

Provide the optional host `diagnostics` callback for authorized administrators, then run:

```sh
wp --user=<authorized-id> eval-file /path/to/component/tools/check-host.php <host-id>
```

This inspects local owned registration, effective exposure and coarse grants. It does not execute domain functions, approve proposals, test target rights, connect accounts or prove cloud connectivity. Empty/conflicting registrations and unauthorized diagnostic access fail. Default-off grants can be correct; they are reported rather than silently enabled.

## Acceptance cases per operation

| Area | Required evidence |
| --- | --- |
| Registration | Exact names/schemas; correct REST/MCP visibility; missing API/connector; duplicate registrations; mixed component copies |
| Access | Anonymous and ungranted accounts denied; own/foreign object; revoked role/grant; distinct sites and networks; direct wrapped callback |
| Preview | Expected values and effects; no domain/proposal writes; secret fields absent |
| Proposal | No domain mutation; immutable correct binding; stale state/expiry; bounded payload/rate; new schema rejects unknown fields |
| Confirmation | Real cookie session and CSRF; consent not preselected; cancel, replay and wrong account denied; application password alone cannot confirm |
| Application | Exact confirmed proposal only; conditional comparison; fresh access; concurrent calls produce at most one mutation; request-key replay returns prior result |
| Failure | Process interruption before/after domain effect; durable proof or explicit uncertainty; no automatic retry; no raw errors/secrets |
| Lifecycle | Bounded cleanup, unresolved outcomes retained, other hosts untouched; deactivation/uninstall behavior; locale changes |
| Transport | Native route plus real MCP/WPVibe dispatch, including proposal→browser confirmation→apply→result and cross-transport retries |
| Package | Exact final host ZIP, required assets/catalogs and component hashes; PCP and manual security/performance review |

For connector tests, require the exact ability schema and show the actual result. Do not let broad generic tools substitute for a missing domain ability. A connector may offer tools beyond the host's grant. Test the specific client's rendering of `review_url` and return to the same proposal/request after confirmation.

Record component/core/PHP/connector versions, actual test environments and operation-specific gaps. A passed shared-component suite does not replace acceptance of a host's domain commit, cache behavior or external effects. Future Core MCP packaging can replace the transport installation step once available; it cannot replace host definitions, permissions or authentication.
