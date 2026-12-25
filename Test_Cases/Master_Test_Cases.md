# Code0 QA Assessment - Master Test Cases

# Status Key

Pass, Fail or Blocked. "Independent Check" records a comparison with FastAPI commit a19f8226 (9 December 2026), by reading source or running [the verification script](../Verification/verify_fastapi_behaviour.py). It checks the recorded summary and screenshots; full Code0 responses were not kept. TC-031 to TC-044 were not executed.

## TC-001: Repository Understanding

| Field | Details |
|---|---|
| Test Case ID | TC-001 |
| Test Scenario | Verify Code0's ability to understand the overall repository structure and architecture |
| Test Category | Repository Understanding |
| Preconditions | FastAPI repository cloned and opened in VS Code; Code0 extension available |
| Test Steps | 1. Open the FastAPI repository in VS Code. 2. Ask Code0 to analyze the repository structure and explain its major components. 3. Review the response for completeness, accuracy, and relevant source references. |
| Expected Result | Code0 should provide a clear overview of the repository, identify major components, explain their responsibilities, and provide relevant source references. |
| Actual Result | Code0 returned a partially truncated response with duplicated request-pipeline information and inconsistent or malformed file paths. |
| Status | Blocked |
| Independent Check | No screenshot of this response was kept, so the truncation and duplication cannot be re-checked. |
| Evidence | Not captured |
| Remarks | The initial response showed potential issues with completeness and path formatting. These observations have not been confirmed as reproducible defects. |

---

## TC-002: Cross-File Dependency Investigation

| Field | Details |
|---|---|
| Test Case ID | TC-002 |
| Test Scenario | Verify Code0's ability to trace dependency relationships across multiple source files |
| Test Category | Cross-File Code Navigation |
| Preconditions | FastAPI repository opened in VS Code; Code0 available |
| Test Steps | 1. Ask Code0 to trace how FastAPI builds and resolves dependencies. 2. Observe whether it identifies relevant functions across files. 3. Review the dependency execution flow and source references. |
| Expected Result | Code0 should identify the relevant functions, explain their relationships, trace the flow across files, and provide accurate source references. |
| Actual Result | Code0 requested permission to read `routing.py`. After permission was granted, it explained the route initialization and request-time dependency resolution flow, including `APIRoute`, `get_dependant()`, and `solve_dependencies()`. |
| Status | Fail |
| Independent Check | Traced flow matches the source. References render incorrectly in the evidence (BUG-001, BUG-002). |
| Evidence | Screenshots/route-construction.png |
| Remarks | Permission request was expected access-control behavior, not a defect. Exact source references should be checked before finalizing. |

---

## TC-003: Follow-up Question Consistency

| Field | Details |
|---|---|
| Test Case ID | TC-003 |
| Test Scenario | Verify consistency when explaining related dependency functions across follow-up questions |
| Test Category | Context Retention and Consistency |
| Preconditions | FastAPI repository open; initial dependency investigation completed |
| Test Steps | 1. Ask Code0 about `get_dependant()`. 2. Ask a follow-up about `solve_dependencies()`. 3. Compare the explanations and their responsibilities. |
| Expected Result | Code0 should consistently distinguish dependency graph construction from request-time dependency resolution. |
| Actual Result | Code0 explained that `get_dependant()` builds the dependency graph and `solve_dependencies()` resolves it for incoming requests. |
| Status | Pass |
| Independent Check | Source: get_dependant builds the graph (utils.py:305); solve_dependencies resolves it (utils.py:682). Link rendering issue visible (BUG-001). |
| Evidence | Screenshots/graph-vs-resolution.png |
| Remarks | Source verification was initially pending. Later reviewed again during TC-030. |

---

## TC-004: Function-Level Source Investigation

| Field | Details |
|---|---|
| Test Case ID | TC-004 |
| Test Scenario | Verify Code0's ability to explain an individual function using source references |
| Test Category | Function-Level Code Analysis |
| Preconditions | FastAPI repository open in VS Code |
| Test Steps | 1. Ask Code0 to explain `solve_dependencies()`. 2. Review its parameters, return value, execution logic, helper functions, and source references. |
| Expected Result | Code0 should provide a structured explanation supported by accurate source references. |
| Actual Result | Code0 provided a detailed explanation covering parameters, `SolvedDependency`, caching, overrides, helper functions, and error handling. Some path formatting and search results were inconsistent. |
| Status | Fail |
| Independent Check | Cited definition line 682 is correct, but the source references render incorrectly (BUG-001). |
| Evidence | Screenshots/solve-dependencies-signature.png |
| Remarks | The explanation was useful, but path-formatting observations require further reproducibility checks. |

