#!/usr/bin/env python3
"""Generate the premium Google Ads skill dashboard and one visual example per skill.

Run from anywhere:  python3 showcase/build.py
Outputs:
  dashboard/index.html                  premium catalog of every skill
  dashboard/examples/<slug>.html        a high-end visual sample of each skill's output
  skills/google-ads-<slug>/assets/example.html   portable copy of the same sample

The catalog below is the source of truth for titles/categories. Script chips are
read live from each skill's scripts/ folder, so the dashboard reflects reality.
"""

import os
import glob
import theme as T
from theme import (
    esc, panel, kpis, table, tag, bars, ring, ad_preview, meter, reco,
    funnel, checklist, code, slides, gantt, CATEGORY_COLOR, STATUS_LABEL,
)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS_DIR = os.path.join(ROOT, "skills")

# slug, title, category, status, tagline, description
CATALOG = [
    ("research", "Market & Advertiser Research", "Research & Planning", "new",
     "Know the market before you spend a cent.",
     "Structures market, demand, and competitor research into a brief: ICP and personas, a prioritized search-query list, the SERP landscape, audience-signal hypotheses, and offer angles to test."),
    ("keyword-research", "Keyword Research & Planning", "Research & Planning", "new",
     "Seeds in, structured keyword plan out.",
     "Expands seed terms into exact, phrase, and broad variants, classifies intent, groups them into themed ad groups, and mines search-terms reports for negative keywords."),
    ("competitor-intel", "Competitor Intelligence", "Research & Planning", "hybrid",
     "Win the auction and the comparison.",
     "Builds conquesting keyword sets, a win/tie/loss gap matrix, and a client-ready battlecard, and reads Auction Insights into concrete actions."),
    ("media-plan", "Quarterly Media Plan", "Research & Planning", "hybrid",
     "A budget with a roadmap attached.",
     "Allocates a quarterly budget across campaign types by efficiency, with conservative, moderate, and aggressive scenarios and a phased 90-day rollout."),
    ("roast", "Strategy Roast Council", "Research & Planning", "adapted",
     "Five critics tear your plan apart before you spend.",
     "Convenes a five-persona adversarial council to pressure-test a Google Ads idea, campaign, media plan, budget, or offer, then a Judge returns one GO, RESHAPE, or KILL verdict with the cheapest 48-hour test to de-risk it before budget goes live."),
    ("campaign-setup", "Campaign Setup & Bulk Upload", "Build & Launch", "new",
     "From structure to an import-ready CSV.",
     "Designs the account structure with naming conventions and match-type strategy, then emits a Google Ads Editor bulk-upload CSV with a pre-launch checklist."),
    ("ad-copy", "RSA & Performance Max Copy", "Build & Launch", "adapted",
     "Copy that fits the box and the policy.",
     "Writes and validates Responsive Search Ads and Performance Max assets against character limits and policy, and estimates Ad Strength with concrete fixes."),
    ("funnel", "Funnel & Conversion Tracking", "Build & Launch", "hybrid",
     "Protect the click after the click.",
     "Audits landing-page conversion readiness and ad-to-page message match, scores landing-page experience, and verifies conversion-tracking integrity."),
    ("forecast", "Budget & Results Forecast", "Optimize & Measure", "hybrid",
     "Spend, clicks, conversions, ROAS.",
     "Forecasts impressions, clicks, conversions, revenue, and ROAS from budget and benchmarks, with best, likely, and worst scenarios and a monthly ramp."),
    ("bidding", "Bid Strategy Advisor", "Optimize & Measure", "hybrid",
     "The right Smart Bidding call, with guardrails.",
     "Recommends among Manual CPC, Maximize Conversions, Target CPA, Target ROAS, and more, sets the target value, and flags data and policy guardrails."),
    ("reporting", "Reporting & QBR", "Optimize & Measure", "adapted",
     "From raw metrics to a board-ready story.",
     "Turns campaign data into a KPI dashboard, winners and losers, attribution comparison, and a 2x2 recommendation list across weekly, monthly, and QBR cadences."),
    ("audit", "Account Health Audit", "Optimize & Measure", "adapted",
     "A weighted score and a fix list.",
     "Runs a weighted account-health audit across conversion tracking, wasted spend, structure, keywords, ads, and settings, with quick wins and Quality Score estimates."),
    ("ab-testing", "A/B Test & Experiments", "Optimize & Measure", "adapted",
     "Tests that reach significance.",
     "Sizes Google Ads experiments from baseline and minimum detectable effect, estimates duration, and reads observed lift and significance without calling tests early."),
    ("presentation", "Client Proposal Deck", "Deliverables", "new",
     "A deck that closes and renews.",
     "Structures a proposal or QBR deck outline, slide by slide, as Headline, Data, Narrative, and Ask, ready for a slide renderer to produce the .pptx."),
]

