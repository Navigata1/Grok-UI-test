# RenderBrief: exact-head release review, round-4 cross-suite delta

**Handoff for an OpenAI Codex reviewer.**
- **Prepared:** 2026-11-29, by the author seat. That is Anthropic Claude, the Claude Code session that wrote the nine commits in this delta.
- **Carried by:** the owner, Jon Isaac. He takes this file to Codex and brings the verdict back.
- **What it continues:** `renderbrief-codex-review-f0a6fd8.md`, the packet for the head before this one. This file calls it "the earlier packet". That packet continued `renderbrief-codex-review-493faa9.md`, which this file calls "the first packet". Give Codex all three files.

> **Why this exists.** On 2026-11-29, PR #11 merged and moved `main` from `f0a6fd8` to `5277259`. PR #11 holds the W31 round-4 cross-suite fixes.
> - A verdict binds the exact head it reviewed. So a verdict on `f0a6fd8` can't pass the release gate at `5277259`. That gate is P4-G6, run as `node ops/mission/verify-exact-head-review.mjs`.
> - This packet sets up the review of the new head. The author seat sets the review up and never sits in the reviewer's chair.
>
> **Void on move.** The verdict binds `52772594d7ebd1f5e885f4eae303444727cbdd9a`. The moment the reviewed head changes, the verdict is void, not stale.

---

## 0. Which review to run

The owner picks one path, and the verdict says which.

| Path | When | What Codex reviews | Base for the gate |
|---|---|---|---|
| **A. One full review at `5277259`** | No review has passed at `f0a6fd8`. That includes a review that hasn't started, one that hasn't come back, and one that came back as changes-requested or blocked. | The whole release range, `88db2d2..5277259`. Background comes from the first packet's sections 2 to 5 and the earlier packet's section 5. The head, ladder and open list come from this packet. | `88db2d2f5a1fd8472e0dc8f4f0850c32bdebed18` |
| **B. A delta review on top of an `f0a6fd8` pass** | Codex already approved `f0a6fd8`, on either of the earlier packet's paths. | Only the 10 commits in `f0a6fd8..5277259`, at the head `5277259`. | `f0a6fd89ab79f5bce0e9325cbc9b80089f5aa120` |

**Path A is the simpler one.** It is the only path that leaves one verdict covering the whole release.

**On path B, the record keeps the chain:** the `f0a6fd8` verdict, any `493faa9` verdict it built on, and the delta at `5277259`.

**If no verdict exists yet:**
- **None for `493faa9` and none for `f0a6fd8`:** run path A. The two older packets then serve as background only.
- **A `493faa9` pass, but none at `f0a6fd8`:** path B doesn't apply. The 39 commits in `493faa9..f0a6fd8` would have no review. Run path A.
- **An `f0a6fd8` review still out:** the owner can wait for it and then run path B, or run path A now. Either way, a verdict at `f0a6fd8` can't pass the gate at `5277259` on its own.
- **What the repo records:** at `5277259`, `ops/mission/evidence/` has no `reviews/` folder and no `exact-head-review.json`. So the repository holds no verdict for any head yet.

**Either way:**
- The review runs from a fresh clone of `5277259`.
- The verdict names `5277259`.
- Two reviewers from two families, neither of them Anthropic, are still needed before the gate can pass (section 8).

## 1. The head under review

| | |
|---|---|
| Repository | `https://github.com/Navigata1/renderbrief` (private) |
| Reviewed head | `52772594d7ebd1f5e885f4eae303444727cbdd9a`, branch `main`, the merge of PR #11 on 2026-11-29 at 08:12:41Z |
| Its tree | `8b46721dbda96d5979ff53820d86809db67f43f8`. This is the same tree as the PR's last commit, `397279d`, because `main` didn't move while the PR was open. The PR's first commit, `a913b67`, has `f0a6fd8` as its parent. |
| The delta (path B) | `git diff f0a6fd8...5277259 --stat`: 31 files changed, 754 insertions(+), 77 deletions(-). By area:<br>• `src/`: 21 files, +210 −53. That is 12 CSS files (+91 −26) and 9 TypeScript files (+119 −27).<br>• `tests/`: 10 files, +544 −24. That is 2 browser specs (+429 −5) and 8 unit test files (+115 −19).<br>• no other file. No file is added or removed. |
| Commits in the delta | 10: 9 commits and the merge (`git log --oneline f0a6fd8..5277259`) |
| The full range (path A) | `git diff 88db2d2...5277259 --stat`: 120 files changed, 16689 insertions(+), 1494 deletions(-). It holds 203 commits: 192 commits and 11 merges. |
| CI | • PR #11's run on `397279d` passed: [run 46228255743](https://github.com/Navigata1/renderbrief/actions/runs/46228255743), `verify`, 05:14 to 05:32Z.<br>• The push run on `main` for `5277259` itself: [run 46241517604](https://github.com/Navigata1/renderbrief/actions/runs/46241517604), started 08:12:44Z, still running when this packet was committed. Check its result before the review. |
| Dependencies | Unchanged in the delta. `package.json` and `pnpm-lock.yaml` aren't touched. Nor are `.github/`, `ops/`, `playwright.config.ts`, `vite.config.ts` or `index.html`. |

