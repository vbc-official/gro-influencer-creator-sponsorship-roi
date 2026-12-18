#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
