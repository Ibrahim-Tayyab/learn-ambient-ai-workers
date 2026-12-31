# Step 10 Design-Call DRAFT — The Worker's Own Identity
> **DRAFT — Muse-assisted prep, not Mohammed Ibrahim Memon's words yet; rewrite in own words and fill every `[CARLO: ...]` before any graded use. No evidence or result is claimed here.**

Upstream folder: `step-10-the-workers-own-identity/` · Bootcamp: B5 Ambient AI Workers (Part II) · Focus: principal+email per company, vault keys no model sees, activity record, spending limits checked before spend

> Gate (DRAFT, Muse-assisted): the real design call goes in the step `NOTES.md` Decisions table in Mohammed Ibrahim Memon's words, committed before code; this draft is not that commit.

## Design-call question (draft)
Whose identity does the worker act under, and where do keys live?

## Options weighed (draft)
- **Option A:** Worker has its own principal/email per company; keys in vault, never in model/trace/log; budget checked before spend
- **Option B:** Act as the owner with owner's keys for convenience
- [CARLO: add Option C if you see one, or delete an option you would never take and say why.]

## Draft recommendation for Mohammed Ibrahim Memon to approve/edit
Own identity per company, vault-only keys, activity record, pre-spend budget check.
- Why (draft): it keeps the safety/honesty gates provable in tests and evidence, and it does not borrow authority the worker has not been granted.
- [CARLO: agree / disagree in your own words. If you choose differently, your reason is the design call — write it.]

## Rejected option and why (draft)
Acting as a person or key reaching model/trace/log/computer — automatic fail.

## What would change my mind (draft)
A provider needs a new key; add it to vault with spending limit first, never to env files in git.

## Decision by Mohammed Ibrahim Memon (fill before code, real step)
- [ ] I approve the draft recommendation / [ ] I edited it / [ ] I chose another option
- My decision in my own words: [CARLO: 2-4 sentences]
- Date decided: ___  Committed before code? [ ] yes, commit SHA: ___
- One thing Claude proposed that I changed/refused/fixed: [CARLO: real example from this step]
