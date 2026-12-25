# Environment and Setup Report — MERN Workspace

## Objective
Evaluate Code0's repository understanding, source navigation, accuracy, consistency and usability. The Flat Bills Splitter is the workspace only, not the QA target.

## Selected repository
- Project: Flat Bills Splitter
- URL: https://github.com/ziya2604/my-mern-project
- Branch: main
- Stack: MongoDB, Mongoose, Express.js, React 18, Vite, Node.js, Jest and Supertest

## Environment recorded previously
Recheck these values in VS Code before this MERN test cycle.

| Component | Recorded value |
|---|---|
| OS | Windows 11 Home Single Language |
| OS build | 10.0.26300 |
| Architecture | 64-bit |
| Editor | Visual Studio Code 1.146.0 x64 |
| Previously recorded extension ID | code0.code0-custom |
| Previously recorded extension version | 0.1.0 |

The assessment email links to Marketplace item frigga.code0. Confirm the installed extension ID and version in the Extensions panel; do not assume the previously recorded ID is the Marketplace ID.

## Setup procedure
1. Clone: git clone https://github.com/ziya2604/my-mern-project
2. Open the repository root in VS Code.
3. Install/enable Code0 from the official Marketplace listing.
4. Complete sign-in and onboarding.
5. Add or index the repository in Code0, if required.
6. Record exact extension version, indexing state and permission prompts.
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
This is a setup plan, not proof that Code0 has already been tested with this MERN workspace. All MERN cases remain Blocked / Not Run until the interactive extension session is completed and evidence is captured.