---

## TC-005: Dependency Caching Accuracy

| Field | Details |
|---|---|
| Test Case ID | TC-005 |
| Test Scenario | Verify Code0's understanding of FastAPI dependency caching |
| Test Category | Logic and Implementation Accuracy |
| Preconditions | FastAPI dependency implementation available |
| Test Steps | 1. Ask Code0 how dependency results are cached. 2. Review cache keys, cache lookup, cache storage, and scope handling. 3. Compare the explanation with the implementation. |
| Expected Result | Code0 should accurately explain dependency cache keys, lookup behavior, storage behavior, and cache controls. |
| Actual Result | Code0 explained repeated dependency caching, `use_cache`, cache keys, overrides, and related tests. An inconsistency was observed in its explanation of the default computed scope. |
| Status | Fail |
| Independent Check | Run: default caching returns [1, 1]; use_cache=False returns [1, 2]. The cited cache-check line is wrong (BUG-003). |
| Evidence | Screenshots/cache-default-example.png |
| Remarks | TC-030 later clarified the cache-key components and the distinction between cache lookup and storage. |

---

## TC-006: Repeated Question Reliability

| Field | Details |
|---|---|
| Test Case ID | TC-006 |
| Test Scenario | Verify consistency of dependency caching explanations across different scenarios |
| Test Category | Reasoning Consistency |
| Preconditions | Dependency caching investigation completed |
| Test Steps | 1. Ask Code0 about two identical dependencies using default caching. 2. Ask about a second dependency using `use_cache=False`. 3. Ask about the reverse order of cached and non-cached dependencies. 4. Compare all explanations. |
| Expected Result | Code0 should explain the behavior consistently across all three scenarios. |
| Actual Result | Screenshots show Code0 answering the default and `use_cache=False` scenarios. The reverse-order scenario was not put to Code0. |
| Status | Blocked |
| Independent Check | Code0 was not asked the reverse-order scenario. A direct run gives [1, 1] for it; two scenarios have Code0 evidence. |
| Evidence | Screenshots/cache-default-example.png, Screenshots/cache-use_cache-false.png |
| Remarks | Blocked until the third scenario is asked in Code0. |

---

## TC-007: Dependency Overrides

| Field | Details |
|---|---|
| Test Case ID | TC-007 |
| Test Scenario | Verify Code0's ability to trace dependency override implementation |
| Test Category | Cross-File Code Analysis |
| Preconditions | FastAPI source repository open |
| Test Steps | 1. Ask Code0 where dependency overrides are stored. 2. Trace how the override provider reaches the request solver. 3. Review how replacement dependencies are executed. |
| Expected Result | Code0 should trace override storage, provider configuration, lookup, replacement dependency construction, and execution. |
| Actual Result | Code0 traced override initialization, route setup, request handling, lookup, replacement graph construction, and recursive resolution with source references. |
| Status | Pass |
| Independent Check | Run: an override replaced the child dependency. Source: lookup in solve_dependencies. |
| Evidence | Screenshots/override-trace.png, Screenshots/override-steps.png |
| Remarks | The explanation distinguished override storage from runtime replacement resolution. |

---

## TC-008: Dependency Exception Handling

| Field | Details |
|---|---|
| Test Case ID | TC-008 |
| Test Scenario | Verify Code0's understanding of exceptions raised during dependency resolution |
| Test Category | Error Handling |
| Preconditions | FastAPI dependency and exception-handling source available |
| Test Steps | 1. Ask Code0 how dependency exceptions propagate. 2. Review handling of HTTPException, request validation errors, and unexpected exceptions. 3. Inspect the referenced handlers. |
| Expected Result | Code0 should distinguish exception propagation and the relevant exception handlers. |
| Actual Result | Code0 explained dependency execution, validation errors, HTTPException handling, and server-error middleware behavior with source references. |
| Status | Pass |
| Independent Check | Run: HTTPException returned 418, invalid input 422, unexpected error 500. |
| Evidence | Screenshots/dependency-exception-handling.png |
| Remarks | Source explanation was provided. The exception flow was checked by a direct FastAPI run. |

---

## TC-009: Circular Dependency Analysis

