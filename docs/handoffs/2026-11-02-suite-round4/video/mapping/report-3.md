# RenderBrief draft PR #10: what it adds and how far it is from main

**PR facts.** Draft, open and unmerged. Head is `8d9cce2`, base is `main`. The hosted `verify` check passed at that head (GitHub REST check-runs). The merge-base with origin/main is `f0a6fd8` (W31 round 4 polish, PR #9). The branch has 10 commits and changes 31 files (+1787/−158). Most of that is evidence, logs and the lockfile.

Clone: `/tmp/claude-0/-home-user-Grok-UI-test/531fccf3-36c6-5bcf-b0cb-f8999ce81d2d/scratchpad/understand/draft-renderbrief`

## (a) What a user sees
All of it sits in one collapsed disclosure, "Compare and review variants". It is mounted under Studio → Variants (`src/ui/StudioPage.tsx:752`). It is keyed by brief id, plan version and pack fingerprint.

1. **Side-by-side variant pickers** (`CreativeReviewPanel.tsx:104-107`). A note says two different directions change two axes, so the view alone proves no effect (`:108`).
2. **Attach a local film per variant.**
   - MP4, WebM or MOV, up to 250 MB (`:77-89, :113`). It reuses `validateReviewVideo` (`scene-media.ts:25`).
   - The file is hashed with SHA-256 and shown (`:114`). The file itself is never stored. You re-attach after a reload (`:112`).
   - A warning shows when the film's length differs from the Scene Plan (`:112`).
3. **One-variable hypothesis plus source references**, saved per variant (`:150-156`).
4. **Plan check cues** (`creative-review.ts:103-116`), shown at `Panel:121`:
   - claims that lack evidence or are prohibited ("rule");
   - more than 72 caption characters, or more than 20 characters per second ("heuristic");
   - shots under 1 second ("heuristic").
5. **Six human lenses**: hook, clarity, proof, pacing, brand-fit, claim-support (`creative-review.ts:5`).
   - Each lens has a guiding question (`Panel:16-23`).
   - Each finding needs a shot and an evidence reference.
   - The 1–5 score is optional, unscored by default, and labelled "subjective" (`Panel:157-165, :124`).
   - The panel says "No model or independent expert was consulted" (`:160`).
6. **Stale-binding pills**: "Earlier film · stale finding", "Current file", "Plan only" (`:126`).
7. **Learning observations** (`:167-178`):
   - fields: window (24h, 48h, 7d, 28d), source, metric, value, denominator, evidence and confounders;
   - stored with the film hash and the hypothesis;
   - locked until a film and a hypothesis exist;
   - "API" is offered only for 7d and 28d, and the validator enforces this (`creative-review.ts:68`).
8. **Review rounds** (`Panel:97, 136-144`):
   - a plan edit starts a new round, and earlier rounds stay as "stale";
   - earlier rounds can be exported or removed, and removal asks for confirmation (`useConfirm`).
9. **Export of a new companion file**, `idc.creative-review/1` (`Panel:90-93`, `creative-review.ts:21-27`):
   - capped at 1 MB and 8 rounds (`:4`);
   - `reviewStatus` is always "pending" (`:58`) and `authorType` is always "human" (`:67`);
   - a change made in another tab is refused rather than overwritten (`Panel:73`).
10. **Docs**: `docs/creative-review.md` and `README.md:95-99`.

## (b) Roadmap items it serves
- **R4**: items 4–6, partly.
- **R8**: items 1–3, partly.
- **R10**: item 7, partly.
- **R5**: items 6, 8 and 9, partly, since findings and rounds are bound to plan and file hashes.
- **R11**: partly. It is a responsive disclosure that drops to one column under 700 px (`creative-review.css:18`).
- **R0**: partly (see d).

## (c) Tests
- **`tests/domain/creative-review.test.ts`** (7 tests):
  - SHA binding and export round-trip;
  - the 1 MB edge;
  - stale rounds, and refusing a foreign project;
  - evidence required, and "approved" rejected;
  - file rebinding;
  - API early reads refused;
  - cues leave the plan unchanged.
- **`tests/ui/creative-review.test.tsx`** (3 tests): unscored export, a plan edit keeps the earlier round, and observations are disabled until ready, plus the other-tab guard.
- **`tests/e2e/creative-review.spec.ts`** (1 spec): attach the film, finding, observation, an axe check, export, edit and reload, and no overflow. It runs at the 1440, 768 and 375 projects (`playwright.config.ts:32-45`).
- **`visual-bar.spec.ts`**: only makes the probes less flaky (`expect.poll`, platform shortcut, Highlight border).
- **Config**: workers and maxWorkers set to 2, a strict test port, and no reuse of an old server.

## (d) Reconciling older PRs (R0)
- It reconciles **RenderBrief #5 only**. Merge `7b11648` brings in `9613c69`, which is PR #5's exact head (REST API).
- `777ddb4` then bumps the dev overrides further: undici 8.12.2, plus zod and minimatch (`pnpm-workspace.yaml`).
- PR #5 itself is still open, and would be superseded if #10 lands.
- No Lab, Editor or Booster PRs are reconciled, which is expected in this repo.

## (e) Distance from current main
- Main is 10 commits ahead, all from 2026-11-29: the 200 % text work, the 66ch measure, new-tab names and focus.
- The trial merge of origin/main into a local branch gave **0 conflicted files**. Only two files changed on both sides, and both auto-merged: `src/ui/StudioPage.tsx` and `tests/e2e/visual-bar.spec.ts`.
- On the merged tree, tsc, eslint and vitest all passed: **46 files, 396 tests**. Browser tests were not run (unverified).
- The merge was aborted afterwards, and `/home/user/renderbrief` is untouched.

## (f) Quality and rule concerns
- **Storage**: one new key, `idc.renderbrief.v1.creative-review.<briefId>` (`Panel:36` + `useLocalWorkspace.ts:4,86`). It is new, and no existing key is changed.
- **Formats**: there is a new companion file. `idc.production-handoff/1` and `idc.editor-kit/1` are untouched.
- **Routes, CSP and headers**: no route is added. This repo has no CSP or header file, and none is added.
- **Human gates**: no `data-human-gate` is added or changed. Nothing can approve, and the score is human and subjective. No AI score exists.
- **Posting and network**: no fetch, upload or posting. The YouTube links appear only in the docs.
- **Model names**: none in `src/` or `tests/`. "Codex" and "Claude" appear only in the `ops/` evidence and state files.
- **Drift against the new main**:
  - `.cr-workbench p { max-width: 75ch }` (`creative-review.css:3`) is wider than main's suite measure, `--notice-measure: 66ch` (`origin/main:src/styles.css:80`).
  - It is also unverified whether the 2-column grid holds at 200 % text.
- **Rigid validator**: it needs exactly 5 variants in a fixed axis order, and shots of 90 s or less (`creative-review.ts:31,59,63-65`). Any later change to the axes would invalidate saved books.
- **R4 wording mismatch**: the lenses are human prompts, not "simulated with its model" as R4 asks. That is safer, but it differs from the spec.
- **Minor**:
  - the cues are computed twice per render (`Panel:121`);
  - lists are keyed by index (`:123, :131`);
  - the form saves only one evidence reference (`:159`);
  - `observedAt` is the time the note was recorded, not when the metric was measured (`:170`).
- **Ops state**: `ops/mission/state.json` and `journal.md` are edited. They say release gates are unchanged.

## Roadmap coverage
- R0: partly covered (RenderBrief #5 only; Lab #24, Editor #18 and #19, and Booster #34 and #35 are other repos)
- R1: not touched
- R2: not touched
- R3: not touched (the short-shot cue only says to audition the speech boundary)
- R4: partly covered (human lenses with evidence in RenderBrief; no Booster packaging seats, and no simulated critique labelled with its model)
- R5: partly covered (plan and film SHA bindings and stale rounds in RenderBrief; no parent or recipe lineage, and nothing carried through the Lab handoff)
- R6: not touched
- R7: not touched
- R8: partly covered (hypotheses, provenance and a local side-by-side; nothing in the Editor, a one-variable change can't be verified, and claim evidence is cued but not enforced)
- R9: not touched
- R10: partly covered (observations tied to hypothesis, hash, window and source; no Booster link, no released-variant record, and no learning-review summary)
- R11: partly covered (this panel only, and its prose is wider than the 66ch measure)
- R12: not touched