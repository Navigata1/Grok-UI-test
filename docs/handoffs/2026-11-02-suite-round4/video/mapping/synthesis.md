**Sources.** Rep1–Rep9 are the nine reports. I read the acceptance lines myself (build.py:447-511). build.py has no `CHAPTERS` name; the chapter findings sit in ACCOUNTS, CLAIMS and CHECKS (Rep9). T means channel-booster `dashboard/template.html` (Rep8). The code cites come from the reports, and I did not re-check them.

## 1. Coverage matrix

"main" means partly on main.

| | Lab | RenderBrief | Editor | Booster |
|---|---|---|---|---|
| R0 | draft #31 | draft #10 | draft #26 | draft #41 |
| R1 | gap | n/a | draft #26 | n/a |
| R2 | n/a | n/a | main, draft #26 | gap |
| R3 | n/a | n/a | #25 (+ draft #26) | n/a |
| R4 | n/a | main, draft #10 | n/a | gap |
| R5 | main, draft #31 | draft #10 | main, draft #26 | draft #41 |
| R6 | main, draft #31 | n/a | n/a | n/a |
| R7 | draft #31 | n/a | draft #26 | draft #41 |
| R8 | n/a | main, draft #10 | gap | n/a |
| R9 | main | n/a | n/a | main, draft #41 |
| R10 | n/a | draft #10 | n/a | main, draft #41 |
| R11 | main | main, draft #10 | main, draft #26 | main |
| R12 | n/a | n/a | main, draft #26 | n/a |

What is still missing:
- **R0:** none of the drafts is on today's main. #31 and #10 merge with no conflicts (Rep2 e, Rep3 e). #26 has 1 conflict with main and 4 with #25 (Rep1 e). #41 has 4 conflicts with main, one of them a clash over the journey letter 'v' (Rep4 e).
- **R1:** nothing checks a file when it is attached. There is no sync anchor and no denied-permission state. The Lab has no role for camera, screen or audio (handoff.ts:7, Rep5).
- **R2:** Story refuses the review style file (editing.mjs:130, Rep7). The Booster picks references by views only (ledger-core.ts:221-229, Rep8).
- **R3:** nothing lets a person listen across rendered joins (review_page.py:270,722). Edit's keep-length trim ignores the transcript (edit-lib.mjs:111-120, Rep7). #26's handle can land in the next word (production_experience.py:156-157,182, Rep1 f1).
- **R4:** the Booster has one verdict, and it says "Ship it" (T:3148, Rep8). Showcase allows an approval while lens findings are still open (Rep6).
- **R5:** no approval is bound to the bytes end to end. "Video here" matches by id (next-step.ts:27-29, Rep5). RenderBrief hashes a random film id (ShowcasePage.tsx:108-114,307, Rep6).
- **R6:** the status is the stage a person picked, not an observed event (ProductionPage.tsx:145-146). The editor's checks are dropped (adapters.ts:65-88, Rep5). #31 keeps both problems (continuity.ts:26).
- **R7:** no project has been resumed on a second host. A Lab import resets the stage (adapters.ts:7). The Lab and the Booster write separate context formats. The Editor's format is unverified.
- **R8:** there is no baseline film and no shared clock (Rep6). The Editor has no compare view (home.mjs:641-643, Rep7).
- **R9:** the Lab prep names no file (adapters.ts:129-131, Rep5). The Desk pack clears on reload (T:1775). Draft, private and public are not separate states (Rep8).
- **R10:** a missed read looks pending (T:3977). The retro counts uses, not results (ledger-core.ts:206-218, Rep8).
- **R11:** the Editor is not tested at 375 px, and the Booster is not tested at 375 or 768 px (Rep7, Rep8). Review controls sit away from the player (Rep6; workbench.html:239, Rep7).
- **R12:** nothing measures loudness (LUFS) or true peak. The silence check runs only from the command line (production_quality.py:58-82, Rep7).

## 2. Problems a creator hits today, ranked

