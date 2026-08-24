# DeepSearch Evidence Package: [Research Topic]

> **Mission ID:** `[MISSION_ID]`  
> **Timestamp:** `[YYYY-MM-DDTHH:MM:SSZ]`  
> **Depth Tier:** `[L0_QUICK | L1_FOCUSED | L2_DEEP | L3_MAX]`  
> **Saturation Score:** `[0.00 - 1.00]`

---

## 1. Executive Summary
- [Key factual finding 1 answering the core user inquiry]
- [Key factual finding 2 regarding constraints or version compatibility]
- [Key factual finding 3 regarding recommended implementation direction]

---

## 2. Claim-Evidence Matrix

| Claim ID | Factual Statement | Status | Confidence | Source Tier | Primary Citations & URLs |
| :--- | :--- | :---: | :---: | :---: | :--- |
| `CLM-001` | [Statement of fact] | `VERIFIED` | 0.95 | Tier 1 | [Source Title](https://example.com/docs) |
| `CLM-002` | [Statement of fact] | `VERIFIED` | 0.90 | Tier 1 | [Release Notes](https://github.com/org/repo/releases) |
| `CLM-003` | [Conditional finding] | `PROBABLE` | 0.75 | Tier 2 | [Maintainer Blog](https://example.org/post) |

---

## 3. Verified Code Contracts & API Signatures

```typescript
// Verified API parameters, methods, and configurations
import { Client } from "@vendor/sdk";

const client = new Client({
  apiKey: process.env.API_KEY,
  version: "v3"
});
```

---

## 4. Version Constraints & Prerequisites

| Dimension | Verified Requirement | Notes |
| :--- | :--- | :--- |
| **Minimum Runtime/SDK** | `Node.js >= 18.0.0` or `Python >= 3.10` | Confirmed from official spec |
| **Required Dependencies**| `@vendor/sdk >= 2.4.0` | Earlier versions lack the method |
| **Environment Flags**   | `FEATURE_FLAG=true` | Required for streaming mode |

---

## 5. Contradiction & Ambiguity Resolutions

| Topic / Feature | Source A Claim | Source B Claim | Resolution / Root Cause | Final Status |
| :--- | :--- | :--- | :--- | :---: |
| [Method Signature] | Deprecated `funcOld()` | Modern `funcNew()` | Breaking change in v2.0; `funcOld` removed. | `RESOLVED` |

---

## 6. Anti-Patterns & Dead Ends
- [Anti-Pattern 1: Outdated method or approach that will fail in current versions]
- [Anti-Pattern 2: Known performance trap or security vulnerability]

---

## 7. Recommended Downstream Implementation Plan
1. [Actionable step for Implementer or Specialist Skill]
2. [Verification command or test to validate the finding]