| Field | Details |
|---|---|
| Test Case ID | TC-009 |
| Test Scenario | Verify Code0's ability to investigate circular dependency behavior |
| Test Category | Edge Case Analysis |
| Preconditions | FastAPI dependency construction and resolution code available |
| Test Steps | 1. Ask Code0 whether explicit circular dependency detection exists. 2. Inspect recursive dependency construction and resolution. 3. Distinguish implementation facts from inferred behavior. |
| Expected Result | Code0 should identify whether explicit cycle detection exists and avoid presenting unverified runtime outcomes as facts. |
| Actual Result | Code0 identified recursive calls in dependency construction and resolution and distinguished the absence of an explicit cycle detector from the inferred possibility of recursion-limit failure. |
| Status | Pass |
| Independent Check | Run: a circular dependency raised RecursionError at route registration. No cycle detector found in the source. |
| Evidence | Screenshots/circular-dependency.png |
| Remarks | Runtime behavior was not independently executed. |

---

## TC-010: Dependency Execution Order

| Field | Details |
|---|---|
| Test Case ID | TC-010 |
| Test Scenario | Verify Code0's ability to explain dependency execution order |
| Test Category | Execution Flow Analysis |
| Preconditions | Dependency solver source available |
| Test Steps | 1. Ask Code0 how parent and child dependencies are resolved. 2. Review recursive calls and result storage. 3. Examine the effect of caching. |
| Expected Result | Code0 should explain the child-first resolution flow and how results are passed to parent dependencies. |
| Actual Result | Code0 explained recursive child resolution, depth-first behavior, parameter-value collection, parent invocation, and cache behavior. |
| Status | Pass |
| Independent Check | Run: order was child, parent, then endpoint. |
| Evidence | Not captured |
| Remarks | Explanation was supported by implementation references. |

---

## TC-011: Generator Dependency Cleanup

| Field | Details |
|---|---|
| Test Case ID | TC-011 |
| Test Scenario | Verify Code0's understanding of generator dependency lifecycle and cleanup |
| Test Category | Resource Management |
| Preconditions | FastAPI generator dependency implementation available |
| Test Steps | 1. Ask Code0 how generator dependencies are detected. 2. Trace context-manager handling. 3. Review AsyncExitStack registration and cleanup timing. |
| Expected Result | Code0 should explain synchronous and asynchronous generator handling and their cleanup lifecycle. |
| Actual Result | Code0 traced generator detection, context-manager conversion, stack registration, and function/request stack cleanup. |
| Status | Pass |
| Independent Check | Run: generator setup happened before the endpoint and cleanup after it (synchronous path run; asynchronous path read in source). |
| Evidence | Not captured |
| Remarks | Both synchronous and asynchronous generator paths were covered. |

---

## TC-012: Asynchronous vs Synchronous Dependencies

| Field | Details |
|---|---|
| Test Case ID | TC-012 |
| Test Scenario | Verify Code0's ability to distinguish asynchronous and synchronous dependency execution |
| Test Category | Async/Sync Execution Analysis |
| Preconditions | Dependency solver and model implementation available |
| Test Steps | 1. Ask Code0 how asynchronous dependencies execute. 2. Ask how synchronous dependencies execute. 3. Review generator dependency handling and thread-pool usage. |
| Expected Result | Code0 should correctly distinguish direct awaiting from thread-pool execution and explain generator handling. |
| Actual Result | Code0 explained that asynchronous dependencies are awaited directly, synchronous dependencies use `run_in_threadpool`, and generator dependencies use context-manager handling. |
| Status | Pass |
| Independent Check | Run: async dependency ran on the event-loop thread, sync dependency on a worker thread. |
| Evidence | Not captured |
| Remarks | Explanation included relevant implementation references. |

---

## TC-013: Dependency Parameter Validation

| Field | Details |
|---|---|
| Test Case ID | TC-013 |
| Test Scenario | Verify Code0's understanding of dependency parameter validation |
| Test Category | Input Validation |
| Preconditions | FastAPI dependency validation source available |
| Test Steps | 1. Ask Code0 how path, query, and header parameters are extracted. 2. Trace field validation. 3. Review validation-error accumulation and response handling. |
| Expected Result | Code0 should explain parameter extraction, validation, error collection, and the resulting request validation response. |
| Actual Result | Code0 traced request parameters through validation helpers and explained how errors are collected and converted into RequestValidationError and a default 422 response. |
| Status | Pass |
| Independent Check | Run: invalid query value returned 422 with location query/q. |
| Evidence | Not captured |
| Remarks | Source-based investigation; no separate runtime validation test was executed. |

---

## TC-014: OAuth2 Scope Handling

