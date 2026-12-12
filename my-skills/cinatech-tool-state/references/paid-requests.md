# Paid request procedure

Reference for every CinaTech hub that spends money or credits (image, video, voice, sound, cloud lip-sync, cloud upscaling, any paid publish or storage). Follow it strictly, step by step. Only the coordinator writes `state/requests.csv`, `state/cost.csv` and `state/events.jsonl`, through the `request` and `row` commands of `state_check.py` (see the command list in `../SKILL.md`). The tool enforces the state machine below: it refuses a new request for a clip that has an open or `UNKNOWN` one, refuses a repeated `request_key` without the owner's approval, and lets only the owner close an `UNKNOWN` request as `NOT_RECEIVED`. A worker prepares the request and reports; it does not submit on its own record-keeping.

## What this procedure does and does not guarantee

- It makes a double payment very unlikely.
- It does **not** guarantee "exactly once". No script and no skill text can: that would need an idempotency key from the service, and none of the three services in use (Higgsfield, Vivix, ElevenLabs) has a documented one that the design has seen.
- Reconciliation status: the Higgsfield MCP connection shows tools for listing generations and transactions, but this reconciliation path has not been run or tested. For Vivix and ElevenLabs the reconciliation method is `UNVERIFIED`.

## Rules that always hold

1. No automatic paid retry. Ever.
2. Decision 4 (permission to spend) covers exactly one request. Each attempt has a new `intent_id` and a new decision 4.
3. Free cloud work still needs decision 3 (permission to send out).
4. An estimate is shown to the owner before every spend. A skill that says "do not fetch an estimate" is overruled by the hub.
5. Before any spend, re-read the capability and the price of that exact route (model, interface, mode, resolution).
6. A service outage is not a quality failure. After two quality rejections of the same clip, the shot goes back to `cinatech-02-route` for redesign.

## State machine

```
RESERVED -> SUBMITTING -> SUBMITTED -> DONE ------------> SETTLED
                |             |
                |             +-----> FAILED_SERVICE ---> SETTLED
                |
                +--(no answer, or agent stopped)--> read as UNKNOWN at next session start
                                                     |
                     found in account history -------+--> SUBMITTED (continue at step 8)
                     not found ----------------------+--> owner decides; request stays closed
                                                          to resubmission
```

| State | Meaning | Allowed next |
|---|---|---|
| `RESERVED` | intent recorded, amount deducted from remaining budget, nothing sent | `SUBMITTING` (or cancelled by the owner, reservation released) |
| `SUBMITTING` | saved to disk just before sending | `SUBMITTED`; otherwise read as `UNKNOWN` |
| `SUBMITTED` | service answered with a job ID | `DONE`, `FAILED_SERVICE` |
| `UNKNOWN` | a `SUBMITTING` row found at a later session start: we do not know whether the service took it | `SUBMITTED` after reconciliation, or an owner decision |
| `DONE` | job finished and the result was fetched | `SETTLED` |
| `FAILED_SERVICE` | the service reported failure | `SETTLED` (with the real charge, possibly zero) |
| `SETTLED` | real amount taken from the account history; extra reservation released | terminal |
| `CANCELLED` | the owner cancelled a `RESERVED` intent before anything was sent | terminal |
| `NOT_RECEIVED` | the owner declared that an `UNKNOWN` request never reached the service | terminal; a resend is a new intent |

## Procedure

| # | Action | Record |
|---|---|---|
| 1 | FilmGuard Gate B for that exact clip. | `events.jsonl` |
| 2 | Get the cost estimate from the tool of that same interface. | `estimate` |
| 3 | Ask the owner for decision 3 (send: service, data type, files) and decision 4 (spend: `intent_id`, estimated amount, ceiling). | `permissions` |
| 4 | Create `intent_id` (one purchase intent) and `request_key` (hash of model, mode, prompt and input hashes). | `requests.csv`, state `RESERVED`; the amount is deducted from the remaining budget |
| 5 | Change the state to `SUBMITTING` and save the file **before** sending. | `requests.csv` |
| 6 | Send the request. Once. | none |
| 7a | An answer with an ID arrived. | `job_id`, state `SUBMITTED` |
| 7b | No answer arrived, or the agent stopped. | state stays `SUBMITTING`; at the next session start it is read as `UNKNOWN` |
| 8 | Follow that same `job_id` to the end. Never send a second request to "check". | `DONE` or `FAILED_SERVICE` |
| 9 | Settle: take the real amount from the account history. | `SETTLED`, `actual`; extra reservation is released |
| 10 | Technical review (decision 1, by a reviewer who did not make it) and artistic choice (decision 2). | `takes` |

Before step 4, check `requests.csv` for an open row with the same `request_key`. If one exists in `RESERVED`, `SUBMITTING`, `SUBMITTED` or `UNKNOWN`, stop: do not create a second row for the same request.

## The UNKNOWN rule

When the service may have taken the request but no ID reached us:

1. Resubmission is blocked. The reservation is **not** released.
2. The coordinator reads the generation history and the transaction history of that same account and looks for a job with the same time, model and inputs.
3. If found: record the `job_id` and continue from step 8.
4. If not found: report the result to the owner. Only the owner can say "it did not arrive, send it again". That is a new `intent_id` and a new decision 4.

An `UNKNOWN` request never produces an automatic reorder. `cinatech-00-studio` lists every `UNKNOWN` request at session start, and no hub that spends may start while one is undecided for the same clip.

## Retries

- Every retry: new `intent_id`, new decision 4, new estimate.
- Service failure (`FAILED_SERVICE`) does not count toward the two quality rejections.
- After two quality rejections of one clip: stop, return the shot to `cinatech-02-route`.

## Recovery of the files

- `requests.csv` damaged: reconcile by hand against the account history; do not guess rows.
- `cost.csv` damaged: rebuild it from `requests.csv` (`SETTLED` rows only).
- Never write secrets (API keys, tokens, account passwords) into any of these files.
