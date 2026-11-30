# Channel Booster Desk: W31 round 4, the closing fix, pass 2 (closing4b)

- **Repo:** `/home/user/channel-booster`, branch `mission/w31-round4` (PR #40), from the closing verifier's sign-off head `10b829a`. Local commits only: nothing pushed, rebased, amended or forced; no PR opened.
- **Head:** `875680f` (`875680fe7858ce58e884abdcf967411bd623b805`), four commits on `10b829a` (`logs/final-head.txt`).
- **Paths:** `S` is `/tmp/claude-0/-home-user-Grok-UI-test/531fccf3-36c6-5bcf-b0cb-f8999ce81d2d/scratchpad`. Everything below is under `S/w32/booster/closing4b/`: probes in `probe/`, results in `logs/`, before and after shots in `selfcheck/before/` and `selfcheck/after/`, gate runs in `gates/`, commit messages in `commits/`, the N-9 mutation clone in `mutate/`.
- **Desks probed:** `desk/before.html` is `10b829a`'s `index.html` (md5 `2321c86fb1861d546cb060a5bce06ed7`, the verifier's). Each "after" is a copy of the rebuilt `index.html` at that step: `after-n1.html` (`0e1bac00…`), `after-toc.html` (`e32bbf74…`), `after-n8.html` (`ae039caf…`), and `after.html` (the head). Every probe ran from `file://`, in throwaway Chromium contexts that refuse every http(s)/ws request, under `nice -n 10`, one browser job at a time. The probe library is the closing verifier's `lib.mjs` (its fixtures are the capture's own), re-pointed at these copies.

## Commits (on `10b829a`, in order)

| Commit | Item | What |
|---|---|---|
| `0da912b` | 1, N-1 (must fix) | fix(desk): a slow hover on a high-density screen opens its card again. Template line, rebuilt `index.html`, the verifier's red/green test. |
| `e142170` | 2, Settings' contents list (WCAG 2.4.11) | fix(desk): a part of a page that sticks sits under the stuck data-loss line, never beneath it. Template, rebuilt `index.html`, a new test that fails before the fix, one pin rewritten (named in the commit). |
| `d0223b9` | 3, N-9 (test only) | test(desk): restore the check that Review's confirmation is never a toast of its own. The commit says it restores a dropped check, not a new pin. |
| `875680f` | 5, N-8 (optional, taken) | fix(desk): an anchored toast stays over its control's card. Template, rebuilt `index.html`, a new test that fails before the fix. |
| — | 4, N-2 (optional) | not done: see below. |

Each commit is `type(scope): sentence` and ends with the two trailer lines the brief gives. Those mandated lines aside, no commit, code or note names a model. Each one that changes the template carries the rebuilt `index.html`, which `dashboard.test.ts` holds equal to a fresh render ("dashboard build > index.html is the current template with the current engine bundle and fonts inlined").

## Items

Status words: **fixed**, **not done** (with why). "Before" is `desk/before.html` (`10b829a`); "after" the build named.

### 1. N-1, slow hovers on a high-density screen (must fix) · fixed · `0da912b`

