# Video idea 1, "Never clip a word": Video Editor, Story workbench

**Round 2 is at the end of this file.** It covers the verifier's F1, P1 and P2, and the next slice, "Listen across the
cut". The new head is in the clone `S/w32/video-wave/idea1/repo`, not in `/home/user/video-editor`.

`S` = `/tmp/claude-0/-home-user-Grok-UI-test/531fccf3-36c6-5bcf-b0cb-f8999ce81d2d/scratchpad`. Evidence is in
`S/w32/video-wave/idea1/` (`logs/`, `red/`, `e2e/`, `shots/`, `tools/`).

- **Repo:** `/home/user/video-editor`
- **Branch:** `mission/video-idea-1-whole-words`, from `origin/main` at `489a936` (fetched first). Upstream tracking was unset, so a bare `git push` goes nowhere by accident.
- **Head:** `976620a59c605cad02d3549c0f57ead1f794c34d`
- **Pushed:** no. No PR, rebase, amend or force.

## What it does

The rule comes from the creator's on-screen editing rules in video 1 (`V1 12:46`, "Never clip a word." over a
waveform; `V1 12:56`, two cut lines bracketing a word). I looked at both frames in `S/w32/videos/AtjFk9f44HE/sb-frames/`.

1. **Flag.** Every keeper edge, start or end, that falls strictly inside a transcript entry is flagged. An edge exactly
   on an entry's boundary is whole, and so is an edge in a gap. Gaps are taken between the union of entry intervals,
   as `analyzeSource` takes pauses. Entries that only touch leave a gap of no width, where an edge is already whole.
   Overlapping entries (ASR overlap) are kept whole together.
2. **Name.** The flag is the suite's caution notice (`.alert.warn`, the triangle icon), under the keeper's times and
   above its own buttons. It reads "This end cuts into “tomorrow”.", or "This start lands inside the phrase “An hour
   from the city…”." for an entry of more than one word (Whisper segments without word timings), quoting the phrase's
   first five words. With overlapping entries it names each, three at most ("“long” and “short”"). The time's field is
   described by its flag too.
3. **One press.** The flag's button moves the edge into the nearest gap that keeps the whole word. A start moves before
   it and an end after it, so a move only ever keeps more. It leaves 120 ms of breathing room where the gap allows
   (`production_transcript.py propose`'s `handle_ms=120`) and takes the gap's middle where the gap is under 240 ms.
   - The label names the time the Workbench's way (`formatEdge`): "Move to the pause at 0:12.4". Where the words
     touch, there is no pause: "Move to 0:00.9, after the word".
   - It is a keeper edit like any other. It goes through `change()`, so the header's Undo takes it back. "Keeper
     updated." shows under the keeper and is spoken by the one live region (`#status`). The focus lands on the time it
     moved, since the button goes with the flag.
   - Where the move would overlap another keeper of the same recording, there is no button. One line says why instead:
     "Moving it to the pause at 0:00.4 would overlap keeper 2."
   - The gap rule keeps every move inside the recording. The bounds refusal ("…would run past the recording’s end.")
     stays as a guard, with its words unit-tested; it cannot fire with a valid transcript.
   - Nothing moves by itself, and nothing is gated.
4. **The count.** It sits on the Export tab, where the person reviews the story (Recordings, Keepers, Cut duration)
   before the downloads, under that summary in the same caution notice:
   - the count: "2 cuts land inside a word." ("…inside a phrase.", "…inside a word or phrase.");
   - what it means: "The preview may cut those words off, and the captions leave them out.";
   - **Show on Story**, which opens Story through the tablist with the focus on the first flag's move (or its time,
     when the move is refused).

   The count takes no room when there is nothing to count. Both downloads stay enabled and give the same recipe and
   bindings. The handoff steps, refusals and the data-loss line are unchanged.
5. **The Cuts page:** left, because it has nothing to flag. Cuts lists finished compositions from `src/data.json`
   (title, length, chapters, kept file, Studio and Hand off). It has no keepers and no keeper edges, and each cut's
   captions run on that cut's own clock, not a source recording's. The Workbench is the only place keeper edges meet a
   transcript.
