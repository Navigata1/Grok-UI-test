You are building one feature in the Video Editor: **"Never clip a word."** It comes from the owner's two workflow videos.

Build it to the suite's production bar, with tests, on a new branch, and hand back.

`S` = `/tmp/claude-0/-home-user-Grok-UI-test/531fccf3-36c6-5bcf-b0cb-f8999ce81d2d/scratchpad`.

## Where the idea comes from

`S/w32/videos/analysis.md` is a frames-first analysis of the two videos. Read its "Ideas for the suite" table, idea 1.

- In video 1, the creator's on-screen editing rules include never cutting into a word (frames `V1 12:46` and `V1 12:56`). The frames are in `S/w32/videos/AtjFk9f44HE/sb-frames/`.
- The transcripts are still pending from the owner. The idea rests on the on-screen rule, not on what was said.

## What the Editor already has

Read these:
- `docs/WORKBENCH.md`;
- `editor-home/workbench.mjs`, `workbench.html` and `workbench.css`;
- `editor-home/editing.mjs`, `lib.mjs` and `edit-lib.mjs`;
- `production_transcript.py`;
- `tests/workbench.spec.mjs` and `scripts/workbench-api.test.mjs`.

In brief:
- **Recordings and keepers.** The Story Workbench holds recordings, each with its transcript, and explicit keepers: `startMs` and `endMs` in one recording. It supports:
  - Remotion millisecond word arrays;
  - Whisper words;
  - Whisper segments, which are phrase-level.
- **A word in the cut.** A word counts only when it lies wholly inside one of its keepers (`workbench.mjs` near line 511, "the rule editing.mjs uses for captions"). A word that straddles a keeper's edge is dropped from captions and from handoff speech text, as `docs/WORKBENCH.md` says.
- **Breathing room.** `production_transcript.py propose` already leaves 120 ms of breathing room (`handle_ms=120`) around speech.

## The feature

**1. Flag clipped words.** Flag every keeper edge, start or end, that falls inside a transcript entry instead of in a gap between entries.
- An edge exactly on an entry's boundary is fine. So is an edge in a gap.
- Use the transcript entries the Workbench already has. With phrase-level segments, say "inside the phrase" and quote a short run of its words, because the word itself can't be known.

**2. Name the words.** Name what the edge cuts, at the keeper, in the suite's notice look with a caution tone. Example: "This end cuts into “tomorrow”." Pick wording in the Editor's own plain voice. Check `S/w31/ui-conventions.md` and the existing Workbench lines.

**3. Offer one press that moves the edge into the nearest gap that keeps the whole word.**
- A start moves to before the word, and an end to after it.
- Leave the same 120 ms of breathing room where the gap allows. If the gap is narrower than 240 ms, use its middle.
- Name the target time the way the Workbench writes times, for example "Move to the pause at 0:12.4".
- **The person decides.** Nothing moves by itself, and the warning never blocks anything.
- If the Workbench has undo or "Keeper updated." feedback, the move behaves like any keeper edit.
- If the move would overlap another keeper of the same recording, or leave the recording's bounds, don't offer it. Say why in one short line instead.

**4. Show the count where the person decides.** Put a count where the person reviews the story before export, for example "2 cuts land inside a word". If the Export step lists warnings or readiness, add it there in the same look.
- **Never gate export on it.** Existing gates, refusals and data-loss lines are unchanged.

**5. Optional: the Cuts page.** If it already lists keeper edges with transcript knowledge, show the same flag there. Otherwise leave it and say why. The Workbench is the main place.

**6. Update the docs.** Update `docs/WORKBENCH.md` step 3 in one or two plain sentences. If the bundled editing skill (`skills/idc-video-edit/SKILL.md`) lists cut rules, add the rule there too, and run `npm run skills:check`.

## Never

