# Step 15 Defence Script DRAFT (≤5 min) — The Provider Switch
> **DRAFT — Muse-assisted prep, not Mohammed Ibrahim Memon's words yet; rewrite in own words and fill every `[CARLO: ...]` before any graded use. No evidence or result is claimed here.**

> **Own-voice rule (DRAFT, Muse-assisted):** Mohammed Ibrahim Memon records himself — no voice clone, no Muse voice, do not read this DRAFT verbatim; fill every `[CARLO: ...]` first. No recording exists yet.

## Timed outline (5 min max — aim 4:30)
- 0:00-0:30 Who/what: name, step, what I built, synthetic data only.
- 0:30-1:30 It works: live switch at checkpoint; same duty/permissions/approvals with no edits; outbound log proving zero bytes to prohibited provider
- 1:30-3:00 One duty/contract end-to-end: same duty on provider A then B through the model port only -> policy check -> outbound log
- 3:00-4:00 One rule that holds whichever model/runtime runs: only src/models/ talks to a model; per-customer provider policy enforced in code
- 4:00-4:30 My design call: switch checkpoint design; what you rejected (e.g. mid-task switch) and why
- Last 30s: honest limits — what is unavailable/simulated, what I would change next.

## Script draft (rewrite in your own words)
"Assalamu alaikum, I am Mohammed Ibrahim Memon, and Step 15 is the provider switch — same worker, different model underneath. [CARLO: show the real run on screen, name the duty/contract and synthetic tenant.] The switch to look for is [CARLO: real outcome + where run.md/trace proves it]. Following one duty end-to-end: [CARLO: record -> trigger -> dedupe -> model/runtime port -> draft/alert/action -> test/eval proving each part, pointing at each on screen]. Whichever provider is underneath, the rule that must hold is [CARLO: rule], and the check that enforces it is [CARLO: named test/suite, show it passing]. My design call was [CARLO: options, chosen, rejected + why, what would change your mind]. One thing Claude proposed that I changed, refused or fixed was [CARLO: real example]. To be clear about the gap, [CARLO: what is simulated/unavailable/not yet proven]. Thank you — happy to show the outbound log again."

## Recording checklist
- [ ] Own voice; DND on; one window; no email/phone/secrets/cookies/sidebar chats visible; zoom readable
- [ ] Tabs pre-opened in order: run -> trace -> test/eval -> design-call row; synthetic data only
- [ ] Mic test 10s played back; full watch-back; length ≤5:00; upload so grader opens without sign-in; test link signed-out/private window
- [ ] Link pasted in step NOTES.md only after that test; pass/fail, one re-record allowed

## Likely board questions (rehearse answers from real work)
- Diff duties/permissions/approvals before/after switch — prove no edit.
- A customer bans provider B tomorrow: what changes, what must not?
- Show zero bytes to the prohibited provider. Where could a key leak?