CATEGORY_ORDER = ["Research & Planning", "Build & Launch", "Optimize & Measure", "Deliverables"]
CATEGORY_BLURB = {
    "Research & Planning": "Understand the market and shape the plan.",
    "Build & Launch": "Construct the account and ship it cleanly.",
    "Optimize & Measure": "Forecast, bid, audit, test, and report.",
    "Deliverables": "Package the work for the client.",
}


def ships_for(slug):
    d = os.path.join(SKILLS_DIR, f"google-ads-{slug}", "scripts")
    if not os.path.isdir(d):
        return []
    return sorted(os.path.basename(p) for p in glob.glob(os.path.join(d, "*.py")))


# ----------------------------------------------------------------------------
# Per-skill visual examples. Each returns the inner body HTML.
# Running example advertiser: "Lumen Analytics", a B2B project-management SaaS.
# ----------------------------------------------------------------------------

def ex_research():
    icp = table(
        ["Segment", "Primary role", "Trigger", ("Search behavior", False)],
        [
            ["Mid-market ops", "Director of Operations", "Tool sprawl, missed deadlines", "best project management software"],
            ["Agencies", "Agency owner", "Client visibility complaints", "client project tracking tool"],
            ["Engineering", "Eng manager", "Sprint chaos", "jira alternative for teams"],
        ],
    )
    queries = ('<span class="o">01</span>  best project management software for agencies\n'
               '<span class="o">02</span>  "asana alternative" review site:g2.com\n'
               '<span class="o">03</span>  project management tool pricing comparison\n'
               '<span class="o">04</span>  why teams switch from monday.com\n'
               '<span class="o">05</span>  project management software for 50 person team')
    aud = table(
        ["Research signal", "Google audience", ("Layer", False)],
        [
            ["Comparing tools now", tag("In-market: Business Software", "good"), "Observation then target"],
            ["Visited pricing page", tag("Custom: pricing URL visitors", "good"), "RLSA"],
            ["Uses Jira / Asana", tag("Custom intent: competitor terms", "warn"), "Search + Demand Gen"],
        ],
    )
    return (
        kpis([
            ("Addressable searches / mo", "48,400", "+12% QoQ", "up"),
            ("Average CPC band", "$4.10 - $8.30", None, "flat"),
            ("Active paid competitors", "9", None, "flat"),
            ("Recommended test budget", "$18k / mo", None, "flat"),
        ])
        + panel("Ideal customer profile", icp)
        + '<div class="cols c2">'
        + panel("Prioritized research queries", code("research_brief.py output", queries))
        + panel("Audience signals mapped to Google audiences", aud)
        + "</div>"
        + panel("Offer angles to test", reco([
            ("Lead with onboarding speed: live in a day, not a quarter", "High impact", "Low effort"),
            ("Anchor against per-seat pricing of incumbents", "High impact", "Med effort"),
            ("Agency-specific landing page and client-portal proof", "Med impact", "Med effort"),
        ]))
    )


def ex_keyword_research():
    kt = table(
        ["Keyword", ("Match", False), "Intent", ("Vol/mo", True), ("CPC", True), "Ad group"],
        [
            ["project management software", "Phrase", tag("Commercial", "warn"), ("18,100", True), ("$7.40", True), "Category"],
            ["asana alternative", "Exact", tag("Commercial", "warn"), ("2,900", True), ("$6.10", True), "Conquest"],
            ["best pm tool for agencies", "Phrase", tag("Commercial", "warn"), ("880", True), ("$5.20", True), "Agency"],
            ["buy project management tool", "Exact", tag("Transactional", "good"), ("390", True), ("$8.90", True), "High-intent"],
            ["what is project management", "Broad", tag("Informational", "mut"), ("12,000", True), ("$1.10", True), "Exclude"],
        ],
    )
    grp = bars([
        ("Category", "62 keywords", 100),
        ("Conquest", "38 keywords", 61),
        ("Agency", "41 keywords", 66),
        ("High-intent", "29 keywords", 47),
        ("Feature-specific", "54 keywords", 87),
    ])
    expand = ('<span class="k">seed</span>  "project management software"\n'
              '<span class="g">exact</span>   [project management software]\n'
              '<span class="g">phrase</span>  "project management software"\n'
              '<span class="g">broad</span>   project management software\n'
              '<span class="o">+mods</span>  best / for agencies / pricing / for teams')
    negs = checklist([
        ("free", "fail", "high spend, zero conversions"),
        ("jobs / careers", "fail", "non-buyer intent"),
        ("template / templates", "warn", "informational"),
        ("tutorial / how to", "warn", "informational"),
        ("crack / torrent", "fail", "brand-safety"),
    ])
    return (
        kpis([
            ("Seed terms", "12", None, "flat"),
            ("Keywords generated", "284", None, "flat"),
            ("Themed ad groups", "7", None, "flat"),
            ("Suggested negatives", "36", None, "flat"),
        ])
        + panel("Keyword plan", kt)
        + '<div class="cols c2">'
        + panel("Ad-group distribution", grp)
        + panel("Match-type expansion", code("keyword_expander.py", expand))
        + "</div>"
        + panel("Negative keywords mined from search terms", negs)
    )


