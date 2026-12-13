#!/usr/bin/env python3
"""Validate campaign metadata; no dependencies beyond Python 3."""
import json
import math
import sys
from pathlib import Path

APPROVALS = ("creative", "claims", "rights", "technical", "owner")
CLAIM_TYPES = {"goal", "planned", "positioning", "achieved"}


def validate(data):
    errors = []
    def need(ok, message):
        if not ok:
            errors.append(message)
    def number(value):
        return type(value) in (int, float) and math.isfinite(value)
    def nonempty(value):
        return isinstance(value, str) and bool(value.strip())
    if not isinstance(data, dict):
        return ["manifest must be an object"]
    need(data.get("schema_version") == 1, "schema_version must be 1")
    for key in ("id", "product", "title"):
        need(nonempty(data.get(key)), key + " is required")
    status = data.get("status")
    need(status in ("draft", "review", "approved", "published"), "invalid campaign status")
    duration = data.get("duration_seconds")
    need(number(duration) and duration > 0, "duration must be positive")
    need(data.get("aspect_ratio") in ("16:9", "9:16", "1:1", "4:5"), "invalid aspect ratio")
    need(data.get("fps") in (24, 25, 30, 60), "invalid fps")
    claims = data.get("claims")
    claim_ids = set()
    if not isinstance(claims, list):
        errors.append("claims must be a list")
        claims = []
    for claim in claims:
        if not isinstance(claim, dict):
            errors.append("claim must be an object")
            continue
        cid = claim.get("id")
        if not nonempty(cid) or cid in claim_ids:
            errors.append("claim IDs must be nonempty and unique")
        else:
            claim_ids.add(cid)
        need(nonempty(claim.get("text")), "claim text required")
        need(claim.get("type") in CLAIM_TYPES, "invalid claim type")
        need(claim.get("status") in ("pending", "approved"), "invalid claim status")
        if claim.get("status") == "approved" or status in ("approved", "published"):
            need(nonempty(claim.get("evidence")), "approved claim requires evidence")
            need(claim.get("status") == "approved", "all release claims must be approved")
    shots = data.get("shots")
    if not isinstance(shots, list) or not shots:
        errors.append("shots must be a nonempty list")
        shots = []
    previous = 0
    ids = set()
    for shot in shots:
        if not isinstance(shot, dict):
            errors.append("shot must be an object")
            continue
        sid = shot.get("id")
        if not nonempty(sid) or sid in ids:
            errors.append("shot IDs must be nonempty and unique")
        else:
            ids.add(sid)
        start, end = shot.get("start"), shot.get("end")
        if not number(start) or not number(end) or end <= start:
            errors.append("invalid shot interval")
        else:
            need(math.isclose(start, previous, abs_tol=1e-6), "shots must be contiguous")
            previous = end
        need(nonempty(shot.get("subject")), "shot subject required")
        if "claim_id" in shot:
            need(isinstance(shot["claim_id"], str) and shot["claim_id"] in claim_ids, "unknown shot claim_id")
    if number(duration):
        need(math.isclose(previous, duration, abs_tol=1e-6), "shots must cover full duration")
    approvals = data.get("approvals")
    if not isinstance(approvals, dict):
        errors.append("approvals must be an object")
    else:
        for key in APPROVALS:
            need(type(approvals.get(key)) is bool, "approval must be boolean: " + key)
            if status in ("approved", "published"):
                need(approvals.get(key) is True, "release approval missing: " + key)
    return errors


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 scripts/validate_campaign.py <campaign.json>", file=sys.stderr)
        return 2
    try:
        data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
        errors = validate(data)
    except (OSError, ValueError, TypeError) as exc:
        print(str(exc), file=sys.stderr)
        return 1
    if errors:
        print("\n".join("ERROR: " + error for error in errors), file=sys.stderr)
        return 1
    print("Metadata valid; this is not media or publication approval.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
