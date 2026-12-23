# Code0 VS Code Extension — QA Assessment

This repository contains the Quality Assurance assessment of the **Code0 VS Code extension** by Frigga Cloud Labs. The assessment used the FastAPI open-source repository as a codebase for investigating Code0's repository understanding and code-analysis capabilities.

## Assessment environment

| Item | Details |
|---|---|
| Extension | Code0 0.1.0 |
| Extension ID | `code0.code0-custom` |
| IDE | Visual Studio Code 1.146.0 |
| Operating system | Windows 11 Home Single Language (64-bit) |
| Reference repository | [fastapi/fastapi](https://github.com/fastapi/fastapi) |

## Test coverage and status

A total of **30 test cases** were documented. Statuses below reflect the current assessment records.

| Status | Count | Test cases |
|---|---:|---|
| PASS | 23 | TC-007, TC-009–TC-030 |
| PASS — Preliminary | 3 | TC-002, TC-003, TC-008 |
| NEEDS INVESTIGATION | 3 | TC-001, TC-004, TC-005 |
| NOT EVALUATED | 1 | TC-006 |
| **Total** | **30** | |

**Interpretation:** PASS means the recorded Code0 explanation was reviewed against relevant source code and/or repository tests. It does not mean that every scenario was independently executed at runtime. The assessment primarily evaluates Code0-assisted source investigation and response quality; it is not a report of a full FastAPI test-suite run.

## Repository guide

| Deliverable | Location |
|---|---|
| Final assessment and conclusion | [Reports/Final_QA_Report.md](Reports/Final_QA_Report.md) |
| Environment and setup details | [Reports/Environment_Setup_Report.md](Reports/Environment_Setup_Report.md) |
| Scenario coverage matrix | [Reports/Scenario_Coverage_Matrix.md](Reports/Scenario_Coverage_Matrix.md) |
| Evidence index and gaps | [Reports/Evidence_Index.md](Reports/Evidence_Index.md) |
| Risk assessment and follow-up | [Reports/Risk_Assessment.md](Reports/Risk_Assessment.md) |
| Master test cases | [Test_Cases/Master_Test_Cases.md](Test_Cases/Master_Test_Cases.md) |
| Bug reports and unconfirmed observations | [Bug_Reports/Bug_Reports.md](Bug_Reports/Bug_Reports.md) |
| Code0 usage reflection | [Reports/Code0_Usage_Reflection.md](Reports/Code0_Usage_Reflection.md) |
| Selected screenshots | [Screenshots/](Screenshots/) |

## Defect summary

No confirmed Code0 defects were established from the available evidence. Three observations remain documented for investigation; they are not presented as confirmed bugs. See [Bug_Reports/Bug_Reports.md](Bug_Reports/Bug_Reports.md).

## Assessment limitations

- Not all scenarios were independently executed as runtime tests.
- TC-006 remains not evaluated because its response was not available for review.
- TC-001, TC-004, and TC-005 require further investigation.
- Three cases have preliminary PASS status and need stronger verification.
- Screenshots are available for selected cases only; the evidence index identifies captured and uncaptured cases.
- AI-generated explanations were treated as claims to verify, not as authoritative evidence by themselves.

## Author

**Harsh Raj**  
GitHub: [Harshsingh904](https://github.com/Harshsingh904)
