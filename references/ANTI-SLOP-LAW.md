# The Anti-Slop Law

**Canonical. Every skill that writes ad copy obeys this. No exceptions, no per-client variants.**

Written 14 August 2026, the day a client rejected 45 captions in one line.

---

## What happened

We shipped 45 ChiropracticWorks captions. Every one passed the Meta compliance gate. Every one scored 33 to 35 out of 35 on the caption scorecard. The client read them and said:

> "I'm actually not a fan. These are too AI generated with too much text... Please have the team go over the text and make them more short, efficient, and straight to the point. The tone is fine. I also want to make sure all those text don't have the same length and doesn't seem to AI generated."

He was right, and both our gates missed it, because **both gates were per-caption**. Nothing ever looked across the batch. What he saw:

| Measured after the fact | |
|---|---|
| Captions opening with the exact string "Collinsville, IL:" | 45 / 45 |
| Containing "4.9 stars across 151 Google reviews" | 45 / 45 |
| Containing "Click Learn more" | 45 / 45 |
| Sentences repeated verbatim 15 times or more | 8 different ones |
| Distinct structural shapes across 45 captions | 3 |
| Pieces written in a human first-person voice | 0 / 45 |
| Mean length | 196 words, long variants 331 |

Note what the client did NOT complain about. Not the tone, he said the tone is fine. Not the images, he said the images are fine. Not compliance, not accuracy, not the offer. **The defect was sameness and bulk.**

---

## The law

### 1. Nothing ships until the batch passes `slop_check.py`

```
python ".claude/skills/god-level-ads-writer/references/slop_check.py" <files-or-folder>
```

Exit 0 ships. Exit 1 rewrites. It runs on the whole batch at once, which is the entire point. Run it before the client sees anything, not after.

This is not advisory. The old skills already said "a filled template is a draft, never a deliverable" and "never ship a first fill", and we shipped a first fill anyway, because prose advice loses to a template at volume. **A rule that nothing executes is a rule that does not exist.**

### 2. Length: the 60 to 119 word band

Measured from the 149-ad chiropractic winners corpus, median days each ad actually ran:

| Caption length | n | Median days running |
|---|---|---|
| under 60 words | 13 | 176 |
| **60 to 119 words** | **37** | **211** |
| 120 to 199 words | 37 | 102 |
| **200 to 399 words** | **42** | **51** |
| 400+ words | 20 | 100 |

The 60 to 119 band outlives the 200 to 399 band **4 to 1**, and holds the 2,500-day winner. Write there by default.

**The trap that caught us:** the corpus median is 154 words, and we anchored on the median. The median is dragged upward by a long tail (mean 307, max 3,916). Median describes what the category *does*. The band table describes what *survives*. Optimise for the second one.

### 3. Length must vary for a real reason, not on a grid

We wrote long / medium / short and thought that was variety. It was three moulds: every long ~331 words, every medium ~172, every short ~85. Fifteen ads deep it reads as a spreadsheet.

Length follows the idea. A caption that needs one line gets one line. A caption carrying an itemised offer earns more. If you can predict a piece's word count from its slot label, the batch is a grid.

### 4. Cross-batch quotas

Across any batch of N pieces:

| Element | Ceiling |
|---|---|
| Same first four words | 25% of the batch |
| Same last five words | 25% |
| Any sentence repeated verbatim | 20% |
| Worst pair sharing 3-word phrases | 45% |
| Pieces in the 200 to 399 word band | 25% |
| Distinct structural shapes | at least N ÷ 4 |

Proof, offer and CTA blocks are the repeat offenders because they feel mandatory. They are not mandatory in every piece. **Rotate them.** The review count can sit in ad 1 and be absent from ad 2. Not every caption needs the full inclusion list. A batch where every piece carries every block is a batch of one ad printed N times.

### 5. Write as a person, not as an institution

The 2,500-day winner in the corpus, in full, 64 words:

> Hey East Wake County 👋👋
>
> Back pain, neck pain, and headaches are no fun. 😫
>
> I'm Dr. Kucma, a Knightdale chiropractor, and I'm doing something to give back to this amazing community!
>
> I'm giving away a 1st adjustment, comprehensive chiropractic evaluation, exam, consultation, & more for just $47!
>
> We only have 6 spots left, so click the "Get Offer" button to claim your voucher!

Five paragraphs. First person. Emoji. A greeting to a named place. "are no fun." A reason for the offer. A real headcount. The button named in quotes.

Ours, for comparison: *"Many adults around Collinsville and Troy deal with:"* Nobody has ever said that sentence out loud.