## 2. Seats, and which code is cross-family for you

**Reviewer seat: OpenAI Codex**, from a fresh clone. It has no access to the author's session, notes or reasoning, and needs none.

**Author seat: Anthropic Claude.**
- Nine of the ten commits in the delta are authored as `Claude <noreply@anthropic.com>` and carry `Co-Authored-By: Claude …`.
- The merge, `5277259`, is under the owner's identity, committed by GitHub. It carries no Claude trailer, like the merges of PRs #6, #7 and #8. Its tree is the same as `397279d`'s, so it adds no code of its own.
- **So all the code in the delta is cross-family for you.**

**On path A**, the cross-family ranges are the earlier packet's, with the second range extended to the new head:
- `88db2d2..64690cb`;
- `bc35a00..5277259`.

The owner-identity ranges are `..88db2d2` and `64690cb..bc35a00`. Mark findings in them `same-family?`, as before.

**Rechecked at this head** with `git log`, `git rev-list --count` and a count of the Claude trailer:
- `..88db2d2`: 4 commits, all under the owner's identity, none with the trailer.
- `88db2d2..64690cb`: 51 commits. 50 are by Claude with the trailer, plus the owner's merge of PR #1.
- `64690cb..bc35a00`: 9 commits, all under the owner's identity, none with the trailer.
- `bc35a00..5277259`: 143 commits. 138 are by Claude. 139 carry the trailer, because the PR #9 merge `f0a6fd8` carries it under the owner's identity. The four owner merges without it are PRs #6, #7, #8 and #11.

## 3. Get the code (a fresh clone only)

```bash
git clone https://github.com/Navigata1/renderbrief.git rb-review && cd rb-review
git checkout --detach 52772594d7ebd1f5e885f4eae303444727cbdd9a
test "$(git rev-parse HEAD)" = "52772594d7ebd1f5e885f4eae303444727cbdd9a" && test -z "$(git status --porcelain)" && echo "clean exact head"
git rev-parse 'HEAD^{tree}'   # must print 8b46721dbda96d5979ff53820d86809db67f43f8
```

Never review from someone else's working tree, from a worktree, or from a copy prepared for you. The clone is part of the independence claim.

## 4. Recompute the evidence (the verification ladder)

**What you need:**
- Node 22;
- pnpm 11.1.2, as CI uses;
- a Chromium-family browser;
- port 4173 kept free. The browser suite serves the built `dist/` there, and `playwright.config.ts` sets `reuseExistingServer: true`, so it reuses anything already listening.

```bash
npm install --global pnpm@11.1.2
pnpm install --frozen-lockfile
pnpm lint && pnpm typecheck && pnpm test && pnpm build
pnpm exec playwright install --with-deps chrome   # as CI does; or point RENDERBRIEF_CHROMIUM_PATH at a local Chromium
pnpm test:e2e                                # desktop-1440, tablet-768, mobile-375
pnpm audit --prod
node ops/mission/verify-evidence.mjs && node ops/mission/verify-state.mjs && node ops/mission/verify-no-secrets.mjs
```

**Every command still exists at this head:**
- `package.json` has the scripts `lint`, `typecheck`, `test`, `build` and `test:e2e`, and `@playwright/test` is a dev dependency.
- `ops/mission/` holds `verify-evidence.mjs`, `verify-state.mjs`, `verify-no-secrets.mjs` and `verify-exact-head-review.mjs`.
- `.github/workflows/verify.yml` is unchanged in the delta. It still runs these steps, with a 30-minute timeout.

**How these results were recorded:**
- **Who and when:** the author seat, while preparing this packet, on 2026-11-29.
- **Where:** a fresh clone at exactly `5277259`, detached. Its `origin` pointed at GitHub, and `main` was fetched from there. Its `git status` was empty before and after.
- **How:** with `CI=true`, under `nice -n 10`, on Node 22.23.5. The machine's own pnpm is 10.28.0, so pnpm 11.1.2 was installed in a scratch folder and put first on `PATH`.
- **What this packet ran:** only the cheap steps, install, lint, typecheck and the unit tests. The build, the browser suite, both audits and the `ops/mission/` scripts were not run.

