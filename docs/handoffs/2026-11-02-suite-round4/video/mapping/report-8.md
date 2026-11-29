# Video Editor main vs the roadmap

I read `origin/main` at 99a83f6 (after PR #28) in a fresh clone. PR #25 (head 46e3a45) is not on main yet and is 0 commits behind it. Draft PR #26 (45d817f) is 10 commits behind and has conflicts. I changed nothing.

## R0: Reconcile older work
- **Exists:** nothing from #18 or #19 is on main. `video_project.py` is not in main's tree. Both PRs are 176 commits behind, from merge base f273e6f. Draft #26 already folds #19 (with #18) onto W31 base 489a936. It also adds CLI tools for R1, R5, R7 and R12 (#26 `docs/EXPERIENCE.md:5-12`).
- **Gap:**
  - On main, a creator can't start a fresh production.
  - #26 touches 9 of #25's files, including `editing.mjs`, `workbench.mjs`, `workbench.html`, `lib.mjs` and `tests/workbench.spec.mjs`.
  - #26 adds a second page, `story.html`, also titled "Story workbench", beside `workbench.html`. Both are linked from Edit, so a creator would meet two story editors.
  - #26 also updates the Remotion packages.
- **Smallest change:** after #25 lands, open #26 again as fresh drafts. Keep #25's word UI and keep one Story page. Land the initializer and empty state first. **L, high risk.**

## R1: Capture preflight and source pairing
- **Exists:** Story accepts several recordings (`workbench.html:81`), and you attach video locally (`workbench.mjs:1088-1101`). Prepare checks bytes, length and size (`story_support.py:85-97`).
- **Gap:**
  - Video A's "two recordings in" means a face camera plus a screen recording. Prepare refuses two sources whose size or frame rate differ (`story_support.py:93-94`).
  - Irregular frame clocks are refused (`PIPELINE.md:50`). That is common in screen captures (unverified for any given recorder).
  - Assembly only plays parts one after another (`production_preview.py:485`), so there is no face-cam over the screen and no sync offset.
  - The creator learns all this in the terminal, after picking keepers.
- **Smallest change:** when a video is attached, read its width, height and length in the browser. Compare them with the typed length and the other recordings, and warn before any keeper work. **S, low risk.** Frame-rate checks need ffprobe, so take #26's capture CLI (M).

## R2: Reference bank and style recipe
- **Exists:** on a review page you can save a note as a rule that keeps the draft's SHA and the moment (`review_feedback.py:60,91`). Edit loads that file and shows "Noted at … on the draft …" (`edit-lib.mjs:136-143`, `edit-workbench.mjs:150-151`). Story keeps its rules as plain strings (`editing.mjs:139`, `workbench.mjs:903-906`).
- **Gap:** Story refuses the review page's style file (`editing.mjs:130`). A lesson learned on a review never reaches the next Story cut, and Story's rules lose their source. Nothing marks a past video as a reference, like Video A's 27 reels.
- **Smallest change:** let Story's Import profile read `idc.edit-style/1` with the existing `parseStyle`. Show each rule with its moment and draft, as Edit does. Display only, so no format changes. **S, low risk.**

## R3: Never clip a word
- **Exists:**
  - On main, words that straddle an edge are only dropped from captions (`editing.mjs:207`).
  - #25 adds the flag, a one-press move into the pause, "Listen across" and a sound hint. It also adds an Export count with a "Show on Story" button (#25 `editing.mjs` `clippedEdges`/`soundAtEdges`, `workbench.mjs:520,1305`).
- **Gap:**
  - Edit's "keep length" trims parts by milliseconds with no transcript (`edit-lib.mjs:111-120`), so it can still cut a word with no flag.
  - The rendered draft is never checked across its joins. Edges round to whole frames (`PIPELINE.md:52`). The review page only says "Check: speech at part edges" (`review_page.py:722`), and its Play starts at a part's start (`review_page.py:270`).
- **Smallest change:** add "Play across the join" for each part on the review page, playing the rendered file from 1.5 s before to 0.5 s after each boundary. The page script stays static and the CSP doesn't change. **S, low risk.**

## R5: Versioned artifacts and review lineage
- **Exists:**
  - The status file records the plan, map, recipe and source hashes (`production_preview.py:385-399`), and the handoff carries `sha256:<preview>` (`:417-420`).
  - Drafts shows "Changed after its checks" and won't serve a draft whose bytes changed (`editor-home-lib.mjs:224,358-366`).
  - Every row says "Not approved" (`home.mjs:13`), and notes bind to the preview SHA (`review_feedback.py:91`).
- **Gap:**
  - The Editor records no approval, by design. Whether the Lab binds its approval to these bytes is unverified.
  - Drafts details show only the output SHA (`home.mjs:625`), so you can't tell which drafts came from one plan.
  - The returned handoff gets a new id with no parent pointer (`production_preview.py:417`).
- **Smallest change:** in Drafts details, show "Made from plan …, recipe …, N sources". Group rows by `sourcePlan.sourceHandoffId`, read from the existing status file. **S, low risk.**

## R8: A controlled variant matrix
- **Exists:** Drafts opens one review per tab (`home.mjs:641-643`). Edit accepts RenderBrief handoffs (`edit-lib.mjs:23`).
- **Gap:** there is no side-by-side view, like Video A's human edit against AI edit, and no variant or hypothesis label.
- **Smallest change:** a Compare view in Home that plays two ready drafts on one clock from `/drafts/<folder>/preview.mp4`. Home's existing CSP already allows same-origin media (`editor-home-server.mjs:19`). It approves nothing. **M, medium risk.** Do R5's grouping first.

## R11: Adaptive task layouts
- **Exists:** W31 tests check widths from 390 to 1440 px and short windows (`tests/editor-edit.spec.mjs:127`, `review_page.py:381-399`).
- **Gap:**
  - In Story, the player sits only in the Story tab (`workbench.html:161`). Style & review (`:239`) has no picture.
  - A note's moment comes from the last transcript seek, not from where the video is (`workbench.mjs:293-296`).
  - 375 px is not tested.
- **Smallest change:** a "Use the viewer's time" button by the note's Moment field. **S, low risk.** A shared player across tabs would be M.

## R12: Dialogue-first sound and measured output checks
- **Exists:**
  - A CLI reports black and silence below −45 dB, bound to the file's SHA (`production_quality.py:58-82`). The app never shows it.
  - Draft audio is re-encoded to AAC, and `humanAudioReview` is false (`production_preview.py:392,396`).
  - `verify_audio.py` works only for the existing Garnet cuts (`verify_audio.py:2-5`).
  - The profile forces no music and no effects (`editing.mjs:137-138`).
- **Gap:** loudness is never measured. Video B's agent claimed it normalised the audio without showing a number. A quiet camera mic next to a loud screen mic would jump in level, and nothing would show it.
- **Smallest change:** a new, separate report from FFmpeg's built-in `ebur128`: loudness (LUFS), loudness range and true peak, per draft and per part, bound to the draft's SHA. Numbers only, never a pass, and `idc.video-quality/1` stays unchanged. **S–M, low risk.**

## Problems the roadmap doesn't name
1. **Typed length is checked too late.** The attach line says "Check that it matches" but never compares (`workbench.mjs:1098-1100`). A mismatch of more than one frame is refused later, at prepare (`story_support.py:90-91`). Compare the lengths when the video loads. S.
2. **Review notes vanish.** They live only in memory (`review_feedback.py:59`), and the review page has no close warning. Warn when notes haven't been downloaded. S.
3. **Too much hand work.** The creator fills SHA-256 values and paths into JSON by hand and copies five commands (`WORKBENCH.md:9-21`, `home.mjs:604`). A CLI could hash the files the person names into a fresh `sources.json`, leaving the audio choice to them. S–M.
4. **No vertical framing.** Phone footage can't get a device frame inside 16:9. Framing is only fit, fill or punch-in (`edit-lib.mjs:10`).

| item | exists | gap | smallest change | size |
|---|---|---|---|---|
| R0 | #26 folds #18/#19, off main | conflicts with #25; two Story pages | rebase #26 into split drafts after #25 | L |
| R1 | many sources; byte/size checks | camera+screen refused late; no sync or overlay | in-browser size/length preflight on attach | S |
| R2 | review rules carry SHA and time; Edit shows them | Story refuses them; no reference bank | Story reads `idc.edit-style/1`, display only | S |
| R3 | caption drop on main; #25 flag, move, listen | Edit trims unflagged; render joins unchecked | review page "Play across the join" | S |
| R5 | hashes in status; changed-bytes refusal | no lineage shown; no parent link | Drafts lineage line and grouping | S |
| R8 | single-draft review | no side-by-side | Home Compare on one clock | M |
| R11 | W31 width and keyboard gates | player gone while noting | "Use the viewer's time" | S |
| R12 | silence/black CLI only | loudness never measured | separate `ebur128` report bound to SHA | S–M |