6. **Docs:**
   - `docs/WORKBENCH.md` step 3 gets two sentences.
   - `skills/idc-video-edit/SKILL.md`'s raw-footage stage lists the cut checks (story order, repeated takes, missing
     words, sentence edges), so the rule went in beside them.
   - `npm run skills:check` still verifies the pinned package (this skill is the repo's own, outside its checksums).

Where the logic lives:
- `editor-home/editing.mjs` `clippedEdges()` gives the facts. It is pure: it changes nothing. It checks the sources
  (`createSource`) and each keeper's recording and times the way `compileRecipe` does; uniqueness and overlap stay
  `compileRecipe`'s, and the Workbench's state has always passed it.
- `editor-home/lib.mjs` `clipWords()`, `clipSummary()` and `quoteEntry()` give the words.
- `editor-home/workbench.mjs` `clipNote()`, `renderClipCount()` and `showFirstClip()` draw them.
- `workbench.css` has the feature CSS: 15 lines, no colours, no shared block touched.
- `workbench.html` gains one empty slot, `#export-cuts`.

No change to the recipe format, `recipe.json` or `sources.json`, storage keys, routes, existing ids, CSPs or
`data-human-gate` attributes. No new dependency, no remote resource, and no new live region or role.

## Commits

| Commit | What |
|---|---|
| `f5a656e` | Find the keeper edges that cut into a word, and the pause each one can move to (`editing.mjs`, 10 unit tests) |
| `ebf7233` | Flag a keeper edge inside a word at its keeper, with one press into the pause, and count them on Export (`lib.mjs` words and 4 unit tests; the Workbench UI and 5 browser journeys) |
| `73c070d` | Keep the focus in the cut when a keeper time is committed with Tab (a bug already on `489a936`; 1 browser journey) |
| `976620a` | Say the whole-word rule in the workbench guide and the editing skill |

Each commit was checked on its own state: the unit tests, plus the targeted journeys for `ebf7233` and `73c070d`. The
logs are `logs/e2e-commit-b.log` and `logs/e2e-commit-c.log`. No test was skipped or weakened, and no existing pin
moved. `final/` holds the commit messages as written (`msg-a.txt` to `msg-d.txt`) and the copies of the final files
the commits were built from.

### Why `73c070d` (a bug fix the brief did not name)

On `489a936`, typing a keeper time and pressing Tab or Shift+Tab committed it, then dropped the focus to the page's
body, so the next Tab started from the skip link. The cause: the cut is drawn again while the browser moves the focus,
so the stop it had chosen is gone.

| Commit key | `489a936` | Now |
|---|---|---|
| Tab | body | "Move to the pause at 0:12.4" |
| Shift+Tab | body | the keeper's From |
| Enter | the field | the field |

The measurements are in `logs/focus-probe-main.json` (before) and `logs/focus-probe-after.json` (after). The
feature's natural keyboard path is "type a time, Tab to its flag's move", so I fixed it as its own small commit, with
a test that failed first (`red/e2e-red-focus.log`). It acts only when a committed time left the focus on the body. A
refused time keeps its card, so its Tab goes on as before.

## Tests and their red/green evidence

**Unit, engine:** `scripts/editing.test.mjs`, ten "never clip a word" tests, run by `editing:test` and `home:test`.
They cover:
- Remotion word arrays, Whisper words, and Whisper segments with and without words;
- edges on a boundary, in a gap and inside an entry, including 1 ms inside;
- the first and last word, starting at 0 and ending at the recording's end;
- touching entries with no gap;
- gaps of 100, 200, 239, 240 and 400 ms;
- overlapping entries;
- several recordings, where a keeper of another recording never blocks;
- a move that would overlap another keeper, including touching (not an overlap), two keepers splitting one word, and
  the nearest of two blockers in each direction;
- that the story is only read, and that invalid stories are refused.

Evidence:
- Red: `red/unit-editing-red.txt`. The 10 new tests fail with "engine.clippedEdges is not a function"; the 17
  existing ones pass.
- Green: `logs/unit-editing-green.txt` (27/27).
- Two of my own expectations were wrong when I checked them by hand before implementing: a keeper end that also
  landed inside a word, and a "nearest blocker" case with only one blocker. I fixed the tests, not the code.

**Unit, words:** `scripts/editor-home.test.mjs`, four tests covering a word, overlapping words, a lone mark, a long
entry, a phrase, a move into a pause or onto a touch, the refusals, and the count in singular, plural, words and
phrases.
- Red: `red/unit-wording-red.txt` ("lib.clipWords is not a function", "lib.clipSummary is not a function").
- Green: `logs/unit-wording-green.txt`.

**Browser:** `tests/workbench.spec.mjs`, six journeys. All six failed first: `red/e2e-red.log` for the five feature
journeys (no flag, no count) and `red/e2e-red-focus.log` for the Tab journey (the move was not focused).
- **The flag and the move.** The flag names the word. Tab goes from the To field to the move, and Enter moves the end
  to 4.05 s. The focus lands on the To field with its ring. "Keeper updated." shows under the keeper and in
  `#status`, and there is exactly one live region. The flag clears and "Keep" is back in the cut. Undo brings the old
  time and the flag back.
- **A phrase and a refused move.** A start inside a phrase quotes it, and its move is offered. A second keeper in the
  pause makes the line say why there is no button. With that keeper removed, the move lands at 0.38 s.
- **The Export count.** It is empty and hidden with nothing to count. Then "2 cuts land inside a word." appears, right
  after the summary.
  - Both downloads stay enabled. The recipe keeps 250–5000 and 0–3500 exactly as set, and its captions leave out
    "Hello" and "Keep" as before. The bindings, handoff steps and data-loss line are unchanged, and no dialog appears.
  - Show on Story is described by the count and leads to each flag in turn. The count follows each press and goes at
    zero.
- **Layout and contrast.** In both themes at 1440, 1024, 768 and 390:
  - the edited field keeps its place in its card, and the card its place in the list;
  - the flag sits between the times and the buttons, inside the card;
  - the move is at least 24 px (32 on a phone);
  - no layout shift happens that the person did not cause;
  - flag text, move and Export count all read at 4.5:1 or more;
  - nothing is under the type floor, and nothing scrolls sideways.
- **200% text.** No word in the flag breaks, the flag fits its card, and nothing scrolls sideways at 1440 or 390.
- **Tab commit.** Tab lands on the new flag's move, or on Remove when there is no flag. Shift+Tab lands on From. A
  refused time's Tab goes on to To.

Green: `logs/e2e-iter3.log` (6/6) and the full suite below.

## Measurements

Story with two flags (the desk keeper's end inside "tomorrow", the phone keeper's start inside a phrase) and a refused
move. Both themes, at 1440, 1024, 768 and 390, at 100% and 200% text, measured by `tools/measure.mjs`. Output is in
`logs/measure-final.json` and `.out`.

| | Dark | Light |
|---|---|---|
| Flag words | 14.2:1 | 12.47:1 |
| Refusal line | 14.2:1 | 12.47:1 |
| Move's words | 15.24:1 | 13.9:1 |
| Export count (both lines) | 13.05:1 | 13.38:1 |
| Show on Story | 15.24:1 | 13.9:1 |

**Targets:**

| Control | Size |
|---|---|
| Move | 189×28 at 1024 and 768; 189×32 on a phone; 163×47 in the narrow 1440 cut column, where its words wrap onto two balanced lines (the suite's button rule) |
| Move at 200% text | 354×47 (227×86 on a phone) |
| Show on Story | 109×28 (109×32 on a phone) |

**Layout:**
- Sideways scroll, Story and Export: 0 px everywhere.
- Edited field position when its flag appears: unchanged everywhere.
- Unexpected layout shift (entries without recent input): 0.
- Words broken in a flag at 200%: 0.
- At 100% text, Tab from the edited time goes to the flag's move.

**Pre-existing shift, not this warning.** At 1024 and below the cut sits under the transcript. An edit that drops
words brings the transcript's own legend line ("Struck-through words and pauses are outside your cut."), which moves
the cut panel down 26 px. That already happens on `489a936`:
- the transcript panel goes from 112 to 138 px in both trees (`logs/legend-probe-main.json`,
  `logs/legend-probe-feature.json`);
- the flag only grows the keeper card below the edited field (cut panel 778 px on main, 866 px here).

**axe** 4.13.0 (the Lab's copy, by path), with the earlier rounds' tags (wcag2a, 2aa, 21a, 21aa, 22aa, best-practice):
0 serious or critical in all 32 runs. Those are Story with flags and Export with the count, both themes, four widths,
100% and 200% text (`tools/axe.mjs`; `logs/axe-final.json`, `logs/axe-final.out`).

**Cost:** `clippedEdges()` at the engine's limits (100,000 words, 128 keepers each cutting into a word) takes 20 to
65 ms. `analyzeSource` on the same recording takes 130 to 170 ms, and `render()` already runs it three times
(`logs/perf.txt`).

### Shots (`S/w32/video-wave/idea1/shots/`)

| Shot | Files |
|---|---|
| A keeper whose end is inside "tomorrow" | `wb-keeper-flagged-{1440,390}-{dark,light}.png` |
| The same after its move | `wb-keeper-moved-{1440,390}-{dark,light}.png` |
| At 200% text | the same names with `-200` |
| The Export count after the move (one phrase left) | `wb-export-count-{1440,390}-{dark,light}[-200].png` |
| The Export count with both flags | `wb-export-count-two-{1440,390}-{dark,light}.png` |
| Reference: the same story on `489a936`, which says nothing | `main-489a936-keeper-1440-dark.png`, `main-489a936-export-1440-dark.png` |

At 1440 the shot is the cut column (or the Export card). Otherwise it is the window, with the first keeper in the
middle.

The 200% harness doubles only what is already drawn, and a move draws the cut again. So at 200% each state got its
own page, with its edits made first and the text doubled last.

## What I left, and why

- **The Cuts page.** It has no keeper edges (see 5 above).
- **The transcript's legend shift** at 1024 and below (above). It is already on main, it is not this warning, and
  removing it would mean reserving the legend's line in the transcript panel, a layout change outside this brief.
- **A mark on the clipped word in the transcript.** Not asked. The transcript already strikes a word that a keeper
  edge cuts as "not in your cut".
- **The command line** (`story_edit.py check`) doesn't count clipped words. The brief scopes the Workbench, and the
  recipe format is unchanged.
- **Two keepers that split one word.** Both edges are flagged and each move is refused, since it would overlap the
  other keeper. If they play one after the other the sound runs on, but the captions still drop that word. The person
  decides, for example by joining the two keepers.
- **Wording calls:**
  - "pause" is used for any gap between entries, even a short one, which the transcript doesn't draw (it draws pauses
    of 0.9 s and more); where entries touch, the label says the time and "after the word" instead;
  - a phrase is quoted by its first five words, since which word the edge is in can't be known.
- **`npm run build`.** Not run: it is not in the brief's list and nothing in `src/` changed. AGENTS.md lists it, so I
  am reporting it as skipped.

## The machine

- Everything ran under `nice -n 10`, one browser job of mine at a time. Chromium was `/opt/pw-browsers/chromium`; no
  `playwright install`.
- Ports:
  - 4312 was the cross-suite critic's Editor home (pid 14399, its own clone), so I left it alone.
  - My Editor home for shots, measurements and axe ran in-process on **127.0.0.1:4319**, checked free first.
  - The probes and the Playwright journeys used port 0, as the spec does.
  - 8770 was never used.
- I killed nothing. My servers and browsers closed with their scripts, and the fixture project
  (`S/w32/video-wave/idea1/fixture-project`) was removed by literal path.
- `origin/main` was exported with `git archive` to `S/w32/video-wave/idea1/main-tree` for the before measurements and
  the reference shot, then removed.

## Commands and results

From `/home/user/video-editor`, final state `976620a`:

| Command | Result |
|---|---|
| `PYTHONDONTWRITEBYTECODE=1 nice -n 10 npm run pipeline:test` | 164 tests, OK (`logs/final-pipeline-test.log`) |
| `nice -n 10 npm run home:test` | 83/83 (`logs/final-home-test.log`) |
| `nice -n 10 npm run editing:test` | 29/29 (`logs/final-editing-test.log`) |
| `nice -n 10 npm run skills:check` | bytes-verified, 33 files, revision c35749b (`logs/final-skills-check.log`) |
| `nice -n 10 npm run lint` | exit 0 (`logs/final-lint.log`) |
| `EDITOR_CHROMIUM_PATH=/opt/pw-browsers/chromium EDITOR_E2E_DIR=S/w32/video-wave/idea1/e2e/final nice -n 10 npm run home:e2e` | 210 passed, 1 failed in 4.5 min (`logs/final-home-e2e.log`) |

The one failure is the known local H.264 journey, `tests/workbench.spec.mjs:664` "local video metadata, transcript
seek, and source switching stay associated". Its H.264 clip's `readyState` stays 0 on this machine's Chromium (the
poll at line 712). The brief records it as failing locally only and passing in CI, and it touches no keeper edge. I
left it unchanged, as the brief says. The six new journeys and every other existing one pass.

Red and targeted runs used the same environment with `npx playwright test tests/workbench.spec.mjs -g "<name>"`.
Measurement tools, run from the repo with `nice -n 10 node S/w32/video-wave/idea1/tools/<tool>.mjs <label>`:
- `measure.mjs`
- `axe.mjs`
- `shots.mjs`
- `export-two.mjs`
- `focus-probe.mjs`
- `legend-probe.mjs`
- `main-shot.mjs` (with `REPO=` the main tree)
- `perf.mjs`


---

# Round 2: the verifier's fixes and "Listen across the cut"

- **Clone:** `S/w32/video-wave/idea1/repo`, cloned from `/home/user/video-editor` and checked out at
  `mission/video-idea-1-whole-words` (976620a). `/home/user/video-editor` was not used: another fixer has it on
  `mission/w31-round4-suite`.
- **node_modules:** symlinked from the main checkout and used read-only. Its lockfile is a superset of the branch's
  (it adds only the dev dependency `@axe-core/playwright` 4.13.0), and nothing writes to it.
- **New head:** HEAD_SHA
- **Pushed:** no. Commits are local to the clone.

## Commits on top of 976620a

| Commit | What |
|---|---|
| `c0fd4e4` | F1: keep the edited time still in the window when its flag appears |
| `502131b` | P1: keep a flag's move on one line in the 1440 cut column |
| `347aedb` | P2: say what the move does where words touch or another keeper is in the way |
| `555b989` | Slice: tell from a recording's sound whether it is still going at a keeper edge (`editing.mjs`) |
| `04a8f3f` | Slice: listen across each keeper edge, and say where the attached sound is still going (UI) |
| `4ab567a` | Slice: say how to listen across a cut in the workbench guide and the editing skill |

## F1: the edited field jumped (must fix)

- **Cause, as the verifier found:** the new flag pushed the keeper's "Keeper updated." line down, and `tell()` scrolled
  it into view.
- **Fix:** the keeper's status line (`keeper-N-status`) now sits right after its times row, above any flag, following
  the suite's rule for status lines. Its id, its words and the fields' `aria-describedby` are unchanged.
- **New journey:** "the edited time stays put in the window when its flag appears, at 1440 with three keepers and on a
  phone". It measures the field's top **in the window**, with three keepers, editing the lowest, at 60% of the
  window's height:
  - at 1440 and at 390;
  - committed with Enter and with Tab;
  - the move must be 0 px, and the Tab commit must still land on the move.
- **Red:** before the fix, "1440 Enter: expected 0, received -64" (`slice2/red/e2e-red-f1.log`).
- **Green:** 0 px in all four cases (`slice2/logs/e2e-f1.log`).
- **Also on the new head:** the edited time stays at 0 px when a flag and a sound hint appear, at 1440, 1024, 768 and
  390 in both themes (the listen bar journey).

## P1: the move wrapped at 1440

- **Before:** in the 288 px cut column the move needs 190 px on one line and had 189 (`slice2/tools/fit-probe.mjs`).
- **Fix, in CSS:**
  - a notice's button now starts under the icon, across the notice (`grid-column: 1 / -1`);
  - inside a keeper card, the notice keeps the card's own 12 px sides instead of 14. That 2 px deviation applies only
    inside keeper cards; the Export count and every other notice keep 14.
- **Result:** the move has 193 px, and it is 189×28 at 1440, as at 1024 and 768 (32 px tall on a phone).
- **Test:** the layout journey now also asks the move to keep to one line. Red without the CSS: "dark 1440: expected
  ≤ 28, received 47" (`slice2/red/e2e-red-p1.log`).

## P2: the guide's step 3

The guide now says:
- one press moves a start to before the word and an end to after it, with 120 ms of breathing room where the pause
  allows;
- where words touch, it goes to their shared edge;
- where the move would overlap another keeper, the flag says so instead.

These are the verifier's words, plus the touching case.

## The slice: Listen across the cut

**Source:** the owner's research.
- `analysis/AtjFk9f44HE.md`, 10:07 to 13:49: transcript timing alone sometimes cut a word's ending, so the creator added
  waveform checks.
- `implementation/AtjFk9f44HE-candidate-notes.md` §3: waveform flatness isn't enough with music, room noise or a held
  consonant; prefer review over a confident shortening.
- R3 in `implementation/project-applications.md`.

**Listen across:**
- **When it shows:** with a recording's local video attached, every keeper, flagged or not, gets **"Listen across the
  start"** and **"Listen across the end"**, under its notes. They don't appear without media.
- **What it plays:**

  | Edge | From | To |
  |---|---|---|
  | Start | 1.5 s before | 0.5 s after |
  | End | 0.5 s before | 1.5 s after |

  The span is clamped to the recording. It plays in one hidden `<audio id="cut-audition">` the page creates, separate
  from the viewer, then stops by itself.
- **Stopping:** pressed again, it stops there. A seek, an edit or the viewer's Listen here stops it too.
- **What it says:** "Playing 0:03 to 0:05, across the end." under the keeper and in the one live region.
- **It never changes the story.** The recipe is identical before and after in the journey.
- **Naming.** The brief calls it a "Listen across the cut" control on each edge. A card has two edges, so two buttons
  named "Listen across the cut" would be indistinguishable. Each names its edge instead, and both are described by
  their keeper ("01 · Desk camera").

**Audio check:**
- **How it reads the sound:** the attached file is decoded in the browser with
  `OfflineAudioContext(1, 1, 8000).decodeAudioData`, with no dependency. At 8 kHz an hour's take stays small; files over
  an hour or 512 MB are skipped.
- **The rule** (`editing.mjs`, pure functions, unit-tested on synthetic samples):
  - `soundFrames()` gives the loudness per 10 ms frame.
  - `soundAtEdges()` checks 60 ms on each side of an edge. Both sides must reach the clip's own speech level (the
    median of its sounding frames, less 6 dB) and stand well above its quiet floor (10th-percentile frame, plus 15 dB).
  - It answers null, and the page says nothing, where it can't tell: no quiet floor (music or noise from end to end),
    or under 200 ms of sound.
