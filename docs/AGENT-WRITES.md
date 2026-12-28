# Agent writes and chat confirmation

[Deutsch](AGENT-WRITES-de.md) · [Documentation](README.md)

## Host policy and trust

An authenticated, explicitly write-authorized assistant may act within delegated permissions. Chat confirmation relies on the assistant asking the user; it is not independent proof of a human click. No WordPress browser cookie or backend visit is needed per change. Elicitation is optional.

Each fixed host write definition selects `confirmation`: `agent` for ordinary changes, `chat` for risky changes, or `browser` for the existing browser-confirmed contract. Omission retains `browser`. The model cannot select or downgrade this policy through tool arguments. The fixed site-option factory accepts the same configuration field.

The host additionally supplies `authorize_agent(name, context)`, returning exactly true only for an explicitly opted-in account and current website. Absence, false or exceptions deny agent-mode operations. Store this opt-in separately and keep it disabled initially. Authentication or an application password does not imply this grant. Existing write/apply/target rights remain required; risky operations also require confirm rights.

## Ordinary changes

The write call creates an immutable proposal with state `confirmed` and no review_url. It changes no domain data. The assistant may immediately call the matching `-apply` using proposal_id and a stable 32-character hexadecimal request_id. No extra confirmation prompt is imposed. These two tool calls preserve revision checks and replay-safe result lookup.

## Risky changes

The initial call returns the exact view, proposal_id, expiry, state `pending` and confirm_token. Show that preview and ask the user in chat. After agreement call `-apply` with proposal_id, one stable request_id and confirm_token. Do not log codes or claim they prove human interaction. If the user declines, do not call apply; the proposal expires after 30 minutes.

Missing, wrong, expired or foreign codes do not change domain data. The code is bound to the exact stored payload, user, website and proposal. Atomic confirmation binds the ensuing application request. After success, retries with the same request_id return the prior result without requiring the code again. A different request_id cannot reuse approval.

## Rights and recovery

Host opt-in, current account rights, exact target rights and domain revision are checked again. Revocation stops subsequent actions. Never automatically create a replacement after uncertainty; query `-result`. Existing commit callbacks must still guarantee an atomic domain revision comparison and reliable receipt. This is not a universal Undo system.

New proposals use a separate storage prefix. A 0.2.0 rollback cannot interpret new agent proposals as browser-approved records. 0.3.0 can read existing browser-only records and retained results under their original bindings and rights.

Prefer MCP or a compatible JSON connector. Native REST DELETE routes may carry inputs in query parameters depending on WordPress; avoid logging confirmation inputs. Test concrete host operations and client versions before enabling access. Registration alone does not prove a specific external client connection works.


## Fixed validity window

New proposals and their confirmation are valid for 30 minutes (1800 seconds) from creation, in browser, agent and chat mode. Reading, confirming or retrying never extends the stored deadline. At the deadline the proposal can no longer be confirmed or applied. Existing proposals keep their original stored expiry, including older 10-minute proposals; expired proposals are not revived. Authorized result lookup and result retention are unchanged.

