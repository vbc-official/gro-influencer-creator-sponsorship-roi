#!/usr/bin/env python3
"""Python runner and input validator for gro-influencer-creator-sponsorship-roi."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "341",
  "slug": "gro-influencer-creator-sponsorship-roi",
  "title": "Vetting Creators, Structuring Briefs, and Tracking Sponsorship ROI",
  "description": "Vets influencers for authentic audience engagement, structures performance-oriented creative briefs with usage rights, and tracks sponsorship ROI via unique codes and links.",
  "category": "Growth, Paid Ads & CRO",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Campaign Objective & Target CPA",
      "detail": "Target CAC, AOV/LTV, and budget allocation for creator sponsorships."
    },
    {
      "field": "Candidate Creator Profiles",
      "detail": "Handles, platform, audience demographics, rate cards, and last 10-15 post performance."
    },
    {
      "field": "Product & Offer Details",
      "detail": "Key differentiators, proof points, and unique creator discount or landing page offer."
    },
    {
      "field": "Licensing & Whitelisting Terms",
      "detail": "Required paid ad usage duration, exclusivity window, and FTC disclosure requirements."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Vet Creators Beyond Follower Count",
      "actions": [
        "Calculate median views across the creator's last 10 organic posts (excluding pinned outliers and boosted clips).",
        "Check comment quality, audience geo/language match, and engagement rate to filter out engagement pods or bought followers."
      ]
    },
    {
      "stepTitle": "Model Fair CPM and Break-Even CPA",
      "actions": [
        "Compute Effective CPM = (Creator Fee / Expected Median Views) x 1,000 and compare against paid social benchmarks ($15-$35 CPM).",
        "Estimate required CTR (0.5-1.5%) and CVR (1-3%) to confirm the fee can realistically break even."
      ]
    },
    {
      "stepTitle": "Structure Contracts and Usage Rights",
      "actions": [
        "Include explicit deliverables, posting window, exclusivity clause (e.g., 30 days category exclusivity), and 90-day paid ad/Spark Ad usage rights.",
        "Tie any performance bonus or affiliate tier to verified net sales rather than gross clicks."
      ]
    },
    {
      "stepTitle": "Write a High-Converting Creator Brief",
      "actions": [
        "Provide 1 core hook angle, 3 must-hit proof points, visual product-in-use requirements, and mandatory FTC/disclosure wording.",
        "Supply a dedicated vanity URL/UTM link AND a unique creator promo code to capture both click-through and view-through conversions."
      ]
    },
    {
      "stepTitle": "Measure Total Blended Impact and Repurpose Winners",
      "actions": [
        "Track attributed sales via UTM + unique promo code + post-purchase 'How did you hear about us?' survey.",
        "Take top-performing creator videos and run them as Whitelisted/Spark Ads to extend ROI beyond organic reach."
      ]
    }
  ],
  "rules": [
    "Expected Views Baseline = Median views of last 10 non-pinned organic posts (not average, which skews on viral outliers).",
    "Break-Even Views = (Creator Fee / Target CPA) / (Expected CTR x Expected Landing Page CVR).",
    "Always pair a trackable UTM link with a unique vanity promo code to capture dark-social/word-of-mouth conversions."
  ],
  "pitfalls": [
    "Paying a creator based on 500k followers when their recent reels average only 4,000 views.",
    "Forgetting to include paid-ad usage rights in the initial contract, then paying 2x later to license a winning video.",
    "Using a single shared promo code across 10 creators, making per-creator ROI impossible to calculate."
  ],
  "checklist": [
    "Creator vetting scorecard with median view CPM and break-even projections.",
    "Standardized creator agreement checklist (deliverables, FTC disclosure, 90-day whitelisting rights).",
    "1-page creator creative brief template.",
    "Attribution tracker combining UTM links, unique promo codes, and post-purchase survey lift."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
