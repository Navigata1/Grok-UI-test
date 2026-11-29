# W31 decisions (lead, on the owner's behalf; binding for every builder and critic)

These settle the open choices in `suite/round0/suite-spec.md` §3 and the app plans. Where an app's fix plan disagrees, this file wins, then the suite spec, then the app plan. Each repo's stricter rules still win (gates, pins, the Lab's 12 px floor, RenderBrief's motion rules).

## Suite-level

- **D1: group cards open on intent, not on focus. Adopted in all four this round.**
  - **Which cards:** `role="group"` cards (the Apps card, the storage chip's card when it holds a link, command and recipe cards).
  - **Opening:** they open on hover (after 120 ms) and on Enter, Space or click of their trigger. The trigger is a real `<button>` with `aria-expanded` and `aria-controls`.
  - **Closing:** Escape returns focus to the trigger.
  - **Not on focus:** Tab passes the trigger without opening the card. Opening it puts its links in the Tab order, right after the trigger.
  - **Tooltip cards:** `role="tooltip"` cards (ⓘ, words) still open on focus.
  - **Tests:** each builder rewrites its own app's focus-open test pin and names it in the commit.
  - **Conventions:** the Booster builder also amends `ops/mission/w29-ui-conventions.md` §3 in channel-booster to say this.
- **D2:** the Lab alone keeps live status pills. Every non-current row shows its start line in all four apps; the start-line wording doesn't change.
- **D3:** RenderBrief keeps one look (a carbon shell around warm paper) with no theme pair. Ctrl K holds its last header slot. Settings › Appearance says so in one line.
- **D4:** in "Match my device", the theme in use is pressed. There is no "Auto" tag.
- **D5:** round shapes, using suite-spec §1c tokens. RenderBrief's brand pages (Product story, Identity, the splash and the Showcase hero) keep their own brand components.
- **D6: the Editor's body face.**
  - Editor home and the Workbench bundle **IBM Plex Sans** (variable, latin), served under `font-src 'self'`. Copy the file from `channel-booster/channel-booster/dashboard/fonts/ibm-plex-sans-latin-wght-normal.woff2` (SIL OFL 1.1) and add its licence line in About › Licences.
  - `review.html` keeps the system stack, because of its CSP, but matches the spec's sizes and weights.
  - It's a font file, not a dependency.
  - `--display` and `--body` are identity slots; `--mono` (IBM Plex Mono) is shared.
- **The Lab's mark:**
  - **What it is:** the Lab gets a mark of its own and stops using RenderBrief's Scene Aperture "R" in the header and the favicon. Make it a simple geometric SVG: a rounded square split into a carbon half and a paper half, with a thin `--ink` outline.
  - **What it must not look like:** an aperture, the letter R, a dot or a lamp.
  - **Where it goes:** inline in the header, plus an SVG favicon file. It must read at 16 px.
  - **Colour:** not amber, which means "a person decides".
  - No other app uses it.
- **Frame, header, switcher, chips, buttons, fields, notices, dialogs, rail, Settings, footer, titles and icons:** exactly as suite-spec §1 and §2 say.
- **The Workbench and `review.html`:** both get the suite header and the verbatim switcher (spec 2.3). The Showcase stays without the switcher (tested).
- **Footer build hash:**
  - Use a hash the app already has or can compute deterministically at build time. A git short hash goes in only where the build can read it without network access.
  - The Desk must not embed the commit hash of the commit that contains it (that's circular). It uses its existing build or content hash, or omits the hash.
  - Never let a missing `.git` (CI tarballs, shallow clones) fail a build or a test. Fall back to omitting the hash.
- **Warn hue:** `#F5934A` (dark) and `#8F4300` (light) in all four. RenderBrief uses its paper-safe equivalent if the shared light value fails 4.5:1 on its paper; record it.
- **Light `--raised`:** the lightest surface. Selected and pressed states use `--fill-selected`.

## Never (restated so no builder has to hunt)

- **Gates, refusals, warnings and decisions:** never remove or hide an action, a gate, a check, a refusal, a confirm or a data-loss warning, and never put a decision fact behind a card or fold. Human approval states stay human. Imports never self-authenticate. `BOOSTER_ALLOW_NONINTERACTIVE_COMMIT` is never set on an agent path.
- **Pinned interfaces:** storage keys, formats, routes, ids, the `data-human-gate` attributes, security headers, CSPs and host/origin checks stay as they are.
  - A tested accessible name stays unless suite-spec says otherwise (the theme pair's "Light" and "Dark" names stay).
  - A wording pin may be rewritten only where this spec moves the words, and the commit names it.
- **Dependencies and resources:** no new runtime dependency, no CDN and no remote resource. The editor already has the `@playwright/test` devDependency.
- **Tests:** never skip, disable or weaken a test.
- **Credentials and outside systems:** no credentials anywhere. Nothing touches a real Google account, YouTube or DaVinci Resolve.
- **The Desk's launch key and cookie:** never read, log, store or forward them from another app.
- **Third-party UI:** don't restyle Remotion Studio.
- **Git:** never force-push or rewrite history. Don't push or open PRs; the lead does that.
- **Commits:** match each repo's style (Booster `type(scope): …`; the others plain imperative sentence case). End every message with the two trailer lines from gauntlet.md. No model identifiers.
- **Evidence:** browser evidence, screenshots and logs go to scratch, never into tracked files. Use `LAB_EVIDENCE_DIR`, `RENDERBRIEF_EVIDENCE_DIR` and `EDITOR_E2E_DIR` pointed into scratch.
- **RenderBrief's release review:** its exact-head cross-family release review stays pending. Don't claim it.

## Round 2 additions

- **RenderBrief's serif:** RenderBrief keeps its local metric-matched serif. The Gelasio binary is not vendored in W31; it would be a new font binary fetched from outside the suite, which the builders flagged as the owner's call. Typography findings that depend on that face stay open and are reported.
- **SX-29 fixed:** the Lab launcher's RenderBrief detection now takes RenderBrief's old and new page titles (`isRenderBriefPage` in `scripts/app-address.mjs`, lead commit 9ff0cf9).

## Round 3 additions (the final round; branches `mission/w31-round3` from each repo's main after the W31 merges)

- **Editor ruling 1 (B6 words, V2-02):** the gauntlet reading applies. Rewrite the page-side words to say what failed and what to do, and rewrite the pin at `tests/editor-home.spec.mjs` by name in the commit. The server's 502 body and its pin stay as they are.
- **Editor ruling 2 (the transcript's 24 px floor, V2-08):** transcript words are targets inside running text, under WCAG 2.5.8's inline exception.
  - Drop their `min-width`.
  - Keep their target height through line-height: 24 px, and 32 px on a phone.
  - Rewrite the target-size journey by name so it holds `.word` to the inline rule and every other control to the floor.
- **Editor ruling 3 (Copy's width, V2-18):** an accepted difference. The Editor keeps its reserved width, so the change to "Copied" never shifts the layout. The other apps don't change for it this round.
- **Editor ruling 4 (the removal line, V2-10):** keep the pinned words and add the second line the backlog proposes.
- **The Lab's native video controls:** they stay, as rounds 0 and 1 decided. Hiding them removes volume, fullscreen and keyboard seeking. The Production surface earns its score elsewhere.
- **RenderBrief's serif:** still not vendored (unchanged from round 2).
- **Booster evidence:** the lead writes `G*-W31R3-<date>` once at the end of round 3. Builders run the gates but write no evidence files.

## Round 4 additions (the owner's decisions, 2026-11-01; branches `mission/w31-round4` from each repo's main)

- **RenderBrief's serif: Gelasio, bundled (supersedes the round 2 and 3 serif lines).** The owner said go. Gelasio's variable faces (roman and italic; latin, latin-ext, vietnamese) live in `src/fonts/gelasio/` with the OFL text, copied from `@fontsource-variable/gelasio` 5.3.0. `--serif: "Gelasio", Georgia, "RB Serif Fallback", serif`. It is a font file, not a dependency. Typography findings that rested on the stand-in serif are now judged against Gelasio.
- **review.html: the suite's faces and a tab icon (amends D6 and the CSP pin).** The owner said its security policy may widen to load the tab icon and bring in the suite fonts. The page carries Instrument Serif (titles), IBM Plex Sans (body) and IBM Plex Mono inside it as data, plus the Editor home's favicon. Both the meta CSP and the server's `REVIEW_CSP` add exactly `img-src data:; font-src data:`. Every other directive stays. The title is set as the home's page titles are (display face, 400). The wordmark stays drawn.
- **RenderBrief's release review:** still pending and not claimed. The owner will run an OpenAI Codex review from a handoff packet bound to an exact RenderBrief head. A verdict binds only that head; later commits need a delta review.
- **Round 4 is a further scored round at the owner's request.** It uses the same bar, rubric and seats as rounds 1 to 3.
- **The Lab header on narrow phones: an accepted exception to the suite spec's phone header (from the Lab closing verifier, 2026-11-02).**
  - Below 354 px at 100% text, the header takes three rows (141 px). The spec allows two rows and 112 px.
  - This is the deliberate trade for no overlap at enlarged text (V4-01, `bc4e810`).
  - At 390 and wider, at 100% text, the header keeps two rows.
- **Video Editor review page on a phone held sideways (A4-02 / V4-03): resolved without an owner trade.** The verifier measured a layout that keeps both "It approves nothing." and the player's controls in the first screen in 39 of 40 sideways loads. The layout puts the title across both columns at 24 px, with a 120 px player floor. The earlier question to the owner is withdrawn.
- **RenderBrief's four renamed controls (round-4 closing, N-1): the new names stand.** This is a lead ruling, 2026-11-02.
  - **What it overrides:** this is an exception to "A tested accessible name stays unless suite-spec says otherwise". The lead's closing brief told the fixer to change names, not visible words.
  - **The renames:** V4-01 (WCAG 2.5.3, Level A) needs each name to start with the words the control shows. `c5b6efa` did that by renaming:
    - "Play the RenderBrief opening" → "Play the opening";
    - "Import production handoff" → "Import handoff";
    - "Import RenderBrief JSON bundle" → "Import JSON bundle";
    - "Attach review film" → "Attach film", or "Replace film" while a film is attached.
  - **Why they stand:** the names now match what people see, and no visible word changed.
  - **Harness:** `S/w31/renderbrief/capture.mjs` matches both the old and the new names (backup in `capture.mjs.pre-w32r4-names`).
  - **Docs:** RenderBrief's README must use the visible words.
  - **Other apps:** this exception covers only these four RenderBrief names. Every other tested name still stays.
- **RenderBrief's Commands button on a touch screen (round-4 closing pass 2, `e5d6422`): renamed at the lead's request.** This is a lead ruling, 2026-11-02.
  - **The rename:** on a touch screen the button shows the word "Commands", so its name is now "Commands: open commands". The keyboard name, "Ctrl K: open commands", is unchanged.
  - **Why it stands:** the name starts with the word the control shows (WCAG 2.5.3), and "open commands" stays for the browser tests. No test pinned the old touch name, so no pin moved.
- **RenderBrief merged (round 4):** PR #9 merged as `f0a6fd8` on 2026-11-02, after the re-verifier signed off `75c833c`. The two commits share a tree. The release review's delta packet is `S/w32/handoff/renderbrief-codex-review-f0a6fd8.md`.

## Round-4 cross-suite rulings (lead, 2026-11-02, from `S/w32/suite/round4/findings.json`)

- **SX-34 is a major.** It holds the suite's verdict. RenderBrief's round 4 graded the same name a major (V4-01).
  - **One naming scheme for every Apps card row, in all four apps:**
    - Each Open row is named "Open <App> (new tab)", for example "Open Production Lab (new tab)" and "Open Channel Booster (new tab)".
    - The row that opens the Lab for the Desk, in RenderBrief and the Editor, keeps its visible words "Open from the Lab" verbatim. It is named "Open from the Lab: Channel Booster (new tab)".
  - **Any link that opens a new tab** ends its accessible name with " (new tab)". Apps card rows, Settings links, palette rows, provider documentation links, the Lab's "Bring in a plan", the Editor's "Open review" and "Open the Lab", and the Desk's "Field guide" all follow it.
  - **This moves RenderBrief's tested names,** from "(opens in a new tab)" to "(new tab)", and the Booster row as above. It is an exception to "a tested accessible name stays", like the round-4 rename ruling. The new names stand. Each pin is rewritten in the same commit, and the commit names it. No visible word changes.
- **SX-35: suite spec 2.5 is amended.** The pressed theme segment carries a 1 px inset ink ring at 3:1 or more against its fill and the track. The Desk (V4-07) is the reference.
- **SX-36: suite spec 2.6 and ui-conventions §3 are amended.** A hover card opens when the pointer moves on its trigger. A pointerover caused by the page moving under a still pointer, as in a scroll or a route change, opens nothing. A slow move in sub-pixel steps still counts as a move. The Lab and the Desk at `875680f` are the reference.
- **SX-41: suite spec 1d is restated in characters.** Prose runs at most about 90 characters a line. That is 64ch in IBM Plex Sans and 66ch in Manrope, set per face.
- **SX-42: RenderBrief's Copy rule is adopted suite-wide.** Each Copy says its result in the page's one polite status region. It is said again on a repeat, and never over a showing refusal, warning or data-loss line.
- **SX-43: the narrow-phone exception is extended.** Under 360 px, RenderBrief and the Desk may also take three header rows, as the Lab does (141 to 144 px).
- **Label in Name across the suite.** Every app's bar run adds axe's `label-content-name-mismatch` rule, as RenderBrief already does. Where DOM text lacks a space between a label and a count, add the space without changing the visible words.

## Owner rulings, 2026-11-29

- **Booster G8's hint measurement is approved (owner).** In Chromium 158, a text input's `clientWidth` no longer includes its padding. The Desk gate's hint and room checks (s15-cut, t19-type, u9-hints, and the field-break helper) now measure room as `offsetWidth − borders − padding`. That is the same figure as before on Chromium 153. Commit `4339499` on PR #40.
- **Bundle the Desk's faces (owner).** IBM Plex Sans, IBM Plex Mono and Syne are inlined into the single-file Desk as local font data, as RenderBrief bundles Gelasio. The rules:
  - no CDN or network request, with the licences kept (SIL OFL 1.1);
  - the same family names, so nothing else changes;
  - Latin subsets, with only the weights in use.
- **Shorter example hints where they can't fit (owner).** At 390 and 200% text, some example placeholders are wider than their column, for example `#idea-text`. Those hints use shorter example words. Labels, ids and stored values don't change.

## Round-4 re-check rulings (lead, 2026-11-29, from `S/w32/suite/round4-recheck/findings.json`)

- **SX-46 is a major and holds the merge.** The Editor home's Cuts and Drafts pages name their new-tab links without the words they show. Fix it in the Editor before any of the four SX PRs merges.
- **Names, under the SX-34 scheme:**
  - "Open in Studio: <cut> (new tab)";
  - "Open review: <draft> (new tab)";
  - for a recent draft whose link shows the draft's title, "<draft>: open its review (new tab)".
- **The SX-34 tested-name exception extends to the Editor's "Open in Studio" names** pinned at `tests/editor-home.spec.mjs:471`, and to any pin on the Drafts names. Each rewritten pin is named in its commit.
- **The Editor's `@axe-core/playwright` 4.13.0 devDependency stands.** It is dev-only, exactly pinned, and RenderBrief already carries it. Adding axe to the Booster is a separate question held for the owner, because the session's permission check refused the install there.
- **The Desk's fonts are accepted as built:**
  - IBM Plex Sans stays one variable file, smaller than four static files.
  - The faces are inlined at build time, as since `9563809`, not pasted into `template.html`.
- **The Lab's Edit-stage link now shows "Open the Video Editor".** This is accepted: it follows "Open <App>".
- **Follow-ups that don't hold these PRs,** for the next round, in this order:
  1. SX-48: RenderBrief's rail-foot ring at 1024/200%.
  2. SX-47: phone-rail rings in the Lab and the Desk, present at the bases.
  3. SX-50: `noreferrer` on every new-tab link.
  4. SX-49: tooltip cards at 200% text. Spec 2.6 will let a card grow to the room on its side rather than scroll, since a scrolling card has nothing to focus. The ruling is drafted with the fix.
- **Second re-check, `S/w32/suite/round4-recheck/findings.json` `recheck2`:** the suite passes at Lab `3669a66`, RenderBrief `397279d`, Editor `f956b94` and Booster `67fe5c2`. SX-46 and SX-34 are closed in all four.
- **SX-51 is polish and joins the follow-ups, after SX-49.** The custom file pickers show button words their names leave out. They are the Editor's `#edit-file`, `#edit-style-file` and `#transcript-file`, and the Desk's Publish "File A" and "File B". Each is named by its field label, which meets WCAG 2.5.3. The fix will need a ruling on the tested names `editor-home.spec.mjs:1323` and `workbench.spec.mjs:185`.
- **Merged 2026-11-29 under the round-4 authority:**
  - Lab #32 as `751400d`;
  - RenderBrief #11 as `5277259`;
  - Editor #27 as `5201935`;
  - Booster #42 by its gate after the `W32R5` evidence, `9002143`.
