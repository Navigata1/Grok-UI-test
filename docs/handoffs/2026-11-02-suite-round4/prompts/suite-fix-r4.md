# W31 round 4: the cross-suite fix pass (one fixer per app)

The round-4 cross-suite critic judged the four apps as one product. The suite doesn't pass yet:
- **SX-34** is a major, open in the Editor.
- Minors and polish items remain in every app.

You fix your app's list, with tests, on a new branch, and hand back. A suite re-check then judges all four apps together before anything merges.

`S` = `/tmp/claude-0/-home-user-Grok-UI-test/531fccf3-36c6-5bcf-b0cb-f8999ce81d2d/scratchpad`.

## Read first (binding)

1. `S/w32/round4-rules.md`: the never-list, how to work each item, the machine, and "Before you finish". All of it applies.
2. `S/w31/decisions.md`. Read "Round-4 cross-suite rulings" at the end, which covers:
   - the naming scheme (SX-34);
   - the pressed ring (SX-35);
   - hover on pointer move (SX-36);
   - the prose cap in characters (SX-41);
   - the Copy rule (SX-42);
   - the narrow-phone exception (SX-43);
   - Label in Name in every bar run.

   Those rulings override older lines where they differ.
3. `S/w32/suite/round4/findings.json`. Its `findings` array has one entry per SX id, each with:
   - `evidence`, `measurements` and `pins`;
   - a per-app `proposal`;
   - `reference` and `referenceWhy`.

   Its `pairs` and `work/r4/` hold the critic's probes and logs. Read every entry your list names.
4. `S/w31/suite/round0/suite-spec.md` (the suite spec) and `S/w31/ui-conventions.md`, for the shared shell.

## Your list, in order

Take each item in the order given. For each one:
1. reproduce it on the current build;
2. write a test that fails;
3. fix it at the root, in your app's design system;
4. prove it at the widths, text sizes and themes the item names.

If an item is wrong, already fixed or can't be reproduced, say so with the measurement.

### Video Editor

- **Repo and branch:** `/home/user/video-editor`, branch `mission/w31-round4-suite` from `origin/main` (`489a936`).
- **An open PR touches the same files.** PR #25, branch `mission/video-idea-1-whole-words`, touches `editor-home/workbench.mjs`, `workbench.css` (feature CSS only), `lib.mjs` and `editing.mjs`. Keep your changes out of those feature lines where you can, so the two merge cleanly.

1. **SX-34, the major. Do it first.**
   - Name the Booster row "Open from the Lab: Channel Booster (new tab)" in `editor-home/suite.mjs` (about line 272) and `review_page.py` (about line 187).
   - Name Home's "Open review" and the card's "Open the Lab" with " (new tab)".
   - Add a test that every Apps link's name starts with its visible words, on home, the Workbench and review.html.
   - Run axe's `label-content-name-mismatch` rule in the e2e, as RenderBrief's `tests/e2e/product.spec.ts` does. Where DOM text needs a space between a label and a count, such as the rail count or draft links, add it without changing the visible words.
2. **SX-35:** a 1 px inset ink ring on the pressed theme segment, in `index.html` (about :192), the `workbench.css` copy and `review_page.py` (about :340). Change the shared block in `index.html`, then run `python3 S/w32/editor/tools/sync.py`. Never hand-edit the copy in `workbench.css`.
3. **SX-36:** open hover cards on a pointer move over the trigger, in `suite.mjs` (about :201-205) and `review_page.py` (about :546).
   - Test three things: a scroll under a still pointer, a route change under a still pointer, and a slow approach at device scale 2 in steps under 1 px.
   - The Desk's exact comparison in `channel-booster/dashboard/template.html` is the model: the pointer moved when its position isn't exactly equal.
4. **SX-37:** at enlarged text, open the Apps card under Apps, as tall as the room, scrolling inside. Copy goes under its chip, not past the card. This is `place()` in `suite.mjs` (from about :171) and in `review_page.py` (about :538). The Lab's PR #30 placement is the reference.
5. **SX-40:** at 390 with enlarged text, keep the theme pair at the right end of its row. Shorten the folder chip's name, never the word "Folder".
6. **SX-42:** say each Copy in the page's one polite region, again on a repeat, and never over a showing warning.

### RenderBrief

- **Repo and branch:** `/home/user/renderbrief`, branch `mission/w31-round4-suite` from `origin/main` (`f0a6fd8`).
- **Its own rules apply too:** `CODING_STANDARDS.md` and `iron_canvas_output/gauntlet-brief.md`.

1. **SX-38:** no sideways scroll at 200% text on Projects, the Showcase and Settings at 390, or on Identity at 768. Add a test across every route at 390 and 768, at 200% text.
2. **SX-39:** from 761 to 1099 px, the icon rail grows with the text so labels stay inside their pills. The current item's outline must not cross a label (`shell.css`).
3. **SX-36:** open hover cards on a pointer move (`HintProvider.tsx` about :57-64). Use the same three tests as the Editor's item 3, with the exact comparison.
4. **SX-37:** place the Apps card under Apps at enlarged text (`place.ts`). Let the Booster command chip wrap instead of reading "channel-booster…".
5. **SX-34, under the ruling:**
   - the suite names in `AppsSwitcher.tsx` (about :16-18);
   - "(new tab)" in `SettingsPage.tsx` (about :151) and `App.tsx` (about :345);
   - " (new tab)" on the four provider documentation links.

   Rewrite each pin `findings.json` lists for SX-34 in the same commit, and name every one in the commit message.
