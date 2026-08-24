#!/usr/bin/env python3
"""
DeepSearch — Hardened Evidence Ledger Evaluator & Integrity Checker
Performs strict schema validation, semantic grounding verification,
confidence calibration, tier distribution, and saturation metrics calculation.
"""

import os
import sys
import json
import re
import argparse

VALID_DEPTH_TIERS = {"L0_QUICK", "L1_FOCUSED", "L2_DEEP", "L3_MAX"}
VALID_STATUSES = {"VERIFIED", "PROBABLE", "CONTRADICTED", "UNVERIFIED"}
CLAIM_ID_REGEX = re.compile(r"^CLM-[0-9]{3}$")

def evaluate_ledger(ledger_path: str, verbose: bool = False) -> dict:
    if not os.path.exists(ledger_path):
        return {"valid": False, "error": f"File not found: {ledger_path}"}

    try:
        with open(ledger_path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except Exception as e:
        return {"valid": False, "error": f"JSON decode error: {str(e)}"}

    if not isinstance(data, dict):
        return {"valid": False, "error": "Root must be a JSON object"}

    # 1. Check top-level required fields
    required_keys = ["mission_id", "timestamp", "depth_tier", "saturation_score", "claims"]
    for k in required_keys:
        if k not in data:
            return {"valid": False, "error": f"Missing required top-level key: '{k}'"}

    depth_tier = data.get("depth_tier")
    if depth_tier not in VALID_DEPTH_TIERS:
        return {"valid": False, "error": f"Invalid depth_tier '{depth_tier}'. Must be one of {sorted(list(VALID_DEPTH_TIERS))}"}

    sat_score = data.get("saturation_score")
    if not isinstance(sat_score, (int, float)) or not (0.0 <= sat_score <= 1.0):
        return {"valid": False, "error": f"Invalid saturation_score '{sat_score}'. Must be float between 0.0 and 1.0"}

    claims = data.get("claims")
    if not isinstance(claims, list):
        return {"valid": False, "error": "'claims' must be an array"}

    tier_counts = {1: 0, 2: 0, 3: 0, 4: 0}
    status_counts = {"VERIFIED": 0, "PROBABLE": 0, "CONTRADICTED": 0, "UNVERIFIED": 0}
    confidences = []
    seen_claim_ids = set()
    semantic_warnings = []

    for idx, clm in enumerate(claims):
        if not isinstance(clm, dict):
            return {"valid": False, "error": f"Claim at index {idx} must be a JSON object"}

        # Claim ID validation
        clm_id = clm.get("claim_id")
        if not clm_id or not isinstance(clm_id, str):
            return {"valid": False, "error": f"Claim at index {idx} missing 'claim_id'"}
        if not CLAIM_ID_REGEX.match(clm_id):
            return {"valid": False, "error": f"Claim ID '{clm_id}' violates format 'CLM-XXX' (e.g. CLM-001)"}
        if clm_id in seen_claim_ids:
            return {"valid": False, "error": f"Duplicate claim_id '{clm_id}' detected"}
        seen_claim_ids.add(clm_id)

        # Statement validation
        stmt = clm.get("statement")
        if not stmt or not isinstance(stmt, str) or not stmt.strip():
            return {"valid": False, "error": f"Claim '{clm_id}' missing or empty 'statement'"}

        # Status validation
        status = clm.get("status")
        if status not in VALID_STATUSES:
            return {"valid": False, "error": f"Invalid status '{status}' in {clm_id}. Must be one of {sorted(list(VALID_STATUSES))}"}
        status_counts[status] += 1

        # Confidence score validation
        conf = clm.get("confidence_score")
        if not isinstance(conf, (int, float)) or not (0.0 <= conf <= 1.0):
            return {"valid": False, "error": f"Invalid confidence_score '{conf}' in {clm_id}. Must be float between 0.0 and 1.0"}
        confidences.append(float(conf))

        # Primary sources validation
        sources = clm.get("primary_sources")
        if not isinstance(sources, list):
            return {"valid": False, "error": f"'primary_sources' in {clm_id} must be a list"}

        for s_idx, src in enumerate(sources):
            if not isinstance(src, dict):
                return {"valid": False, "error": f"Source {s_idx} in {clm_id} must be an object"}
            for s_key in ["url", "title", "tier", "retrieved_date"]:
                if s_key not in src:
                    return {"valid": False, "error": f"Source {s_idx} in {clm_id} missing '{s_key}'"}
            tier = src.get("tier")
            if not isinstance(tier, int) or tier not in [1, 2, 3, 4]:
                return {"valid": False, "error": f"Invalid tier '{tier}' in {clm_id} source {s_idx}. Must be integer 1, 2, 3, or 4"}
            tier_counts[tier] += 1

        # Semantic Grounding Rules Check:
        # Rule 1: VERIFIED requires >= 1 Tier 1 source OR >= 2 independent Tier 2 sources
        if status == "VERIFIED":
            tier1_count = sum(1 for s in sources if s.get("tier") == 1)
            tier2_count = sum(1 for s in sources if s.get("tier") == 2)
            if tier1_count < 1 and tier2_count < 2:
                return {
                    "valid": False,
                    "error": f"Semantic Violation: {clm_id} is marked 'VERIFIED' but has {tier1_count} Tier 1 and {tier2_count} Tier 2 sources. Requires >=1 Tier 1 or >=2 Tier 2."
                }

        # Rule 2: CONTRADICTED should include explanation/notes
        if status == "CONTRADICTED" and not clm.get("contradiction_notes"):
            semantic_warnings.append(f"{clm_id} marked CONTRADICTED but missing 'contradiction_notes'")

    avg_conf = sum(confidences) / len(confidences) if confidences else 0.0

    return {
        "valid": True,
        "mission_id": data.get("mission_id"),
        "depth_tier": depth_tier,
        "total_claims": len(claims),
        "status_distribution": status_counts,
        "tier_distribution": tier_counts,
        "average_confidence": round(avg_conf, 3),
        "recorded_saturation_score": sat_score,
        "warnings": semantic_warnings
    }

def main():
    parser = argparse.ArgumentParser(description="Evaluate a DeepSearch evidence ledger")
    parser.add_argument("ledger_file", help="Path to evidence-ledger.json")
    parser.add_argument("--verbose", action="store_true", help="Print verbose evaluation details")
    args = parser.parse_args()

    result = evaluate_ledger(args.ledger_file, verbose=args.verbose)
    print(json.dumps(result, indent=2))
    sys.exit(0 if result.get("valid") else 1)

if __name__ == "__main__":
    main()