def ex_competitor_intel():
    win = '<ul style="margin:0;padding-left:18px;color:#9aa0b4;line-height:2">' \
          '<li>One-day onboarding vs multi-week setup</li>' \
          '<li>Flat per-workspace pricing, not per-seat</li>' \
          '<li>Native client portal</li></ul>'
    lose = '<ul style="margin:0;padding-left:18px;color:#9aa0b4;line-height:2">' \
           '<li>Smaller integration marketplace</li>' \
           '<li>No native mobile time tracking</li>' \
           '<li>Lower brand recognition</li></ul>'
    ck = table(
        ["Cluster", ("Keywords", True), "Suggested RSA angle", ("Policy", False)],
        [
            ["asana alternative", ("9", True), "Switch in a day, keep your history", tag("OK", "good")],
            ["monday.com vs lumen", ("7", True), "Flat pricing beats per-seat", tag("No competitor in ad text", "warn")],
            ["jira for non-engineers", ("11", True), "PM power without the learning curve", tag("OK", "good")],
        ],
    )
    wtl = bars([
        ("vs Asana", "Win 7 / Tie 3 / Loss 2", 72, "#5fe3c0"),
        ("vs monday.com", "Win 6 / Tie 4 / Loss 2", 58, "#e8b873"),
        ("vs Jira", "Win 8 / Tie 2 / Loss 1", 80, "#5fe3c0"),
        ("vs Trello", "Win 5 / Tie 2 / Loss 4", 45, "#f08a8a"),
    ])
    return (
        kpis([
            ("Competitors mapped", "4", None, "flat"),
            ("Conquest keywords", "38", None, "flat"),
            ("Overall win rate", "62%", None, "up"),
            ("Exploitable gaps", "5", None, "flat"),
        ])
        + '<div class="cols c2">'
        + panel("Where you win", win)
        + panel("Where they win", lose)
        + "</div>"
        + panel("Conquest keyword clusters", ck)
        + panel("Win / tie / loss matrix", wtl)
    )


def ex_media_plan():
    alloc = table(
        ["Campaign type", ("Share", True), ("Monthly", True), ("Target CPA", True), "Role"],
        [
            ["Brand Search", ("8%", True), ("$4,160", True), ("$22", True), "Defend"],
            ["Non-brand Search", ("34%", True), ("$17,680", True), ("$96", True), "Acquire"],
            ["Performance Max", ("28%", True), ("$14,560", True), ("$88", True), "Scale"],
            ["Demand Gen", ("16%", True), ("$8,320", True), ("$120", True), "Prospect"],
            ["YouTube", ("9%", True), ("$4,680", True), ("$140", True), "Awareness"],
            ["Testing reserve", ("5%", True), ("$2,600", True), ("--", True), "Learn"],
        ],
    )
    g = gantt([
        ("Foundation & tracking", 0, 2, "Setup"),
        ("Brand + non-brand launch", 1, 3, "Launch"),
        ("Performance Max ramp", 3, 4, "Ramp"),
        ("Demand Gen + YouTube", 6, 3, "Expand"),
        ("Scale winners", 9, 3, "Scale"),
    ], weeks=12)
    return (
        kpis([
            ("Quarter budget", "$156,000", None, "flat"),
            ("Campaign types", "6", None, "flat"),
            ("Blended target CPA", "$94", None, "flat"),
            ("Forecast conversions", "1,640", "+38% QoQ", "up"),
        ])
        + panel("Budget allocation by campaign type (moderate scenario)", alloc)
        + panel("Scenario range", kpis([
            ("Conservative conv.", "1,180", "ROAS 3.1x", "flat"),
            ("Moderate conv.", "1,640", "ROAS 3.9x", "up"),
            ("Aggressive conv.", "2,050", "ROAS 3.4x", "up"),
            ("Learning period", "3-4 weeks", None, "flat"),
        ]))
        + panel("90-day rollout", g)
    )


