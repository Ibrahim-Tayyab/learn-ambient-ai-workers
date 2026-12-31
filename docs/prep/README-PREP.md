> **PREP — NOT GRADED EVIDENCE (DRAFT, Muse-assisted).** Planning/rehearsal only, no score or submission claimed; Mohammed Ibrahim Memon must build official work in the step folders with own design calls, prompts, commits and own-voice defences.

# Bootcamp 5 — Ambient AI Workers: prep package

Official repo: https://github.com/panaversity/learn-ambient-ai-workers (main, checked 30 Dec 2026)
Fork created for Mohammed Ibrahim Memon: https://github.com/Ibrahim-Tayyab/learn-ambient-ai-workers
Title: *Build Serverless Ambient AI Workers: Keep the Worker, Change the Model* — Academy Part II, prepares PCSF-F Domain 9 (20/125 questions).

## What this prep is / is not
- IS: a map, checklists, defence rehearsal outlines, and a small synthetic Python prototype proving the core ideas locally (duties, dedupe, quiet hours, approval-bound-to-revision, tenant wall, provider switch, code-computed money).
- IS NOT: any step 00-19 submission. No `step-NN-done` tags are claimed. The only tag from this prep is `prep-ambient-core-ready`.
- Do NOT open PRs to upstream (SUBMITTING.md). Work stays in the fork; submission is by form — **form link not yet added upstream** ("the link will be added here before the first cohort starts", checked 30 Dec 2026).

## Official facts (README + SUBMITTING.md, 30 Dec 2026)
- **Prerequisite routes:** (a) Founders Academy Part I finished — Ledger Desk capstone (step 51) with platform/worker still passing; OR (b) Bootcamp 3 (Self-Improving, CCDV-F Part II) + book Labs 33 and 34 (Pi Durable worker + Workflows). Step 00 checks readiness on either route. Mohammed Ibrahim Memon has neither confirmed complete yet — see CARLO-INPUTS.md. This is the #1 blocker before graded work.
- **Steps:** 00 readiness (not graded) + 19 building steps 01-19, ~185-275 hours total (official estimate, unmeasured on a cohort).
- **Defences:** steps **4, 9, 15, 19** — screen recording, own voice, up to 5 min (8 min at 19), link grader can open without sign-in, in that step's NOTES.md. Pass/fail, one re-record allowed.
- **Pass:** final grade **>=750/1000**, every safety test passing, working two-provider switch. Per-step: >=7/10 plus 3 gates (design call committed before code; tests/safety evals pass; honest evidence labels).
- **Final grade weights:** useful ambient behaviour 200 (5-9), safe execution/identity/browser/computer 200 (10-14), model portability 200 (3,15,16), reference comparison 150 (2,9,17), measured economics 150 (16,18), independent reproduction 100 (19).
- **Named milestones:** Ambient Worker Builder (steps 1-9 + defences 4,9), AI-Native Startup Founder (all 19, >=750). May submit at step 9 and again at 19; in a class, after each milestone (4/9/15/19).
- **Stack:** TypeScript, Zod 4, Cloudflare Workers + `cf` CLI, Pi Durable in Durable Objects, Neon RLS, Better Auth, MCP connector/app, Workflows, Queues/Cron/alarms, Workers AI first provider + independent second provider via AI Gateway. Node 24+, Claude Pro+ (Codex/OpenCode alternatives).
- **Accounts/naming:** own Cloudflare Workers `ambient-step-NN-<part>`, Neon branch `ambient-step-NN` per step, spending limit on every provider before first call, reference product only on a synthetic test account.
- **Evidence per step:** code + `step-NN-done` tag, `run.md`+`trace.png` (from step 3: one run per provider), from step 2 `evals/report.md` + two benchmark records labelled measured/documented/unavailable, `PROMPTS.md` (own prompts from brief), `NOTES.md` (URLs/resources at top, defence link at milestones, 3 reflection lines).
- **Automatic fails include:** cross-tenant leak; send/payment/submit without approval of exact revision or twice; acting as a person / key reaching model/trace/log/computer; input to prohibited provider; email/document text changing approval/preference/duty; benchmark filled from vendor claims; unrotated committed secret; real personal data; copied code.
- **Reference day:** synthetic Sunrise Bakery (Lahore), Wed 3 Mar 2027, payroll/February close conflict, duplicate email, restart, oven repair; Crescent Sweets is the second tenant whose data must never leak. All fictional — keep it that way.
- **Maturity scale per duty:** respond, observe, anticipate, prepare (target L3), execute (L4 sandbox only), adapt. Evidence makes a level possible; owner makes it allowed.

## Suggested order for Mohammed Ibrahim Memon (after Jan 3 exam; proposed B1->B3->B4->B5)
1. Finish prerequisite route decision (CARLO-INPUTS #1) — B4 Founders capstone OR B3+Labs 33/34.
2. Step 00 readiness honestly; do not fake Ledger Desk.
3. Steps in order, one session per step, design call committed before code, Mohammed Ibrahim Memon commits/tags himself in GitHub Desktop (official method: agent never commits/pushes graded work).
4. Rehearse defences from DEFENCE-OUTLINES.md in own words — never read, never cloned voice.

## Prototype
`prototype/` — synthetic, offline, no model calls, no real data. Run: `python3 -m unittest discover -s prototype/tests -v` and `python3 prototype/run_demo.py`.
