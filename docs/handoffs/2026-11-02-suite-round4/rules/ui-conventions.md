# UI conventions for the Navigata1 apps

Channel Booster Desk sets these; RenderBrief, the video editor and Production Lab follow them so all four feel like one
product. They are short on purpose. `w29-desk-plan.md` (same folder) shows them applied to the Desk in full.

## 1. Layout

- Three columns on a wide screen: **rail** (208 px) · **main** (fluid, max 1240 px for the whole page) · optional
  **side panel** (380 px, docked from 1100 px). Between 761 and 1099 px the side panel is a drawer; at 760 px and below
  it is a bottom sheet with 16 px gutters.
- **Header**: one row on desktop, at most two on a phone (≤ 112 px tall at 400 px). App name, then status chips (where the
  data lives, a key number), then the side-panel toggle, then the theme pair last. No tagline.
- **Footer**: one line: version or doctrine hash and an "About" link to Settings. Methodology lives in About.
- **A page** = an `h2` and one sentence of purpose (≤ 12 words), then the controls, then the result. Cards group what
  belongs together; a card that has nothing to show hides instead of saying so, unless the whole page is empty.
- **Phone (400 px)**: no sideways page scroll, 16 px gutters, controls stack, tables scroll inside their own box, every
  select wide enough for its longest option, date and time inputs at least 210 px wide.

## 2. Navigation

- Group pages **by the job**, at most five groups, each 1 to 5 pages, labelled in two or three plain words ("Find ideas",
  "Make a video", "Learn", "Playbook"). The start page ("Today", "Home") sits above the groups with no label.
- **Settings is always last**, after a divider.
- Rail labels are one or two words. The page heading may be a little longer ("Videos" → "Your videos").
- Counts sit right-aligned in the rail item in mono 11 px; only counts that ask for action.
- On a phone the rail becomes a sideways scroller of pills; group labels become thin dividers (labels kept for screen
  readers); the current page scrolls into view.
- Page ids never change for a rename. An old page that moved (Desk: Profile → Settings › Channel) stays reachable by its
  old id through an alias.

## 3. Hover cards and disclosures

Use the Desk's component as is (`w29-desk-plan.md` section 2: markup, CSS, script, tests; the shipped code is in `channel-booster/dashboard/template.html`).

- **Hover card** (`.hc-t` + `.hc`): short reference, up to ~80 words: why, thresholds with their evidence tags, rule ids,
  a command to copy, a link. Opens on hover (120 ms) and keyboard focus; a tap opens and pins it; Escape, a press outside
  or focus elsewhere closes it; one open at a time. It sits in the top layer (`popover="manual"`) so no scrolling box
  clips it, and stays 16 px inside the viewport.
- **Text-only card**: `role="tooltip"`, trigger has `aria-describedby` (screen readers hear it without opening it) and
  `aria-expanded`. **Card with a link, button or command**: `role="group"` with `aria-label`, trigger has `aria-expanded`
  and `aria-controls`, no `aria-describedby`.
- Triggers: dotted-underline words ("Why", "How it's scored", "Details") or an ⓘ icon with an `aria-label` naming the
  subject. 24 × 24 px minimum, 32 × 32 on a phone. Never inside a `<label>`; right after it.
- **Disclosure** (`<details class="more">`): long result content a person may want whole: prompts, step lists, raw
  numbers, passed checks, all rows past the first few. The summary says what and how many: "Steps (12)", "5 passed".
- **Never hidden behind either**: an error, a refusal, a failed check, the action to take, anything a gate asks or
  records, a warning about losing data. Those stay on the page.
- Numbers in cards come from the app's engine (thresholds and tags), never typed into the markup.

## 4. Settings page

Every app has a Settings page with these sections, in this order (skip one that has nothing in it):