- **The hint:**
  - inside an edge's word flag: "The sound is still going at this cut. Listen before you keep it.", verbatim;
  - for an edge between words, on its own with its edge and time: "The sound is still going at the start, 0:01.2.
    Listen before you keep it.";
  - no move is ever offered from the sound.
- **Unreadable sound:** nothing is said. Pressing the listen control then says "This browser can’t play this
  recording’s sound."
- **No warning on its own:**
  - Hints ready within 450 ms of the attach are drawn with it.
  - Later ones wait for the person's next redraw, so a hint never appears without their action. A long take decoded
    slowly therefore shows its hints at the next edit or selection; the listen controls are there at once.
- **Never:**
  - nothing is uploaded: the journey sees no request other than GET;
  - no format, storage key, route or CSP changes;
  - no download waits on it;
  - the Export count still counts word cuts only.

## Tests and red/green (round 2)

**Unit, engine** (`scripts/editing.test.mjs`, 4 tests):
- **Covers:** frames and channel mixing; a tone across an edge against silence on either side; the speech level and
  quiet floor (room noise, a soft tail); and the cases it can't tell.
- **Red:** "engine.soundFrames is not a function" (`slice2/red/unit-sound-red.txt`).
- **Fixed before implementing:** two of my own expectations, found by hand-checking. An edge at 3990 ms sits 10 ms from
  the tone's end, so it shouldn't hint; the test now uses 3940. A low percentile let a soft tail pass as speech, so the
  rule uses the median less 6 dB.

