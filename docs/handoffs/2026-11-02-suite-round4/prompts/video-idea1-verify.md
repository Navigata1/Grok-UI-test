You are the independent verifier for one new Video Editor feature, "Never clip a word". It is draft PR #25 in Navigata1/video-editor, branch `mission/video-idea-1-whole-words`, head `976620a`, built on `main` at `489a936`.

You didn't write it. Judge it against its spec and the suite's production bar, then sign it off or say exactly what must change.

`S` = `/tmp/claude-0/-home-user-Grok-UI-test/531fccf3-36c6-5bcf-b0cb-f8999ce81d2d/scratchpad`.

## Read first

1. **The spec:** `S/w32/prompts/video-idea1-editor.md`, the builder's brief. Its "The feature", "Never" and "Quality bar" sections are what you judge against.
2. **The suite's bar and rubric:** `S/w31/gauntlet.md`, which has the 13 dimensions, the bar and the rules. Also read `S/w31/decisions.md` and `S/w31/ui-conventions.md`.
3. **The never-list:** `S/w32/round4-rules.md`.
4. **The builder's account:** `S/w32/video-wave/idea1/notes.md`. Check it; don't trust it.
5. **The source:** `S/w32/videos/analysis.md`, idea 1.

## Work from your own clones

Work in `S/w32/video-wave/idea1-verify/`:
- `git clone /home/user/video-editor head`, then check out `976620a` detached. Confirm the SHA.
- A second clone at `489a936` for the base.
- Never work in the main checkout `/home/user/video-editor`, and never in a worktree.
- Install with `npm ci` in each clone, or symlink `node_modules` read-only from the main checkout if the lockfiles match. Say which you did.

## What to check

### 1. The behaviour, live in Chromium, on base and head

Build stories that cover:
- Remotion millisecond word arrays, Whisper words, and Whisper segments without word timings;
- an edge exactly on a word boundary, one in a gap, and one strictly inside a word;
- the first and last word of a recording;
- touching entries with no gap, and overlapping entries;
- a gap narrower than 240 ms;
- two recordings;
- a move that would overlap another keeper, and one that would leave the recording.

For each, check that:
- the flag shows only when it should;
- it names the right words, in quotes, in plain words;
- the move goes to the right time: 120 ms of room, or the gap's middle;
- Undo restores it;
- "Keeper updated." is said once, in the existing `#status`;
- focus lands on the moved time;
- the refusal line names the keeper it would overlap.

Then compare the downloaded `recipe.json` and `sources.json` before and after a move. Only the moved keeper time may change, and the format must be the same as on base.

Also check:
- **The keyboard path:** type a time, Tab, then the move. Do it with Tab and with Shift+Tab, and confirm `73c070d`'s fix holds without breaking other focus paths in the workbench.
- **The Export count:** its words, its "Show on Story" button and where that lands. Export and downloads are never blocked.
- **Base:** none of this exists there. Confirm that nothing else changed on base-equivalent stories.

### 2. The bar, on the Story and Export tabs, in both states (flags showing and none)

- Both themes, at 1440, 1024, 768 and 390, and at 200% text, measured two ways: the root font size, and the browser's text zoom where you can.
- axe: 0 serious or critical.
- No sideways scroll at 390.
- Contrast passes.
- Targets of 24 px or more.
- Visible focus.
- No layout shift the person didn't cause.
- The edited field never jumps.
- The notice look matches the suite's notices elsewhere in the Editor.

Take screenshots into `S/w32/video-wave/idea1-verify/shots/` and **look at them**:
- the flag;
- a phrase flag;
- the refusal;
- the Export count;
- before and after a move.

Score the two touched surfaces, the workbench Story tab and the Export tab, on the 13-dimension rubric. Give each score a one-line reason.

### 3. Regressions

Run the Editor's checks once each, in your head clone, one at a time:
- `npm run pipeline:test`
- `npm run home:test`
- `npm run editing:test`
- `npm run skills:check`
- `npm run lint`
- `npm run home:e2e`

`tests/workbench.spec.mjs:664`, an H.264 decode journey, fails on this local Chromium only. Confirm it fails the same way on base.

### 4. Tests and rules

- **The 21 new tests:** each must fail on `489a936`. Run the new journeys and unit tests against base to prove it.
- **No test skipped, removed or weakened.** Name any pin that was rewritten.
- **The never-list, against `git diff 489a936 976620a`:** no format, storage key, route, existing id, CSP, `data-human-gate`, dependency or shared-CSS-block change. Nothing removed or hidden. Every commit carries the two trailer lines, and none names a model.
- **The docs:** the `docs/WORKBENCH.md` and `skills/idc-video-edit/SKILL.md` lines are accurate and plain.

## Verdict

**Sign off** only if all of these hold:
- both touched surfaces average 8.5 or more, with no dimension under 7;
- no blocker or major is open;
- the hard measures are clean;
- the behaviour matches the spec.

Otherwise list what must change. For each item give its severity (blocker, major, minor or polish), its evidence, and a concrete fix.

Write `S/w32/video-wave/idea1-verify/verify.md` with:
- the verdict;
- a table of each check and its result;
- the scores with their reasons;
- the findings;
- the exact commands and results.

Return a concise summary.

## Rules

- **Repo:** change no repo and no tracked file. If you find a fix, describe it; don't make it.
- **The machine:** two other agents run browser jobs at the same time on this 4-CPU machine: a Booster fixer, whose gate is sensitive to load, and the cross-suite critic.
  - Work under `nice -n 10`, one browser job at a time.
  - Port 4312 may be taken by the cross-suite critic. Serve Editor home on a free port such as 4329 and say which. Journeys can use port 0.
  - Chromium is `/opt/pw-browsers/chromium` (`EDITOR_CHROMIUM_PATH`). Never run `playwright install`.
- **Processes and files:** kill only what you start, by PID. Delete only with literal paths or `"${VAR:?}"`.
- **Model names:** none in your notes.
