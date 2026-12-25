# Code0 VS Code Extension — QA Assessment

**Assessment:** Frigga Cloud — Software Test Engineer Intern  
**Product under test:** Code0 AI IDE for VS Code  
**QA author:** Harsh Raj ([GitHub](https://github.com/Harshsingh904))

This repository contains the QA planning, test documentation, reports, and supporting material prepared for the Code0 assessment.

## Start here

The current assessment workspace is the [Flat Bills Splitter MERN project](https://github.com/ziya2604/my-mern-project). It is used as a codebase for evaluating Code0's repository understanding, code navigation, reasoning, and response accuracy.

### MERN assessment documents

| Document | Purpose |
|---|---|
| [Final QA Report](MERN_Assessment/Final_QA_Report.md) | Assessment summary and current execution status |
| [Master Test Cases](MERN_Assessment/Master_Test_Cases.md) | 25 planned test cases with expected behavior |
| [Scenario Coverage Matrix](MERN_Assessment/Scenario_Coverage_Matrix.md) | Coverage across product and code-understanding scenarios |
| [Environment Setup Report](MERN_Assessment/Environment_Setup_Report.md) | Workspace and test environment details |
| [Code0 Usage Reflection](MERN_Assessment/Code0_Usage_Reflection.md) | Usage notes and evaluation approach |
| [Bug Reports](MERN_Assessment/Bug_Reports.md) | Recorded issues and reporting status |
| [Evidence Index](MERN_Assessment/Evidence_Index.md) | Evidence references and availability |\n| [Runtime Validation Log](MERN_Assessment/Runtime_Validation_Log.md) | Verified local test/build results and database limitation |

The original assessment workbook is available at [Submission/Code0_QA_Assessment.xlsx](Submission/Code0_QA_Assessment.xlsx).

## Execution status and evidence integrity

The MERN test cases are a **test plan**, not a claim that all 25 cases have passed. Each case must be executed in Code0, its response independently checked against the repository, and supporting evidence recorded before its status is changed from **Blocked / Not Run**. Supporting checks of the sample application's backend test suite, frontend build, and initial UI load are recorded separately in the Runtime Validation Log; they are not CodeZero test passes.

No unverified Code0 behavior, pass result, defect, or screenshot is presented as observed evidence. Where execution has not been completed, the documents should be read as planned coverage and expected results.

## Repository structure

- `MERN_Assessment/` — current MERN-specific reports and test plan
- `Test_Cases/`, `Bug_Reports/`, `Reports/` — original assessment material
- `Submission/` — assessment workbook
- `Screenshots/` — screenshots retained from the original assessment
- `Verification/` — verification artifacts for the original FastAPI assessment

The earlier FastAPI assessment material is retained for traceability and is **not** counted as MERN execution evidence.

## Reference workspace

[ziya2604/my-mern-project](https://github.com/ziya2604/my-mern-project)

[CodeZero AI IDE — VS Code Marketplace](https://marketplace.visualstudio.com/items?itemName=frigga.code0)
