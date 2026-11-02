# W31 suite spec: shared tokens and shared components

Round 0, cross-suite critic. Every app's round-1 fix plan follows this spec for the elements listed here. Where an app plan and this spec disagree about a shared element, this spec wins. Each repo's stricter rules still win (for example the Lab's 12 px floor and RenderBrief's motion rules). No gate, refusal, data-loss warning, pinned id, storage key, route or security header changes because of this spec. A wording or behaviour pin that this spec moves is rewritten and named in its commit, as the gauntlet allows.

Evidence: `findings.json` (same folder), the paired sheets in `pairs/`, and live measurements in `work/component-table.json` and `work/probe.json` (script `work/scripts/probe.mjs`).

The rule in one line: **the suite chrome and the component anatomy are the same in all four apps; identity lives in the mark, the wordmark, the display face, the palette and each app's signature surfaces.**

---

## 0. What stays each app's own

| Slot | Production Lab | RenderBrief | Video Editor | Channel Booster Desk |
|---|---|---|---|---|
| Mark (header and favicon) | **a new mark of its own** (today it shows RenderBrief's Scene Aperture "R", see SX-01). For example a carbon/paper split square. | Scene Aperture "R" (RenderBrief's only) | Garnet dot after the wordmark | Lamp dot |
| Wordmark | Barlow Condensed 700, 25 px (21 px on a phone) | "RenderBrief" serif + italic "Studio" | Instrument Serif 26 px | Syne 700, 20 px (18 px on a phone) |
| Display face (titles) | Barlow Condensed | Barlow Condensed, serif accents | Instrument Serif | Syne |
| Body face | Manrope | Manrope | system-ui (see D6) | IBM Plex Sans |
| Palette | Carbon chrome (header and rail stay carbon in both themes), paper work area in Light | Carbon shell around the warm-paper work plane; one look, no Light theme (D3) | Garnet: violet-black, cream, garnet red | Near-black Grok dark, white pill primary |
| Signature surfaces | Scene strip, player | Studio, Showcase, Product story, Identity (brand pages keep their brand CTAs, radii and motion) | Transcript, draft review | Score sliders, YouTube feed preview |

Everything below is shared. `--mono` is IBM Plex Mono everywhere.

---

## 1. Tokens

### 1a. Colour roles (add to every app's token blocks; values per app unless given)

The conventions' set stays (`--bg --panel --panel-2 --raised --ink --muted --line --line-strong --primary --primary-ink --accent --accent-ink --accent-soft --good --warn --bad --good-soft --warn-soft --bad-soft --backdrop --shadow`). Add these names, spelled exactly like this in all four:

