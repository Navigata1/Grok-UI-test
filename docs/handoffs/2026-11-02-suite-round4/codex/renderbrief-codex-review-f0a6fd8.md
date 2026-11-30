# RenderBrief: exact-head release review, round-4 delta

**Handoff for an OpenAI Codex reviewer.**
- **Prepared:** 2026-11-02, by the author seat. That is Anthropic Claude, the Claude Code session that wrote every commit in this delta.
- **Carried by:** the owner, Jon Isaac. He takes this file to Codex and brings the verdict back.
- **What it continues:** `renderbrief-codex-review-493faa9.md`, the packet for the head before this one. This file calls it "the earlier packet". Give Codex both files.

> **Why this exists.** On 2026-11-02, PR #9 merged and moved `main` from `493faa9` to `f0a6fd8`.
> - A verdict binds the exact head it reviewed. So a verdict on `493faa9` can't pass the release gate at `f0a6fd8`. That gate is P4-G6, run as `node ops/mission/verify-exact-head-review.mjs`.
> - This packet sets up the review of the new head. The author seat sets the review up and never sits in the reviewer's chair.
>
> **Void on move.** The verdict binds `f0a6fd89ab79f5bce0e9325cbc9b80089f5aa120`. The moment the reviewed head changes, the verdict is void, not stale.

---

## 0. Which review to run

The owner picks one path, and the verdict says which.

| Path | When | What Codex reviews | Base for the gate |
|---|---|---|---|
| **A. One full review at `f0a6fd8`** | The `493faa9` review hasn't started or hasn't come back. Also when it came back as changes-requested or blocked. | The whole release range, `88db2d2..f0a6fd8`. Background comes from the earlier packet's sections 2 to 5, and the head, ladder and open list come from this packet. | `88db2d2f5a1fd8472e0dc8f4f0850c32bdebed18` |
| **B. A delta review on top of a `493faa9` pass** | Codex already approved `493faa9`. | Only the 39 commits in `493faa9..f0a6fd8`, at the head `f0a6fd8`. | `493faa96d57d2c94719e01b8ae7fd34c62f4cc55` |

**Path A is the simpler one.** It is the only path that leaves one verdict covering the whole release.

**On path B, the record keeps both verdicts:** the full one at `493faa9` and the delta at `f0a6fd8`.

**Either way:**
- The review runs from a fresh clone of `f0a6fd8`.
- The verdict names `f0a6fd8`.
- Two reviewers from two families, neither of them Anthropic, are still needed before the gate can pass (section 8).

## 1. The head under review

| | |
|---|---|
| Repository | `https://github.com/Navigata1/renderbrief` (private) |
| Reviewed head | `f0a6fd89ab79f5bce0e9325cbc9b80089f5aa120`, branch `main`, the merge of PR #9 on 2026-11-02 |
| Its tree | `22fed8027c3cd73030e8abe8ed06c7b9931b603b`. This is the same tree as the PR's last commit, `75c833c`, because `main` didn't move while the PR was open. |
| The delta (path B) | `git diff 493faa9...f0a6fd8 --stat`: 51 files changed, 2211 insertions(+), 278 deletions(-). By area:<br>• `src/`: 28 files, +640 −232<br>• `tests/`: 21 files, +1567 −44<br>• two other files, `.github/workflows/verify.yml` and `README.md` |
| Commits in the delta | 39: 38 commits and the merge (`git log --oneline 493faa9..f0a6fd8`) |
| The full range (path A) | `git diff 88db2d2...f0a6fd8 --stat`: 120 files changed, 16009 insertions(+), 1491 deletions(-). It holds 193 commits: 183 commits and 10 merges. |
| CI | • PR #9's run on `75c833c` passed: [run 41420081441](https://github.com/Navigata1/renderbrief/actions/runs/41420081441), `verify`, 09:22 to 09:42Z.<br>• The push run on `main` for `f0a6fd8` itself also passed: [run 41428533465](https://github.com/Navigata1/renderbrief/actions/runs/41428533465), 10:24:18 to 10:46:25Z. |
| Dependencies | Unchanged in the delta. `package.json` and `pnpm-lock.yaml` aren't touched. |

## 2. Seats, and which code is cross-family for you

**Reviewer seat: OpenAI Codex**, from a fresh clone. It has no access to the author's session, notes or reasoning, and needs none.

**Author seat: Anthropic Claude.** Every commit in the delta carries `Co-Authored-By: Claude …`, the merge included. The author seat merged PR #9 through the GitHub API under the owner's account, with the trailer in the merge message. **So the whole delta is cross-family for you.**