def ex_campaign_setup():
    tree = (
        '<div style="font-family:\'JetBrains Mono\',monospace;font-size:13px;line-height:2;color:#9aa0b4">'
        '<div style="color:#eceef4">LUM_Search_Brand_US</div>'
        '<div>&nbsp;&nbsp;├─ AG: Brand Core &nbsp;<span style="color:#5fe3c0">[exact, phrase]</span></div>'
        '<div>&nbsp;&nbsp;└─ AG: Brand + Reviews</div>'
        '<div style="color:#eceef4;margin-top:8px">LUM_Search_Nonbrand_US</div>'
        '<div>&nbsp;&nbsp;├─ AG: Category &nbsp;<span style="color:#5fe3c0">[phrase]</span></div>'
        '<div>&nbsp;&nbsp;├─ AG: Agency &nbsp;<span style="color:#5fe3c0">[phrase]</span></div>'
        '<div>&nbsp;&nbsp;└─ AG: High-intent &nbsp;<span style="color:#5fe3c0">[exact]</span></div>'
        '<div style="color:#eceef4;margin-top:8px">LUM_PMax_Prospecting_US</div>'
        '<div>&nbsp;&nbsp;└─ Asset group: Core + audience signals</div></div>'
    )
    csv = ('<span class="o">Campaign,Ad Group,Keyword,Match Type,Max CPC,Final URL</span>\n'
           'LUM_Search_Nonbrand_US,Category,project management software,Phrase,7.50,https://lumen.io/pm\n'
           'LUM_Search_Nonbrand_US,Agency,project tool for agencies,Phrase,5.40,https://lumen.io/agencies\n'
           'LUM_Search_Nonbrand_US,High-intent,[buy project management tool],Exact,8.90,https://lumen.io/trial')
    chk = checklist([
        ("Conversion tracking + Enhanced Conversions live", "ok"),
        ("GA4 imported, primary action = qualified lead", "ok"),
        ("Universal negative list applied", "ok"),
        ("Sitelink, callout, structured snippet assets", "ok"),
        ("Budgets and Target CPA set per campaign", "warn", "PMax target pending data"),
        ("Final URL suffix and auto-tagging", "ok"),
    ])
    return (
        kpis([
            ("Campaigns", "4", None, "flat"),
            ("Ad groups", "14", None, "flat"),
            ("Keywords", "168", None, "flat"),
            ("RSAs queued", "14", None, "flat"),
        ])
        + '<div class="cols c2">'
        + panel("Recommended account structure", tree)
        + panel("Pre-launch checklist", chk)
        + "</div>"
        + panel("Google Ads Editor bulk-upload CSV", code("editor_csv_generator.py", csv))
    )


def ex_ad_copy():
    a1 = ad_preview("lumen.io/project-management",
                    ["Project Management, Simplified", "Live in a Day", "Try Free for 14 Days"],
                    "Plan, track, and ship work in one place. No per-seat pricing. Free 14-day trial.")
    chips = '<div class="ships">' + "".join(
        f'<span class="s">{esc(h)}</span>' for h in [
            "Project Management, Simplified", "Live in a Day", "Flat Pricing, No Per-Seat",
            "Built for Agencies", "Try Free for 14 Days", "Switch in Minutes",
            "One Tool for Every Team", "Trusted by 4,000+ Teams"]
    ) + "</div>"
    pol = checklist([
        ("All 15 headlines within 30 characters", "ok"),
        ("4 descriptions within 90 characters", "ok"),
        ("No competitor names in ad text", "ok"),
        ("No unverifiable superlatives", "warn", "review 'best' in headline 9"),
        ("No excessive capitalization or punctuation", "ok"),
    ])
    return (
        kpis([
            ("Headlines", "15", None, "flat"),
            ("Descriptions", "4", None, "flat"),
            ("Ad Strength", "Excellent", None, "up"),
            ("Policy flags", "1", None, "flat"),
        ])
        + panel("Responsive search ad preview", a1)
        + '<div class="cols c2">'
        + panel("Ad Strength estimate", meter("Excellent") + '<div class="note">15 unique headlines, strong keyword inclusion, varied lengths, no over-pinning.</div>')
        + panel("Policy and editorial check", pol)
        + "</div>"
        + panel("Headline asset pool", chips)
    )


def ex_funnel():
    r = ring(78, "Landing-page experience: Good", "CTA, social proof, and mobile pass. Form friction is the gap.", "#5fe3c0")
    fn = funnel([
        ("Impressions", 240000),
        ("Clicks", 7200),
        ("Landing views", 6840),
        ("Form starts", 1230),
        ("Leads", 410),
    ])
    ct = checklist([
        ("Conversion action: Qualified Lead (primary)", "ok"),
        ("Enhanced Conversions for Leads", "fail", "not enabled, recover 8-12% of conversions"),
        ("GA4 import aligned to last-click", "warn", "switch to data-driven at 50+ conv/mo"),
        ("Consent Mode v2", "ok"),
        ("Pageview used as a conversion", "fail", "remove, inflates volume"),
    ])
    return (
        kpis([
            ("LP experience score", "78 / 100", None, "up"),
            ("Click to lead rate", "5.7%", "+0.9 pt", "up"),
            ("Biggest drop-off", "Form start", None, "down"),
            ("Tracking gaps", "2 critical", None, "down"),
        ])
        + '<div class="cols c2">'
        + panel("Landing-page experience", r)
        + panel("Conversion-tracking integrity", ct)
        + "</div>"
        + panel("Post-click funnel drop-off", fn)
    )


