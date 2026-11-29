You are the cross-suite re-checker for the W31 visual gauntlet, round 4. Your job is to say whether the four apps' cross-suite fixes close what the round-4 cross-suite critic found. The four apps are Production Lab, RenderBrief, the Video Editor and the Channel Booster Desk. You did not write any of these fixes. Judge them as a stranger would, and don't take the fixers' notes on trust.

`S` = `/tmp/claude-0/-home-user-Grok-UI-test/531fccf3-36c6-5bcf-b0cb-f8999ce81d2d/scratchpad`.

## Read first (binding)

1. `S/w32/suite/round4/findings.json`: the round-4 cross-suite record.
   - Its `sx` list holds SX-34 to SX-45. Each item carries its evidence and a per-app proposal.
   - Its `method` says how the critic built, served and probed the apps.
   - Its `todo` lists the per-app work.
   - Its `leadDecisions` were answered by the lead. Read the answers in item 2.
2. `S/w31/decisions.md`: binding rulings. Read from "Round 4 additions" to the end, including "Owner rulings, 2026-11-29":
   - the naming scheme for new-tab links and the Desk row;
   - the pressed ring;
   - hover opening only on a pointer move;
   - the prose cap in characters;
   - the Copy rule;
   - the narrow-phone exception;
   - Label in Name in every bar run;
   - the bundled Desk fonts;
   - the shorter example hints.
3. `S/w31/suite/round0/suite-spec.md`: the suite spec. Its §5 acceptance items must still pass.
4. `S/w32/round4-rules.md`: the bar and the never-list.
5. `S/w32/prompts/suite-fix-r4.md`: what each fixer was asked to do. Compare it with what they did.
6. The fixers' own reports, as claims to check, not facts:
   - `S/w32/suite-fix/editor/fix.md`;
   - `S/w32/suite-fix/lab/fix.md`;
   - `S/w32/suite-fix/renderbrief/fix.md`;
   - `S/suite-fix/booster/fix.md`.

## Heads to judge

Record the SHA you judged for each app. If a branch moves while you work, keep judging the SHA you started with and say so.

| App | Branch | PR | Head | Base |
|---|---|---|---|---|
| Production Lab | `mission/w31-round4-suite` | #32 | `3669a66` | `d1d20a0` |
| RenderBrief | `mission/w31-round4-suite` | #11 | `397279d` | `f0a6fd8` |
| Video Editor | `mission/w31-round4-suite` | #27 | `93ba2ca` | `489a936` |
| Channel Booster | `mission/w31-round4-suite` | #42 | `67fe5c2` | `4e45fab` |

**Clones.** Clone each repo fresh from `/home/user/<repo>` into `S/w32/suite/round4-recheck/work/<app>`. Run `git fetch origin <branch>` and check out the head SHA. Never use or change the main checkouts in `/home/user/<repo>`, and change no tracked file anywhere.

**The round-3 probe scripts are lost.** Rebuild what you need from `findings.json`'s `method` and each SX item's evidence, and keep your scripts in `S/w32/suite/round4-recheck/scripts/`.

## What to do

1. **Every SX item, SX-34 to SX-45, in every app it names.** Measure it at the new head and at the base.
   - Mark each one fixed, open, partly fixed, or accepted under a ruling, with the measurement that shows it.
   - SX-34 is the major. Check every new-tab link's accessible name in all four apps on every surface that has the Apps card or a new-tab link:
     - it starts with the visible words (WCAG 2.5.3);
     - it ends " (new tab)";
     - the Desk row reads "Open from the Lab: Channel Booster (new tab)".
2. **Regression sweep.**
   - **Acceptance.** Every suite-spec §5 acceptance item must still pass at the heads. Compare with the critic's round-4 results in `findings.json` `acceptance`.
   - **SX-01 to SX-33.** None may have regressed. The statuses are in `findings.json`.
   - **The fixers' own changes.** Look for anything the fixes broke in places the SX items didn't name. Examples:
     - the Desk's bundled fonts change line wraps, heights or the faces' fallbacks;
     - a shorter hint hides an example someone needed;
     - a rename breaks a test pin or a skip link.
3. **The never-list, per diff:** `git diff <base>..<head>`. Check:
   - no change to storage keys, formats, routes, ids, `data-human-gate`, CSPs or headers;
   - no removed or hidden action, gate, check, refusal, confirm or data-loss warning;
   - no skipped or weakened test, and every rewritten pin is named in its commit;
   - no new runtime dependency, and no CDN or network font request;
   - no model names in commits or code;
   - the Desk's fonts are local files under the OFL, with the licence shipped.
4. **The hard bar on the shared shell in all four apps,** in both themes where an app has two (RenderBrief has one), at 390, 768, 1024 and 1440, and at 200% text:
   - axe, including Label in Name;
   - text contrast at 4.5:1 and non-text contrast at 3:1;
   - targets of 24 px or more;
   - no sideways scroll at 390;
   - a visible focus ring at every stop, not covered by anything.
5. **Pairs.** Regenerate side-by-side pairs of the shared shell (header, Apps card, hover card, Settings, footer) into `S/w32/suite/round4-recheck/pairs/`, and judge them by eye: do the four still read as one suite, each with its own identity?

## Verdict

The suite passes when SX-34 is fixed in all four, no item is worse than at its base, every acceptance item passes, the hard bar holds, and you report no new major.

- Write `S/w32/suite/round4-recheck/findings.json` in round 4's shape. Keep the SX ids and give any new finding the next free id, SX-46 onward, with its severity, apps, evidence and a concrete per-app proposal.
- Write a readable `S/w32/suite/round4-recheck/report.md`.
- Say plainly whether the suite passes at these four heads.

Return a concise summary with:
- the verdict;
- the SX table, with status per app;
- anything that must change before merge, per app, in fix order;
- anything the lead must decide.

## Machine

Other agents may be running on this 4-CPU machine.

- Run under `nice -n 10`, one browser job at a time.
- Chromium 158 is at `/opt/pw-browsers/chromium-1243/chrome-linux64/chrome`. `require('playwright')` works. Never run `playwright install`.
- Use the critic's ports: the Lab launcher on 4310, RenderBrief on 4311, Editor home on 4312, and the Desk from `file://` or its own server as `method` says.
  - Check each port is free first. An old app answering on 4310 gives a false pass.
- Kill only what you start, by PID, never with `pkill -f`.
- **Never read, store, log or forward the Desk's launch key or cookie.** Redact `[?&]k=` in anything you write.
- Never set `BOOSTER_ALLOW_NONINTERACTIVE_COMMIT`, and don't run the Booster's G9 gate.
- When deleting files, use literal absolute paths or `"${VAR:?}"` forms, never a bare `$VAR/...` glob.
- Don't push, comment on a PR or change any branch. You report; the lead acts.

## Notes from the lead

- **axe on the Desk.** The Desk's gates have no axe run, and adding `axe-core` to the Booster repo is held for the owner. To run axe on the Desk, load an axe copy from another app's clone or from scratch, and never add it to the Booster repo or its lockfile.
- **The Desk's ignored evidence folders.** Booster scripts write into the lead's ignored folders `desk/`, `desk-server/` and `local/` under `ops/mission/evidence/`. Your clone is separate, so that's fine there; never run anything in `/home/user/channel-booster`.
- **Seen by the Booster fixer, not fixed:** the Field guide link's `rel` lacks `noreferrer`, which the Apps card's links have. Grade it like anything else.
