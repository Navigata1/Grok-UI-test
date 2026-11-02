# Verify: "Never clip a word" (Video Editor, draft PR #25)

Branch `mission/video-idea-1-whole-words`, head `976620a` on base `489a936`. Independent verifier; I didn't write it.

`S` = `/tmp/claude-0/-home-user-Grok-UI-test/531fccf3-36c6-5bcf-b0cb-f8999ce81d2d/scratchpad`, `V` = `S/w32/video-wave/idea1-verify`.
Evidence is in `V/logs/`, `V/shots/`, `V/e2e/` and `V/downloads/`. The tools that made it are in `V/tools/`.

## Verdict

**Not signed off: one item must change.**

**What must change.** When a typed keeper time raises a flag, the edited field moves up on screen:
- 30 to 64 px at 1440, for a keeper in the lower part of the cut column;
- 61 px at 390 with Tab;
- 0 px on base in the same states.

The cause is the Workbench's `tell()`. It scrolls the keeper's "Keeper updated." line back into view, and the new flag has pushed that line down. This fails the bar's "the edited field never jumps". In effect it also fails the spec's "No layout shift when a warning appears". The builder's notes say the field's position is "unchanged everywhere", but their journey measures the field only inside its card, so it can't see this. I rate it **minor in harm**: the field stays in view with its ring, and nothing is lost. But it is a stated measure that isn't clean, so the PR isn't signed off until it's fixed (F1).

**Everything else holds:**
- **Behaviour:** it matches the spec in every case I built, on my own transcripts, live in Chromium. That covers the flag, its words, the move's time, Undo, a single "Keeper updated.", focus, the refusal, the Export count and its button, untouched downloads, and the Tab fix.
- **Machine gates (96 runs on head):**
  - 0 axe violations of any impact;
  - 0 px sideways at every width, including 390 at both 200% methods;
  - text contrast 12.47:1 or better;
  - targets 28 px or more (32 on a phone);
  - focus ring present in 48 of 48 checks;
  - 0 layout shifts the person didn't cause.
- **Scores:** Story tab 8.77 (lowest 7.5, motion and feedback, held down by F1); Export tab 8.96 (lowest 8.5).
- **Tests:** all 20 new tests fail on base. That's 20, not 21: 10 engine, 4 wording and 6 journeys.
- **Never-list and suite checks:** the never-list is clean, all six checks pass on head, and the one e2e failure is the known H.264 journey, failing identically on base.

After F1, only the field-position measure and its journey need re-checking. The two polish items, P1 and P2, don't block.

## Setup

- **Clones:** `V/head` and `V/base` were cloned from `/home/user/video-editor` and checked out detached, at `976620a59c605cad02d3549c0f57ead1f794c34d` and `489a93653b448fddf5782e66f55b0a15737e52bf`.
- **Dependencies:** `node_modules` is **symlinked**, used read-only, from the main checkout. The three `package-lock.json` files are identical (sha256 `4dcb7c27…bd73a`). Nothing writes to it: `tsc` is `noEmit`, ESLint runs without a cache, and Playwright output goes to `EDITOR_E2E_DIR`.
- **Red-proof trees:** `V/red-base` (`489a936`) and `V/red-ebf` (`ebf7233`) are `git archive` exports, not repos. Each has head's three test files copied in, so no repo or tracked file changed.
- **Servers:**
  - My harness served Editor home on **127.0.0.1:4329** (head) and **127.0.0.1:4330** (base), in-process, one at a time.
  - The Playwright journeys used port 0.
  - 4312 and 8770 were never touched.
- **Machine:** everything ran under `nice -n 10`, one browser job at a time, on Chromium `/opt/pw-browsers/chromium`.
- **Clean-up:** both clones are clean at the end (`git status` empty), the fixtures are removed, and no process of mine is left.
- **Main checkout:** another agent moved it from the PR branch to `mission/w31-round4-suite` at 12:11 (its reflog). The PR branch is still at `976620a`. I only read it.

## Checks and results