def ex_forecast():
    ft = table(
        ["Stage", ("Worst", True), ("Likely", True), ("Best", True)],
        [
            ["Monthly spend", ("$52,000", True), ("$52,000", True), ("$52,000", True)],
            ["Impressions", ("1.05M", True), ("1.18M", True), ("1.30M", True)],
            ["Clicks", ("6,300", True), ("7,400", True), ("8,400", True)],
            ["Avg CPC", ("$8.25", True), ("$7.00", True), ("$6.20", True)],
            ["Conv. rate", ("4.2%", True), ("5.4%", True), ("6.5%", True)],
            ["Conversions", ("265", True), ("400", True), ("546", True)],
            ["Revenue", ("$159k", True), ("$240k", True), ("$328k", True)],
            [("ROAS", False), (tag("3.1x", "warn"), False), (tag("4.6x", "good"), False), (tag("6.3x", "good"), False)],
        ],
    )
    ramp = bars([
        ("Month 1 (learning)", "210 conv", 53),
        ("Month 2", "360 conv", 90),
        ("Month 3", "400 conv", 100),
    ])
    return (
        kpis([
            ("Likely conversions / mo", "400", None, "up"),
            ("Likely CPA", "$130", None, "flat"),
            ("Likely ROAS", "4.6x", None, "up"),
            ("Break-even ROAS", "1.8x", None, "flat"),
        ])
        + panel("12-month-rate forecast by scenario", ft)
        + panel("Ramp to steady state", ramp)
        + '<div class="note">Planning estimates from category benchmarks and stated margin. Validate against the first 30 days of live data.</div>'
    )


def ex_bidding():
    big = (
        '<div style="display:flex;gap:24px;align-items:center;flex-wrap:wrap">'
        '<div style="flex:1;min-width:220px"><div class="eyebrow">Recommended strategy</div>'
        '<div style="font-family:\'Fraunces\',serif;font-size:34px;margin:8px 0">Target ROAS</div>'
        '<div style="color:#9aa0b4">Set target to <b style="color:#eceef4">450%</b>, raise to 550% after 4 weeks.</div></div>'
        '<div style="flex:1;min-width:220px">' + bars([
            ("Conversions / mo", "412 (needs 30+)", 100, "#5fe3c0"),
            ("Value tracking", "Enabled", 100, "#5fe3c0"),
            ("Account maturity", "Established", 85, "#8aa2ff"),
        ]) + "</div></div>"
    )
    guards = checklist([
        ("412 conversions in 30 days clears the Target ROAS threshold", "ok"),
        ("Conversion value tracking is live and accurate", "ok"),
        ("Do not combine broad match with manual CPC", "ok"),
        ("Hold target steady through the 2-week learning period", "warn"),
        ("Avoid more than 20% target changes per week", "warn"),
    ])
    adj = table(
        ["Dimension", "Adjustment", ("Rationale", False)],
        [
            ["Device: mobile", tag("Let Smart Bidding manage", "mut"), "tROAS sets device bids"],
            ["Location: top metros", tag("+ signal via audiences", "good"), "Higher LTV regions"],
            ["Schedule", tag("All-day", "mut"), "No manual dayparting under tROAS"],
        ],
    )
    return (
        panel("", big)
        + '<div class="cols c2">'
        + panel("Guardrails", guards)
        + panel("Bid adjustments", adj)
        + "</div>"
    )


def ex_reporting():
    dash = table(
        ["Metric", ("This period", True), ("Prior", True), ("Change", True), "Status"],
        [
            ["Spend", ("$51,200", True), ("$48,900", True), ("+4.7%", True), tag("On plan", "good")],
            ["Conversions", ("438", True), ("361", True), ("+21.3%", True), tag("Ahead", "good")],
            ["CPA", ("$117", True), ("$135", True), ("-13.3%", True), tag("Ahead", "good")],
            ["ROAS", ("4.8x", True), ("4.1x", True), ("+0.7x", True), tag("Ahead", "good")],
            ["Search Impr. Share", ("61%", True), ("58%", True), ("+3 pt", True), tag("Watch", "warn")],
        ],
    )
    wl = '<div class="cols c2">' + panel("Winners", bars([
        ("PMax: Prospecting", "ROAS 6.2x", 100, "#5fe3c0"),
        ("Search: Agency", "ROAS 5.4x", 87, "#5fe3c0"),
    ])) + panel("Underperformers", bars([
        ("Display: Retargeting", "ROAS 1.4x", 28, "#f08a8a"),
        ("Search: Broad category", "CPA $210", 40, "#e8b873"),
    ])) + "</div>"
    rc = reco([
        ("Shift 15% of Display budget into PMax Prospecting", "High impact", "Low effort"),
        ("Add 12 negatives to Broad category ad group", "Med impact", "Low effort"),
        ("Test tROAS lift on Agency campaign", "High impact", "Med effort"),
    ])
    return (
        panel("KPI dashboard (month over month)", dash)
        + wl
        + panel("Prioritized recommendations (impact / effort)", rc)
    )


