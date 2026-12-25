# Questions by topic

[Deutsch](FAQ-de.md) · [Documentation](README.md)

## Setup

### Is this a plugin to activate?

No. It is embedded in a host plugin. Install the host and use its supported interface. Developers copy the matching runtime set and register an adapter.

### Does it need a provider key or a particular AI subscription?

The component itself stores no provider key and creates no account. A chosen external connector has its own account, plan and data-handling requirements.

### Do I need both MCP Adapter and WPVibe?

No. They are separate access paths to native abilities. Test each path you actually use; neither is installed by this component.

## Permissions

### Does enabling the feature grant every action?

No. The host defines separate grants for each operation and phase. New functions should remain off. Discovery flags do not replace account, object or website/network permissions.

### Can a site administrator act across the network?

Not automatically. The host must check the actual network scope and network capability. Site-local configuration and network-wide configuration are different resources.

## Previews and changes

### Does a preview save anything?

A pure preview must not save domain data. A change proposal stores component metadata and is a different operation. A connector or an independent audit logger can still keep its own logs.

### Can the assistant confirm on my behalf?

The host chooses the mode. Delegated ordinary changes need no extra confirmation. Risky delegated changes return a preview and code: the assistant asks in chat and then applies that exact proposal. This trusts the assistant rather than independently proving a human click. The existing browser mode still uses a separate WordPress session. See [Agent writes](AGENT-WRITES.md).

### Are changes automatically rolled back?

No. The host owns transaction boundaries, conditional mutation and recovery evidence. Unknown outcomes are not retried automatically.

## Maintenance and translations

### Is cleanup automatic?

No automatic Cron job is created. Authorized hosts can run bounded maintenance. Ordinary expired records become eligible for removal; unresolved execution/outcome records are preserved for reconciliation.

### Where are translations loaded?

Through the host textdomain, with English source and informal/formal German resources. The exporter supplies entries to merge into the host catalogs; there is no separate component textdomain.
