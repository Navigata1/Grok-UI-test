# Channel Booster Desk: closing verify of the round-4 closing pass (W31 round 4, `10b829a`)

Independent closing verifier. I did not write any of this code. Every claim below comes from my own runs, from `file://`
with the desk-runtime fixtures, on separate clones, unless it says otherwise.

- **Repo and head:** `/home/user/channel-booster`, branch `mission/w31-round4`, at `10b829a` (`10b829ab4c4f…`), six commits
  on `bfa6b2b`: `296e61c`, `e9c546a`, `319c643`, `0df98b2`, `4a9de59`, `10b829a`. `git status` clean before and after every
  run (main checkout untouched; gates checked, see "Gates").
- **Paths:** `S` = `/tmp/claude-0/-home-user-Grok-UI-test/531fccf3-36c6-5bcf-b0cb-f8999ce81d2d/scratchpad`; `CV/` =
  `S/w32/booster/closing4-verify/`. Scripts in `CV/scripts/`, results in `CV/logs/`, shots in `CV/shots/`, the capture in
  `CV/capture/`, the extra states in `CV/capture-extra/`, gate runs in `CV/gates/`.
- **Clones (never a worktree, never the main checkout):** `CV/base-clone` at `bfa6b2b` (its `index.html` md5
  `99b485fd206df8cd010ca553b0024a3d`, the round-4 Desk) and `CV/head-clone` at `10b829a` (md5
  `2321c86fb1861d546cb060a5bce06ed7`, identical to the main checkout's). `node_modules` are symlinks into the main checkout,
  read only. Probes take `DESK=base|head`; one probe also ran on `CV/patched/index.html`, a scratch copy of the head's
  Desk with one line changed, to prove a proposed fix (never committed anywhere).
- **Method:** the round-4 verifier's `lib.mjs` (its fixtures are the capture's own: lived store, `BLOCKED_INIT`,
  `fakeSample`), re-pointed at the clones; throwaway Chromium contexts at `/opt/pw-browsers/chromium` that refuse every
  http(s)/ws request; every run under `nice -n 10`, one browser suite or gate at a time; each browser killed by its own
  close. No launch key or cookie was read, stored or logged (no run touched the Desk server).

## Verdict

**The Desk signs off at `10b829a`.** 22 of 22 surfaces meet the production bar (round 4: 20 of 22).

- **Review passes.** V4-02's major is closed: every impossible read I typed (impressions −5, CTR 150, CTR −2 on 12,000,
  views 1.5, two fields at once, shares over 100, a non-number) is refused in the Review card with `role=alert`, each bad
  field `aria-invalid` and described by the line, the first focused; `booster:ledger`, `booster:decisions` and
  `#rv-decision` byte-identical; no toast, no gate, at 1440 and 390. Average viewed 250 and 30 s kept 180 record; a valid
  read writes exactly what base writes. Critic B's states re-grade 6 → 8.5; B's Review 8.65 → 8.96.
- **Toast passes.** V4-03, V4-04, V4-05 and V4-30 hold live; B's three 7.5s and its 8 re-grade to 9; B's Toast 8.46 → 8.88.
- **V4-01 is repaired:** the raw-text check is back, catches all four leak shapes the narrowed check missed, passes the
  38.9 flake, has its pinned line, and the two narrower checks stay.
- **Hard measures clean** in my own capture (1063 shots, 587 measured, 0 failures: axe 0, no sideways scroll, contrast 0
  failures with minimum 5.18:1 dark and 4.80:1 light, 0 small targets, 0 cut selects, 0 console errors, 0 off-site, load
  CLS 0), in the 28 Acceptance states, and in a 624-state sweep (four widths, two 200% methods, both themes, storage
  working and blocked).
- **Gates:** G1 exit 0 (3,434 passed, 12 skipped, the same 12 as round 4); G8 exit 0, **210/210** (t5-sheet, all of
  group t and u30–u37 among them). t5's stall in the fixer's first G8 is not a Desk defect (§9).
- **Rules:** template counts unchanged (7 / 17 / 6 / 13 / 6); `BOOSTER_ALLOW_NONINTERACTIVE_COMMIT` untouched; no
  storage key, format, route or existing id changed; nothing removed or hidden; `index.html` equals a fresh render; no
  test skipped, removed or weakened; each of the ten rewritten pins moves exactly what its fix moved (one nit, §10).

**What the lead should know before merging** (none blocks sign-off under the bar):
1. **N-1, a new minor regression from `10b829a`:** a hover card no longer opens when the pointer reaches its trigger
   slowly on a high-density screen (fractional pointer positions under 1 px a step); base opens it. Click, keyboard and a
   faster move still open it, and D1 otherwise holds. The one-line fix compares the pointer position exactly, at
   `template.html:1423`. It is proved in the browser and by a new unit test that fails at `10b829a` and passes with it
   (305 of 305 in `dashboard.test.ts`). It keeps the still-pointer protection the commit added (§6). I recommend taking it
   before the merge and re-running G1 and G8. My sign-off binds `10b829a` only.
2. A pre-existing minor found while sweeping (base identical, from round 3): with storage blocked, Settings scrolled at
   1440/1024, the stuck data-loss line covers the contents list's "Account" link and its keyboard focus (WCAG 2.4.11).
3. New polish (N-2 to N-9, §12) and the four items not done (V4-12, V4-15, V4-22, V4-26) for the owner's backlog; the
   reason given for leaving V4-26 does not hold as written (§5).

## Surfaces against the bar

The bar: both critics average 8.5 or more with no dimension under 7; no blocker or major open; axe 0 serious or critical;
nothing scrolls sideways at 390; contrast passes in both themes. Averages are each critic's round-4 scores
(`round4/critic-a.json`, `critic-b.json`) with **only** the dimensions a now-fixed finding held down re-graded on my
evidence (`CV/scripts/regrade.py`, `CV/logs/regrade.out`; the list follows the table). Hard measures are my own capture
of `10b829a` (587 measured) plus the 28 extra states. "min" is the lowest dimension.

| Surface | Critic A, R4 → now (min) | Critic B, R4 → now (min) | Open blocker/major | axe s/c | Sideways at 390 | Contrast min dark / light | Result |
|---|---|---|---|---|---|---|---|
| Shell (header, rail, footer) | 8.88 → 8.96 (8.5) | not scored on its own¹ | none | 0 | no | pass (all captures) | pass¹ |
| Today | 9.00 (9) | 8.81 → 8.88 (8) | none | 0 | no | 6.69 / 5.21 | pass |
| Outliers | 9.00 (9) | 8.81 → 8.92 (8.5) | none | 0 | no | 6.61 / 5.07 | pass |
| Idea bank | 9.00 (9) | 8.88 (8) | none | 0 | no | 6.69 / 5.21 | pass |
| Package | 8.96 → 9.00 (9) | 8.88 (8) | none | 0 | no | 5.76 / 5.10 | pass |
| Thumbnail | 9.00 (9) | 8.88 → 8.96 (8.5) | none | 0 | no | 5.74 / 5.40 | pass |
| Script | 9.00 (9) | 9.00 (9) | none | 0 | no | 6.04 / 4.80 | pass |
| Plan | 9.00 (9) | 9.00 (9) | none | 0 | no | 6.69 / 5.21 | pass |
| Publish | 9.00 (9) | 8.96 (8.5) | none | 0 | no | 6.61 / 5.07 | pass |
| **Review** | 9.00 (9) | **8.65 (6) → 8.96 (8.5)** | **none** (V4-02 closed) | 0 | no | 5.56 / 5.21 | **pass** |
| Videos | 8.96 (8.5) | 9.00 (9) | none | 0 | no | 5.18 / 5.04 | pass |
| Retro | 8.96 (8.5) | 8.96 → 9.00 (9) | none | 0 | no | 7.21 / 5.64 | pass |
| Plays | 8.92 → 9.00 (9) | 8.85 → 8.96 (8.5) | none | 0 | no | 6.61 / 5.07 | pass |
| Settings | 8.96 → 9.00 (9) | 8.77 → 8.85 (8.5) | none | 0 | no | 6.69 / 5.21 | pass |
| AI panel | 8.73 → 8.92 (8.5) | 8.77 (8) | none | 0 | no | 6.52 / 5.07 | pass |
| Gate dialog | 9.00 (9) | 8.96 (8.5) | none | 0 | no | 6.55 / 6.58 | pass |
| Apps switcher | 9.00 (9) | 8.88 (8) | none | 0 | no | 6.11 / 5.21 | pass |
| Hover cards | 9.00 (9) | 8.96 → 9.00 (9) | none (N-1 is minor) | 0 | no | 5.76 / 5.07 | pass |
| **Toast and status feedback** | 9.00 (9) | **8.46 (7.5) → 8.88 (8.5)** | none | 0 | no | 6.69 / 5.21 | **pass** |
| Storage blocked (state) | 8.88 → 8.96 (8.5) | 9.00 (9) | none | 0 | no | 6.69 / 5.21 (extra states 7.21 / 5.64) | pass |
| Focus (state sweep) | 8.96 → 9.00 (9) | 9.08 (9) | none | 0 | no | 6.55 / 5.21 | pass |
| Hover (state sweep) | 9.00 (9) | 8.88 → 8.92 (8) | none | 0 | no | 0 failures (clip shots) | pass |

