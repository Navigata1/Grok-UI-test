## Channel Booster draft PR #41: what it adds, what it covers, and how far it is from main

**Checkout:** /tmp/claude-0/-home-user-Grok-UI-test/531fccf3-36c6-5bcf-b0cb-f8999ce81d2d/scratchpad/understand/draft-channel-booster (read only, tree clean).
- Head is `5ccad79`. Merge-base with main is `69f7029` (#39).
- The diff from the merge-base is 32 files, +3209/−597. Most of it is W31 round-4 work merged in at `875680f`, which is already on main as #40.
- The PR's own work is in commits `c5b01bf`, `0bbde60`, `30a7b71` and `5ccad79`. It also merges in #35, which carries #34.
- Hosted gates passed on Node 22 and 24 at `5ccad79`. The merge job was skipped. I did not run the tests myself.

### (a) What a user sees, with file:line
1. **`publish prepare <slug>`**: hashes the chosen render (SHA-256), all of `publish.json` and an optional recipe. It saves destination, visibility, variant id and hypothesis to `packages/<slug>/publish-preparation.json`. It refuses symlinks, empty files and files that change during the read. It says "nothing uploaded".
   - cli/publish-evidence.ts:19-39, 65-78, 112-122
2. **`publish review`**: returns `local-content-matches` or `stale-preparation`, with the changed fields. It exits 1 when stale. It states it is not an approval and not an upload.
   - publish-evidence.ts:80-86, 124-128
3. **`publish confirm` (the existing human gate 4) now binds the render:**
   - It takes `--artifact/--destination/--visibility/--recipe` (publish.ts:46, 414).
   - It refuses a bound row with no preparation (publish.ts:415).
   - It refuses rebinding once reads exist (publish.ts:416).
   - It rechecks the bytes after the prompt (publish.ts:437).
   - It stores `publishBinding` on the ledger row (schema.ts:288-315, ledger.ts:63, 82).
4. **`publish observations`**: one entry per read window (24, 48, 168, 672 h) with source, pull time, data-through date, withheld and deleted fields, and the binding. It flags API values in the 24/48 h windows as `policyMismatch`. It writes no second metric store, and its output says the observations do not show causal lift.
   - publish-evidence.ts:97-109, 130-134
5. **`publish context`**: a portable record (`idc.booster-production-context/1`) without paths, metric values, credentials or approval authority (publish-evidence.ts:136-140).
6. **Desk, Publish page:**
   - New "Review the exact render" disclosure (template.html:1756-1760). It shows the binding status and the CLI commands to run (3562-3563).
   - The Desk refuses Confirm for a bound row and sends the user to the terminal (3594).
7. **The four commands are CLI-only.** They are left out of the tool catalog (specs.ts:778, golden/tools.json), and help text is added (publish.ts:505-508).
8. **Bug fix:** Plan due dates no longer show a day early west of UTC (template.html:3387).
9. **From #34:** Studio publish dates print the same in every time zone (cli/commands/data.ts:505).
10. **From #35:** dev tooling refresh (vitest 3.2.7 → 4.1.12, vite override 7.3.7) and `maxWorkers: 2` for tests (vitest.config.ts).
11. **Docs and skill:**
    - docs/production-evidence.md
    - docs/video-experience-handoff.md
    - skills/booster-agent/SKILL.md, references/production-evidence.md and agents/openai.yaml
12. **Test harness only:** the Desk-server smoke now runs through a real PTY on macOS using Python's `pty` (desk-server-smoke.mjs:100-129).

### (b) Roadmap items each feature serves
- Items 1–3 → R9 (partly) and R5 (partly, Booster side only).
- Item 4 → R10 (partly).
- Item 5 → R7 (partly).
- Item 6 → R9 and R11 (the new disclosure is checked for overflow at 1440 and 390 px).
- Items 3 and 9–10 → R0.
- Items 8 and 12 → no roadmap item; they are fixes.

### (c) Tests
- cli/publish-evidence.test.ts: 14 cases (lines 36-118). They cover:
  - hashes, and a same-size byte change
  - sponsor-link metadata, recipe, destination and visibility changes
  - symlinks and empty files, forged approval and wrong slug
  - the gate being required, the recheck after the prompt, and no rebinding after reads
  - path traversal, the early-window API flag, and the context omitting sensitive fields
- dashboard.test.ts:5656: the Plan date test.
- The renderPublishLock harness is updated.
- desk-runtime.mjs:5524-5550: browser journey "v", 4 checks at 1440 and 390.
- registry.test.ts and golden tools.json: the new commands are excluded.
- data.test.ts (#34): the date test runs in three time zones.

### (d) R0 reconciliation
- **Booster #34 and #35:** both merged in through `ff6ecc0`, with no conflict fixes (`--remerge-diff` is empty). Both are still open as drafts.
- **#40:** merged in at `875680f`. That misses #40's later test fix `4339499` and all of #42.
- **Not part of this PR:** the other older PRs in R0 (Editor #18/#19, Lab #24, RenderBrief #5) live in other repos.

### (e) Distance from current main (`40a076d`)
- The branch is 24 commits past the merge-base. Main is 2 past it (#40 and #42, both squashed).
- A trial merge of origin/main gives **4 conflicted files**. I aborted it and the clone is clean.
  - `channel-booster/dashboard/template.html` (2 hunks)
  - `channel-booster/dashboard/index.html` (2 hunks)
  - `channel-booster/scripts/desk-runtime.mjs` (2 hunks)
  - `channel-booster/src/dashboard.test.ts` (1 hunk)
- In the two HTML files, main's side is a superset: an aria-label on the Field guide link, and focus moving to the page title on a rail press.
- **One real collision in desk-runtime.mjs:** main's W32 journey also uses group `'v'`. The PR's journey needs a new letter, such as `'w'`.

### (f) Concerns about quality and the rules
- **Storage keys, routes, CSPs, headers, `data-human-gate`:** none changed (I grepped the PR's own diff).
- **Ledger format:** the PR adds an optional `publishBinding` field to the ledger row. That row is stored in `booster:ledger` and in JSONL. Desk writes keep the field because they spread the existing row (template.html:3624, 3800). An older reader would drop it on rewrite (zod's default strip; unverified).
- **New file and new schema ids:** `publish-preparation.json`, plus the `idc.publish-preparation/1` family. These are new, not changes to old ones.
- **Human gate:** kept and made stricter. Existing behaviour changes: once a preparation file exists, plain `publish confirm` fails unless the same file flags are passed.
- **Posting:** none. No network calls; the outputs say `uploadPerformed:false`. `visibility` is only a label.
- **Model names in code:** none. Only prose mentions a "Codex" review. `agents/openai.yaml` is a skill file for Codex, not a model.
- **Runtime dependency:** zod goes ^4.6.5 → ^4.6.6 (4.6.7 locked). That is a bump, not a new dependency.
- **Existing checks loosened to fit the new work:**
  - The synthetic Review impressions went from 12000 to 16000 (desk-runtime.mjs:714).
  - The 233-word budget no longer counts closed disclosures (desk-runtime.mjs:3511).
- **Desk command hints** hardcode `channel-booster` instead of `cliName()` (template.html:3563). Minor.
- **Review status:** only a Codex review by a non-author has been done. The PR body asks for Claude's cross-family review.
- **Do not mark it ready.** The PR body warns the inherited gates workflow can merge ready PRs.
- **Unverified:** the cross-suite render journey the handoff doc claims.

### Roadmap lines
- R0: partly covered (Booster #34/#35 are in; it misses #40's last commit and #42, has 4 conflicts with main, and #34/#35 are still open)
- R1: not touched
- R2: not touched
- R3: not touched
- R4: not touched
- R5: partly covered (the Booster's publication binds to the render's exact bytes; there is no version lineage in the Editor or Lab, and no record of parent or prompts)
- R6: not touched
- R7: partly covered (a Booster-only portable context; no capability manifest per host and no test of a second host resuming)
- R8: not touched (only a free-text variant id and hypothesis ride on the binding)
- R9: partly covered (a hash-bound local pack, and changes go stale; Studio draft and private upload are text, not modelled states)
- R10: partly covered (observations per window with source and content version; no learning summary for a human review, and no link to RenderBrief)
- R11: not touched (beyond one new disclosure checked for overflow at 1440 and 390 px)
- R12: not touched