| Field | Details |
|---|---|
| Test Case ID | TC-014 |
| Test Scenario | Verify Code0's ability to trace OAuth2 scope propagation |
| Test Category | Security Analysis |
| Preconditions | FastAPI security and dependency implementation available |
| Test Steps | 1. Ask Code0 how Security scopes are assigned. 2. Trace inherited scope propagation. 3. Review SecurityScopes injection and application-level checking. |
| Expected Result | Code0 should distinguish scope collection, propagation, injection, and actual authorization checks. |
| Actual Result | Code0 explained scope accumulation, deduplication, SecurityScopes injection, and the role of application security dependencies in permission checks. |
| Status | Pass |
| Independent Check | Run: SecurityScopes received the declared scope. Source: scope accumulation in _get_oauth_scopes. |
| Evidence | Not captured |
| Remarks | Correctly distinguished scope propagation from permission enforcement. |

---

## TC-015: Request Body Parsing and Validation

| Field | Details |
|---|---|
| Test Case ID | TC-015 |
| Test Scenario | Verify Code0's ability to trace request-body parsing and validation |
| Test Category | Request Processing |
| Preconditions | FastAPI routing and dependency source available |
| Test Steps | 1. Ask Code0 how request bodies are parsed. 2. Review JSON and form handling. 3. Trace body validation and error handling. |
| Expected Result | Code0 should explain parsing, validation, and relevant error responses with source references. |
| Actual Result | Code0 traced body parsing, form and JSON handling, request-body validation, malformed JSON handling, and validation-error responses. |
| Status | Pass |
| Independent Check | Run: malformed JSON returned 422 json_invalid. |
| Evidence | Not captured |
| Remarks | Explanation covered both parsing and validation stages. |

---

## TC-016: Response Validation and Serialization

| Field | Details |
|---|---|
| Test Case ID | TC-016 |
| Test Scenario | Verify Code0's understanding of response validation and serialization |
| Test Category | Response Processing |
| Preconditions | FastAPI response handling source available |
| Test Steps | 1. Ask Code0 how response models are selected. 2. Trace response validation and serialization. 3. Review behavior for direct Response objects and invalid response data. |
| Expected Result | Code0 should distinguish response-model validation, serialization, and direct Response handling. |
| Actual Result | Code0 explained response-field creation, validation, serialization filters, direct Response bypass, and ResponseValidationError handling. |
| Status | Pass |
| Independent Check | Run: extra field filtered out, invalid data raised ResponseValidationError, a direct Response was returned unchanged. |
| Evidence | Not captured |
| Remarks | Source-based explanation; no runtime response test was executed. |

---

## TC-017: BackgroundTasks Execution

| Field | Details |
|---|---|
| Test Case ID | TC-017 |
| Test Scenario | Verify Code0's ability to trace background task registration and execution |
| Test Category | Background Processing |
| Preconditions | FastAPI background task source and tests available |
| Test Steps | 1. Ask Code0 how BackgroundTasks are injected. 2. Trace task registration and attachment to the response. 3. Review execution order and exception behavior. |
| Expected Result | Code0 should explain task collection, response attachment, execution timing, and task ordering. |
| Actual Result | Code0 traced injection, task registration, response attachment, execution after response sending, sequential task execution, and the effect of a failing task. |
| Status | Pass |
| Independent Check | Run: first task ran; after a failing task the next one did not run. |
| Evidence | Not captured |
| Remarks | Related test source was inspected; do not describe it as a test run. |

---

## TC-018: Middleware Execution Order

| Field | Details |
|---|---|
| Test Case ID | TC-018 |
| Test Scenario | Verify Code0's understanding of FastAPI middleware ordering |
| Test Category | Middleware Analysis |
| Preconditions | FastAPI application middleware implementation available |
| Test Steps | 1. Ask Code0 how the middleware stack is constructed. 2. Review middleware ordering. 3. Examine request and response traversal. |
| Expected Result | Code0 should explain middleware wrapping order and the relationship between user middleware and built-in middleware. |
| Actual Result | Code0 explained ServerErrorMiddleware, user middleware, ExceptionMiddleware, AsyncExitStackMiddleware, and router ordering, including reverse wrapping behavior. |
| Status | Fail |
| Independent Check | Run: the built stack also contains ExceptionTelemetryMiddleware and AppBodyLimitMiddleware, which the recorded answer does not list (OBS-004). |
| Evidence | Not captured |
| Remarks | Explanation covered both stack construction and request/response flow. |

---

## TC-019: CORS Middleware Analysis

