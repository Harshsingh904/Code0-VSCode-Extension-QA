# Code0 Bug Reports

## 1. Defects

### BUG-001: Source links show raw workspace path and stray bracket

| Field | Details |
|---|---|
| Type | Defect |
| Environment | Windows 11 (10.0.26300), VS Code 1.146.0, extension code0.code0-custom 0.1.0, FastAPI commit a19f8226 (9 December 2026) |
| Severity | Medium |
| Priority | P2 |
| Description | File references render as a link followed by unformatted path text ending in ")". |
| Steps to reproduce | 1. Open FastAPI in VS Code. 2. Ask Code0 to explain solve_dependencies() with source locations. 3. Inspect the references. |
| Expected result | One clean clickable link to each file and line. |
| Actual result | Raw text such as /Code0_QA_Assessment/fastapi/fastapi/dependencies/utils.py:682) follows the link. |
| Occurrences | Seen in 5 captured responses |

![BUG-001](../Screenshots/solve-dependencies-signature.png)

![BUG-001](../Screenshots/graph-vs-resolution.png)

![BUG-001](../Screenshots/cache-default-example.png)

![BUG-001](../Screenshots/cache-use_cache-false.png)

![BUG-001](../Screenshots/route-construction.png)

### BUG-002: __init__ is displayed as bold "init"

| Field | Details |
|---|---|
| Type | Defect |
| Environment | Windows 11 (10.0.26300), VS Code 1.146.0, extension code0.code0-custom 0.1.0, FastAPI commit a19f8226 (9 December 2026) |
| Severity | Low |
| Priority | P3 |
| Description | Underscores in a method name are treated as Markdown bold, so the name shown is wrong. |
| Steps to reproduce | 1. Open FastAPI in VS Code. 2. Ask Code0 how an APIRoute is constructed. 3. Inspect the constructor references. |
| Expected result | APIRoute.`__init__` |
| Actual result | APIRoute.init, with "init" in bold. |
| Occurrences | Seen twice in 1 captured response |

![BUG-002](../Screenshots/route-construction.png)

### BUG-003: Source reference points to the wrong line for the cache check

| Field | Details |
|---|---|
| Type | Defect |
| Environment | Windows 11 (10.0.26300), VS Code 1.146.0, extension code0.code0-custom 0.1.0, FastAPI commit a19f8226 (9 December 2026) |
| Severity | Medium |
| Priority | P2 |
| Description | Code0 quotes the cache condition and cites utils.py:762, which is inside the recursive solve_dependencies() call. |
| Steps to reproduce | 1. Check out FastAPI a19f8226. 2. Ask Code0 about two identical dependencies where the second uses use_cache=False. 3. Open the line cited for the cache check. |
| Expected result | The reference opens line 775, where the quoted condition is. |
| Actual result | The reference says line 762. Line 762 passes dependency_overrides_provider as an argument. |
| Occurrences | Seen in 1 captured response; checked against source |

![BUG-003](../Screenshots/cache-use_cache-false.png)

## 2. Unconfirmed Observations

| ID | Test case | Observation |
|---|---|---|
| OBS-001 | TC-001 | The first repository overview appeared incomplete with duplicated path references. No screenshot was kept. |
| OBS-002 | TC-005 | An inconsistency was noted about the default computed scope. The full response was not kept. |
| OBS-003 | TC-002 | Code0 asked permission before reading routing.py. This is expected access control, not a defect. |
| OBS-004 | TC-018 | The recorded middleware answer omits ExceptionTelemetryMiddleware and AppBodyLimitMiddleware. No screenshot was kept. |

## 3. Usability Improvements

- Show each source reference once, as a short clickable file and line.

## 4. Feature Requests

- Show which commit an answer's line numbers come from, so they can be checked later.

## 5. Retesting and Regression

No fixed build was available, so no defect has been retested.
