# W31 visual gauntlet: the four-app suite to production level

The owner asked: analyse and determine all the UI/UX improvements that can be made now to bring this interface to production level by a visual gauntlet's standard, make them, and report back once the tests pass with visual satisfaction.

"This interface" is the suite. Four local apps form one video production product:

| App | Repo (main head at start) | Surfaces |
|---|---|---|
| Production Lab, the front door | /home/user/production-lab (app in production-lab/), 296dbbe | Home; Production (every stage, the brief, scenes, player, editing directions, editor kit); Library (active, archived); Handoffs; Editor outputs; Settings; header Apps switcher, storage chip, theme pair; dialogs (new production, replace scenes, archive removal); export menu; hover cards; status and refusal lines |
| RenderBrief | /home/user/renderbrief, bc35a00 | `/` Product story; `/projects`; `/studio` (Scene Plan, Brief, Prompt pack, Variants, Export, editor framing and captions); `/showcase`; `/identity`; `/settings`; command palette; confirms; hover cards |
| Video Editor | /home/user/video-editor, f273e6f | Editor home (`npm run home`, 127.0.0.1:4312): Home, Cuts, Render, Import plan, Drafts, Edit workspace if present, Settings; the Story Workbench (`/workbench.html`); a draft's `review.html` |
| Channel Booster Desk | /home/user/channel-booster, 027818a | `channel-booster/dashboard/index.html` (built from template.html): Today, Outliers, Idea bank, Package, Thumbnail, Script, Plan, Publish, Review, Videos, Retro, Plays, Settings; AI panel; gate dialog; Apps switcher |

## What "production level by a visual gauntlet" means here

RenderBrief's own release bar (`renderbrief/iron_canvas_output/gauntlet-brief.md`) and design QA (`design-qa.md`) set the precedent:
- rendered screenshots are judged by eye, not by build success;
- two blind critic seats;
- a round cap of 3;
- fonts and hierarchy, spacing, viewports, colour and contrast, assets, icons, behaviour, motion and enlarged text each checked.

This pass applies that standard to every surface of all four apps. The shared rulebook is `ui-conventions.md` (copied here from channel-booster `ops/mission/w29-ui-conventions.md`).

## The rubric (score each dimension 0 to 10 per surface)

1. **Layout and grid.** A consistent column structure, max widths, gutters and alignment edges; no orphan blocks or dead space; intentional reflow at 1440, 1024, 768 and 390 px.
2. **Spacing rhythm.** One spacing scale; consistent card padding, section gaps and control spacing; vertical rhythm.
3. **Typography.** A small type scale with clear hierarchy (page title, section, label, body, meta). Prose lines 45 to 90 characters. Comfortable line height. Weight and size contrast that leads the eye. No widows in headings. Tabular numerals for data. No text under 12 px, except mono micro-labels at 11 px.
4. **Colour and contrast.** Token discipline. Text at 4.5:1 or better, and non-text UI and focus at 3:1, in every theme. Both themes equally finished. Semantic colours used consistently: good, warn, bad, and amber only where a person decides.
5. **Component consistency.** One look for primary, secondary, ghost and danger buttons, inputs, selects, chips, pills, cards, tables, menus, dialogs, hover cards and toasts across every page of the app and across the four apps.
6. **States.** Hover, focus-visible, active, selected, disabled, loading, empty, error and success are all designed, never browser defaults or missing.
7. **Iconography and imagery.** One icon family at consistent sizes and stroke, optically aligned with text. Images crisp and intentionally cropped.
8. **Motion and feedback.** Purposeful, quick transitions. No layout shift on load or on open. Reduced-motion parity. Feedback appears where the person is looking.
9. **Hierarchy and focus.** One focal point and one obvious primary action per view. Secondary information is quieter. No clutter or competing emphasis.
10. **Responsive and touch.** No sideways page scroll. Targets at least 24 px (32 px on a phone). The phone layout is designed, not squashed. Tables become cards where needed.
11. **Accessibility.** axe reports zero serious or critical issues. Correct landmarks, labels and names. A sensible focus order. A visible focus ring that is never clipped. 200% text zoom doesn't break the layout.
12. **Polish.** No clipped or overflowing text; truncation shows where more is. Consistent capitalisation and punctuation. Aligned baselines and icon centres. No flash of unstyled or wrong-theme content. A title and favicon. No stray debug text and no console errors.
13. **Identity and suite coherence.** Each app keeps its identity: the Desk's dark Grok-style look, the Lab's carbon and paper, RenderBrief's warm-paper Studio and Scene Aperture brand, the editor's Garnet. They share the header structure, the Apps switcher, the Settings layout, the footer and the hover-card behaviour, so the four read as one family.