These are the suite's rules. `S/w32/round4-rules.md` has the full list, and it applies.
- **Formats:** no change to the recipe format, `recipe.json` or `sources.json` shape, storage keys, routes, ids, CSPs or `data-human-gate` attributes.
- **Outside access:** no new runtime dependency, CDN or remote resource. Nothing touches a real account, YouTube or Resolve.
- **Gates and warnings:** never remove or hide an action, gate, check, refusal, confirm or data-loss warning. Human approvals stay human.
- **Tests:** never skip or weaken a test. A pin may be rewritten only where your change moves exactly what it pins, and the commit names it.
- **Shared code:** the shared CSS blocks (`/* ==== shared: … */`) live in `editor-home/index.html`, the source of truth. `python3 S/w32/editor/tools/sync.py` copies them into `workbench.css` and regenerates `refused.html`. If you change a shared block, change it in `index.html` and run the tool. Never hand-edit the copy in `workbench.css`. Feature CSS that isn't shared goes in `workbench.css` as usual.
- **Copy:** the Apps switcher text stays verbatim.
- **Model names:** none in commits, code or notes.

## Quality bar

- Both themes, at 1440, 1024, 768 and 390, and at 200% text.
- axe: 0 serious or critical.
- No sideways scroll at 390.
- Contrast passes.
- Targets of 24 px or more.
- Focus is visible and lands sensibly after the move. The result is announced in the Workbench's existing status or live region, not a new one.
- No layout shift when a warning appears.

## Tests

**Pure detection, with unit tests** (`node --test` or the Python suite, wherever the logic lives). Cover:
- word arrays, Whisper words and Whisper segments;
- edges on a boundary, in a gap, and inside an entry;
- the first and last word;
- touching entries with no gap;
- gaps narrower than 240 ms;
- several recordings;
- a move that would overlap another keeper.

**The UI** (`tests/workbench.spec.mjs`). Prove that:
- the flag shows and names the words;
- the press moves the edge and the flag clears;
- focus and the announcement behave;
- the count matches;
- the Export path is unchanged.

**Red first:** see each new test fail before the feature exists.

## Branch and git

- In `/home/user/video-editor`, create `mission/video-idea-1-whole-words` from `origin/main` (`489a936`). Fetch first.
- Commit locally in the repo's style (plain imperative sentence case), ending each message with:
  ```
  Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
  Claude-Session: https://claude.ai/code/session_01JVnpiUTqZPKEEwBs9azRKX
  ```
- Never push, open a PR, rebase, amend or force. The lead pushes.

## The machine

Two other agents are running browser jobs on this 4-CPU machine:
- a Booster fixer, whose gate G8 is sensitive to load;
- the cross-suite critic.

So:
- Work under `nice -n 10`, one browser job at a time.
- Keep e2e runs targeted while you iterate. Run the full suite once at the end.
- Use only the Editor's ports, 4312 and 8770. Check they're free first. The cross-suite critic may be serving Editor home on 4312; if so, run your own on a free port and say which.
- Chromium is `/opt/pw-browsers/chromium` (`EDITOR_CHROMIUM_PATH`). Never run `playwright install`.
- Kill only what you start, by PID. Delete only with literal paths or `"${VAR:?}"`.

## Before you finish

1. **Run the checks:** `npm run pipeline:test`, `npm run home:test`, `npm run editing:test`, `npm run skills:check`, `npm run lint`, then `npm run home:e2e` once.
   - One H.264 journey, `tests/workbench.spec.mjs:664`, fails locally only. Report it; don't change it.
   - Send browser evidence outside the repo (`EDITOR_E2E_DIR` or Playwright `--output` under `S/w32/video-wave/idea1/`).
2. **Take before and after shots** of the Workbench into `S/w32/video-wave/idea1/shots/`:
   - a keeper whose edge is inside a word, and the same after the move;
   - both themes, at 1440 and 390, and at 200% text.
3. **Write `S/w32/video-wave/idea1/notes.md`:**
   - what you built, with each commit;
   - the tests and their red/green evidence;
   - the measurements;
   - what you left and why;
   - the exact commands and their results.
4. **Return** a short summary with the branch head SHA.
