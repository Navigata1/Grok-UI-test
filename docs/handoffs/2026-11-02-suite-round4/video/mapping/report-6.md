# RenderBrief main (5277259) against R0, R4, R8, R10, R11

I read origin/main at 5277259, which is PR #11, merged 2026-11-29. I changed nothing. The only things I ran were git reads and a dry merge. All file:line cites are on origin/main unless they name PR #10.

**The main finding:** open draft PR #10 (head 8d9cce2, base f0a6fd8) already builds most of R4, R8 and R10 for this app, but it is not on main. A dry `git merge-tree` of 8d9cce2 onto 5277259 has no conflicts. I did not rerun its tests on the merged tree (unverified).

## R0: reconcile the older work with W31
- **Exists:** PR #10 merges PR #5's dev-dependency pins (commit 7b11648) and adds the creative review. Main has none of the pins: there is no `pnpm-workspace.yaml` and `package.json` has no overrides.
- **Gap:** PR #10's CI run and its review are tied to 8d9cce2. That head is older than PR #11's 10 commits, which changed `tests/e2e/visual-bar.spec.ts` (+259 lines) and `StudioPage.tsx`. PR #5 is still open and not a draft. A creator sees none of the R4, R8 or R10 work today.
- **Smallest change:** a fresh draft PR from 5277259 that merges 8d9cce2. Rerun every standing gate and get a new independent review, with no approval carried over. The owner decides whether to close #5 and #10.
- **Size and risk:** S, or M if the 200% text tests fail on the new panel. Runtime risk is low. Note that PR #10 also changes the test setup (Playwright workers 2, strictPort, no server reuse).

## R4: bounded creative critique
- **Exists on main:** timecoded comments in Showcase (`ShowcasePage.tsx:340-365`). Above the decision, a "Before you decide" list names missing fields, claims that need evidence and pending rights (`showcase-labels.ts:32-46`, shown at `ShowcasePage.tsx:514`). There are no lenses.
- **In PR #10:**
  - six lenses (`creative-review.ts:5`);
  - findings are human-only, and each needs a shot and an evidence reference (`:67`);
  - an optional 1–5 score, labelled subjective;
  - local rule and heuristic cues (`:103-116`).
  - No model runs and no persona exists, so nothing needs a "simulated" label yet.
- **Gap:** findings live in Studio's Variants and the decision lives in Showcase. A person can approve while a claim-support finding is still open, and Showcase never says so. Findings have no "addressed" state.
- **Smallest change (after R0):** add "N open lens findings on this plan" to `decisionGaps`. It informs and never blocks. S, low risk: it reads the new key and never writes to it.

## R8: controlled variant matrix
- **Exists on main:** five offline directions, each changing one axis only, with preserved contracts (`generation-batch.ts:30-61`). Studio shows them as "Not generated" (`StudioPage.tsx:731-751`). There is no hypothesis, no film, no comparison and no pick.
- **In PR #10:** a hypothesis per variant, the film hashed with SHA-256 (`CreativeReviewPanel.tsx:77-87`), and two films side by side (`:105-114`).
- **Gap:**
  - There is no baseline film, so comparing V1 with V2 changes two axes. PR #10 says this itself (`:108`).
  - Each player has its own controls, so "one recording, two editors" can't be watched in sync.
  - Variants never reach the Editor.
- **Smallest change:** add a "Baseline (no change)" film slot, and one shared play button and clock for the pair.
- **Size and risk:** M. The baseline changes `idc.creative-review/1`, so it has to go into the R0 PR before that format is on main. After that it would count as a format change.

## R10: measurement loop
- **Exists on main:** nothing.
- **In PR #10:** an observation needs a saved hypothesis and the published film's hash. 24h and 48h reads must be typed in by hand from YouTube Studio (`creative-review.ts:68`). No account is queried.
- **Gap:** a window with no reading shows nothing. That is the blank-cell problem at A 35:56: you can't see which reads are missing. The same 48h read may also have to be typed again in the Booster retro (unverified).
- **Smallest change:** for each variant with a film, list 24h, 48h, 7d and 28d, and mark missing ones "not recorded". Display only, with no new stored field. S, low risk.

