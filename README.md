# Vetting Creators, Structuring Briefs, and Tracking Sponsorship ROI (Thẩm định Creator, lập Brief hiệu suất và đo lường ROI tài trợ)

> **Category / Danh mục:** Growth, Paid Ads & CRO | **Repository:** `vbc-official/gro-influencer-creator-sponsorship-roi` | **License:** MIT

- **EN:** Vets influencers for authentic audience engagement, structures performance-oriented creative briefs with usage rights, and tracks sponsorship ROI via unique codes and links.
- **VI:** **Thẩm định Creator, lập Brief hiệu suất và đo lường ROI tài trợ** - Sàng lọc influencer dựa trên tương tác thực, soạn thảo brief sáng tạo hướng hiệu suất kèm quyền sử dụng nội dung và theo dõi ROI tài trợ qua mã ưu đãi cùng liên kết riêng.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Vetting Creators, Structuring Briefs, and Tracking Sponsorship ROI** (**Thẩm định Creator, lập Brief hiệu suất và đo lường ROI tài trợ**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Sponsoring YouTube, TikTok, Instagram, or newsletter creators with flat fees, gifting, or hybrid commissions.
- Past creator campaigns generated vanity views without measurable signups or sales.
- Scaling creator content into paid whitelisting / Spark Ads requires clean licensing terms.

**Sample Prompts (EN / VI):**
- *"Use `gro-influencer-creator-sponsorship-roi` to execute Vetting Creators, Structuring Briefs, and Tracking Sponsorship ROI for my current project."*
- *"Áp dụng skill `gro-influencer-creator-sponsorship-roi` (Thẩm định Creator, lập Brief hiệu suất và đo lường ROI tài trợ) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Vetting Creators, Structuring Briefs, and Tracking Sponsorship ROI."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Price creator sponsorships on realistic expected views (median of last 10 non-pinned posts), never follower count.
- Give creators clear talking points and guardrails, not word-for-word scripts that kill authenticity.
- Always negotiate 90-day+ paid usage and whitelisting rights upfront while deal leverage is highest.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Campaign Objective & Target CPA** | Target CAC, AOV/LTV, and budget allocation for creator sponsorships. |
| **Candidate Creator Profiles** | Handles, platform, audience demographics, rate cards, and last 10-15 post performance. |
| **Product & Offer Details** | Key differentiators, proof points, and unique creator discount or landing page offer. |
| **Licensing & Whitelisting Terms** | Required paid ad usage duration, exclusivity window, and FTC disclosure requirements. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Campaign Objective & Target CPA": "<Target CAC, AOV/LTV, and budget allocation for c>",
  "Candidate Creator Profiles": "<Handles, platform, audience demographics, rate c>",
  "Product & Offer Details": "<Key differentiators, proof points, and unique cr>",
  "Licensing & Whitelisting Terms": "<Required paid ad usage duration, exclusivity win>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Vet Creators Beyond Follower Count
  - Calculate median views across the creator's last 10 organic posts (excluding pinned outliers and boosted clips).
  - Check comment quality, audience geo/language match, and engagement rate to filter out engagement pods or bought followers.

### Step 2: Model Fair CPM and Break-Even CPA
  - Compute Effective CPM = (Creator Fee / Expected Median Views) x 1,000 and compare against paid social benchmarks ($15-$35 CPM).
  - Estimate required CTR (0.5-1.5%) and CVR (1-3%) to confirm the fee can realistically break even.

### Step 3: Structure Contracts and Usage Rights
  - Include explicit deliverables, posting window, exclusivity clause (e.g., 30 days category exclusivity), and 90-day paid ad/Spark Ad usage rights.
  - Tie any performance bonus or affiliate tier to verified net sales rather than gross clicks.

### Step 4: Write a High-Converting Creator Brief
  - Provide 1 core hook angle, 3 must-hit proof points, visual product-in-use requirements, and mandatory FTC/disclosure wording.
  - Supply a dedicated vanity URL/UTM link AND a unique creator promo code to capture both click-through and view-through conversions.

### Step 5: Measure Total Blended Impact and Repurpose Winners
  - Track attributed sales via UTM + unique promo code + post-purchase 'How did you hear about us?' survey.
  - Take top-performing creator videos and run them as Whitelisted/Spark Ads to extend ROI beyond organic reach.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Expected Views Baseline = Median views of last 10 non-pinned organic posts (not average, which skews on viral outliers).
- Break-Even Views = (Creator Fee / Target CPA) / (Expected CTR x Expected Landing Page CVR).
- Always pair a trackable UTM link with a unique vanity promo code to capture dark-social/word-of-mouth conversions.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Paying a creator based on 500k followers when their recent reels average only 4,000 views.
- [!] Forgetting to include paid-ad usage rights in the initial contract, then paying 2x later to license a winning video.
- [!] Using a single shared promo code across 10 creators, making per-creator ROI impossible to calculate.

### Verification Checklist
- [ ] Creator vetting scorecard with median view CPM and break-even projections.
- [ ] Standardized creator agreement checklist (deliverables, FTC disclosure, 90-day whitelisting rights).
- [ ] 1-page creator creative brief template.
- [ ] Attribution tracker combining UTM links, unique promo codes, and post-purchase survey lift.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/gro-influencer-creator-sponsorship-roi.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\gro-influencer-creator-sponsorship-roi` (Windows) or `~/.gemini/config/plugins/gro-influencer-creator-sponsorship-roi` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/gro-influencer-creator-sponsorship-roi/` into `.agents/skills/gro-influencer-creator-sponsorship-roi` or `.claude/skills/gro-influencer-creator-sponsorship-roi`.

### Repository Layout / Cấu trúc tệp
```text
gro-influencer-creator-sponsorship-roi/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/gro-influencer-creator-sponsorship-roi/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
