#!/usr/bin/env python3
"""Open-Source Grants.gov SBIR/STTR & Small-Business JSON/CSV Harvester.

Pure Python 3 standard library — zero API key required, zero third-party packages.
Queries the official public Grants.gov v1 REST endpoints:
  - POST https://api.grants.gov/v1/api/search2
  - POST https://api.grants.gov/v1/api/fetchOpportunity

Independent Commercial Data Notice (FTC 16 CFR 461.2):
  Published by Silent Directive LLC (https://bm17-bidpulse.pages.dev/).
  Not affiliated with or endorsed by Grants.gov, SBA, or any government agency.

Usage:
  python3 grants_gov_harvester.py --keyword SBIR --rows 50 --out sbir_open.csv
"""
from __future__ import annotations

import argparse
import csv
import html
import json
import re
import time
import urllib.request
from pathlib import Path
from typing import Any

SEARCH_URL = "https://api.grants.gov/v1/api/search2"
FETCH_URL = "https://api.grants.gov/v1/api/fetchOpportunity"
USER_AGENT = "sbir-federal-grants-open-feed/1.0"


def post_json(url: str, payload: dict[str, Any], timeout: int = 25) -> dict[str, Any]:
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json", "User-Agent": USER_AGENT},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def clean(val: Any) -> str:
    if val is None:
        return ""
    text = html.unescape(re.sub(r"<[^>]+>", " ", str(val)))
    return re.sub(r"\s+", " ", html.unescape(text)).strip()


def harvest(keyword: str, eligibilities: str, statuses: str, rows: int, enrich_limit: int) -> list[dict[str, Any]]:
    payload: dict[str, Any] = {"rows": rows, "oppStatuses": statuses}
    if keyword:
        payload["keyword"] = keyword
    if eligibilities:
        payload["eligibilities"] = eligibilities

    data = post_json(SEARCH_URL, payload).get("data", {})
    hits = data.get("oppHits", []) or []
    out: list[dict[str, Any]] = []

    for idx, hit in enumerate(hits):
        oid = str(hit.get("id", "")).strip()
        ceiling = ""
        est_funding = ""
        summary = ""
        if oid and idx < enrich_limit:
            try:
                time.sleep(0.05)
                det = post_json(FETCH_URL, {"opportunityId": int(oid)}, timeout=20).get("data", {})
                src = det.get("synopsis") or det.get("forecast") or {}
                ceiling = clean(src.get("awardCeiling"))
                if ceiling.lower() in {"none", "0"}:
                    ceiling = ""
                est_funding = clean(src.get("estimatedFunding"))
                if est_funding.lower() in {"none", "0"}:
                    est_funding = ""
                summary = clean(src.get("synopsisDesc") or src.get("forecastDesc"))[:240]
            except Exception:
                pass

        out.append(
            {
                "opportunity_id": oid,
                "opportunity_number": clean(hit.get("number")),
                "title": clean(hit.get("title")),
                "agency_name": clean(hit.get("agency")),
                "agency_code": clean(hit.get("agencyCode")),
                "status": clean(hit.get("oppStatus")),
                "open_date": clean(hit.get("openDate")),
                "close_date": clean(hit.get("closeDate")),
                "award_ceiling_usd": ceiling,
                "estimated_funding_usd": est_funding,
                "grants_gov_url": f"https://www.grants.gov/search-results-detail/{oid}",
                "summary": summary,
            }
        )
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description="Keyless Grants.gov SBIR/STTR JSON & CSV Harvester")
    ap.add_argument("--keyword", default="SBIR", help="Search keyword (default: SBIR)")
    ap.add_argument("--eligibilities", default="", help="Optional Grants.gov eligibility code (e.g. 23 for Small businesses)")
    ap.add_argument("--statuses", default="posted|forecasted", help="Opportunity statuses (default: posted|forecasted)")
    ap.add_argument("--rows", type=int, default=50, help="Max rows to fetch (default: 50)")
    ap.add_argument("--enrich-limit", type=int, default=25, help="Rows to enrich via fetchOpportunity (default: 25)")
    ap.add_argument("--out", default="open_grants.csv", help="Output CSV or JSON path")
    args = ap.parse_args()

    records = harvest(args.keyword, args.eligibilities, args.statuses, args.rows, args.enrich_limit)
    out_path = Path(args.out)
    if out_path.suffix.lower() == ".json":
        out_path.write_text(json.dumps(records, indent=2), encoding="utf-8")
    else:
        fields = list(records[0].keys()) if records else ["opportunity_id", "title", "grants_gov_url"]
        with out_path.open("w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=fields)
            w.writeheader()
            w.writerows(records)
    print(f"Wrote {len(records)} federal grant opportunities to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