**Unit, words** (`scripts/editor-home.test.mjs`, 2 tests):
- **Covers:** `listenSpan` (the span, its line, and clamping) and `soundHint`.
- **Red:** "lib.listenSpan is not a function" (`slice2/red/unit-listen-words-red.txt`).

**Browser** (`tests/workbench.spec.mjs`, 3 journeys, plus the F1 journey and the P1 pin above):
- **Fixture:** a WAV made at test time in a temp folder (8 kHz, a 440 Hz tone from 1 to 4 s, silence elsewhere) and
  removed after. No media is committed.
- **Journeys:**
  - **Hints and listening.**
    - no control without media;
    - a flag with its sound line, the hint alone with no move, and no line in the silence;
    - the end plays 3.0 to 5.0 s and the start 0 to 1.7 s, each stopping by itself;
    - a second press stops it, from the keyboard;
    - the recipe is byte-identical, there are no requests, and there is 0 unexpected layout shift.
  - **Unreadable sound.** No hint, and the "can’t play" line.
  - **The bar.** Both themes at 1440, 1024 and 768, plus 390 at 200% text: targets, contrast, nothing sideways, the
    field still in the window.
- **Red:** all three failed (no control) (`slice2/red/e2e-red-listen.log`).

## Measurements (round 2, head 4ab567a)

