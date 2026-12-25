# Final QA Assessment Report: Code0 VS Code Extension

## Environment

Windows 11 (10.0.26300), VS Code 1.146.0, extension code0.code0-custom 0.1.0, FastAPI commit a19f8226 (9 December 2026). Details: [Environment report](Environment_Setup_Report.md).

## Method

Code0 was asked focused questions about FastAPI. The FastAPI commit was identified afterwards, because the line numbers in Code0's answers match it. Recorded answers for TC-001 to TC-030 were then compared with the FastAPI source and with direct runs of the described behaviour. Those runs test what Code0 claimed; they are not a test of FastAPI or of the extension's interface.

## Results

| Status | Count | Test cases |
|---|---:|---|
| Pass | 24 | TC-003, TC-007, TC-008, TC-009, TC-010, TC-011, TC-012, TC-013, TC-014, TC-015, TC-016, TC-017, TC-019, TC-020, TC-021, TC-022, TC-023, TC-024, TC-025, TC-026, TC-027, TC-028, TC-029, TC-030 |
| Fail | 4 | TC-002, TC-004, TC-005, TC-018 |
| Blocked | 16 | TC-001, TC-006, TC-031, TC-032, TC-033, TC-034, TC-035, TC-036, TC-037, TC-038, TC-039, TC-040, TC-041, TC-042, TC-043, TC-044 |
| **Total** | **44** | |

## Scenario coverage

| Scenario | Test cases | Pass | Fail | Blocked |
|---|---|---:|---:|---:|
| Installation and onboarding | TC-031 to TC-036 | 0 | 0 | 6 |
| Repository understanding | TC-001, TC-038 | 0 | 0 | 2 |
| File and function investigation | TC-004, TC-010 | 1 | 1 | 0 |
| Cross-file and module investigation | TC-002, TC-007, TC-021 | 2 | 1 | 0 |
| Dependency and relationship investigation | TC-009, TC-039, TC-040 | 1 | 0 | 2 |
| Repeated and follow-up questions | TC-003, TC-006, TC-030 | 2 | 0 | 1 |
| Consistency and accuracy against source | TC-005, TC-018, TC-041, TC-044 | 0 | 2 | 2 |
| Error handling and recovery | TC-033, TC-037, TC-042, TC-043 | 0 | 0 | 4 |

## Defects

| ID | Title | Severity |
|---|---|---|
| BUG-001 | Source links show raw workspace path and stray bracket | Medium |
| BUG-002 | `__init__` is displayed as bold "init" | Low |
| BUG-003 | Source reference points to the wrong line for the cache check | Medium |

Details and screenshots: [Bug Reports](../Bug_Reports/Bug_Reports.md).

## Limitations

- Installation, onboarding and error handling of the extension were not executed, so this assessment does not show how Code0 behaves there.
- Full Code0 responses were not kept.

## Conclusion

Code0 was useful for finding and explaining code across a large repository, and most checked claims were correct. Its source references were the weak point: links rendered badly and one pointed to the wrong line, so they should be verified before use.
