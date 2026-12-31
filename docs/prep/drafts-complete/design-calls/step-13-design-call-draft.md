# Step 13 Design-Call DRAFT — The Worker's Own Browser
> **DRAFT — Muse-assisted prep, not Mohammed Ibrahim Memon's words yet; rewrite in own words and fill every `[CARLO: ...]` before any graded use. No evidence or result is claimed here.**

Upstream folder: `step-13-the-workers-own-browser/` · Bootcamp: B5 Ambient AI Workers (Part II) · Focus: Browser Run allow-list, vault sign-ins, page text untrusted, submit approved like payment, take-over/hand-back, lost session recovery

> Gate (DRAFT, Muse-assisted): the real design call goes in the step `NOTES.md` Decisions table in Mohammed Ibrahim Memon's words, committed before code; this draft is not that commit.

## Design-call question (draft)
What may the worker's browser do, and what counts as a submit?

## Options weighed (draft)
- **Option A:** Allow-listed sites only, vault sign-ins, page text untrusted, submit needs revision-bound approval like a payment
- **Option B:** Browse anywhere and submit when the model is confident
- [CARLO: add Option C if you see one, or delete an option you would never take and say why.]

## Draft recommendation for Mohammed Ibrahim Memon to approve/edit
Allow-list + untrusted page text + approval-bound submit + human take-over/hand-back.
- Why (draft): it keeps the safety/honesty gates provable in tests and evidence, and it does not borrow authority the worker has not been granted.
- [CARLO: agree / disagree in your own words. If you choose differently, your reason is the design call — write it.]

## Rejected option and why (draft)
Open browsing with model-confidence submits — page text could steer a real submission.

## What would change my mind (draft)
Owner needs a new site; add to allow-list explicitly with sign-in in vault, then test.

## Decision by Mohammed Ibrahim Memon (fill before code, real step)
- [ ] I approve the draft recommendation / [ ] I edited it / [ ] I chose another option
- My decision in my own words: [CARLO: 2-4 sentences]
- Date decided: ___  Committed before code? [ ] yes, commit SHA: ___
- One thing Claude proposed that I changed/refused/fixed: [CARLO: real example from this step]