¹ As in rounds 3 and 4, critic B did not score the Shell on its own; it passes on critic A, on B's Focus and Hover
sweeps (which cover every header and rail control) and on every hard measure, as the round-4 verifier passed it.

**Result: 22 of 22 surfaces meet the bar** (round 4: 20 of 22). Every average above is the 13 dimensions' mean.

**The re-grades** (each only where a finding now fixed held the dimension down; evidence in the sections named):

| Critic, surface / dimension | R4 → now | Finding fixed | Evidence |
|---|---|---|---|
| B, Review / states | 6 → **8.5** | B4-01 = V4-02 | §2: every impossible read refused in the card, nothing written; 8.5, not 9, for N-5 (the read on file's result stays unlabelled under a refusal) |
| B, Review / accessibility | 8 → 9 | B4-01 ("no error, no aria-invalid") | §2: each bad field `aria-invalid`, described by the `role=alert` line, the first focused |
| B, Review / motionFeedback | 8.5 → 9 | B4-25 = V4-30 | §3: 0 px² over the funnel and diagnosis (base 5,973 / 7,799) |
| B, Toast / componentConsistency | 7.5 → 9 | B4-09 = V4-05 | §3 |
| B, Toast / responsiveTouch | 7.5 → 9 | B4-02 = V4-03 | §3 |
| B, Toast / accessibility | 7.5 → 9 | B4-08 = V4-04 | §3 |
| B, Toast / hierarchyFocus | 8 → 9 | B4-09 ("reads as a second action") | §3 |
| B, Today / accessibility | 8 → 9 | B4-07 = V4-07 | §4 |
| B, Outliers / colourContrast; accessibility | 8 → 9; 8.5 → 9 | B4-03 = V4-23; B4-14 = V4-25 | §4 |
| B, Thumbnail / layoutGrid | 8 → 9 | B4-12 = V4-24 | §4 |
| B, Plays / layoutGrid; polish | 8 → 9; 8.5 → 9 | B4-13 = V4-17; B4-19 = V4-18 | §4 (N-2, N-3 are new polish a fresh critic may weigh) |
| B, Settings / states | 7.5 → 8.5 | B4-10 = V4-06 (B4-15, rejected, also cited, so not to 9) | §4 |
| B, Retro / hierarchyFocus | 8.5 → 9 | B4-21 = V4-28 | §4 |
| B, Hover cards / polish | 8.5 → 9 | B4-23 (capital part) = V4-29 | §4 |
| B, Hover sweep / colourContrast | 8.5 → 9 | B4-20 (light hover) = V4-27 | §4 |
| A, Shell / hierarchy | 8 → 9 | A4-01 = V4-08 | §4, residue N-4 |
| A, Package / hierarchy | 8.5 → 9 | A4-12 = V4-19 | §4 |
| A, Plays / layout; polish | 8.5 → 9; 8.5 → 9 | A4-10 = V4-17; A4-11 = V4-18 | §4 |
| A, Settings / polish | 8.5 → 9 | A4-13 = V4-20 | §4 |
| A, AI panel / states; colour; accessibility; polish | 8 → 9; 8.5 → 9; 8.5 → 9; 8.5 → 9 | A4-03, A4-07, A4-09 = V4-10, V4-14, V4-16; A4-06 = V4-13; A4-04 = V4-11; A4-09 foot = V4-16 | §4 (typography and hierarchy stay 8.5: V4-12, V4-15 not done) |
| A, Storage blocked / responsive | 8 → 9 | A4-02 = V4-09 | §4 (polish stays 8.5: P5's two Export buttons remain, as accepted) |
| A, Focus / accessibility | 8.5 → 9 | A4-04 = V4-11 | §4 |

Kept as scored: every dimension resting on a rejected claim (R4-1 to R4-11), on an item not done (V4-12, V4-15, V4-22,
V4-26) or on nothing a fix touched. Only Review and Toast change a result, and both would pass on the fixed dimensions
alone.

## 1. V4-01: the restored raw-text check (`296e61c`) — holds

`CV/scripts/l01-verify.mjs` extracts the export test's assertion lines from `git show <rev>:channel-booster/src/desk-server.test.ts`
at `69f7029` (before `479ecb7`), `bfa6b2b` (narrowed) and `10b829a` (head) and runs them as committed (only the TypeScript
annotation `: unknown[]` dropped) against synthetic export texts (`CV/logs/l01-verify.out`):

| Bundle text holds | `69f7029` | `bfa6b2b` | `10b829a` |
|---|---|---|---|
| nothing withheld, `exportedAt …:38.917Z` (the flake) | catches (the flake) | passes | **passes** |
| nothing withheld, `exportedAt …:38.214330Z` (6-digit fraction holding "21433") | catches (the flake) | passes | **passes** |
| nothing withheld, a neutral `exportedAt` | passes | passes | **passes** |
| `"views": 21433` | catches | catches | **catches** |
| `"avpPct": "38.9"` | catches | catches | **catches** |
| `"note": "21433 views"` | catches | **passes (missed)** | **catches** |
| `"summary": "avg viewed 38.9%"` | catches | **passes (missed)** | **catches** |
| `"v": "21433"` | catches | **passes (missed)** | **catches** |
| a key `"21433"` | catches | **passes (missed)** | **catches** |
| `"note": "at 2026-10-26T12:51:00.000Z: 21433 views"` (a leak right after a time) | catches | passes (missed) | **catches** |

The four missed shapes are caught both with the flaky timestamp present and with a neutral one. The pinned line
`expect('2026-10-26T12:51:38.917Z'.replace(ISO_TIME, '')).toBe('')` is in the test; the two narrower checks (no parsed
number is 21433 or 38.9; no `views`/`avpPct` field carries either) stay. Outside ISO times the check is exactly the
original. The commit message says "restores the raw-text check that 479ecb7 narrowed". G1 runs the file (see Gates).

## 2. V4-02: Review refuses a read that cannot be (`e9c546a`) — holds; the major is closed

`CV/scripts/v402.mjs` on the lived store, 1440 and 390 (dark), each read typed into a freshly refilled form, then
Record and diagnose; `CV/logs/v402-{head,base}.json`, shots `CV/shots/v402-{head,base}-*.png`.

**Head, every impossible read, both widths (18 of 18 refusal checks pass):**

| Read | Refusal line (in the Review card, `say bad`, `role=alert`, x-circle, on screen) | Bad fields | Focus | Stores, decision block | Toast / gate |
|---|---|---|---|---|---|
| impressions −5 | "Not recorded: Impressions are a whole number, 0 or more: −5 can't be. Fix it, then record." | `rv-impr` invalid, described by the line | `rv-impr` | `booster:ledger`, `booster:decisions`, `#rv-decision`, `#rv-funnel`, `#rv-out` byte-identical | none / none |
| CTR 150 | "…CTR is a share of impressions, from 0 to 100: 150 can't be…" | `rv-ctr` | `rv-ctr` | identical | none / none |
| CTR −2 on 12,000 | "…from 0 to 100: −2 can't be…" | `rv-ctr` | `rv-ctr` | identical; the lived Repackage decision and its Approve unchanged | none / none |
| views 1.5 | "Views are a whole number, 0 or more: 1.5 can't be." | `rv-views` | `rv-views` | identical | none / none |
| impressions −5 and CTR 150 | both sentences, "Fix them, then record." | both invalid, both described | `rv-impr` (the first) | identical | none / none |
| returning 140, browse + suggested 101 | both sentences | both | `rv-returning` | identical | none / none |
| "1e" typed into impressions (not a number) | "…what is typed isn't a number." | `rv-impr` | `rv-impr` | identical | none / none |

At 390 each field's label is on screen below the stuck rail (the `.field` scroll `say()` gained). No other field is
marked. 0 console and page errors.

- **No ceiling where there must be none:** average viewed 250 and 30 s kept 180 (12,000 impressions, CTR 4.2) record at
  both widths: "Read recorded and diagnosed.", the read stores `avpPct 250`, `retention30sPct 180`.
- **A store with no decision yet** (a confirmed publish, no read): CTR −2 on 12,000 is refused, `booster:decisions` stays
  absent and no `#rv-approve` appears. (The one toast my watcher saw there was the publish confirm's own "Ledger row
  created…", still up from before the press, not the refusal's.)
- **Base, the same reads:** every one recorded with "Read recorded and diagnosed.", no line, no `aria-invalid`; CTR −2 on
  12,000 wrote REPACKAGE and drew the Approve gate (lived store and new store alike); "1e" silently dropped the
  impressions from the read.
- **A valid read records exactly as before** (`CV/scripts/valid.mjs`, `CV/logs/valid-{head,base}.json`): the same three
  reads (12000/2.4/900/38/45/30/60; the edges 0/100/0/0/0/100/0; 15000/4.25/1400/112/101) on a fresh lived store, base and
  head, 1440 and 390: the written ledger rows are byte-identical (ISO times blanked), as are the toast, funnel,
  diagnosis and alerts. The one difference in `booster:decisions` is `remainingImpressions` 28,317 against 28,307 in the
  first read's flip condition, a forecast from the hours since publish: the two runs ran minutes apart.
- **The refusal clears on the next input** and the corrected read records: see "Hunt", Review.
- **Source:** the limits check runs after the window check and before `reviewRead()`, `heldForDecision()`, `leverGate()`
  and both `store.put`s (template `rv-run` handler); `RV_LIMITS` beside `RV_FIELDS`; `min`/`max`/`step` on the seven
  fields; no `<form>`, so no browser bubble. The engine (`cli/`, `src/schema.ts`) is unchanged: the plan's step 5, the
  owner's call.

## 3. The Toast items (`319c643`, hardened in `0df98b2`) — hold

`CV/scripts/toast.mjs`, lived store; `CV/logs/toast-{head,base}.json`, shots `CV/shots/toast-{head,base}-*.png`.

| Item | Base `bfa6b2b` | Head `10b829a` |
|---|---|---|
| **V4-03** resize 1440 → 390 while "Saved." shows | 22 of 23 samples scroll sideways (`scrollWidth` 1273 of 390), the toast at 1197–1273 px | 0 of 23 sideways, 0 outside 16–374 px; re-placed at the foot (146–244 px, Save is below the 390 screen); max `scrollWidth` 390 |
| **V4-03** re-anchor where the control stays on screen (`CV/scripts/reanchor.mjs`, `CV/logs/reanchor-{head,base}.json`, shots `CV/shots/reanchor-*`) | resized 1440 → 1024 / 768 / 1280: the toast stays at 1197 px while Save moves to 857 / 383 / 1113 px; sideways at 1024 and 768 (`scrollWidth` 1273), 161 px above the button at 768 | re-anchored 8 px under Save at its new place each time (left edge = Save's, 0 px off), no sideways scroll at any of the three |
| **V4-04** one live region | no region at load; the toast itself is `role=status aria-live=polite`, made with its words | `p#toast-live.sr-only[role=status][aria-live=polite]`, outside `main`, empty at load; after Save it is the **only** live region holding "Saved." (the toast is `aria-hidden="true"`, no role); a second Save within the toast's life empties it and writes it again (MutationObserver: "Saved." → "" → "Saved."), and it empties when the toast goes |
| **V4-05** reads as a notice | fill = the primary's (`rgb(242,242,240)` dark, `rgb(23,24,26)` light), no icon | `--raised` fill (`rgb(34,34,38)` dark, white light) against the primary's `rgb(242,242,240)` / `rgb(23,24,26)`; 1px `--line-strong` edge, 3px `--good` rule, check-circle icon; text 14.14:1 dark, 17.77:1 light |
| **V4-30** Review's toast vs the new result | over the funnel 5,973 px² (1440), 7,799 px² (390) | 0 px² over `#rv-funnel` and `#rv-out` across its whole life at 1440 (placed over the button) and 390 |

Looked at: `toast-head-saved-1440-{dark,light}.png`, `toast-head-review-1440.png`, capture `toast-saved-*`: a raised
notice card with its green rule and check under the pressed primary, not a second button. Residue: at 1440 Review's
toast, placed over the button and aligned to its left edge, runs 49 px past the card's right edge onto the page margin
(27 px on base, so not new; wider now by its icon). 7b holds (`vp-7b-head.json`: 0 of 12 samples cover Today's alert at
390 and 1440) and the gate dialog still never moves (Cancel focused, identical box at open, 400 ms, Tab, Shift+Tab).

**Re-grade (critic B's Toast; only the dimensions these fixes lifted):**

| Dimension | R4 | Re-graded | Evidence |
|---|---|---|---|
| componentConsistency | 7.5 (B4-09) | 9 | suite 2.9's notice look in the good tone, never the primary's fill, in both themes |
| responsiveTouch | 7.5 (B4-02) | 9 | 0 of 23 samples sideways after the resize (base 22 of 23) |
| accessibility | 7.5 (B4-08) | 9 | one polite region from load, the only one holding the words; the toast hidden from AT |
| hierarchyFocus | 8 (B4-09: "reads as a second action") | 9 | no longer a pill like the primary under it |
| states, iconography, polish | 8.5 | 8.5 (kept) | not tied by B to a fixed finding |

B's Toast: 110.0 / 13 = 8.46 → **115.5 / 13 = 8.88**, lowest 8.5. Critic A's 9.00 stands.

## 4. The other items the closing pass marks fixed

Each checked live at the head (and at base where a before was needed; the rest of the befores are the round-4 verifier's
own measures, `round4/verifier-work/logs/`). Logs in `CV/logs/`.

| Item | What I measured at `10b829a` | Before (`bfa6b2b`) | Verdict |
|---|---|---|---|
| **V4-06** bundle refusal | storage blocked, 1440 and 390: a non-JSON file gives `p.say.bad[role=alert]` right after Data's row, "bad-bundle.json isn't a bundle this Desk can read: it isn't JSON. Choose a .json you exported with Export bundle." with a Details card; `#bundle-status` empty, `role=status`; `#data-lost` shown, `role=alert`, same class and words before, during and after; the next input in the card clears the refusal (`stuck-head.json` data). The good bundle's gate is G8's u32 (passed, below). | the parser's words in muted `#bundle-status`, no role (`stuck-base.json`) | **fixed** |
| **V4-07** theme ring | pressed segment's 1px inset ink ring: 16.69:1 (dark) and 17.77:1 (light) against the track, 12.04 / 12.47:1 against its own fill; the fill alone stays 1.39 / 1.42:1 (`minors-head.json`); the rule is on `.theme button[aria-pressed="true"]`, which Preview/Draft shares (G8 u33) | 1.39 / 1.42:1, no edge | **fixed** |
| **V4-08** rail press opens at the top (regression item) | from 1,442–1,500 px down, by pointer and by Enter: the new page's title on screen at every width, 16–50 px at 1440, 1024 and 768, 66–95 px at 390 under the stuck rail (0–50); no hover card opens in the next 600 ms with the pointer still; the pressed button does not move (0 px; 2 px from a 65-px-tall page); a second press on the page shown moves nothing; with storage blocked at 390 the capture harness's own presses all land (`rail-head.out`) | title at −309, −196, −248 px (1440), −520 px (1024), −578 px (768), −1,047 px (390) (`rail-base.out`) | **fixed**; residue below |
| **V4-09** one-line stuck warning (regression item) | 390, storage blocked, Package mid-page: rail 0–50, line 58–110 px, **13.0%** of the screen; root 200% and browser text 32px: line 78–176 px, **20.9%**; visible words "Not saved" and Export bundle; the sentence stays the line's accessible text (aria snapshot: `note: This page can't keep your work. Export a bundle before you close it.` + `button "Export bundle"`); `#today-lost` stuck the same way keeps `role=alert`; the block under the line never jumps as it sticks (one position over 29 scroll steps); in place at the top the line reads in full (`stuck-head.out`, shots `stuck-head-390-*`) | 18.6% and 36% (`stuck-base.out`) | **fixed** (≤15% / ≤25%) |
| **V4-10** AI line after a gate | "Finished: 1 step done, nothing waits for you." under "· Done" at 1440 working, 1440 blocked, 390 blocked (`vp-ai-head.out`) | "Finished: 1 step needs you. Show it" under "· Done" | **fixed** |
| **V4-11** focus after a gate-backed Apply | on the gate's step (`li`, in the panel, on screen) in all three | `body` | **fixed** |
| **V4-13** Running pill | `pill neutral busy` with the static loader; "Needs you" alone keeps warn (`minors-head.json`, capture `aipanel-running-1440-dark`) | warn for both | **fixed** |
| **V4-14** declined grant | one neutral "Stopped" step, no Failed step (`vp-ai-head.out`) | Failed + Stopped | **fixed** |
| **V4-16** fades (regression item) | after a gate-backed Apply with storage blocked the Not saved line is inside the panel's view (753–848 in 84–884 at 1440; 709–808 in 236–844 at 390); the pinned line's own top fade is pinned by the unit test and shows in the capture's `aipanel-proposal-390-dark` | foot fade over the line | **fixed** (my docked-panel probe at 1440 never reached a pinned state, so the top fade there rests on the unit test and the 390 capture) |
| **V4-17** plays grid (regression item) | 3 + 3 at 1440 (313 px each, the maker card sixth), 2 + 2 + 2 at 1024 (343 px), one column at 768 (442), 390 (324) and 1440 root 200% (962), no sideways; "Open the play maker" opens `#pe-more` with its summary focused and in view (`minors-head.json`) | 474 px under 312 px at 1440; a lone fifth at 1024 | **fixed**; residue below |
| **V4-18** editor edge | every step's words start at x 516; no step says "optional" twice (capture `plays-editor_open-1440-dark`) | 420 / 466 / 492 px | **fixed** |
| **V4-19** shapes button | with the shapes open the button reads "Refresh shapes"; the static label is still "Show title shapes" | "Show title shapes" | **fixed** |
| **V4-20** About's paths | 320 and 390 at root 200%: both file names whole on one line, `scrollWidth` = `clientWidth` | "docs/05-" / "walkthrough.md" | **fixed** |
| **V4-21** the strip (regression item) | the ring is 8px: 8px gap above the stuck line at 390 (to the rail) and 768 root 200% (to the screen's top) is the ring itself; shots show no strip | 6px ring, 2px strip | **fixed** |
| **V4-23** stale | no Tier cell holds a chip; 8 rows carry "Stale: older than the 90-day window" with the clock icon; How it's ranked explains it (capture `outliers-lived-1440-dark`) | "stale" chip beside the tier | **fixed** |
| **V4-24** concepts | 1024: 2 + 2 + 1, the fifth 343 px, one column; 1440: 3 + 2 (the last two 475 px fill their row, by design) | the fifth across the row at 1024 | **fixed** |
| **V4-25** CSV box | `aria-invalid="true"`, `aria-describedby="scan-brief"`, the box's edge `--bad`; both cleared on the next edit | none | **fixed** |
| **V4-27** light hover | the edge steps `--line-strong` → `--muted`: 3.52:1 between rest and hover edge, 6.27:1 against the page; the fill step stays 1.08:1 | 1.08:1 fill only | **fixed** |
| **V4-28** Retro line | "Once a week: what worked and one rule." | "…one rule, next ideas." | **fixed** |
| **V4-29** checklist card | "The title carries 46% of the promise words…" | lower case | **fixed** |

Also re-run and holding: items 2 to 4 at 200% (`vp-200-head.out`: 32 header states with 0 overlaps or spills, heights
64 / 155 / 213 / 274 px; 120 states at 200% with 0 sideways; all 13 rail stops on screen at 1440 and 1024, both methods),
7b and item 10 (`vp-7b-head.out`), P1, P2, N5 and the guided sheet's fades (`vp-ai-head.out`).

## 5. Not done: V4-12, V4-15, V4-22, V4-26 — none keeps a surface under the bar

| Item | Still true at the head | What it holds down | Under the bar? |
|---|---|---|---|
| V4-12 (A4-05) the gate step's command breaks inside its flags | yes: "--" / "title", "'<concept" / "B>'" (capture `aipanel-running-1440-dark`, `aipanel-proposal-390-dark`) | A's AI panel typography 8.5 | no: AI panel A 8.73 (8.92 with the re-grades below), B 8.77 |
| V4-15 (A4-08) docked/drawer panel head scrolls away | yes (unchanged CSS) | A's AI panel hierarchy 8.5 | no |
| V4-22 (A4-15) Shell at 200% on 768/1024 | yes: at 768 root 200% the tall rail keeps a 208px column beside a 484px main, header 213px (`vp-200-head.out` a415, identical to round 4) | A's Shell responsive 8.5 | no: Shell A 8.88 (8.96 re-graded) |
| V4-26 (B4-16) Publish's confirm fields empty after a reload | yes | B's Publish states 8.5 | no: Publish A 9.00, B 8.96 |

The fixer's reasons for V4-12, V4-15 and V4-22 (each a change of its own with its own risk) are fair. The reason given for
V4-26 does not hold as written: `publishTyped()` already counts `#pb-levers`, which the page already prefills for a
confirmed row after a reload (round-4 `vp-shell.json` b416: levers "stakes, first-person test"), so prefilling the two
empty fields would not newly make the AI doors see typing. It stays open as polish and the owner's call; it holds
nothing under the bar.

## 6. Hunt: what the closing pass broke

**Review's input handling** (`e9c546a`; `clear-head.out`, `v402-head.json`, `valid-*.json`):
- The next input clears the refusal: after impressions −5 and CTR 150 are refused, typing 2.4 into CTR removes the line,
  both fields' `aria-invalid`, and gives each field back its own description only (`rv-impr-src`, `rv-ctr-src`); the
  corrected read then records ("Read recorded and diagnosed.", ledger 12000 / 2.4). Same at 390 with storage blocked,
  where the page's data-loss line stays shown throughout and the save says "Read recorded and diagnosed. Not saved: this
  tab only…" beside the button.
- A typed non-number is now refused (base silently dropped the impressions from the read). The edges 0 and 100 record.
  No `<form>`, so no browser bubble. Valid reads write exactly what base writes.
- Residue (polish, the fixer saw it too): after a refusal the funnel and diagnosis of the read on file stay under the
  refusal line (`v402-head-390-ctr-2-on-12-000-impressions.png`: "CTR Broke here" under "Not recorded: … −2 can't be").
  They are the recorded read's, the decision block is unchanged and correct, and the line says "Not recorded"; still, a
  label such as "From the read recorded 2 Nov, 9:56" would remove the doubt.

**The toast and its live region** (`319c643`, `0df98b2`): see §3. One region, never duplicated (the visible toast is
`aria-hidden` and roleless; the AI sheet's path writes `#ai-status` and returns before the region, by source). Observation:
on a second identical save the region is emptied and refilled one animation frame apart (my MutationObserver saw them 1 ms
apart); some screen readers coalesce changes inside one accessibility update, so a repeat within the toast's life may not
be re-announced. Polish; the plan's test (the region exists from load and reads "Saved.") holds.

**`say()`** (`0df98b2`): it no longer takes a page's data-loss line. `#today-lost` and `#data-lost` always show with
`role=alert` where storage is blocked: Settings › Data at 1440 and 390 through a bundle refusal and its clearing
(`#data-lost` byte-identical class and words before, during and after); Today at 390 stuck in its short form, still
`role=alert`, its sentence in the accessibility tree; and the sweep's 312 blocked states × 2 scroll positions, every one
with its page's line shown as `alert` (Today) or `note` (the rest). The runtime `.lost-short` span ("Not saved",
`aria-hidden`) is added after the markup the pins hold; the template's `#today-lost` / `#data-lost` markup is unchanged.

**The rail press, `railStickAt()`** (`10b829a`): see V4-08 above. Residue (polish, an observation): the page opens where
the rail just sticks, so after a press from far down the header with its chips and AI mode sits just above the screen
(scrollY 68 at 1440 and 1024, 107 at 768, 123 at 390). The title and first controls are on screen, which is what A4-01
asked; the header is one short scroll up. From a page shorter than the rail's place (Script at 1024, 217 px of scroll) the
browser itself clamps the scroll and the rail moves under the pointer by 100 px, as base does; no card opens.

**The shared hover-card script** (`10b829a`; `hover-{head,base,patched}.json`):
- D1 holds at the head: Tab onto the Apps trigger does not open its group card; Enter, Space, a click and a hover with a
  move open it; Escape closes it and leaves the focus on the trigger; the Baseline chip (a tooltip card) opens on focus;
  on a touch phone a tap opens and pins the Apps card and an ⓘ card, a second tap or a tap outside closes.
- The new rule works for what it was made for: the page scrolled 180 px under a still pointer brings "About the numbers"
  under it and **no** card opens (base opens `hc-35`); a 2 px move then opens it.
- **It broke slow hovers on high-density screens (new, minor).** On a deviceScaleFactor 2 context (a Retina Mac, a 150%
  Windows laptop), where the pointer reports fractional positions, an approach to the ⓘ in 0.5 px or 0.8 px steps per
  event never opens its card (it stays shut 600 ms after the pointer stops on it); 1 px and 3 px steps open it. Base
  opens it in all four. Cause: `moved()` counts a pointer as moved only on a step of 1 CSS px or more, and the pointerover
  for a slow crossing (and every pointermove after it) is under 1 px from the last one. At 60 Hz that is a crossing under
  60 px/s; at 120 Hz under 120 px/s, a common final approach to a 24 px target. Workaround: move faster, click, or the
  keyboard. **Fix (proved on a scratch copy, `CV/patched/index.html`):** compare exactly,
  `const moved = (e) => !at || !Number.isFinite(e.clientX) || e.clientX !== at[0] || e.clientY !== at[1]`. The pointerover
  the browser sends when the page moves under a still pointer carries exactly the last position, so the still case stays
  shut; with that one line, the slow 0.5 px and 0.8 px approaches open, the still-pointer scroll opens nothing, and every
  D1 and touch check above is unchanged. The unit test "W32 closing > V4-08, as the capture harness met it" uses the same
  coordinates for the still case and a 2.5 px move for the open case, so it keeps passing.

**N-1: the fix and its test, proved** (in a scratch clone, `CV/fixcheck/clone` at `10b829a`, never the main checkout):
- **The template line**, `channel-booster/dashboard/template.html:1423` at `10b829a`. Before:
  ```js
      const moved = (e) => !at || !Number.isFinite(e.clientX) || Math.abs(e.clientX - at[0]) >= 1 || Math.abs(e.clientY - at[1]) >= 1
  ```
  After:
  ```js
      const moved = (e) => !at || !Number.isFinite(e.clientX) || e.clientX !== at[0] || e.clientY !== at[1]
  ```
  No test pins the old line's text.
- **The test**, `CV/fixcheck/n1-test.ts.txt`: "W32 closing > N-1: a slow hover on a high-density screen (pointer steps under
  1px) opens the card; only a pointer that has not moved at all is still". Put it in `src/dashboard.test.ts` right after
  "W32 closing > V4-08, as the capture harness met it", whose harness it reuses. It moves the pointer onto the
  Baseline chip in half-pixel steps (9.5 → 10 → 10.5 → 11) and expects the card open. Then, after a press elsewhere, a
  pointerover with no move at all (49.5, 89.5 twice) must leave the card shut.
- **The red/green check**, run under `nice -n 10` with `npx vitest run --no-cache` in the scratch clone:

  | Template | Run | Result | Log |
  |---|---|---|---|
  | `10b829a`, unchanged | the N-1 test | **fails**: `expected [ true, 'false' ] to deeply equal [ false, 'true' ]` (the card stays shut) | `CV/logs/n1-test-at-10b829a.log` |
  | with the one-line fix | the N-1 test and the existing V4-08 harness test | **2 passed** | `CV/logs/n1-test-with-fix.log` |
  | with the fix, `index.html` rebuilt by `node dashboard/build.mjs` | all of `dashboard.test.ts` | **305 passed** (304 + N-1, the fresh-render check included) | `CV/logs/n1-dashboard-full-with-fix.log` |

- **The browser proof ran this exact build:** the rebuilt Desk is byte-identical to `CV/patched/index.html` (md5
  `027435f96baac50bbff00e3a0da8fbdd`).
- **A runtime check, if the fixer wants one beside the unit test:** add a step to journey u, after u37, using a
  `deviceScaleFactor: 2` context. Approach an ⓘ trigger in 0.5 px pointer steps, stop, and expect its card open within
  600 ms. `hover.mjs` here does exactly that.

**The AI panel's fades and pills** (`4a9de59`): V4-13, V4-14, V4-16 above; P1, P2, N5, the guided sheet's `data-more`
cues, the gate's one step and its "1 needs you" all hold (`vp-ai-head.out`).

**The plays grid** (`4a9de59`): V4-17 above. Two residues (polish, new with the maker card): "Make your own play" now shows
twice, the grid's last card and, right under the library, the fold it opens (capture `plays-lived-1440-dark`), two
openers for one editor, the pattern A4-12 graded on Package; and with one draft play the grid is 3 + 3 + 1 at 1440, the
maker alone on a third row beside two empty cells (`minors-head.json` withDraft1440), the look round 3's critics marked.

**Found while sweeping, not the closing pass's:** with storage blocked, on Settings scrolled down at 1440 and 1024, the
stuck data-loss line (8–56 px) sits over the sticky contents list's first link, "Account" (16–48 px); Shift+Tab onto it
leaves the focused link wholly covered (0 of 5 points visible, WCAG 2.4.11). Identical on base (`toc.mjs`: base and head,
1440 and 1024; shot `toc-head-1440-blocked.png`), so it dates from round 3's sticky line (`b4e7661`). Minor (one state, a
scroll up shows it). Fix: give the contents list the line's room while one shows, for example
`.settings-toc { top: max(16px, var(--lost-pad, 0px)) }`.

## 7. Sweep: every stage, four widths, two text sizes (two methods), both themes, storage working and blocked

`CV/scripts/sweep.mjs` (`CV/logs/sweep-head.json`): all 13 stages × 1440 / 1024 / 768 / 390 × the suite's text, root
200% and the browser's text at 32px × dark and light × storage working (lived store) and blocked = **624 states**, each
measured at the page's top and mid-page:

| Measure | Result |
|---|---|
| sideways scroll (`scrollWidth` > `clientWidth`), top and mid | **0 of 1,248** |
| header controls overlapping | **0 of 624** |
| storage blocked: the page's data-loss line missing, hidden or without `alert`/`note` | **0 of 624** checks |
| console errors, page errors, off-site requests | **0, 0, 0** in all 8 contexts |

Shots at 390 (Package, Settings, Review, Plays mid-page, both themes, both storage states, suite and root 200%):
`CV/shots/sweep-head-390-*.png`; looked at, nothing cut, overlapped or pushed sideways. The round-4 200% probe, re-run
(`vp-200-head.out`), agrees: 0 header overlaps or spills in 32 states, 0 sideways in 120.

## 8. Capture as is, and the extra states

**The capture** (`nice -n 10 node S/w31/booster/capture.mjs CV/capture`; `capture.mjs` md5
`01b5415674ea6cc2f9923a06ecce4d2b`, the critics' own, unchanged): 20 sessions, **1063 shots, 587 measured, 0 failures**,
948 s, exit 0 (`CV/logs/capture-run.log`). The storage-blocked session at 390, which failed at `4a9de59`, passes. Rolled
up with the round-4 verifier's script (`CV/scripts/rollup.py`, guarded for a capture without loads; `CV/logs/capture-rollup.txt`):

| Hard measure | Bar | `10b829a` (mine) | `bfa6b2b` (round 4) |
|---|---|---|---|
| axe violations, any impact (448 runs) | 0 serious/critical | **0** | 0 |
| sideways scroll, any capture / at 390 | none | **none / none** | none |
| contrast failures, text and placeholder | 0 | **0 / 0** (min 5.18:1 dark, 4.80:1 light) | 0 (5.18, 4.80) |
| targets under 24 px; under 32 px at 390 | 0; 0 | **0; 0** | 0; 0 |
| text under 12 px other than 11 px mono | — | **0** | 0 |
| cut selects; console errors; off-site requests | 0; 0; 0 | **0; 0; 0** | 0; 0; 0 |
| load CLS (empty, lived reload, blocked × 1440, 390) | 0 | **0 on all six** | 0 |
| header | — | 64 px one row at 1440/1024; 103 / 107 px two rows at 768 / 390 (two rows at 1440 only under page zoom 200%) | same |

Min contrast per surface: AI panel 5.07, Apps 5.21, Focus 5.21, Gate 6.55, Hover cards 5.07, Idea bank 5.21, Outliers
5.07, Package 5.10, Plan 5.21, Plays 5.07, Publish 5.07, Retro 5.64, Review 5.21, Script 4.80, Settings 5.21, Storage
blocked 5.21, Thumbnail 5.40, Toast 5.21, Today 5.21, Videos 5.04.

**The Acceptance's extra states** (`CV/scripts/extra.mjs`: the harness's own `pageMeasure`, read out of `capture.mjs`,
and axe by the harness's path; `CV/capture-extra/`, `CV/logs/capture-extra-rollup.txt`), both themes: Review with an
impossible read (impressions −5 and CTR 150; and CTR −2 on 12,000) at 1440 and 390; Review's recorded toast at 1440 and
390; the toast after a resize from 1440 to 390; storage blocked at 390 on Package mid-page at the suite's text, root
200% and browser text 32px; Today scrolled with storage blocked at 390 and 1440; the bundle refusal in Settings › Data
with storage blocked at 390 and 1440. **28 measured, 0 failures; axe 0 in 28 runs; contrast failures 0 (min 5.56 dark,
5.21 light); no sideways scroll; targets 0 under 24 and 0 under 32 at 390; console errors 0; off-site 0; cut selects 0.**

**Screenshots looked at** (not only numbers): capture `toast-saved-*`, `plays-lived-1440-dark`,
`plays-editor_open-1440-dark`, `outliers-lived-1440-dark`, `aipanel-running-1440-dark`, `aipanel-proposal-390-dark`,
`storage_blocked-ideabank-390-light`, the round-4 `toast-saved-390-dark` for comparison; extra
`toast-after_resize-390-dark`, `storage_blocked-data_refusal-1440-light`; probes `v402-head-*`, `toast-head-review-1440`,
`rail-head-1440-settings-review-pointer`, `stuck-head-390-*`, `data-head-390-refusal`, `minor-head-thumb-1024`,
`toc-head-1440-blocked`, `sweep-head-390-blocked-light-root-review-mid`. What they show is written into the sections
above; the only visual defects found are the residues and new problems listed in §12.

## 9. Gates

Each run once, at the main checkout's `10b829a`, by `CV/scripts/gate.sh <n>`: `env -u BOOSTER_ALLOW_NONINTERACTIVE_COMMIT
nice -n 10 bash S/w31/booster/gates/run-gates.sh W32R4-verify <n>`, one at a time, nothing else running of mine.

| Gate | Command | Exit | Counts | Transcript |
|---|---|---|---|---|
| G1 | `npm run verify` (tsc, vitest, build) | **0** | 156 files; **3,434 passed, 12 skipped** (3,446); `dashboard.test.ts` 304 tests, `desk-server.test.ts` 44 (V4-01's test among them); tsc clean; the build rewrote `index.html` byte-identical (md5 `2321c86f…`) | `CV/gates/G1-20261102T103011Z/G1-W32R4-verify-2026-11-02.txt` |
| G8 | `node channel-booster/scripts/desk-runtime.mjs` | **0** | **P2-G2 210/210** (211 `PASS` lines with the total, 0 `FAIL`); t5-sheet PASS; u30 to u37 PASS; u-clean: 0 console errors, 0 off-site requests; 12 min 25 s (10:32:38 → 10:45:03Z) | `CV/gates/G8-20261102T103238Z/G8-W32R4-verify-2026-11-02.txt`; what it wrote to `ops/mission/evidence/desk/` is in `gate-wrote-desk/` there |

**t5 under load: not a real defect.**
- **My G8:** in my G8 at the head, t5-sheet passed. Lived and on a new store, the sheet has 16px top corners and starts
  at 266 px, under the head's 254 px. Scrolled to its end, Close is in reach and the title shows, and the focus goes back
  to the AI toggle. The drawer's right edge is 1000 px, the same as the theme pair's. All of group t passed (t1–t20), and so
  did u37, whose steps are the ones `10b829a` changed: a rail press, then the page moving under a still pointer.
- **The fixer's stalled run** (`closing4/gates/run-out/G8-20261102T075147Z/desk/journey.json`) failed at t5's
  `stage(p, 'ideas')`:
  - `locator.click` waited 30 s on "waiting for element to be visible, enabled and stable", with no
    "element is not stable" retry in its call log, so the click never reached the Desk's handler;
  - the next call, `page.setViewportSize`, never returned while the renderer idled at about 1% CPU at load about 10.
- **Why that is not the Desk:** a script loop would have burned CPU, and a moving element would have logged stability
  retries. Neither happened. That is a renderer that stopped producing frames under load.
- **Not reproduced:** the load here was 0.4 to 1.2. If it recurs, run G8 again; it is no reason to hold the merge.

After each gate: `git status` unchanged (empty), no `W32R4-verify` file left in `ops/mission/evidence/`, the lead's
ignored evidence folders identical by manifest (names, sizes, md5s) before and after. No tracked file needed restoring.

## 10. Tests: nothing skipped, removed or weakened; the ten rewritten pins

**Counts, `bfa6b2b` → `10b829a`:**

| File | Tests | Assertions | Removed lines |
|---|---|---|---|
| `src/dashboard.test.ts` | `it(` 293 → **304** (+11 new) | `expect(` 2,494 → **2,623** | 18, each replaced in the same hunk (below) |
| `src/desk-server.test.ts` | 44 → 44 | 356 → **358** | 0 (+5 lines) |
| `scripts/desk-runtime.mjs` | `step(` 145 → **153** (u30–u37), `check(` 160 → 168 | — | **0** (+372 lines) |

No `.skip`, `.only`, `.todo`, `skipIf`, `runIf`, `xit` or `xdescribe` was added anywhere in the diff. G1's 12 skipped
tests are all in `src/timeline/scripts.test.ts` (36 tests, 12 skipped), a file the pass did not touch, and round 4's G1
skipped the same 12 (3,423 passed | 12 skipped then; 3,434 | 12 now, +11).

**The ten pins `fix.md` lists as rewritten, each read against its fix:**

| # | Test (`dashboard.test.ts`) | Fix | Old → new | Moves exactly what the fix moved? |
|---|---|---|---|---|
| 1 | "feedback in the page (W31) > says a refusal beside the control that acted…" | V4-04 | the toast's own `role=status aria-live=polite` → the static `#toast-live` region, its write a frame later, the toast `aria-hidden` and roleless (and `.not.toContain("t.setAttribute('role'")`) | **yes**, and stricter (four checks for one) |
| 2 | "W31 closing > V3-01: every confirmation of a write goes through saved()…" | V4-30 | Review's entry `'Read recorded and diagnosed.'` → `…, { avoid: '#rv-funnel, #rv-out' }` | **yes** for the positive half. Nit: the loop's generated negative now refuses only the optioned call, so a bare `toast('Read recorded and diagnosed.')` added beside the `saved()` call would no longer fail this test (nothing else catches it). The old bare negative still holds at the head and could be kept in one line. Not a weakening of what the test is for (every confirmation goes through `saved()`, which the positive half and the new V4-02/V4-30 tests pin). |
| 3 | "bundles through the engine > imports a bundle through the engine plan…" | V4-06 | the refusal read from `#bundle-status` → from the `say()` call: its exact plain words, the engine's exact words as its Details, the element `#bundle-import`, and `#bundle-status` empty | **yes**, equally exact |
| 4 | "bundles through the engine > writes nothing when the gates move…" | V4-06 | three `#bundle-status` refusals → the same three from `say()`, words and Details exact; every `putRaw`/gate assertion kept | **yes** |
| 5 | "W31 closing > V3-01: every page that takes work carries the data-loss line…" | V4-21 | the rule string with `0 0 0 6px` → `8px` | **yes** (one token); the ids, words and alerts of `#today-lost` / `#data-lost` still pinned beside it |
| 6 | "W31 round 4 > sweep (Plays)" | V4-17 | flex rows → the grid, `not` flex, and `PLAY_MAKE` last in `renderPlays` | **yes** |
| 7 | "W31 round 2 > the low-dimension sweep, where things land…" | V4-18 | first column `max-content` → `8.5rem` | **yes** (commit `4a9de59` calls the describe "W31 round 3", a naming slip `fix.md` owns) |
| 8 | "Review, Videos and Retro (w29) > Retro keeps the rule…" | V4-28 | the purpose line's words | **yes** |
| 9 | "button roles and icons (W31) > reads a chip and a source tag in sentence case too…" | V4-23 | "a `stale` chip exists" → "no chip says stale"; the new line is pinned by "W32 closing > polish: a running step…" | **yes** |
| 10 | "W32 closing > V4-07, V4-08" (its own, from `0df98b2`) | V4-08 hardening | `scrollTo({ top: 0 … })` → the `railStickAt()` lines, run against three rails; `show()` now refuses any `scrollTo(` (was `scrollTo({ top: 0`) | **yes**, and stricter on `show()` |

Harness-only changes (`checkLine` gains `ucfirst`, `runScan` gains `csvToFix` and now asserts it ran once, the importer
gains `say` and `unreadable`) change no expected value. The red check the fixer reports (`fix.md`) I did not repeat; the
new tests' assertions were read whole (`CV/logs/dashboard.test.head.ts`, `describe('W32 closing'`) and each pins the
fixed behaviour's own strings.

## 11. The never-list against `git diff bfa6b2b 10b829a`

The diff touches five files: `dashboard/template.html`, `dashboard/index.html`, `scripts/desk-runtime.mjs`,
`src/dashboard.test.ts`, `src/desk-server.test.ts` (1,291 insertions, 118 deletions).

| Check | Result |
|---|---|
| `data-human-gate` | 7 → **7**, the same seven elements byte for byte |
| `await gate(` | 17 → **17** |
| `refusalHtml(` | 6 → **6** |
| `withApproval(` | 13 → **13** |
| `role="alert"` | 6 → **6**, the same six elements byte for byte |
| `say(` (for the record) | 66 → 70: two new calls (the V4-02 refusal, the V4-06 `refuse` helper) and two comments; none removed |
| `BOOSTER_ALLOW_NONINTERACTIVE_COMMIT` | **0** mentions in the diff. I never set it, and both gates ran under `env -u`. The repo's own `channel-booster/vitest.config.ts` sets it inside its test workers by design ("Tests are non-interactive agents"), for G1 and for my scratch-clone runs of `dashboard.test.ts` alike (§6, N-1); that file runs no gate |
| storage keys, formats, routes | no `booster:`, `localStorage`, `sessionStorage`, `indexedDB` or `/api/` in any changed line |
| ids | **no** static id removed or renamed; two added (`toast-live`, the `i-clock` symbol) |
| actions, gates, refusals, confirms, data-loss warnings | none removed or hidden: the bundle refusals moved from `#bundle-status` into `say()` lines (more visible, `role=alert`); the toast's role moved to a region present from load; the stale chip became a line; the stuck short form keeps the full sentence as the line's accessible text and shows "Not saved" with Export bundle (the plan's V4-09 design; in place it reads in full); `say()` can no longer overwrite a data-loss line |
| security headers, CSP, host/origin checks | not in the diff |
| `index.html` = a fresh render of the template | **identical**: md5 `2321c86fb1861d546cb060a5bce06ed7`, 1,219,775 bytes, rendered in memory from the head clone and from the main checkout (`CV/logs/render-check-*.out`); G1's own build rewrote it byte-identical |
| commits | each `type(scope): sentence`, each ends with the two trailer lines, no other model identifier; each rewritten pin is named in its commit |
| no new dependency, CDN or remote resource | none in the diff; 0 off-site requests in every run |

## 12. New problems the closing pass introduced

Severity by the rounds' rule (blocker: a hard bar failure on every page or a silent change to recorded data; major:
breaks a bar dimension, misleads at a decision point, or loses work without a warning; minor: a local defect with a
workaround; polish: finish only).

| # | Problem | Commit | Severity | Evidence | Fix |
|---|---|---|---|---|---|
| N-1 | A hover card does not open on a slow, sub-pixel approach (high-density screens report fractional positions): 0.5 and 0.8 px steps never open the ⓘ card; base opens it | `10b829a` | **minor** (regression; click, keyboard or a faster move open it; D1's "open on hover" fails only for slow approaches) | `hover-head.json` slowApproach vs `hover-base.json`; proved fixed in the browser on `CV/patched/index.html` (`hover-patched.json`) and by a unit test red at `10b829a`, green with the fix (§6) | `template.html:1423` → `const moved = (e) => !at \|\| !Number.isFinite(e.clientX) \|\| e.clientX !== at[0] \|\| e.clientY !== at[1]`; test "W32 closing > N-1: …" (`CV/fixcheck/n1-test.ts.txt`) |
| N-2 | "Make your own play" twice: the grid's maker card and, right under it, the fold it opens | `4a9de59` | polish | capture `plays-lived-1440-dark` | drop the fold's own summary row while the maker card shows (keep `#pe-more` and its ids), or title the card by what it does ("Fork a play to start") |
| N-3 | With a draft play, 3 + 3 + 1 at 1440: the maker alone on a third row beside two empty cells | `4a9de59` | polish | `minors-head.json` withDraft1440 | none needed for the bar; the owner may accept it as the equal grid's cost |
| N-4 | After a rail press from far down, the header sits just above the screen (the page opens where the rail sticks: 68 / 68 / 107 / 123 px) | `10b829a` | polish (observation) | `rail-head.out`, shot `rail-head-1440-settings-review-pointer.png` | accept; or go to 0 when the pointer is not over the rail (`pointerType !== 'mouse'` or a keyboard press) |
| N-5 | After a refusal, the funnel and diagnosis of the read on file stay under the refusal line, unlabelled | `e9c546a` (newly reachable) | polish | `v402-head-390-ctr-2-on-12-000-impressions.png` | label the result with its read's time, or dim it while the form differs from the read on file |
| N-6 | The stuck short line wraps "Not saved" to two lines beside Export bundle at 390 / 200% | `0df98b2` | polish | `stuck-head-390-root-package-mid.png` (20.9%, inside the 25% budget) | accept |
| N-7 | A repeated identical toast is re-written into `#toast-live` one frame after it is emptied; some screen readers may merge the two | `319c643` | polish (observation) | MutationObserver log in `toast-head.json` ("" and "Saved." 1 ms apart) | empty, then write after a short timeout (about 100 ms) rather than one frame |
| N-8 | Review's toast, placed over the button at 1440, runs 49 px past the card's right edge (27 px on base) | `319c643` widened it (pre-existing) | polish | `toast-head-review-1440.png` | align an anchored toast's right edge to its control's when the control sits at its card's right |
| N-9 | Test nit: V4-30's pin rewrite drops the generated bare negative `toast('Read recorded and diagnosed.')` | `319c643` | nit | §10 row 2 | keep one line `expect(template).not.toContain("toast('Read recorded and diagnosed.'")` |

**Found, not the closing pass's** (identical on base): with storage blocked on Settings scrolled down at 1440 and 1024,
the stuck data-loss line covers the sticky contents list's "Account" link and its keyboard focus (WCAG 2.4.11). Minor,
from round 3's `b4e7661`. Fix: `.settings-toc { top: max(16px, var(--lost-pad, 0px)) }` (§6).

None of these is a blocker or a major, none moves a surface under the bar, and none breaks the never-list.

## 13. Commands and results

All under `nice -n 10`, one browser suite or gate at a time, `CV/scripts` as the working folder for the probes; each
probe as `DESK=<base|head> node <script>` (one with `DESK=patched`); their output in `CV/logs/<name>-<desk>.{out,json}`.

| Command | Result |
|---|---|
| `git clone --no-hardlinks /home/user/channel-booster CV/base-clone && git checkout bfa6b2b`; the same to `CV/head-clone` at `10b829a` | md5s `99b485fd…` and `2321c86f…` |
| `node l01-verify.mjs` | V4-01 holds (§1) |
| `TMPDIR=CV/tmp node render-check.mjs <clone>` (head clone and main checkout) | IDENTICAL, `2321c86f…`, 1,219,775 bytes |
| `git diff bfa6b2b 10b829a` reads and greps (template counts, ids, keys, routes, `BOOSTER_ALLOW_…`, skips, test counts) | §10, §11 |
| `node S/w31/booster/capture.mjs CV/capture`; `python3 -I rollup.py CV/capture/metrics.json` | 1063 / 587 / 0 failures; all hard measures clean (§8) |
| `node v402.mjs` (base, head) | head 18 of 18 refusals pass, plus no-ceiling, valid, no-decision cases; base records all (§2) |
| `node valid.mjs` (head, base) | identical ledger writes (§2) |
| `node clear.mjs` (head) | refusal clears, corrected read records (§6) |
| `node toast.mjs` (head, base) | §3 |
| `node rail.mjs` (head, base) | §4 V4-08 |
| `node hover.mjs` (head, base, patched) | D1 holds; N-1 and its fix (§6) |
| `node stuck.mjs` (head, base) | V4-09, V4-21, data-loss lines (§4, §6) |
| `node minors.mjs` (head) | V4-07, V4-13, V4-16 to V4-20, V4-23 to V4-25, V4-27 to V4-29 (§4) |
| `node vp-ai.mjs`, `vp-200.mjs`, `vp-7b.mjs` (head; the round-4 verifier's scripts, outputs tagged by desk) | §4 |
| `node sweep.mjs` (head) | 624 states, all clean (§7) |
| `node extra.mjs` (head); `python3 -I rollup.py CV/capture-extra/metrics.json` | 28 measured, all clean (§8) |
| `node toc.mjs` (base, head) | the pre-existing Settings contents finding (§6) |
| `node reanchor.mjs` (head, base) | V4-03's re-anchor: head under Save at 1024 / 768 / 1280, base left behind (§3) |
| N-1 red/green, in `CV/fixcheck/clone` (a `git clone --no-hardlinks` at `10b829a`, `node_modules` linked): the test from `CV/fixcheck/n1-test.ts.txt` inserted; `npx vitest run --no-cache src/dashboard.test.ts -t "N-1"`; the template line replaced; the same with `-t "N-1\|V4-08, as the capture harness met it"`; `node dashboard/build.mjs`; `npx vitest run --no-cache src/dashboard.test.ts` | fails on `10b829a`; 2 pass with the fix; 305 of 305 pass with the fix and a rebuilt `index.html`; the build equals `CV/patched/index.html` byte for byte (§6) |
| `bash CV/scripts/gate.sh 1`, then `bash CV/scripts/gate.sh 8` (each wraps `env -u BOOSTER_ALLOW_NONINTERACTIVE_COMMIT nice -n 10 bash S/w31/booster/gates/run-gates.sh W32R4-verify <n>`) | §9 |

**Clean-up and the repo.** No file in the repository was changed: `git status --porcelain` empty before and after every
run, `index.html` md5 unchanged after G1's build. Each gate's `ops/mission/evidence/G<n>-W32R4-verify-2026-11-02.txt` was
moved into `CV/gates/G<n>-<stamp>/` as soon as the gate ended, so none is left in the repo; no tracked file needed
`git checkout`. The lead's ignored evidence folders (`desk/`, `desk-server/`, `local/`) were renamed aside (same
filesystem) before each gate and back after; their manifests (names, sizes, md5s) are identical before and after
(`manifest-before.txt` = `manifest-after.txt` in each gate folder); what G8 wrote there is kept in
`CV/gates/G8-<stamp>/gate-wrote-desk/`. Every browser I started closed with its script; nothing of mine is left running.
A container restart at about 10:46Z came after the last probe (`reanchor`, 10:46:04) had written its results. After the
restart I checked that every result used here was complete on disk. Two more checks then held: the lead's evidence
folders again matched the pre-G8 manifest, and the main checkout stayed clean at `10b829a`. Nothing was re-run except
the N-1 red/green check, which is new. The scratch clones (`CV/base-clone`, `CV/head-clone`, `CV/fixcheck/clone`) are
mine and can be deleted by their literal paths.
No launch key or cookie was read, written or logged (G9, the only key-bearing gate, was not run).

## Re-verify at 875680f

Four commits on `10b829a` (`0da912b` N-1, `e142170` sticky family / 2.4.11, `d0223b9` N-9, `875680f` N-8) re-verified
independently: **sign off `875680f`**. N-1 fixed live at DSF 2 (0.5 and 0.8 px open; still-pointer cases stay shut);
the sticky list and cards clear the stuck line at 1440 and 1024 with storage blocked; N-8's toast stays inside its card.
Measures 176/0 failures, sweep 288/0, G1 exit 0 (3,437 passed, 12 skipped), G8 exit 0 (210/210). Polish note:
`.toast { pointer-events: none }` would free the 8 px strip of `#rv-browse` at 1024 and the 36 px strip of `#rv-lever`
at 768/390. Full write-up: `S/w32/booster/closing4b-verify/verify.md`.