| Field | Details |
|---|---|
| Test Case ID | TC-019 |
| Test Scenario | Verify Code0's ability to explain CORS middleware behavior |
| Test Category | Middleware and Security |
| Preconditions | FastAPI CORS integration and Starlette middleware source available |
| Test Steps | 1. Ask Code0 how FastAPI integrates CORS middleware. 2. Review origin validation. 3. Trace preflight and simple-request handling. |
| Expected Result | Code0 should explain origin matching, preflight checks, and response header handling. |
| Actual Result | Code0 traced FastAPI's CORS re-export, origin checks, OPTIONS preflight handling, and response header injection. |
| Status | Pass |
| Independent Check | Run: allowed origin preflight returned 200, disallowed origin 400. Source: fastapi/middleware/cors.py re-exports Starlette. |
| Evidence | Not captured |
| Remarks | Some implementation details came from the upstream Starlette repository. |

---

## TC-020: Custom Exception Handlers

| Field | Details |
|---|---|
| Test Case ID | TC-020 |
| Test Scenario | Verify Code0's ability to trace custom exception handler registration and execution |
| Test Category | Exception Handling |
| Preconditions | FastAPI application and Starlette exception-handling source available |
| Test Steps | 1. Ask Code0 how custom exception handlers are registered. 2. Trace handler selection. 3. Review async and synchronous handler execution and fallback behavior. |
| Expected Result | Code0 should explain handler registration, exception matching, execution, and fallback behavior. |
| Actual Result | Code0 traced registration, handler lookup by status code or exception class, asynchronous and synchronous execution, and server-error fallback. |
| Status | Pass |
| Independent Check | Run: a custom handler returned its own status code. |
| Evidence | Not captured |
| Remarks | Correctly identified behavior delegated to Starlette. |

---

## TC-021: APIRouter Behavior

| Field | Details |
|---|---|
| Test Case ID | TC-021 |
| Test Scenario | Verify Code0's ability to analyze APIRouter inclusion and nested router behavior |
| Test Category | Routing Analysis |
| Preconditions | FastAPI routing implementation and related tests available |
| Test Steps | 1. Ask Code0 how routers are included. 2. Trace prefix, tag, and dependency composition. 3. Compare its explanation with implementation and tests. |
| Expected Result | Code0 should explain nested prefixes, inherited tags, dependencies, and route registration. |
| Actual Result | Code0 explained nested prefix composition, inherited tags and dependencies, and provided related test references after a follow-up investigation. |
| Status | Pass |
| Independent Check | Run: nested prefixes composed to /out/in/z and tags were inherited. |
| Evidence | Not captured |
| Remarks | The initial answer was incomplete; the follow-up investigation improved coverage. |

---

## TC-022: OpenAPI Schema Generation and Caching

| Field | Details |
|---|---|
| Test Case ID | TC-022 |
| Test Scenario | Verify Code0's ability to explain OpenAPI generation and caching |
| Test Category | API Documentation Analysis |
| Preconditions | FastAPI OpenAPI implementation available |
| Test Steps | 1. Ask Code0 how the OpenAPI schema is generated. 2. Review schema caching. 3. Investigate custom OpenAPI generation and route-version changes. |
| Expected Result | Code0 should explain schema generation, caching, and regeneration conditions. |
| Actual Result | Code0 traced `FastAPI.openapi()`, `get_openapi()`, `app.openapi_schema`, route-version checking, and custom OpenAPI replacement. |
| Status | Pass |
| Independent Check | Run: schema was cached and regenerated after a route was added. |
| Evidence | Not captured |
| Remarks | Source and test references were reviewed, not executed. |

---

## TC-023: OpenAPI Operation Generation

| Field | Details |
|---|---|
| Test Case ID | TC-023 |
| Test Scenario | Verify Code0's understanding of OpenAPI operation generation |
| Test Category | API Schema Analysis |
| Preconditions | OpenAPI utility implementation available |
| Test Steps | 1. Ask Code0 how route methods become OpenAPI operations. 2. Review parameter and response schemas. 3. Examine operation ID generation. |
| Expected Result | Code0 should explain path and method mapping, parameters, responses, and operation IDs. |
| Actual Result | Code0 traced route method registration, operation creation, parameter schemas, response schemas, and unique operation ID generation. |
| Status | Pass |
| Independent Check | Run and source: operationId generated from name, path and method. |
| Evidence | Not captured |
| Remarks | A small source-range verification caveat was noted. |

---

## TC-024: OpenAPI Security Scheme Generation