**On path A**, the cross-family ranges are the earlier packet's section 2, with its second range extended to the new head:
- `88db2d2..64690cb`;
- `bc35a00..f0a6fd8`.

The owner-identity ranges are `..88db2d2` and `64690cb..bc35a00`. Mark findings in them `same-family?`, as before.

## 3. Get the code (a fresh clone only)

```bash
git clone https://github.com/Navigata1/renderbrief.git rb-review && cd rb-review
git checkout --detach f0a6fd89ab79f5bce0e9325cbc9b80089f5aa120
test "$(git rev-parse HEAD)" = "f0a6fd89ab79f5bce0e9325cbc9b80089f5aa120" && test -z "$(git status --porcelain)" && echo "clean exact head"
git rev-parse 'HEAD^{tree}'   # must print 22fed8027c3cd73030e8abe8ed06c7b9931b603b
```

Never review from someone else's working tree, from a worktree, or from a copy prepared for you. The clone is part of the independence claim.

## 4. Recompute the evidence (the verification ladder)

**What you need:**
- Node 22;
- pnpm 11.1.2, as CI uses;
- a Chromium-family browser;
- port 4173 kept free, because the browser suite serves the built `dist/` there and reuses anything already listening.

```bash
npm install --global pnpm@11.1.2
pnpm install --frozen-lockfile
pnpm lint && pnpm typecheck && pnpm test && pnpm build
pnpm exec playwright install --with-deps chrome   # as CI does; or point RENDERBRIEF_CHROMIUM_PATH at a local Chromium
pnpm test:e2e                                # desktop-1440, tablet-768, mobile-375
pnpm audit --prod
node ops/mission/verify-evidence.mjs && node ops/mission/verify-state.mjs && node ops/mission/verify-no-secrets.mjs
```

**How these results were recorded:**
- **Who and when:** the author seat's verifier, on 2026-11-02.
- **Where:** at `75c833c`, which has the same tree as `f0a6fd8`, in the repository checkout. Its `git status` was empty before and after.
- **How:** with `CI=1` and a local Chromium build. CI uses Google Chrome instead.

Recompute them; don't take them on trust.

| Step | Recorded at `75c833c` | At `493faa9` (earlier packet) |
|---|---|---|
| `pnpm lint` (`eslint . --max-warnings 0`) | exit 0 | same |
| `pnpm typecheck` | exit 0 | same |
| `pnpm test` | 44 test files, 382 tests passed; exit 0 | 42 files, 342 tests |
| `pnpm build` | JS 452.12 kB (138.10 kB gzip), CSS 135.79 kB (28.83 kB gzip); exit 0 | JS 448.02 kB, CSS 131.66 kB |
| `pnpm test:e2e` | 363 passed, 0 failed, 0 skipped, 0 flaky, in 11.1 min; exit 0 | 282 passed |
| `pnpm audit --prod` | "No known vulnerabilities found"; exit 0 | same |
| `node ops/mission/verify-evidence.mjs` | 11 PASS lines, ending "PASS 8 required evidence and blueprint artifacts readable"; exit 0 | same last line |
| `node ops/mission/verify-state.mjs` | "PASS mission state is coherent (6 phases, 21 tasks, 16 gates)"; exit 0 | same |
| `node ops/mission/verify-no-secrets.mjs` | "PASS no credential-shaped values found in 191 text files (88 binary files identified and skipped)"; exit 0 | 188 text files |
| `node ops/mission/verify-exact-head-review.mjs` | not passing: `ops/mission/evidence/exact-head-review.json` doesn't exist yet, as expected | same |

