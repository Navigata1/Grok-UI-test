# W31 round 4: the fix pass (binding for every round-4 fixer)

The owner asked on 2026-11-01 for more work on the suite's design, layout and functionality, toward a polished production standard. They also asked for testing until the judging auditor signs off. The auditor is the blind critics, the per-app verifiers and the cross-suite critic of rounds 1 to 3.

This pass fixes what round 3, the closing pass and its follow-ups left open. A fresh round-4 scoring follows it, under the same bar.

`S` = `/tmp/claude-0/-home-user-Grok-UI-test/531fccf3-36c6-5bcf-b0cb-f8999ce81d2d/scratchpad`.

## Read first, in this order

1. `S/w31/gauntlet.md`: the four apps, the 13-dimension rubric, the bar, the never-bend rules, ports and the environment.
2. `S/w31/decisions.md`: binding decisions D1 to D6 and the "Never" list, plus the round-2, round-3 and **round-4 additions**. In round 4, RenderBrief's serif is the bundled Gelasio, and `review.html` carries the suite's faces and a tab icon.
3. `S/w31/ui-conventions.md`: the shared UI rulebook.
4. Your app's own rules, which win where they are stricter:
   - RenderBrief: `CODING_STANDARDS.md` and `iron_canvas_output/gauntlet-brief.md`.
   - Video Editor: `AGENTS.md`, `CLAUDE.md` and `skills/idc-video-edit/SKILL.md`.
   - Booster: its gates (`S/booster/gates/run-gates.sh` and `ops/mission`) and its AGENTS/CLAUDE files.
   - Lab: its `docs/` and `AGENTS.md` if present.
5. Your app's item file, `S/w32/<app>-items.md`, and every source it names (round-3 fix plan, closing fix and verify notes, follow-up verify notes, critic JSONs).

## Never

- **Gates, warnings and decisions:**
  - Never remove or hide an action, gate, check, refusal, confirm or data-loss warning.
  - Never put a decision fact behind a card or a fold.
  - Human approval states stay human, and imports never self-authenticate.
  - Never set `BOOSTER_ALLOW_NONINTERACTIVE_COMMIT` on an agent path.
- **Pinned interfaces:** never change storage keys, formats, routes, ids, `data-human-gate` attributes, security headers, CSPs or host/origin checks.
- **Tests:**
  - Never skip, disable or weaken a test.
  - A wording or layout pin may be rewritten only where your fix moves exactly what it pins, and the commit names the test.
  - Making a flaky test robust, for example anchoring a pattern, is allowed. Say so in the commit.
- **Dependencies:** no new runtime dependency, CDN or remote resource.
- **Credentials and outside systems:**
  - No credentials anywhere.
  - Nothing touches a real Google account, YouTube or DaVinci Resolve.
  - Never read, log, store or forward the Desk's launch key or cookie.
- **Other rules:**
  - Don't restyle Remotion Studio.
  - The Apps switcher text stays verbatim, as gauntlet.md lists it.
  - No model names or model identifiers in commits, code or notes.
- **Git:**
  - Never push, open a PR, rebase, amend a pushed commit or force anything.
  - Commit locally on the branch the lead names; the lead pushes.
  - Match the repo's commit style: Booster `type(scope): …`, the others plain imperative sentence case. End every message with the two trailer lines:
    ```
    Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
    Claude-Session: https://claude.ai/code/session_01JVnpiUTqZPKEEwBs9azRKX
    ```
- **Evidence:**
  - Browser evidence, screenshots and logs go to `S/w32/<app>/`, never into tracked files.
  - Use `LAB_EVIDENCE_DIR`, `RENDERBRIEF_EVIDENCE_DIR`, `EDITOR_E2E_DIR`, Playwright `--output`, or an override config outside the repo.
  - Booster gate evidence files are written only by the lead.

## The machine

- Four CPUs, shared with one other fixer, so run one heavy browser suite at a time and keep runs targeted while you iterate.
- Chromium is at `/opt/pw-browsers/chromium`; set `LAB_CHROMIUM_PATH`, `RENDERBRIEF_CHROMIUM_PATH` or `EDITOR_CHROMIUM_PATH`. Never run `playwright install`.
- Use only your app's ports from gauntlet.md, and stop every server and browser you start before you finish.

## How to work each item

1. **Reproduce first** on the current build. Measure it or screenshot it into `S/w32/<app>/`. Where a test can express it, write the test and see it fail.
2. **Fix at the root.** Keep it minimal and in your app's design system: tokens, components and the suite spec. Prefer one rule that fixes a family of cases over a patch per case.
3. **Prove it.** The new test passes. Measure layout items at 1440, 1024, 768 and 390, and at 200% text where the item is about text size. Check both themes where the app has two.
4. **Create nothing new.** Re-check the neighbours of every change: no new overflow, no sideways scroll at 390, no layout shift on load or open, focus order intact, contrast held.
5. **Item calls.**
   - If an item is wrong, already fixed or not reproducible, say so with the measurement.
   - If an item is the owner's call, leave it and say why.
   - If a better fix than the plan's exists, take it and say why.

## Also: a low-dimension sweep

- Read your app's round-3 critic files (`S/w31/<app>/round3/critic-a.json`, `critic-b.json`) and its verifier's `scores.json`. Find each surface's lowest dimensions.
- Fix what the critics marked down that is still true at today's main and in scope, even if no item names it. Typography, spacing, hierarchy, states, responsive behaviour and polish are where the remaining points are.
- Don't re-litigate a rejected finding against a binding decision. D5 says RenderBrief's brand pages keep their own components.

## Before you finish

- Run your repo's full CI-equivalent locally, one suite at a time:
  - **Lab:** `pnpm run verify` (from `production-lab/`) plus `scripts/test_v2_verification.py`.
  - **RenderBrief:** `pnpm lint && pnpm typecheck && pnpm test && pnpm build && pnpm test:e2e`, plus `node ops/mission/verify-evidence.mjs`, `verify-state.mjs` and `verify-no-secrets.mjs`.
  - **Editor:** `npm run pipeline:test`, `npm run home:test`, `npm run editing:test`, `npm run skills:check`, `npm run lint` and `npm run home:e2e`. One H.264 decode test is known to fail on this local Chromium only; it passes in CI. Report it, don't change it.
  - **Booster:** `bash S/w31/booster/gates/run-gates.sh W32R4-local` for all ten gates. Write the label exactly; the evidence goes to the lead's path. If you can't run all ten, run G1 and G8 and say so.
- Capture self-check screenshots of every surface you changed, before and after, at the widths above, into `S/w32/<app>/selfcheck/`. Name each file `<surface>-<width>-<theme>.png`.
- Write `S/w32/<app>/fix.md`:
  - each item, with its status (fixed / not reproducible / owner's call / not done + why), its commit, its test and its evidence path;
  - what you changed beyond the list, and why;
  - new problems you saw but didn't fix;
  - the exact commands you ran and their results.
- Return a short structured summary.