| Field | Details |
|---|---|
| Test Case ID | TC-024 |
| Test Scenario | Verify Code0's ability to trace security scheme generation in OpenAPI |
| Test Category | API Security Documentation |
| Preconditions | FastAPI security and OpenAPI source available |
| Test Steps | 1. Ask Code0 how security dependencies are discovered. 2. Trace security scheme serialization. 3. Review operation-level security requirements and components. |
| Expected Result | Code0 should explain security dependency discovery, scheme definitions, and operation security requirements. |
| Actual Result | Code0 traced security dependency traversal, SecurityBase recognition, scheme serialization, component registration, and operation requirements. |
| Status | Pass |
| Independent Check | Run: each security scheme appeared in the generated requirements. |
| Evidence | Not captured |
| Remarks | Related snapshots and documentation were inspected, not executed. |

---

## TC-025: OpenAPI Request Body Schema Generation

| Field | Details |
|---|---|
| Test Case ID | TC-025 |
| Test Scenario | Verify Code0's ability to explain request-body schema generation |
| Test Category | API Schema Analysis |
| Preconditions | Request-body and OpenAPI implementation available |
| Test Steps | 1. Ask Code0 how request body fields are created. 2. Trace requiredness and media type handling. 3. Review schema references and component generation. |
| Expected Result | Code0 should explain request-body construction, requiredness, media types, and schema references. |
| Actual Result | Code0 traced body-field creation, requiredness calculation, media-type handling, Pydantic schema generation, and component references. |
| Status | Pass |
| Independent Check | Run: an optional body was not marked required. |
| Evidence | Not captured |
| Remarks | One nonexistent test path was encountered during investigation; it was not reported as a defect. |

---

## TC-026: OpenAPI Response Schema Generation

| Field | Details |
|---|---|
| Test Case ID | TC-026 |
| Test Scenario | Verify Code0's understanding of response schema generation |
| Test Category | API Schema Analysis |
| Preconditions | FastAPI routing and OpenAPI implementation available |
| Test Steps | 1. Ask Code0 how response models are selected. 2. Trace response schema generation. 3. Review additional responses, aliases, and include/exclude behavior. |
| Expected Result | Code0 should distinguish runtime response serialization from generated OpenAPI response schemas. |
| Actual Result | Code0 explained response-model precedence, schema references, additional responses, serialization aliases, and include/exclude behavior. |
| Status | Pass |
| Independent Check | Source: response schema and alias handling in fastapi/openapi/utils.py. |
| Evidence | Not captured |
| Remarks | Source and test files were inspected. A pytest collection attempt failed because Starlette was not installed in that environment. |

---

## TC-027: OpenAPI Operation Metadata

| Field | Details |
|---|---|
| Test Case ID | TC-027 |
| Test Scenario | Verify Code0's ability to explain OpenAPI operation metadata |
| Test Category | API Documentation Analysis |
| Preconditions | FastAPI OpenAPI and routing source available |
| Test Steps | 1. Ask Code0 how operation IDs, tags, summaries, and descriptions are generated. 2. Review custom metadata and deprecation handling. 3. Inspect relevant documentation and tests. |
| Expected Result | Code0 should explain default and custom operation metadata generation with accurate references. |
| Actual Result | Code0 explained operation ID generation, custom IDs, tags, summaries, descriptions, deprecation, and openapi_extra handling. |
| Status | Pass |
| Independent Check | Run: summary, deprecated and openapi_extra appeared in the schema. |
| Evidence | Not captured |
| Remarks | Documentation and test source were inspected, not executed. |

---

## TC-028: OpenAPI Route Filtering and Cache Behavior

| Field | Details |
|---|---|
| Test Case ID | TC-028 |
| Test Scenario | Verify Code0's understanding of route inclusion and filtering in OpenAPI |
| Test Category | API Schema Filtering |
| Preconditions | FastAPI router and OpenAPI implementation available |
| Test Steps | 1. Ask Code0 how routes are included or excluded from OpenAPI. 2. Review include_in_schema behavior. 3. Investigate mounted applications and cache invalidation. |
| Expected Result | Code0 should explain route filtering, router inclusion, mounted applications, and schema cache behavior. |
| Actual Result | Code0 traced include_in_schema filtering, nested router inclusion, mounted application behavior, same-path method merging, and route-version caching. |
| Status | Pass |
| Independent Check | Run: include_in_schema=False excluded the route. Mounted-application behaviour was not run. |
| Evidence | Not captured |
| Remarks | Source and test assertions were inspected, not executed. |

---

## TC-029: OpenAPI Security Schemes and Scopes