## The production bar ("visual satisfaction")

A surface passes when **both** blind critics meet all of these:
- They score it at 8.5 or above on average, with no dimension below 7.
- There is no open blocker or major finding.
- axe shows zero serious or critical issues.
- There is no sideways scroll at 390 px.
- Contrast checks pass in every theme.

The suite passes when every surface passes and the cross-suite critic reports no major inconsistency. There are three rounds at most; whatever remains after round 3 is reported honestly.

## Rules that never bend (from the earlier passes and each repo's own rules)

- A visual pass never removes an action, a gate, a check, a refusal or a data-loss warning, and never hides something a person needs to decide behind a card or fold.
- Human approval states stay human. Imports never self-authenticate.
- Formats, storage keys, routes and ids that tests or sibling apps rely on stay as they are. So do security headers and host/origin checks.
- The shared Apps switcher text is verbatim in all four apps:
  - **Rows, with their job words:**
    - Production Lab: "Plans and handoffs"
    - Channel Booster: "Ideas, packaging, publishing"
    - RenderBrief: "Briefs, scene plans, client review"
    - Video Editor: "Cuts, drafts, kept outputs"
  - **The current-app pill:** "You're here".
  - **Start lines** follow `decisions` from W30; keep whatever each app ships now, unless all four change together.
  - **The closing line:** "Each opens in a new tab. If one doesn't open, start it with its command."
- No new runtime dependency and no remote resource or CDN. No credentials. No test is skipped or weakened. A wording pin may be rewritten and is named in its commit.
- Each repo's own rules win where stricter: RenderBrief `CODING_STANDARDS.md`, the gauntlet brief, motion with a pause control and reduced-motion parity; the editor `AGENTS.md`, `CLAUDE.md` and `skills/idc-video-edit/SKILL.md`; the Booster gates.
- CI now runs on every PR:
  - **Lab:** `pnpm run verify` plus `scripts/test_v2_verification.py`.
  - **RenderBrief:** lint, typecheck, test, build, e2e on Chrome, audit, and the ops/mission verify scripts.
  - **Editor:** pipeline, home, skills, editing, lint, build and home e2e.
  - **Booster:** gates.yml.

  Local runs use `/opt/pw-browsers/chromium`, through `LAB_CHROMIUM_PATH`, `RENDERBRIEF_CHROMIUM_PATH` and `EDITOR_CHROMIUM_PATH`, or an override config outside the repo. Browser evidence goes to scratch, never to tracked files (`LAB_EVIDENCE_DIR`, `RENDERBRIEF_EVIDENCE_DIR`, `EDITOR_E2E_DIR`).

## Environment

- **Machine:** 4 CPUs, shared, so run one heavy browser suite at a time.
- **Toolchain:** Node 22, pnpm 10 (CI pins 11), Python 3, ffmpeg. Dependencies are installed in all four repos.
- **Chromium:** `/opt/pw-browsers/chromium`. Never run `playwright install`.
- **Ports:**
  - Lab: 4310, and 4311 for the RenderBrief preview it starts.
  - RenderBrief standalone: 4180 or 5180.
  - Editor home: 4312, and Remotion 8770.
  - Booster Desk: its own ports, from a pty. It is mostly judged from `file://` with the desk-runtime fixtures.
- **Commit trailer**, at the end of every commit message:
  `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>` and `Claude-Session: https://claude.ai/code/session_01JVnpiUTqZPKEEwBs9azRKX`.

  Match each repo's commit style (Booster uses a `type(scope):` prefix; the others use plain imperative sentence case). No model identifiers anywhere else.