| Token | Use | Rule |
|---|---|---|
| `--field-line` | Border of inputs, selects, textareas, option pills, file pickers | ≥ 3:1 against `--panel` and `--bg`. Today the Lab is 2.37:1 dark and 2.34:1 light, RenderBrief 2.54:1 carbon and 2.09:1 paper; the Editor and Desk plans already add it. |
| `--field-bg` | Field fill | Dark: `--bg`. Light: the lightest surface. |
| `--fill-hover` | Hover fill on secondary, ghost, rail, chips, rows | RenderBrief's `--hover-fill` is renamed to this. |
| `--fill-selected` | Selected or pressed fill: rail current, checked option pill, pressed theme segment, selected filter | Separate from `--raised` (see 1f). |
| `--primary-hover`, `--accent-hover` | Hover on the filled roles | No `filter: brightness()` anywhere. |
| `--bad-ink`, `--bad-hover` | Text and hover on the danger button | RenderBrief's `--danger-ink` is renamed to `--bad-ink`. |
| `--accent-edge` | Light theme only: the 1 px edge of the amber button | ≥ 3:1 on its surface (the Desk plan's `#9E7200`). |
| `--placeholder` | Placeholder text | `= --muted` (≥ 4.5:1). |
| `--shadow-pop`, `--shadow-dialog` | Hover cards and menus; dialogs | 1f |

### 1b. Semantic hues (one meaning, one hue band, in all four)

| Role | Hue band | Suite value (dark / light) | Notes |
|---|---|---|---|
| `--accent` (a person decides) | 34 to 45° | per app | The only amber. Never for selection, links, hovers or the side-panel toggle. |
| `--warn` | 20 to 30°, and ≥ 8° from `--accent` | **`#F5934A` / `#8F4300`** in all four | Measured ≥ 6.27:1 on every dark surface and ≥ 4.63:1 on every light surface (RenderBrief paper included). Today warn sits 2 to 6° from amber in every app, and the three plans that move it each pick a different orange. |
| `--good` | 120 to 150° | per app | The Editor's lime (84°) moves into the band; the Lab and Desk `#4CC27A` gives 7.01:1 on the Editor's dark surfaces. |
| `--bad` | 350 to 10° | per app | RenderBrief paper keeps its darker values (the shared light pair is only 4.31:1 there). |

### 1c. Shape (the conventions' round language; Lab and RenderBrief move to it)

| Token | Value | Applies to |
|---|---|---|
| `--r-pill` | 999px | Buttons, header controls, chips, pills, theme pair, option pills, rail items, filter tabs |
| `--r-field` | 12px | Inputs, selects, textareas, command boxes, `pre` |
| `--r-chip` | 8px | Inline code chips, `kbd`, small tiles |
| `--r-pop` | 12px | Hover cards, the Apps card, menus |
| `--r-card` | 16px (nested 12px) | Cards and dialogs |

RenderBrief's brand pages (Product story, Identity, the splash and the Showcase hero) keep their own brand components. The operator shell, the paper plane and every shared component use these tokens.

### 1d. Type scale (px; an app on rem keeps a 16 px root. The Lab sets `:root{font-size:14px}`, so it stays on px)

| Token | Size | Face and weight | Use |
|---|---|---|---|
| `--fs-micro` | 11 | mono, uppercase | Rail counts and timecodes, only where the repo allows 11 (the Lab uses 12) |
| `--fs-label` | 12 | mono 500, uppercase, `.1em` | Card labels (`h3`), rail group labels, table heads, theme segments, Settings section heads |
| `--fs-meta` | 12 | body 400 | Chips, job words, captions, footer, hints |
| `--fs-small` | 13 | body | Hover cards, the Apps card, notices, small buttons, disclosure summaries, field labels |
| `--fs-body` | 14 | body 400, line-height 1.5 | Body, buttons, inputs, option pills. The Editor's 15 goes; Compact keeps 14 (the Desk plan's 13 goes). |
| `--fs-lead` | 16 | body | Lead lines, verdict sentences |
| `--fs-sub` | 20 | display | Sub-sections, the inspector heading |
| `--fs-section` | 24 | display | Major sections on a work page (Brief, Scenes, Prompt pack), dialog titles |
| `--fs-page` | **28** (24 at ≤ 760) | display | The page title, one per page (`h2`; RenderBrief keeps its `h1`) |
| `--fs-display` | 36 (30 at ≤ 760) | display | The work object's own title on its page only: Lab Production, RenderBrief Studio and Showcase |

Today's page titles are 40/700 (Lab), 40/500 (RenderBrief), 30/400 (Editor) and 19/700 (Desk). The plans would make them 40, 40, 30 and 24.

Page head anatomy, in all four: the title on its own line, then the purpose line (≤ 12 words, `--fs-body`, `--muted`, 4 px below), then the controls. The Desk's one-row "h2 and purpose" head goes.

Prose is capped at 72ch, `h2` to `h4` use `text-wrap: balance`, and numbers in data use `tabular-nums`.

### 1e. Spacing and sizes

| Token | Comfortable | Compact | Notes |
|---|---|---|---|
| `--sp-1` … `--sp-8` | 4, 8, 12, 16, 20, 24, 32, 40 | n/a | The one scale |
| `--card-pad` | 18px 20px | 14px 16px | Already used by the Lab, Editor and Desk |
| `--section-gap` (between cards) | 20 | 14 | |
| `--field-gap` | 14 | 10 | |
| `--h-btn` / `--h-btn-sm` | 36 / 28 | 32 / 28 | The Lab's 40 goes. Never under 32 on a phone. |
| `--h-field` | 40 | 36 | |
| `--h-hdr` (header controls) | 32 | 32 | Apps, chips, the header action. Today 36/36/30/26. |
| `--h-rail` | 40 | 32 | |
| `--h-opt` (option pill) | 36 | 32 | |
| Targets | ≥ 24 px on desktop, ≥ 32 px on a phone | same | |

Compact changes heights, padding and gaps only, never text size.

### 1f. Elevation, motion and focus

