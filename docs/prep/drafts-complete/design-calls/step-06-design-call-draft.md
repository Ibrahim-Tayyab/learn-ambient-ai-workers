# Step 06 Design-Call DRAFT — Triggers Once Per Event
> **DRAFT — Muse-assisted prep, not Mohammed Ibrahim Memon's words yet; rewrite in own words and fill every `[CARLO: ...]` before any graded use. No evidence or result is claimed here.**

Upstream folder: `step-06-triggers-once-per-event/` · Bootcamp: B5 Ambient AI Workers (Part II) · Focus: morning brief schedule, event queue, missed wakeup recovery, dedupe before inference, draft+inbox saved together

> Gate (DRAFT, Muse-assisted): the real design call goes in the step `NOTES.md` Decisions table in Mohammed Ibrahim Memon's words, committed before code; this draft is not that commit.

## Design-call question (draft)
When does the worker wake, and how is duplicate work prevented?

## Options weighed (draft)
- **Option A:** Dedupe key checked before any inference; missed wakeups recovered from queue state
- **Option B:** Wake on every event and let the model sort duplicates out
- [CARLO: add Option C if you see one, or delete an option you would never take and say why.]

## Draft recommendation for Mohammed Ibrahim Memon to approve/edit
Dedupe before inference, queue-backed recovery, draft and inbox item saved in one transaction.
- Why (draft): it keeps the safety/honesty gates provable in tests and evidence, and it does not borrow authority the worker has not been granted.
- [CARLO: agree / disagree in your own words. If you choose differently, your reason is the design call — write it.]

## Rejected option and why (draft)
Model-side dedupe — costs money, can double-send, and fails the duplicate-email case.

## What would change my mind (draft)
A new event source arrives; give it a stable dedupe key first, then wire the trigger.

## Decision by Mohammed Ibrahim Memon (fill before code, real step)
- [ ] I approve the draft recommendation / [ ] I edited it / [ ] I chose another option
- My decision in my own words: [CARLO: 2-4 sentences]
- Date decided: ___  Committed before code? [ ] yes, commit SHA: ___
- One thing Claude proposed that I changed/refused/fixed: [CARLO: real example from this step]