| Check | Result |
|---|---|
| Flag shows only when it should | **Pass.** No flag in these cases: an edge on a word boundary, between two touching words, in a gap, at 0 before the first word, or at the recording's end. A flag 1 ms inside a word, inside overlapping entries, and inside a phrase. Each edge is read against its own recording. |
| Names the right words, in quotes, plain | **Pass.** "This end cuts into “tomorrow”." · "This end cuts into “first” and “then”." · "This start lands inside the phrase “An hour from the city…”." A one-word segment reads as a word: "This end cuts into “Okay”." |
| The move goes to the right time | **Pass.** 120 ms of room: 3.38 (3.5−0.12), 4.72, 0.38, 6.12. The gap's middle under 240 ms: 2.0 (1.9–2.1) and 6.815 (6.7–6.93). Touching words: 0.8, "before the word". First and last word: 0 and 8.0, the recording's end, never past it. |
| Undo restores it | **Pass.** The header's Undo brings back the old time and the flag. |
| "Keeper updated." said once, in `#status` | **Pass.** 11 of 11 moves set `#status` exactly once. There is one live region, and the line also shows under the keeper. |
| Focus lands on the moved time | **Pass.** It lands on From or To, with a 2 px ink ring, on click, Enter and Space. |
| Refusal line names the keeper | **Pass.** "Moving it to the pause at 0:06.8 would overlap keeper 2." It says "keeper 1" after the keepers are reordered, and "…would overlap keeper 3." for a start. No button is offered. |
| `recipe.json` and `sources.json` before and after a move | **Pass.** A move changes only `keepers[0].endMs` (6300 → 6815) and the values derived from it: timeline end, `totalDurationMs`, and the now-whole "tomorrow" caption. `sources.json` is unchanged. The result is identical to typing 6.815. Base and head give byte-identical files (ids normalised) for the same story. |
| Keyboard path: type a time, Tab or Shift+Tab, then the move | **Pass.** Tab lands on the move, Shift+Tab on From, and Enter moves. On base both Tab commits drop the focus to `BODY`. The `73c070d` fix holds on all 11 Tab and Shift+Tab commit paths I tried: From or To, with or without a flag, one or two keepers. Each lands on the next or previous stop with its ring. |
| Other focus paths | **Unchanged.** These match base exactly: Enter commit, refused times, an unedited Tab, the range form, the title, feedback, Remove/Undo, keeper reorder, the transcript arrows, and a 60-stop Tab walk. The only addition is the move, right after its To field. |
| Export count | **Pass.** "2 cuts land inside a word or phrase." / "…a phrase." / "3 cuts land inside a word." with the meaning line. It updates after each move and takes no room at zero. "Show on Story" selects Story and lands on the first move, or on the refused edge's time, in view at every width and theme. |
| Export never blocked | **Pass.** Both downloads stay enabled with flags showing, no dialog appears, and the recipe and bindings are byte-identical to base. |
| Base | **Pass.** No flag, no count slot and no console error anywhere. Apart from the moves themselves and the Tab-commit focus (the `73c070d` fix), every value, readout, status line, live region and button state matches head step for step. The no-flag cut column and Export card are **byte-identical PNGs** at four widths in both themes (16 of 16). |
| axe 4.13.0, both tabs, both states, 4 widths, 2 themes, 3 text modes | **0** violations of any impact in 96 runs on head, and 0 in 32 on base. |
| Sideways scroll at 390, and everywhere | **0 px** in all 96 runs, including 390 with doubled text and with a 200% root font. |
| Contrast | Lowest text: Story 14.2 (dark) and 12.47 (light); Export 13.05 and 13.38. Warn icon 4.98:1 or better, left rule 6.13:1 or better. The move's border is 1.79 (dark) and 1.58 (light), in line with the suite's own small buttons at 1.27–2.17:1, so it's the shared button design. |
| Targets | Move 189×28 at 1024/768, 189–204×32 at 390, and 163×47 at 1440, where it wraps. "Show on Story" 109×28, and 109×32 at 390. None under the floor. |
| Visible focus | 48 of 48: a 2 px solid ink ring, never clipped. |
| No layout shift the person didn't cause | **0** unexpected shifts on the flag, the move and Story → Export → Story, in 16 runs per tree. Base has load-time shifts too (1–3 per load, as on head), so they are not this PR's. |
| **The edited field never jumps** | **Fails at 1440 and on a phone with Tab** (F1). The field keeps its place in its card, but the window or cut column scrolls 30–64 px when the flag appears. Base: 0. |
| Notice look matches the suite | **Pass.** The keeper flag, the Export count, the Workbench's `#unsaved-note`, and Editor home's `#cuts-warn` and `#folder-warn` compute the same fill, 3 px rule, radius, padding, 13/19.5 type, 16 px icon and 500-weight first line, in both themes. |
| 200% text, root font size | The root grows to 32 px and rem columns double (cut column 288 → 576 px at 1440), but **text stays 13 px**: the type scale is px. Nothing breaks. Chromium's own font-size setting (CDP `Page.setFontSizes`) gives the same. Same on base: suite-wide, not this PR. |
| 200% text, text zoom | Chromium has no text-only zoom, so I used the gauntlet's `doubleText()` harness. No word breaks, nothing overflows its card, no sideways scroll, axe 0. |
| Regressions | pipeline 164 OK; home:test 83/83; editing:test 29/29; skills:check bytes-verified; lint clean; home:e2e **210 passed, 1 failed** (`workbench.spec.mjs:664`, `readyState` 0 at line 713, **identical on base**). |
| New tests fail on base | **20 of 20.** Unit 14/14 (`engine.clippedEdges` ×10, `lib.clipWords` ×3, `lib.clipSummary` ×1). Journeys 6/6, each at its first feature assertion. At `ebf7233` the Tab journey alone fails ("Received: inactive"), so it pins `73c070d`. |
| Test strength | Seven single mutations of the engine and wording: six are caught. The seventh, `<` to `<=` at exactly 240 ms, is equivalent, because the middle equals the 120 ms room there. |
| No test skipped, removed or weakened; pins | No test line was removed, no `.skip`/`.only`/`fixme`, and **no pin rewritten**. The test diffs are additions only. |
| Never-list against `git diff 489a936 976620a` | **Clean.** Recipe and download format, storage keys, routes, existing ids (one new id, `#export-cuts`), CSPs, `data-human-gate`, dependencies, shared CSS blocks (byte-identical base to head in both files), the Apps text: all unchanged. Nothing removed or hidden. Four of four commits carry the two trailers, and no model name appears elsewhere. |
| Docs | Plain and nearly accurate. The `docs/WORKBENCH.md` line leaves out the refused move and touching words (P2). The `SKILL.md` line is accurate. `skills:check` covers only `skills/idc-video-suite`, so the edited skill is outside its checksums, as the builder said. |
| Cuts page left alone | Agreed. It lists finished cuts, kept files and caption counts, with no keeper edges. |

