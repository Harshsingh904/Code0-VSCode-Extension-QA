# Runtime Validation Log — Flat Bills Splitter Workspace

**Purpose:** Record checks performed on the sample MERN application while preparing the CodeZero assessment. These are application/environment checks, not proof that CodeZero itself passed a test.

**Workspace:** https://github.com/ziya2604/my-mern-project  
**Environment:** Windows, PowerShell, Node.js/npm (exact versions not recorded).

## Results

| Check | Observed result | Status |
|---|---|---|
| Install server/client dependencies | `npm run install:all` completed; npm reported 2 critical server dependency vulnerabilities and 1 moderate + 1 critical client vulnerability | Completed with dependency warnings |
| Root dependencies | `npm install` run to install root-level `concurrently` | Completed |
| Backend automated tests | `npm test --prefix server`: 2 suites passed; 17 tests passed; 0 failed | Pass |
| Frontend production build | `npm run build --prefix client`: Vite 5.4.21; 36 modules transformed; build completed | Pass |
| Frontend dev server | `npm run dev --prefix client`: Vite ready at `http://localhost:5173/` | Pass |
| Initial UI rendering | Browser displayed Flat Bills Splitter heading, flat selector, create-flat form and empty-state text | Pass |
| Flat creation via UI | User attempted to create a test flat; UI showed “Request failed” | Blocked |
| Backend/database startup | Backend reported missing/invalid `MONGO_URI`; MongoDB connection did not start | Blocked |

## Database startup evidence

First startup reported that `MONGO_URI` was not found in `server/.env` and Mongoose received `undefined`. After an environment file was present, startup reported: `Invalid scheme, expected connection string to start with "mongodb://" or "mongodb+srv://"`. The configured value was therefore not a valid MongoDB URI.

No MongoDB Atlas account or external database was configured. Database-dependent UI/API scenarios were not completed.

## Interpretation

- The backend Jest suite and frontend production build passed.
- The frontend dev server started and the initial UI rendered.
- Flat creation and other database-backed flows remain blocked by the unavailable MongoDB connection.
- The “Request failed” UI message is consistent with the backend/database being unavailable; it is not, by itself, proof of a CodeZero defect or a confirmed application defect.
- npm reported dependency vulnerabilities during installation. No `npm audit fix --force` was run.

## Scope and limitations

These results validate selected aspects of the sample application and local test environment. They do **not** establish that all planned manual test cases passed, and they do not measure CodeZero's answer accuracy. Preserve Blocked / Not Run for scenarios that were not actually executed. Capture screenshots and exact runtime versions if further evidence is required.
