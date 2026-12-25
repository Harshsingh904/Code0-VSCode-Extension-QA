# Code0 Usage Reflection

FastAPI was used as the codebase for investigating repository structure, dependencies, request processing, middleware and OpenAPI generation. Claims were compared with FastAPI commit a19f8226 (9 December 2026).

## Examples

| What I tested | What I expected | What Code0 returned | What was independently verified | Result | Evidence |
|---|---|---|---|---|---|
| Override trace (TC-007) | Show how overrides are stored, looked up and run | Traced storage on the app, lookup during solving and recursive resolution | An override replaced the dependency in a direct run | Correct | override-trace.png |
| Caching with use_cache=False (TC-005, TC-006) | The second declaration runs the dependency again | Said it runs twice and returns [1, 2] | Direct run returned [1, 2]; the cited line 762 should be 775 | Behaviour correct, reference wrong (BUG-003) | cache-use_cache-false.png |
| Circular dependencies (TC-009) | State whether a cycle detector exists | Said there is none and recursion runs to the limit | RecursionError raised at route registration | Correct | circular-dependency.png |
| Middleware order (TC-018) | List built-in and user middleware in order | Listed server error, user, exception, exit stack and router | The built stack has two further built-in layers | Incomplete | not captured |
| Route construction (TC-002) | Trace route setup across files | Traced APIRoute setup with references | Cited APIRoute line 1222 and helper line 1054 match the source | Correct trace, broken rendering (BUG-001, BUG-002) | route-construction.png |

## What worked

- Cross-file traces were useful for finding the relevant implementation quickly.
- Follow-up questions narrowed broad or incomplete explanations.
- Most checked behaviour claims matched what FastAPI actually does.

## What did not

- Source links often rendered badly (BUG-001, BUG-002).
- One line reference was wrong (BUG-003), so references need checking.
- One answer about middleware was incomplete even though it read as complete.
