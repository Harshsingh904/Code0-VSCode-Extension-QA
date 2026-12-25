# Evidence Index

## 1. Purpose

This index maps the currently documented test cases to the screenshot evidence recorded in the repository. It is intended to make evidence gaps visible; it does not imply that missing evidence was captured elsewhere.

## 2. Screenshot inventory

The current assessment records nine screenshots:

| Test case | Screenshot path | Evidence status |
|---|---|---|
| TC-001 | — | No matching screenshot |
| TC-002 | `Screenshots/route-construction.png` | Screenshot recorded |
| TC-003 | `Screenshots/graph-vs-resolution.png` | Screenshot recorded |
| TC-004 | `Screenshots/solve-dependencies-signature.png` | Screenshot recorded |
| TC-005 | `Screenshots/cache-default-example.png` | Screenshot recorded |
| TC-006 | `Screenshots/cache-default-example.png`, `Screenshots/cache-use_cache-false.png` | Partial: reverse-order scenario missing |
| TC-007 | `Screenshots/override-trace.png`, `Screenshots/override-steps.png` | Screenshot recorded |
| TC-008 | `Screenshots/dependency-exception-handling.png` | Screenshot recorded |
| TC-009 | `Screenshots/circular-dependency.png` | Screenshot recorded |
| TC-010–TC-044 | — | No screenshot recorded |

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
