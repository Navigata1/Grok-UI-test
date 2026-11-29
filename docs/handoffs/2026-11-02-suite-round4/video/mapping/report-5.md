# Production Lab main mapped against R0, R1, R5, R6, R7, R9 and R11

I read origin/main at 751400d (PR #32 merged today) and made no changes. Three behaviours were run as tests in a scratch clone: `/tmp/claude-0/-home-user-Grok-UI-test/531fccf3-36c6-5bcf-b0cb-f8999ce81d2d/scratchpad/understand/lab-main/production-lab/src/domain/probe.test.ts`. Everything else comes from reading the code.

## R0: reconcile older functional work with W31
- **What exists.** Lab PR #24 is an open draft on an old base (head c65bad2). PR #31 is also an open draft (head 2128cd4). It moves #24 onto d1d20a0 and adds a work queue and a context export.
  - Main has gained #32 since then. A trial merge (`git merge-tree`) of #31 onto 751400d shows no conflicts. Whether its tests pass on that merged tree is unverified.
  - #31 keeps the CSP and the default port 4310. It only makes the Host/Origin check take a port (#31 `lab-server.mjs` diff). Vite and Vitest get patch bumps; nothing new is added.
- **Gap.** None of #31 is on main, so a creator gets none of it.
- **Smallest change.** Rebase #31 onto 751400d. Rerun `verify` and both Python suites on the new head, and review it fresh. Size M. Code risk is low. The bookkeeping files churn a lot: `ops/mission/state.json` alone is +362 lines.

## R1: capture preflight and source pairing
- **What exists.** Nothing for capture.
  - A record's files can only be video, caption, thumbnail or document (`handoff.ts:7`). There is no audio file and no camera or screen role.
  - The player takes one review cut (`MediaPreview.tsx:31-36`).
  - At Edit, the next step says "map your media" (`next-step.ts:96`).
- **Gap.** Herk's two recordings in (a face camera and a screen capture) have no place in the Lab. Pairing is left to the Editor with no prompt. Editor pairing is not on Editor main; #31's docs say Editor #26 adds it (unverified).
- **Smallest change.** Once Editor pairing lands, the Edit step's How card names it ("pair camera, screen and audio in the editor"). Wording only. Size S, low risk.

## R5: versioned artifacts and review lineage
- **What exists.**
  - An editor output stores its SHA-256 as its revision and on its video file (`adapters.ts:70,83`).
  - Before playback the launcher recomputes the hash (`editor-media.mjs:11-39`) and the page compares it (`MediaPreview.tsx:44-48`).
  - Editing directions are bound to the exact revision (`edit-directions.ts:17-23`).
  - The Origin pill shows the project and revision (`ProductionPage.tsx:139`).
- **Gaps.**
  - **An old cut looks playable (confirmed by test).** When a cut is re-rendered, the new one arrives as a second row with the same title (`workspace.ts:75-85`). The table shows only Title, Stage, Length and Video (`OutputsPage.tsx:32`).
    - Both rows say "Video here" and offer Play, because the check matches by id, not hash (`next-step.ts:27-29`). Home counts both (`next-step.ts:138`).
    - Playing the old one fails with "Load them again" (`MediaPreview.tsx:47`). Loading again never fixes it.
  - **The hash is never shown.** The Files list shows name, kind and size only (`ProductionPage.tsx:174`).
  - **An attached review cut leaves no record.** It is never hashed or saved (`MediaPreview.tsx:35`), so "which version did I review?" has no answer.
  - **Lineage is thin.** An edit makes a new revision and adds one "Edited from" note, with no parent chain (`handoff.ts:96-99`).
- **Smallest change.** Keep the launcher's id→hash list in memory: `kept` at `App.tsx:63` and `keptVideoIds` at `adapters.ts:91-101`. "Video here" then needs a matching hash. Show a short hash in the Files list and in the Outputs rows. No storage change. Size S, low risk.

## R6: a work queue that says what needs you
- **What exists.**
  - One next-step sentence per production (`next-step.ts:68-101`).
  - Home's "Next for you" shows up to three of them (`next-step.ts:132-139`, `HomePage.tsx:42-56`).
  - The editor connection has its own pill (`OutputsPage.tsx:28-30`).
- **Gaps.**
  - **The stage alone opens Publish (confirmed by test).** The stage is whatever the person picks (`ProductionPage.tsx:145-146`). At Publish, a record with no cut is still told "Download the publish prep, then confirm the publish in Booster" (`next-step.ts:99`). That is a job that looks ready but is blocked.
  - **The editor's own checks are dropped (confirmed by test).** The Lab ignores `metadataMatches`, `decodePassed` and `warnings` from the editor's list (`adapters.ts:65-88`). The Editor writes them (`video-editor production_manifest.py:80,133-140`), and the Lab asks for them with `--probe --hashes` (`start-lab.mjs:34`). A render with the wrong frame count still shows Play.
  - **#31's queue keeps both problems.** It is built on the same id-only check (#31 `continuity.ts:26`). It also sits in a collapsed section at the foot of the page.
- **Smallest change.** At Publish and Learn, the next step names a missing or unmatched cut first. A failed `metadataMatches` shows as a warning, not "Video here". Size S, low risk (needs updates to `next-step.test.ts`).

## R7: portable project context
- **What exists.** The library lives in one browser (`workspace.ts:4`). A library backup, the handoff file and the editor kit (`edit-directions.ts:43-54`) carry the plan and editing directions.
- **Gap (confirmed by test).** Bringing in your own backup resets the stage to Creative, timing to Planned, and replaces the source notes (`adapters.ts:7,111`).
  - A 2-minute editor cut then reads "Too long for RenderBrief… Plan it in the editor."
  - #31's context import resets the same way.
  - This is Riley's "context doesn't follow you", inside one tool.
- **Smallest change.** In the Creative step, a record that came from the editor points to Edit, not RenderBrief. Size S, low risk. Keeping your own stage and notes on backup import would undo a deliberate rule, so that is an owner call (S, medium risk).

## R9: draft-ready publishing with exact confirmation
- **What exists.**
  - The publish prep is a Markdown checklist built from planned chapter times. It says the Lab never publishes (`adapters.ts:129-131`, `ProductionPage.tsx:47`).
  - Booster main has no code that reads the file: `git grep` there found no reader.
- **Gap.** The prep names no file: no name, size, hash or revision. A cut changed after the prep leaves it looking valid. Herk re-checks the source before his separate publish request; here nothing ties the checklist to the cut.
- **Smallest change.** Add a "Cut" section with file name, size, SHA-256 and record revision, or "No checked cut in this record". Add the line "a changed file needs a new prep". Size S, low risk.

## R11: adaptive layouts with stable review controls
- **What exists.**
  - Tests run at 1440, 768 and 375 px (`playwright.config.ts:7`).
  - Page overflow is checked at 320 px and at 390 px with 200% text (`visual-gauntlet.spec.ts:248-259`).
  - The export menu works by keyboard (`ProductionPage.tsx:70-78`).
- **Gaps.**
  - Every stage uses the same layout. At Strategy the first block is an empty player with "Attach review cut" (`MediaPreview.tsx:53-71`, `ProductionPage.tsx:157-158`). I read this from code and did not see it rendered (unverified).
  - An attached cut is dropped when you switch production, because the player is rebuilt per production (`key={h.id}`, `ProductionPage.tsx:158`).
- **Smallest change.** Lead with the Brief before Edit and with the player from Edit on, with the player's controls kept in place. Size M, medium risk: the visual tests pin today's layout.

## Problems the roadmap doesn't name
- **Loudness is never checked here.** The Lab drops the editor's `audioVerificationHistorical` and `historicalDeliveryHashMatches` (`production_manifest.py:125,146`, `adapters.ts:65-88`). The prep only lists audio as "review in the source tools" (`adapters.ts:130`).
- **Learn is a dead end.** It shows the same sentence forever and has no record that the 24 and 48-hour reads were done (`next-step.ts:100`). This is the blank-cells problem.
- **Logging exports in notes has a trap.** More than 50 notes makes the library drop all of them silently on save (`workspace.ts:22,27`).

| item | exists | gap | smallest change | size |
|---|---|---|---|---|
| R0 | #24 and #31 open drafts; #31 merges onto main without conflicts | none of it is on main | rebase #31 onto 751400d, rerun gates, fresh review | M |
| R1 | single review cut; "map your media" | no camera/screen/audio pairing | How-card wording once Editor pairing lands | S |
| R5 | hash stored, rechecked before play; directions bound to revision | old cut looks playable; hash hidden; review cut unrecorded | match "Video here" on hash; show short hash | S |
| R6 | next-step sentence; Home's three rows | Publish with no cut; editor's checks dropped | step names missing or unmatched cut; `metadataMatches` warning | S |
| R7 | backup, handoff, editor kit | backup import resets stage and notes; misleading RenderBrief step | editor records point to Edit; stage kept is owner call | S |
| R9 | Markdown publish prep | names no file, hash or revision | add Cut section with hash and revision | S |
| R11 | viewport and overflow tests; keyboard menu | empty player first at every stage; cut lost on switch | stage-aware order with fixed player controls | M |
