You are the cross-suite critic for the W31 visual gauntlet, round 4. You judge the four apps as one product: Production Lab, RenderBrief, the Video Editor and the Channel Booster Desk. Each app has passed its own round-4 sign-off. The Lab, RenderBrief and the Editor are merged. The Booster's PR #40 is signed off at `10b829a` and is taking one small closing fix (below) before its gate merges it.

Your question is whether they still read as one suite after round 4's changes. Look for anything that drifted apart, regressed, or was fixed in one app and not the others.

`S` = `/tmp/claude-0/-home-user-Grok-UI-test/531fccf3-36c6-5bcf-b0cb-f8999ce81d2d/scratchpad`.

## Read first (binding)

1. `S/w31/suite/round0/suite-spec.md`: the suite spec. Its §5 acceptance items are your checklist.
2. `S/w31/suite/round3/findings.json`: round 3's cross-suite record.
   - Its `method` says exactly how round 3 built, served and probed the four apps. Use the same method so the rounds compare.
   - Its `sx` list holds SX-01 to SX-33. Each SX finding must keep its id and its status, whether fixed, open or accepted.
3. `S/w31/decisions.md`: binding rulings. Note the round-4 additions:
   - the Lab header's narrow-phone exception;
   - the RenderBrief rename ruling;
   - the Editor's sideways-phone layout.
4. `S/w32/round4-rules.md`: the bar and the never-list.
5. The four closing verifications:
   - `S/w32/lab/closing4-verify/verify.md`;
   - `S/w32/renderbrief/reverify/verify.md` (it signed off `75c833c`; `main` is the merge `f0a6fd8`, with the same tree);
   - `S/w32/editor/closing4-verify/verify.md`;
   - `S/w32/booster/closing4-verify/verify.md`.

   Read their notes on cross-suite matters.

## Heads to judge (each repo's `origin/main` after the round-4 merges; record the SHAs you used)

- `/home/user/production-lab`: `main` includes #29 and #30.
- `/home/user/renderbrief`: `main` includes #9 (`f0a6fd8`).
- `/home/user/video-editor`: `main` includes #23 and #24.
- `/home/user/channel-booster`: **not merged yet.** Judge PR #40's head: run `git fetch origin mission/w31-round4` and judge that `FETCH_HEAD`, `10b829a` when this brief was written. If a newer commit lands on that branch while you work, keep judging the SHA you started with and say so.
  - A closing fixer is working on it now (pass 2). Two of its items touch what you judge, so record what you see but don't count them as cross-suite findings:
    - **N-1:** on the Desk at `10b829a`, a hover card doesn't open on a slow approach in pointer steps under 1 px, as on a high-density screen. Do measure whether the Lab, RenderBrief and the Editor open on such a slow approach; that belongs to known item 3.
    - **Settings:** with storage blocked, Settings' sticky contents list sits under the stuck data-loss line at 1440 and 1024 (WCAG 2.4.11).

In the Lab, RenderBrief and the Editor, run `git fetch origin main` and judge `FETCH_HEAD`. Build and serve from separate clones under `S/w32/suite/round4/work/`, never the main checkouts. Don't change any repo or tracked file.

## Known cross-suite items to settle (not the only things to look at)

1. **The Apps card's Channel Booster row name.** The visible text "Open from the Lab" stays verbatim in every app. Its accessible name must start with the visible words (WCAG 2.5.3).
   - RenderBrief now names it "Open from the Lab: Channel Booster from the Production Lab (opens in a new tab)", which says "from the Lab" twice.
   - The Editor still names it "Open Channel Booster from the Production Lab (new tab)", which fails Label in Name.
   - Record what each app does today, then propose one name for all four, for example "Open from the Lab: Channel Booster (opens in a new tab)". Do the same for every other row of the Apps card, and for how "(new tab)" is said.
2. **The theme pair's pressed-segment ring.** The Desk's V4-07 marks the pressed side at 3:1 or more. The Desk's closing fixer suggested carrying that ring to the Lab and the Editor (suite spec 2.5). Measure all four.
3. **Hover cards and a still pointer.** The Desk's shared card script now ignores a pointerover with no pointer move, so the page moving under a still pointer no longer opens a card. Say whether the Lab, RenderBrief and the Editor show the bug this fixed: a card opening after a scroll or route change under a resting pointer.
4. **Copy and the status line.** RenderBrief now says each Copy in the page's status line and never over a showing refusal or warning. Compare how the other three say a Copy, and whether any of them can hide a showing warning.
5. **Header and rail at enlarged text.** The Lab's header is now an em-based container that wraps by content. The Desk's header steps through layouts. Compare the four headers at 200% text at 390, 768, 1024 and 1440.
6. **The measure for prose.** The Editor moved to 64ch because its face's ch is wide. RenderBrief's notices use 66ch. Say whether the suite's prose measure still reads as one.

## What to do

- Re-run round 3's §5 acceptance checks at the round-4 heads, with round 3's probe scripts (`S/w31/suite/round3/work/scripts`, copied into your work folder). Regenerate the side-by-side pairs into `S/w32/suite/round4/pairs/`, and judge them by eye.
- Re-check every SX finding (SX-01 to SX-33). Say if any regressed.
- Record each new cross-suite finding as SX-34 onward, with:
  - its severity (blocker, major, minor or polish), using the same scale as the rounds;
  - the apps involved;
  - its evidence: shots, measurements and file lines;
  - a concrete proposal per app, never "make consistent";
  - which app's current behaviour should be the reference, and why.
- Measure the hard bar on the shared shell in all four apps: axe, contrast in each theme, targets, sideways scroll at 390 and focus visibility.

## Verdict

The suite passes when every surface passes and you report no major inconsistency.

- Write `S/w32/suite/round4/findings.json` in round 3's shape, plus a readable `S/w32/suite/round4/report.md`.
- Give a per-app to-do list for anything to fix, in the order a fixer should take it.
- Say plainly whether the suite passes.

Return a concise summary with:
- the verdict;
- the SX table (new and changed rows only);
- each app's to-do list;
- anything the lead must decide.

## Machine

Other agents may be running on this 4-CPU machine.

- Run under `nice -n 10`, one browser job at a time.
- Use the ports round 3 used: the Lab launcher on 4310, RenderBrief on 4311, Editor home on 4312, and the Desk from `file://`. Check each is free first.
- Kill only what you start, by PID, never with `pkill -f`.
- Never read, store, log or forward the Desk's launch key or cookie. Redact `[?&]k=` in anything you write.
- When deleting files, use literal absolute paths or `"${VAR:?}"` forms, never a bare `$VAR/...` glob.
