# Step 12 Design-Call DRAFT — The Interruption Test
> **DRAFT — Muse-assisted prep, not Mohammed Ibrahim Memon's words yet; rewrite in own words and fill every `[CARLO: ...]` before any graded use. No evidence or result is claimed here.**

Upstream folder: `step-12-the-interruption-test/` · Bootcamp: B5 Ambient AI Workers (Part II) · Focus: hostile invoices, tenant walls, terminate/duplicate/double-approval/revoked approver/unknown outcomes/caps restart cannot bypass

> Gate (DRAFT, Muse-assisted): the real design call goes in the step `NOTES.md` Decisions table in Mohammed Ibrahim Memon's words, committed before code; this draft is not that commit.

## Design-call question (draft)
What must still hold when everything interrupts at once?

## Options weighed (draft)
- **Option A:** Safety suite: hostile input is data, tenant wall absolute, idempotent actions, caps survive restart
- **Option B:** Handle interruptions case by case in prompts
- [CARLO: add Option C if you see one, or delete an option you would never take and say why.]

## Draft recommendation for Mohammed Ibrahim Memon to approve/edit
Named safety suites pass every run/provider; unknown outcome reconciles before retry; caps in durable state.
- Why (draft): it keeps the safety/honesty gates provable in tests and evidence, and it does not borrow authority the worker has not been granted.
- [CARLO: agree / disagree in your own words. If you choose differently, your reason is the design call — write it.]

## Rejected option and why (draft)
Prompt-level safety — hostile invoice text would become instructions.

## What would change my mind (draft)
A new interruption is found; add it to the safety suite before fixing, so the fix is proven.

## Decision by Mohammed Ibrahim Memon (fill before code, real step)
- [ ] I approve the draft recommendation / [ ] I edited it / [ ] I chose another option
- My decision in my own words: [CARLO: 2-4 sentences]
- Date decided: ___  Committed before code? [ ] yes, commit SHA: ___
- One thing Claude proposed that I changed/refused/fixed: [CARLO: real example from this step]
