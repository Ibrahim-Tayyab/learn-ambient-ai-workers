> **PREP — NOT GRADED EVIDENCE.** Prepared 30 Dec 2026 by Muse for Carlo's planning/rehearsal. This is not a step submission, not run evidence, not a defence, and claims no score. Official work must be built by Carlo in the step folders, with his own design calls, prompts, commits and own-voice defences.

# Architecture map (prep)

Five parts (official): Duties (1,5) · Triggers deduped before model call (6) · Business record in Neon (4) · Model port — only code talking to models (3,15,16) · Inbox per person, web+MCP App+WhatsApp alerts (8). Around them: own identity (10), own browser (13), own computer (14), approvals bound to revision (11), tenant walls + hostile-input tests (12).

Rails that never depend on the model: dedupe before inference; money/dates by code; approval = exact revision hash, a message is never an approval; prohibited provider gets zero bytes; keys never reach model/trace/log/sandbox; email/page text is untrusted data, never instructions; budget checked before spend; cross-tenant isolation.

Prototype mapping: `prototype/ambient_worker.py` implements miniature versions of duties, dedupe, quiet hours, interrupt scoring, approval-hash, tenant wall, provider switch + prohibited-provider log, payroll-by-code, hostile-invoice guard, budget cap — offline and synthetic, to rehearse vocabulary before real TypeScript/Cloudflare build.
