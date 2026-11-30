## Production Lab draft PR #31: what it adds and how far it is from main

**Setup.** I made a fresh clone at `/tmp/claude-0/-home-user-Grok-UI-test/531fccf3-36c6-5bcf-b0cb-f8999ce81d2d/scratchpad/understand/draft-production-lab`. The PR head is `2128cd4`, which matches `refs/pull/31/head`. The merge-base with main is `d1d20a0` (#30). The branch has 5 commits: `c65bad2` (the head of PR #24), `db5d845` (merges PR #24 with `d1d20a0`), `dac4322` (the product change), and `0d886e7` and `2128cd4` (evidence and docs only). Nothing in `/home/user/production-lab` was changed.

### (a) User-visible features, (b) roadmap items

1. **Work queue panel.** This is a closed disclosure on Production, "Work queue and portable context" (`ContinuityPanel.tsx:11-26`, mounted at `ProductionPage.tsx:177`).
   - Each production gets one row with a state pill: Waiting for source, Checking source, Needs connection, Needs review or Needs your decision (`:6`, `:18`).
   - Each row shows the next action and a "What this is based on" note with the owner (`:19`).
   - A "Show all active productions" toggle leaves out archived productions and untouched samples (`:10`, `:15`).
   - Other productions get an "Open <title>" button (`:20`). A blocked row links to "Check editor outputs" (`:21`).
   - Only the Edit stage reads live observations: loading, error or a retained video (`continuity.ts:22-28`). The error check runs before the ready check, so a blocked row never shows as ready.
   - Serves R6 partly and R11 partly.
2. **Download production context.** The button is at `ContinuityPanel.tsx:23`, the export at `App.tsx:278`, and the notice at `notices.ts:24`.
   - It writes a new format, `idc.production-context/1`, with the handoff, the edit directions, the work items, review "pending" and resume text (`continuity.ts:34-47`).
   - It includes a capability list. Every entry has `grantsAuthority:false`, and render and publish are always false (`continuity.ts:38-43`).
   - It falls back to compact JSON to stay under 2 MB (`continuity.ts:50-56`).
   - Serves R7 partly and R5 slightly.
3. **Import a context file** through "Import project file" (`adapters.ts:112-116`).
   - The import gets a fresh identity and pending review. Capabilities and work items are dropped. Directions are checked against the handoff revision.
   - All imports reset the stage to `creative` (`adapters.ts:7`), so a resumed production loses its stage.
   - Serves R7 partly.
4. **Separate editor project, from PR #24.**
   - A new setting, `IDC_VIDEO_EDITOR_PROJECT`, selects the project folder (`editor-project.mjs:9-17`).
   - The inventory runs `production_manifest.py --project`. It checks the folder's identity (realpath, dev and inode) and the `projectRoot` the tool returns. It never falls back to older outputs (`editor-project.mjs:27-41`).
   - I confirmed that Editor main's tool accepts `--project` (`video-editor production_manifest.py:159`) and returns `projectRoot` (`:141`).
   - The hint text is updated at `OutputsPage.tsx:44` and `SettingsPage.tsx:99`. There is a new message for any 500 error (`App.tsx:268`).
   - Serves R0, and R5 slightly.
5. **`LAB_PORT`, an isolated test port.** See `start-lab.mjs:14-16` and `:35`, `lab-server.mjs:20-26`, and `playwright.config.ts:7-10` (`reuseExistingServer:false`). This is test hygiene only.
6. **Two fixes.**
   - The timeline re-measures when you return to Production (`SceneSequence.tsx:23`, `:33`).
   - The danger button no longer blends colours during its transition (`styles.css:120`). Serves R11 partly.
7. **Docs and records:** `docs/VIDEO-EXPERIENCE.md`, `docs/PRIVATE_REVIEW_HANDOFF.md`, `README.md:7`, and the files under `ops/mission/*`.

### (c) Tests
- **Unit:** 6 new tests in `continuity.test.ts:9-51`. They cover the size limit, that an imported hash is never treated as present or approved, the revision binding, fresh identity and pending review, refusal of foreign directions, and the publish and learn labels.
- **Browser:** 1 new test, `continuity.spec.ts:5`. It does a round trip and checks that a forged "approved" status and forged commands are dropped. It also checks overflow and runs an axe accessibility scan at 1440, 768 and 375 px.
- **Bridge:** `editor-project-check.mjs:20` and `:29` (5 subtests, from PR #24), plus `lab-server-check.mjs:75` (Host and Origin checks on the isolated port).
- **Browser, other:** `front-door.spec.ts:252` (from PR #24). One existing expected message was changed in `visual-gauntlet.spec.ts:897`.
- **My rerun on the trial merge with main:** typecheck passed, 169 of 169 unit tests passed, and 27 of 27 bridge tests passed. I did not run the browser suite. Its "526 pass" figure in `lab-validation.json` is unverified.

### (d) Reconciling older PRs (R0)
- It reconciles only Lab PR #24. That PR is still open.
- The other apps are said to be reconciled in sibling PRs (Editor #26, RenderBrief #10, Booster #41, per `PRIVATE_REVIEW_HANDOFF.md:11-15`). I did not verify that.
- Its base comes before main's W31 round-4 follow-up, #32.

### (e) Distance from main
- Main is 6 commits ahead of the merge-base (#32: theme ring, label-in-name, Copy status, 66ch prose, design notes).
- **The trial merge had 0 conflicted files.** Five files auto-merged: `App.tsx`, `styles.css`, `ProductionPage.tsx`, `front-door.spec.ts` and `visual-gauntlet.spec.ts`.
- I aborted the merge. I then redid it on a local branch only to run the tests above, and deleted that branch afterwards.

### (f) Concerns
- **Mission policy (biggest issue).** `ops/mission/state.json:18-20` changes `branchPrefix` to `codex/` and replaces the merge notes with "Never merge…". Merged as-is, this would overwrite the mission policy on main. It also reformats about 300 lines of PR history. These ops edits should be dropped or split out.
- **Status line placement.** The context button reuses `data-status-at="export"` (`ContinuityPanel.tsx:23`). Its notice will then likely show at the top export echo (`ProductionPage.tsx:137`), and the page may scroll away from the button. Not checked in a browser.
- **Error wording.** Every 500 now says "selected editor project" (`App.tsx:268`), even when no separate project is set.
- **Stage reset on import** (`adapters.ts:7`).
- **Editor errors are global.** One inventory failure marks every Edit-stage production as blocked.
- **Owner shown as a raw id.** The row says "Owner: video-editor" with no link to the app.
- **Dev dependency bumps:** vite 8.2.4 and vitest 4.1.12 (`package.json`). No new package, but out of scope.
- **Hard-coded owner path** `/Users/IDC2.5/...` (`editor-project.mjs:6`). This existed before and was only moved.
- **Rules checked and fine:**
  - Storage keys are unchanged. The browser test at `front-door.spec.ts:252` checks the library key.
  - The new format is additive.
  - No routes are added.
  - The CSP and security headers are unchanged (`lab-server.mjs:6`, `:30`). Only the Host and Origin values follow `LAB_PORT`, and the default stays 4310.
  - No `data-human-gate` attribute is touched, no approve control is added, and nothing posts anywhere.
  - No model names appear in code. The docs mention only "Claude" and `codex/` branch names.

### Roadmap
- R0: partly covered (Lab PR #24 only; base is behind main #32; PR #24 is still open; other apps are in sibling PRs I did not verify)
- R1: not touched (the separate project folder is related, but there is no capture pairing)
- R2: not touched
- R3: not touched
- R4: not touched
- R5: partly covered (queue ids bind to the source revision and the project identity is checked; no version records and no approval bound to bytes)
- R6: partly covered (no rendering, retry, missing-access or export states; only Edit is observed; owners are not linked)
- R7: partly covered (versioned context and capability list, no credentials; tested only by re-import into the same Lab; stage is reset; no per-host adapters; Editor import is unverified)
- R8: not touched
- R9: not touched (only a "no publication observed" label, `continuity.ts:29`)
- R10: not touched (only a "has not read metrics" label, `continuity.ts:30`)
- R11: partly covered (new disclosure panel checked at 3 widths, plus the timeline fix; no task-fitted layouts)
- R12: not touched