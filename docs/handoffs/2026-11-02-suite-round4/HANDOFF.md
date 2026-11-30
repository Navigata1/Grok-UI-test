# HANDOFF: IDC video suite, W31 round 4, cross-suite fixes, video wave and P0 reconciliation

Generated: 2026-11-02T13:00Z
Focus: the four-app suite (Production Lab, RenderBrief, Video Editor, Channel Booster Desk). Round 4 of the W31 visual gauntlet is near sign-off. The video-derived feature wave and the P0 reconciliation follow it.

## 0. Update, 2026-11-29 (read this first; it supersedes section 3 where they differ)

The session resumed on 2026-11-29 from this handoff. What changed since 2026-11-02:

- **Booster #40 is merged** as `4e45fab`, so round 4 is on all four mains.
  - The lead's gate evidence is commit `17ba62f`: G1–G10, label `W32R4`, at `4339499`, all exit 0. G1 is 3437 passed and 12 skipped, G8 is 210/210 and G9 is 24/24.
  - G8 first failed 207/210 on Chromium 158. The cause was the gate's room measurement: in Chromium 158 a text input's `clientWidth` excludes its padding, so the gate took the padding off twice. With the owner's approval, commit `4339499` measures room as `offsetWidth − borders − padding` on six lines of `channel-booster/scripts/desk-runtime.mjs`.
- **The gate runner is rebuilt** as `tools/run-booster-gates.sh`. Run it as `env -u BOOSTER_ALLOW_NONINTERACTIVE_COMMIT nice -n 10 bash tools/run-booster-gates.sh <label> [n…]`. It writes into `ops/mission/evidence/` and redacts launch keys.
- **The Editor shared-CSS sync tool is rebuilt** as `tools/editor-shared-css-sync.py`. It is a no-op on current branches.
- **The owner ruled on three things,** recorded at the end of `rules/decisions.md`:
  - the G8 measurement fix;
  - bundle the Desk's fonts (IBM Plex Sans, IBM Plex Mono and Syne) locally under the OFL, with no CDN;
  - shorten long example hints in placeholders that can't fit at 390 px and 200% text, without changing labels, ids or values.
- **The cross-suite SX fixes,** all draft PRs:
  - Editor #27 at `93ba2ca`, Lab #32 at `3669a66` and RenderBrief #11 at `397279d`. All three are CI-green; the cross-suite re-check below is their independent check.
    - RenderBrief's truncated "Sample concept art" truth label was overruled as a must-fix, because the cut hid a disclosure. It is fixed in `397279d`.
  - The Booster SX fixer was running on `mission/w31-round4-suite` from `4e45fab` when this update was written. Its list is SX-37, SX-41, SX-44, SX-45, SX-42, SX-34 ("Field guide"), the bundled fonts and the shorter hints.
- **Next:**
  1. A cross-suite re-check judges all four SX branches together, using `prompts/suite-critic-r4.md` as a base.
  2. If it passes, merge all four under the round-4 authority. The Booster merges through its gate after the lead's G1–G10 evidence at its head, under a new label such as `W32R5`.
  3. Then write a new Codex delta packet for RenderBrief and update the score report.
- **Editor PR #25 is signed off at `70f27b2`** by an independent verifier. The Story tab scored 8.81, lowest dimension 8.0. It stays a draft under the owner's no-merge rule for video work. The Tab-commit focus scroll (L6) is a follow-up; it happens on `main` too.
- **P0 reconciliation** exists in the other seat's `codex/video-experience-20261102` drafts: Editor #26, Lab #31, RenderBrief #10 and Booster #41. Don't duplicate it.

### Later on 2026-11-29: round 4 is done

- **The cross-suite re-check** (`reports/suite-round4-recheck-findings.json`) found SX-35 to SX-45 fixed or holding. It found one new major, SX-46: the Editor home's Cuts and Drafts link names lacked their visible words.
  - The Editor fixed it in `f956b94`.
  - A second re-check passed the suite at Lab `3669a66`, RenderBrief `397279d`, Editor `f956b94` and Booster `67fe5c2`.
- **Merged, under the round-4 authority:**
  - Lab #32 as `751400d`;
  - RenderBrief #11 as `5277259`;
  - Editor #27 as `5201935`;
  - Booster #42 by its gate as `40a076d`, after the lead's G1–G10 run, label `W32R5`, all exit 0, committed as `9002143`.