**The full `pnpm audit`** (which CI doesn't run) wasn't rerun. No dependency changed, so the earlier packet's development-tooling advisories stand.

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
- **Decisions:** the earlier packet's section 5 lists the decisions the W30 and W31 work implements, among them "one look" and the brand pages' own components. They're context, not a defence.

### What the delta does, by the author's account (check it)

The PR #9 description (https://github.com/Navigata1/renderbrief/pull/9) says, commit by commit, what changed and why. It also lists:
- every test pin that was rewritten, each named in its commit;
- corrections to four commit messages. The commits aren't rewritten, so the corrections live there.

**Round-4 polish**, `45096f2` to `f778c84`, 14 commits:
- **Studio:** the playhead time at every width, the shot hover, the blocked count, and a 66ch notice measure.
- **The Showcase:**
  - results and the frame chip sit beside what they belong to;
  - a pressed chapter stays in view;
  - a decision's result scrolls into view where the person pressed;
  - the Comments form takes two columns at 901 to 1099 px;
  - pending frames are cancelled on unmount (`e30ff97`).
- **Frames:** the slate's words stay whole on wide frames and phones.
- **Confirms:** the danger look for "Replace them", quoted import titles, and a neutral "Current".
- **The palette:** every row shows where the window allows, and the list's foot fades where it doesn't.
- **Brand pages:** the footers' meta lines up, labels and icons grow with large text, and each ⓘ stays with its name.
- **Test and CI:**
  - the CI job's timeout goes from 20 to 30 minutes (`8556058`);
  - two browser-test timing fixes (`a6927e3`, `f778c84`).

**Closing pass**, `c5b6efa` to `7d9f83f`, 16 commits:
- **Label in Name for nine controls** (`c5b6efa`, WCAG 2.5.3, Level A), with a new axe guard.
- **The Showcase:**
  - the share step;
  - Why this shot's heading;
  - the comment field's name;
  - Use current frame beside Add.
- **Focus** goes back where it was after a backdrop press.
- **Copy** is said in the page's status line.
- **Hover looks** apply only for pointers that hover.
- **Notice prose** is balanced.
- **The brand pages' routes** become real links.
- **The tooltip pattern** is used on the text-only provider card.
- **The selected shot** gets its own cue.
- **One browser test** waits for the arrival scroll.

**Closing pass 2**, `a7922b5` to `75c833c`, 8 commits:
- the README uses the visible words;
- Copy never takes a showing refusal or warning away (`518835c`, `c97fd6f`);
- the comment form at 200% text;
- the forced-colours cue;
- every Copy is announced;
- the touch Commands name;
- a JSDoc goes back in place.

### Where the author seat sees the most risk in the delta

This is a pointer, not a limit. Find your own issues.

- **Status-line arbitration.** Commits: `0a716c8`, `93861d4`, `ce1ee24`, `518835c`, `c97fd6f` and `a8ac693`.
  - **What changed:** Copy now speaks in each page's `role="status"` line, but only while no refusal or warning shows.
  - **Check:**
    - that no path lets a Copy, or anything else, hide or replace a showing refusal, warning or data-loss line, on screen or in the live region;
    - that an archive's Undo survives a Copy (`ce1ee24`).
- **Renamed accessible names.** Commits: `c5b6efa` and `e5d6422`.
  - **What changed:** nine controls' names changed so each starts with the words it shows.
  - **The pins:** 35 test pins moved with the names, each named in the commit. Four of the names had been pinned by tests before. The owner's side ruled that the new names stand.
  - **Check:**
    - that no visible word changed;
    - that each name is honest;
    - that no pin moved further than its rename.
- **Pending frames.** Commit: `e30ff97`.
  - **What changed:** a press's result shows one frame after the press, and the room cancels its pending frames when it unmounts.
  - **Check:** for leaks, and for a late frame acting on another project or page.
- **Scroll and focus after a press.** Commits: `762cf9a`, `6b2919a`, `3f2c2a9` and `dce1834`.
  - **Check:**
    - reduced motion;
    - focus loss;
    - that nothing scrolls on a route the person has left.
- **Brand routes as links.** Commit: `6f9d4c1`.
  - **What changed:** five buttons that called `navigate()` became `RouteLink`s with an `href`.
  - **Check:** that routes, ids and keyboard behaviour didn't change, and that the controls that set state first ("Build a Scene Plan", "← Story") stay buttons.
- **The CI workflow.** Commit: `8556058`. It changes only `timeout-minutes`, from 20 to 30. No step changed.
- **Tests that changed rather than grew.** Commits: `a6927e3`, `f778c84` and `7d9f83f`, plus the pins listed in the PR.
  - **Check:** that none was weakened. The author's claim is that nothing was skipped, removed or weakened.

### What the author already knows is open

So you can tell known issues from new ones. Report them anyway if you disagree with how they were judged.

- **This review.** P4-G6 is pending and not claimed.
- **The gate itself.** The earlier packet's section 8 describes the snag: evidence kept in git can't pass `verify-exact-head-review.mjs`. It is unchanged, and the owner hasn't chosen between the two ways yet.
- **Development dependencies.** These are unchanged:
  - the full `pnpm audit` advisories in development tooling;
  - the unmerged owner branch `codex/renderbrief-locked-dev-refresh-20261014` (`9613c69`).
- **Fixed in this delta, from the earlier packet's open list.** Check that each is really fixed:
  - the Showcase's chapter press on narrow or short windows;
  - the 21:9 play button on the slate's takeaway;
  - Studio and the Showcase at 390 px;
  - Studio's "Product re…";
  - Settings' lone ⓘ at 768;
  - the desktop transport hiding the playhead time;
  - notices with no line-length cap.
- **Still open, by decision:**
  - At 600 to 1100 px, "Why this shot" can start below the fold. This is an accepted trade-off, because a clean fix would change the room's layout.
  - The brand's lifted lightness steps are trimmed but not folded into roles. Folding them would move brand colours, against the brand-pages decision. Nothing visible changes.
  - The preflight bullets keep their measure. `text-wrap: pretty` brings back runts, and a wider measure breaks the 90-character ceiling.
- **Small behaviours the verifier noted and left:**
  - Sometimes a refusal shows and the clipboard write also fails. Then "Selected …, ready to copy." is said only on the Copy button, not in the status line.
  - A Copy still replaces the unknown-route notice, "That page doesn't exist. You're in Projects." That notice is information, not a refusal, and it behaved the same before this delta.
- **Large text, from before this delta and unchanged by it.** These are identical at `493faa9`:
  - At 200% text, four routes scroll sideways at 390 and 768.
  - At 200% text on `/settings` at 390, two inline links' boxes cross.
  - In the Showcase's wide comment layout at 1.75× and 2× text, Use current frame wraps onto two or three lines at some widths. Nothing overlaps.

## 6. The brief to give Codex (paste the one for your path)

**Path A, the full review:**

```text
You are an independent code reviewer from a different model family than the code's author. Review the repository
Navigata1/renderbrief at exactly commit f0a6fd89ab79f5bce0e9325cbc9b80089f5aa120 (tree 22fed8027c3cd73030e8abe8ed06c7b9931b603b), from a fresh clone, following
sections 3 and 4 of the handoff file renderbrief-codex-review-f0a6fd8.md. Review the whole range 88db2d2..f0a6fd8;
renderbrief-codex-review-493faa9.md sections 2 to 5 give the background, and the newer file's section 5 covers the
last 39 commits. Recompute the verification ladder yourself and report what you actually saw.

Review broadly and find your own issues; nobody is steering you to an answer. Work extremely hard: surface every
critical or serious issue (security, data loss, a gate or approval that can be bypassed, wrong domain behaviour,
broken accessibility, a claim the code doesn't keep), then the lesser ones.

Keep two axes separate and do not rank across them:
- Standards: where the code violates CODING_STANDARDS.md or iron_canvas_output/gauntlet-brief.md (cite the rule),
  and any smell from the baseline in section 5 (name it, quote the hunk). Mark hard violations apart from judgement
  calls. Skip what lint or typecheck already enforces.
- Spec: against PRODUCT_SPEC.md, (a) required behaviour that is missing or partial, (b) behaviour not asked for,
  (c) behaviour that looks implemented but is wrong. Quote the spec line for each.

For every finding give file:line at f0a6fd8, severity (blocker / major / minor / polish), what fails and how to
reproduce it. Mark findings in commits not authored by Anthropic Claude (section 2 of either file) as "same-family?".

Answer in the verdict template in section 7 of renderbrief-codex-review-f0a6fd8.md, then fill in the JSON block.
Disposition "approve" only if no blocker or major finding remains on either axis.
```

**Path B, the delta review:**

```text
You are an independent code reviewer from a different model family than the code's author. Review the repository
Navigata1/renderbrief at exactly commit f0a6fd89ab79f5bce0e9325cbc9b80089f5aa120 (tree 22fed8027c3cd73030e8abe8ed06c7b9931b603b), from a fresh clone, following
sections 3 and 4 of the handoff file renderbrief-codex-review-f0a6fd8.md. Review the 39 commits in 493faa9..f0a6fd8,
the work after a head that was already reviewed: git diff 493faa9...f0a6fd8 and git log 493faa9..f0a6fd8. Read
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

For every finding give file:line at f0a6fd8, severity (blocker / major / minor / polish), what fails and how to
reproduce it. Every commit in this range is by Anthropic Claude, so every finding is cross-family.

Answer in the verdict template in section 7 of renderbrief-codex-review-f0a6fd8.md, then fill in the JSON block.
Disposition "approve" only if no blocker or major finding remains on either axis.
```

## 7. What to bring back

1. **Codex's full verdict**, unedited, in this exact shape. Fill the Base, the ranges and the Recompute lines in for your path.

```text
# VERDICT — RenderBrief release candidate
Reviewed head:  f0a6fd89ab79f5bce0e9325cbc9b80089f5aa120          # binds this verdict; void the moment HEAD moves
Path:           A (full, 88db2d2..f0a6fd8) | B (delta, 493faa9..f0a6fd8, on top of a 493faa9 pass)
Base:           88db2d2f5a1fd8472e0dc8f4f0850c32bdebed18 (A) | 493faa96d57d2c94719e01b8ae7fd34c62f4cc55 (B)
Author seat:    Anthropic Claude (Claude Code)    # cross-family ranges: A: 88db2d2..64690cb, bc35a00..f0a6fd8; B: 493faa9..f0a6fd8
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
Diff:  git diff <base>...f0a6fd8
Log:   git log <base>..f0a6fd8 --oneline
Anyone who trusts none of the above can recompute every finding from these two commands.

VOID-ON-MOVE: this verdict binds f0a6fd89ab79f5bce0e9325cbc9b80089f5aa120. It is void — not stale, void — the instant HEAD moves.
```

2. **This JSON block, filled in by Codex.** The author seat adds the artifact digests when it records the verdict.

```json
{
  "head": "f0a6fd89ab79f5bce0e9325cbc9b80089f5aa120",
  "tree": "22fed8027c3cd73030e8abe8ed06c7b9931b603b",
  "base": "<88db2d2f5a1fd8472e0dc8f4f0850c32bdebed18 for path A, 493faa96d57d2c94719e01b8ae7fd34c62f4cc55 for path B>",
  "path": "A | B",
  "verdict": "pass | changes-requested | blocked",
  "reviewers": ["OpenAI Codex <model and version as shown>"],
  "reviewerFamilies": ["OpenAI"],
  "authorFamily": "Anthropic",
  "reviewedAt": "<ISO 8601 time the review finished>",
  "crossFamilyRanges": ["<A: 88db2d2..64690cb and bc35a00..f0a6fd8; B: 493faa9..f0a6fd8>"],
  "priorVerdict": "<B only: the 493faa9 verdict's file name; omit on path A>",
  "artifacts": []
}
```

   - `"verdict": "pass"` means the disposition is approve. The repo's gate accepts only `pass`.
   - The gate reads `head`, `tree`, `base`, `verdict`, `reviewers`, `reviewerFamilies`, `authorFamily`, `reviewedAt` and `artifacts`, and ignores the other fields.
   - **On path B the gate still passes on this file alone:** `493faa9` is an ancestor of `f0a6fd8`, and the diff isn't empty. The `493faa9` verdict is kept beside it as a record.

3. **Optional but useful:** Codex's log of the commands it ran and their output, as a text file. It becomes the second review artifact.

## 8. What happens when you bring it back

This is the same as the earlier packet's section 8, with the new head.

**Recording.**
- The author seat records the verdict word for word and never edits the reviewer's text.
- The verdict, this packet and, on path B, the `493faa9` verdict are saved under `ops/mission/evidence/reviews/` with their SHA-256 digests.
- `ops/mission/evidence/exact-head-review.json` is written from the JSON block.

**Fixes.**
- Every changes-requested or blocked finding goes back to the author seat.
- Fixes land as new commits, and the re-review binds the new head through a short delta packet from `f0a6fd8`.

**The second reviewer.**
- The gate passes only with the verdict `pass` and at least two independent reviewers from two families, neither of them Anthropic. Codex is one.
- The second can be another model family, given this same file, or a named human reviewer.
- Until both are recorded with a pass at the same head, P4-G6 stays pending and nothing claims it.

**The gate's snag.** This is unchanged:
- Committing the evidence moves `HEAD`, and leaving it uncommitted dirties the worktree.
- The owner still chooses between the earlier packet's two ways:
  1. run the gate on a fresh checkout of exactly `f0a6fd8`, with the evidence in that clone's `.git/info/exclude`;
  2. approve a gate change that accepts an evidence-only commit on top of the reviewed head.
- The author seat makes neither choice on its own. If you, the reviewer, think the gate itself is wrong, report that as a finding.

**Later work.** Work after `f0a6fd8` isn't part of this review. More is likely: a cross-app pass may align one accessible name in the Apps card. A delta packet from `f0a6fd8` will cover it, and this verdict says nothing about it.
