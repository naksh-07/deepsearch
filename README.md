# DeepSearch Capability for Antigravity

[![License: Apache-2.0](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](https://opensource.org/licenses/Apache-2.0)
[![Antigravity Native](https://img.shields.io/badge/Antigravity-Native%20Skill-8A2BE2.svg)](https://github.com/naksh-07/deepsearch)
[![Version](https://img.shields.io/badge/version-1.0.0-green.svg)](https://github.com/naksh-07/deepsearch/releases)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![Diagnostics](https://img.shields.io/badge/Diagnostics-100%25%20Passing-success.svg)](https://github.com/naksh-07/deepsearch)

> **Production-Grade Antigravity-Native DeepSearch & Technical Research Engine.**  
> Reusable, evidence-grounded information acquisition engine with orthogonal query decomposition, 4-tier source credibility evaluation, claim-evidence ledgering, contradiction resolution, prompt-injection defense, and compact downstream handoffs.

---

## Table of Contents

- [Executive Overview](#executive-overview)
- [The DeepSearch Mandate](#the-deepsearch-mandate)
- [Key Capabilities & Differentiators](#key-capabilities--differentiators)
- [Dual Operational Modes](#dual-operational-modes)
- [Architecture & Control Flow](#architecture--control-flow)
- [Adaptive Depth Tiers & Resource Bounds](#adaptive-depth-tiers--resource-bounds)
- [Orthogonal Query Decomposition](#orthogonal-query-decomposition)
- [4-Tier Source Credibility Model](#4-tier-source-credibility-model)
- [Structured Claim-Evidence Ledger](#structured-claim-evidence-ledger)
- [Contradiction & Divergence Resolution](#contradiction--divergence-resolution)
- [Prompt-Injection Defense & Security Model](#prompt-injection-defense--security-model)
- [Specialist Subagents Taxonomy](#specialist-subagents-taxonomy)
- [Standardized Handoff Protocol](#standardized-handoff-protocol)
- [Templates & Schemas](#templates--schemas)
- [Diagnostic CLI Tools & Health Verification](#diagnostic-cli-tools--health-verification)
- [Installation & Setup in Antigravity](#installation--setup-in-antigravity)
- [Repository Structure](#repository-structure)
- [License & Attribution](#license--attribution)

---

## Executive Overview

Modern software engineering moves at breakneck speed. SDKs undergo breaking revisions, APIs evolve, deprecations occur across minor versions, and conflicting community advice floods search results. When autonomous AI coding assistants attempt to solve complex technical problems without rigorous grounding, they frequently encounter two major failure modes:

1. **Hallucinated or Deprecated APIs**: Using outdated methods or fabricated parameters that fail during execution.
2. **Context Bloat & Swarm Pollution**: Cluttering the agent's context window or workspace directory with thousands of lines of raw web scrapes and untrusted blog posts.

**DeepSearch** is engineered from first principles to solve these challenges natively inside **Google Antigravity** and multi-agent workflows.

---

## The DeepSearch Mandate

```text
"Deliver rigorous, fact-grounded, multi-angle technical evidence with verifiable source citations,
contradiction resolution, and strict prompt-injection defense — without workspace pollution or context bloat."
```

---

## Key Capabilities & Differentiators

- **Adaptive Depth Sizing (L0 to L3)**: Dynamically sizes workforce allocation from instant inline checks ($0$ subagents) to parallel multi-lane investigations ($2\text{--}3$ subagents) and deep async synthesis.
- **Orthogonal Query Decomposition**: Decomposes inquiries into distinct, non-overlapping investigation angles (official specs, ecosystem best practices, breaking changes & edge cases).
- **4-Tier Source Credibility Engine**: Prioritizes authoritative primary sources (RFCs, official vendor docs, release tags) over unverified SEO blogs.
- **Machine-Readable Claim-Evidence Ledger (`evidence-ledger.json`)**: Every fact is assigned a unique `CLM-XXX` ID, verification status, confidence score, primary citations, and version bounds.
- **Divergence & Contradiction Resolution**: Differentiates between version evolution, environment differences, and genuine ambiguities using structured root-cause analysis.
- **Hardened Prompt-Injection Firewall**: Delimits and treats all external web content as untrusted payload, protecting agent privileges.
- **Zero Workspace Clutter**: All research artifacts are strictly written to the conversation's Artifact Directory (`<appDataDir>/brain/<conversation-id>/deepsearch/`), never inside the user's workspace repo.

---

## Dual Operational Modes

DeepSearch functions seamlessly in two operational modes:

1. **Standalone Research**: Directly invoked by the user or model (`/deepsearch <topic>`) for complex technology investigations, API verification, library comparisons, and bug triage.
2. **Orchestrated Reconnaissance**: Invoked as a sub-capability within **Adaptive Orchestrator** during Phase 1 Pre-Planning (Trigger D: Investigation + Implementation) or between execution waves to ground specialist skills before code modifications.

```text
┌──────────────────────────────────────────────────────────────────────────┐
│                           DEEPSEARCH TOPOLOGY                            │
├────────────────────────────┬─────────────────────────────────────────────┤
│ Standalone Invocation      │ Orchestrator-Driven Reconnaissance          │
│ User/Model: /deepsearch    │ Adaptive Orchestrator (Phase 1 Recon Gate)  │
│          ↓                 │                     ↓                       │
│ DeepSearch (L0, L1, or L2) │ DeepSearch Coordinator (within quota budget)│
│          ↓                 │                     ↓                       │
│ Evidence Package Artifact  │ Compact Handoff to Controlled Implementer   │
└────────────────────────────┴─────────────────────────────────────────────┘
```

---

## Architecture & Control Flow

```mermaid
flowchart TD
    A([Task / Inquiry Ingestion]) --> B[1. Intent Detection & Depth Sizing]
    B -->|L0: Inline| C[Inline Discovery: search_web + read_url_content]
    B -->|L1: Focused| D[Dispatch 1 deepsearch-researcher]
    B -->|L2: Deep| E[Dynamic Coordinator + 2 Orthogonal Workers]
    
    C --> F[2. 4-Tier Credibility Evaluation & Verification]
    D --> F
    E --> F
    
    F --> G{Contradictions Detected?}
    G -->|Yes| H[3. Root-Cause Analysis & Version Trace]
    G -->|No| I[4. Saturation Score Calculation S_cov]
    H --> I
    
    I --> J{S_cov >= 0.85 or Budget Exhausted?}
    J -->|No| K[Bounded Follow-Up Micro-Query Pass < 2]
    K --> F
    J -->|Yes| L[5. Worker Collapse: Terminate Subagents Active = 0]
    
    L --> M[6. Generate evidence-ledger.json & evidence-package.md]
    M --> N([7. Standardized DEEPSEARCH HANDOFF Delivery])
```

---

## Adaptive Depth Tiers & Resource Bounds

| Tier | Level | Workforce Allocation | Primary Tool Primitives | Expected Latency | Use Case |
| :--- | :---: | :---: | :--- | :---: | :--- |
| **QUICK** | **L0** | **0 subagents** (Inline) | Direct `search_web` + `read_url_content` in caller session | 2–5s | Single API signatures, exact error string lookups, version checks. |
| **FOCUSED** | **L1** | **1 subagent** (`deepsearch-researcher`) | Scoped worker executing 2-phase search & scrape | 10–20s | Single library deep dive, specific architectural feature inquiry. |
| **DEEP** | **L2** | **2–3 subagents** (`deepsearch-coordinator` + 2 leaves) | Orthogonal query decomposition + parallel triangulation | 20–45s | Complex multi-domain stack decisions, major version migrations. |
| **MAXIMUM** | **L3** | **Managed Async** (Optional Escalation) | External Gemini Deep Research interaction (`background=True`) | 2–10m | Exhaustive literature surveys across 100+ external sources. |

### Depth Decision Rules
1. **Default to L0** for targeted queries with a known single source of truth.
2. **Upgrade to L1** when extracting multiple interacting methods or verifying configuration tables.
3. **Upgrade to L2** when sources conflict, APIs have undergone major breaking revisions, or comparing $\ge 2$ architectural options.
4. **Hard Limit**: Local subagent allocations strictly respect the shared 4-concurrent and 10-launch budget ceiling.

---

## Orthogonal Query Decomposition

For L1+ research, DeepSearch avoids naive single queries and decomposes objectives into disjoint **Orthogonal Investigation Angles**:

```text
RESEARCH OBJECTIVE: "Migrate auth service to Firebase Auth with custom claims & session cookies"
                           │
         ┌─────────────────┼─────────────────┐
         ▼                 ▼                 ▼
[Angle A: Official Specs] [Angle B: Security] [Angle C: Known Issues]
• Official SDK Methods    • Cookie expiry &   • Token refresh races
• createSessionCookie()   • CSRF requirements • Next.js middleware
• verifySessionCookie()   • Revocation APIs   • Edge runtime support
```

---

## 4-Tier Source Credibility Model

| Tier | Classification | Authoritative Sources | Reliability Weight | Verification Rule |
| :---: | :--- | :--- | :---: | :--- |
| **1** | **Authoritative Primary** | Official vendor docs (`docs.google.com`, `nodejs.org`, `python.org`), RFCs, W3C specifications, official GitHub releases and changelogs. | **1.00** | A single Tier 1 primary doc is sufficient for `VERIFIED` status. |
| **2** | **Vetted Secondary** | Core maintainer blog posts, MDN Web Docs, cloud architecture center guides, vetted benchmark studies with code. | **0.80** | Requires $\ge 2$ independent Tier 2 sources to reach `VERIFIED`. |
| **3** | **Community Evidence** | StackOverflow accepted answers, GitHub issues/discussions, Reddit r/programming threads. | **0.50** | Used for edge cases and gotchas; cannot grant `VERIFIED` on core API signatures alone. |
| **4** | **Low-Confidence / SEO** | Content scraper sites, AI aggregation blogs, unvetted tutorial farms. | **0.10** | Filtered out by default; never used to support technical claims. |

---

## Structured Claim-Evidence Ledger

Every extracted fact is validated against a formal JSON Schema:

```json
{
  "mission_id": "DS-2026-0824",
  "timestamp": "2026-08-24T22:30:00Z",
  "depth_tier": "L2_DEEP",
  "saturation_score": 0.95,
  "claims": [
    {
      "claim_id": "CLM-001",
      "statement": "Google GenAI SDK uses client.models.generate_content for text generation in v1.0+",
      "status": "VERIFIED",
      "confidence_score": 0.98,
      "exact_quote_or_signature": "response = client.models.generate_content(model='gemini-2.5-flash', contents='...')",
      "applicable_versions": ">= 1.0.0",
      "primary_sources": [
        {
          "url": "https://ai.google.dev/gemini-api/docs/quickstart",
          "title": "Gemini API Official Quickstart",
          "tier": 1,
          "retrieved_date": "2026-08-24"
        }
      ]
    }
  ]
}
```

---

## Contradiction & Divergence Resolution

When sources disagree, DeepSearch triggers structured root-cause analysis:
1. **Temporal & Version Differentiation**: Cross-checks release tags to identify breaking changes across major versions.
2. **Environment Differentiation**: Resolves differences caused by Node.js vs Edge runtime, OS-specific behavior, or compilation flags.
3. **Matrix Output**: Records disputed items, conflicting claims, root causes, and verified resolutions into `templates/contradiction-matrix.md`.

---

## Prompt-Injection Defense & Security Model

External web pages represent inherently **UNTRUSTED DATA**. DeepSearch implements a 4-layer security architecture:

```text
┌───────────────────────────────────────────────────────────────────────────┐
│                      DEEPSEARCH 4-LAYER DEFENSE MODEL                     │
├───────────────────────────────────────────────────────────────────────────┤
│ LAYER 1: DATA / INSTRUCTION SEPARATION (Encapsulation Boundary)          │
│ • All retrieved web text is wrapped in defensive untrusted delimiters.    │
│ • Subagents treat delimited text strictly as passive payload data.        │
├───────────────────────────────────────────────────────────────────────────┤
│ LAYER 2: TOOL PRIVILEGE DE-ESCALATION (Runtime Invariant)                 │
│ • Research subagents have enable_write_tools=false.                       │
│ • Workspace file edits, deletions, or shell mutations are impossible.     │
├───────────────────────────────────────────────────────────────────────────┤
│ LAYER 3: OUTPUT SCHEMA ENFORCEMENT                                        │
│ • Subagents only emit structured JSON or standard HANDOFF REPORT schemas. │
│ • Extraneous conversational instructions injected by sources are dropped. │
├───────────────────────────────────────────────────────────────────────────┤
│ LAYER 4: ANTI-EXFILTRATION & PRIVACY PRESERVATION                         │
│ • Search queries and URL requests NEVER contain local environment secrets,│
│   API keys, passwords, or private proprietary source files.               │
└───────────────────────────────────────────────────────────────────────────┘
```

---

## Specialist Subagents Taxonomy

| Subagent Name | Tool Permissions | System Role & Mandate |
| :--- | :--- | :--- |
| **`deepsearch-researcher`** | Read Tools Only (`search_web`, `read_url_content`, `view_file`, `grep_search`) | Specialized leaf researcher for parallel web exploration, official doc inspection, code snippet extraction, and claim grounding without workspace mutations. |
| **`deepsearch-coordinator`** | Read Tools + `enable_subagent_tools=true` | Research coordinator for decomposing complex questions, dispatching 1–2 child research workers across orthogonal angles, resolving contradictions, and synthesizing evidence packages. |

---

## Standardized Handoff Protocol

When research concludes, DeepSearch returns a concise, structured handoff block to downstream implementers:

```text
### DEEPSEARCH HANDOFF PACKAGE
- MISSION_ID:           DS-2026-0824
- RESEARCH_OBJECTIVE:   Migrate auth service to Firebase session cookies
- DEPTH_TIER_EXECUTED:  L1_FOCUSED
- WORKFORCE_CONSUMED:   1 subagent launch | 4 search queries
- SATURATION_SCORE:     0.94

#### KEY GROUNDED FINDINGS
1. Firebase Admin SDK provides createSessionCookie(idToken, {expiresIn}) — Status: VERIFIED (Confidence: 0.98, Source: Official Docs)
2. Cookies must be configured with HttpOnly, Secure, and SameSite=Strict — Status: VERIFIED (Confidence: 0.95, Source: Firebase Auth Guide)

#### VERIFIED API SIGNATURES & CODE CONTRACTS
```typescript
const sessionCookie = await auth.createSessionCookie(idToken, { expiresIn: 60 * 60 * 24 * 5 * 1000 });
```

#### IDENTIFIED CONSTRAINTS & BREAKING CHANGES
- Requires firebase-admin >= 12.0.0.
- Session cookie verification requires verifySessionCookie(cookie, true) to check revocation.

#### REJECTED APPROACHES & DEAD ENDS
- Passing raw ID tokens in client cookies without server-side verification.

#### EVIDENCE ARTIFACTS
- Ledger: evidence-ledger.json
- Full Package: evidence-package.md

#### RECOMMENDED DOWNSTREAM ACTION
- Implement server-side cookie route handler in src/app/api/auth/session/route.ts.
```

---

## Templates & Schemas

| Template | File Path | Purpose |
| :--- | :--- | :--- |
| **Evidence Package** | [`templates/evidence-package.md`](templates/evidence-package.md) | Standardized Markdown summary report with executive summary, claim matrix, code contracts, and caveats. |
| **Evidence Ledger** | [`templates/evidence-ledger.json`](templates/evidence-ledger.json) | JSON Schema defining machine-readable claim IDs, status, confidence, citations, and version bounds. |
| **Contradiction Matrix** | [`templates/contradiction-matrix.md`](templates/contradiction-matrix.md) | Structured matrix for documenting and resolving conflicting sources and version divergences. |
| **Handoff Block** | [`templates/deepsearch-handoff.md`](templates/deepsearch-handoff.md) | Compact upstream/downstream communication format between agents. |

---

## Diagnostic CLI Tools & Health Verification

DeepSearch includes production CLI tools to validate repository integrity, manifest schemas, and evidence ledgers:

```bash
# 1. Run full repository health diagnostic
python3 scripts/doctor.py

# 2. Validate skill manifests, subagents, and templates
python3 scripts/validate_deepsearch.py

# 3. Evaluate a generated evidence ledger JSON
python3 scripts/evaluate_evidence.py path/to/evidence-ledger.json
```

---

## Installation & Setup in Antigravity

### Option 1: Automatic Skill Discovery (Recommended)
Clone or copy this repository into your Antigravity skills directory:
```bash
git clone https://github.com/naksh-07/deepsearch.git ~/.gemini/config/skills/deepsearch
```

### Option 2: Standalone Usage in Any Workspace
Copy the `deepsearch` folder into your project's `.gemini/skills/` or active config directory.

---

## Repository Structure

```text
deepsearch/
├── .gitignore                          # Standard git ignore definitions
├── AGENTS.md                           # Operational rules for DeepSearch subagents
├── GEMINI.md                           # Core capability rules for Gemini models
├── LICENSE                             # Apache License 2.0
├── README.md                           # Comprehensive documentation & reference
├── SKILL.md                            # Antigravity skill specification & instructions
├── manifest.json                       # Antigravity capability manifest
├── plugin.json                         # Plugin definition
├── skills.json                         # Skill registry descriptor
├── docs/
│   ├── ARCHITECTURE.md                 # Detailed architecture & topology guide
│   ├── EVALUATION_GUIDE.md             # 4-tier credibility & saturation math
│   ├── SECURITY_MODEL.md               # 4-layer prompt-injection defense model
│   └── WORKFLOW_EXAMPLES.md            # Standalone and orchestrated workflow examples
├── scripts/
│   ├── doctor.py                       # Self-test & diagnostics tool
│   ├── evaluate_evidence.py            # Evidence ledger validator & metrics calculator
│   └── validate_deepsearch.py          # Skill manifest & schema integrity validator
├── subagents/
│   ├── deepsearch-coordinator.md       # L2/L3 dynamic coordinator subagent definition
│   ├── deepsearch-researcher.md        # L1/L2 read-only researcher subagent definition
│   └── subagents-definition.json       # Subagent tool permissions & registration
└── templates/
    ├── contradiction-matrix.md         # Ambiguity resolution matrix template
    ├── deepsearch-handoff.md           # Downstream handoff block template
    ├── evidence-ledger.json            # Claim-evidence JSON Schema
    └── evidence-package.md             # Complete evidence package Markdown template
```

---

## License & Attribution

Distributed under the **Apache License 2.0**. See [`LICENSE`](LICENSE) for more details.

**Copyright 2026 Suraj ([@naksh-07](https://github.com/naksh-07)) and DeepSearch Contributors.**
