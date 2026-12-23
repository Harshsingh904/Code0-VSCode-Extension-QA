# Evidence Index

## 1. Purpose

This index maps the currently documented test cases to the screenshot evidence recorded in the repository. It is intended to make evidence gaps visible; it does not imply that missing evidence was captured elsewhere.

## 2. Screenshot inventory

The current assessment records nine screenshots:

| Test case | Screenshot path | Evidence status |
|---|---|---|
| TC-001 | `Screenshots/TC-001.png` | Screenshot recorded |
| TC-002 | `Screenshots/TC-002.png` | Screenshot recorded |
| TC-003 | `Screenshots/TC-003.png` | Screenshot recorded |
| TC-004 | `Screenshots/TC-004.png` | Screenshot recorded |
| TC-005 | `Screenshots/TC-005.png` | Screenshot recorded |
| TC-006 | — | No screenshot recorded; case not evaluated |
| TC-007 | `Screenshots/TC-007.png` | Screenshot recorded |
| TC-008 | `Screenshots/TC-008.png` | Screenshot recorded |
| TC-009 | `Screenshots/TC-009.png` | Screenshot recorded |
| TC-010 | `Screenshots/TC-010.png` | Screenshot recorded |
| TC-011–TC-030 | — | No screenshot recorded in the current inventory |

## 3. Evidence interpretation

- A screenshot supports the record of an interaction; it does not independently prove every technical claim in the response.
- Source-code review and inspection of test files should be described as review/inspection, not as test execution.
- A missing screenshot does not prove that no investigation occurred. It means the repository currently has no screenshot evidence indexed for that case.
- Do not add fabricated screenshots, timestamps, logs, or execution results to fill evidence gaps.

## 4. Recommended evidence capture format

When repeating or extending a test, record:

| Field | What to capture |
|---|---|
| Test case ID | Existing ID from the master test-case document |
| Date and environment | Actual date, VS Code version, extension version, OS |
| Prompt | Exact question sent to Code0 |
| Response | Full response or a concise, faithful excerpt |
| Source verification | Repository path, symbol, and relevant line range checked |
| Outcome | Expected vs. observed behavior |
| Evidence | Screenshot or reproducible artifact filename |
| Limitations | Any missing steps, permissions, setup issues, or uncertainty |

Only complete these fields with information actually observed during the test.