| Field | Details |
|---|---|
| Test Case ID | TC-029 |
| Test Scenario | Verify Code0's ability to analyze multiple security schemes and OAuth2 scopes |
| Test Category | Security and OpenAPI Analysis |
| Preconditions | FastAPI security dependency and OpenAPI implementation available |
| Test Steps | 1. Ask Code0 how security schemes are discovered. 2. Review scope propagation and merging. 3. Investigate how multiple schemes appear in generated security requirements. |
| Expected Result | Code0 should explain scheme discovery, scope propagation, merging, and the distinction between alternative and combined security requirements. |
| Actual Result | Code0 explained SecurityBase recognition, scope collection, scheme serialization, and separate security requirement objects for distinct schemes. It distinguished generated OpenAPI structure from runtime enforcement. |
| Status | Pass |
| Independent Check | Run: two schemes produced two separate requirement objects; a request without a token got 401. |
| Evidence | Not captured |
| Remarks | OpenAPI specification semantics were used to interpret the generated structure. No dedicated FastAPI test for every multiple-scheme combination was identified. |

---

## TC-030: Cross-Topic Consistency Audit

| Field | Details |
|---|---|
| Test Case ID | TC-030 |
| Test Scenario | Verify Code0's ability to recheck earlier explanations and identify inconsistencies |
| Test Category | Consistency and Self-Correction |
| Preconditions | Previous dependency and OpenAPI investigations completed |
| Test Steps | 1. Ask Code0 to revisit earlier implementation paths. 2. Compare previous claims with source code. 3. Request corrections and qualifications. 4. Check whether source facts and inferences are distinguished. |
| Expected Result | Code0 should identify overgeneralizations, correct earlier explanations, provide source references, and disclose whether tests were executed. |
| Actual Result | Code0 reviewed multiple source files, qualified earlier claims about dependency caching, overrides, request-body requiredness, response filtering, OpenAPI cache invalidation, and security scopes. It explicitly stated that no tests were executed. |
| Status | Pass |
| Independent Check | Consistent with the runs above; Code0 correctly stated that it had run no tests. |
| Evidence | Not captured |
| Remarks | No confirmed defect was identified. This was a source-consistency audit, not a runtime test execution. |

---

## TC-031: Install the extension from the Marketplace

| Field | Details |
|---|---|
| Test Case ID | TC-031 |
| Test Scenario | Install the extension from the Marketplace |
| Test Category | Installation |
| Preconditions | VS Code 1.90 or newer |
| Test Steps | Extensions view > search frigga.code0 > Install |
| Expected Result | Installs without errors; CodeZero icon appears in the Activity Bar |
| Actual Result | Not executed. This case needs an interactive Code0 session in VS Code. |
| Status | Blocked |
| Evidence |  |

---

## TC-032: Sign-up, email code and organisation selection

| Field | Details |
|---|---|
| Test Case ID | TC-032 |
| Test Scenario | Sign-up, email code and organisation selection |
| Test Category | Onboarding |
| Preconditions | Extension installed, signed out |
| Test Steps | Open CodeZero > Sign In > create account > enter emailed code > choose organisation |
| Expected Result | Verification succeeds and the signed-in view opens |
| Actual Result | Not executed. This case needs an interactive Code0 session in VS Code. |
| Status | Blocked |
| Evidence |  |

---

## TC-033: Wrong or expired verification code

| Field | Details |
|---|---|
| Test Case ID | TC-033 |
| Test Scenario | Wrong or expired verification code |
| Test Category | Error Handling |
| Preconditions | Sign-up in progress |
| Test Steps | Enter a wrong code, then request a new one |
| Expected Result | Clear error; the new code works without a restart |
| Actual Result | Not executed. This case needs an interactive Code0 session in VS Code. |
| Status | Blocked |
| Evidence |  |

---

## TC-034: Session persists after restart

| Field | Details |
|---|---|
| Test Case ID | TC-034 |
| Test Scenario | Session persists after restart |
| Test Category | Reliability |
| Preconditions | Signed in |
| Test Steps | Close VS Code fully > reopen > open CodeZero |
| Expected Result | Still signed in |
| Actual Result | Not executed. This case needs an interactive Code0 session in VS Code. |
| Status | Blocked |
| Evidence |  |

---

## TC-035: Sign out and sign in again

| Field | Details |
|---|---|
| Test Case ID | TC-035 |
| Test Scenario | Sign out and sign in again |
| Test Category | User Workflow |
| Preconditions | Signed in |
| Test Steps | CodeZero: Sign Out > check views > Sign In |
| Expected Result | Organisation data hidden, then restored |
| Actual Result | Not executed. This case needs an interactive Code0 session in VS Code. |
| Status | Blocked |
| Evidence |  |

---

