# Connections and diagnostics

[Deutsch](TRANSPORTS-de.md) · [Documentation](README.md)

## Choose the access path

The component registers native WordPress abilities. **WPVibe** and the official **MCP Adapter** are separate access paths. Neither is bundled, installed or connected by the component. The component itself does not hold a provider key or open an external connection.

| Access path | What to set up | Where the connection goes |
| --- | --- | --- |
| WPVibe | WPVibe account, supported AI client, site authorization and the separate `vibe-ai` plugin for its ability tools | Through the WPVibe service to the site's REST API |
| Official MCP Adapter | Separate adapter plugin and an appropriately authenticated MCP client | To the adapter endpoint on the WordPress site |
| Native WordPress REST | An authenticated client that supports the actual ability schema and method | To the site's native abilities API |

Use the [WPVibe connection guide](https://wpvibe.ai/docs/connect-a-wordpress-site/) and the [official MCP Adapter documentation](https://github.com/WordPress/mcp-adapter). Follow the actual connector's authentication requirements. WordPress application passwords carry the permissions of their WordPress user, not those of whichever browser happens to be open.

## WPVibe: a first read

1. Install the separate plugin listed as Vibe AI (`vibe-ai`) on the designated website.
2. Use its connectivity check, add WPVibe to the intended AI client and sign in to the WPVibe account.
3. Ask the client to connect the exact site URL. Open the returned WordPress authorization link personally and approve the connection as the intended WordPress user.
4. Verify the site identity, then explicitly enable the intended read grant in the host plugin.
5. Discover the host ability, inspect its input schema and execute that read only. Show the real tool result. Test revocation on a separate test website.

The cloud service needs an accessible HTTPS website. A private `.local` installation needs a deliberately prepared public test address; the component does not create one. Review the external service's data handling and permissions. The host's read setting does not restrict every other WPVibe tool.

## Official MCP Adapter

The default endpoint is `/wp-json/mcp/mcp-adapter-default-server`; use `rest_url('mcp/mcp-adapter-default-server')` for the actual permalink configuration. A standard endpoint address does not prove that the route is loaded or reachable.

MCP uses JSON-RPC `tools/list` and `tools/call`. Discover the actual tool names and negotiate the protocol version returned by the server. Native REST GET/POST/DELETE annotations are not the HTTP methods of MCP tool calls. Inspect the result body: a valid HTTP 200 JSON-RPC response can contain a tool-level error.

A separate WPVibe connection does not require the official adapter to be installed as well. Test both separately when both are supported by the host.

## Exposure is not authorization

Set `rest` and `mcp` deliberately for each host function. Filters can alter the registered metadata. An explicit `meta.mcp.public` takes precedence; otherwise the general `public` flag is used. Malformed MCP metadata fails closed.

WPVibe visibility follows the union of REST-visible and MCP-visible abilities. Therefore `mcp=false` with `rest=true` does not hide an ability from WPVibe. Changing visibility never grants execution; the wrapper still checks host opt-in, current account and concrete object/context rights.

## Local diagnostics

`$runtime->integration_status($host_id)` requires a signed-in user and the host's explicit `diagnostics($context)` callback returning exactly `true`. It returns only that host's catalog and local facts, without contacting providers or returning credentials.

- `rest` and `mcp` in each catalog entry are the host declarations.
- `effective_exposure` reports actual registration and filtered REST/MCP/WPVibe metadata for each route, including conflicts and replaced registry objects.
- `grants` reflects the coarse host gate. It does not replace the target-object check during execution.
- Plugin load status and a standard endpoint are local hints. `cloud_connection_verified` remains `false`: a local PHP check cannot verify a remote account connection.

## What the local checks establish

The runtime has been checked with original MCP Adapter 0.7.2 and WPVibe 1.25.0 on WordPress 7.2, including authenticated HTTP reads and host revocation. Earlier integration checks cover the implemented proposal/confirmation/application protocol in isolated fixtures. These are bounded test results, not compatibility guarantees for every client, network or host operation. Retest the actual integration and supported platform versions.

## Confirmed changes and activity

The host fixes agent, chat or browser mode per operation. Explicitly authorized agent changes need no extra prompt; risky chat changes require the exact preview and agreement before using confirm_token. Browser mode uses review_url and a separate cookie-authenticated review. A transport connection alone does not enable writes or the additional agent grant. Preserve proposal_id and request_id across transports and keep the original 30-minute deadline. See [Agent writes](AGENT-WRITES.md) and [technical contract](INTEGRATION.md).

The optional sample activity callback stores at most 200 minimal events after opt-in and displays only the last 90 days. No inputs or credentials. Removal happens on the next recorded event or explicit maintenance, not automatically on a timer. It is not a complete, concurrent-write-safe or tamper-proof audit log. Its storage and retention belong to the host.