Recompute them; don't take them on trust.

| Step | At `5277259` (this packet) | At `f0a6fd8` (earlier packet, recorded at `75c833c`) |
|---|---|---|
| `pnpm install --frozen-lockfile` | "Done in 2.3s using pnpm v11.1.2"; exit 0 | not recorded |
| `pnpm lint` (`eslint . --max-warnings 0`) | exit 0, in 12 s | exit 0 |
| `pnpm typecheck` | exit 0, in 9 s | exit 0 |
| `pnpm test` | 44 of 44 test files and 386 of 386 tests passed, in 61 s; exit 0 | 44 files, 382 tests |
| `pnpm build` | not run | JS 452.12 kB (138.10 kB gzip), CSS 135.79 kB (28.83 kB gzip) |
| `pnpm test:e2e` | not run. `397279d`'s message claims 393 passed on a local Chromium. | 363 passed |
| `pnpm audit --prod` | not run | "No known vulnerabilities found" |
| `node ops/mission/verify-evidence.mjs` | not run | 11 PASS lines, ending "PASS 8 required evidence and blueprint artifacts readable" |
| `node ops/mission/verify-state.mjs` | not run | "PASS mission state is coherent (6 phases, 21 tasks, 16 gates)" |
| `node ops/mission/verify-no-secrets.mjs` | not run | "PASS no credential-shaped values found in 191 text files (88 binary files identified and skipped)" |
| `node ops/mission/verify-exact-head-review.mjs` | not run. It can't pass yet: `ops/mission/evidence/exact-head-review.json` doesn't exist at this head. | same |

