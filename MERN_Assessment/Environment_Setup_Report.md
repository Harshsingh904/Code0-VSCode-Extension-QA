# Environment and Setup Report — MERN Workspace

## Objective
Evaluate CodeZero's repository understanding, source navigation, accuracy, consistency and usability. The Flat Bills Splitter is the workspace only, not the QA target.

## Selected repository
- Project: Flat Bills Splitter
- URL: https://github.com/ziya2604/my-mern-project
- Branch: main
- Stack recorded in the assessment plan: MongoDB, Mongoose, Express.js, React 18, Vite, Node.js, Jest and Supertest

## Environment

The following CodeZero details were confirmed during setup for this assessment:

| Component | Recorded value |
|---|---|
| Operating system | Windows (user environment) |
| Editor | Visual Studio Code |
| Extension | CodeZero AI IDE |
| Publisher | Frigga Labs |
| Extension ID | frigga.code0 |
| Extension version | 2.3.9 |
| Authentication | Browser-to-VS Code sign-in handoff completed |

Record the exact VS Code version, Windows build, and repository commit used during the actual test run. Do not reuse environment values from the earlier FastAPI assessment.

## Setup procedure
1. Clone: `git clone https://github.com/ziya2604/my-mern-project`
2. Open the repository root in VS Code.
3. Install/enable CodeZero AI IDE from the official Marketplace listing.
4. Complete sign-in and onboarding.
5. Add or index the repository in CodeZero, if required.
6. Record the exact extension version, indexing state and permission prompts.
7. Run prompts in Master_Test_Cases.md and save full responses.
8. Verify each answer against source and tests.

## Source map for independent verification

| Area | Files | Verify |
|---|---|---|
| App and middleware | server/app.js, server/server.js | Middleware, routes, errors, startup |
| Flat API | server/routes/flats.js | Members, balances, settlements |
| Expense API | server/routes/expenses.js | Validation, membership, list/delete |
| Models | server/models/Flat.js, server/models/Expense.js | Schema fields and validation |
| Business logic | server/utils/settle.js | Paise, splits, balances, greedy settle-up |
| Frontend API | client/src/api.js | Fetch wrapper and error normalization |
| UI state | client/src/App.jsx | Loading, selected flat, refresh |
| Components | client/src/components/ | Forms, list, picker, balances |
| Tests | server/tests/ | Unit and mocked API assertions |

## Execution status
CodeZero has been installed and signed in, but the MERN-specific test cases have not yet been executed and independently verified in this assessment cycle. This report records setup information and a verification plan; it is not proof that CodeZero has indexed or successfully analyzed the MERN workspace.

All MERN cases remain Blocked / Not Run until the interactive extension session is completed and evidence is captured.
