# Step 14 Design-Call DRAFT — The Worker's Own Computer
> **DRAFT — Muse-assisted prep, not Mohammed Ibrahim Memon's words yet; rewrite in own words and fill every `[CARLO: ...]` before any graded use. No evidence or result is claimed here.**

Upstream folder: `step-14-the-workers-own-computer/` · Bootcamp: B5 Ambient AI Workers (Part II) · Focus: Linux sandbox per company, start/stop per duty, files between wakes, no network/no keys, outputs checked vs books

> Gate (DRAFT, Muse-assisted): the real design call goes in the step `NOTES.md` Decisions table in Mohammed Ibrahim Memon's words, committed before code; this draft is not that commit.

## Design-call question (draft)
What may the worker's computer touch, and how are outputs trusted?

## Options weighed (draft)
- **Option A:** Sandbox per company, no network, no keys, files persist between wakes, outputs checked against the books before use
- **Option B:** Shared sandbox with network for convenience
- [CARLO: add Option C if you see one, or delete an option you would never take and say why.]

## Draft recommendation for Mohammed Ibrahim Memon to approve/edit
Per-company sandbox, start/stop per duty, output verification against record before any use.
- Why (draft): it keeps the safety/honesty gates provable in tests and evidence, and it does not borrow authority the worker has not been granted.
- [CARLO: agree / disagree in your own words. If you choose differently, your reason is the design call — write it.]

## Rejected option and why (draft)
Shared/networked sandbox — cross-tenant leak and key-exfiltration risk.

## What would change my mind (draft)
A duty needs a new tool; install it in the sandbox image and re-run tenant-wall tests.

## Decision by Mohammed Ibrahim Memon (fill before code, real step)
- [ ] I approve the draft recommendation / [ ] I edited it / [ ] I chose another option
- My decision in my own words: [CARLO: 2-4 sentences]
- Date decided: ___  Committed before code? [ ] yes, commit SHA: ___
- One thing Claude proposed that I changed/refused/fixed: [CARLO: real example from this step]