## Scores (13-dimension rubric, head `976620a`)

These are scored as the surfaces stand now, weighted toward what this PR changes. The unchanged parts carry the round-4
sign-off (Story Workbench 8.85 / 8.62).

### Workbench, Story tab: **8.77** (lowest 7.5)

| # | Dimension | Score | Reason |
|---|---|---|---|
| 1 | Layout and grid | 8.5 | The flag sits in the card's grid between the times and the buttons, aligned to the notice's text column, at every width. In the 288 px cut column at 1440, each flag adds about 115 px, so few keepers fit per screen. |
| 2 | Spacing rhythm | 9 | The suite's 8 px notice rows and 12 px under the notes; two flags stand the row gap apart. |
| 3 | Typography | 9 | 13 px words, a 500-weight first line, curly quotes, a five-word phrase quote with an ellipsis; nothing under 12 px, no broken words at 200%. |
| 4 | Colour and contrast | 9 | Only warn tokens, no new colours; words 12.47:1 or better and the icon 4.98:1 or better, in both themes. |
| 5 | Component consistency | 9 | The shared notice and `.btn sm`, computing exactly like Editor home's warn notices. |
| 6 | States | 9 | Flagged, refused (a reason in place of the button), moved, undone; word, phrase and touch variants; focus-visible on each new control. |
| 7 | Iconography | 9 | The suite's 16 px warn triangle in its tone, on the first line. |
| 8 | Motion and feedback | 7.5 | Said once in the one live region, focus on the moved time, 0 unexpected shift. But the edited field moves 30–64 px when its flag appears low in the column (F1). |
| 9 | Hierarchy and focus | 8.5 | A quiet caution and a small secondary move; "Export the cut" stays the one primary. Several flags at 1440 get busy. |
| 10 | Responsive and touch | 9 | Nothing sideways in 48 Story runs; 28 px targets on desktop and 32 on a phone; the label wraps rather than overflowing. |
| 11 | Accessibility | 9 | axe 0. The move is named by what it does and described by the flag and its keeper; the time is described by its flag; one live region; Tab commits keep the focus (a base bug fixed). |
| 12 | Polish | 8.5 | Plain, consistent words and plurals. But at 1440 the move is a two-line centred pill (P1), and the guide's line leaves out the refused case (P2). |
| 13 | Identity and suite coherence | 9 | The Editor's Garnet look, with a notice and button identical to Editor home's. |

