# DeepSearch Capability: Architecture & Design

DeepSearch is a composable information-acquisition engine designed to provide verifiable technical evidence to Antigravity agents and Adaptive Orchestrator missions.

```text
┌───────────────────────────────────────────────────────────────────────────┐
│                           DEEPSEARCH CONTROL FLOW                         │
└─────────────────────────────────────┬─────────────────────────────────────┘
                                      │
                                      ▼
┌───────────────────────────────────────────────────────────────────────────┐
│ 1. INTENT DETECTION & DEPTH SIZING                                        │
│    • Classify task complexity: L0 (Quick) | L1 (Focused) | L2 (Deep)      │
│    • Check shared launch budget & concurrency capacity                    │
└─────────────────────────────────────┬─────────────────────────────────────┘
                                      │
                                      ▼
┌───────────────────────────────────────────────────────────────────────────┐
│ 2. ORTHOGONAL QUERY DECOMPOSITION                                         │
│    • Angle A: Official Specs & Method Signatures (Tier 1)                 │
│    • Angle B: Practical Implementation & Ecosystem Best Practices (Tier 2)│
│    • Angle C: Known Gotchas, Breaking Changes & Edge Cases (Tier 3)       │
└─────────────────────────────────────┬─────────────────────────────────────┘
                                      │
                                      ▼
┌───────────────────────────────────────────────────────────────────────────┐
│ 3. PARALLEL RETRIEVAL & DEFENSIVE SCRAPING                                │
│    • search_web for index discovery                                       │
│    • read_url_content for primary source inspection                       │
│    • Untrusted payload boundary encapsulation (Anti-Injection)            │
└─────────────────────────────────────┬─────────────────────────────────────┘
                                      │
                                      ▼
┌───────────────────────────────────────────────────────────────────────────┐
│ 4. TRIANGULATION, CONTRADICTION & GAP RESOLUTION                          │
│    • Cross-source claim verification (4-Tier Model)                       │
│    • Divergence root-cause analysis (Version / Environment difference)    │
│    • Bounded follow-up micro-queries if Saturation < 0.85 (Max Pass = 2)  │
└─────────────────────────────────────┬─────────────────────────────────────┘
                                      │
                                      ▼
┌───────────────────────────────────────────────────────────────────────────┐
│ 5. SYNTHESIS, ARTIFACT STORAGE & DOWNSTREAM HANDOFF                       │
│    • Output evidence-ledger.json & evidence-package.md                    │
│    • Worker collapse: Terminate research subagents (Active = 0)           │
│    • Return standardized DEEPSEARCH HANDOFF PACKAGE                       │
└───────────────────────────────────────────────────────────────────────────┘
```

---

## Component Taxonomy

### 1. Dynamic Coordinator Pattern
For L2/L3 deep missions, the parent dynamically creates a Coordinator with `enable_subagent_tools=true` and a strict local quota (`LOCAL_CHILD_BUDGET = 2`). The Coordinator spawns orthogonal child workers, collects structured handoffs, terminates the children, and synthesizes the final evidence package.

### 2. Read-Only Leaf Worker (`deepsearch-researcher`)
Specialized leaf researcher created with `enable_write_tools=false`. It performs fast, parallel web discovery and extraction without any risk of altering workspace files or mutating state.

### 3. Claim-Evidence Ledger (`evidence-ledger.json`)
A machine-readable JSON schema recording every verified claim, confidence score, primary URL, publication date, and associated code contract.

### 4. Evidence Package (`evidence-package.md`)
A user- and agent-facing Markdown synthesis summarizing key findings, exact code signatures, version constraints, resolved contradictions, and actionable implementation recommendations.