def ex_audit():
    r = ring(72, "Account health: B-", "Solid structure, but conversion tracking and wasted spend cost you.", "#e8b873")
    cat = bars([
        ("Conversion tracking", "60 / 100", 60, "#f08a8a"),
        ("Wasted spend", "65 / 100", 65, "#e8b873"),
        ("Account structure", "88 / 100", 88, "#5fe3c0"),
        ("Keywords & match types", "74 / 100", 74, "#e8b873"),
        ("Ads & assets", "82 / 100", 82, "#5fe3c0"),
        ("Settings", "78 / 100", 78, "#5fe3c0"),
    ])
    find = table(
        ["Finding", "Severity", ("Lever", False)],
        [
            ["Enhanced Conversions off", tag("Critical", "bad"), "Recover 8-12% conversions"],
            ["No search-terms review in 60 days", tag("High", "warn"), "Mine negatives weekly"],
            ["3 ad groups with a single RSA", tag("High", "warn"), "Add 2nd RSA, raise Ad Strength"],
            ["Broad match on manual CPC", tag("Critical", "bad"), "Move to Smart Bidding"],
            ["Missing sitelink assets on 2 campaigns", tag("Medium", "mut"), "Add 4 sitelinks each"],
        ],
    )
    return (
        '<div class="cols c2">'
        + panel("Overall health", r)
        + panel("Category scores", cat)
        + "</div>"
        + panel("Prioritized findings", find)
        + panel("Quick wins this week", reco([
            ("Enable Enhanced Conversions for Leads", "High impact", "Low effort"),
            ("Pause broad match on manual-CPC ad groups", "High impact", "Low effort"),
            ("Add a second RSA to thin ad groups", "Med impact", "Low effort"),
        ]))
    )


def ex_ab_testing():
    setup = kpis([
        ("Baseline CVR", "5.4%", None, "flat"),
        ("Min. detectable effect", "+12%", None, "flat"),
        ("Sample / arm", "9,140 clicks", None, "flat"),
        ("Est. duration", "18 days", None, "flat"),
    ])
    res = table(
        ["Variant", ("Clicks", True), ("Conv.", True), ("CVR", True), "Result"],
        [
            ["A: Control RSA", ("4,710", True), ("254", True), ("5.39%", True), tag("baseline", "mut")],
            ["B: Benefit-led RSA", ("4,690", True), ("319", True), ("6.80%", True), tag("+26% lift", "good")],
        ],
    )
    sig = bars([
        ("Control CVR", "5.39%", 79, "#9aa0b4"),
        ("Variant CVR", "6.80%", 100, "#5fe3c0"),
    ])
    return (
        panel("Experiment design", setup)
        + panel("Significance readout", res
                + '<div class="note" style="font-style:normal;color:#5fe3c0;margin-top:14px">'
                  'Significant at 95% confidence (p = 0.011). Variant B wins. Safe to roll out.</div>')
        + panel("Conversion-rate comparison", sig)
    )


def ex_presentation():
    sl = slides([
        (1, "Cover", "Lumen Analytics: Q3 Paid Search Proposal"),
        (2, "Situation", "Where the account is today"),
        (3, "Opportunity", "48k unmet searches per month"),
        (4, "Plan", "Structure, budget, and 90-day rollout"),
        (5, "Forecast", "400 conversions/mo at 4.6x ROAS"),
        (6, "The Ask", "Approve $52k/mo test budget"),
    ], color="#c79bff")
    narr = (
        '<div style="display:grid;gap:14px">'
        '<div><div class="eyebrow">Headline</div><div style="font-family:\'Fraunces\',serif;font-size:22px;margin-top:6px">'
        'We can capture 48,000 searches a month we are not showing up for.</div></div>'
        '<div><div class="eyebrow">Data</div><div style="color:#9aa0b4;margin-top:6px">'
        'Search Impression Share is 22% on non-brand. Competitors appear on 61% of your core terms.</div></div>'
        '<div><div class="eyebrow">Narrative</div><div style="color:#9aa0b4;margin-top:6px">'
        'A structured non-brand and PMax build closes the gap without cannibalizing brand.</div></div>'
        '<div><div class="eyebrow">Ask</div><div style="color:#eceef4;margin-top:6px;font-weight:600">'
        'Approve a $52k/month test budget for one quarter.</div></div></div>'
    )
    return (
        panel("Proposal deck outline", sl)
        + panel("Slide 03 narrative breakdown", narr)
        + '<div class="note">Outline exports as JSON for a PptxGenJS renderer to produce the branded .pptx.</div>'
    )