### Workbench, Export tab: **8.96** (lowest 8.5)

| # | Dimension | Score | Reason |
|---|---|---|---|
| 1 | Layout and grid | 9 | The count sits in the card's flow, under the summary and above the downloads, at full card width; it takes no room at zero. |
| 2 | Spacing rhythm | 9 | The card's own gaps above and below, and the notice's 8 px rows. |
| 3 | Typography | 9 | The count line at 500 weight, the meaning line regular, held to the measure; it wraps cleanly at 390. |
| 4 | Colour and contrast | 9 | 13.05:1 (dark) and 13.38:1 (light) or better; the icon 5.35:1 or better. |
| 5 | Component consistency | 9 | The same notice and `.btn sm` as the keeper flags and Editor home. |
| 6 | States | 9 | Empty, singular, plural, word, phrase and mixed. It follows each move and goes at zero, and the downloads stay enabled throughout. |
| 7 | Iconography | 9 | The same warn triangle. |
| 8 | Motion and feedback | 9 | No shift on a tab switch. "Show on Story" lands on the first move, or the refused time, in view at every width, with its ring. |
| 9 | Hierarchy and focus | 8.5 | A decision fact between the summary and the primary download. The warn fill draws the eye first, which is fair, but it is a second focal point. |
| 10 | Responsive and touch | 9 | Nothing sideways; 109×28 and 109×32 targets. |
| 11 | Accessibility | 9 | axe 0. "Show on Story" is described by the count; no new live region; it never gates. |
| 12 | Polish | 9 | Plain words throughout. "Cuts" here means edit points while Story calls the whole edit "the cut", which is natural editing language (noted only). |
| 13 | Identity and suite coherence | 9 | As above. |

## Findings

### Must change

