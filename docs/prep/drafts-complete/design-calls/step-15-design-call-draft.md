# Step 15 Design-Call DRAFT — The Provider Switch
> **DRAFT — Muse-assisted prep, not Mohammed Ibrahim Memon's words yet; rewrite in own words and fill every `[CARLO: ...]` before any graded use. No evidence or result is claimed here.**

Upstream folder: `step-15-the-provider-switch/` · Bootcamp: B5 Ambient AI Workers (Part II) · Focus: keys+provider policy per customer, switch at checkpoint, zero bytes to prohibited provider. DEFENCE 3

> Gate (DRAFT, Muse-assisted): the real design call goes in the step `NOTES.md` Decisions table in Mohammed Ibrahim Memon's words, committed before code; this draft is not that commit.

## Design-call question (draft)
How does switching provider prove duties/permissions/approvals did not change?

## Options weighed (draft)
- **Option A:** Switch at a checkpoint through the model port only; per-customer provider policy in code; outbound log proves zero bytes to prohibited provider
- **Option B:** Switch by editing duty prompts per provider
- [CARLO: add Option C if you see one, or delete an option you would never take and say why.]

## Draft recommendation for Mohammed Ibrahim Memon to approve/edit
Checkpoint switch, policy enforced in code, zero-bytes proof from outbound log.
- Why (draft): it keeps the safety/honesty gates provable in tests and evidence, and it does not borrow authority the worker has not been granted.
- [CARLO: agree / disagree in your own words. If you choose differently, your reason is the design call — write it.]

## Rejected option and why (draft)
Per-provider duty edits — extra fail: switch needing duty/permission/approval edit.

## What would change my mind (draft)
A customer bans a provider; policy change is data + test, duties untouched.

## Decision by Mohammed Ibrahim Memon (fill before code, real step)
- [ ] I approve the draft recommendation / [ ] I edited it / [ ] I chose another option
- My decision in my own words: [CARLO: 2-4 sentences]
- Date decided: ___  Committed before code? [ ] yes, commit SHA: ___
- One thing Claude proposed that I changed/refused/fixed: [CARLO: real example from this step]