def ex_roast():
    verdict = (
        '<div style="display:flex;gap:20px;align-items:center;flex-wrap:wrap;margin-bottom:6px">'
        '<div style="font-family:\'Fraunces\',serif;font-size:46px;line-height:1;color:#e8b873">RESHAPE</div>'
        '<span class="pill" style="border-color:rgba(232,184,115,.4);color:#e8b873">Confidence: medium</span></div>'
        '<div style="font-size:17px;margin-top:8px">Do not open on broad category terms at full budget. '
        'Start high-intent and brand-defended, prove the CPA, then scale.</div>'
        '<div class="note" style="font-style:normal;margin-top:12px">The unit economics only clear the target on '
        'high-intent traffic. Broad category CPC near $7 with a 4 to 5 percent conversion rate puts CPA around $150, '
        'above the $96 goal, until the landing page and negatives are tightened.</div>'
    )
    risk = '<div style="color:#9aa0b4">Burning 60 percent of the budget on the broad term ' \
           '"project management software" before the landing page is proven to convert.</div>'
    upside = '<div style="color:#9aa0b4">48,000 unmet searches a month. At a tightened 6.5 percent conversion ' \
             'rate the $96 CPA is reachable and ROAS clears 4x.</div>'
    test = '<div style="color:#eceef4;font-weight:600;margin-bottom:6px">Run a $1,500 high-intent exact-match ad ' \
           'group for 48 hours.</div><div style="color:#9aa0b4">Read the true CPC and click-to-lead rate before ' \
           'committing the category budget. It answers the one question the whole plan rests on.</div>'
    council = table(
        ["Council member", "Stance", ("Score", True)],
        [
            ["The Contrarian", "Broad match will leak spend before the page converts", (tag("5 / 10", "warn"), "num")],
            ["The Performance Skeptic", "Math works on high-intent, not on category terms", (tag("6 / 10", "warn"), "num")],
            ["The Account Strategist", "Structure is sound if you split intent tiers", (tag("7 / 10", "good"), "num")],
            ["The Researcher", "Auction is contested but demand is real", (tag("6 / 10", "warn"), "num")],
            ["The Searcher", "I would click, but the page must match my query", (tag("7 / 10", "good"), "num")],
        ],
    )
    return (
        panel("The verdict", verdict)
        + '<div class="cols c2">'
        + panel("Biggest risk", risk)
        + panel("Biggest upside", upside)
        + "</div>"
        + panel("The cheapest 48-hour test", test)
        + panel("The council", council)
        + '<div class="note">Five persona agents run in parallel and score their own dimension. '
        'The Judge resolves the tension into one call, never an average.</div>'
    )


EXAMPLES = {
    "research": ex_research, "keyword-research": ex_keyword_research,
    "competitor-intel": ex_competitor_intel, "media-plan": ex_media_plan,
    "roast": ex_roast,
    "campaign-setup": ex_campaign_setup, "ad-copy": ex_ad_copy, "funnel": ex_funnel,
    "forecast": ex_forecast, "bidding": ex_bidding, "reporting": ex_reporting,
    "audit": ex_audit, "ab-testing": ex_ab_testing, "presentation": ex_presentation,
}


# ----------------------------------------------------------------------------
# Renderers
# ----------------------------------------------------------------------------

def header(active="catalog"):
    return (
        '<div class="top"><div class="wrap"><div class="brand"><span class="dot"></span>'
        'Google Ads <small>Skill Suite</small></div>'
        f'<div class="meta"><span>v0.1.0</span><span><b>{len(CATALOG)}</b> skills</span>'
        '<span><b>30+</b> tools</span></div></div></div>'
    )


