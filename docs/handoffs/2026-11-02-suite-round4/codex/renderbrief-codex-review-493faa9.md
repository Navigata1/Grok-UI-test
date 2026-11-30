# RenderBrief — exact-head cross-family release review

**Handoff for an OpenAI Codex reviewer.** Prepared 2026-11-01 by the author seat (Anthropic Claude, the Claude Code session that wrote most of the commits in the reviewed range). The owner, Jon Isaac, carries this file to Codex and brings the verdict back.

> **Why this exists.** RenderBrief's own spec makes an *exact-head cross-family verdict* a completion requirement (`PRODUCT_SPEC.md`, Quality gates). Its release gate stays pending until one exists: P4-G6, `node ops/mission/verify-exact-head-review.mjs`. The author seat sets the review up and never sits in the reviewer's chair. This file gives a reviewer from another model family what it needs to work from a fresh clone, and says exactly what to bring back.
>
> **Void on move.** The verdict binds commit `493faa96d57d2c94719e01b8ae7fd34c62f4cc55`. The moment the reviewed head changes, the verdict is void, not stale. Later commits get their own delta review.

---

## 1. The head under review

| | |
|---|---|
| Repository | `https://github.com/Navigata1/renderbrief` (private) |
| Reviewed head | `493faa96d57d2c94719e01b8ae7fd34c62f4cc55`, branch `main`, the merge of PR #8 on 2026-11-01T22:29:54Z |
| Its tree | `888e34b1fbf41b30e3ddbc2eca302f4be27df85a` |
| Base for the gate's diff | `88db2d2f5a1fd8472e0dc8f4f0850c32bdebed18`, the parent of the first Claude-authored commit |
| Diff | `git diff 88db2d2...493faa9 --stat`: 117 files changed, 14051 insertions(+), 1466 deletions(-) |
| Commits in range | 154: 145 commits and 9 merges (`git log --oneline 88db2d2..493faa9`) |
| CI on this exact head | Green. The push run on `main` for this exact commit, [run 41357420339](https://github.com/Navigata1/renderbrief/actions/runs/41357420339), passed every step from 22:29:57 to 22:46:59Z. Before the merge, PR #8's run, [41356144824](https://github.com/Navigata1/renderbrief/actions/runs/41356144824), also passed every step, on GitHub's test merge of the same two parents (`13689b4` and `77ca8e8`). |

## 2. Seats, and which code is cross-family for you

**Reviewer seat: OpenAI Codex**, from a fresh clone. It has no access to the author's session, notes or reasoning, and needs none.

**The author seat: Anthropic Claude.** Its commits carry `Co-Authored-By: Claude …` and come in two ranges:

| Range | What it is | Commits |
|---|---|---|
| `88db2d2..64690cb` (the merged `mission/w30-simplify` branch, PR #1) | The W30 pass: the operator shell, hover cards, Settings, shorter pages, and the review fixes | 51: 50 carry the Claude trailer, plus the owner's merge of PR #1 |
| `bc35a00..493faa9` (PRs #6, #7 and #8) | The W31 visual gauntlet (three scored rounds and a closing pass), and Gelasio, the bundled serif | 94: 91 carry the Claude trailer (2 of them merge commits), plus the owner's merges of PRs #6, #7 and #8 |

**Other code, made under the owner's git identity:**
- everything up to `88db2d2` (the August candidate, the September expansion, and fixes to 3 Oct);
- `64690cb..bc35a00`, the three `codex/editor-v2-*` pull requests #2 to #4 (editor kit, CI, caption Unicode).

Those commits don't record which model family wrote them, and the `codex/` branches suggest OpenAI Codex. **Review them too, but mark any finding in them as `same-family?`**, because they don't count toward a cross-family claim for you. Say in your verdict which ranges you treated as cross-family.

## 3. Get the code (a fresh clone only)

```bash
git clone https://github.com/Navigata1/renderbrief.git rb-review && cd rb-review
git checkout --detach 493faa96d57d2c94719e01b8ae7fd34c62f4cc55
test "$(git rev-parse HEAD)" = "493faa96d57d2c94719e01b8ae7fd34c62f4cc55" && test -z "$(git status --porcelain)" && echo "clean exact head"
git rev-parse 'HEAD^{tree}'   # must print 888e34b1fbf41b30e3ddbc2eca302f4be27df85a
```

Never review from someone else's working tree, a worktree, or a copy prepared for you. The clone is part of the independence claim.

## 4. Recompute the evidence (the verification ladder)

You need Node 22, pnpm 11.1.2 (as CI) and a Chromium-family browser.

```bash
npm install --global pnpm@11.1.2
pnpm install --frozen-lockfile
pnpm lint && pnpm typecheck && pnpm test && pnpm build
pnpm exec playwright install --with-deps chrome   # as CI does; or point RENDERBRIEF_CHROMIUM_PATH at a local Chromium
pnpm test:e2e                                # desktop-1440, tablet-768, mobile-375
pnpm audit --prod
node ops/mission/verify-evidence.mjs && node ops/mission/verify-state.mjs && node ops/mission/verify-no-secrets.mjs
```

The browser suite serves the built `dist/` on port 4173 (`pnpm preview`) and reuses anything already listening there, so keep that port free.

The author seat recorded these results at this head, in its own fresh clone on 2026-11-01, with `CI=true`. It ran the browser suite on a local Chromium build (`RENDERBRIEF_CHROMIUM_PATH`), where CI uses Google Chrome. Recompute them; don't take them on trust.

| Step | Recorded result |
|---|---|
| `pnpm install --frozen-lockfile` | Done in 4.5s using pnpm v11.1.2; exit 0 |
| `pnpm lint` | no problems; exit 0 |
| `pnpm typecheck` | no errors; exit 0 |
| `pnpm test` | 42 of 42 test files and 342 of 342 tests passed; exit 0 |
| `pnpm build` | built; JS 448.02 kB (136.70 kB gzip), CSS 131.66 kB (28.09 kB gzip); exit 0 |
| `pnpm test:e2e` | 282 passed in 6.3m across desktop-1440, tablet-768 and mobile-375; exit 0 |
| `pnpm audit --prod` | "No known vulnerabilities found"; exit 0 |
| `pnpm audit` (not run by CI; it includes dev tools) | "33 vulnerabilities found" (4 low, 17 moderate, 12 high), all in development tooling; exit 1. See section 5. |
| `node ops/mission/verify-evidence.mjs` | "PASS 8 required evidence and blueprint artifacts readable" and 4 more PASS lines; exit 0 |
| `node ops/mission/verify-state.mjs` | "PASS mission state is coherent (6 phases, 21 tasks, 16 gates)"; exit 0 |
| `node ops/mission/verify-no-secrets.mjs` | "PASS no credential-shaped values found in 188 text files (88 binary files identified and skipped)"; exit 0 |
| `node ops/mission/verify-exact-head-review.mjs` | ENOENT: `ops/mission/evidence/exact-head-review.json` doesn't exist yet, as expected; exit 1 |

`node ops/mission/verify-exact-head-review.mjs` fails today by design: no verdict exists yet. That is the gate this review feeds. Section 8 describes a snag in how it can ever pass.

## 5. What to review: two axes, kept apart

Report the two axes separately. Don't merge them or rank across them; a change can pass one and fail the other.

### Standards: does the code meet the repo's documented standards?

- **Normative:** `CODING_STANDARDS.md`, covering truth and safety, domain behaviour, React and interface, and evidence and tests.
- **Also binding:** `iron_canvas_output/gauntlet-brief.md`, the falsifiable quality bar.
- **Plus this smell baseline**, which applies even where the repo documents nothing. Each entry is a labelled heuristic, never a hard violation, and a documented repo standard overrides it. Skip anything lint or typecheck already enforces.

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

### Spec: does the code faithfully do what was asked?

- **Normative:** `PRODUCT_SPEC.md`: the required product path, surfaces, provider and evidence boundaries, quality gates, and what is not in this candidate.
- **Context:**
  - `docs/IDC-RenderBrief-Product-Blueprint-v1-2026-08-29.html`, the original blueprint;
  - `ops/mission/state.json`, the phases, gates and conventions;
  - `ops/mission/journal.md`, what each pass claims it did.
- **Decisions the W30 and W31 work implements.** These are context for the Spec axis, not a defence. If one is wrong, say so.
  - **One look.** A carbon shell around warm paper, with no theme switch. Ctrl K holds the last header slot.
  - **Brand pages.** Product story, Identity, the splash and the Showcase hero keep their own brand components.
  - **The serif.** It is Gelasio, bundled under SIL OFL 1.1 in `src/fonts/gelasio/`. The owner decided this on 2026-11-01. It is a font file, not a dependency.
  - **Group cards.** Hover cards that hold links open on hover, Enter, Space or click, not on focus. Escape returns focus to the trigger.
  - **Never removed.** No action, gate, refusal, confirm or data-loss warning was removed. Human approval states stay human, and imports never self-authenticate.

### Where the author seat sees the most risk

This is a pointer, not a limit. Find your own issues.

- **The untrusted exchange boundary:** `src/domain/import-validation.ts`. Check the pre-read byte limit, complexity budgets, canonical projection, and the downgrade of claims and rights. An import must never authenticate itself.
- **Persistence:** `src/domain/project-workspace.ts`. Check the bounded atomic store (30 projects, 2 MB), fail-closed conflicts between tabs, quota handling, and unreadable projects set aside.
- **Review and acceptance binding:** approval and change requests bound to the exact brief version and content fingerprint, and reset when plan or media change. See the Showcase in `src/ui/`.
- **Domain truth:** `scene-plan.ts`, `prompt-compiler.ts`, `provider-profiles.ts` and `generation-batch.ts`. Check integer-millisecond timing, contiguous plans, pure compilers, `native` / `approximated` / `unsupported` mappings, and one axis per variant with no spend.
- **Exports:** `exporters.ts` and `production-handoff.ts`. They must be deterministic and credential-free.
- **Interface:** keyboard reach and visible focus everywhere, reduced-motion parity with a pause control, no horizontal page overflow on a phone, and focus management in dialogs and hover cards.

### What the author already knows is open

So you can tell known issues from new ones. Report them anyway if you disagree with how they were judged.

- **This review.** The exact-head cross-family release review (gate P4-G6) is pending and not claimed.
- **The gate itself.** Evidence kept in git can't pass `verify-exact-head-review.mjs` (see section 8). The gate dates from the first commit, `a69117b`, in the owner-identity range.
- **Development dependencies.** A full `pnpm audit` reports advisories, the high ones included, in development tooling only: Vite, Vitest's jsdom and undici, ESLint's brace-expansion, and source-map-js. The production audit, which CI runs, is clean. An unmerged owner branch, `codex/renderbrief-locked-dev-refresh-20261014` (`9613c69`, 14 Oct), pins patched development-only transitive dependencies. It isn't in this head, and it may not cover the newer advisories.
- **The serif is settled at this head.** Until PR #8, headings used a local stand-in. They now use Gelasio, bundled. Type findings about the stand-in no longer apply; findings about Gelasio itself are welcome.
- **The Showcase on narrower or short windows (known minor).** Below 1100 px wide, or 1100 px and wider but under 640 px tall (such as 1440×620), pressing a chapter brings the player back into view and scrolls the focused chapter out of view.
- **The Showcase with 21:9 briefs (known minor).** At 600 to 1100 px, the play button sits on the first line of the slate's takeaway.
- **The Showcase at mid widths (accepted trade-off).** At 600 to 1100 px the stage can hide a long takeaway, and the same words in Why this shot then start below the fold.
- **Studio and the Showcase at 390 px (known polish).**
  - In Studio, the play button touches the scene count on 16:9 and 21:9 briefs.
  - In the Showcase, the play button crowds the chips on 21:9 briefs.
  - Studio's narrow 4:5 and 3:4 phone player shortens "Product reveal" to "Product re…".
- **Settings at 768 px (known polish).** One provider row's info icon sits alone on its line.
- **Round-3 polish not yet taken.** Seventeen small items from the round-3 visual review weren't in the closing pass, for example:
  - the desktop transport hides the playhead time;
  - notices have no line-length cap.

  One of the seventeen, folding the brand's lighter steps into roles, is declined by design under the brand-pages decision.
- **Internal design scores under the author's 8.5 bar.**
  - Product story 8.27, Studio 7.62, Identity 8.31 and the command palette 8.23. Each gap rests on findings rejected under a recorded decision:
    - brand pages keep their own components;
    - Studio's inspector stacks below 1100 px, as round 1 asked;
    - the palette focuses its first command on opening, which a test has pinned since round 0.
  - The Showcase's states scored 6.5. The closing pass fixed both confirmed causes, the missing hint when Studio blocks a brief and the decision's looks. Both fixes were checked live but not re-scored.
- **Work after this head.** A round-4 polish pass will land on later commits. It isn't part of this review, and a delta packet from `493faa9` will cover it.

## 6. The brief to give Codex (paste it as is)

```text
You are an independent code reviewer from a different model family than the code's author. Review the repository
Navigata1/renderbrief at exactly commit 493faa96d57d2c94719e01b8ae7fd34c62f4cc55 (tree 888e34b1fbf41b30e3ddbc2eca302f4be27df85a), from a fresh clone, following
sections 3 and 4 of the handoff file you were given. Recompute the verification ladder yourself and report what
you actually saw.

Review broadly and find your own issues; nobody is steering you to an answer. Work extremely hard: surface every
critical or serious issue (security, data loss, a gate or approval that can be bypassed, wrong domain behaviour,
broken accessibility, a claim the code doesn't keep), then the lesser ones.

Keep two axes separate and do not rank across them:
- Standards: where the code violates CODING_STANDARDS.md or iron_canvas_output/gauntlet-brief.md (cite the rule),
  and any smell from the baseline in section 5 (name it, quote the hunk). Mark hard violations apart from judgement
  calls. Skip what lint or typecheck already enforces.
- Spec: against PRODUCT_SPEC.md, (a) required behaviour that is missing or partial, (b) behaviour not asked for,
  (c) behaviour that looks implemented but is wrong. Quote the spec line for each.

For every finding give file:line at 493faa9, severity (blocker / major / minor / polish), what fails and how to
reproduce it. Mark findings in commits not authored by Anthropic Claude (section 2) as "same-family?".

Answer in the verdict template in section 7, then fill in the JSON block. Disposition "approve" only if no blocker
or major finding remains on either axis.
```

## 7. What to bring back

1. **Codex's full verdict**, unedited, in this exact shape:

```text
# VERDICT — RenderBrief release candidate
Reviewed head:  493faa96d57d2c94719e01b8ae7fd34c62f4cc55          # binds this verdict; void the moment HEAD moves
Base:           88db2d2 (88db2d2f5a1fd8472e0dc8f4f0850c32bdebed18)
Author seat:    Anthropic Claude (Claude Code)    # cross-family ranges: 88db2d2..64690cb, bc35a00..493faa9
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
Diff:  git diff 88db2d2...493faa9
Log:   git log 88db2d2..493faa9 --oneline
Anyone who trusts none of the above can recompute every finding from these two commands.

VOID-ON-MOVE: this verdict binds 493faa96d57d2c94719e01b8ae7fd34c62f4cc55. It is void — not stale, void — the instant HEAD moves.
```

2. **This JSON block, filled in by Codex.** The author seat adds the artifact digests when it records the verdict.

```json
{
  "head": "493faa96d57d2c94719e01b8ae7fd34c62f4cc55",
  "tree": "888e34b1fbf41b30e3ddbc2eca302f4be27df85a",
  "base": "88db2d2f5a1fd8472e0dc8f4f0850c32bdebed18",
  "verdict": "pass | changes-requested | blocked",
  "reviewers": ["OpenAI Codex <model and version as shown>"],
  "reviewerFamilies": ["OpenAI"],
  "authorFamily": "Anthropic",
  "reviewedAt": "<ISO 8601 time the review finished>",
  "crossFamilyRanges": ["88db2d2..64690cb", "bc35a00..493faa9"],
  "artifacts": []
}
```

   `"verdict": "pass"` means the disposition is approve. The repo's gate accepts only `pass`.

3. **Optional but useful:** Codex's log of the commands it ran and their output, as a text file. It becomes the second review artifact.

## 8. What happens when you bring it back

- **Recording.** The author seat records the verdict word for word and never edits the reviewer's text. The verdict and this packet are saved under `ops/mission/evidence/reviews/` with their SHA-256 digests. `ops/mission/evidence/exact-head-review.json` is written from the JSON block.
- **Fixes.** Every changes-requested or blocked finding goes back to the author seat. Fixes land as new commits, and the re-review binds the new head, through a short delta packet from `493faa9`.
- **Running the gate.** `node ops/mission/verify-exact-head-review.mjs` passes only with the verdict `pass` and **at least two independent reviewers from two families, neither of them Anthropic**. Codex is one.
- **The second reviewer.** It can be another model family, for example Google Gemini given this same file, or a named human reviewer (the owner, or someone the owner names). Until both are recorded with a pass at the same head, P4-G6 stays pending and nothing claims it.
- **Where the evidence lives, and a snag in the gate.** As written, the gate needs three things at once:
  - the evidence at `ops/mission/evidence/exact-head-review.json`;
  - `HEAD` equal to the reviewed head;
  - an empty `git status --porcelain`.

  That path isn't git-ignored. Committing the file moves `HEAD`, and leaving it uncommitted makes the worktree dirty, so evidence kept in git can never pass this gate. The owner picks one of two ways, and the record says which:
  1. **No gate change.** Run the gate on a fresh checkout of exactly `493faa96d57d2c94719e01b8ae7fd34c62f4cc55`, with the evidence files listed in that clone's own `.git/info/exclude`. No tracked file changes. The evidence is then committed for the record on a review branch whose parent is `493faa96d57d2c94719e01b8ae7fd34c62f4cc55`.
  2. **A gate change.** The gate would accept an evidence-only commit on top of the reviewed head: `git diff <reviewed head> HEAD` may touch only `ops/mission/evidence/`. Anyone could then re-run it from the repository. This changes a release gate, so it needs the owner's approval and a review of its own.

  The author seat makes neither choice on its own. If you, the reviewer, think the gate itself is wrong, report that as a finding.
- **Rounds 4 and later.** The owner asked for more work after this head, so a delta packet will cover the commits after `493faa9`. This verdict says nothing about them.
