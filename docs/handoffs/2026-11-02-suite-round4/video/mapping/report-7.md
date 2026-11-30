# Channel Booster Desk vs R0, R2, R4, R9, R10, R11

I read origin/main at 40a076d (#42, merged 2026-11-29) without changing anything. Paths are under `channel-booster/` in the repo. **T** means `dashboard/template.html`.

## R0: reconcile older work with W31
- **Exists:** #34 (Studio publish time, `cli/commands/data.ts:505`) and #35 (tooling refresh, worker bound) are open drafts based on the W30 commit 027818a, 6 commits behind main. A `git merge-tree` run shows both merge into main with no conflict. #41 is the reconcile: it contains both, plus a publish binding.
- **Gap:** since #42 landed, #41 conflicts in T, `dashboard/index.html`, `scripts/desk-runtime.mjs` and `src/dashboard.test.ts`. GitHub reports `mergeable=false, dirty`. Until it lands, creators get neither #34's fix, nor #41's record of which render shipped, nor its Plan-date fix (see "Not named" below).
- **Smallest change:** a fresh draft PR that rebases #41 onto 40a076d, resolves the 4 files keeping #42's look, rebuilds index.html and reruns the gates. No approval carries over from 5ccad79. **M.** Risk is medium: the conflict is inside a 7,261-line template.

## R2: approved reference bank
- **Exists:** the Videos page has "Your winners" (T:1853, T:3987-3988). A winner is a video whose 7-day views are at least 5× the median (`src/ledger-core.ts:221-229`, `src/thresholds.ts:22`), and the advice is "Brief the sequel." The Lab handoff is package.json plus story.json, written at the terminal (T:3050-3068).
- **Gap:** a person can't mark their own past videos as style references. Winners are chosen by views, not by a person, and need a 168-hour read. Back-catalogue rows (`ingest --history`) are never reads (`src/schema.ts` LedgerRow.history), so they can never be winners. That back catalogue is exactly Herk's "27 reels that worked" (A 2:23–8:03). package.json carries no references (`src/package.ts:205-230`).
- **Smallest change:** on Videos, a "Use as style reference" tick on any row, history rows included, plus "Copy references". The copy is JSON with title, video id, date, 7-day multiple if any, and lever, for the Lab's Handoffs page. Nothing is stored. **S**, low risk. The Lab must accept the JSON (unverified).

## R4: bounded creative critique
- **Exists:** Packaging review gives pass, revise or fail by counting issues (`src/package-gate.ts:170-172`) across four rule gates: title, overlap, thumbnail and promise (`package-gate.ts:6-12`). It is shown at T:3136-3151. The pick stays a human gate: "Attach to current idea" asks for pick-package (T:3161-3175, `src/approval.ts:15`). The AI prompt is a single "strict strategist" (`prompts/packaging-review.md:3`).
- **Gap:** there is one blended verdict and no named lenses or seats (a search finds none). On a pass the page says "Ship it to Test & Compare" (T:3148), which is a rule score worded as a go-ahead. The videos model this with the Roast Room's labelled seats (A 13:49–20:00) and the five-point clip scorecard (B 1:02–5:40).
- **Smallest change:** show the four existing gates as four labelled lens rows, each with its reason and threshold tag (already in gateReport). Replace "Ship it" with "Rule checks, not an approval. The pick is yours." **S**, low risk. Role seats come later as a deterministic **M**.

## R9: draft-ready publishing
- **Exists:** Publish builds the pack and its checklist (`src/publish.ts:240,382`, `playbook/publish-checklist.md:3-11`). "Confirm published" (`data-human-gate="confirm-publish"`, T:1795) records title, time, video id, thumbnails and the locked levers and prediction (T:3613-3647). Nothing uploads.
- **Gap:**
  - The pack lives only in memory: "Typed here only: a reload clears it" (T:1775, T:3512).
  - Confirm records no file, no pack and no check result, and it works while the checklist fails.
  - "Live" is the only state. There is no Studio draft, private or unlisted state, and no sponsor line.
  - So there is no record of which version was approved (B 11:31–14:11; B 19:04 "upload stops at a draft").
- **Smallest change:** land #41's `publishBinding` through R0. It records render and metadata SHA-256, visibility and destination, and refuses a changed file. **M.** Risk: it adds an optional LedgerRow field (`src/schema.ts` in #41). That is an additive format change, and the owner must accept it under the "never change formats" rule.

## R10: measurement loop
- **Exists:**
  - Today lists due and overdue reads, and says plainly when a read window has closed (`src/review.ts:58-111`, `:528-529`).
  - Every number has a source tag (T:1809).
  - Levers and predicted CTR are locked at publish (`schema.ts:280-285`).
  - Test & Compare is judged on watch-time share (`src/experiments.ts:1-23`).
- **Gap:**
  - **Retro rule:** Retro drafts "Keep using X" from the lever used most this week (T:4018). The tally counts uses and ignores results (`ledger-core.ts:206-218`), even though its comment says "won and lost". The draft names no source, window or result.
  - **Swaps:** a swap overwrites the single `repackagedAt` (T:3930, `cli/commands/review.ts:291`) and keeps the old title and thumbnails on the row. Later reads look like the old package, and a second swap erases the first.
  - **Blank cells:** a missed read still says "after the 48-hour read" (T:3977). It looks pending, not missed (A 35:56–38:09).
- **Smallest change:** draft the retro rule only from rows with a 7-day read, and name the numbers, for example "views a/b vs median m, Studio, 7-day". **S**, low risk, and the gate is unchanged.

## R11: adaptive layouts
- **Exists:** breakpoints from 380 to 1100 px (T:246-1282), reflow at 200% text (#40), a sideways-scroll sweep of every stage at 390 px (`scripts/desk-runtime.mjs:376-403`), and checks at 1440 px.
- **Gap:** 375 px is never tested and 768 px appears in only one check, so the acceptance widths are unverified. The thing a creator judges, the thumbnail in the feed, is folded away (T:1673), shows one image at a time and clears on reload (T:3187). It sits apart from the verdict, while the phone is his review surface (B 1:02–5:40).
- **Smallest change:** run the sideways-scroll sweep at 375 and 768 px. **S**, tests only. Then open the feed preview beside the verdict.

## Not named by the roadmap
1. **Plan dates show a day early west of UTC.** The kickoff is read as UTC midnight (T:3392) and shown in local time (T:3414). Only #41 fixes it (0bbde60).
2. **Context doesn't follow.** The Desk can't write the Lab files: "This page doesn't write either file" (T:3066), so the person copies terminal commands.
3. **"Ready" ignores the cut.** The checklist has no line for the render file or its loudness and peak (`publish-checklist.md:3-11`), so a clipped word (A 8:05–13:49) or loud audio passes.
4. **A grade reads like approval.** The thumbnail grade is the word "ship" (`package-gate.ts:10`).

| item | exists | gap | smallest change | size |
|---|---|---|---|---|
| R0 | #34 and #35 merge cleanly; #41 reconciles them | #41 conflicts with main in 4 files since #42 | Rebase #41 as a fresh draft, rerun gates, no approval carried | M |
| R2 | "Your winners" by 5× 7-day views | No pick by a person; back catalogue can't count; nothing in package.json | Reference tick and "Copy references" JSON on Videos | S |
| R4 | 4 rule gates, one verdict; pick-package gate | No lenses; "Ship it" wording | 4 labelled lens rows; "not an approval" line | S |
| R9 | Pack, checklist, Confirm published gate | Pack not saved; no file or version record; one state | #41 publishBinding via R0 | M |
| R10 | Due reads, source tags, locked levers, T&C judge | Retro rule from lever count; swap history lost | Retro draft from 7-day results with numbers | S |
| R11 | Reflow, 390 and 1440 px sweeps | 375/768 untested; preview folded and single | Add 375/768 to the sweep | S |