def render_dashboard():
    total_scripts = sum(len(ships_for(s[0])) for s in CATALOG)
    counts = {c: sum(1 for s in CATALOG if s[2] == c) for c in CATEGORY_ORDER}
    seg = "".join(
        f'<span style="width:{counts[c]/len(CATALOG)*100}%;background:{CATEGORY_COLOR[c]}"></span>'
        for c in CATEGORY_ORDER
    )
    legend = "".join(
        f'<span><i style="background:{CATEGORY_COLOR[c]}"></i>{esc(c)} ({counts[c]})</span>'
        for c in CATEGORY_ORDER
    )

    chips = '<button class="chip active" data-f="all">All skills</button>' + "".join(
        f'<button class="chip" data-f="{esc(c)}">{esc(c)}</button>' for c in CATEGORY_ORDER
    )

    grid = ""
    for cat in CATEGORY_ORDER:
        grid += (
            f'<div class="cat-head" data-head="{esc(cat)}"><h2>{esc(cat)}</h2>'
            f'<span>{esc(CATEGORY_BLURB[cat])}</span></div>'
        )
        for slug, title, c, status, tagline, desc in CATALOG:
            if c != cat:
                continue
            color = CATEGORY_COLOR[c]
            ships = ships_for(slug)
            ship_html = "".join(f'<span class="s">{esc(x)}</span>' for x in ships[:3])
            more = f'<span class="s">+{len(ships)-3} more</span>' if len(ships) > 3 else ""
            search_text = esc((title + " " + desc + " " + tagline).lower())
            grid += (
                f'<a class="card" href="examples/{slug}.html" data-cat="{esc(c)}" data-text="{search_text}" '
                f'style="--cc:{color};--ca:{color}">'
                f'<div class="cat">{esc(c)}</div>'
                f'<h3>{esc(title)}</h3><div class="name">google-ads-{esc(slug)}</div>'
                f'<p>{esc(tagline)}</p>'
                f'<div class="ships">{ship_html}{more}</div>'
                f'<div class="foot"><span class="badge {status}">{esc(STATUS_LABEL[status])}</span>'
                f'<span class="view">View example '
                f'<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
                f'stroke-width="2"><path d="M5 12h14M13 6l6 6-6 6"/></svg></span></div></a>'
            )

    body = (
        header()
        + '<div class="hero"><div class="wrap">'
        '<div class="eyebrow">Claude Code plugin</div>'
        '<h1>The complete <em>Google Ads</em> operating system for Claude.</h1>'
        f'<p class="lead">{len(CATALOG)} skills that take a paid-search account from research to '
        'reporting, each shipping dependency-free tools and a live visual example of its output.</p>'
        '<div class="stats">'
    )
    body += (
        f'<div class="stat"><div class="n">{len(CATALOG)}</div><div class="l">Production skills</div></div>'
        f'<div class="stat"><div class="n">{total_scripts}</div><div class="l">Bundled CLI tools</div></div>'
        '<div class="stat"><div class="n">4</div><div class="l">Workflow stages</div></div>'
        '<div class="stat"><div class="n">0</div><div class="l">Python dependencies</div></div>'
        '</div>'
        f'<div class="dist"><div class="row">{seg}</div><div class="legend">{legend}</div></div>'
        '</div></div>'
        '<div class="controls"><div class="wrap">' + chips +
        '<div class="search"><input id="q" type="search" placeholder="Search skills..."></div>'
        '</div></div>'
        '<div class="wrap"><div class="grid" id="grid">' + grid + '</div></div>'
        '<div class="foot-band"><div class="wrap">'
        '<div class="eyebrow">Install</div><div class="cmds">'
        '<div><code>/plugin marketplace add /Users/kastri/google-ads-skills</code></div>'
        '<div><code>/plugin install google-ads@google-ads-skills</code></div></div>'
        '<div class="note">Regenerate this page after editing skills: <code>python3 showcase/build.py</code></div>'
        '</div></div>'
    )

    body += """
<script>
const chips=[...document.querySelectorAll('.chip')];
const cards=[...document.querySelectorAll('.card')];
const heads=[...document.querySelectorAll('.cat-head')];
const q=document.getElementById('q');
let filter='all';
function apply(){
  const term=q.value.trim().toLowerCase();
  cards.forEach(c=>{
    const okCat=filter==='all'||c.dataset.cat===filter;
    const okTxt=!term||c.dataset.text.includes(term);
    c.style.display=(okCat&&okTxt)?'':'none';
  });
  heads.forEach(h=>{
    const cat=h.dataset.head;
    const any=cards.some(c=>c.dataset.cat===cat&&c.style.display!=='none');
    const okCat=filter==='all'||cat===filter;
    h.style.display=(any&&okCat)?'':'none';
  });
}
chips.forEach(ch=>ch.onclick=()=>{chips.forEach(x=>x.classList.remove('active'));ch.classList.add('active');filter=ch.dataset.f;apply();});
q.oninput=apply;
</script>
"""
    return T.page("Google Ads Skill Suite", body)


def render_example(slug, title, cat, status, tagline, desc, back="../index.html"):
    color = CATEGORY_COLOR[cat]
    ships = ships_for(slug)
    ship_pills = "".join(f'<span class="pill mono">{esc(x)}</span>' for x in ships)
    body_inner = EXAMPLES[slug]()
    body = (
        header()
        + '<div class="ex-top"><div class="wrap">'
        f'<a class="back" href="{back}">'
        f'<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">'
        f'<path d="M19 12H5M11 18l-6-6 6-6"/></svg> All skills</a>'
        f'<div class="eyebrow" style="color:{color}">{esc(cat)}</div>'
        f'<h1>{esc(title)}</h1>'
        f'<div class="sub">{esc(desc)}</div>'
        f'<div class="tagrow"><span class="pill mono">google-ads-{esc(slug)}</span>'
        f'<span class="pill">{esc(STATUS_LABEL[status])}</span>{ship_pills}'
        f'<span class="sample-tag">Sample output</span></div>'
        '</div></div>'
        '<div class="wrap">' + body_inner +
        '<div class="foot-band"><div class="note" style="font-style:normal">'
        'Illustrative sample for the fictional advertiser Lumen Analytics. '
        f'Generated by google-ads-{esc(slug)}.</div></div>'
        '</div>'
    )
    return T.page(f"{title} - Google Ads Skill Suite", body)


def main():
    os.makedirs(os.path.join(ROOT, "dashboard", "examples"), exist_ok=True)
    with open(os.path.join(ROOT, "dashboard", "index.html"), "w") as f:
        f.write(render_dashboard())
    n = 1
    for slug, title, cat, status, tagline, desc in CATALOG:
        # canonical interactive copy under dashboard/examples
        with open(os.path.join(ROOT, "dashboard", "examples", f"{slug}.html"), "w") as f:
            f.write(render_example(slug, title, cat, status, tagline, desc, back="../index.html"))
        # portable copy inside the skill
        adir = os.path.join(SKILLS_DIR, f"google-ads-{slug}", "assets")
        os.makedirs(adir, exist_ok=True)
        with open(os.path.join(adir, "example.html"), "w") as f:
            f.write(render_example(slug, title, cat, status, tagline, desc,
                                   back="../../../dashboard/index.html"))
        n += 1
    print(f"Built dashboard + {len(CATALOG)} example pages.")


if __name__ == "__main__":
    main()
