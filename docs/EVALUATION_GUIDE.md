# DeepSearch Source Evaluation & Grounding Guide

## 1. The 4-Tier Credibility Model

| Tier | Name | Key Sources | Baseline Weight | Verification Rule |
| :---: | :--- | :--- | :---: | :--- |
| **1** | **Authoritative Primary** | Official documentation (`docs.google.com`, `nodejs.org`, `python.org`), RFCs, W3C specifications, official GitHub releases and changelogs. | **1.00** | A single Tier 1 primary doc is sufficient for `VERIFIED` status. |
| **2** | **Vetted Secondary** | Core maintainer blog posts, MDN Web Docs, cloud architecture center guides, vetted benchmark studies with code. | **0.80** | Requires $\ge 2$ independent Tier 2 sources to reach `VERIFIED`. |
| **3** | **Community Evidence** | StackOverflow accepted answers, GitHub issues/discussions, Reddit r/programming threads. | **0.50** | Used for edge cases and gotchas; cannot grant `VERIFIED` on core API signatures alone. |
| **4** | **Low-Confidence / SEO** | Content scraper sites, AI aggregation blogs, unvetted tutorial farms. | **0.10** | Filtered out by default; never used to support technical claims. |

---

## 2. Temporal Freshness Evaluation

Fast-evolving technologies (e.g. Next.js, Gemini API, PyTorch) require temporal calibration:

1. **Publication Date Check**: Extract publication or last-modified metadata from the retrieved document.
2. **Version Boundary Check**: Verify if the source refers to the active version of the library (e.g. Next.js 15 vs 13, React 19 vs 18).
3. **Staleness Penalty**:
   - If source is $> 12$ months old for a fast-moving framework: apply a $-0.30$ confidence penalty unless validated against current release changelogs.
   - For stable standards (POSIX, ISO SQL, C++ standards): age penalty is relaxed.

---

## 3. Saturation & Stopping Formula

The Research Saturation Score ($S_{cov}$) evaluates completeness across decomposed sub-questions:

$$S_{cov} = \frac{\sum_{i=1}^{N} w_i \cdot c_i}{\sum_{i=1}^{N} w_i}$$

Where:
- $w_i$: Importance weight of SubQuestion $i$ ($w_i \in [1, 3]$).
- $c_i$: Confidence score of best verified evidence for SubQuestion $i$ ($c_i \in [0.0, 1.0]$).

### Stopping Logic:
- If $S_{cov} \ge 0.85$: **Saturated**. Terminate search and synthesize.
- If $S_{cov} < 0.85$ and $\text{Budget} > 0$ and $\text{Pass} < 2$: Run 1 targeted micro-query.
- Otherwise: Terminate and log remaining gaps under `CAVEATS`.