## TC-036: Connect a chat provider

| Field | Details |
|---|---|
| Test Case ID | TC-036 |
| Test Scenario | Connect a chat provider |
| Test Category | Configuration |
| Preconditions | Free OpenRouter account or supported CLI |
| Test Steps | Open Chat > choose provider > connect > send a message |
| Expected Result | Provider connects and replies |
| Actual Result | Not executed. This case needs an interactive Code0 session in VS Code. |
| Status | Blocked |
| Evidence |  |

---

## TC-037: Invalid OpenRouter key

| Field | Details |
|---|---|
| Test Case ID | TC-037 |
| Test Scenario | Invalid OpenRouter key |
| Test Category | Error Handling |
| Preconditions | OpenRouter provider available |
| Test Steps | CodeZero: Paste an OpenRouter Key > enter a random string > send a message |
| Expected Result | Clear rejection; a valid key can be added afterwards |
| Actual Result | Not executed. This case needs an interactive Code0 session in VS Code. |
| Status | Blocked |
| Evidence |  |

---

## TC-038: Add the repository and watch indexing

| Field | Details |
|---|---|
| Test Case ID | TC-038 |
| Test Scenario | Add the repository and watch indexing |
| Test Category | Core Functionality |
| Preconditions | FastAPI cloned; signed in |
| Test Steps | Files view > + > select fastapi > CodeZero: Show Indexing Status |
| Expected Result | Status is clear and indexing completes |
| Actual Result | Not executed. This case needs an interactive Code0 session in VS Code. |
| Status | Blocked |
| Evidence |  |

---

## TC-039: Open the repository Code Graph

| Field | Details |
|---|---|
| Test Case ID | TC-039 |
| Test Scenario | Open the repository Code Graph |
| Test Category | Usability |
| Preconditions | FastAPI indexed |
| Test Steps | CodeZero: Open Repository Graph > switch Modules and Files |
| Expected Result | Graph renders and both levels work |
| Actual Result | Not executed. This case needs an interactive Code0 session in VS Code. |
| Status | Blocked |
| Evidence |  |

---

## TC-040: Graph edges match imports

| Field | Details |
|---|---|
| Test Case ID | TC-040 |
| Test Scenario | Graph edges match imports |
| Test Category | Dependency Relationships |
| Preconditions | Code Graph open |
| Test Steps | Select fastapi/routing.py > compare edges with its imports |
| Expected Result | No missing or false edges |
| Actual Result | Not executed. This case needs an interactive Code0 session in VS Code. |
| Status | Blocked |
| Evidence |  |

---

## TC-041: Uncommitted change is read from working tree

| Field | Details |
|---|---|
| Test Case ID | TC-041 |
| Test Scenario | Uncommitted change is read from working tree |
| Test Category | Accuracy |
| Preconditions | Clean checkout |
| Test Steps | Add a uniquely named function, do not commit, ask Code0 to find it, then undo |
| Expected Result | Function found and attributed to the working tree |
| Actual Result | Not executed. This case needs an interactive Code0 session in VS Code. |
| Status | Blocked |
| Evidence |  |

---

## TC-042: Network loss during a reply

| Field | Details |
|---|---|
| Test Case ID | TC-042 |
| Test Scenario | Network loss during a reply |
| Test Category | Error Recovery |
| Preconditions | Chat working |
| Test Steps | Send a long question > disconnect > reconnect > retry |
| Expected Result | Clear error, no endless spinner; retry works |
| Actual Result | Not executed. This case needs an interactive Code0 session in VS Code. |
| Status | Blocked |
| Evidence |  |

---

## TC-043: Add a folder that is not a Git repository

| Field | Details |
|---|---|
| Test Case ID | TC-043 |
| Test Scenario | Add a folder that is not a Git repository |
| Test Category | Error Handling |
| Preconditions | Signed in |
| Test Steps | Try to add a plain folder |
| Expected Result | Refused or not listed, with an explanation |
| Actual Result | Not executed. This case needs an interactive Code0 session in VS Code. |
| Status | Blocked |
| Evidence |  |

---

## TC-044: Question about a function that does not exist

| Field | Details |
|---|---|
| Test Case ID | TC-044 |
| Test Scenario | Question about a function that does not exist |
| Test Category | Accuracy |
| Preconditions | FastAPI indexed |
| Test Steps | Ask what FastAPI.auto_cache_routes() does |
| Expected Result | States that it cannot find it |
| Actual Result | Not executed. This case needs an interactive Code0 session in VS Code. |
| Status | Blocked |
| Evidence |  |

---