- **Flags** (`tools/measure.mjs`, `slice2/logs/measure-head.out`):
  - contrast 14.2:1 dark and 12.47:1 light; the move 15.24:1 and 13.9:1; Export 13.05:1 and 13.38:1;
  - the move is 189×28 at 1440, 1024 and 768, and 189×32 on a phone;
  - 0 px sideways, the field doesn't move, 0 unexpected shift, and Tab lands on the move.
- **axe:**
  - flags and the Export count: 0 serious or critical in 32 of 32 (`slice2/logs/axe-flags-head.out`);
  - listening states: 0 in 16 of 16, with 0 px sideways (`slice2/logs/axe-listen.out`). Those states are the listen
    row, a flag with its sound line, the hint alone and a listen playing, in both themes, four widths, 100% and 200%.
- **Shots:**
  - flags at the new head: `shots/v2-*.png` (24; the move on one line at 1440);
  - listening: `slice2/shots/listen-hints-*.png` and `listen-playing-*.png` (12; both themes, 1440 and 390, 200%).

## Machine (round 2)

- Everything ran under `nice -n 10`, one browser job at a time.
- My Editor home ran in-process on 127.0.0.1:4319, checked free; the Playwright journeys used port 0.
- 4312 and 8770 were not touched.
- The fixture project and temp WAVs were removed by literal path, and nothing of mine is left running.

## Commands and results (round 2, clone, head 4ab567a)

| Command | Result |
|---|---|
| `PYTHONDONTWRITEBYTECODE=1 nice -n 10 npm run pipeline:test` | OK (`slice2/logs/final-pipeline-test.log`) |
| `nice -n 10 npm run home:test` | 89/89 |
| `nice -n 10 npm run editing:test` | 33/33 |
| `nice -n 10 npm run skills:check` | bytes-verified, 33 files, c35749b |
| `nice -n 10 npm run lint` | exit 0 |
| `EDITOR_CHROMIUM_PATH=/opt/pw-browsers/chromium EDITOR_E2E_DIR=S/w32/video-wave/idea1/slice2/e2e/final nice -n 10 npm run home:e2e` | E2E_RESULT (`slice2/logs/final-home-e2e.log`) |

**Left, and why:**
- **The pre-existing shifts at 1024 and 768.** The verifier saw them on both trees from the transcript legend, and at
  390 with three recordings on base. They are outside this brief.
- **The playing state's width.** A listen control changes width while it says "Stop listening", in response to the
  press.
- **No Export count for sound hints.** The brief asked for word cuts only.
