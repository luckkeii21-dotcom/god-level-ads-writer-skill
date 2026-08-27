# Upgrade Log — Living Knowledge Base

This file tracks all updates, additions, and new learnings added to this skill over time.
Every entry should be dated, sourced, and tagged with testing status.

**Testing status tags:**
- `[THEORETICAL]` — Not yet tested in live campaigns
- `[TESTED]` — Tested with results noted
- `[PROVEN WINNER]` — Repeated positive results. Weight heavily in output.

---

## HOW TO ADD AN UPGRADE

When you learn something new — from a YouTube video, a course, a podcast, a winning ad, 
real campaign results, a new hook that's working, or a platform update — tell Claude:

> "Add this to the skill: [paste notes/transcript/learning]"
> or "I learned something new about [topic] — update the skill"
> or "This ad got [result] — add it"

Claude will:
1. Extract the key learnings
2. Identify which reference file to update (or create a new one)
3. Add the content with a date stamp and testing status tag
4. Update this log with what was added and where

---

## UPGRADE ENTRIES

---

### ENTRY 001
**Date:** 2025-04
**Source:** Deep research + Meta Ads Masternote (insider document)
**Added by:** Initial skill build (ad-scriptwriter v1)
**Status:** `[PROVEN WINNER]` — Core foundations, widely validated

**What was added:**
Initial knowledge base from the original ad-scriptwriter skill:
- Framework library: PAS, Hook-Story-Offer, BAB, AIDA, 4Ps, PASTOR, Indirect, Direct
- USA vs. India market differences (cultural, language, CTA, pricing, trust signals)
- Offer construction using Hormozi Grand Slam framework
- Industry playbooks: Med Spa, Dental, Wellness, Coaching, Dealerships, AI/Tech, Herbalife
- CTA and offer library with benchmarks
- Meta ad copy best practices
- Hook library: 18 types + 30+ industry examples
- Second-by-second 60s framework

**Files created:**
- `references/frameworks.md`
- `references/hooks.md`
- `references/industry-playbooks.md`
- `references/india-market.md`
- `references/offer-cta-library.md`

**Client context from v1:**
- Rizz Dial (AI sales automation)
- Phoenix Truxx (NJ truck dealership)
- EvrythingAI (AI marketing agency)
- Haven N Smile (Indian dental clinic)

---

### ENTRY 002
**Date:** 2026-04
**Source:** Human vs AI Writing research (linguistic studies + practitioner analysis)
**Added by:** God-level ads writer v1 rebuild
**Status:** `[PROVEN WINNER]` — Based on documented linguistic research

**What was added:**
Full anti-AI writing rules and Voice DNA framework based on:
- Linguistic studies comparing human vs. AI-generated text
- AI fingerprint research and detection guide analysis
- Practitioner analysis of Claude skill building for writing
- Voice DNA building methodology

**Key rules encoded:**
- Hard ban on em dashes in all output
- Hard ban on contrast-negation patterns ("not just X, it's Y")
- Hard ban on stock transitions and overused AI phrases
- Sentence rhythm variation requirements
- Specificity requirements (numbers, names, dates, places)
- Grammar standards (excellent throughout)
- Conversion Priority Rule for conflict resolution

**Files created/updated:**
- `references/writing-voice.md` (new)
- `SKILL.md` — Writing Constitution section added

---

### ENTRY 003
**Date:** 2026-04
**Source:** Format analysis + platform best practices
**Added by:** God-level ads writer v1 rebuild
**Status:** `[THEORETICAL]` — Format specs based on best practices, not yet fully campaign-tested

**What was added:**
Complete ad format library covering all major ad types:
- Short-form UGC
- Founder-led
- Testimonial
- Faceless/AI-generated
- Influencer-style
- Static image ad (single + carousel)
- Mini VSL (2–5 min)
- Full VSL (10–30 min)
- Platform-specific adaptations: Meta, TikTok, YouTube, LinkedIn

