# Channel Booster Desk: re-verify at 875680f (W32, closing 4b)

Independent verifier. Head `875680f` on `mission/w31-round4`, four commits on `10b829a` (my previous sign-off,
`S/w32/booster/closing4-verify/verify.md`). The fixer's claims (`S/w32/booster/closing4b/fix.md`) were checked against
the code and the running page, not taken on trust. No repo changes; every browser job ran under `nice -n 10`, one at a
time; the launch key and cookie were never read, stored or logged; `BOOSTER_ALLOW_NONINTERACTIVE_COMMIT` was never set.

`W` below = `S/w32/booster/closing4b-verify`. Clone at the head: `W/head2-clone` (`875680f`); the before is
`S/w32/booster/closing4-verify/head-clone` (`10b829a`). Every browser script ran on both (`DESK=old|new`).

## Verdict

**Sign off `875680f`.** All four commits do what they claim, nothing they touch regressed, and G1 and G8 pass at the
head. One polish note (N-8 trade-off at 1024, below) with a one-line suggestion; it does not hold the merge. N-2 stays the
owner's call, as before.

## 1. N-1, hover cards on a slow approach (`0da912b`)

- Template: `moved` is now exact (`e.clientX !== at[0] || e.clientY !== at[1]`, with the non-finite guard). The test in
  `src/dashboard.test.ts` is mine byte for byte (`fixcheck/n1-test.ts.txt`).
- Live, device scale 2 (`scripts/hover2.mjs`, `logs/hover2-new.*`): approaches of 0.5, 0.8, 1 and 3 px all open the card.
  At `10b829a` 0.5 and 0.8 px stayed shut, and a 0.5 px nudge did not open.
- Still pointer, DSF 1 and DSF 2 with fractional positions: a real `pointerover` was sent in each case, and nothing opened
  after a scroll or after a route change (Enter on the rail); a nudge afterwards opened the card (`hc-35`).
- D1 unchanged: focus does not open Apps; Enter, Space, click and hover open; Escape closes and keeps focus; tooltips open
  on focus. Touch unchanged. 0 console errors.

## 2. The sticky family (`e142170`, WCAG 2.4.11)

`.settings-toc` and `#stage-package .grid2 > .card:last-child, #stage-retro .grid2 > .card:first-child` now use
`top: max(16px, var(--lost-pad, 0px))`. Scripts `sticky.mjs` with `sticky-compare.py` (`logs/sticky-compare.txt`) and
`package-stuck.mjs`.

| Where (storage blocked) | 10b829a | 875680f |
|---|---|---|
| Settings contents list, 1440 and 1024, dark and light | Account 0/5 points, ring under the stuck line; Appearance 4/5; Shift+Tab to Account scrolled the page -596 (1440) / -530 (1024) | list at 68 px; every link 5/5 with its ring clear; no focus scroll |
| Package review card, 1440 | stuck at 16-616; title "Packaging review" 0/5, under the line | stuck at 68-668; title 5/5, ring clear; Tab walk over 7 controls 5/5, ring clear, 0 scroll |
| Retro facts card | sticks only in a short window (1440x560): at 43 px, title ring under the line | at 68 px, clear |

- At 1024 the Package and Retro cards are static (single column), so there is nothing to obscure there.
- Storage working: Package's card still sticks at 16 px on both heads (`--lost-pad` unset), identical geometry.
- Nothing-should-change states (storage working; 768 and 390; root 200% and CDP 32 px text): geometry identical in
  26 of 26. 0 errors.
- Note on `sticky-compare.txt`: its "package walk 0 pr-title 0/5" rows are an artifact of that script (it focused with
  `preventScroll` at a 60% scroll that missed the stuck range) and appear identically on both heads.
  `package-stuck.mjs` replaces that check, finding the stuck range by scan and Tabbing in from the preceding control.

## 3. N-8, anchored toast stays over its control's card (`875680f`)

`toast2.mjs` (`logs/toast2-{old,new}.*`), Review's toast after a valid read:

- 1440: inside the card (1080-1319, 21 px inside the card's edge, right edge on the button). 1024: 740-979, inside.
  0 px² over the funnel, the diagnosis and the header. It never moves during its life. On screen, no sideways scroll.
- Old: 49 px (1440) / 8 px (1024) past the card's right edge.
- Bonus: "Profile saved." (`#pf-save`) was 7 px past its card at 1440, 1024 and 768 at `10b829a`; now inside. The Idea
  bank toast is unchanged.

**The 1024 trade-off.** The toast covers an 8 px strip of the empty "Browse + suggested %" field (`#rv-browse`),
497 of 6,680 px² (old: 265 px²), and because `.toast` has `pointer-events: auto` a press on that strip lands on the
toast for its life (about 2.6 s). Judgment: **passes the bar, polish only.** The field is empty and optional at that
moment, 93% of it stays pressable, the user has just finished the form, and it clears itself. Suggested fix (not
required): `.toast { pointer-events: none }`. The toast is `aria-hidden` and has nothing to press, so this costs nothing
and also removes the pre-existing block below.

**768 and 390 (pre-existing, unchanged by this commit).** The toast covers a 36 px strip of "Lever learned"
(`#rv-lever`): 8,543 / 8,472 of 17,680 px², also press-blocking. Severity: **minor/polish**. The same field, the same
transient window; the same `pointer-events: none` fixes it.

## 4. Tests and rules

- Step-15 pin: the only removed test line; `top: 16px` became `top: max(16px, var(--lost-pad, 0px))`, exactly the rule
  `e142170` changed (one selector list for Package and Retro, plus `.settings-toc`).
- N-9: `expect(template).not.toContain("toast('Read recorded and diagnosed.'")`, the bare negative check requested.
- New tests: N-1 (mine), 2.4.11 and N-8. Tests 304 to 307 in `dashboard.test.ts`; `expect(` 2,623 to 2,639. No skip,
  `only` or `todo` markers; nothing weakened.
- Never-list against `git diff 10b829a 875680f`: no `BOOSTER_ALLOW`, storage, route, CSP or URL lines. Counts identical:
  `data-human-gate` 7, `await gate(` 17, `refusalHtml(` 6, `withApproval(` 13, `role="alert"` 6, `say(` 70, `toast(` 12.
- `index.html` equals a fresh render: md5 `ae039cafbbc9c362ab51895ca53844dd`, 1,220,984 bytes
  (`logs/render-check-875680f.out`).
- Commit messages: `e142170` names the pin; `d0223b9` says "restores".

## 5. Hard measures (stages the diff reaches)

`measure.mjs` (the capture harness's `pageMeasure` and axe), `capture-measure/metrics.json`,
`logs/measure-new-rollup.txt`: Settings, Package, Retro, Review and the Idea bank x 1440/1024/768/390 x dark/light x
storage working/blocked x top/scrolled, plus Account-focused and Review-toast states. **176 measured, 0 failures**;
axe 0 violations in 176 runs; contrast 0 failures (minimum 5.56:1 dark, 5.10:1 light); 0 targets under 24 px (or 32 at
390); 0 console errors; 0 off-site requests; 0 cut selects; no sideways scroll.

Sweep (`sweep.mjs`, `STAGES=today,ideas,package,review,retro,settings`): 288 states, 0 sideways, 0 overlaps, 0 missing
data-loss lines, 0 errors.

## 6. Gates (label `W32R4-verify2`, never G9)

| Gate | Exit | Result | Evidence |
|---|---|---|---|
| G1 | 0 | 156 files; 3,437 passed, 12 skipped (3,449), the same 12 in `src/timeline/scripts.test.ts`; `dashboard.test.ts` 307, `desk-server.test.ts` 44; `index.html` unchanged; git clean; lead evidence identical before/after; 0 `W32R4-verify2` files left | `W/gates/G1-20261102T123542Z/` |
| G8 | 0 | **P2-G2 210/210** (211 `PASS` lines with the total, 0 `FAIL`); t5-sheet PASS; u30 to u37 PASS; u-clean 0 console errors, 0 off-site; 13 min 5 s (12:38:54 to 12:51:59Z); lead evidence identical before and after (manifests equal); git clean at `875680f`; 0 `W32R4-verify2` files left; what it wrote to `desk/` kept in `gate-wrote-desk/` | `W/gates/G8-20261102T123853Z/` |