**F1. Minor (fails the bar's "the edited field never jumps"): the edited field moves on screen when its flag appears.**
- **What happens.**
  - A typed time that cuts into a word inserts the flag under the times. That pushes the keeper's own status line ("Keeper updated.") further down.
  - `tell()` then runs `keeper-N-status.scrollIntoView({ block: "nearest" })`, which scrolls the window or the cut column to show that line, and the field moves up with it.
  - Base makes the same call, but its line still fits, so nothing moves.
- **Evidence:**

  | Case | Head | Base |
  |---|---|---|
  | 1440, one keeper (`look-*.json`) | −30 px | 0 |
  | 1440, three keepers, the lowest keeper, Enter or Tab (`jump4-*.json`) | −64 px | 0 |
  | 1440, keepers at y 233 and 430 | 0 | 0 |
  | 390, Tab, lowest of three keepers (`jump4-*.json`) | −61 px | 0 |

  - **Call trace:** `jump3-*.json` shows the `scrollIntoView keeper-2-status {"block":"nearest"}` call followed by the scroll.
  - **Shots:** `shots/head-jump-1440-before.png` and `head-jump-1440-after.png` (keeper 1's title leaves the top), against `shots/base-jump-1440-*.png`.
  - **Why the journey misses it:** "the flag lands under the times without moving them" measures the field in its card and the card in its list (`list.scrollTop` added back), so it passes while the field moves on screen.
- **Fix.** Keep the edited field still when its own flag appears. Either option works:
  - (a) Put the keeper's status line (`keeper-${i}-status`) right after the times row, above `.clip-notes`. That matches the shared rule "an inline status line, right after the control row that acted", so the line never sits below a new flag.
  - (b) In the keeper-time and move paths, skip `tell()`'s scroll while the edited field and its flag are in view. `#status` still speaks the words.

  Then make the layout journey stricter, which the rules allow. Measure the field's `getBoundingClientRect().top` in the **window** before and after the commit, at 1440 with three keepers editing the lowest, and at 390 with Enter and Tab. Expect 0 with Enter. With Tab, expect no more than the browser's own focus scroll to the move, with the field still in view.

### Polish (doesn't block)

**P1. Polish: at 1440 the move's label wraps to two centred lines.**
- **What happens.** In the 288 px cut column the move's label wraps inside the pill ("Move to the / pause at 0:00.4"), making it 163×47. That's legible, but the most-seen desktop state looks heavy.
- **Evidence:** `shots/head-card-phrase-1440-dark.png`, `head-move-before-1440-dark.png`, `bar-story-flags-1440-*-100.png`.
- **Fix.** Pick whichever fits on one line at 1440, and measure it at 100% and 200% text:
  - let the notice's button start under the icon (`.alert > .btn { grid-column: 1 / -1 }`), which gives it about 189 px;
  - or keep "Move to 0:00.4" as the visible words and carry "the pause" in the description.

**P2. Polish: the guide's step 3 says "one press moves it into the nearest pause".**
- **What it leaves out.** When the move would overlap another keeper, there is no press, only a reason. Where words touch, the move goes onto the words' shared edge, not into a pause.
- **Evidence:** `docs/WORKBENCH.md:7` on head.
- **Suggested words:** "An edge that falls inside a transcript word or phrase is flagged on its keeper with what it cuts. One press moves a start to before it and an end to after it, with 120 ms of breathing room where the pause allows; where that would overlap another keeper, the flag says so instead. Export counts these edges; nothing moves by itself and no download waits on them."

### Observations (no change needed)

- **The new-test count.** The brief counts 21 new tests; the diff has 20 (10 in `scripts/editing.test.mjs`, 4 in `scripts/editor-home.test.mjs` and 6 in `tests/workbench.spec.mjs`). The builder's notes also say 10 + 4 + 6.
- **What a screen reader hears when a typed edit raises a flag.** The live region says only "Keeper updated.". The flag's words reach assistive tech through the field's description, read as the redrawn field takes the focus (Enter), or through the move's description (Tab). This is sound in structure, but I couldn't check it with a real screen reader here.
- **At the recording's edges, a narrow gap is halved, as the spec says literally.** For example, a first word at 0.1 s moves the start to 0.05 s, though no other word shares that gap. That is the owner's call, not a defect.
- **The bounds refusal can't fire with a valid transcript.** The gap rule keeps every move inside the recording. Live, a last word ending at the recording's end moves the end to exactly 0:08.
- **Labels round to tenths, the Workbench's convention.** "Move to the pause at 0:04.1" is a 4.05 s target.
- **Pre-existing on base, not this PR:**
  - Tab and Shift+Tab after a keeper time dropped the focus to `BODY`; `73c070d` fixes this.
  - At 1024 and 768 the field moves 47 px on both trees, from the same `tell()` rule.
  - At 390 with three recordings, an Enter commit on the third keeper moves its field **down 291 px on base** (199 on head) (`jump4-base.json`). This is worth a backlog item.
  - Type in px doesn't grow with the browser's font-size setting.

## Commands and results

Repo clones and their state:
```
git clone /home/user/video-editor V/head && git -C V/head checkout --detach 976620a   # 976620a59c605cad02d3549c0f57ead1f794c34d
git clone /home/user/video-editor V/base && git -C V/base checkout --detach 489a936   # 489a93653b448fddf5782e66f55b0a15737e52bf
ln -s /home/user/video-editor/node_modules V/{head,base}/node_modules                 # lockfiles identical
git archive 489a936 | tar -x -C V/red-base ; git archive ebf7233 | tar -x -C V/red-ebf # + head's 3 test files each
```

Checks on head (`cd V/head`, `PYTHONDONTWRITEBYTECODE=1`):

| Command | Result | Log |
|---|---|---|
| `nice -n 10 npm run pipeline:test` | Ran 164 tests, OK (28 s) | `logs/head-pipeline-test.log` |
| `nice -n 10 npm run home:test` | 83 pass, 0 fail | `logs/head-home-test.log` |
| `nice -n 10 npm run editing:test` | 29 pass, 0 fail | `logs/head-editing-test.log` |
| `nice -n 10 npm run skills:check` | `{"status": "bytes-verified", "files": 33}`, revision c35749b | `logs/head-skills-check.log` |
| `nice -n 10 npm run lint` | exit 0 | `logs/head-lint.log` |
| `EDITOR_CHROMIUM_PATH=/opt/pw-browsers/chromium EDITOR_E2E_DIR=V/e2e/head-full nice -n 10 npm run home:e2e` | 210 passed, 1 failed (`workbench.spec.mjs:664`, line 713, `readyState` 0) in 4.0 min | `logs/head-home-e2e.log` |
| (base) `nice -n 10 npx playwright test tests/workbench.spec.mjs:664` | 1 failed: same line 713, `readyState` 0 | `logs/base-e2e-664.log` |

The new tests against older code:

| Command | Result | Log |
|---|---|---|
| (`V/red-base`) `nice -n 10 node --test --test-name-pattern="never clip a word" scripts/editing.test.mjs scripts/editor-home.test.mjs` | 14 tests, 0 pass, 14 fail | `logs/red-unit-base.log` |
| (`V/red-base`) `nice -n 10 npx playwright test tests/workbench.spec.mjs -g "never clip a word\|a keeper time committed with Tab"` | 6 failed (lines 1768, 1806, 1832, 1913, 1945, 1977) | `logs/red-e2e-base.log` |
| (`V/red-ebf`) the same journeys | 5 passed; the Tab journey failed at 1977, "Received: inactive" | `logs/red-e2e-ebf.log` |

My harness (`cd V`, `nice -n 10 node tools/<tool>.mjs <repo> <port> <label>`; head on 4329, base on 4330):

| Tool | What | Result | Output |
|---|---|---|---|
| `behave.mjs` | 11 scenarios: boundary, gap, inside, touching, overlapping entries, gap widths, first and last word, segments, two recordings, refusals, Export count, downloads | as in the table above; base 0 flags | `logs/behave-{head,base}.json`, `downloads/` |
| `compare-downloads.mjs` | recipe and sources before and after a move, against typed, against base | only the moved time and its derived values change; base = head byte for byte | `logs/downloads-compare.json` |
| `focus.mjs` | 26 focus paths | Tab and Shift+Tab fixed; the rest identical to base | `logs/focus-{head,base}.json` |
| `bar.mjs` (`shots`) | 4 states × 2 themes × 4 widths × 3 text modes | 96 runs: axe 0, sideways 0, contrast and targets pass | `logs/bar-head.json`, `shots/bar-*.png` |
| `BAR_STATES=… BAR_MODES=100 bar.mjs` (base) | the same at 100% | 32 runs: axe 0, sideways 0; no-flag crops byte-identical to head | `logs/bar-base.json`, `shots/bar-base-*.png` |
| `look.mjs` | field position, shifts, notice look, before and after a move | 0 unexpected shift; notice styles identical; F1 at 1440 | `logs/look-{head,base}.json`, `shots/{head,base}-move-*.png` |
| `jump2.mjs`, `jump3.mjs`, `jump4.mjs`, `jumpshot.mjs` | F1: amount, cause and frequency | as in F1 | `logs/jump{2,3,4}-*.json`, `shots/{head,base}-jump-1440-*.png` |
| `show.mjs` | Show on Story at every width and theme, duplicate ids, what is said | lands in view, 16/16; no duplicate ids | `logs/show-head.json` |
| `cards.mjs` | flag, phrase and refusal crops | looked at | `shots/head-card-{word,phrase,refusal}-*.png` |
| `btnborder.mjs`, `fontsize.mjs` | button border against the suite; Chromium's font-size setting | as above | `logs/btnborder-head.json`, `logs/fontsize-head.json` |

Shots I looked at:
- `bar-story-flags-{1440,390}-{dark,light}-100.png`, `bar-story-flags-390-dark-text200.png`, `bar-story-flags-1440-light-root200.png`;
- `bar-export-flags-1440-dark-100.png`, `bar-export-flags-390-light-100.png`;
- `head-move-{before,after}-1440-dark.png`, `head-move-{before,after}-390-light.png`;
- `head-card-refusal-1440-light.png`, `head-card-refusal-390-dark.png`, `head-card-phrase-1440-dark.png`;
- `head-jump-1440-{before,after}.png`, `head-show-on-story-landed-390-dark.png`, `head-home-cuts-warn-1440-dark.png`.
