# DeepSearch Workflow & Invocation Examples

## Example 1: Standalone L0 (Quick API Fact Check)

**User Query**: "What is the correct method name to generate text in the modern Google GenAI Python SDK?"

**DeepSearch L0 Execution**:
1. Intent Detection: Simple API method lookup $\rightarrow$ **Depth L0 (Inline, 0 subagents)**.
2. Tools called directly:
   `search_web("google genai python sdk generate text modern 2026")`
   `read_url_content("https://ai.google.dev/gemini-api/docs/quickstart")`
3. Result: Discovers `client.models.generate_content(...)` or `client.interactions.create(...)`.
4. Output: Compact grounded response with exact code snippet and link to official docs. Latency: ~3 seconds.

---

## Example 2: Orchestrated L1 (Focused Library Investigation)

**Context**: Adaptive Orchestrator is planning to migrate authentication to Firebase session cookies.
1. Orchestrator Phase 1 Recon Gate detects Trigger D (Investigation + Implementation).
2. Spawns 1 `deepsearch-researcher` subagent (Consumes 1 launch).
3. Subagent executes:
   - Query: `site:firebase.google.com "createSessionCookie" "verifySessionCookie" Next.js`
   - Reads official Firebase Admin SDK docs.
   - Extracts exact cookie options (`expiresIn`, `httpOnly`, `secure`).
4. Subagent returns standard `HANDOFF REPORT` with exact signatures and caveats.
5. Orchestrator terminates subagent, incorporates evidence into `implementation_plan.md`.

---

## Example 3: Orchestrated L2 (Multi-Angle Deep Architecture Search)

**Context**: Evaluating migration of large data pipeline from pandas to BigQuery DataFrames vs DuckDB.
1. Intent Detection: Multi-domain architectural trade-off $\rightarrow$ **Depth L2 (2 parallel workers)**.
2. Orchestrator defines `DeepSearch Coordinator` with `LOCAL_CHILD_BUDGET = 2`.
3. Coordinator dispatches:
   - **Worker A (Performance & Limits)**: Queries BigQuery DataFrames limits, execution models, and pushdown filters.
   - **Worker B (Cost & Memory Models)**: Queries DuckDB memory management, concurrency limits, and GCS integration.
4. Workers report findings with primary benchmarks and documentation links.
5. Coordinator resolves trade-offs, generates `evidence-ledger.json` and `evidence-package.md`, terminates child workers, and hands off to Orchestrator.
