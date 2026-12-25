# Code0 Usage Reflection

## 1. Introduction

Code0 was evaluated as an AI-powered coding assistant inside Visual Studio Code. The FastAPI GitHub repository was used as the reference project to investigate code structure, dependencies, request processing, middleware, and OpenAPI generation.

## 2. How Code0 was used

1. **Repository understanding:** Asked Code0 to describe the repository structure and identify important implementation files.
2. **Cross-file investigation:** Asked it to trace relationships between functions and components across multiple source files.
3. **Dependency analysis:** Investigated dependency injection, overrides, execution order, caching, and exception handling.
4. **Request and response processing:** Explored request validation, response serialization, background tasks, and middleware.
5. **OpenAPI investigation:** Examined schema generation, security schemes, operation metadata, and route filtering.
6. **Follow-up and consistency review:** Asked narrower follow-up questions when an explanation was incomplete or required clarification.

## 3. Examples from the assessment

### Example 1 — Dependency overrides

Evidence: `Screenshots/override-trace.png`

Code0 was asked to trace how FastAPI dependency overrides work. The recorded explanation covered override storage on the application, lookup during dependency solving, and execution through a replacement dependency graph.

**Verification approach:** Compare each described stage with the relevant FastAPI implementation and record the source locations checked. Source references should be verified rather than accepted solely from the assistant response.

### Example 2 — Dependency execution order

Code0 was asked how parent and child dependencies are resolved and how dependency results are passed to parent callables.

**Verification approach:** Follow the recursive resolution path and inspect where dependency values are collected and passed to the parent. This example is recorded as source-level investigation, not an independent runtime experiment.

### Example 3 — Middleware investigation

Code0 was asked to explain middleware execution order and the relationship between framework middleware and exception handling.

**Verification approach:** Compare the described stack and wrapping order with middleware construction and request/response flow in the relevant implementation.

### Example 4 — Request validation

Code0 was used to trace request parameter and body validation and the handling of validation errors.

**Verification approach:** Review parsing, validation, and exception-handling paths separately. A description of an error path is not proof that a live request was executed.

### Example 5 — OpenAPI generation

Code0 helped investigate how FastAPI generates OpenAPI operations, response schemas, security definitions, and route metadata.

**Verification approach:** Check schema-generation implementation and relevant test source. Inspecting a test file or assertion is not the same as running that test.

## 4. Strengths observed

- Helped navigate a large repository and identify relevant implementation areas.
- Explained relationships between functions across multiple files.
- Supported iterative follow-up questions to narrow broad explanations.
- Helped organize investigation into individual technical scenarios.
- Provided a useful starting point for source-code verification.

## 5. Limitations and verification lessons

- Some chat responses showed broken source links and a method name rendered incorrectly (BUG-001, BUG-002).
- Some responses required additional clarification or narrower prompts.
- File paths and source references needed manual verification.
- Long repository explanations could be incomplete or difficult to review.
- An explanation should not be treated as correct merely because it is detailed or confident.
- Source inspection, reading test assertions, test collection, and executing tests are distinct activities and must be reported accurately.
- Missing screenshots or responses should remain visible as evidence gaps rather than being filled with assumptions.

## 6. What could improve future use

- Ask one focused question per scenario instead of requesting a very broad repository explanation.
- Request exact file paths, symbol names, and relevant line ranges.
- Ask Code0 to separate directly observed implementation facts from inferred behavior.
- Verify important claims independently against source code.
- Keep the original prompt and response alongside verification notes.
- Repeat uncertain behavior before classifying it as a defect.
- Capture evidence during the interaction rather than reconstructing it afterward.

## 7. Overall reflection

Code0 was useful as an investigation aid for repository exploration, cross-file analysis, dependency workflows, and technical explanations. Follow-up prompts helped clarify some responses, while source-code verification was necessary to assess their accuracy.

The assessment reinforced that AI-generated explanations are inputs to a QA process, not substitutes for evidence. Each scenario's status should reflect what was actually reviewed or executed and make remaining uncertainty explicit.
