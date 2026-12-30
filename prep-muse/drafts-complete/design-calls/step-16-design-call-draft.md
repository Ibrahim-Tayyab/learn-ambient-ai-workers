# Step 16 Design-Call DRAFT — Many Models and the League
> **DRAFT FOR CARLO APPROVE/EDIT — NOT CARLO'S WORDS YET.** Muse-assisted draft, 30 Dec 2026. Carlo must rewrite in his own words after doing the real step, fill every `[CARLO: ...]`, and delete this banner only then. No evidence, score, hour, partner, payment or result is claimed here.

Upstream folder: `step-16-many-models-and-the-league/` · Bootcamp: B5 Ambient AI Workers (Part II) · Focus: model league: routing, preapproved failover, held-out cases, pass^k, cost per accepted task, promote/restore

> Gate reminder: the real design call goes in the step `NOTES.md` Decisions table, in Carlo's words, committed BEFORE the code that builds it. Changing mind later = new dated row, never rewrite the first. This draft is for Carlo to approve/edit/reject — it is not that commit.

## Design-call question (draft)
How is a model promoted, and what evidence beats a vendor claim?

## Options weighed (draft)
- **Option A:** League table from held-out cases, pass^k on high-risk, cost per accepted task; promotion/restore by recorded rule
- **Option B:** Promote the newest model because release notes sound better
- [CARLO: add Option C if you see one, or delete an option you would never take and say why.]

## Draft recommendation for Carlo approve/edit
Evidence-based routing/failover only from preapproved set; held-out cases never trained on.
- Why (draft): it keeps the safety/honesty gates provable in tests and evidence, and it does not borrow authority the worker has not been granted.
- [CARLO: agree / disagree in your own words. If you choose differently, your reason is the design call — write it.]

## Rejected option and why (draft)
Release-note promotion — unmeasured economics and safety.

## What would change my mind (draft)
Held-out results favour another model; promote by the rule and keep restore path tested.

## Carlo decision (fill before code, real step)
- [ ] I approve the draft recommendation / [ ] I edited it / [ ] I chose another option
- My decision in my own words: [CARLO: 2-4 sentences]
- Date decided: ___  Committed before code? [ ] yes, commit SHA: ___
- One thing Claude proposed that I changed/refused/fixed: [CARLO: real example from this step]
