## Completeness critic: verdict on the synthesis

I checked 14 cells against the code with `git show` on origin/main or the draft heads. Clones are under `/tmp/claude-0/-home-user-Grok-UI-test/531fccf3-36c6-5bcf-b0cb-f8999ce81d2d/scratchpad/understand/`. I changed nothing.

**These hold:**
- Lab: next-step.ts:27-29 matches by id only, and next-step.ts:99 has the publish sentence.
- Lab: adapters.ts:65-88 reads only `verification.sha256` and ignores `metadataMatches`. adapters.ts:129-131 names no file.
- RenderBrief: ShowcasePage.tsx:307 uses `randomUUID`, and :467 shows "Selected".
- Booster: T:1775, T:3148, T:3977 and T:4018 say what the synthesis says. So do ledger-core.ts:206-218 and :221-229.
- Editor: review_page.py:270 and :722, edit-lib.mjs:111-120, editing.mjs:130 and review_feedback.py:59 all hold.
- Drafts: #26's handle bug is real (production_experience.py:156-157, 182). The #10 helper is at creative-review.ts:42-45. The #41 hasher is at publish-evidence.ts:19-39.

### Corrections
1. **"Transcripts are phrase segments, not words" is overstated.** Only the CLI proposer refuses `words` (production_transcript.py:20-21, 100-101). Story already accepts Whisper word timings (editing.mjs:57, 65). How fine the timing is depends on the transcript the creator brings.
2. **"A Lab import resets the stage" is partly wrong.** Editor-inventory rows are set to `edit` (adapters.ts:86). The reset hits backup, kit and handoff imports (adapters.ts:111-113).
3. **The RenderBrief approval loss is narrower than stated.** It only happens when a film was attached. With no film, `mediaId` is null both times and the approval survives (ShowcasePage.tsx:178-190).
4. **S7 fails its own acceptance.** On reload no film is attached yet. The stored review is checked against `mediaId=null` at load (ShowcasePage.tsx:185-190). So a SHA-256 id still resets to pending before the person can re-attach. To fix it, the check must wait for the re-attach or store the hash. Storing the hash changes the envelope's shape, which is a binding rule. Treat this as an owner decision, not "S–M".
5. **The R11 test claims are wrong in two places.** The Editor is tested at 375 px (tests/feedback.spec.mjs:57). The Booster tests 768 px in at least three checks (desk-runtime.mjs:2221, 2315, 2563). Only 375 px is untested in the Booster.
6. **The frame-rounding cite is off by two lines.** The rounding text is at PIPELINE.md:50, not :52.
7. **S2's scope is narrower than it reads.**
   - The inventory lists only the Remotion compositions in `src/data.json` (production_manifest.py:97, 117-119, 161). Story and Edit drafts never become "Video here" (unverified for a `--project` folder).
   - #31 needs no change to use S2. It already calls `videoHere` (#31 continuity.ts:26).
   - #31 does edit adapters.ts and App.tsx, so expect small conflicts with S2.
8. **S6 says no draft touches its files. That is wrong.**
   - #26 edits review_page.py, though only in the footer (5 lines).
   - Its "Use the viewer's time" half lives in workbench.mjs and workbench.html. #25 and #26 both edit those, and they are missing from S6's file list.
   - Split S6 in two.
9. **S5 is not "unverified" here.** FFmpeg 6.1.1 in this container has `ebur128`. The owner's Mac build is still unverified.
   - #26 touches production_quality.py (+81) and home.mjs.
   - #26 already defines `idc.audio-measurement/1` with the same FD pattern (production_experience.py:260-276).
   - Extend that, or say why a second audio schema is needed.
10. **The S8 and S9 file lists are short.**
    - "Ship it" also appears in the CLI (cli/commands/package.ts:840).
    - dashboard.test.ts:6161 pins the "Keep using" line.
11. **S9 can't meet R10's "content version" as written.**
    - A swap overwrites a single `repackagedAt` (T:3929, cli/commands/review.ts:291, schema.ts:302).
    - #41's binding is made at publish, so it doesn't change after a later title or thumbnail swap.
    - Whether the history can be rebuilt from the decision records is unverified.
12. **S1's acceptance is circular, and it claims something S1 doesn't build.** "Every join falls inside a window" is true by construction. "Bad alignment shows a warning and override" is not part of S1. Replace it with tests like these:
    - N parts give N−1 buttons.
    - Each button seeks to the frame at join−1.5 s and pauses at join+0.5 s.
    - Each works by keyboard.
13. **The R2 and R4 Booster cells say "gap", but partial work exists on main.** "Your winners" is there (ledger-core.ts:221-229), and so are four rule gates. Mark these "main" to match the table's own rule.

### Missing items
- **The top-ranked problem has no slice for its cause.** You can't start a fresh project on Editor main. The fix is #26's `video_project.py` init, or Rep7's "hash named files into a new sources.json". S3 only moves an error earlier.
- **The camera-plus-screen workflow stays impossible.** Prepare still refuses a mismatched pair (story_support.py:93-94), and parts only play one after another (production_preview.py:485). S3 would warn about Herk's core workflow (A 8:05) without enabling it. Say so plainly, or put the two-scene layout forward as a decision.
- **No re-check after frame rounding.** #25 moves edges into the pause, or to the word edge where words touch. Rounding to the frame clock (PIPELINE.md:50) can push an edge back into a word. Add a check of the actual join times in preview-status.json against the words. This risk is unverified.
- **Edit's keep-length trims stay unflagged.** #25 does not touch edit-lib.mjs. The gap is listed, but no slice covers it.
- **Silent data loss in the Lab.** More than 50 notes drops all of them on save (workspace.ts:22, 27). This is S and high value.
- **Cheap wording fixes from Rep6 are dropped:**
  - "Selected" is always lit (ShowcasePage.tsx:467).
  - The editor kit reports success while blocked (StudioPage.tsx:342-344).
  - RenderBrief has the same blank 24/48-hour cells as the Booster (Rep6 R10). Share one wording.
- **#26's handle bug needs a fix, not just an owner question.** Adopt #25's method in the #26 rebase.

### Order: change it
1. **Merge #25, then S1.** S1 is safe because #26 barely touches review_page.py.
2. **Lab: rebase #31 first, dropping the ops/mission policy edits. Then S2, then S4.** #31 merges with 0 conflicts and gets S2's check through `videoHere` for free. S4's acceptance must name the record. A re-render arrives as a new row (workspace.ts:75-85), so the old row's prep should say "No checked cut".
3. **Decide #26's split before S3, S5 and S6b.** All three edit #26's files (workbench.mjs, workbench.html, home.mjs, production_quality.py). Small slices first make an L, high-risk rebase worse. Land the init and empty state first, then rebuild S3 and S5 on top.
4. **Add the Lab notes fix and the RenderBrief wording fixes in parallel.** All are S.
5. **Do S8, then S9, after the #41 rebase.** S9 must add the swap history.
6. **Hold S7 until the owner decides about the shape.**

The ranking itself is sound. The path is not, because R0 is P0 and no step in it does a rebase.