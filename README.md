# Code0 VS Code Extension: QA Assessment

Quality assurance assessment of the Code0 VS Code extension, using [FastAPI](https://github.com/fastapi/fastapi) as the test codebase.

## Environment

Windows 11 (10.0.26300), VS Code 1.146.0, extension code0.code0-custom 0.1.0, FastAPI commit a19f8226 (9 December 2026).

## Results

| Status | Count | Test cases |
|---|---:|---|
| Pass | 24 | TC-003, TC-007, TC-008, TC-009, TC-010, TC-011, TC-012, TC-013, TC-014, TC-015, TC-016, TC-017, TC-019, TC-020, TC-021, TC-022, TC-023, TC-024, TC-025, TC-026, TC-027, TC-028, TC-029, TC-030 |
| Fail | 4 | TC-002, TC-004, TC-005, TC-018 |
| Blocked | 16 | TC-001, TC-006, TC-031, TC-032, TC-033, TC-034, TC-035, TC-036, TC-037, TC-038, TC-039, TC-040, TC-041, TC-042, TC-043, TC-044 |
| **Total** | **44** | |

## Defects found

- **BUG-001** (Medium): Source links show raw workspace path and stray bracket
- **BUG-002** (Low): `__init__` is displayed as bold "init"
- **BUG-003** (Medium): Source reference points to the wrong line for the cache check

## Deliverables

| Deliverable | Location |
|---|---|
| Spreadsheet (test cases, coverage, bugs, usage) | [Submission/Code0_QA_Assessment.xlsx](Submission/Code0_QA_Assessment.xlsx) |
| Final report | [Reports/Final_QA_Report.md](Reports/Final_QA_Report.md) |
| Environment and setup | [Reports/Environment_Setup_Report.md](Reports/Environment_Setup_Report.md) |
| Test cases | [Test_Cases/Master_Test_Cases.md](Test_Cases/Master_Test_Cases.md) |
| Coverage matrix | [Reports/Scenario_Coverage_Matrix.md](Reports/Scenario_Coverage_Matrix.md) |
| Bug reports | [Bug_Reports/Bug_Reports.md](Bug_Reports/Bug_Reports.md) |
| Code0 usage reflection | [Reports/Code0_Usage_Reflection.md](Reports/Code0_Usage_Reflection.md) |
| Evidence index | [Reports/Evidence_Index.md](Reports/Evidence_Index.md) |
| Risk assessment | [Reports/Risk_Assessment.md](Reports/Risk_Assessment.md) |

## Reproduce the source checks

```bash
git clone https://github.com/fastapi/fastapi && cd fastapi
git checkout a19f8226
pip install -e . httpx
python ../Verification/verify_fastapi_behaviour.py
```

Adjust the script path to where this repository is. Recorded output: [verification_output.txt](Verification/verification_output.txt).

## Screenshots

![Broken source links](Screenshots/solve-dependencies-signature.png)
![Wrong line reference](Screenshots/cache-use_cache-false.png)
![Dunder name shown in bold](Screenshots/route-construction.png)

## Author

**Harsh Raj**, [Harshsingh904](https://github.com/Harshsingh904)