1. **Getting recordings in is hand work, and it fails late.** You can't start a fresh production on Editor main (Rep7). You type SHA-256 values into JSON and copy five commands (WORKBENCH.md:9-21). The length and a camera-plus-screen pair are only checked at prepare (story_support.py:90-94). Maps to R0 and R1 (P13).
2. **Words still get clipped at joins.** Nothing checks Edit's trims or the rendered joins. Transcripts are phrase segments, not words (production_transcript.py:20,88-120, Rep9). Maps to R3 (P1, P2).
3. **An old or broken cut looks ready.** The Lab offers Play for a replaced cut and for a cut that failed `metadataMatches` (next-step.ts:27-29, adapters.ts:65-88; confirmed by test, Rep5). Maps to R5 and R6 (P5, P14).
4. **Nothing records which version you approved.** In RenderBrief, an approval turns pending after a reload, and the next comment overwrites it (ShowcasePage.tsx:274-276, useLocalWorkspace.ts:99-126, Rep6). Maps to R5 (P14).
5. **Publish looks ready when it isn't.** The Lab says "confirm the publish in Booster" when there is no cut (next-step.ts:99). The Desk's Confirm records no file, and it works even while the checklist fails (T:3613-3647, Rep8). Maps to R9 and R6 (P6, P7).
6. **Audio is never measured.** The Lab drops the editor's audio fields (Rep5), and the checklist has no audio line (publish-checklist.md:3-11). Maps to R12 (P3, P4).
7. **Review notes can be lost.** They live only in memory, and nothing warns you when you close the page (review_feedback.py:59). Maps to R11.
8. **Rule scores read like approval.** Examples: "Ship it" (T:3148), a "ship" grade (package-gate.ts:10) and a "Selected" label that is always on (ShowcasePage.tsx:467). Maps to R4 (P11, P12).
9. **The learning loop hides missed reads** (Rep8). Maps to R10 (P9).
10. **Lessons don't carry to the next cut** (Rep7, Rep8). Maps to R2 (P8).
11. **An import resets context** (adapters.ts:7,111). Maps to R7 (P15).

## 3. Candidate next slices

**S1. Editor: "Play across the join" on the review page.** Solves #2.
- **What:** each boundary gets a button. It plays the render from 1.5 s before to 0.5 s after the join, rounded to the frame (PIPELINE.md:52).
- **Files:** review_page.py (:270, :722) and its test. The script stays static and the CSP is unchanged.
- **Size and risk:** S, low.
- **Composes:** continues #25 once it is merged. It does not depend on #26.
- **Acceptance (R3):** in a synthetic speech-boundary fixture, every accepted join falls inside a listening window. Bad alignment shows a warning and a manual override. A person does the listening.

**S2. Lab: a cut counts as ready only if its bytes match.** Solves #3.
- **What:** "Video here" needs a hash match. A failed `metadataMatches` or `decodePassed` shows a warning. A short hash is shown. At Publish and Learn, the next step names a missing cut first. All of this stays in memory.
- **Files:** App.tsx:63, adapters.ts:65-101, next-step.ts:27-29,96-101,138, OutputsPage.tsx:32, ProductionPage.tsx:174, next-step.test.ts.
- **Size and risk:** S–M, low.
- **Composes:** #31's queue uses the same check (continuity.ts:26). Land S2 first, then have the #31 rebase call it.
- **Acceptance (R6):** a replaced cut, or a render with the wrong frame count, never shows as ready. A Publish record with no cut names that blocker.

**S3. Editor: check recordings when they are attached.** Solves #1.
- **What:** read width, height and length in the browser. Compare them with the typed length and with the other recordings. Warn before any keeper work starts.
- **Files:** workbench.mjs:1088-1101, workbench.html:81, tests/workbench.spec.mjs.
- **Size and risk:** S, low.
- **Composes:** #26's capture command remains the ffprobe path for frame rate, clocks and audio, and the warning names that command. S3 comes after #25, because both edit workbench.mjs.
- **Acceptance (part of R1):** a mismatched synthetic pair warns at attach, not at prepare. Attaching again recovers.

**S4. Lab: the publish prep names the cut.** Solves #5.
- **What:** add a "Cut" section with the name, size, SHA-256 and revision, or "No checked cut". Add the line "A changed file needs a new prep".
- **Files:** adapters.ts:129-131 and its tests.
- **Size and risk:** S, low.
- **Composes:** the hash is written the same way as in #41's `publish prepare` (publish-evidence.ts:19-39), so a person can match the two. S4 waits on S2.
- **Acceptance (R9):** after one byte of the cut changes, the next prep shows a new hash.