- **Dark:** `--raised` is lighter than `--panel`.
- **Light:** `--raised` is the lightest surface (white or the app's paper), so cards float. Today the Lab's `#E6DFD1` and the Desk's `#E4E1D7` are darker than their panels (1.24 and 1.31:1), so their cards sink; the Editor's white floats. Selected and pressed states use `--fill-selected`, never `--raised`.
- `--shadow-pop`: `0 12px 32px` at `rgba(0,0,0,.5)` in Dark, and at `rgba(<ink>,.16)` in Light.
- `--shadow-dialog`: `0 16px 48px` at `.55` in Dark and `.18` in Light. The 60 px shadows go.
- **Motion:** one rule inside `@media (prefers-reduced-motion: no-preference)`: background, colour and border at `.12s ease`, and the disclosure chevron's `rotate`. No other animation.
- **Focus:** one ring everywhere, `outline: 2px solid var(--ink); outline-offset: 2px`. It sits on the control a person sees, never on a hidden or tiny inner input. Option pills and file pickers draw it with `:has(input:focus-visible)`. No scrolling box cuts it. The Workbench's gold 3 px ring goes.

---

## 2. Components

### 2.1 Frame (SX-02)

- The content box is `width: min(100% - 2 * var(--gutter), 1240px)`, centred. `--gutter` is 24 px (16 px at ≤ 760). Inside it sit the rail (208 px), a 28 px gap, then main.
- At 1440 every app's mark starts at x = 100 and its theme pair (or RenderBrief's last control) ends at x = 1340. Today they start at 28, 16, 124 and 100.
- **Lab and RenderBrief:** the header band and the rail's carbon may run to the viewport edges, and the paper work area may run to the right edge, but every item aligns to the frame.
- **Editor:** today `.wrap` puts its 24 px padding inside the 1240 box (content 1192 wide). Move the padding outside.
- At 761 to 1099 the rail may narrow (RenderBrief's 88 px icon rail is allowed). At ≤ 760 it becomes the pill scroller with edge fades, and the current pill scrolls into view.

### 2.2 Header (SX-10, SX-11)

- **Desktop:** one row, 64 px tall, with a bottom rule (`--line`; `--chrome-line` on the Lab and RenderBrief bands).
- **Order:** mark and wordmark · Apps · (space) · status chips · at most one app control · theme pair, last.
- **Gaps:** 12 px between groups, 8 px between chips.
- **Header controls:** `--h-hdr` 32 px pills, 1 px `--line-strong` border, `--ink` text at 13 px/500 with a 14 px icon. This covers Apps, the Lab's New production, RenderBrief's Ctrl K and the Desk's AI toggle.
- **Chips:** 32 px, 1 px `--line`, `--muted` text at 12 px in the body face (the Lab's mono chip goes), with a 7 px dot.
- **No filled primary in the header.** The Lab's white "New production" becomes a header control and keeps its name and position (pinned). The page's one primary lives in the page.
- **Phone (≤ 760):** at most two rows, at most 112 px. Row 1: mark and wordmark, Apps, space, then the theme pair (RenderBrief: Ctrl K). Row 2: the chips (they shrink with an ellipsis; the whole text is in their card), then the app control on the right.
- **Compact theme pair (≤ 760):** two 32×32 segments with 16 px sun and moon icons, `aria-label` "Light" and "Dark" (the accessible names the tests use stay), and `aria-pressed`. Width check at 390: Lab 332 px and Desk 346 px (wordmark 18 px) fit in 358 px.
- Today, Apps sits on row 1 in RenderBrief and the Editor but on row 2 in the Lab and the Desk.

### 2.3 Apps switcher (SX-04, SX-05; the text stays verbatim)

**Trigger:** a header control with the 14 px grid icon and "Apps", plus `aria-expanded` and `aria-controls`.

**Card:**
- `role="group"`, `aria-label="Apps"`, `popover="manual"`.
- Width `min(380px, 100vw - 32px)`, padding 12px 14px, `--r-pop`, `--raised`, 1 px `--line-strong`, `--shadow-pop`.
- Body face, 13 px/1.5.

**Each row**, in suite order, is a two-column grid with 8 px block padding and a 1 px `--line` rule between rows:
1. Name: 13 px/600, `--ink`.
2. Job words on their own line: 12 px, `--muted`. RenderBrief's inline "name + job" goes.
3. Right column, spanning lines 1 and 2: either an optional status pill (only the hub, the Lab, shows these) followed by **Open**, or the **You're here** pill on the current app's row.
   - **Open:** the word "Open" plus a 14 px arrow-up-right icon with a 4 px gap. Only the word is underlined. 13 px/500, at least 24 px tall (32 on a phone). The ↗ text glyph and "Open↗" without a gap go.
   - **You're here:** the pill component (2.8).
4. Start line, full width: the where-text (12 px, `--muted`), then the **command chip** and **Copy** on the same line when they fit. They wrap as one unit and never split.
   - Command chip: mono 12, `--bg` fill, 1 px `--line`, `--r-chip`, padding 2px 6px, `white-space: nowrap`. Today the Editor shows bare mono text with no chip.
   - Copy: `.btn.sm`.

**Closing line:** 12 px, `--muted`, with a 1 px `--line` rule and 10 px padding above it.

**Every surface that shows Apps shows exactly this:** Editor home, the Workbench and every `review.html` (today the review card has two rows and its own closing line), and the RenderBrief brand pages / and /identity. The Showcase stays without it (tested).

### 2.4 Status chips and storage words (SX-12)

- Apps that keep work in browser storage use RenderBrief's vocabulary, word for word, with each short form at ≤ 400 px:
  - "Saved in this browser", short "Saved". This replaces "This browser only" (Lab) and "this browser only" (Desk).
  - "Not saved: this tab only", short "Not saved": warn dot and warn text.
  - "Saved data set aside", short "Set aside", where the app sets data aside.
- The Desk with a workspace keeps "Saved to <folder>". The Editor's bare folder chip reads "Folder: <name>".
- The chip's card starts with the state in words. Tone is neutral when saving works and warn when it does not. RenderBrief's green "good" dot becomes neutral.
- Pins to rewrite and name: Lab `App.tsx:229`, Desk `dashboard.test.ts:1864`.

### 2.5 Theme pair and theme behaviour (SX-14)

- **The pair:** a container with 3 px padding, 1 px `--line` and a `--panel` fill. Segments are 28 px (32 px on a phone, as icons), mono 12 uppercase `.08em`. The pressed segment is `--fill-selected` with `--ink` text.
- **Default:** Dark. Light comes only from the person's pick or from "Match my device".
- **Before paint:** the theme is applied before first paint (all four already have a boot script).
- **In "Match my device":** the pair presses the theme in use. That is what the Lab, Editor and Desk do today (measured), so the Desk plan's step 10 "neither pressed + Auto tag" is dropped.
- **Remembered per app.** The apps are separate origins, so there is no cross-app sync.
- **`meta[name=theme-color]`:** equals the header background in the current theme. Today only the Lab and RenderBrief set it.
- **The Lab keeps carbon chrome in Light** (identity). RenderBrief has one look (D3).

### 2.6 Hover cards (SX-13; behaviour already shared and unchanged)

- **Behaviour (measured the same in all four):** opens on hover after 120 ms and on keyboard focus. A tap pins it. Escape (in capture), a press outside or focus elsewhere closes it. One open at a time. Top layer. 6 px from the trigger. 16 px inside the viewport.
- **Look:** `--raised`, 1 px `--line-strong`, `--r-pop`, padding 12px 14px, 13 px/1.5 in the body face, `--shadow-pop`.
  - `role="tooltip"` cards: `max-width: min(360px, 100vw - 32px)`, `max-height: min(60vh, 420px)`.
  - `role="group"` cards with commands: up to `min(560px, 100vw - 32px)` wide, `max-height: calc(100dvh - 32px)`, and a bottom fade only when the card still scrolls.
  - Today the radius is 8 / 3 / 12 / 12 px, there are three shadow recipes, and the Editor's cards are 380 px wide at 14 px.
- **Triggers:**
  - The ⓘ is 24×24 (32×32 on a phone), `--muted`, turning `--ink` on hover or open.
  - Word triggers use a dotted underline and keep the surrounding colour.
  - Navigation links use a solid underline, never amber on hover.

### 2.7 Buttons (SX-03, SX-19)

| Role | Look |
|---|---|
| `.btn` (secondary) | 36 px, `--r-pill`, padding 7px 16px, 14 px/500, gap 8, 16 px icon. `--panel-2` fill, 1 px `--line-strong`, `--ink` text. The Lab and RenderBrief transparent-outline secondary goes. |
| `.btn.primary` | `--primary` fill, `--primary-ink` text, weight 600, no border. One per view. |
| `.btn.human` | `--accent` fill, `--accent-ink` text, weight 600; in Light, a 1 px `--accent-edge`. Only with `data-human-gate`. |
| `.btn.danger` | `--bad` fill, `--bad-ink` text, weight 600. Only for an irreversible removal or reset decision, and it keeps `data-human-gate` where it is a gate. |
| `.btn.ghost` | Transparent, 1 px `--line`. For quiet repeated row actions, always visible. |
| `.btn.sm` | 28 px (32 on a phone), padding 3px 11px, 13 px/500 |

States, in all four:
- **Hover:** secondary and ghost get `--fill-hover`; primary, human and danger get their `-hover` token.
- **Pressed:** `:active:not(:disabled)` gets `translate: 0 1px`, with no transition on it.
- **Disabled:** `--panel-2` fill, `--muted` text, `--line` border, no opacity, default cursor. The opacity .5, .55 and .6 recipes go.
- **Busy:** `aria-busy="true"` at full opacity, with a static loader icon before the label.

### 2.8 Fields, option pills, pills

**Fields:**
- `--h-field`, `--r-field`, padding 8px 12px, 14 px, `--field-bg`, 1 px `--field-line`.
- Invalid fields get a `--bad` border, with the message under the field linked by `aria-describedby`. No browser validation bubble: forms are `noValidate`, with inline messages.
- Select: `appearance: none` with a 12 px chevron 12 px from the right edge, in `currentColor`.
- Number fields: no spinners. Textareas: `field-sizing: content; resize: none`.
- File picker: a `label.btn` with a visually hidden input. The ring draws through `:has()`.

**Option pill (`.opt`), used for Theme, Density, Clock and any radio set (SX-09):**
- `--h-opt`, `--r-pill`, padding 6px 14px 6px 10px, 1 px `--field-line`, 14 px.
- The radio dot is drawn with `appearance: none`: a 14 px circle with a 1.5 px `--field-line` border.
- Checked: an `--ink` border with a 6 px `--ink` centre, and the pill gets `--fill-selected` plus a 1 px `--ink` border.
- The ring is on the pill.
- This replaces the Lab's bare amber radios, the Editor plan's check mark and the native dots in RenderBrief and the Desk.

**Pill (status, SX-20):**
- 22 px, `--r-pill`, padding 2px 9px, mono 12, **sentence case**, `.02em`.
- Tones: good, warn and bad (soft fill with tone text); neutral (`--panel-2` with `--muted`); quiet (no fill, 1 px `--line`, `--muted`).
- "You're here" is a neutral pill.
- The Editor's and Desk's 11 px UPPERCASE pills and RenderBrief's sans pill go.

### 2.9 Notices and status lines (SX-16)

- **One look:**
  - a 3 px left rule in the tone colour;
  - a tone-soft fill over `--panel` (the info tone has no fill and a `--line-strong` rule);
  - a 16 px icon: check-circle, alert-triangle, x-circle or info;
  - 13 px text, padding 10px 14px, radius `0 var(--r-field) var(--r-field) 0`.
- **Tones:** info, good, warn, bad. These map from the Lab's good/warn/bad, RenderBrief's info/success/warn/error, the Editor's warn/bad and the Desk's status/refusal.
- **Placement:** the visible line sits directly after the control row that acted. The single pinned live region (`role="status"`) may stay where it is, visually hidden, as RenderBrief's plan does. Page-level results and storage alerts go in a banner under the page head (the Lab's dock is allowed for those only).
- **Toasts:** only for a success that needs nothing more (Desk).
- **The `.decide` callout** (amber 3 px rule on `--accent-soft`) is only for where a person decides.

### 2.10 Disclosure

`details.more > summary`:
- 13 px, `--muted` (`--ink` on hover and when open), at least 28 px tall (32 on a phone).
- A 12 px chevron icon (2.14) before the label rotates 90° when open, with no ▸ ▾ glyphs.
- The summary says what is inside and how many ("Steps (12)").
- Panel and drawer variants share the marker and the label.

### 2.11 Dialogs (SX-18)

- Native `<dialog>` or the in-page alertdialog, vertically centred.
- Width `min(520px, 100vw - 32px)`, padding 24, `--r-card`, `--panel`, 1 px `--line-strong`, `--shadow-dialog`.
- Title in the display face at `--fs-section`; body 14/1.6.
- Actions on one row, right-aligned, 24 px below the text, in DOM order Cancel → secondary → decision, gap 10. At ≤ 480 they stack full width in the same order.
- Cancel focused, one at a time, Escape and backdrop cancel, focus returns, and the words stay (gate rules).
- Irreversible removal (the Lab's "Remove from archive", RenderBrief's resets, the Desk's deletes) uses `.btn.danger` and an alert-triangle icon in the title.

### 2.12 Rail (SX-08)

- Items: `--h-rail`, `--r-pill`, padding 8px 14px, `--muted` text, turning `--ink` with `--fill-hover` on hover.
- **Current:** `--fill-selected` with a **1 px `--ink` border**, `--ink` text at 600, and `aria-current="page"`. The border is what clears 3:1; today the fills alone are 1.24 to 1.38:1 in all four. This replaces the Lab's amber bar, RenderBrief's 10% fill and the plain raised pills.
- Group labels: `--fs-label`. Counts (mono 11/12) are right-aligned, and only counts that ask for action.
- Settings is last, after a 1 px divider. RenderBrief may keep it pinned to the rail's foot. Icons are allowed only where the rail collapses to icons (RenderBrief at 761 to 1099).

### 2.13 Settings (SX-09)

- **Page head:** as in 1d.
- **Layout:** a grid with a sticky table of contents (168 px, `top` = header + 16), a 32 px gap, then the section cards, which fill the column (RenderBrief's 768 px cap goes).
- **Table of contents:** 13 px `--muted` links. The section in view gets `aria-current="location"`, `--ink` and `--fill-selected` (all four plans add a scroll spy).
- **Section order:** Account (first, pinned), Appearance, Dates and times, <app profile>, Connections, Data, About.
- **Section card:** `--r-card`, `--card-pad`. Its heading is a card label (`--fs-label`, mono, uppercase). RenderBrief keeps its `h2` elements and restyles them; the 24 px display headings go.
- Fieldset legends are 13 px/500 in `--ink`. Choices are option pills (2.8).
- Under Appearance, "Saved in this browser." (or RenderBrief's one-look line, D3).
- Connections rows: name, a status pill, one sentence, and an ⓘ card holding the command.

### 2.14 Footer, tab title, favicon, icons (SX-15, SX-21, SX-26)

- **Footer:**
  - Text: `<App name> <version> · <build hash> · About`, for example "Channel Booster 0.1.0 · 572ff3cc1060 · About". The doctrine detail and file count move to About. The hash is omitted only where the app has none.
  - Style: 12 px body face, `--muted`, with a 1 px `--line` rule and 32 px of margin above. It spans **main's column** (it starts at main's left edge, as the Lab and RenderBrief do today; the Editor and Desk move it out from under the rail). About is underlined `--muted`, turning `--ink` on hover, with a ≥ 24 px target.
- **Tab title:** `<Page> · <App name>`, using exactly the switcher name ("Production Lab", "RenderBrief", "Video Editor", "Channel Booster"). The home page uses `<App name>` alone. The "IDC" prefix and the "— Truth to Screen" tagline go.
- **Favicon:** the app's own mark.
- **Icons:**
  - One geometry: lucide paths on a 24-unit view box, stroke 1.75, round caps and joins, `currentColor`, `aria-hidden`.
  - Sizes: 16 px in controls (`1.15em` in running text) and 14 px inside 12 to 13 px text.
  - The Lab and RenderBrief set `strokeWidth={1.75}` on lucide-react. The Editor and Desk inline the same path data as an SVG sprite, with no dependency and the ISC licence line in About › Licences.
  - No text glyphs as icons (↗ → ▸ ▾ ✕ ✓ ▷). The lamp and garnet dots are marks, not icons.

---

## 3. Decisions the four take together

| ID | Decision | Recommendation |
|---|---|---|
| D1 | Interactive cards (`role="group"`: Apps, the store chip with a link, command cards) open on keyboard focus today, which costs 5 to 6 Tab stops per pass through every header (measured: Lab 5, RenderBrief 6, Editor 6, Desk 6). The Lab (B-27) and Desk (R-4) critics both deferred it here. | **Adopt in round 1, all four together:** group cards open on hover and on Enter, Space or click, not on focus; tooltip cards keep opening on focus. Rewrite conventions §3, W30 journey q and each app's focus-open pin in the same round. If any app can't, none changes. |
| D2 | The Lab hides RenderBrief's start line while RenderBrief runs, and it alone shows live status pills. | Keep the status pills (the hub knows). Show every non-current row's start line in all four; this is the same text, so no start-line wording changes. |
| D3 | RenderBrief has no theme pair. | Accepted as identity (one look: a carbon shell around a warm-paper plane). Ctrl K holds the last header slot. RenderBrief's Settings › Appearance says so in one line, and conventions §4 records the exception. |
| D4 | What the theme pair shows in "Match my device" | The theme in use is pressed in all four. No "Auto" tag. |
| D5 | Shape language | Round (1c), the conventions' "white pill" language, so the Desk's look stays. The Lab and RenderBrief move their operator controls. RenderBrief's brand pages keep their brand shapes. |
| D6 | Body face. Conventions §6 name IBM Plex Sans for all four, but the Lab and RenderBrief use Manrope and the Editor uses system-ui. | Amend §6 so `--display` and `--body` are identity slots and `--mono` is shared. The Editor's unbundled system-ui renders differently on every computer. Recommended: the Editor home and the Workbench bundle a body face under `font-src 'self'` (as they already do for Instrument Serif and Plex Mono), and `review.html` keeps the system stack because of its CSP. If the Editor keeps system-ui, its shared components must still match 1d's sizes and weights. |

---

## 4. What each fix plan changes to follow this spec

**Production Lab** (`lab/round0/fix-plan.md`)
- **Step 1:**
  - add `--field-line`, `--field-bg`, `--fill-hover` and `--fill-selected` (the plan's `--seg-hover` and `--seg-selected` alias them for the scene strip), plus `--bad-ink`, `--bad-hover` and `--shadow-pop`;
  - make light `--raised` the lightest surface;
  - set `--warn` to `#F5934A` / `#8F4300` instead of `#FF9447` / `#9C3D00`.
- **Step 2:** page 40 → **28** (24 on a phone); section 28 → **24**; sub 20; production title 46 → **36** (`--fs-display`); dialog titles 24.
- **Step 4:**
  - radii 3/6/8 → 1c tokens; buttons 40 → 36; secondary becomes the filled `--panel-2` style;
  - Settings radios become option pills, and step 18's round ring on the radio moves to the pill;
  - pressed is `translate: 0 1px` instead of the inset overlay;
  - icons stroke 1.75 (as planned).
- **Step 5:** tone visuals per 2.9. The visible line sits by the acting control where one exists (export menu, Format, Send); the dock is for page-level results and storage only.
- **Step 14:** do **not** add the Scene Aperture mark to Home. Give the Lab its own mark in the header and the favicon (SX-01).
- **Step 15:** dialog actions are right-aligned. "Remove … from archive" uses `.btn.danger` (it keeps `data-human-gate`).
- **Step 17:**
  - 2.1 frame;
  - 2.2 header (New production becomes a header control; chips use the body face, 32 px);
  - phone rows with the compact theme pair (this answers the plan's cross-suite request);
  - "Saved in this browser".
- **Footer:** add the build hash. **Tab titles:** as planned.

**RenderBrief** (`renderbrief/round0/fix-plan.md`)
- **Step 1:**
  - add `--field-line` (2.54:1 on carbon and 2.09:1 on paper today; this is missing from the plan) and `--fill-selected`;
  - rename `--hover-fill` → `--fill-hover` and `--danger-ink` → `--bad-ink`;
  - move `--warn` into the band (`#ffc15a` sits 2° from amber; the plan leaves it);
  - `--card-shadow` becomes `--shadow-pop`.
- **Step 2:** page `h1` 40 → **28**; Studio sections 28 → **24**; the project title stays 36; Settings section headings become card labels; rail labels 11 → 12.
- **Steps 3 and 5:**
  - `.btn` 3px → pill; fields 12; cards 16; hover cards and the Apps card 12;
  - secondary becomes the filled `--panel-2` style;
  - the Apps card per 2.3: job words on their own line (as planned), a mono "You're here", a 12 px closing line with its rule.
- **Step 4:** tone names and visuals per 2.9.
- **Step 8:**
  - 2.1 frame;
  - the Apps trigger becomes a 32 px pill;
  - the storage chip moves to the right cluster, before Ctrl K;
  - the rail current gets a 1 px `--ink` border (1.24:1 today; not in the plan);
  - the Apps switcher on / and /identity (as planned).
- **Footer:** add the build hash; About in `--muted` with an underline.
- **Brand pages:** keep their brand CTAs.

**Video Editor** (`editor/round0/fix-plan.md`)
- **Step 1:** `--field-line` is already planned. Add `--fill-hover` and `--fill-selected`. Use the shared warn pair. Move good from lime into the green band.
- **Step 2:** rename `--t-*` → `--fs-*`; body 15 → **14**; lead 19 → 16; `h2` 30 → **28**; the brand stays 26.
- **Step 3:** disabled per 2.7 (no `.55` opacity); option pills use the drawn dot, not a check mark; `.btn.sm` 13.
- **Step 7:** the Workbench and `review.html` get the full shell and the verbatim switcher per 2.3, including **command chips** (today the commands are bare mono text) and the SVG Open arrow.
- **Header:** the Apps trigger 30 → 32; chips 28 → 32; the frame padding moves outside the 1240 box.
- **Rail current:** a 1 px `--ink` border.
- **Pills:** sentence case, 12 px (`Not approved` keeps its text and its `.pill` class).
- **Footer:** into main's column. **Tab titles:** `<Page> · Video Editor`.

**Channel Booster Desk** (`booster/round0/fix-plan.md`)
- **Step 4:** make light `--raised` the lightest surface (not `#E6E5E0`); add `--fill-selected` for the rail, the theme segments and checked option pills; use the shared warn pair (the plan's `#F5934A` / `#8F4300` already is it).
- **Step 5:** page 24 → **28**; card labels 11 → 12; Compact keeps body 14.
- **Step 6:** header controls 26 → **32**.
- **Step 7:** icon stroke 1.5 → **1.75** with lucide geometry.
- **Step 10:**
  - drop the "Auto" tag (D4);
  - phone row 1 holds the lamp and wordmark (18 px), Apps and the compact theme pair; row 2 holds the chips and the AI toggle;
  - the Apps trigger text becomes `--ink`;
  - "Saved in this browser".
- **Step 15:** the stage head becomes two lines (title, then purpose). Rewrite the plan's new "h2 and `<p>` share a row" test.
- **Footer:** "Channel Booster 0.1.0 · 572ff3cc1060 · About", in main's column.
- **Pills:** sentence case, 12 px.
- **Apps card:** "Open" + SVG arrow with a gap; a `--muted` 12 px closing line with its rule.
- **Tab title:** `<Page> · Channel Booster`.

---

## 5. Cross-suite acceptance (round 1)

Re-run `work/scripts/probe.mjs` against the four apps. It needs the Lab launcher on 4310 (which starts RenderBrief on 4311) and the Editor home on 4312 with the lived fixture; the Desk runs from file://. Stop every server afterwards. These must hold at 1440 dark unless noted, with ±1 px tolerance:

1. **Header:**
   - 64 px tall in all four;
   - mark left edge at x = 100 and last header control right edge at x = 1340 in all four;
   - Apps trigger, chips and the header action 32 px tall with radius ≥ 16 px;
   - no filled primary in any header.
2. **Apps card:**
   - 380 px wide, radius 12, padding 12/14;
   - closing line 12 px with a top rule;
   - "You're here" in IBM Plex Mono 12 with no border;
   - every command in a `code` chip with radius 8;
   - every Open link holds an `svg` and no "↗" text;
   - texts verbatim on Editor home, the Workbench, `review.html`, and the Lab, RenderBrief and Desk surfaces that show Apps.
3. **Hover cards:** radius 12, padding 12/14, 13 px, the `--shadow-pop` recipe. In Light, the card background is lighter than or equal to the panel behind it.
4. **Type:**
   - every page title computes to 28 px (24 at 390), apart from the work-object titles at 36;
   - card labels are mono 12 uppercase;
   - body 14 px;
   - pills mono 12 in sentence case.
5. **Controls:**
   - `.btn` 36 px pill, `.btn.sm` 28 px;
   - fields 40 px with radius 12;
   - every field border ≥ 3:1 against its fill and its parent, in every theme;
   - the rail current item's indicator ≥ 3:1;
   - option pills carry the ring on the pill.
6. **Footer:** matches `^(Production Lab|RenderBrief|Video Editor|Channel Booster) \d+\.\d+\.\d+( · [0-9a-f]{7,12})? · About$`, and its left edge equals main's left edge.
7. **Titles and icons:**
   - `document.title` ends with ` · <App name>` or equals it;
   - favicons differ across the four;
   - no two apps share a mark.
8. **Theme behaviour:** in "Match my device" with the OS in Light, the Light segment is pressed in the Lab, Editor and Desk.
9. **Phone (390):** the header is at most 2 rows and at most 112 px; row 1 holds the mark, Apps and the theme pair (RenderBrief: Ctrl K); no sideways scroll.
10. **Sheets for the critics:** regenerate `pairs/` (headers, Apps cards, hover cards, Settings 2×2, footers, dialogs, focus-option). The cross-suite critic signs off when no SX finding at major remains.