**Files created:**
- `references/ad-formats.md` (new)

---

### ENTRY 004
**Date:** 2026-04
**Source:** Architecture decision — skill rebuild
**Added by:** God-level ads writer v1 rebuild
**Status:** `[THEORETICAL]` — Multi-pass framework, to be validated against output quality

**What was added:**
Multi-pass processing framework in SKILL.md:
- Phase 1: Deep intake
- Phase 2: Strategic Plan (mandatory output before scripts)
- Phase 3: Ad type + format selection
- Phase 4: Write (with Writing Constitution applied)
- Phase 5: Self-critique + rewrite pass
- Phase 6: Delivery (minimum deliverables)

Conversion Priority Rule and Prioritization Rules framework added.

**Files updated:**
- `SKILL.md` — Complete rewrite

---

## QUICK REFERENCE: WHERE THINGS LIVE

| Topic | File |
|-------|------|
| Script structures and frameworks | `references/frameworks.md` |
| Hook types, examples, data | `references/hooks.md` |
| Industry-specific angles, offers, CTAs | `references/industry-playbooks.md` |
| India market (Hinglish, WhatsApp, culture) | `references/india-market.md` |
| Offer construction, CTAs, urgency, risk reversal | `references/offer-cta-library.md` |
| All ad format specifications | `references/ad-formats.md` |
| Anti-AI writing rules, Voice DNA, human writing | `references/writing-voice.md` |
| Client-specific context | `references/clients/[client-name].md` |
| New industry added after initial build | `references/[industry-name].md` |

---

---

### ENTRY 005
**Date:** 2026-04
**Source:** Meta Andromeda era deep research report (2025–2026 benchmarks, Gemini debrief)
**Added by:** User — Resource batch 1
**Status:** `[PROVEN WINNER]` for structural/architectural rules | `[TESTED]` for benchmarks

**What was added:**

1. **Creative Hierarchy** — Concept vs. Angle vs. Hook vs. Body vs. CTA taxonomy integrated
   into SKILL.md core principles and Strategic Plan template (steps 4 and 5)

2. **Visual Swings Rule** — Meta Lattice Entity ID clustering: ads with similar opening
   3 seconds are treated as one concept by the algorithm, raising CPMs and limiting learning.
   Each concept must have a visually distinct opening.

3. **Campaign architecture** — Full testing and scaling framework:
   - Wednesday launch cadence
   - ABO for testing (5–8 creatives per batch), CBO/Advantage+ for scaling
   - 50 conversions/week to exit learning phase
   - 8–12 new variants per month target
   - "Scale concepts not ads" principle

4. **Performance benchmarks 2025** — CPL $27.66 (+26% YoY), CTR 2.59%, thumb-stop >25%,
   static CTR >1.5%. Track Cost Per Opportunity and Lead-to-SQL, not just CPL.

5. **Us vs. Them framework** — Mid-funnel differentiation format added to frameworks.md
   (Section 10). For solution-aware audiences comparing options.

6. **Lead magnet intelligence** — Utility tools (calculators, specific checklists, quizzes)
   outperform generic PDFs. Added to offer-cta-library.md Section 1a.

7. **"Creative is the targeting"** principle formally integrated into SKILL.md core section.

**Files created/updated:**
- `SKILL.md` — Creative Hierarchy section, Visual Swings Rule, Strategic Plan steps 4+5 updated
- `references/campaign-architecture.md` (new file)
- `references/frameworks.md` — Section 10 (Us vs. Them) added
- `references/offer-cta-library.md` — Section 1a (Lead Magnet Intelligence) added

**Conflicts with existing knowledge:** None. All additions are complementary.

---

### ENTRY 006
**Date:** 2026-05-18
**Source:** Nathan / Blue Sense Digital — "New Era Advertising Masterclass" YouTube transcript (April 2026)
**Added by:** User
**Status:** `[PROVEN WINNER]` — Insider Meta documentation + 8 years of media-buying observation across multi-million-dollar accounts

