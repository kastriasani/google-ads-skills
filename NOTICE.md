# Attribution and third-party notices

This project is released under the MIT License (see `LICENSE`). It was built by
adapting and distilling open-source material from the projects below. Their
licenses and copyrights are acknowledged here.

## Scripts adapted from community-skills (MIT)

Several Python tools were adapted from **alirezarezvani/claude-skills**
(https://github.com/alirezarezvani/claude-skills), licensed MIT. The proven
calculation logic was kept and re-skinned for Google Ads; emojis and non-ASCII
glyphs were removed. Adapted tools include:

- ROAS and break-even economics (`roas_calculator.py`)
- Account-health scoring (`account_health_scorer.py`)
- Responsive search ad validation (`rsa_validator.py`)
- A/B test sample-size and significance (`sample_size_calculator.py`)
- Landing-page conversion audit and funnel drop-off (`landing_page_audit.py`, `funnel_drop_analyzer.py`)
- Campaign ROI, attribution, and funnel analysis (`campaign_roi_calculator.py`, `attribution_analyzer.py`, `funnel_analyzer.py`)
- Competitor gap matrix (`competitor_gap_matrix.py`)
- Budget allocation and growth modeling (`budget_allocator.py`, `growth_simulator.py`)
- Channel ROI, budget mix, and results forecasting (`channel_roi_analyzer.py`, `budget_mix_optimizer.py`, `results_forecaster.py`)

## Patterns and specification referenced from Anthropic (Apache-2.0)

Skill structure, the SKILL.md frontmatter rules, and the document/deck
conventions follow patterns from **anthropics/skills**
(https://github.com/anthropics/skills) and the Agent Skills specification at
https://agentskills.io. No source-available document skills were copied.

## New work

All Google-Ads-native tools (keyword expansion, negative-keyword mining,
Editor bulk-CSV generation, campaign structure building, bid-strategy advice,
Quality Score estimation, budget forecasting, conversion-tracking checks, deck
outlining, and the dashboard/design system) are original to this repository and
licensed MIT.
