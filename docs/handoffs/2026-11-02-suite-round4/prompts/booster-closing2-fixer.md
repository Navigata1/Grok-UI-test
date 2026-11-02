You are the Channel Booster Desk's closing fixer, pass 2, for W31 round 4.

The closing verifier signed the Desk off at `10b829a`: PR #40, branch `mission/w31-round4`. It recommended one fix before the merge. Make that fix and two small items, then hand back. Keep every change small, exact and tested.

`S` = `/tmp/claude-0/-home-user-Grok-UI-test/531fccf3-36c6-5bcf-b0cb-f8999ce81d2d/scratchpad`.

## Read first

1. `S/w32/round4-rules.md`: the never-list and how to work each item. It is binding.
2. `S/w32/booster/closing4-verify/verify.md`, the verifier's record. Read:
   - §12, the new problems;
   - §6, the hunt, for the Settings contents-list item;
   - §10, row 2, for the test nit.
3. `S/w32/booster/closing4/fix.md`, how the first closing pass worked:
   - its paths and test names;
   - how `index.html` is rebuilt and held equal to a fresh render;
   - how it ran gates without leaving evidence files in the repo, and set the lead's ignored evidence folders aside and back.
4. `S/w31/decisions.md`. Read D1 (group cards open on intent) and the "Never" list.

## Repo

- `/home/user/channel-booster`, branch `mission/w31-round4`, at `10b829a` with a clean tree.
- Commit locally. Never push, open a PR, rebase, amend or force.

## Items, in order

### 1. N-1, a minor regression from `10b829a` (must fix)

**The bug.** `channel-booster/dashboard/template.html` line 1423 has `const moved = (e) => … Math.abs(e.clientX - at[0]) >= 1 || Math.abs(e.clientY - at[1]) >= 1`. On a high-density screen the pointer moves in steps under 1 px. Those steps never count as a move, so a slow approach never opens a hover card.

**The fix.** Compare exactly: `e.clientX !== at[0] || e.clientY !== at[1]`. Keep everything else on that line. Keep the still-pointer protection too: a pointerover with no move at all opens nothing.

**The test.**
- Use the verifier's red/green test, in `S/w32/booster/closing4-verify/fixcheck/n1-test.ts.txt`.
- Add it to `channel-booster/src/dashboard.test.ts`, right after "W32 closing > V4-08, as the capture harness met it".
- See it fail on `10b829a` before you fix anything.

**Also check:** G8's journey u37-rail-still and the V4-08 unit test still pass.

### 2. Settings' contents list under the stuck data-loss line (minor, from round 3's `b4e7661`, WCAG 2.4.11)

**The bug.** It happens with storage blocked, on Settings scrolled down at 1440 and 1024. The stuck data-loss line covers the sticky contents list's "Account" link, and keyboard focus on that link is fully hidden.

**What's there now.**
- `.settings-toc` is `position: sticky; top: 16px` (line 1227).
- `--lost-pad` is set by the ResizeObserver near line 7150 to the stuck line's height plus 20 px while a line shows, and `0px` otherwise.

**The suggested fix.** `.settings-toc { top: max(16px, var(--lost-pad, 0px)) }`. Check it against what `--lost-pad` really measures. If a better rule fixes the family, take it and say why.

**Prove it:**
- focus on every contents link is not obscured, at 1440 and 1024, with storage blocked and working, in both themes;
- 768 and 390, where the list isn't sticky, are unchanged.

**Test:** one that fails before the fix.

### 3. N-9, a test nit (test only)

The V4-30 pin rewrite in `319c643` dropped a bare negative check that still passes. Restore it beside that pin:

```js
expect(template).not.toContain("toast('Read recorded and diagnosed.'")
```

Say in the commit that it restores a dropped check, not a new pin.

## Optional, only if small and safe

Take an item only if it is small, safe within the never-list, and testable. Otherwise leave it and say why.

### 4. N-2: "Make your own play" shows twice

It appears on the plays grid's maker card and in the fold the card opens. Options:
- drop the fold's own summary row while the maker card shows, keeping `#pe-more` and every id;
- or title the card by what it does.

Never remove an action.

### 5. N-8: Review's toast runs past its card

At 1440, Review's toast runs 49 px past its card's right edge. When the control sits at its card's right edge, align an anchored toast's right edge to the control's.

## Don't take

- N-3, N-4, N-5, N-6 and N-7: these are observations or accepted.
- V4-12, V4-15, V4-22 and V4-26.

## Before you finish

**Rebuild.** Rebuild `index.html` the way the repo does. `dashboard.test.ts` holds it equal to a fresh render.

**Run G1, then G8, one at a time:**

```bash
env -u BOOSTER_ALLOW_NONINTERACTIVE_COMMIT nice -n 10 bash S/w31/booster/gates/run-gates.sh W32R4-fix2 1
env -u BOOSTER_ALLOW_NONINTERACTIVE_COMMIT nice -n 10 bash S/w31/booster/gates/run-gates.sh W32R4-fix2 8
```

- Right after each gate, move its `ops/mission/evidence/G<n>-W32R4-fix2-*.txt` out of the repo into `S/w32/booster/closing4b/gates/`. No `G*-W32*` file may be left in or committed to the repo.
- Set the lead's ignored evidence folders aside and put them back exactly as the first closing pass did, with a manifest before and after.
- **Never run G9.** It uses the Desk's launch key.
- **If G8 stalls at t5, rerun it once and report both runs.** G8 has stalled at t5 under heavy load before; that was a renderer stall, not a Desk defect.
- Another agent, the cross-suite critic, may be running browser jobs at the same time. Keep to one browser job at a time yourself.

**Run the rest of the unit tests.** Run all of `dashboard.test.ts`, plus `desk-server.test.ts` if you touched anything it covers.

**Self-check shots.** Take before and after shots of what you changed, at the widths above and in both themes, into `S/w32/booster/closing4b/selfcheck/`.

**Write `S/w32/booster/closing4b/fix.md`:**
- each item with its status, commit, test and evidence;
- the exact commands and their results;
- any new problems you saw.

**Commits:**
- Use `fix(desk): …` or `test(desk): …`. One commit per item is fine.
- A template change carries the rebuilt `index.html`.
- End every message with the two trailer lines:
  ```
  Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
  Claude-Session: https://claude.ai/code/session_01JVnpiUTqZPKEEwBs9azRKX
  ```

**Return** a short structured summary with the new head SHA.

## Rules

- **Never-list:** everything in `round4-rules.md`. In particular:
  - no storage key, format, route, id or `data-human-gate` change;
  - nothing removed or hidden;
  - no test skipped or weakened;
  - `BOOSTER_ALLOW_NONINTERACTIVE_COMMIT` stays untouched.
- **Secrets:** never read, store or log the Desk's launch key or cookie.
- **Processes:** kill only what you start, by PID, never with `pkill -f`.
- **Deleting:** use literal absolute paths or `"${VAR:?}"` forms.
- **Model names:** none in commits, code or notes.