**Notes on the ladder:**
- The unit count, 386, is four more than the earlier packet's 382. It matches the count `397279d`'s message claims.
- **The full `pnpm audit`** (which CI doesn't run) wasn't rerun. No dependency changed. New advisories may have been published since the first packet, so rerun it if you want a current count.

## 5. What to review: two axes, kept apart

Report the two axes separately. Don't merge them or rank across them; a change can pass one and fail the other.

**Standards:**
- **Normative:** `CODING_STANDARDS.md` and `iron_canvas_output/gauntlet-brief.md`.
- **Plus the smell baseline below.** Each entry is a labelled heuristic, never a hard violation, and a documented repo standard overrides it. Skip anything lint or typecheck already enforces.

  - **Mysterious Name.** A name that doesn't reveal what it does or holds. Rename it; if no honest name comes, the design is murky.
  - **Duplicated Code.** The same logic shape in more than one hunk or file. Extract the shape and call it from both.
  - **Feature Envy.** A method reaching into another object's data more than its own. Move it onto the data it envies.
  - **Data Clumps.** The same few fields or parameters keep travelling together. Bundle them into one type.
  - **Primitive Obsession.** A primitive standing in for a domain concept. Give the concept its own small type.
  - **Repeated Switches.** The same switch or if-cascade on one type recurs. Use polymorphism, or one shared map.
  - **Shotgun Surgery.** One logical change forces scattered edits. Gather what changes together into one module.
  - **Divergent Change.** One module edited for several unrelated reasons. Split it so each part changes for one reason.
  - **Speculative Generality.** An abstraction, parameter or hook for a need the spec doesn't have. Delete it, and inline until a real need shows.
  - **Message Chains.** Long `a.b().c().d()` navigation. Hide the walk behind one method on the first object.
  - **Middle Man.** A class or function that mostly just delegates. Cut it and call the real target.
  - **Refused Bequest.** A subclass ignoring most of what it inherits. Drop the inheritance and use composition.

**Spec:**
- **Normative:** `PRODUCT_SPEC.md`.
- **Context:**
  - the blueprint in `docs/`;
  - `ops/mission/state.json`;
  - `ops/mission/journal.md`.
- **Decisions:** the first packet's section 5 lists the decisions the W30 and W31 work implements, among them "one look" and the brand pages' own components. They're context, not a defence.
- **The lead's round-4 cross-suite rulings of 2026-11-02.** The commits cite them. The suite spec they amend isn't in this repository, so here is what they say. They're context, not a defence.
  - **SX-34 is a major.** Any link that opens a new tab ends its accessible name with " (new tab)". Each Apps card row is named "Open <App> (new tab)". The row that opens the Lab for the Desk keeps its visible words, "Open from the Lab", and is named "Open from the Lab: Channel Booster (new tab)". This is an exception to "a tested accessible name stays". Each pin is rewritten in the same commit, and no visible word changes.
  - **SX-36.** A hover card opens when the pointer moves on its trigger. A pointerover caused by the page moving under a still pointer opens nothing. A slow move in sub-pixel steps still counts as a move.
  - **SX-41.** Prose runs at most about 90 characters a line. That is 66ch in Manrope.

### What the delta does, by the author's account (check it)

The commit messages say, commit by commit, what changed and why. Each one also names its test, and every test pin it rewrote. This packet was written from the commits and the diff. It doesn't draw on the PR #11 description (https://github.com/Navigata1/renderbrief/pull/11).

The items are the round-4 cross-suite findings that apply to RenderBrief, plus one must-fix from the lead. SX-35, SX-42, SX-43 and SX-44 have no commit here.

**200 % text: nothing past the window.** Commit `a913b67`, SX-38. CSS, plus one new browser test.
- With every font doubled, four pages scrolled sideways: Projects, the Showcase and Settings at 390, and Identity at 768. The story page clipped controls instead.
- Rows now wrap by their content where their words can't share the width:
  - the brand header and the Showcase's phone header;
  - the brand footer's links;
  - Identity's two lockup specimens;
  - the Projects filters;
  - Settings' cards, and the build hash chip as a last resort;
  - the stage's labels;
  - the film ruler's marks.
- At 100 % text, the commit says all six routes render as before.

**The icon rail at 200 % text.** Commit `7325142`, SX-39. CSS, plus one new browser test.
- From 761 to 1099 px, the rail's track is now `minmax(--rail-w, min-content)`.
- At 200 % text it widens, so every label stays inside its pill. At 100 % text it keeps 88 and 208 px.

**Hover on a move.** Commit `99a6809`, SX-36.
- A card used to open on `pointerover`. A scroll or a page change also sends that under a still pointer.
- The hover store now keeps the last `pointermove` position. A `pointerover` at that very position waits for the pointer's next move on the trigger. Any change of position counts as a move, even one under 1 px.
- ActionTip, on Projects' Duplicate and Archive, follows the same rule.
- A `pointermove` listener is added. It is installed once and removed on unmount.
- Touch, focus, Escape and the close delay are unchanged, by the commit's account.

**The Apps card at 200 % text.** Commit `5629c84`, SX-37.
- `placeCard` (`src/ui/hint/place.ts`) can now return a `height`. A card the clamp would put over its own trigger opens on the roomier side instead. It is capped to that room and scrolls inside.
- Where neither side has 120 px, the card is clamped as before.
- The rule is in `placeCard`, so it applies to every hover card.
- A command chip and its Copy wrap as one unit. The command breaks between its words instead of ending in an ellipsis.

**New-tab names.** Commit `993852c`, SX-34.
- Every new-tab link's accessible name now ends " (new tab)" instead of " (opens in a new tab)". That covers the Apps card, Settings' Connections Open, and the palette's other-app row.
- The Booster row is now "Open from the Lab: Channel Booster (new tab)". It no longer says "from the Lab" twice.
- The four provider documentation links, in Settings and Studio's Prompt pack, gain an `aria-label` with their words and " (new tab)".
- No visible word changes, by the commit's account. A new unit test checks every new-tab link on every page, card and palette.

**The prose measure.** Commit `534b5fd`, SX-41.
- The page heads' purpose lines and Studio's variant directions move from a 72ch cap to the shared `--notice-measure`, 66ch.
- The token's comment in `kit.css` now says it is the suite's measure.

**The storage chip at 200 % text.** Commit `6808df3`, SX-40. CSS, plus one new browser test.
- Without a project (Projects, Settings), the header's bar keeps row 1 down to a 34em step, where the step was 48em.
- With a project (Studio), the bar still takes row 2 under 48em.

**Focus after a page change.** Commit `042ac91`, SX-45.
- Route focus now goes to the page's first `h1` that isn't inside `[hidden]`. It gets `tabindex="-1"` and is focused with `preventScroll`.
- A page without an `h1` falls back to its main region. A section item still focuses its section.

**The truth label kept whole.** Commit `397279d`, the lead's must-fix.
- "Sample concept art" is the scene player's truth label. It says the frame is a sample, not a render. At 200 % text it read "SAMPLE C…".
- Now it never ends in an ellipsis or loses a word. It breaks only between its words. "Director's view" gives way first.
- Where no layout keeps it on the frame and clear of the play button, the player sets `data-slate-topline="across"`. The label then takes the top of the whole stage, where it may cross the frame's edge.
- A second `ResizeObserver` watches the label. When the text size changes, the words are laid out again a frame later.
- At 100 % text, the commit says 56 of 56 shots render as before.

### Where the author seat sees the most risk in the delta

This is a pointer, not a limit. Find your own issues.

- **Refusals, confirms, `data-human-gate`, CSP and headers.**
  - **What the diff shows:** a grep of the changed lines found one match only. The grep looked for those words and for warning, data-loss, live-region and storage words. The match is a test line that blocks `localStorage` to test the storage chip. A grep can miss a refusal that doesn't use the word, so read the hunks yourself.
  - **CSP:** `git grep` finds no `Content-Security-Policy` or `http-equiv` anywhere in the tree at this head.
  - **Nearby code:** three touched files hold confirms or the human-gate style: `SettingsPage.tsx`, `StudioPage.tsx` and `kit.css`. Their hunks change only link names and a comment.
  - **"Header" in the commits** means the page's top bar, not an HTTP header.
  - **Check:** that no layout change at 200 % text pushes a refusal, warning or data-loss line off screen, under another element, or out of reach.
- **The truth label.** Commit: `397279d`.
  - **Why it matters:** the commit says the never-list treats hiding this disclosure like hiding a warning.
  - **Check:**
    - that the label is never cut, covered or hidden, at any ratio, width or text size;
    - that "across" keeps it readable and doesn't cover a control;
    - that the second observer and its animation frame are cancelled on unmount and can't feed back into a loop.
- **Focus after a page change.** Commit: `042ac91`.
  - **Check:**
    - that focus never lands on a hidden or wrong `h1`;
    - that it never takes focus from an open confirm or dialog;
    - that a refusal or warning at the top of a page is still reached and said.
- **Hover cards.** Commits: `99a6809` and `5629c84`.
  - **What changed:** the open rule for every card and tip, and where every card is placed.
  - **Check:**
    - that a tip on Duplicate or Archive can't hide, delay or set off the action;
    - that the keyboard, touch and Escape paths didn't change;
    - that a card capped by the new `height` keeps all its content in reach, by scroll and by keyboard;
    - that no card covers its own trigger.
- **Tests that changed rather than grew.** Every pin below is named in its commit. 24 lines are removed across `tests/`, and they are these pins plus import lines.
  - **`993852c`, SX-34:** the old new-tab names moved to the new ones.
    - `tests/ui/label-in-name.test.tsx`: the Booster row, and the palette's other-app row;
    - `tests/ui/app-shell.test.tsx`: the Lab row and the Booster row;
    - `tests/ui/settings-page.test.tsx`: Connections Open;
    - `tests/e2e/shell.spec.ts`: the Apps card's rows, with the Booster row added to the loop;
    - `tests/e2e/visual-bar.spec.ts`: the Apps card link focused after Enter.
  - **`5629c84`, SX-37:** in `tests/ui/place.test.ts`, "clamps a card that fits neither below nor above inside the viewport" became "opens a card that fits neither below nor above on the roomier side, as tall as that room, never over its trigger". The clamp keeps its own case in "clamps a card inside the viewport when neither side of its trigger has 120 px".
  - **`99a6809`, SX-36:**
    - in `tests/ui/hint.test.tsx`, the listener count goes from 5 to 6, adding `pointermove`;
    - in `tests/ui/projects-page.test.tsx`, the two hovers now come from distinct positions. The commit says the assertions are unchanged.
  - **`042ac91`, SX-45:** focus on the main region became focus on the `h1`, in:
    - `tests/ui/app-surfaces.test.tsx`;
    - `tests/ui/command-palette.test.tsx`;
    - `tests/e2e/visual-bar.spec.ts`, the palette test.
  - **Check:** that no pin moved further than its change, and that none was weakened. The author's claim is that nothing was skipped, removed or weakened.

### What the author already knows is open

So you can tell known issues from new ones. Report them anyway if you disagree with how they were judged.

- **This review.** P4-G6 is pending and not claimed.
- **The gate itself.** The first packet's section 8 describes the snag: evidence kept in git can't pass `verify-exact-head-review.mjs`. It is unchanged. `ops/` isn't touched in the delta, and the gate script's last change is still `a69117b`. The owner hasn't chosen between the two ways yet.
- **Development dependencies.** These are unchanged:
  - the full `pnpm audit` advisories in development tooling;
  - the unmerged owner branch `codex/renderbrief-locked-dev-refresh-20261014` (`9613c69`). It still isn't an ancestor of `5277259`.
- **Fixed in this delta, from the earlier packet's open list and its later-work note.** Check that each is really fixed:
  - at 200 % text, four routes scrolled sideways at 390 and 768 (`a913b67`);
  - the one Apps card name the earlier packet said a cross-app pass might align (`993852c`).
- **Not named by any commit here,** so treat them as still open:
  - at 200 % text on `/settings` at 390, two inline links' boxes cross;
  - in the Showcase's wide comment layout at 1.75× and 2× text, Use current frame wraps onto two or three lines at some widths;
  - the earlier packet's "still open, by decision" items and the small behaviours its verifier noted.
- **"Director's view" may still give way.** `397279d` keeps only the truth label whole. The other topline label can shrink, by design.
- **One timing-sensitive unit test.** `042ac91`'s message says "drops a field from the verdict as soon as typing rests" once missed its 400 ms wait under load. It passed in this packet's run.
- **The browser suite at this head** wasn't run for this packet. Only the commit message's claim, 393 passed, stands behind it.

## 6. The brief to give Codex (paste the one for your path)

**Path A, the full review:**

```text
You are an independent code reviewer from a different model family than the code's author. Review the repository
Navigata1/renderbrief at exactly commit 52772594d7ebd1f5e885f4eae303444727cbdd9a (tree 8b46721dbda96d5979ff53820d86809db67f43f8), from a fresh clone, following
sections 3 and 4 of the handoff file renderbrief-codex-review-5277259.md. Review the whole range 88db2d2..5277259;
renderbrief-codex-review-493faa9.md sections 2 to 5 give the background, renderbrief-codex-review-f0a6fd8.md section 5
covers 493faa9..f0a6fd8, and the newest file's section 5 covers the last 10 commits. Recompute the verification
ladder yourself and report what you actually saw.

Review broadly and find your own issues; nobody is steering you to an answer. Work extremely hard: surface every
critical or serious issue (security, data loss, a gate or approval that can be bypassed, wrong domain behaviour,
broken accessibility, a claim the code doesn't keep), then the lesser ones.

Keep two axes separate and do not rank across them:
- Standards: where the code violates CODING_STANDARDS.md or iron_canvas_output/gauntlet-brief.md (cite the rule),
  and any smell from the baseline in section 5 (name it, quote the hunk). Mark hard violations apart from judgement
  calls. Skip what lint or typecheck already enforces.
- Spec: against PRODUCT_SPEC.md, (a) required behaviour that is missing or partial, (b) behaviour not asked for,
  (c) behaviour that looks implemented but is wrong. Quote the spec line for each.

For every finding give file:line at 5277259, severity (blocker / major / minor / polish), what fails and how to
reproduce it. Mark findings in commits not authored by Anthropic Claude (section 2 of any of the three files) as
"same-family?".

Answer in the verdict template in section 7 of renderbrief-codex-review-5277259.md, then fill in the JSON block.
Disposition "approve" only if no blocker or major finding remains on either axis.
```

**Path B, the delta review:**

```text
You are an independent code reviewer from a different model family than the code's author. Review the repository
Navigata1/renderbrief at exactly commit 52772594d7ebd1f5e885f4eae303444727cbdd9a (tree 8b46721dbda96d5979ff53820d86809db67f43f8), from a fresh clone, following
sections 3 and 4 of the handoff file renderbrief-codex-review-5277259.md. Review the 10 commits in f0a6fd8..5277259,
the work after a head that was already reviewed: git diff f0a6fd8...5277259 and git log f0a6fd8..5277259. Read
the code around each change as far as you need to judge it. Recompute the verification ladder yourself and report
what you actually saw.

Review broadly and find your own issues; nobody is steering you to an answer. Work extremely hard: surface every
critical or serious issue (security, data loss, a gate or approval that can be bypassed, wrong domain behaviour,
broken accessibility, a claim the code doesn't keep), then the lesser ones.

Keep two axes separate and do not rank across them:
- Standards: where the delta violates CODING_STANDARDS.md or iron_canvas_output/gauntlet-brief.md (cite the rule),
  and any smell from the baseline in section 5 (name it, quote the hunk). Mark hard violations apart from judgement
  calls. Skip what lint or typecheck already enforces.
- Spec: against PRODUCT_SPEC.md, (a) required behaviour that is missing or partial, (b) behaviour not asked for,
  (c) behaviour that looks implemented but is wrong. Quote the spec line for each.

For every finding give file:line at 5277259, severity (blocker / major / minor / polish), what fails and how to
reproduce it. Every code change in this range is by Anthropic Claude (the merge commit adds none), so every
finding is cross-family.

Answer in the verdict template in section 7 of renderbrief-codex-review-5277259.md, then fill in the JSON block.
Disposition "approve" only if no blocker or major finding remains on either axis.
```

## 7. What to bring back

1. **Codex's full verdict**, unedited, in this exact shape. Fill the Base, the ranges and the Recompute lines in for your path.

```text
# VERDICT — RenderBrief release candidate
Reviewed head:  52772594d7ebd1f5e885f4eae303444727cbdd9a          # binds this verdict; void the moment HEAD moves
Path:           A (full, 88db2d2..5277259) | B (delta, f0a6fd8..5277259, on top of an f0a6fd8 pass)
Base:           88db2d2f5a1fd8472e0dc8f4f0850c32bdebed18 (A) | f0a6fd89ab79f5bce0e9325cbc9b80089f5aa120 (B)
Author seat:    Anthropic Claude (Claude Code)    # cross-family ranges: A: 88db2d2..64690cb, bc35a00..5277259; B: f0a6fd8..5277259
Reviewer seat:  OpenAI Codex (<model and version as shown>)   # a different family, fresh clone
Disposition:    approve | changes-requested | blocked

## Ladder (recomputed)
<each command and its result line>

## Standards
<findings, each with file:line, severity, hard violation or judgement call>
Worst finding (Standards): <one line, or "none">

## Spec
<findings, each with the spec line quoted, file:line, severity>
Worst finding (Spec): <one line, or "none">

## Recompute
Diff:  git diff <base>...5277259
Log:   git log <base>..5277259 --oneline
Anyone who trusts none of the above can recompute every finding from these two commands.

VOID-ON-MOVE: this verdict binds 52772594d7ebd1f5e885f4eae303444727cbdd9a. It is void — not stale, void — the instant HEAD moves.
```

2. **This JSON block, filled in by Codex.** The author seat adds the artifact digests when it records the verdict.

```json
{
  "head": "52772594d7ebd1f5e885f4eae303444727cbdd9a",
  "tree": "8b46721dbda96d5979ff53820d86809db67f43f8",
  "base": "<88db2d2f5a1fd8472e0dc8f4f0850c32bdebed18 for path A, f0a6fd89ab79f5bce0e9325cbc9b80089f5aa120 for path B>",
  "path": "A | B",
  "verdict": "pass | changes-requested | blocked",
  "reviewers": ["OpenAI Codex <model and version as shown>"],
  "reviewerFamilies": ["OpenAI"],
  "authorFamily": "Anthropic",
  "reviewedAt": "<ISO 8601 time the review finished>",
  "crossFamilyRanges": ["<A: 88db2d2..64690cb and bc35a00..5277259; B: f0a6fd8..5277259>"],
  "priorVerdict": "<B only: the f0a6fd8 verdict's file name; omit on path A>",
  "artifacts": []
}
```

   - `"verdict": "pass"` means the disposition is approve. The repo's gate accepts only `pass`.
   - The gate reads `head`, `tree`, `base`, `verdict`, `reviewers`, `reviewerFamilies`, `authorFamily`, `reviewedAt` and `artifacts`, and ignores the other fields.
   - **On path B the gate still passes on this file alone:** `f0a6fd8` is an ancestor of `5277259`, and the diff isn't empty. The `f0a6fd8` verdict is kept beside it as a record.
   - **Checked against `ops/mission/verify-exact-head-review.mjs` at `5277259`.** The script is unchanged since `a69117b`. It fails unless all of these hold:
     - `head` and `tree` equal `git rev-parse HEAD` and `HEAD^{tree}`;
     - `verdict` is exactly `pass`;
     - `git status --porcelain` is empty;
     - `reviewers` holds at least 2 unique entries;
     - `reviewerFamilies` holds at least 2 distinct entries, and `authorFamily` isn't one of them. The script checks this only when `authorFamily` is set, so the block keeps it;
     - `reviewedAt` is present;
     - `base` resolves, is an ancestor of `HEAD`, and `git diff <base>...HEAD` isn't empty;
     - `artifacts` holds at least 2 entries. Each `path` resolves inside the repository, and each file is non-empty and matches its `sha256`.

3. **Optional but useful:** Codex's log of the commands it ran and their output, as a text file. It becomes the second review artifact.

## 8. What happens when you bring it back

This is the same as the earlier packet's section 8, with the new head.

**Recording.**
- The author seat records the verdict word for word and never edits the reviewer's text.
- The verdict, this packet and, on path B, the `f0a6fd8` verdict and any verdict under it are saved under `ops/mission/evidence/reviews/` with their SHA-256 digests.
- `ops/mission/evidence/exact-head-review.json` is written from the JSON block.

**Fixes.**
- Every changes-requested or blocked finding goes back to the author seat.
- Fixes land as new commits, and the re-review binds the new head through a short delta packet from `5277259`.

**The second reviewer.**
- The gate passes only with the verdict `pass` and at least two independent reviewers from two families, neither of them Anthropic. Codex is one.
- The second can be another model family, given this same file, or a named human reviewer.
- Until both are recorded with a pass at the same head, P4-G6 stays pending and nothing claims it.

**The gate's snag.** This is unchanged:
- Committing the evidence moves `HEAD`, and leaving it uncommitted dirties the worktree.
- The owner still chooses between the first packet's two ways:
  1. run the gate on a fresh checkout of exactly `5277259`, with the evidence in that clone's `.git/info/exclude`;
  2. approve a gate change that accepts an evidence-only commit on top of the reviewed head.
- The author seat makes neither choice on its own. If you, the reviewer, think the gate itself is wrong, report that as a finding.

**Later work.** Work after `5277259` isn't part of this review. A delta packet from `5277259` will cover any, and this verdict says nothing about it.

## 9. Evidence: the commands behind this packet's numbers

Every number above comes from these commands, run on 2026-11-29 in the fresh clone described in section 4.

**The clone and the head:**

```bash
git clone /home/user/renderbrief rb && cd rb      # a local checkout; origin is then set to GitHub
git remote set-url origin https://github.com/Navigata1/renderbrief.git
git fetch origin main                            # printed: f0a6fd8..5277259  main -> origin/main
git checkout --detach 52772594d7ebd1f5e885f4eae303444727cbdd9a
git rev-parse HEAD origin/main 'HEAD^{tree}'     # 5277259…, 5277259…, 8b46721…
git status --porcelain                           # empty
git log -1 --format='%H%n%P%n%an%n%cn%n%B' HEAD  # parents f0a6fd8 and 397279d; owner identity; committer GitHub
TZ=UTC git log -1 --format=%cd --date=iso-strict-local 5277259   # 2026-11-29T08:12:41+00:00
git rev-parse '397279d^{tree}'                   # 8b46721…, the head's tree
git log --format='%h %p' --first-parent 397279d -10   # a913b67's parent is f0a6fd8
```

**The delta and the full range:**

```bash
git diff f0a6fd8...5277259 --stat                # 31 files, +754 −77
git diff f0a6fd8...5277259 --numstat             # summed by area with awk
git diff --diff-filter=AD --name-status f0a6fd8...5277259   # empty: no file added or removed
git log --format='%h %an %s%n%b' f0a6fd8..5277259
git rev-list --count f0a6fd8..5277259            # 10; --merges: 1
git diff 88db2d2...5277259 --shortstat           # 120 files, +16689 −1494
git rev-list --count 88db2d2..5277259            # 203; --merges: 11
git diff 88db2d2...f0a6fd8 --shortstat; git rev-list --count 88db2d2..f0a6fd8   # 120, +16009 −1491; 193
git diff 493faa9...f0a6fd8 --shortstat; git rev-list --count 493faa9..f0a6fd8   # 51, +2211 −278; 39
git merge-base --is-ancestor <base> 5277259      # true for 88db2d2, 493faa9 and f0a6fd8
```

The two `...f0a6fd8` lines reproduce the earlier packet's numbers.

**Dependencies and untouched files:**

```bash
git diff --quiet f0a6fd8 5277259 -- package.json pnpm-lock.yaml && echo unchanged   # unchanged
git diff --name-only f0a6fd8...5277259 -- .github ops playwright.config.ts vite.config.ts index.html   # empty
```

**The ranges in section 2:**

```bash
git rev-list --count <range>; git rev-list --count --merges <range>
git log --format='%an' <range> | sort | uniq -c
git log --format='%B' <commit> | grep -c 'Co-Authored-By: Claude'   # per commit, counted per range
# ranges: ..88db2d2, 88db2d2..64690cb, 64690cb..bc35a00, bc35a00..f0a6fd8, f0a6fd8..5277259, bc35a00..5277259
```

**The risk pointers in section 5:**

```bash
git diff -U0 f0a6fd8...5277259 | grep -E '^[+-]' \
  | grep -iE 'refus|confirm|human-gate|data-human|csp|content-security|http-equiv|_headers|warning|data-loss|role="alert"|role="status"|aria-live|innerHTML|fetch\(|localStorage|navigate\('
                                                 # one line: a test that blocks localStorage
git grep -niE 'content-security-policy|http-equiv' 5277259   # nothing
git diff f0a6fd8...5277259 -- tests | grep -E '^-[^-]'       # the 24 removed test lines
git merge-base --is-ancestor 9613c69 5277259     # false: the dev-refresh branch isn't in the head
ls ops/mission/evidence/                          # no reviews/ and no exact-head-review.json
```

**The ladder in section 4:**

```bash
npm install --prefix <scratch>/tools pnpm@11.1.2  # pnpm 11.1.2 in a scratch folder, first on PATH
export CI=true
nice -n 10 pnpm install --frozen-lockfile         # Done in 2.3s using pnpm v11.1.2
nice -n 10 pnpm lint                              # exit 0
nice -n 10 pnpm typecheck                         # exit 0
nice -n 10 pnpm test                              # 44 files, 386 tests passed
git status --porcelain                            # empty after the run
```