**S5. Editor: measured loudness.** Solves #6.
- **What:** FFmpeg's built-in `ebur128` filter measures loudness (LUFS), loudness range and true peak for each draft and each part. The result is bound to the draft's SHA and shown in Drafts. `idc.video-quality/1` is not changed.
- **Files:** a new report beside production_quality.py, and home.mjs:625.
- **Size and risk:** S–M, low. Whether this FFmpeg build includes `ebur128` is unverified.
- **Composes:** if #26 is kept, S5 extends #26's hash-bound audio check (production_experience.py:260-276). If not, S5 stands alone.
- **Acceptance (R12):** a synthetic tone reads within 0.5 LU of its known level. A changed byte makes the result stale, and no agent message can clear it.

**S6. Editor: keep review notes.** Solves #7.
- **What:** warn on close while notes are not downloaded. Add a "Use the viewer's time" button in Story (workbench.mjs:293-296).
- **Files:** review_page.py, review_feedback.py:59.
- **Size and risk:** S, low.
- **Composes:** no draft touches these files (unverified for #26).
- **Acceptance (R11):** leaving with unsaved notes warns; leaving after a download does not. It works by keyboard and touch at 375, 768 and 1440 px.

**S7. RenderBrief: bind the approval to the film's bytes.** Solves #4.
- **What:** the film's id becomes its SHA-256, computed with `crypto.subtle` or #10's helper (creative-review.ts:42-45). The hash is shown. A comment no longer overwrites an approval. The storage key and shape do not change.
- **Files:** ShowcasePage.tsx:108-114,274-276,307, useLocalWorkspace.ts:99-126.
- **Size and risk:** S–M, medium. Approvals saved today will show as pending once.
- **Composes:** comes after the #10 rebase.
- **Acceptance (R5):** the same bytes keep the decision. One changed byte shows pending.

**S8. Booster: rule checks say what they are.** Solves #8.
- **What:** four labelled lens rows, each with its reason and threshold. "Ship it" becomes "Rule checks, not an approval. The pick is yours." Only the labels change; the stored grade values stay as they are.
- **Files:** T:3136-3151, package-gate.ts:6-12.
- **Size and risk:** S, low.
- **Composes:** comes after the #41 rebase, because both edit T.
- **Acceptance (R4):** a package that passes shows no go-ahead wording.

**S9. Booster: honest reads and retro.** Solves #9.
- **What:** a missed read says "missed". "Keep using X" is drafted only from 7-day reads, and the numbers are named.
- **Files:** T:3977, T:4018, ledger-core.ts:206-218.
- **Size and risk:** S, low.
- **Composes:** comes after #41 and uses its binding as the content version.
- **Acceptance (R10):** every rule names its metric source, time window and content version.

## 4. Recommended order

1. **S1 (Editor) and S2 (Lab), in parallel.** S1 is the open half of R3 and follows straight on from #25. S2 makes the Lab honest about which render is current.
2. **S3 (Editor) and S4 (Lab), in parallel.** S3 makes the source step fail early. S4 ties the publish prep to the cut that S2 now checks.
3. **S6, then S5 (Editor).** S5 waits on the decision about #26.
4. **In parallel, each in its own repo:** S7 after the #10 rebase, and S8 and S9 after the #41 rebase.

Together these follow the path: sources (S3), rendered version (S2, S5), human review (S1, S6, S7) and publish prep (S4).

## 5. Owner questions

1. Should #25's method be the standard? It moves an edge into the pause. #26's handle can reach into the next word.
2. One Story page or two (Rep1 f4)?
3. Does a new optional field count as a format change? This covers #41's `publishBinding`, S4's new section and #10's baseline.
4. R4 asks for lenses "labelled as simulated with its model", but #10's lenses are human-only. Should they stay human-only?
5. Should a Lab import keep resetting the stage and notes (adapters.ts:7,111)?
6. One shared context format, or one per app?
7. Should #31's policy edits to `ops/mission/state.json` be dropped?
8. Is long-form video in scope? RenderBrief plans run 6–90 s (production-handoff.ts:92).
9. Is a face camera over a screen recording in scope? Today parts only play one after another (production_preview.py:485).