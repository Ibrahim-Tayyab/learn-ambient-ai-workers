# Step 07 Design-Call DRAFT — When to Interrupt
> **DRAFT — Muse-assisted prep, not Mohammed Ibrahim Memon's words yet; rewrite in own words and fill every `[CARLO: ...]` before any graded use. No evidence or result is claimed here.**

Upstream folder: `step-07-when-to-interrupt/` · Bootcamp: B5 Ambient AI Workers (Part II) · Focus: labelled events, alert precision/recall, quiet hours/days, maturity scale per duty

> Gate (DRAFT, Muse-assisted): the real design call goes in the step `NOTES.md` Decisions table in Mohammed Ibrahim Memon's words, committed before code; this draft is not that commit.

## Design-call question (draft)
When may the worker interrupt the owner, and at what maturity level per duty?

## Options weighed (draft)
- **Option A:** Interrupt rules in code: quiet hours, labelled-event precision/recall, maturity granted per duty by evidence
- **Option B:** Interrupt whenever the model feels it is urgent
- [CARLO: add Option C if you see one, or delete an option you would never take and say why.]

## Draft recommendation for Mohammed Ibrahim Memon to approve/edit
Code-enforced quiet hours and thresholds; maturity level per duty raised only on evidence + owner grant.
- Why (draft): it keeps the safety/honesty gates provable in tests and evidence, and it does not borrow authority the worker has not been granted.
- [CARLO: agree / disagree in your own words. If you choose differently, your reason is the design call — write it.]

## Rejected option and why (draft)
Model-feel urgency — unmeasurable and breaks quiet hours.

## What would change my mind (draft)
Labelled results show missed urgent events; then adjust threshold with precision/recall recorded, not by anecdote.

## Decision by Mohammed Ibrahim Memon (fill before code, real step)
- [ ] I approve the draft recommendation / [ ] I edited it / [ ] I chose another option
- My decision in my own words: [CARLO: 2-4 sentences]
- Date decided: ___  Committed before code? [ ] yes, commit SHA: ___
- One thing Claude proposed that I changed/refused/fixed: [CARLO: real example from this step]