6. **SX-41:** page prose from 72ch to 66ch (`shell.css` about :108, plus Studio's variant prose). Check that no notice or heading ends on a lone word as a result.
7. **SX-40:** at 1440 with enlarged text, keep the storage chip on row 1.
8. **SX-45:** after a rail page change, focus the page's `h1`, as the Lab and the Editor do.

### Production Lab

- **Repo and branch:** `/home/user/production-lab`, branch `mission/w31-round4-suite` from `origin/main` (`d1d20a0`).

1. **SX-35:** add `box-shadow: inset 0 0 0 1px var(--chrome-ink)` on the pressed theme segment (`styles.css` about :202). Check 3:1 or more in both themes.
2. **SX-34:** name "Bring in a plan" with " (new tab)". Add axe's `label-content-name-mismatch` to the bar run. Give the rail item's DOM text the space it needs, keeping the visible words.
3. **SX-42:** write each Copy's words to the page's one `role=status` region (`hovercards.ts` `done()`). Say it again on a repeat, and never over a showing warning.
4. **SX-41 (optional):** `min(72ch,45em)` to `min(66ch,45em)` (`styles.css` about :97), if it reads better in the Lab's face. Say what you chose and why.

### Channel Booster Desk

- **Repo and branch:** `/home/user/channel-booster`, branch `mission/w31-round4-suite`, from `origin/main` **after PR #40 merges**. The lead will say when.
- **Its rules:**
  - `template.html` is the source; `index.html` is rebuilt and committed.
  - Never set `BOOSTER_ALLOW_NONINTERACTIVE_COMMIT`, never run G9, and never read the launch key or cookie.
  - Gate files go outside the repo, as the closing passes did.

1. **SX-37:** place the Apps card under Apps at enlarged text (`template.html` `place()` from about :1381).
2. **SX-41:** prose at 64ch (`template.html` about :171, :330 and :333).
3. **SX-44:** the wordmark opens Today, as the other apps' wordmarks lead home.
4. **SX-45:** after a rail press, focus the stage's `h2` with `preventScroll`. This must keep V4-08's "opens at the top" and `10b829a`'s "the rail stays under the pointer".
5. **SX-42:** say each Copy in `#toast-live`, without a toast.
6. **SX-34:** name "Field guide" with " (new tab)". Add `label-content-name-mismatch` to the Desk's axe runs.
7. **Bundle the Desk's faces (owner ruling, 2026-11-29).** Inline IBM Plex Sans, IBM Plex Mono and Syne as `@font-face` with data URIs in `template.html`.
   - Use woff2, Latin subsets, and only the weights the Desk uses.
   - Take the font files from a trusted package or official release. Note the source and SHA-256 of each, and keep the SIL OFL 1.1 licence text alongside, for example in a `NOTICE` or `dashboard/fonts/LICENSE` entry.
   - Keep the family names, so no other rule changes.
   - Add a test that the Desk makes no font request and that `document.fonts` loads each face from data.
   - Measure the Desk's size before and after, and keep the added size reasonable.
8. **Shorter example hints (owner ruling).** At 390 and 200% text, use shorter example words in any hint still wider than its box, `#idea-text` among them.
   - The list is in `S/booster-p3/fix.md`, "long hints at 200% text".
   - Change only placeholder example text; keep labels, ids and values.
   - Add a check that every hint fits at 390 and 200% text.

## Before you finish

**Run your app's full CI-equivalent locally, one suite at a time.** `round4-rules.md` "Before you finish" lists each app's commands.
- For the Booster, run G1 and G8 with label `W32R5-local`, then move the files out of the repo.
- Send browser evidence outside the repo.

**Take before and after shots of each changed state** into `S/w32/suite-fix/<app>/selfcheck/`:
- at 1440, 1024, 768 and 390;
- at 100% and 200% text;
- in both themes where the app has two.

**Write `S/w32/suite-fix/<app>/fix.md`:**
- each item, with its status, commit, test (red then green) and evidence;
- every pin rewritten, by name;
- new problems you saw;
- the exact commands and their results.

**Commit locally only**, in the repo's style, ending every message with the two trailer lines. Never push.

**Return** a short structured summary with the branch head SHA.

## The machine

- Up to four agents may run browser jobs on this 4-CPU machine.
- Work under `nice -n 10`, one browser job at a time.
- Use only your app's ports, and check they're free first:
  - Lab launcher: 4310;
  - RenderBrief: 4311, or its e2e on 4173;
  - Editor home: 4312 and 8770;
  - the Desk: `file://`.

  If a port is taken, use a free one and say which.
- Kill only what you start, by PID. Delete only with literal paths or `"${VAR:?}"`.
- No model names in commits, code or notes.