**What was added:**

1. **Concept = Persona × Angle × Offer × Format** taxonomy integrated into the Creative
   Hierarchy section of SKILL.md. New testing priority order: angle > offer > persona > format.
   Most teams test in the reverse order — wrong.

2. **Hyper-specific persona requirement** added to Strategic Plan step 5a. Generic personas
   ("busy professional," "health-conscious parent") will produce generic creative. Examples
   of good vs bad personas now in SKILL.md.

3. **Frequency diagnostic** added to SKILL.md — cold ads >2.0 frequency = creative fatigue +
   insufficient concept diversity. Read the account before briefing variations.

4. **Bridge Rule (#12 in script rules)** — never jump from hook to product. Walk the
   awareness ladder. Introduce product LATE in long-form scripts. Late reveals convert
   higher per remaining viewer despite lower raw view count.

5. **Problem-led, not persona-callout rule (#13)** — "Hey moms over 40" loses to "If
   you've been waking up exhausted..." Lead with the problem.

6. **Specificity multiplier (#14)** — replace every vague claim with a specific number,
   name, or timeframe.

7. **5-criteria Hook Grading System** added to `references/hooks.md`:
   Clarity / Relevance (problem-led) / Novelty / Specificity / Credibility

8. **9 Hook Strategies** added to `references/hooks.md`:
   Problem agitation, contrarian truth, specific proof, curiosity gap, truth bomb about
   price, psychological confrontation, sensory/ASMR, founder origin, social proof opener.

9. **Hook Bridge Rule** added to `references/hooks.md` — common bridge failure pattern + fix.

10. **Hook Rotation as a Lifeline** added to `references/hooks.md` — new hook = new
    Creative ID. Hook rotation is the cheapest creative work that exists. Example: $100K +
    $100K from hook swaps.

11. **Metric Reliability Hierarchy** added to `references/campaign-architecture.md`:
    Amount spent > Campaign ROAS > Adset ROAS > CPC/CTR > Hook/Hold (diagnostic) > Ad ROAS (last).
    Plus the sequencing-attribution problem explanation.

12. **DPA Warning section** added to `references/campaign-architecture.md` — the death-spiral
    pattern + cap rule + incremental attribution requirement.

13. **Cross-skill pointer** — escalation rules for when to invoke `creative-engine`
    sister skill instead of (or alongside) this writing skill.

**Files updated:**
- `SKILL.md` — Creative Hierarchy expanded with Concept = P×A×O×F; Strategic Plan step 5a added; script rules 12–14 added; cross-skill pointer added at bottom
- `references/hooks.md` — 5-criteria grading + 9 strategies + bridge rule + hook rotation
- `references/campaign-architecture.md` — Metric Reliability Hierarchy + DPA Warning sections

**Conflicts with prior knowledge:** None. The masterclass additions are complementary to and
deepen the existing Concept/Angle distinction from Entry 005 (Andromeda research). The
Andromeda research and the masterclass converge on the same conclusions.

**Sister skill:** `creative-engine` (created same day) — operates the strategic
layer above writing: portfolio management, account structure, fatigue control, financial
model for production volume.

---

## KNOWN GAPS TO FILL (Future Upgrades)

- [ ] Real winning ad examples with performance data — to be added as they come in
- [ ] Real estate agent advertising
- [ ] Home services (HVAC, plumbing, roofing)
- [ ] Instagram Reels-specific adaptations
- [ ] YouTube pre-roll — 5-second skip window optimization details
- [ ] TikTok Shop creator scripts
- [ ] Retargeting sequence strategy (Day 1, Day 3, Day 7 scripts)
- [ ] SMS follow-up copy post-lead-capture
- [ ] Client campaign results — add as they come in
- [ ] Winning ad swipe file — real ads with results attached
- [ ] VSL conversion benchmarks by industry and price point