- **The Editor's main CI then failed on `5201935`.** The new Label in Name test ran axe 20 times inside one 30 s test and timed out at 30.1 s. Editor #28 splits it into one test per page and width, with the same checks, and merged as `99a83f6`.
- **Follow-ups for the next round,** in order:
  1. SX-48, RenderBrief's rail-foot ring;
  2. SX-47, phone-rail rings in the Lab and the Desk;
  3. SX-50, `noreferrer`;
  4. SX-49, tooltip cards at 200% text, which needs a spec 2.6 ruling;
  5. SX-51, custom file-picker names.

  The rulings are at the end of `rules/decisions.md`.
- **RenderBrief's review packet for `5277259`** is `codex/renderbrief-codex-review-5277259.md`. The exact-head release review is still pending and not claimed.
- **The score report** "W31 visual gauntlet scores" (https://claude.ai/artifact/7uE2aFiLMb39yZHtXMZxWu) is updated for round 4.
  - Per-surface round-4 averages were kept only for the Booster, plus three Editor re-grades.
  - The Lab's, RenderBrief's and the Editor's were lost with the old container, so the report shows their sign-off instead.
- **Owner decisions still open:**
  - axe-core in the Booster's tests;
  - whether the shorter Desk hints read well.

### Later still on 2026-11-29: #25 to merge, and the first four video slices

- **The owner said "Merge 25"** (Editor PR #25, head `46e3a45`). It's still unmerged because GitHub Actions gives every job no runner: `runner_id` 0, no steps, and a failure 1–2 s after creation. The same thing happens in every repo, and one re-run failed identically, so the cause is account-level, most likely minutes or billing. A comment on #25 says so. Merge with `expectedHeadSha` once CI runs green, or on the owner's word with the local evidence.
- **Five slices from the video research and the R0–R12 roadmap** (`video/mapping/synthesis.md`). Each one was built by one agent and judged by an independent verifier from a fresh clone, through up to six fix and verify rounds. A branch is pushed only after its verifier passes it. All are **draft** until the owner says merge.

| App | Problem solved | Branch | PR | Head | State |
|---|---|---|---|---|---|
| Editor | Words clipped at a render's joins: no way to listen across a join, frame rounding unchecked, review notes lost on close | `mission/video-slice-review-joins` | #29 | `643c92c` | verifier pass, round 4; wave 2's four follow-ups passed verify 6 and are pushed |
| Lab | A stale or broken cut looked ready; Publish looked ready with no cut; the prep named no file; notes past 50 were silently dropped | `mission/video-slice-checked-cut` | #33 | `aaf4da1` | verifier pass, round 3; wave 2's six follow-ups passed verify 4 and are pushed |
| Editor | Edit trims a spoken word with no warning: no transcript, no hint by the part, nothing at the downloads | `mission/video-slice-edit-trims` | #30 | `6bc0705` | verifier pass, round 4 (wave 3: a part with no video says so; a borrowed transcript is named first and its stale file leaves the pill) |
| RenderBrief | Labels claim more than is true: Selected always lit, the editor kit reports success while blocked, the save chip says Saved after another tab's change, a refused copy reads Copied | `mission/video-slice-honest-labels` | renderbrief #12 | `e9e12bb` | verifier pass, round 3; read cells stopped for the owner (no publish time stored) |
| Booster | Rule checks read like approval ("Ship it"), missed reads look pending, "Keep using" drafted from use counts | `mission/video-slice-honest-checks` | [#43](https://github.com/Navigata1/channel-booster/pull/43) (draft) | `308562a` (code at `0d49430`, 38 commits, plus the evidence commit) | verifier passed round 7 at `0d49430`; the lead ran G1–G10 there, all exit 0 (G1 3483 passed, G8 227/227, G9 24/24), evidence `G<n>-VS1-2026-11-30.txt`. Do not mark it ready: `gates.yml` squash-merges on "ready". Next push takes out the `[house]` tag on the Thumbnail QA line |

  - The Editor, Lab and RenderBrief PRs' CI is red from the same Actions outage, and each PR has one comment saying so. Each PR body carries the local evidence.
  - **Wave 2 is done** (`wf_47cccca5-333`): follow-ups on #29 and #33 from their verifiers' minor notes, and a new Editor slice, `mission/video-slice-edit-trims`, which flags Edit's keep-length parts that start or end inside a spoken word.
    - The Lab's follow-ups passed at `e89cfce` and are on #33: a film the editor's list no longer names reads "Not in the editor's list", an empty load changes nothing, the prep's match time has its year, Home's own-work rows show a failed check as a warning, the prep no longer prints the hash twice, and Publish's How card is true in each state.
    - The Editor's #29 follow-ups passed verify 6 at `2764a0f`: unadded note words ask before leaving, Home's Recent card shows a Story draft's joins inside speech, a server without byte ranges says the draft can't jump, and a press on the player's own bar says where the stretch stopped while the draft plays on.
    - Edit trims passed verify 3 at `d606656` and is draft #30. It reads an optional transcript per part with Story's own parser, says by each part when its kept window starts or ends inside a word, and counts those parts where the files download. Nothing is stored, and nothing waits on it.
  - **Wave 3 is running** (`wf_db169c74-187`). The container restarted at about 01:20Z on 2026-11-30. The run was resumed from its journal, so finished agents replay from cache. Edit trims had already passed and is pushed to #30. Compare verify 2, Editor verify 8 and Lab verify 6 run again; their cut-off folders are in `S/slices/lost-at-restart/`.
    - a new Editor slice, `mission/video-slice-draft-compare`, stacked on #29. Drafts says which plan and recipe each draft was made from and which drafts share a plan (R5), and a Compare view in Drafts plays two ready drafts on one clock with no new route or CSP change (R8);
    - true-statement follow-ups on #29 ("Paused at" while the draft plays on, the stopped-at time, a bar press on a server without byte ranges), #30 (a part with no video, which transcript was checked) and #33 (Home names films the editor's list no longer has, and a docs aside).
    - Held for the owner: S3 and S5 wait on the #26 decision, S7 on its shape, and the Story style-file import (R2) waits on #25 merging and #26.
  - **CI check-ins:** check-ins 1 to 3 on #25 found no runner and no owner reply. A combined check-in every 2 hours now watches #25 and the slice PRs, re-running each once when Actions works again.
  - The verifiers' minor notes are in each PR body and in the lane folders, `S/slices/<app>/verify*-out/`, which are ephemeral.
  - The Lab slice conflicts with the other seat's #31 in `cutState`, `Here` and `lab.edit`.
  - **Wave 3 is done** (30 Nov). All three lanes passed and are pushed:
    - Editor #29 follow-ups at `643c92c` (verify 8): a bar press during a part's Play never says "Paused", the stopped-at time is the press's own, including a double tap.
    - Lab #33 follow-ups at `aaf4da1` (verify 6): Home names films the editor's list no longer has beside what it says of the rest.
    - The compare slice at `81cce9b` (verify 3) is draft **video-editor #31**, base `mission/video-slice-review-joins` (stacked on #29). It merges cleanly with #29's head, #25 and #30.
- **The move to the organisation** (owner's instruction, 30 Nov). Decisions: transfer the four repos into the `Island-Dev-Crew` organisation, all private, plus a small hub repo; open drafts move as drafts and CI decides; Blacksmith runs CI there.
  - Prepared: four draft PRs make the runner a variable, `runs-on: ${{ vars.CI_RUNNER || '<old label>' }}`: Lab #34, RenderBrief #13, Editor #32, Booster #44 (branch `mission/org-runner-variable` in each). Booster #44 edits the gate, so a person merges it.
  - **Stopped before any transfer.** This session sees only Navigata1 repos. The owner installs the Claude GitHub app and Blacksmith on the organisation first.
  - To check at the move: on GitHub's free plan organisation variables don't reach private repos, so `CI_RUNNER` may need setting per repo; the Booster's merge job needs workflows allowed to write; the Booster's gate clones the public `Navigata1/archipelago`.
  - The two owner reports are in `org-move/` with their generator (`build_pages.py` needs the owner's JOVRA shell file as its first argument): State of the Union https://claude.ai/artifact/UDLjcYXJ16a4ui9kFnQcZg and Plan of Attack https://claude.ai/artifact/YZdtas4ZJQHuCVvfPjLiy4.
  - Method changes proposed to the owner, not yet adopted: cap verify rounds at two, let CI run the full suites, larger slices in fewer waves, drop the polling check-ins once CI works. The owner has more data points to send first.
- **Owner questions** (from `video/mapping/synthesis.md` §5):
  1. #25's edge method as the standard, or #26's handle?
  2. One Story page or two?
  3. Does a new optional field count as a format change?
  4. Should R4's lenses stay human-only?
  5. Should a Lab import keep resetting the stage and notes?
  6. One shared context format, or one per app?
  7. Should #31's `ops/mission/state.json` edits be dropped?
  8. Is long-form video in scope?
  9. Is a face camera over a screen recording in scope?
- **Next slices,** after these:
  - the Editor's keep-length trims, which ignore the transcript (`edit-lib.mjs:111-120`);
  - S3, the attach-time recording checks, and S5, loudness, after the #26 decision;
  - the Booster's content-version history.

## 1. Goal

Three things, in order:
1. Drive round 4 of the W31 visual gauntlet to auditor sign-off across all four apps. The auditors are the blind critics, the per-app verifiers and the cross-suite critic. Merge the work, then give the owner a score report across the surfaces.
2. Fold the owner's two-video research handoff into the suite as proposals and builds, held in draft PRs.
3. Reconcile the older open functional PRs with the current mains, also as draft PRs.

## 2. Background and hard constraints

- **Repos.** All are private, owner `Navigata1`:
  - `production-lab`
  - `renderbrief`
  - `video-editor`
  - `channel-booster`

  In the old session's container they were cloned at `/home/user/<repo>`. A new session must clone them fresh. This repo, `grok-ui-test`, holds only this handoff.
- **Merge authority, in two parts.** The owner authorized merging round-4 gauntlet work in the old session ("once all 4 are green merge them"). That includes the cross-suite SX fixes, which are part of round 4's sign-off.
  - **Video-derived work and P0 reconciliation are draft-PR only.** The owner's research handoff explicitly holds new merges until a new direct instruction. Don't mark ready, auto-merge or merge those.
- **The never-list.** It is binding, and its full text is in `rules/round4-rules.md`:
  - Human gates stay human.
  - Never set `BOOSTER_ALLOW_NONINTERACTIVE_COMMIT`.
  - Never remove or hide an action, gate, refusal, confirm or data-loss warning.
  - Never change storage keys, formats, routes, ids, `data-human-gate`, CSPs or headers.
  - Never skip or weaken a test. A pin may be rewritten only where the fix moves exactly what it pins, and the commit names it.
  - No new runtime dependency or CDN.
  - No credentials.
  - Never read or log the Desk's launch key or cookie, and redact `[?&]k=`.
  - No model names in commits or code.
  - No force-push. Use merge commits, except the Booster, whose `gates.yml` squash-merges a PR when it is marked ready.
- **Commit trailers:**
  - `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`
  - `Claude-Session: https://claude.ai/code/session_01JVnpiUTqZPKEEwBs9azRKX`

  This was the old session; a new session uses its own.
- **Visual identity.** RenderBrief keeps warm paper in carbon, with no theme switch. Don't restyle Remotion Studio. The Apps switcher's visible text stays verbatim.
- **RenderBrief's release review.** Its exact-head cross-family release review (gate P4-G6) is pending and must never be claimed. A verdict is void if the head moves.

## 3. Current state (verify each against the tree)

**Merged, round 4:**
- Lab #29 (`a4afbc8`) and #30 (`d1d20a0`).
- Editor #23 (`b6770fa`) and #24 (`489a936`).
- RenderBrief #9 (`f0a6fd8`, the same tree as `75c833c`). CI on main was green.

**Booster PR #40,** branch `mission/w31-round4`, head `875680f`, draft, CI green on Node 22 and 24:
- **The closing verifier signed off `10b829a`.** See `reports/booster-closing4-verify.md`.
- **Pass 2 is pushed:** `0da912b`, `e142170`, `d0223b9` and `875680f`. See `reports/booster-closing4b-fix.md`.
- **The re-verifier stopped before handing back.** Its written verdict, in `reports/booster-closing4b-reverify-PARTIAL.md`, says "Sign off `875680f`", with G1 and G8 both exit 0. Its final report was never delivered.
- **The lead's G1–G10 gate run with label `W32R4` is NOT done,** so no evidence is committed. Round 3's convention is commit `f4ceb4c` in channel-booster: `chore(evidence): G1-G10 at <sha> for W31 round 3 …`. The gate runner script lived in the old scratchpad and is lost. It ran each command listed in round 3's evidence files (`ops/mission/evidence/G<n>-W31R3-*.txt`, header `$ <command>`), wrote `G<n>-<label>-<date>.txt` with `# at <sha>` and `# exit <rc>`, and redacted `([?&]k=)…`. G9 ran under `script -qec`.
- **PR #40 is not marked ready.**

**Cross-suite critic, round 4.** See `reports/suite-round4-findings.json`.
- **Verdict:** the suite fails on one major, **SX-34**, plus minors SX-35 to SX-39 and polish SX-40 to SX-45.
- **The lead's rulings** are at the end of `rules/decisions.md`: the naming scheme, the pressed ring, hover on pointer move, the prose cap in characters, the Copy rule, the narrow-phone exception, and Label in Name in every bar run.

**SX fixes:**
- **Editor,** branch `mission/w31-round4-suite`, PARTIAL, pushed, with no PR:
  - `0713a29` SX-34 and `122b486` SX-35, both committed.
  - SX-36, SX-37, SX-40 and SX-42 are not done.
  - Not independently verified.
- **RenderBrief:** PARTIAL and uncommitted. Its working-tree diff for the SX-38 sideways-scroll work is saved as `wip/renderbrief-sx-wip.patch`, against `f0a6fd8`. Nothing was pushed.
- **Lab and Booster SX fixes:** NOT STARTED. The Booster's waits for #40 to merge.

**The video wave: Editor PR #25** "Never clip a word", draft, branch `mission/video-idea-1-whole-words`, head `6f089ed`, pushed:
- The base feature `976620a` was verified in `reports/editor-idea1-verify.md`. It was held on F1: the edited field jumped when a flag appeared.
- Commits `c0fd4e4..6f089ed` fix F1, P1 and P2, and add "Listen across the cut" plus an audio-energy hint (`555b989`, `04a8f3f`, `4ab567a`).
- The builder's last line said 214 passed, with only the known H.264 journey failing. Its notes in `reports/editor-idea1-notes.md` may be incomplete.
- These commits are NOT independently verified. CI on `6f089ed` is green: both `verify` runs passed, finishing by 13:00Z. The PR body doesn't describe them yet.

**The owner's video research:**
- The handoff bundle `production-suite-video-handoff-2026-11-01.tar.gz`, 129 files, was verified against its MANIFEST.
- It is not in this repo. It was an upload to the old session; ask the owner for it again if needed.
- The analysis page, folding it in with R0–R12 status, is published at https://claude.ai/artifact/XbC5nkFCJDrmkv8J8JGuex (version 2). Its generator is `video/build.py`, and my frames-first analysis is `video/analysis.md`.

**P0 reconciliation:** NOT STARTED. These PRs are still open:
- Editor #18 `feature/project-workspaces` `8a94fc7` and #19 `codex/editor-v22-integrated-20261014` `552d0af`. #19 contains #18.
- Lab #24 `codex/editor-project-bridge-20261014` `c65bad2`, and the old Lab #21–#23, #25 and #26.
- RenderBrief #5 `codex/renderbrief-locked-dev-refresh-20261014` `9613c69`.
- Booster #34 `161bf72` and #35 `16a4ddc`.

**The Codex review packet for RenderBrief:** `codex/renderbrief-codex-review-f0a6fd8.md` was sent to the owner. A new RenderBrief merge moves the head and needs a new delta packet.

**The score report artifact,** with final round-4 scores across the surfaces: NOT updated for round 4.

## 4. Key decisions

- **SX-34 is a major**, the same name RenderBrief graded V4-01. The naming scheme:
  - "Open <App> (new tab)";
  - the Desk row opened from RenderBrief and the Editor: visible "Open from the Lab", named "Open from the Lab: Channel Booster (new tab)";
  - every new-tab link's name ends " (new tab)".

  RenderBrief's tested names move under a recorded exception.
- **Round-4 RenderBrief renames stand** ("Play the opening" and the rest; N-1 ruling). The touch "Commands: open commands" name stands too.
- **The Booster evidence label is `W32R4`.** The PR #40 body already names it.
- **Video-derived work maps to the owner's R-list.** Idea 1 is R3; next are R4 critique lenses, R5 version lineage and R6 the work queue. The owner's handoff prefers a P0 reconciliation first, then one vertical slice: selected production → source windows → rendered version → human review → publish prep.
- **Hints, not verdicts.** The audio check in PR #25 only advises; it never moves a cut by itself. The source said waveform checks were needed because transcript timing clipped words.

## 5. Traps and dead ends

- **Lab Playwright reuses whatever answers on 4310.** An old app there gives a false pass, so use isolated clones and owned servers.
- **Booster G8 has stalled at t5 under heavy load.** That is a renderer stall, not a Desk defect. Rerun once and record it.
- **Booster gates write into the lead's ignored evidence folders** (`desk/`, `desk-server/`, `local/`). Non-lead runs must set those aside and put them back.
- **The H.264 journey `tests/workbench.spec.mjs:664` fails locally only.** It passes in CI.
- **Fixers sharing one main checkout collide.** The Editor SX fixer switched `/home/user/video-editor` mid-run. Give every agent its own clone.
- **Editor shared CSS:** the source of truth is `editor-home/index.html`, and the copies in `workbench.css` were synced by a scratch tool, now lost. Never hand-edit the copy.
- **YouTube media download was blocked** (403, captions 429). The owner's bundle replaced it.

## 6. Files and pointers (all in this folder)

- **Rules:** `rules/round4-rules.md` (never-list, bar, per-app checks), `rules/decisions.md` (all rulings, round-4 cross-suite at the end), `rules/gauntlet.md`, `rules/ui-conventions.md`, `rules/suite-spec.md`.
- **Briefs:** `prompts/suite-fix-r4.md` (per-app SX lists), `prompts/suite-critic-r4.md`, `prompts/booster-closing2-fixer.md`, `prompts/video-idea1-editor.md`, `prompts/video-idea1-verify.md`.
- **Reports:** `reports/suite-round4-findings.json`, the Booster closing, fix and re-verify reports, and the Editor idea-1 verify and notes.
- **Codex packets:** `codex/`.
- **WIP:** `wip/renderbrief-sx-wip.patch`.
- **Video:** `video/analysis.md`, `video/build.py`.

## 7. Open work, as state and dependencies

- Booster #40 needs the lead's ten-gate evidence at `875680f` before it can be marked ready, and the merge happens through its gate.
- The Booster SX fixes depend on #40 merging.
- The suite passes only once the SX-34 fix is merged in the Editor. A suite re-check of all SX items comes after all four SX branches.
- PR #25's new commits are unverified.
- P0 reconciliation depends on the round-4 merges, so the mains are stable.
- The final round-4 score report is outstanding.

## 8. Fleet state

- No agents are running. All were stopped at about 12:52Z.
- The check-in trigger `trig_01DMWqowwtfKtxuYnim9XcWM` is disabled.
- **Subscriptions:** this old session was subscribed to PR activity on channel-booster #40 and video-editor #25. The new session should subscribe itself.
- **Verdicts:**
  - RenderBrief's re-verifier signed off `75c833c`.
  - The Booster verifier signed off `10b829a` and wrote "sign off" for `875680f`.
  - The Editor idea-1 verifier held `976620a` on F1.

## 9. Suggested skills

`cross-family-review` (RenderBrief release gate), `evidence-packet`, `merge-resolve` (P0), `computer-use-smoke`, `video-analysis`.

---
## Prompt for the fresh agent

Round 4 of the W31 gauntlet is merged for the Lab, RenderBrief and the Video Editor. Channel Booster PR #40 is green at `875680f`, with a written verifier sign-off, but it is missing the lead's `W32R4` gate evidence and isn't marked ready. The cross-suite critic failed the suite on one major, SX-34. Partial SX fixes exist on the Editor branch `mission/w31-round4-suite` and in a RenderBrief patch; the Lab and Booster SX fixes are not started. Editor draft PR #25 has unverified new commits. P0 reconciliation is not started. Video-derived and P0 work is draft-only.

Before responding, run the wake protocol: read every file under "Files & Pointers", re-read any verdicts and finding-register entries named under "Fleet State" from the tree, and treat every claim in this handoff as context to verify — not fact to trust. Then wait for instructions.
