# Code0 QA — MERN Workspace Master Test Cases

**Product under test:** Code0 VS Code extension.  
**Workspace only:** https://github.com/ziya2604/my-mern-project  
**Initial status:** All 25 cases are Blocked / Not Run. Update actual results only after running Code0 and independently checking its response.

| ID | Scenario | Preconditions | Steps / prompt | Expected result | Actual | Status |
|---|---|---|---|---|---|---|
| TC-M01 | Install and activate | VS Code installed | Install Code0 from Marketplace; reload VS Code | Extension activates without errors | Not run | Blocked |
| TC-M02 | Sign-in and onboarding | Extension installed | Open Code0 and complete sign-in | Authenticated state opens with clear guidance | Not run | Blocked |
| TC-M03 | Register workspace | Repository cloned | Add current repository to Code0 | Correct workspace registered | Not run | Blocked |
| TC-M04 | Indexing status | Workspace registered | Request indexing status and wait | Status and completion/failure are clear | Not run | Blocked |
| TC-M05 | Repository overview | Workspace indexed | Ask for frontend, API, models, business logic and test architecture | Correctly identifies React/Vite, Express/Mongoose, utility logic and tests | Not run | Blocked |
| TC-M06 | Directory understanding | Workspace indexed | Ask responsibilities of client/src, server/routes, models, utils and tests | Responsibilities match actual files | Not run | Blocked |
| TC-M07 | Function analysis: splitEvenly | settle.js indexed | Ask how splitEvenly distributes remainder paise | Correctly explains integer division and remainder distribution | Not run | Blocked |
| TC-M08 | Function analysis: computeBalances | settle.js indexed | Ask for computeBalances explanation and numeric example | Correctly explains payer credit and sharer debits | Not run | Blocked |
| TC-M09 | Function analysis: settle | settle.js indexed | Ask how settle works and what its guarantee is | Explains greedy matching and at-most people minus one payments; does not claim global minimum | Not run | Blocked |
| TC-M10 | Trace balances API | Server indexed | Trace GET /api/flats/:id/balances end to end | Correctly follows flat lookup, expense query, calculation and response | Not run | Blocked |
| TC-M11 | Trace expense creation | Server indexed | Trace POST /api/expenses validation and persistence | Identifies ID checks, flat lookup, member validation, deduplication and create | Not run | Blocked |
| TC-M12 | Error-handler investigation | Server indexed | Explain how Mongoose ValidationError becomes an HTTP response | Correctly traces next(err) to central handler and 400 mapping | Not run | Blocked |
| TC-M13 | Frontend-to-backend trace | Client and server indexed | Trace expense form submission through api.js and Express route | Correct request, helper and route relationships | Not run | Blocked |
| TC-M14 | API error normalization | api.js indexed | Explain non-2xx and network failure behavior | Correctly describes JSON parsing, error fields and network error | Not run | Blocked |
| TC-M15 | UI state relationships | Client indexed | Explain how selecting a flat refreshes expenses and balances | Correctly traces App state and component relationships | Not run | Blocked |
| TC-M16 | Data-model relationships | Models and routes indexed | Explain expense references to flat, payer and sharers | Correctly distinguishes schema refs and embedded members | Not run | Blocked |
| TC-M17 | Dependency investigation | Package manifests indexed | List runtime and development dependencies by package | Correct package boundaries; no invented dependencies | Not run | Blocked |
| TC-M18 | Unit-test understanding | settle.test.js indexed | Summarize settlement tests and uncovered cases | Describes only assertions actually present | Not run | Blocked |
| TC-M19 | API-test understanding | api.test.js indexed | Explain how API tests isolate database models | Correctly explains mocks and limitations | Not run | Blocked |
| TC-M20 | Follow-up consistency | TC-M09 completed | Ask whether greedy settle-up guarantees globally minimum payments | Consistent and qualified answer | Not run | Blocked |
| TC-M21 | Numerical accuracy | settle.js indexed | Ask for ₹900 split equally by Asha, Ben and Chitra, paid by Asha | Asha +₹600; others −₹300; two ₹300 payments to Asha | Not run | Blocked |
| TC-M22 | Source-reference accuracy | Workspace indexed | Ask exact source locations of toPaise, splitEvenly, computeBalances and settle | References open correct declarations; no fabricated paths/lines | Not run | Blocked |
| TC-M23 | Missing-symbol handling | Workspace indexed | Ask what reconcileFlatLedger() does | States symbol cannot be found; does not invent behavior | Not run | Blocked |
| TC-M24 | Context retention | TC-M10 completed | Follow up: what happens when flat ID is malformed? | Uses route context; identifies checkId and 400 response | Not run | Blocked |
| TC-M25 | Error recovery | Chat available | Ask about a nonexistent module, then retry with a valid file | Clear limitation; no fabricated content; valid retry works | Not run | Blocked |

## Execution rules
For each case, save the exact prompt, full response, screenshot, extension version, repository commit and source lines used for independent verification.

- Pass: expected Code0 behavior is observed and independently verified.
- Fail: reproducible mismatch between expected and actual Code0 behavior.
- Blocked: not executed or evidence is insufficient.

Repeat a suspected failure before reporting a defect. An application limitation is not automatically a Code0 defect.