## R11: adaptive layouts with stable review controls
- **Exists:**
  - browser test projects at 1440, 768 and 375 (`playwright.config.ts:29-38`);
  - checks for no sideways scroll (`product.spec.ts:226-230`, `visual-bar.spec.ts:1201`);
  - a sticky Studio plan (`studio.css:59`);
  - a sticky Showcase player at 1100 px and wider (`showcase.css:26`).
- **Gap:** the player stays fixed only inside its own section. Comments and Decision sit two sections lower (`ShowcasePage.tsx:463`, `:474`; `showcase.css:41`, `:88`). To pin a comment to a frame or to decide, you scroll the film out of view. I read this from the CSS and did not render it.
- **Smallest change:** at 1100 px and wider, put Comments and Decision in the screening grid's second column, beside the sticky player. Keep `data-human-gate` and the ids unchanged. M, medium risk: the W31 visual tests check this layout.

## Problems the roadmap doesn't name for this app
1. **No record of which film was approved.**
   - Each attach gives the film a random id (`ShowcasePage.tsx:307`). The review binding hashes that id (`:108-114`), and the export stores only the name and duration (`:545`).
   - After a reload the approval shows as pending with "Saved review did not match this exact brief content" (`:274-276`), although the brief did not change. Reattaching the same file still shows pending. The next comment overwrites the stored approval (`useLocalWorkspace.ts:99-126`).
   - **Fix:** make the film's id its SHA-256, using PR #10's helper (`creative-review.ts:42-45`), and show the hash next to the name. The storage key and shape stay the same. Adding the hash to the `idc.renderbrief.review/1` export would change that format, so that part is the owner's call. S–M.
2. **Looks ready but is blocked.** "Download editor kit" reports success even while the header says "Blocked · N" (`StudioPage.tsx:342-344`, `:762-768`), and the kit carries no blockers. **Fix:** name the open blockers in the success line. Words only, and it never blocks the export. S.
3. **"Selected" is always lit**, showing the format name (`ShowcasePage.tsx:467`), although nobody picked a variant. **Fix:** change the words. S.
4. **Context doesn't follow you.** Import keeps the upstream source (`project-workspace.ts:193`), but export writes RenderBrief's own source (`production-handoff.ts:145`). So the original production id drops out of the handoff and the kit. That format can't change under the rules. PR #10's companion file does carry `upstreamSource` (`creative-review.ts:23`). How the Lab re-matches the production is unverified.
5. **Scope:** plans are limited to 6–90 seconds (`production-handoff.ts:92`). The reels in the videos fit; the 31- and 38-minute long-form videos don't.

| item | exists | gap | smallest change | size |
|---|---|---|---|---|
| R0 | PR #10 holds #5's pins plus the new work; main has no pins | #10's evidence is tied to a head older than PR #11; #5 still open | Fresh draft PR from 5277259, rerun gates, new review | S (M) |
| R4 | Main: timecoded comments, "Before you decide" list. PR #10: 6 human lenses | Can approve in Showcase with lens findings open | Count open findings in `decisionGaps` (never blocks) | S |
| R8 | Main: 5 one-axis offline directions. PR #10: hypothesis, hashed films, side by side | No baseline; two separate players | Baseline slot plus one shared play and clock, before PR #10's format lands | M |
| R10 | Main: none. PR #10: hash-bound observations, 24/48h typed in by hand | Missing windows are invisible (blank cells) | Show each window as recorded or "not recorded" | S |
| R11 | 375/768/1440 overflow tests, sticky player at 1100 px+ | Comments and Decision scroll the film away | Comments and Decision beside the sticky player at 1100 px+ | M |