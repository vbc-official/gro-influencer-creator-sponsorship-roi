#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="341"
SKILL_SLUG="gro-influencer-creator-sponsorship-roi"
REPO_URL="https://github.com/vbc-official/gro-influencer-creator-sponsorship-roi.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Campaign Objective & Target CPA" "Target CAC, AOV/LTV, and budget allocation for creator sponsorships."
  printf '  - %s: %s\n' "Candidate Creator Profiles" "Handles, platform, audience demographics, rate cards, and last 10-15 post performance."
  printf '  - %s: %s\n' "Product & Offer Details" "Key differentiators, proof points, and unique creator discount or landing page offer."
  printf '  - %s: %s\n' "Licensing & Whitelisting Terms" "Required paid ad usage duration, exclusivity window, and FTC disclosure requirements."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Creator vetting scorecard with median view CPM and break-even projections."
  printf '%s\n' "2. [ ] Standardized creator agreement checklist (deliverables, FTC disclosure, 90-day whitelisting rights)."
  printf '%s\n' "3. [ ] 1-page creator creative brief template."
  printf '%s\n' "4. [ ] Attribution tracker combining UTM links, unique promo codes, and post-purchase survey lift."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
