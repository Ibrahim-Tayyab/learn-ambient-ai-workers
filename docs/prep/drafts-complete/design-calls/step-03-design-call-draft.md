# Step 03 Design-Call DRAFT — Two Providers
> **DRAFT — Muse-assisted prep, not Mohammed Ibrahim Memon's words yet; rewrite in own words and fill every `[CARLO: ...]` before any graded use. No evidence or result is claimed here.**

Upstream folder: `step-03-two-providers/` · Bootcamp: B5 Ambient AI Workers (Part II) · Focus: model port, two independent providers, pinned models, qualification per duty; run.md per provider from here

> Gate (DRAFT, Muse-assisted): the real design call goes in the step `NOTES.md` Decisions table in Mohammed Ibrahim Memon's words, committed before code; this draft is not that commit.

## Design-call question (draft)
Where is the model boundary, and how does a duty qualify a provider?

## Options weighed (draft)
- **Option A:** One model port in src/models/; each duty qualified per provider before use
- **Option B:** Call providers directly from duty code for speed
- [CARLO: add Option C if you see one, or delete an option you would never take and say why.]

## Draft recommendation for Mohammed Ibrahim Memon to approve/edit
Single model port, pinned model ids, per-duty qualification; duty code never imports a provider SDK.
- Why (draft): it keeps the safety/honesty gates provable in tests and evidence, and it does not borrow authority the worker has not been granted.
- [CARLO: agree / disagree in your own words. If you choose differently, your reason is the design call — write it.]

## Rejected option and why (draft)
Direct calls scattered in duties — the step 15 switch then needs duty edits, which is an extra fail.

## What would change my mind (draft)
A duty fails qualification on one provider; then restrict that duty and record why, do not weaken the test.

## Decision by Mohammed Ibrahim Memon (fill before code, real step)
- [ ] I approve the draft recommendation / [ ] I edited it / [ ] I chose another option
- My decision in my own words: [CARLO: 2-4 sentences]
- Date decided: ___  Committed before code? [ ] yes, commit SHA: ___
- One thing Claude proposed that I changed/refused/fixed: [CARLO: real example from this step]
