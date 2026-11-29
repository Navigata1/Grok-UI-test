# PR #26 (video-editor, draft, head 45d817f)

I cloned it fresh to `/tmp/claude-0/-home-user-Grok-UI-test/531fccf3-36c6-5bcf-b0cb-f8999ce81d2d/scratchpad/understand/draft-video-editor`. The merge-base is 489a936 (#24). The PR is 41 commits and 144 files, +11,210/−1,209. It contains the PR #19 head (552d0af) and the PR #18 head (8a94fc7). Line numbers are at the branch head.

## (a) What it adds
1. **Capture preflight (command line).** It pairs a camera file with an optional screen file and optional WAV/M4A/MP3 audio. It records hashes, clocks, sample rate and one offset. It warns when there is no audio, and that one offset can't fix drift (production_experience.py:97-113). When a saved capture is reused, it re-checks the bytes and clocks (116-131).
2. **Home → Edit form "Pair and check camera / screen recordings".** It builds the capture command but never runs it (index.html:896-904, home.mjs:869-875, lib.mjs:465-471).
3. **Proposals (command line).** It widens a keeper edge to the whole word plus a handle. It suggests "fit" when text is small. It repeats back hashed reference windows with a rights claim. It adds a dialogue-source audio plan. Nothing is applied (production_experience.py:134-186).
4. **Artifact lineage.** It records the output, plan, map, recipe and source hashes, plus an optional parent. check-artifact fails if any bytes change (189-229).
5. **Portable context export** (232-247). Handoff import accepts it and drops capabilities and approvals (production_handoff.py:236-241).
6. **Audio check.** It measures sample peak and RMS on the rendered file, bound to the file's hash. It exits with code 2 above the ceiling (production_experience.py:260-276, 314).
7. **Carried over from #18/#19:**
   - `video_project.py` init/inspect/open, with CLAUDE.md, AGENTS.md and HANDOFF.md templates (video_project.py:75, 204-213).
   - A second Story page at `/story.html` (scripts/editor-home-server.mjs:36-49), linked from the rail (index.html:835).
   - Suite style import that keeps each rule's origin (story-style.mjs:39-54).
   - Prepare writes an exact frame allocation and a new caption draft (story_edit.py:77-78).
   - Truthful empty states for a new project (home.mjs:394, 439, 700; lib.mjs:363; editor-home-lib.mjs:122-136).
8. **Workbench commands** now use paths inside the production and a `$production` variable (workbench.mjs:1385-1392). The downloaded bindings leave audioMode for you to choose (1231).
9. **Dependencies.** Remotion moves from 4.0.523 to 4.0.540, with fast-uri and typescript-eslint overrides (package.json:9-31). No new package.

## (b) Roadmap fit
- Items 1 and 2 serve R1, partly.
- Item 3 serves R3, R2 and R12 (audio plan only), each partly.
- Item 4 serves R5, partly.
- Item 5 and the init templates serve R7, partly.
- Item 6 serves R12, partly.
- Item 7 serves R0, R2 partly (style origins) and R11 partly (Story is tested at 375, 768 and 1440 px, tests/story.spec.mjs:114).

## (c) Tests
- `test_production_experience.py` has 10 tests, using real FFmpeg media at :86. I ran them: all 10 pass. I also ran the story-state and story-style Node tests: 11 pass.
- New tests also cover:
  - the Home capture command (scripts/editor-home.test.mjs:926);
  - the capture form at phone and desktop widths (tests/editor-home.spec.mjs:2791);
  - empty projects (editor-home.test.mjs:863; tests/empty-project.spec.mjs);
  - Story journeys (tests/story*.spec.mjs, 17 tests);
  - about 68 Python and Suite tests from #18/#19.
- The PR says 218+30 Python, 84 Home and 231 browser tests pass, with hosted CI green at 45d817f. I did not rerun those, so that is unverified.
- Missing: no test checks that a handle stays out of the next word.

## (d) R0
It reconciles the Editor's older PRs only. #19 and #18 come in through one merge commit, c8cb604 (docs/VALIDATION-EXPERIENCE-20261102.md:3-5). Both PRs are still open. Lab #24, RenderBrief #5 and Booster #34/#35 are in other repos and are not touched. The reconcile was against the #24-era main, not today's.

## (e) Distance from main
- main is 10 commits ahead (#27, #28).
- Trial merge of origin/main: **1 conflicted file, `editor-home/index.html`**. It is in the rail: the new Story link meets main's "Drafts " Label-in-Name space. I aborted the merge.
- I also tried merging PR #25's branch, which already contains main. That gives **4 conflicted files**: `editor-home/index.html`, `scripts/editing.test.mjs`, `skills/idc-video-edit/SKILL.md`, `tests/workbench.spec.mjs`. I aborted that too.

## (f) Concerns
1. **R3 bug, confirmed with a probe.** The handle is added even when an edge already sits in a pause. With the edge at 1000 ms, the next word at 1050 ms and a 120 ms handle, the suggested end is 1120 ms. That is inside the next word, and no warning shows (production_experience.py:156-157, 182). This is the opposite of #25, which moves edges into the pause. The two should use one method.
2. A missing confidence value counts as 0, so every word triggers the "Low-confidence" warning (153-155). Confirmed.
3. **Duplicate `/api/transcript`.** Main's handler at server:219 runs first, so the branch's copy at :248 is dead code. Main's handler returns plain-text errors. The Story page calls `response.json()` on them (story-project.mjs:34-35), so its friendly error message is lost. The exact text shown is unverified.
4. `/story.html` has no W31 suite shell: no Apps switcher, folder chip or footer. It also has the same title as `/workbench.html`, "Story workbench · Video Editor" (story.html:6, 14-16). That leaves two Story pages with one name.
5. Home gains a second polite live region (index.html:903). W31's SX-42 ruling allows one per page (main tests/suite-shell.spec.mjs:360-363). The region also re-announces the whole command on every keystroke. Whether the SX-42 test fails after merge is unverified.
6. **Changes to existing output formats:**
   - the shape of caption-draft.json (story_edit.py:78);
   - handoff `source.projectId` changes from "workbench" to the project UUID for initialized projects (story_edit.py:102);
   - non-ASCII text is now written as raw UTF-8, so byte hashes change (story_support.py:34);
   - the sources.json audioMode default is now null (workbench.mjs:1231).

   Each change is defensible, but each is a format change.
7. check-artifact does not re-check the parent chain (216-229).
8. `$production` is not set in a fresh terminal, so the copied commands break there (workbench.mjs:1392).
9. **Rule checks that pass:**
   - no storage key changes (Story only reads prefs, story-project.mjs:46-47);
   - CSPs unchanged; no data-human-gate edits;
   - every report has review pending and applied false;
   - capabilities say upload and publish are false (production_experience.py:236);
   - nothing posts; no model names in code;
   - no remote resources (fonts are local, story-foundation.css:1-8).

## Roadmap
R0: partly covered (Editor #18/#19 are folded in, but onto the #24-era main; the other apps' PRs are untouched)
R1: partly covered (command line plus a command builder; no preview check, sync-anchor UI, device or permission states, or Lab link)
R2: partly covered (hashed, rights-tagged reference windows are repeated back, not extracted into a pattern profile or recipe)
R3: partly covered (whole-word widening on the command line; the handle can clip the next word; no listening or waveform check; no UI; overlaps #25)
R4: not touched
R5: partly covered (byte lineage and a check command; no approval binding, no Lab handoff, no UI)
R6: not touched
R7: partly covered (context export/import and init templates; the capability list is fixed, not a manifest per host; I found no test that resumes on a second host)
R8: not touched
R9: not touched
R10: not touched
R11: partly covered (Story page tested at 375/768/1440; no W31 shell; other apps not touched)
R12: partly covered (sample peak/RMS bound to the file hash; no stems, gain curves, audition controls, LUFS or true peak)