- **Cause** (the verifier's §6): `moved()` at `template.html:1423` counted a pointer as moved only on a step of 1 CSS px or more, so a slow approach on a screen that reports fractional positions (steps under 1 px) never opened a hover card.
- **Change:** exactly the verifier's line, `const moved = (e) => !at || !Number.isFinite(e.clientX) || e.clientX !== at[0] || e.clientY !== at[1]`, and a two-line comment above it. Everything else on the line is kept, and so is the still-pointer protection: a pointerover at the position the pointer already had still leaves the card waiting.
- **Test:** the verifier's red/green test from `closing4-verify/fixcheck/n1-test.ts.txt`, inserted byte for byte (`logs/n1-test-as-inserted.txt` diffs clean against it) right after "W32 closing > V4-08, as the capture harness met it": "W32 closing > N-1: a slow hover on a high-density screen (pointer steps under 1px) opens the card; only a pointer that has not moved at all is still".
  - **Red at `10b829a`**, before any fix: `expected [ true, 'false' ] to deeply equal [ false, 'true' ]`, 1 failed (`logs/n1-red-at-10b829a.log`).
  - **Green with the fix:** the N-1 test and the V4-08 harness test, 2 passed (`logs/n1-green-with-fix.log`); all of `dashboard.test.ts`, 305 of 305 with `index.html` rebuilt (`logs/n1-dashboard-full.log`).
- **In the browser** (`probe/hover.mjs`, the verifier's, `logs/hover-before.json` against `logs/hover-after-n1.json`). At deviceScaleFactor 2 on Review's "About the numbers" ⓘ:

  | Approach | Before | After |
  |---|---|---|
  | 0.5 px steps | shut | **open** |
  | 0.8 px steps | shut | **open** |
  | 1 px steps | open | open |
  | 3 px steps | open | open |

  - The page scrolled 180 px under a still pointer opens nothing, before and after; a 2 px move then opens `hc-35`.
  - D1 is identical before and after: Tab onto Apps leaves its group card shut; Enter, Space, click and a hover with a move open it; Escape closes it with the focus on the trigger; the Baseline chip's tooltip card opens on focus.
  - Touch is identical: a tap opens and pins, a second tap or a tap outside closes.
  - 0 console errors, 0 page errors, 0 off-site requests.
- **Also checked:** the V4-08 harness unit test passes (above). Journey u37-rail-still passes in G8 (below). Self-check shots: `hover_slow-{1440,1024}-{dark,light}.png` on the head's build, density 2, after a 0.5 px approach: shut in all four before (`logs/selfcheck-n1-before.out`), open in all four after (`logs/selfcheck-n1-after.out`). The after card is visible in `selfcheck/after/hover_slow-1440-dark.png`.

### 2. Settings' contents list under the stuck data-loss line (minor, WCAG 2.4.11, from round 3's `b4e7661`) · fixed, with its family · `e142170`

- **Reproduced** (`probe/toc.mjs`, `logs/toc-before.out`, `.json`): Settings, storage blocked, scrolled to Data and to the end, at 1440 and 1024, dark and light. Each contents link was reached by the keyboard (Account by Shift+Tab from Appearance, the rest by Tab), and 5 points inside its pill were tested.
  - The stuck line sits at 8–56 px, with its 8 px ring to 64 px.
  - The list sits at 16 px. **Account: 0 of 5 points visible**, its focus ring 40 px under the line. **Appearance:** its ring is 18 px under the line.
  - Shift+Tab onto Account **scrolled the page 624 px** (558 px at 1024) and Appearance 60 px, without bringing either out from under the line.
  - With storage working, every link is clear.
- **What `--lost-pad` measures** (the ResizeObserver near `template.html:7150`): the shown line's height, rounded up, plus 20 px while a line shows, and `0px` otherwise; html's `scroll-padding-top` already uses it. The line sticks at `top: 8px` with an 8 px ring (`box-shadow: 0 0 0 8px var(--bg)`), so its painted box ends at 8 + h + 8. The suite's focus ring is 2 px at a 2 px offset. A part that sticks at `--lost-pad` therefore starts with its focus ring at the line's painted edge and never under it: 8 + 8 + 2 + 2 = 20. Where no line shows, `max()` keeps the 16 px.
- **The family:** I looked for every rule with `position: sticky` (11 of them).
  - The rail and the AI panel are columns 28 px beside `main`, past the line's ring. A hover card's fade sits inside its card. The line is the line itself. None of these sits under a page's line.
  - The parts of a page that stick are **Settings' contents list** and **Package's review card / Retro's facts card** (one rule, `top: 16px` since round 3).
  - `probe/family.mjs` (`logs/family-before.out`): at 1440 with storage blocked, Package's stuck review card had its **title under the line** (card 16–616 px, line painted to 64). No control sat under it there.
  - Retro's lived page scrolls only 36 px, so its card never sticks. At 1024, 768 and 390 both cards stack (static).
  - So the better rule is the same top for every part of a page that sticks, not a patch for the list alone.
- **Change:** `.settings-toc` and `#stage-package .grid2 > .card:last-child, #stage-retro .grid2 > .card:first-child` take `top: max(16px, var(--lost-pad, 0px))`, with a comment saying what `--lost-pad` measures. Nothing else moves; the static fallbacks (`@container (max-width: 51.43em)`, `@media (max-width: 760px)`, `@container (max-width: 54.29em)`) are unchanged.
- **Proved** (`logs/toc-after-toc.out`, `.json`; `logs/toc-compare.txt`):

  | State | Before | After |
  |---|---|---|
  | 1440 and 1024, storage blocked, dark and light, at Data and at the end | Account 0/5 points, rings over the line [40, 18, 0, 0, 0, 0, 0] px, focus scrolls [−624 (−558), −60, 0, …] | list at 68 px, **every link 5/5**, rings over the line **all 0** (Account's ring 64–104, the line painted to 64), **no focus scrolls the page** |
  | 1440 and 1024, storage working, dark and light | list at 16 px, every link 5/5 | **identical boxes** (16 px) |
  | 768 and 390 (list static), storage blocked and working, dark and light | — | **identical boxes** at the top, at Data and at the end (only the computed `top` string of a static element differs, which places nothing) |

  - Every focus has `:focus-visible`. 0 sideways scroll, 0 console errors, 0 page errors and 0 off-site requests in every state.
  - **Neighbours at 200% text** (root 200% and browser text 32px, 1440 and 1024, storage blocked and working; `logs/toc-200-compare.txt`): the list is static there (main is under 51.43em), and the line takes its short stuck form. Geometry is identical before and after in all 8 states, every link 5/5, with no ring over the line.
- **The family, proved** (`logs/family-after-toc.out`; `logs/family-compare.txt`, 32 states: Package and Retro × 4 widths × 2 themes × 2 storages):
  - **Changed:** Package at 1440, storage blocked, dark and light. The stuck review card went from 16–616 px (title under the line) to 68–668 px (title clear).
  - **Identical geometry:** the other 30 states. One exception in a detail: where Tab onto "Where" scrolls the page so the card sticks again, the control lands 52 px lower, 5/5 visible either way.
  - Self-check shots `package_stuck_blocked-1440-{dark,light}.png`: on the head's build (`logs/package-stuck-{before,after}.out`), the stuck review card was at 16–616 px with its title "Packaging review" at 35–53 px, wholly under the line (8–56, ring to 64). It is now at 68–668 px, its title at 87–105 px. Looked at: before, the card's top edge and title are missing and its "Title" field reads as its first line; after, the card shows whole under the line.
- **Test** (fails before the fix, `logs/toc-red-before-fix.log`; passes after, `logs/toc-green-with-fix.log`): "W32 closing > WCAG 2.4.11: a part of a page that sticks as the page scrolls (Settings' contents, Package's review, Retro's facts) sticks under the page's stuck data-loss line, never beneath it, and keeps its 16px where no line shows". It checks four things:
  - It reads the line's top and ring, the focus ring and `--lost-pad`'s 20 px from the template and checks that they sum within the 20.
  - It pins the two rules' new top.
  - It parses every sticky rule in the style. With the rail, the AI panel, a hover card's fade and the line itself set aside, every remaining part of a page must take that top, and the two known rules must be among them, so the check is never vacuous.
  - It holds the static fallbacks, so a phone's stuck rail, which `--lost-pad` leaves out, never enters.
- **Pin rewritten** (named in `e142170`): "W31 surfaces > step 15 (V-18): Package and Retro keep their shorter card beside the long one, sticky; Thumbnail stacks; Today leads with Needs you". The cards' `top: 16px` became `top: max(16px, var(--lost-pad, 0px))`, exactly what the fix moved; every other line of that test is unchanged. No journey reads either top: t6-package and u8-settings check `position: sticky` and the list's place, not its offset.
- `dashboard.test.ts` 306 of 306 (`logs/toc-dashboard-full.log`).
- Self-check shots: `settings_toc_blocked-{1440,1024,768,390}-{dark,light}.png` and `settings_toc-{…}` (storage working), Account focused at Data, before and after. Looked at: before, at 1440 dark, Account is gone under the line and the focus has jumped the page to Channel profile; after, Account's ring shows whole under the line and the page stays at Data.

### 3. N-9, a dropped negative check (test only) · fixed · `d0223b9`

- **Change:** beside the V4-30 pin in "W31 closing > V3-01: every confirmation of a write goes through saved()…", one line with its comment: `expect(template).not.toContain("toast('Read recorded and diagnosed.'")`. The commit says it restores the check `319c643` dropped and is not a new pin.
- **It restores what was lost** (in a scratch clone at `10b829a`, `mutate/repo`; never the main checkout):
  - With a bare `toast('Read recorded and diagnosed.')` added beside the `saved()` call, `10b829a`'s test **passes** (`logs/n9-mutant-old-test.log`): the gap the verifier found.
  - With the restored line, it **fails** on that mutant (`logs/n9-mutant-restored-test.log`).
  - It passes on the real template (`logs/n9-restored-test-at-10b829a.log`).
- `dashboard.test.ts` 306 of 306 with it (`logs/n9-dashboard-full.log`).

### 4. N-2, "Make your own play" twice (optional) · not done

Neither option is a small, safe fix:
- **Dropping the fold's own summary row while the maker card shows** hides an action. The summary is the fold's only toggle. Without it, the open maker could not be folded again, and a keyboard user would come to the editor's fields with no control naming the fold. The never-list forbids hiding an action, so I left this alone.
- **Titling the card by what it does** moves the repeat rather than removing it. The suggested title, "Fork a play to start", is already the card's own first sentence. It is also the first line of the fold's intro, right under the card (`#pe-intro`: "Fork a play to start. Gate and person steps stay locked."). A title that names the card's job without repeating either one means rewriting the card's words and its pin (`PLAY_MAKE` in "W32 closing > polish: the Retro line, a checklist card's capital, … the plays grid, the panel's fades").
- So it is a wording and layout call for the owner. Nothing was changed; `#pe-more`, its summary and every id are as at `10b829a`.

### 5. N-8, Review's toast past its card (optional) · fixed · `875680f`

- **Reproduced** (`probe/review-toast.mjs`, after the verifier's `reviewToast`; `logs/review-toast-before.out`, `.json`). On the lived store, a valid read recorded with Record and diagnose:
  - **1440:** the toast (1150–1389), aligned to the button's left edge, ran **49 px past its card's right edge** (1340).
  - **1024:** the window's bound left it **8 px past** (769–1008 against 1000).
  - **768 and 390:** the button sits at the card's left, so the toast has room.
- **Change** in `placeToast()`: where the toast at its control's left edge would run past the control's card's right edge, it ends at the control's right edge instead, if the card has the room. Otherwise it keeps the left edge, as before. That is three lines: the card's box, the test, and `left`.
  - A toast with room in its card, a control in no card and the foot are unchanged.
  - The window's 16 px bound, the CSS clamp, the avoid and header checks and the data-loss line check all run as before, on the new left.
  - It moves only a toast that would have run past its card, which is exactly what N-8 names.
- **Proved** (`logs/review-toast-after-n8.out`, `.json`; `logs/review-toast-compare.txt`), dark and light:

  | Width | Before | After |
  |---|---|---|
  | 1440 | 1150–1389, 49 px past the card | **1080–1319, 21 px inside, right edge at the button's** |
  | 1024 | 769–1008, 8 px past | **740–979, 21 px inside, right edge at the button's** |
  | 768 | 281–520, room in the card | the same |
  | 390 | 33–272, room in the card | the same |

  - Over the funnel, the diagnosis and the header: 0 px² at every width, before and after.
  - On screen and no sideways scroll at every width; 0 console errors, 0 page errors, 0 off-site requests.
- **Test** (fails before the fix, `logs/n8-red-before-fix.log`: left `min(1150px, …)` for `min(1079px, …)`; passes after, `logs/n8-green-with-fix.log`): "W32 closing > N-8: an anchored toast stays over its control's card: where at the control's left edge it would run past the card's right edge, it ends at the control's right edge". It runs `placeToast` against boxes:
  - Review's button at its card's right edge, over it (funnel and diagnosis avoided) and under it.
  - A toast with room in its card.
  - A phone's narrow card.
  - A control in no card.
  - The existing "W32 closing > V4-04, V4-03, V4-30" boxes (a control in no card) keep their expected places; no pin changed.
- No journey checks a toast's left edge; u31 checks Review's toast against the funnel, the diagnosis and the screen, which still hold.
- **What it covers** (`logs/review-toast-cover-{before,after}.out`): at 1440 no control, before and after. At 1024, the bottom 8 px edge of the empty "Browse + suggested %" field: 265 px² before, 497 px² after. At 768 and 390, unchanged. See "Problems seen".
- `dashboard.test.ts` 307 of 307 (`logs/n8-dashboard-full.log`).
- Self-check shots: `review_toast-{1440,1024,768,390}-{dark,light}.png`. Looked at, 1440 dark: before, the toast hangs past the card's edge onto the margin; after, it ends with the button, inside the card, clear of the input row above.

## The rebuild

`npm run build` from `channel-booster/` after every template change (`tsx scripts/build.ts`, which writes the ignored `dist/`, then `node dashboard/build.mjs`, which writes `dashboard/index.html`). Logs: `logs/n1-build.log`, `logs/toc-build.log`, `logs/n8-build.log`. Each template commit carries its rebuilt `index.html`.

At the head, `index.html` is md5 `ae039cafbbc9c362ab51895ca53844dd`, 1192 KB. `dashboard.test.ts`'s "dashboard build > index.html is the current template with the current engine bundle and fonts inlined" passes, and G1's own build rewrote it byte-identical (below).

## Tests

- **`dashboard.test.ts` at the head: 307 of 307** (`logs/head-dashboard-full.log`). That is 304 at `10b829a` plus three new tests: N-1, WCAG 2.4.11 and N-8. `expect(` went from 2,623 to 2,639.
- **`desk-server.test.ts`: 44 of 44** (`logs/head-desk-server.log`). Nothing it covers changed; run for completeness.
- **No test skipped, removed or weakened.** No `.skip`, `.only`, `.todo`, `skipIf`, `runIf`, `xit` or `xdescribe` was added. The one removed test line is the step-15 pin, replaced in the same hunk with the new top and named in `e142170`. N-9 adds a check back.
- **Red first:**
  - N-1, red at `10b829a`.
  - Item 2's test, red before its fix.
  - N-8's test, red before its fix.
  - N-9's restored line, red on a mutant that `10b829a`'s test let through.

## The never-list, against `git diff 10b829a HEAD`

The diff touches three files: `dashboard/template.html`, `dashboard/index.html` and `src/dashboard.test.ts` (119 insertions, 13 deletions).

| Check | Result |
|---|---|
| `data-human-gate` | 7 → **7** |
| `await gate(` / `refusalHtml(` / `withApproval(` | 17 / 6 / 13 → **17 / 6 / 13** |
| `role="alert"` | 6 → **6** |
| `id="` in the template | 384 → **384**; no id added, removed or renamed; `#pe-more` and its summary untouched |
| `say(` / `toast(` | 70 / 12 → **70 / 12** |
| storage keys, formats, routes, CSP, headers, host checks | no `booster:`, `localStorage`, `sessionStorage`, `indexedDB`, `/api/` or header line in the diff |
| actions, gates, refusals, confirms, data-loss warnings | nothing removed or hidden. The data-loss line is unchanged; only parts that stuck beneath it now stick under it. |
| `BOOSTER_ALLOW_NONINTERACTIVE_COMMIT` | never set, and not set in this shell (checked with `printenv`, which prints nothing). The gates, vitest and the builds ran under `env -u BOOSTER_ALLOW_NONINTERACTIVE_COMMIT`. The probes run the Desk from `file://` and touch no engine. The repo's own `vitest.config.ts` sets it inside its test workers by design, as the verifier noted. |
| new dependency, CDN, remote resource | none; 0 off-site requests in every probe |
| launch key, cookie | never read, stored or logged; G9 never run (`gates/gate.sh` refuses 9) |
| model names | none in code or notes; the commits carry only the two mandated trailer lines |

## Gates at the head, label `W32R4-fix2`, one at a time

Each gate ran through `gates/gate.sh <n>`. It wraps exactly the brief's command, `env -u BOOSTER_ALLOW_NONINTERACTIVE_COMMIT nice -n 10 bash S/w31/booster/gates/run-gates.sh W32R4-fix2 <n>`, and does this around it, as the first closing pass did:
- **Before the gate:** it writes a manifest of the lead's ignored evidence folders, in the first pass's form (md5s for `desk/` and `local/`; names and sizes only for `desk-server/`, which is never read). It records `git status`, HEAD and `index.html`'s md5, then renames the three folders aside into `gates/G<n>-<stamp>/aside/` (the same filesystem, so a rename and no read).
- **Right after the gate:** it moves `ops/mission/evidence/G<n>-W32R4-fix2-2026-11-02.txt` into `gates/` (stamped), and anything the gate wrote into those folders into `gates/G<n>-<stamp>/gate-wrote-<folder>/`.
- **Then:** it renames the lead's folders back and writes the manifest again.
- It deletes nothing, and refuses `9`.

| Gate | Command | Exit | Counts | Transcript |
|---|---|---|---|---|
| G1 | `npm run verify` (tsc, vitest, build) | **0** | 156 files; **3,437 passed, 12 skipped** (3,449). That is the verifier's 3,434 plus this pass's three new tests; the 12 skipped are the same 12 in `src/timeline/scripts.test.ts`. `dashboard.test.ts` 307, `desk-server.test.ts` 44; tsc clean. The build rewrote `index.html` byte-identical (`ae039caf…` before and after). 11:35:42 → 11:38:37Z | `gates/G1-W32R4-fix2-2026-11-02-20261102T113542Z.txt`; `gates/G1-20261102T113542Z/` (run log, manifests, status, md5s) |
| G8 | `node channel-booster/scripts/desk-runtime.mjs` | **0** | **P2-G2 210/210** (211 PASS lines with the total, 0 FAIL). **t5-sheet PASS**: no stall, so no rerun was needed. u30 to u37 PASS, **u37-rail-still** among them. u8-settings (the sticky list beside the cards at 1024 and 1440) and u31-toast (Review's toast clear of the funnel and the diagnosis at 1440 and 390) PASS. u-clean: 0 console errors, 0 off-site requests. 11:38:54 → 11:51:28Z (12 min 34 s) | `gates/G8-W32R4-fix2-2026-11-02-20261102T113854Z.txt`; `gates/G8-20261102T113854Z/` (run log, manifests, status, md5s; what G8 wrote to `desk/` is in `gate-wrote-desk/`) |

Before G1, the lead's folders matched the first closing pass's final manifest (`closing4/gates/manifest-final.txt`) line for line. After each gate, the wrapper recorded:
- `gates/G1-20261102T113542Z/run.log`: moved G1-W32R4-fix2-2026-11-02.txt -> gates/G1-W32R4-fix2-2026-11-02-20261102T113542Z.txt; lead evidence folders: identical before and after (30 files); git status: unchanged (0 lines); index.html: unchanged (ae039cafbbc9c362ab51895ca53844dd); G*-W32* files in the repo's evidence folder: 0.
- `gates/G8-20261102T113854Z/run.log`: moved G8-W32R4-fix2-2026-11-02.txt -> gates/G8-W32R4-fix2-2026-11-02-20261102T113854Z.txt; lead evidence folders: identical before and after (30 files); git status: unchanged (0 lines); index.html: unchanged (ae039cafbbc9c362ab51895ca53844dd); G*-W32* files in the repo's evidence folder: 0.

## Self-check shots, before and after

All in `selfcheck/before/` (on `desk/before.html`, `10b829a`) and `selfcheck/after/` (on the build named), as `<surface>-<width>-<theme>.png`:
- **N-1:** `hover_slow-{1440,1024}-{dark,light}` on the head's build (`desk/after.html`), at deviceScaleFactor 2 after a 0.5 px approach to Review's "About the numbers" ⓘ. These are the desktop-pointer widths; 768 and 390 are touch, where a tap opens the card before and after (`hover.mjs`).
  - Before: shut in all four (`logs/selfcheck-n1-before.out`).
  - After: open in all four (`logs/selfcheck-n1-after.out`).
- **Item 2:**
  - `settings_toc_blocked-{1440,1024,768,390}-{dark,light}` and `settings_toc-{…}` (storage working), Account focused at Data, on `after-toc.html`.
  - `package_stuck_blocked-1440-{dark,light}`: Package where its review card sticks, on the head's build. Before: the card's top edge and title are gone under the line. After: they show whole under it.
  - `package_sticky[_blocked]-{1440,1024}-{dark,light}` and `retro_sticky[_blocked]-…`, two thirds down each page (no longer stuck there), identical before and after.
- **N-8:** `review_toast-{1440,1024,768,390}-{dark,light}` on `after-n8.html`.

Every shot named here was looked at for 1440 dark, and the measured numbers above stand for the rest.

## Problems seen, not fixed

- **N-2** stays open as the owner's call (above).
- **What Review's toast covers, measured** (`probe/review-toast-cover.mjs`; `logs/review-toast-cover-{before,after}.out`). The toast has no `pointer-events: none`, so for its life, about 2.6 s, it takes a press on whatever it covers.
  - **1440:** it covers no control, before or after.
  - **1024:** it covers only the bottom 8 px edge of the empty "Browse + suggested %" field (`#rv-browse`). That is 265 px² before and **497 px² after N-8**, about 7% of the field, because right-aligned it runs further along that edge. The field's text line stays clear. A small cost of N-8, and the trade the verifier's rule implies.
  - **768 and 390 (pre-existing, unchanged by N-8):** placed over Record and diagnose since V4-30 (`319c643`), the toast covers 36 px of the "Lever learned" field's height (`#rv-lever`): 8,543 of 17,680 px² at 768, 8,472 of 12,960 px² at 390.
  - Polish for the owner, not fixed here: a toast that can't sit under its control could sit beside it, or let presses through to the page.
- **A measuring note for later probes, not a Desk defect.** The verifier's `toc.mjs` tests a focused link's corners 4 px in. On a 32 px pill the corners are outside the link's own shape, so a link with nothing over it reads 1 or 2 of 5. My probes test 5 points inside the pill instead. The verifier's 0 of 5 for Account was right: it was wholly covered.
- Nothing new found in the neighbours of these changes:
  - 0 sideways scroll, 0 console errors, 0 page errors and 0 off-site requests in every probe state (16 contents-list states, 32 family states, 8 Review-toast states, the hover and self-check runs).
  - No layout change where storage works, or where the list and cards don't stick.
  - D1 and touch behave as before.

## Every command, and what it gave

All under `nice -n 10`. The vitest runs, the builds and the gates also ran under `env -u BOOSTER_ALLOW_NONINTERACTIVE_COMMIT`, in `/home/user/channel-booster/channel-booster`. The probes ran in `probe/` (`DESK=<name>` picks `desk/<name>.html`, `SHOTS=before|after` the self-check folder). One browser job at a time.

| Command | Result |
|---|---|
| `cp channel-booster/dashboard/index.html desk/before.html` at `10b829a` | md5 `2321c86f…`, the verifier's |
| insert `closing4-verify/fixcheck/n1-test.ts.txt` after the V4-08 harness test; `npx vitest run --no-cache src/dashboard.test.ts -t "N-1"` | **1 failed** at `10b829a` (`logs/n1-red-at-10b829a.log`) |
| template line 1423 replaced; `npm run build`; `npx vitest run --no-cache src/dashboard.test.ts -t "N-1\|V4-08, as the capture harness met it"`; the whole file | 2 passed; **305/305** (`logs/n1-*.log`) |
| `DESK=before node hover.mjs`; `DESK=after-n1 node hover.mjs` | 0.5/0.8 px approaches shut → open; still pointer, D1 and touch identical (`logs/hover-*.json`) |
| `git commit` (item 1) | `0da912b` |
| `DESK=before SHOTS=before node toc.mjs` | Account 0/5, rings 40/18 px over the line, focus scroll −624 (1440, 1024 blocked) (`logs/toc-before.out`) |
| `DESK=before SHOTS=scratch WIDTHS=1440,1024 THEMES=dark STORAGES=blocked node family.mjs` | the family: Package's stuck review card's title under the line at 1440 (`logs/family-before-quick.out`; its 4 scratch shots deleted by their folder's literal path) |
| new test, `npx vitest run --no-cache src/dashboard.test.ts -t "WCAG 2.4.11"` | **1 failed** before the fix (`logs/toc-red-before-fix.log`) |
| the two rules' top; the step-15 pin; `npm run build`; `-t "WCAG 2.4.11\|step 15 \(V-18\)"`; the whole file | 2 passed; **306/306** (`logs/toc-*.log`) |
| `DESK=after-toc SHOTS=after node toc.mjs`; `python3 -I` compare | fixed at 1440/1024 blocked; identical where it should be (`logs/toc-compare.txt`) |
| `DESK=before\|after-toc node family.mjs` (32 states each); `python3 -I probe/family-compare.py` | Package 1440 blocked fixed; 30 states identical (`logs/family-compare.txt`) |
| `git commit` (item 2) | `e142170` |
| scratch clone `git clone --no-hardlinks /home/user/channel-booster mutate/repo` at `10b829a`, `node_modules` linked; a bare toast added; `-t "V3-01: every confirmation…"` with `10b829a`'s test, then with the restored line, then on the real template | passes (the gap); **fails**; passes (`logs/n9-*.log`) |
| the restored line in the repo; the whole file | **306/306** (`logs/n9-dashboard-full.log`) |
| `git commit` (item 3) | `d0223b9` |
| `DESK=before SHOTS=before node review-toast.mjs` | 49 px past the card at 1440, 8 px at 1024 (`logs/review-toast-before.out`) |
| new test `-t "N-8: an anchored toast"` | **1 failed** before the fix (`logs/n8-red-before-fix.log`) |
| `placeToast()` change; `npm run build`; the N-8 and toast tests; the whole file | 4 passed; **307/307** (`logs/n8-*.log`) |
| `DESK=after-n8 SHOTS=after node review-toast.mjs`; `python3 -I probe/review-toast-compare.py` | 21 px inside the card at 1440 and 1024; 768 and 390 unchanged (`logs/review-toast-compare.txt`) |
| `git commit` (N-8) | `875680f` |
| at the head: `npx vitest run --no-cache src/dashboard.test.ts`; `… src/desk-server.test.ts` | **307/307**; **44/44** |
| `DESK=before\|after SHOTS=… node selfcheck-n1.mjs`; `node package-stuck.mjs` | the N-1 and Package self-check shots (above) |
| `DESK=before\|after TEXT=root\|cdp WIDTHS=1440,1024 THEMES=dark node toc.mjs` (root 200% and browser text 32px, the verifier's two methods), storage blocked and working | the list is static there (main under 51.43em), before and after; **identical geometry** in all 8 states, every link 5/5, no ring over the line (`logs/toc-200-compare.txt`) |
| `bash gates/gate.sh 1` (wraps `env -u BOOSTER_ALLOW_NONINTERACTIVE_COMMIT nice -n 10 bash S/w31/booster/gates/run-gates.sh W32R4-fix2 1`), run in the background, watched to its end | **exit 0**: 3,437 passed, 12 skipped; G file moved out; lead folders identical; tree clean |
| `bash gates/gate.sh 8` (the same with `8`), run in the background with `gates/watch-g8.sh` watching for FAIL lines and for a stall (no output for 8 minutes) | **exit 0**: 210/210, t5-sheet and u37 PASS, no stall; G file moved out; lead folders identical; tree clean |
| `bash gates/gate.sh 9`, before G1 (a dry check of the guard) | refused before touching anything (exit 2); G9 was never run |
| `DESK=before\|after node review-toast-cover.mjs` | what Review's toast covers in its card ("Problems seen", above) |

**Clean-up:**
- Every browser I started closed with its script; nothing of mine is left running.
- No file in the repository was changed outside the four commits, and `git status` is clean.
- The scratch clone `mutate/repo` is mine and can be deleted by its literal path.
- My G1 left 4 `/tmp/booster-connect-*` folders, created 11:35:56 to 11:36:18Z by the connect tests. I removed each by its literal path. The other 108 such folders predate my runs and are not mine; I left them.
- The lead's evidence folders end as they began: identical to the first pass's `closing4/gates/manifest-final.txt`. There is no `G*-W32*` file in `ops/mission/evidence/`.
- No launch key or cookie was read, stored or logged. G9 was not run.
