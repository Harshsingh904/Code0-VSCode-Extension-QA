# Code0 Usage Reflection — MERN Workspace

The examples below are planned prompts, not claims that interactions have already occurred. Complete the observed response and verification notes after running Code0.

| # | Planned task and prompt | Expected result | Independent verification |
|---|---|---|---|
| 1 | “Explain settle() in server/utils/settle.js. Walk through an example and state whether it guarantees globally minimum payments.” | Explains greedy debtor-creditor matching and qualifies its guarantee | Inspect server/utils/settle.js and its unit tests |
| 2 | “Trace POST /api/expenses from the Express route through the Mongoose model, including validation and errors.” | Identifies route validation, flat/member checks, model creation and central handler | Compare server/routes/expenses.js, server/models/Expense.js and server/app.js |
| 3 | “How does the expense form submit an expense and refresh the UI? Trace components, API helper and server route.” | Correctly follows UI state, client API helper and backend route | Inspect App.jsx, ExpenseForm.jsx, api.js and expenses route |
| 4 | “For a ₹900 grocery bill paid by Asha and shared equally by Asha, Ben and Chitra, calculate balances and settle-up payments.” | Asha +₹600; Ben −₹300; Chitra −₹300; two ₹300 payments to Asha | Calculate independently and compare with settlement utility |
| 5 | “What do settlement and API tests cover? Identify limitations without assuming tests that are not present.” | Distinguishes unit and mocked API tests; does not overstate coverage | Read server/tests/settle.test.js and server/tests/api.test.js |

## Interaction log to complete

| Field | Record |
|---|---|
| Date/time | Pending |
| Code0 extension ID/version | Verify in VS Code |
| Repository commit | Record git rev-parse HEAD |
| Full prompt and response | Save in evidence |
| Independent source check | Exact file and line |
| Outcome | Pass / Partial / Fail / Blocked |

After execution, reflect on answer accuracy, missed context, source-link reliability, follow-up usefulness and corrections needed. Do not write a conclusion before testing.