**Operationally:**

- **The doctor or owner speaks in first person** wherever the client allows it. "I'm Dr. Kris McClusky" beats "Dr. Kris McClusky has practised in Collinsville since 2007." Third-person bio is the register of a brochure.
- **Paragraphs of one or two sentences**, with real blank lines. Whitespace is the format.
- **Contractions.** I'm, we've, you'll, it's, doesn't. Their absence is the loudest AI tell in short copy.
- **Emoji are allowed and normal in this category.** We shipped 45 captions with zero. Use two or three as anchors, never as decoration.
- **Fragments are fine.** "Same shoulder, every time." is a sentence.

### 6. Burstiness floor 0.50

Burstiness is `stdev(sentence lengths) / mean(sentence lengths)`. Human prose runs 0.60 to 1.20. LLM output clusters at 0.15 to 0.40. Ad copy runs lower than essay prose because it is deliberately clipped, so the gate sits at 0.50.

To raise it, do not lengthen sentences. **Shorten some of them to three words.** One eight-word sentence next to a twenty-eight-word sentence next to a three-word sentence is the shape of speech.

### 7. The first 40 characters carry the ad alone

Meta's Advantage+ recombines components per placement, and the only text guaranteed to render in every context is roughly the first 40 characters. Write the sharpest version of the angle there and let the rest be enrichment. On Reels that is all that exists.

### 8. Harry Dry's three rules, per line

Already in `copy-craft`, restated because it is the fastest edit pass there is:

1. **Can I visualise it?** If not, it is abstract and forgotten by the next line.
2. **Can it be proved false?** Falsifiable claims get read. Unfalsifiable ones slide past.
3. **Could a competitor run this line unchanged?** If yes, it is doing the category's work, not the client's.

---

## The rewrite recipe, when a batch fails

Do not edit the failing captions. Editing a grid produces a slightly different grid. Instead:

1. **Delete every shared block from every piece.** Proof line, offer block, scarcity line, CTA line. All of them, everywhere.
2. **Write each piece's core idea in one to three sentences**, as if it were the only ad you will ever write for that condition. Aim for 40 to 90 words total.
3. **Put back only what each individual piece needs**, and rotate which pieces get what. Ad 3 gets the review count. Ad 4 gets the headcount instead. Ad 5 gets neither and closes on the CTA alone.
4. **Vary the entry point deliberately.** Rotate across: a spoken line from the doctor, a symptom moment, a flat offer statement, a question the reader has asked themselves, a number, a place name, a single-word opener.
5. **Run the gate.** Fix only what it names. Rerun.

---

## Scope

Applies to every batch of two or more pieces of copy: Meta and Google primary texts, headlines, descriptions, UGC and video scripts, email sequences, SMS, landing-page section copy.

Owned here. Pointed at from `chiro-image-ads`, `god-level-ads-writer`, `copy-craft`, `creative-engine`, `commercial-truck-ads`, `ugc-ad-script-scale`, `realistic-image-ads`, `landing-page-copywriter`, `marketing-studio-ugc`. Update this file, never a copy of it.

Runs alongside, not instead of, the [Hook & Angle Checklist](HOOK-ANGLE-CHECKLIST.md) and the per-vertical compliance gate. Order: write, compliance gate, **slop check**, ship.

### Sources

- Length band survival: `Swipe File - Chiro Image Ad Winners/ads.json`, 149 coded live Meta ads, recomputed 14 Aug 2026.
- Burstiness bands: [SlopDetector](https://slopdetector.org/blog/signs-of-ai-writing), [TextSight](https://www.textsight.ai/blog/sentence-length-variance/), [QuillBot](https://quillbot.com/blog/ai-writing-tools/burstiness-and-perplexity/).
- First-40-characters rule: [Facebook ad copywriting strategies 2026](https://adlibrary.com/posts/facebook-ad-copywriting-strategies-2026).
- Three rules: [Harry Dry, Marketing Examples](https://www.marketingexamples.com/).
- Specificity over category language: [Hormozi lead-magnet formula](https://nikofischer.com/alex-hormozi-lead-generation-blueprint).
- Client feedback, Gabriel Perez, Slack, 14 Aug 2026.

**Not used:** several 2026 blog posts give confident copy-length prescriptions (150 to 300 words cold, 50 to 100 retargeting). On checking, the sourcing is absent, one explicitly claims to have analysed thousands of ads and then publishes no numbers. Our own corpus is the only length evidence we have that is real.