1. **Appearance**: Theme (Dark / Light / Match my device; Dark by default), Density (Comfortable / Compact).
2. **Dates and times**: Clock (Device default / 12-hour / 24-hour), time zone shown read-only with a live example.
3. **<App> profile**: the app's own editable settings, saved through the app's existing guarded save, never a new path.
4. **Connections**: each outside service or tool as a row: name, a status pill, one sentence, and a card with the exact
   command or steps to change it. A setting that a gate or a terminal-only command protects is **shown, never switched**
   here: state plus the command.
5. **Data**: where the data lives (in plain words, per host), export, import (behind its gate), reset display
   preferences (preferences only, never data).
6. **About**: version, build hashes, where it is running, how scores should be read, links to the guide, licences, keys.
7. (Later) **Account**: sign-in, when authentication arrives. It goes first in the list.

Persistence: per-browser conveniences (theme, density, clock, last page, panel open) in `localStorage` under an
app prefix (`booster.desk.*`), every read and write in try/catch, and the page works when storage throws (say so in
Appearance: "This page can't remember preferences here."). Anything that must be shared or kept goes through the app's
store or files, never `localStorage`.

## 5. Writing

- Plain, short, active, the way a knowledgeable person talks to a friend at work. Second person. Present tense.
- One sentence of purpose per page, ≤ 12 words. Labels 1 to 4 words. Buttons are verbs ("Score", "Save to bank",
  "Confirm published").
- No em-dash asides, no "not X but Y", no stock phrases ("seamlessly", "unlock", "leverage", "in order to").
- No engine words on the page: no slugs, no ids, no ISO times, no `key=value` dumps, no rule numbers. Titles instead of
  slugs; "5 Oct, 2:05 pm" instead of an ISO string; "53 days overdue" instead of "1263 h overdue". Rule ids, thresholds
  with their [house]/[sourced]/[unverified] tags, commands and file paths go in cards.
- Say what happens and who decides: "You approve every gate." Name the consequence before the button that causes it.
- Empty states say what to do next, in one line: "Bank three ideas from Outliers."
- Errors say what went wrong and the fix, in the page, never only in a toast.
- Gate dialogs keep their tested words; change them only with the gate's own tests.

## 6. Themes and tokens

- Every colour is a token on bare `:root` (dark); the light block only redefines tokens. No hex or rgb outside the token
  blocks, no colour in an inline `style=`.
- Token set: `--bg --panel --panel-2 --raised --ink --muted --line --line-strong --primary --primary-ink --accent
  --accent-ink --accent-soft --good --warn --bad --good-soft --warn-soft --bad-soft --backdrop --shadow`, fonts
  `--display` (Syne), `--body` (IBM Plex Sans), `--mono` (IBM Plex Mono), all inlined.
- Roles: white pill (`.btn.primary`) for the main action; **amber (`.btn.human`) only where a person decides** (a gate
  opener carries `data-human-gate`); the side-panel toggle is never amber.
- Every text token meets 4.5:1 on the surface it sits on, in both themes (hover cards sit on `--raised`).
- One focus ring: 2 px solid `--ink`, offset 2 px, never cut by a scrolling box. One `transition:` rule, inside
  `@media (prefers-reduced-motion: no-preference)`; no other animation.

## 7. Safety rules that never bend

- Every human gate stays as strong: in-page dialog, Cancel focused, one at a time, its words built from the document.
- A UI pass moves and shortens text; it never removes an action, a gate, a check or a refusal.
- Element ids the tests, tools and engine use stay, or are renamed with every reference and test in the same commit.
- Single file, no new dependency, no remote resource.

## 8. Checking a pass

- Screenshot every page, the side panel and a gate at 1440 and 400 px, dark and light (W29 drove the Desk with Playwright on a
  lived-in test channel; `channel-booster/scripts/desk-runtime.mjs` shows how).
- Count visible words per page before and after; aim to halve the long pages.
- Run the app's own tests and runtime journeys; add a journey for any new component (open, close, keyboard, touch,
  clipping, contrast).
