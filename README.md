# God-level Ads Writer

A Claude Code skill that writes ads. Static image ads, short-form UGC video scripts,
founder-led ads, testimonial ads, faceless AI ads, influencer scripts, Mini VSLs,
full VSLs, and the full Meta / TikTok / YouTube copy that goes around them.

Built for lead generation, high-ticket sales, DTC, ecommerce and service businesses.

---

## Install

Pick one. Project install makes the skill available in one repo. Global install
makes it available everywhere on your machine.

**Project (one project only):**

```bash
git clone https://github.com/luckkeii21-dotcom/god-level-ads-writer-skill.git .claude/skills/god-level-ads-writer
```

**Global (every project):**

```bash
git clone https://github.com/luckkeii21-dotcom/god-level-ads-writer-skill.git ~/.claude/skills/god-level-ads-writer
```

On Windows PowerShell, use `$HOME\.claude\skills\god-level-ads-writer` for the global path.

Restart Claude Code. Type `/god-level-ads-writer` to check it loaded. It also triggers
on its own whenever you ask for an ad, a script, a hook, primary text or a headline.

**Update later:**

```bash
cd .claude/skills/god-level-ads-writer && git pull
```

---

## What you get

| File | What it holds |
|---|---|
| `SKILL.md` | The main playbook. Every ad format, start to finish. |
| `references/hooks.md` | The hook library, by industry and by angle. |
| `references/frameworks.md` | Script frameworks for each ad type and length. |
| `references/ad-formats.md` | Format specs and what each one is for. |
| `references/writing-voice.md` | How a line should actually read. |
| `references/industry-playbooks.md` | Per-vertical angles and language. |
| `references/offer-cta-library.md` | Offer construction and closing lines. |
| `references/campaign-architecture.md` | Where each ad sits in the account. |
| `references/india-market.md` | India-specific market notes. |
| `references/HOOK-ANGLE-CHECKLIST.md` | The grading scorecard. Nothing ships ungraded. |
| `references/ANTI-SLOP-LAW.md` | The batch gate. Why it exists and how to pass it. |
| `references/slop_check.py` | The gate itself. Run it on every batch. |

---

## Two rules that are not optional

**Grade every hook before you send it.** Pick one angle before writing, match it to
the reader's awareness stage, and lead with the problem, never a demographic. After
writing, run the scorecard in `references/HOOK-ANGLE-CHECKLIST.md`: name the angle
and the awareness stage, grade clarity, relevance, novelty, specificity and
credibility, and fix what is weak. The skill does this for you, but check it did.

**Run the batch gate on any two or more pieces of copy.** Per-piece quality checks
miss what only shows up across a batch: forty-five captions that all open the same
way, the same sentence repeated fifteen times, everything collapsing into three
shapes. That is the failure this gate was built after.

```bash
python .claude/skills/god-level-ads-writer/references/slop_check.py <files-or-folder>
```

Exit code 0 means it ships. Exit code 1 means rewrite. Order of operations is
write, then compliance check, then batch gate, then send.

---

## Needs Python

Only `slop_check.py` needs it. Python 3.8 or newer, no packages to install.
Everything else is markdown the model reads.
