# Code0 Bug Reports

## 1. Overview

This document records defects identified during the evaluation of the Code0 VS Code extension using the FastAPI GitHub repository.

Defects are reported only when unexpected behavior is reproducible and supported by sufficient evidence.

## 2. Defects

### BUG-001: Source links show raw workspace path and stray bracket in chat replies

| Field | Details |
|---|---|
| Type | Defect (candidate until reproduced) |
| Description | File references render as a link followed by unformatted path text ending in ")". |
| Environment | Windows 11 (10.0.26300), VS Code 1.146.0, extension code0.code0-custom 0.1.0 (to be confirmed), repository fastapi/fastapi |
| Steps to Reproduce | 1. Open the FastAPI repository. 2. In Code0 chat, ask it to explain `solve_dependencies()` with source locations. 3. Inspect the file references. |
| Expected Result | Each reference is one clean clickable link to the file and line. |
| Actual Result | Text such as `/Code0_QA_Assessment/fastapi/fastapi/dependencies/utils.py:682)` follows the link. |
| Severity / Priority | Medium / P2 (proposed) |
| Reproduced |  of 3 attempts |
| Evidence | ![BUG-001](../Screenshots/solve-dependencies-signature.png) |

### BUG-002: Dunder method name `__init__` displayed as bold "init"

| Field | Details |
|---|---|
| Type | Defect (candidate until reproduced) |
| Description | Underscores in a method name are treated as Markdown bold, so the name shown is wrong. |
| Environment | Windows 11 (10.0.26300), VS Code 1.146.0, extension code0.code0-custom 0.1.0 (to be confirmed), repository fastapi/fastapi |
| Steps to Reproduce | 1. Open the FastAPI repository. 2. Ask Code0 how an `APIRoute` is constructed. 3. Inspect the constructor references. |
| Expected Result | The reference reads `APIRoute.__init__`. |
| Actual Result | The reference reads `APIRoute.init`, with "init" in bold. |
| Severity / Priority | Low / P3 (proposed) |
| Reproduced |  of 3 attempts |
| Evidence | ![BUG-002](../Screenshots/route-construction.png) |

## 3. Observations Requiring Further Investigation

| Observation ID | Related Test Case | Observation | Current Status |
|---|---|---|---|
| OBS-001 | TC-001 | Initial repository overview response appeared incomplete and contained duplicated or inconsistent path references. | Needs Investigation |
| OBS-002 | TC-004 | Some function-level explanations required additional source-reference verification. | Needs Investigation |
| OBS-003 | TC-005 | Dependency caching explanation required clarification regarding cache keys and `use_cache` behavior. | Reviewed during TC-030 audit |

## 4. Bug Classification

The following criteria will be used if a defect is confirmed:

- **Critical:** Prevents the extension from functioning or causes major data loss.
- **High:** A major feature fails or produces consistently incorrect results.
- **Medium:** A feature works inconsistently or produces misleading results with a workaround.
- **Low:** Minor usability, formatting, or presentation issue.

Priority will be assigned separately based on the impact and urgency of fixing the defect.

## 5. Conclusion

Two display defects are visible in the captured evidence (BUG-001, BUG-002). Reproduction results are recorded in each report.
