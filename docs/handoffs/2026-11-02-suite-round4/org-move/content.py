TRACKS = [
  {"name": "Video Editor", "clips": ["go", "slice", "slice", "slice", "prep", "other", "other", "other"]},
  {"name": "Production Lab", "clips": ["slice", "prep", "other", "other", "other", "other", "other", "other", "other"]},
  {"name": "RenderBrief", "clips": ["slice", "prep", "other", "other"]},
  {"name": "Channel Booster", "clips": ["slice", "prep", "other", "other", "other"]},
]

def pill(k, t): return '<span class="pill %s">%s</span>' % (k, t)
def bars(rows, mx, color="var(--a1)"):
    out = []
    for lbl, v, tip in rows:
        pct = "%.2f%%" % (100.0 * v / mx)
        out.append('<span class="bar-lbl">%s</span><div class="bar-track" style="--ticks:%d"><span class="bar" style="--v:%s;--c:%s" data-tip="%s" tabindex="0"></span><span class="bar-val" style="--v:%s">%s</span></div>' % (lbl, mx, pct, color, tip, pct, v))
    return '<div class="bars">' + "".join(out) + '</div>'

# ------------------------------------------------------------------ STATE OF THE UNION
hero = ('<header class="hero" id="top"><canvas id="hero-canvas" role="img" aria-label="A timeline with four lanes, one per app. Each clip is one of the 26 open pull requests: 6 solid amber clips are verified slices from the video research, 1 pulsing blue clip is the pull request you authorised to merge, 4 blue outlines are the runner preparation, and 15 faint outlines are older or other-seat drafts." '
  'data-visual-thesis="Each clip is one open pull request on its app\'s lane. Solid amber clips passed independent verification and wait on your word. The pulsing clip is #25, authorised and stuck behind a CI service that starts no runner. The work is done faster than it can land."></canvas><div class="hero-fade" aria-hidden="true"></div><div class="hero-content">'
  '<div class="hero-eyebrow">IDC VIDEO SUITE / STATE OF THE UNION V2 / SIGNAL EDITION / 30 NOV 2026</div>'
  '<h1>The work is verified.<br><em>The pipeline is the bottleneck.</em></h1>'
  '<p class="hero-sub"><b>Six slices from your video research passed independent verification and sit as drafts across the four apps.</b> None has run in CI, because GitHub Actions on the personal account starts no runner. The pull request you authorised, Editor #25, is still unmerged for the same reason. Moving the suite into the organisation with working runners is now the highest-value step.</p>'
  '<div class="hero-meta"><span class="hero-chip">DATE <em>30 NOV 2026</em></span><span class="hero-chip">OPEN PRS <em>26 ACROSS 4 REPOS</em></span><span class="hero-chip">STATUS <em>VERIFIED / NOT LANDED</em></span></div></div>'
  '<div class="hero-legend"><div>ONE CLIP = one open pull request</div><div><b>Solid</b> verified slice 6 · <b>pulsing</b> authorised 1 · <b>blue outline</b> runner prep 4 · <b>faint</b> older 15</div></div>'
  '<button class="motion-toggle" id="motion-toggle" type="button" aria-pressed="false">PAUSE MOTION</button><div class="scroll-cue" aria-hidden="true"><span>SCROLL</span><span class="line"></span></div></header>')

s = []
s.append(sec(0, "VERDICT", 'Built and checked, <span class="accent">waiting on a runner.</span>',
  '<b>The suite is in good shape and nothing is on fire.</b> Round 4 is merged on all four apps. Six further slices solve real creator problems and each one passed a verifier who did not write it. What is missing is a CI service that runs, and your word on which drafts to merge.',
  '<div class="grid c2">'
  '<div class="card"><h3><span class="tag">PROVEN</span>Round 4 is on every main</h3><p>The visual gauntlet and the cross-suite fixes merged in all four apps on 29 November: Lab #32, RenderBrief #11, Editor #27 and #28, Booster #40 and #42. The Booster merged through its own gate after all ten gates passed.</p></div>'
  '<div class="card"><h3><span class="tag">PROVEN</span>Six verified slices</h3><p>Each fixes a problem from your two-video research: clipped words at joins, trims inside a word, no way to compare drafts, a stale cut that looked ready, labels that claimed too much, and rule checks that read like approval.</p></div>'
  '<div class="card"><h3><span class="tag">OPEN</span>Nothing has run in CI</h3><p>Every job on the personal account fails in 1 to 3 seconds with no runner and no steps. This has held since 29 November in all four repos. All evidence so far is from local runs and independent verifiers.</p></div>'
  '<div class="card"><h3><span class="tag">MOVED</span>The move to the organisation is prepared</h3><p>You chose to transfer the four repos and add a small hub repo. Four draft pull requests now let one variable pick the runner. I stopped before any transfer, because this session cannot see the organisation yet.</p></div>'
  '</div>'
  '<div class="stat-row">'
  '<div class="stat"><div class="val">6</div><div class="lbl">verified slices, all drafts</div></div>'
  '<div class="stat"><div class="val">31</div><div class="lbl">independent verify rounds</div></div>'
  '<div class="stat"><div class="val">6</div><div class="lbl">round-4 PRs merged on 29 Nov</div></div>'
  '<div class="stat"><div class="val">26</div><div class="lbl">open pull requests in 4 repos</div></div>'
  '<div class="stat"><div class="val">0</div><div class="lbl">CI runs that started a runner</div></div>'
  '</div>'
  '<p class="note">A slice is one user-facing problem fixed end to end. Slices vary in size, from 3 files to 38 commits, so the count is not a percentage of anything.</p>'
  '<div class="verdict-banner"><p><b>Single highest-leverage move:</b> install the Claude GitHub app and Blacksmith on the Island-Dev-Crew organisation, so the four repos can transfer and every draft gets its first real CI run. The companion Plan of Attack lists the steps.</p></div>'))

rows = [
 ("Video Editor", "99a83f6", "#25 authorised; #29, #30, #31 verified drafts", pill("warn", "4 WAITING"), "255 browser tests pass, 1 known failure that is also red on main"),
 ("Production Lab", "751400d", "#33 verified draft", pill("ok", "1 WAITING"), "177 unit and 588 browser tests pass, 0 fail"),
 ("RenderBrief", "5277259", "#12 verified draft", pill("ok", "1 WAITING"), "Verifier pass, round 3; exact-head release review still pending and not claimed"),
 ("Channel Booster", "40a076d", "#43 verified draft", pill("ok", "1 WAITING"), "3,483 tests pass; all ten gates exit 0 at the code head"),
]
s.append(sec(1, "SIGNALS", 'Four apps, <span class="accent">one board.</span>',
  'Each row is one app as it stands on its main branch, with the verified work waiting beside it. Every result here is from a local run or an independent verifier, never from CI.',
  '<div class="tbl-wrap evidence-visualization" data-evidence-source="GitHub pull request listings for the four repos, 30 Nov 2026; PR bodies #29 #30 #31 #33 #12 #43" data-visual-kind="status-board"><table><thead><tr><th>App</th><th>Main</th><th>Verified and waiting</th><th>State</th><th>Latest local checks</th></tr></thead><tbody>'
  + "".join('<tr><td data-label="App"><b>%s</b></td><td data-label="Main"><span class="mono">%s</span></td><td data-label="Waiting">%s</td><td data-label="State">%s</td><td data-label="Checks">%s</td></tr>' % r for r in rows)
  + '<tr><td data-label="App"><b>CI on the personal account</b></td><td data-label="Main">all four</td><td data-label="Waiting">every pull request</td><td data-label="State">' + pill("bad", "NO RUNNER") + '</td><td data-label="Checks">Jobs fail in 1 to 3 s with runner id 0 and no steps. One re-run failed the same way.</td></tr>'
  '</tbody></table></div>'
  '<p class="note">The Editor\'s one known failure is the Import example at 320 px in the local Chromium 158. It fails on main in that browser too.</p>'))

slices = [
 ("Editor #29", "Words clipped at a render's joins", "A Play across the join control on the review page, a re-check of each join after frame rounding, and review notes that ask before they are lost. A press on the player's bar now says what truly happened.", 8),
 ("Editor #30", "Edit trims inside a spoken word", "Edit reads an optional transcript per part and says by each part when its kept window starts or ends inside a word.", 4),
 ("Editor #31", "Versions of one edit looked unrelated", "Drafts says which plan and recipe each draft came from, and Compare plays two drafts on one clock with one sound. New on 30 November, stacked on #29.", 3),
 ("Lab #33", "A stale or broken cut looked ready", "A cut counts as ready only when its bytes match the editor's check. The publish prep names the file and its hash. Notes past 50 are refused in plain words, never dropped.", 6),
 ("RenderBrief #12", "Labels claimed more than was true", "Selected, Saved and Copied only show when the state supports them, and the editor kit says what blocks it.", 3),
 ("Booster #43", "Rule checks read like approval", "The review shows four lens rows and says it is not an approval. A missed read says missed. Keep using is drafted only from 7-day reads, with its numbers.", 7),
]
s.append(sec(2, "WHAT CHANGED", 'Since the handoff: <span class="accent">six problems solved.</span>',
  'Each slice started from a problem in your video research, was built by one agent, and was judged by a second agent from a fresh clone. A branch was pushed only after its verifier passed it.',
  '<div class="grid c2">' + "".join('<div class="card"><h3><span class="tag">%s</span>%s</h3><p>%s</p></div>' % (a, b, c) for a, b, c, _ in slices) + '</div>'
  '<div class="callout" style="margin-top:28px"><p><b>Also done in this session:</b> the follow-ups on #29 and #33 passed and are pushed; the compare slice passed and is draft #31; four draft pull requests (Lab #34, RenderBrief #13, Editor #32, Booster #44) let a variable pick the CI runner.</p></div>'))

s.append(sec(3, "EVIDENCE", 'What the numbers <span class="accent">actually say.</span>',
  'Two views: how much checking each slice took, and what the 26 open pull requests are.',
  '<div class="chart evidence-visualization" data-evidence-source="Workflow journals for waves 1 to 3 and the Booster fix loop; PR bodies" data-visual-kind="ranked-bars" role="figure" aria-label="Independent verify rounds per slice: Editor 29 took 8, Booster 43 took 7, Lab 33 took 6, Editor 30 took 4, Editor 31 took 3, RenderBrief 12 took 3">'
  '<div class="chart-title">Independent verify rounds before each slice passed</div><div class="chart-sub">31 rounds in all · each from a fresh clone · scale 0 to 8</div>'
  + bars([("Editor #29", 8, "8 rounds; the last four chased spoken-status edge cases"), ("Booster #43", 7, "7 rounds; round 6 found a false Promise line on one CLI path"), ("Lab #33", 6, "6 rounds"), ("Editor #30", 4, "4 rounds"), ("Editor #31", 3, "3 rounds"), ("RenderBrief #12", 3, "3 rounds")], 8)
  + '<p class="reading">Reading: later rounds did find real faults, but narrow ones, such as a stale time after a double tap. Rounds past the third mostly cost time. Wave 3 alone used 16 agents and about 1.4 million tokens over 111 minutes.</p></div>'
  '<div class="chart evidence-visualization" data-evidence-source="GitHub open pull request listings, 30 Nov 2026" data-visual-kind="waffle" role="figure" aria-label="26 open pull requests: 6 verified slices, 1 authorised to merge, 4 runner preparation, 4 other-seat drafts, 11 older">'
  '<div class="chart-title">The 26 open pull requests, one cell each</div><div class="chart-sub">Editor 8 · Lab 9 · RenderBrief 4 · Booster 5</div>'
  '<div class="waffle" id="waffle" data-mix="w:6,o:1,t:4,m:4,r:11" aria-hidden="true"></div>'
  '<p class="reading">' + pill("ok", "VERIFIED SLICE 6") + ' ' + pill("bad", "AUTHORISED, BLOCKED 1") + ' ' + pill("info", "RUNNER PREP 4") + ' ' + pill("gray", "OTHER SEAT 4") + ' ' + pill("gray", "OLDER 11") + '</p>'
  '<p class="reading">Reading: 11 of the 26 are from October and have not moved since. They are worth closing or deciding before the move, so the organisation starts with a readable queue.</p></div>'))

strikes = [
 ("", "01 / HIGH · CONFIRMED", "CI on the personal account starts no runner", "Every job in all four repos fails within seconds with runner id 0 and no steps. One re-run failed identically. The likely cause is account-level, such as minutes or billing.", "Move to the organisation with Blacksmith runners. Until then, local runs and independent verifiers are the only evidence."),
 ("", "02 / HIGH · CONFIRMED", "Editor #25 is authorised and still unmerged", "You said to merge it on 29 November. It is signed off, but it has never had a green CI run, so I held it.", "It merges as soon as its checks pass in the organisation. You can also tell me to merge it now on local evidence."),
 ("", "03 / HIGH · CONFIRMED", "This session cannot see the organisation", "Only Navigata1 repos are visible here, so I can prepare the move but not perform or verify it.", "Install the Claude GitHub app on Island-Dev-Crew, then start a session with those repos selected."),
 (" med", "04 / MEDIUM · CONFIRMED", "Two seats touch the same code", "Lab #33 conflicts with the other seat's #31 in three places. Editor slices S3 and S5 wait on your decision about #26.", "Decide #26 and #31 before or right after the move. Whichever merges second needs a merge and a re-check."),
 (" med", "05 / MEDIUM · CONFIRMED", "The Booster merges a pull request the moment it is marked ready", "Its gate squash-merges any non-draft pull request that passes. That is by design, but it means marking #43 ready is the merge decision.", "Keep #43 a draft until you want it merged. In the organisation, the gate also needs permission to write."),
 (" med", "06 / MEDIUM · CONFIRMED", "Verifier evidence lives in a temporary folder", "Screens, probes and logs from 31 verify rounds are in this session's scratch space, which a restart can clear. The findings are kept in each pull request body.", "CI in the organisation becomes the durable record. Nothing is lost that a pull request body does not already state."),
]
s.append(sec(4, "FINDINGS", 'Where things <span class="accent">stand in the way.</span>',
  'Six findings, most serious first. None is a defect in the apps. All are about landing the work.',
  '<div class="strikes">' + "".join('<div class="strike%s"><div class="sn">%s</div><h4>%s</h4><p>%s</p><p class="fix">%s</p></div>' % x for x in strikes) + '</div>'))

s.append(sec(5, "METHOD CHANGE", 'What to keep, change <span class="accent">and drop.</span>',
  'You asked what the faster models make unnecessary. This is my recommendation, based on what the last three waves actually cost and caught.',
  '<div class="keep3">'
  '<div class="card"><h3><span class="tag">KEEP</span>The parts that caught real faults</h3><ul>'
  '<li><b>A verifier who did not write the code,</b> working from a fresh clone.</li>'
  '<li><b>Every new test must fail on the base.</b> It is cheap and it stops tests that prove nothing.</li>'
  '<li><b>The never-list</b> and the human gates. They cost nothing when followed.</li>'
  '<li><b>One problem per pull request,</b> stated in the creator\'s words.</li></ul></div>'
  '<div class="card"><h3><span class="tag">CHANGE</span>The parts that cost more than they return</h3><ul>'
  '<li><b>Cap verify rounds at two.</b> After that, remaining notes go to you as a short list.</li>'
  '<li><b>Let CI run the full suites.</b> Agents re-ran 6 to 9 minute browser suites two or three times per round.</li>'
  '<li><b>Larger slices, fewer waves.</b> Follow-up waves for wording could ride the first build.</li>'
  '<li><b>Merge sooner.</b> Stacked drafts conflict; a green, verified slice should land in days.</li></ul></div>'
  '<div class="card"><h3><span class="tag">DROP</span>The parts the organisation replaces</h3><ul>'
  '<li><b>Two-hour check-ins</b> that poll a CI service that never runs.</li>'
  '<li><b>Hand-run gate evidence files</b> for gates CI can run. The terminal-only gate stays with a person.</li>'
  '<li><b>The long handoff document.</b> The hub repo holds the roadmap and rules instead.</li>'
  '<li><b>Per-round visual sweeps</b> at every width. Run them once, before sign-off.</li></ul></div>'
  '</div><p class="note">These are recommendations, not changes already made. You mentioned more data points to add; send them and I will fold them in before anything here becomes the rule.</p>'))

tasks = [
 ("bad", "P0", "Connect the organisation", "You: install the Claude GitHub app and Blacksmith on Island-Dev-Crew. This unblocks everything below."),
 ("bad", "P0", "Transfer the four repos", "You press Transfer on each repo, or I do it once a session can see the organisation. Drafts move with them."),
 ("bad", "P0", "First real CI run on every draft", "Me: set the runner variable, re-run each pull request once, and fix anything CI finds."),
 ("warn", "P1", "Merge #25, then decide the six slices", "You: #25 merges on green. Each slice needs your word, one at a time."),
 ("warn", "P1", "Decide the other seat's drafts", "You: #26, #31, #10 and #41. They gate S3, S5 and the Story import."),
 ("gray", "P2", "Close or decide the 11 older pull requests", "You, with my summary of each if you want one."),
]
s.append(sec(6, "NEXT MOVES", 'The next <span class="accent">six moves.</span>',
  'In order. The first three are the move itself and are detailed in the Plan of Attack.',
  '<div class="tasks">' + "".join('<div class="task">%s<h5>%s</h5><p>%s</p></div>' % (pill(a, b), c, d) for a, b, c, d in tasks) + '</div>'))

s.append(sec(7, "METHOD", 'Evidence you can <span class="accent">check yourself.</span>',
  'Where each claim on this page comes from, and what it does not cover.',
  '<div class="grid c2">'
  '<div class="card"><h3>Sources</h3><p>GitHub pull request listings for the four repos on 30 November 2026. The body of each slice pull request, which carries its checks and its verifier\'s notes. The workflow journals for waves 1 to 3. The handoff at <span class="mono">docs/handoffs/2026-11-02-suite-round4/HANDOFF.md</span> in Grok-UI-test.</p></div>'
  '<div class="card"><h3>Limits</h3><p>No number here comes from CI. Test counts are from local runs on Chromium 158. RenderBrief\'s exact-head release review is pending and is not claimed. Per-surface gauntlet scores are in the separate score report and are not repeated here.</p></div>'
  '</div><p class="note">Score report: <a class="ref" href="https://claude.ai/artifact/7uE2aFiLMb39yZHtXMZxWu">W31 visual gauntlet scores</a>.</p>'))

footer = '<footer><div class="wrap"><div class="f-mark">IDC</div><div class="f-line">Snapshot <em>30 NOV 2026</em> · Evidence <em>GitHub listings, pull request bodies, verifier journals</em> · Design: <em>Signal enhanced</em> · theme <em>Edit Bay Signal</em><br>State of the Union v2 for the video suite. Companion: Suite Plan of Attack.</div></div></footer>'

(OUT / "suite-state-of-the-union.html").write_text(page("Video Suite State of the Union", "sotu", "idc-video-suite-edit-bay-v2",
  'IDC VIDEO SUITE <span>/ STATE OF THE UNION V2</span>', ["Verdict", "Signals", "What changed", "Evidence", "Findings", "Method change", "Next", "Sources"],
  hero, {"tracks": TRACKS, "unit": "one clip per open pull request"}, s, footer))

# ------------------------------------------------------------------ PLAN OF ATTACK
hero2 = ('<header class="hero" id="top"><canvas id="hero-canvas" role="img" aria-label="A timeline with five lanes: the four apps and a new hub. A dashed line down the middle marks the transfer. Left of it are the 26 open pull requests as they sit under the personal account; right of it are dashed outlines where each one lands in the organisation." '
  'data-visual-thesis="Everything left of the dashed line exists today under the personal account. Everything right of it is the same work, in the same order, in the organisation. A transfer moves the clips; it does not re-cut them."></canvas><div class="hero-fade" aria-hidden="true"></div><div class="hero-content">'
  '<div class="hero-eyebrow">IDC VIDEO SUITE / PLAN OF ATTACK / SIGNAL EDITION / 30 NOV 2026</div>'
  '<h1>Four repos and a hub,<br><em>moved without a re-cut.</em></h1>'
  '<p class="hero-sub"><b>Transfer the four repos into Island-Dev-Crew as they are, private, with every draft and its history.</b> Add one small hub repo so the suite is run as one system. Switch CI to Blacksmith by setting one variable. Nothing is rebuilt and nothing is re-opened by hand.</p>'
  '<div class="hero-meta"><span class="hero-chip">TARGET <em>ISLAND-DEV-CREW</em></span><span class="hero-chip">SHAPE <em>4 REPOS + HUB</em></span><span class="hero-chip">STATUS <em>PREPARED / NOT TRANSFERRED</em></span></div></div>'
  '<div class="hero-legend"><div>DASHED LINE = the transfer</div><div><b>Left</b> today, personal account · <b>right</b> the same pull requests in the organisation · <b>bottom lane</b> the new hub</div></div>'
  '<button class="motion-toggle" id="motion-toggle" type="button" aria-pressed="false">PAUSE MOTION</button><div class="scroll-cue" aria-hidden="true"><span>SCROLL</span><span class="line"></span></div></header>')

p = []
p.append(sec(0, "VERDICT", 'A transfer, <span class="accent">not a rebuild.</span>',
  '<b>The move is five steps, and two of them are yours.</b> You connect the organisation and approve the transfer. I do the rest and prove it with the first real CI runs. The apps do not change.',
  '<div class="grid c2">'
  '<div class="card"><h3><span class="tag">DECIDED</span>Your three answers</h3><p>Shape: transfer the four repos and add a hub. Target: the Island-Dev-Crew organisation, all private. Drafts: move as drafts and let CI decide.</p></div>'
  '<div class="card"><h3><span class="tag">DONE</span>Prepared in this session</h3><p>Four draft pull requests make the runner a variable: Lab #34, RenderBrief #13, Editor #32 and Booster #44. With no variable set they behave exactly as today.</p></div>'
  '<div class="card"><h3><span class="tag">OPEN</span>What I cannot do yet</h3><p>This session sees only Navigata1 repos. I cannot create the hub in the organisation, transfer anything, or confirm the organisation\'s exact name and plan.</p></div>'
  '<div class="card"><h3><span class="tag">UNCHANGED</span>What the move must not touch</h3><p>App code, storage formats, gates, the never-list, and the rule that your video-research slices stay drafts until you say merge.</p></div>'
  '</div>'
  '<div class="stat-row">'
  '<div class="stat"><div class="val">4</div><div class="lbl">repos to transfer</div></div>'
  '<div class="stat"><div class="val">1</div><div class="lbl">new hub repo</div></div>'
  '<div class="stat"><div class="val">26</div><div class="lbl">open pull requests that move as they are</div></div>'
  '<div class="stat"><div class="val">1</div><div class="lbl">variable switches every job to Blacksmith</div></div>'
  '<div class="stat"><div class="val">2</div><div class="lbl">steps only you can take</div></div>'
  '</div>'
  '<div class="verdict-banner"><p><b>Single highest-leverage move:</b> install the Claude GitHub app on Island-Dev-Crew and give it the four repos once they arrive. Until then every later step waits.</p></div>'))

inv = [
 ("production-lab", "pnpm 11, Node 22, Python 3.12", "verify.yml · 1 job · 20 min limit", "9", "263 MB"),
 ("renderbrief", "pnpm 11, Node 22", "verify.yml · 1 job · 30 min limit", "4", "121 MB"),
 ("video-editor", "npm, Node 22, Python 3.12, FFmpeg with libass", "editor-checks.yml · 1 job · 20 min limit", "8", "51 MB"),
 ("channel-booster", "npm, Node 22 and 24, Python 3.11", "gates.yml · verify on 2 Node versions, then a merge job", "5", "122 MB"),
]
p.append(sec(1, "EVIDENCE", 'What is <span class="accent">being moved.</span>',
  'The inventory, read from the repos on 30 November. All four are private under Navigata1.',
  '<div class="tbl-wrap evidence-visualization" data-evidence-source="Local clones and .github/workflows in each repo; GitHub open pull request listings, 30 Nov 2026" data-visual-kind="inventory"><table><thead><tr><th>Repo</th><th>Toolchain</th><th>CI today</th><th>Open PRs</th><th>Working size</th></tr></thead><tbody>'
  + "".join('<tr><td data-label="Repo"><b class="mono">%s</b></td><td data-label="Toolchain">%s</td><td data-label="CI">%s</td><td data-label="Open PRs">%s</td><td data-label="Size">%s</td></tr>' % r for r in inv)
  + '</tbody></table></div>'
  '<div class="grid c2" style="margin-top:22px">'
  '<div class="card"><h3>What ties them to the personal account</h3><p>One live link: the Booster\'s gate clones <span class="mono">Navigata1/archipelago</span>, which is public, so it keeps working. Everything else is text: a handoff guide in the Lab, licence lines in the Booster, and old evidence files. GitHub redirects the old addresses after a transfer.</p></div>'
  '<div class="card"><h3>What does not need moving</h3><p>No repo secrets are used by any of the four workflows. No workflow deploys anything. The apps are local-first, so there is no hosting, domain or database to re-point.</p></div>'
  '</div>'))

p.append(sec(2, "DECISION", 'Why transfer, <span class="accent">and what it costs.</span>',
  'You picked the option I recommended. This is the reasoning, so it can be checked later.',
  '<div class="tbl-wrap"><table><thead><tr><th>Option</th><th>Keeps the 26 open PRs</th><th>Keeps history</th><th>One CI pipeline</th><th>Risk</th></tr></thead><tbody>'
  '<tr class="verdict-row"><td data-label="Option"><b>Transfer 4 repos + hub</b> (chosen)</td><td data-label="PRs">' + pill("ok", "YES") + '</td><td data-label="History">' + pill("ok", "YES") + '</td><td data-label="One pipeline">' + pill("warn", "VIA THE HUB") + '</td><td data-label="Risk">Low. Reversible by transferring back.</td></tr>'
  '<tr><td data-label="Option">One repo, history merged in</td><td data-label="PRs">' + pill("bad", "RE-OPEN BY HAND") + '</td><td data-label="History">' + pill("ok", "YES") + '</td><td data-label="One pipeline">' + pill("ok", "YES") + '</td><td data-label="Risk">Medium. Four toolchains in one pipeline; every path changes.</td></tr>'
  '<tr><td data-label="Option">One repo, fresh start</td><td data-label="PRs">' + pill("bad", "LEFT BEHIND") + '</td><td data-label="History">' + pill("bad", "NO") + '</td><td data-label="One pipeline">' + pill("ok", "YES") + '</td><td data-label="Risk">High. The record of gates and reviews stays in the old repos.</td></tr>'
  '</tbody></table></div>'
  '<div class="callout" style="margin-top:24px"><p><b>The cost of the chosen option:</b> four pull request queues instead of one. The hub repo offsets that with one roadmap, one rule set and one nightly check across all four. Folding into a single repo later stays possible once the drafts have landed.</p></div>'))

p.append(sec(3, "ARCHITECTURE", 'How the suite sits <span class="accent">in the organisation.</span>',
  'Four app repos keep their own code and gates. The hub holds what belongs to the suite as a whole.',
  '<div class="stack plan-visualization" data-plan-source="Owner decision of 30 Nov 2026; the four workflows" data-visual-kind="layered-architecture">'
  '<div class="layer hot"><div><div class="ln">Layer 3</div><div class="lt">Hub repo</div></div><div class="chips"><span class="lc">Roadmap R0 to R12</span><span class="lc">Rules and decisions</span><span class="lc">Handoff</span><span class="lc">Nightly suite check</span><span class="lc">These two reports</span></div><span class="pill info">NEW</span></div>'
  '<div class="layer"><div><div class="ln">Layer 2</div><div class="lt">Four app repos</div></div><div class="chips"><span class="lc">video-editor</span><span class="lc">production-lab</span><span class="lc">renderbrief</span><span class="lc">channel-booster</span></div><span class="pill ok">TRANSFER</span></div>'
  '<div class="layer"><div><div class="ln">Layer 1</div><div class="lt">CI runners</div></div><div class="chips"><span class="lc">Blacksmith, picked by CI_RUNNER</span><span class="lc">GitHub-hosted as the fallback</span></div><span class="pill warn">YOU CONNECT</span></div>'
  '<div class="layer"><div><div class="ln">Layer 0</div><div class="lt">Organisation</div></div><div class="chips"><span class="lc">Island-Dev-Crew</span><span class="lc">all repos private</span><span class="lc">Claude GitHub app</span><span class="lc">Blacksmith app</span></div><span class="pill warn">YOU CONNECT</span></div>'
  '</div>'
  '<p class="note">The hub\'s nightly check would check out all four repos and run each one\'s own verify command, so a change in one app that breaks a handoff to another shows up within a day. It needs a read token for the four private repos, which is yours to grant.</p>'))

phases = [
 ("Phase 0 · done", "Prepare without touching anything", "Runner variable in all four workflows as draft pull requests. Inventory of every tie to the personal account. These two reports.", ["EXIT: four prep PRs open as drafts", "EXIT: no transfer made"]),
 ("Phase 1 · yours · about 15 minutes", "Connect the organisation", "Install the Claude GitHub app and the Blacksmith app on Island-Dev-Crew. Allow workflows to create and approve pull requests and to write, which the Booster's gate needs. Tell me the organisation's plan, because on the free plan organisation variables do not reach private repos.", ["EXIT: a session lists Island-Dev-Crew repos", "EXIT: Blacksmith shows the organisation"]),
 ("Phase 2 · yours or mine · about 10 minutes", "Transfer the four repos", "Settings, then Transfer, on each repo. Order: renderbrief first as the smallest, then production-lab, video-editor, channel-booster. Each stays private. Issues, pull requests and history move with it and old links redirect.", ["EXIT: four repos under Island-Dev-Crew", "EXIT: 26 pull requests still open, drafts still drafts"]),
 ("Phase 3 · mine", "Turn CI on and prove it", "Merge the four runner pull requests on your word. Set CI_RUNNER, on the organisation or on each repo. Re-run every open draft once. Fix whatever a real runner finds, such as a missing system package, in the same pull request.", ["EXIT: one green run per repo on main", "EXIT: each draft has a real CI result"]),
 ("Phase 4 · mine, your word to merge", "Land the queue", "Merge #25 when green. Put each verified slice to you with its CI result. Rebase the stacked #31 after #29 lands. Resolve #33 against the other seat's #31.", ["EXIT: #25 merged", "EXIT: every slice merged or returned with a reason"]),
 ("Phase 5 · mine", "Create the hub and retire the old scaffolding", "Create the hub repo, move the roadmap, rules and handoff into it, and add the nightly check. Update the text that still names Navigata1. Re-point the scheduled check-in, then retire it once CI events arrive on their own.", ["EXIT: hub repo live with a green nightly run", "EXIT: no live reference to the old owner"]),
]
p.append(sec(4, "ROADMAP", 'Six phases, <span class="accent">each with an exit.</span>',
  'A phase is finished only when its exit lines are true. Phase 0 is finished.',
  '<div class="v-timeline plan-visualization reveal" data-plan-source="This plan" data-visual-kind="gated-roadmap"><div class="v-fill"></div>'
  + "".join('<div class="phase"><div class="ph">%s</div><h4>%s</h4><p>%s</p>%s</div>' % (a, b, c, "".join('<span class="exit-chip">%s</span>' % e for e in ex)) for a, b, c, ex in phases)
  + '</div>'))

risks = [
 ("", "01 / HIGH · TO VERIFY", "Organisation variables and private repos", "On GitHub's free plan, organisation-level variables and secrets are not available to private repos. If that applies, CI_RUNNER set on the organisation would be ignored and jobs would stay on GitHub's runners.", "Set CI_RUNNER on each of the four repos instead. The workflows read it the same way. I will check which applies as soon as I can see the organisation."),
 ("", "02 / HIGH · BY DESIGN", "The Booster merges on ready", "After the move the gate will really run. Any Booster pull request marked ready and green is squash-merged at once.", "Keep #43 and #44 as drafts until you decide. #44 edits the gate, so the gate withholds its own auto-merge and a person merges it."),
 (" med", "03 / MEDIUM · TO VERIFY", "Settings that may not travel", "Branch protection rules, repo variables and app installations can need re-checking after a transfer. I have not been able to confirm which survive.", "Re-check each repo's branch rules and Actions permissions right after Phase 2. It is a five-minute pass per repo."),
 (" med", "04 / MEDIUM · EXPECTED", "A real runner may find what local runs did not", "No slice has ever run in CI. Blacksmith's image can differ from the local machine in browser version, fonts or FFmpeg build.", "Phase 3 budgets for this. The Editor's job already fails loudly if FFmpeg lacks caption support."),
 (" med", "05 / MEDIUM · EXPECTED", "Sessions and schedules point at the old owner", "This session, its pull request subscriptions and its scheduled check-in all name Navigata1. Local clones keep working through redirects, but new sessions should start from the organisation.", "Start a fresh session on the organisation repos after Phase 2 and hand it the hub's handoff."),
 (" med", "06 / LOW · NOTE", "Your other repos", "You want many more Navigata1 repos under the organisation. Forks of public repos cannot be made private by a transfer.", "Do the suite first as the pattern, then move the rest in batches. I can produce the batch list with visibility and fork status for each."),
]
p.append(sec(5, "RISK", 'What could go wrong, <span class="accent">and the answer to each.</span>',
  'Three of these are things I could not verify from here. They are marked, and each has a check in the roadmap.',
  '<div class="strikes">' + "".join('<div class="strike%s"><div class="sn">%s</div><h4>%s</h4><p>%s</p><p class="fix">%s</p></div>' % x for x in risks) + '</div>'))

moves = [
 ("m1", "Install the Claude GitHub app on Island-Dev-Crew", "From claude.ai/connect-github. Without it no session can read or push to the organisation's repos."),
 ("m2", "Install Blacksmith on Island-Dev-Crew", "Choose the four suite repos, or all repos if you plan to move the rest."),
 ("m3", "Allow workflows to write", "Organisation settings, Actions, Workflow permissions: read and write, and allow Actions to create and approve pull requests. The Booster's gate needs both."),
 ("m4", "Tell me the organisation's exact handle and plan", "I have it as Island-Dev-Crew. The plan decides where the runner variable is set."),
 ("m5", "Transfer the four repos, or tell me to", "renderbrief, production-lab, video-editor, channel-booster. Keep each private."),
 ("m6", "Say which runner size to use", "For example a 4-CPU Ubuntu 24.04 Blacksmith runner. The browser suites take 6 to 9 minutes on a laptop-class machine."),
 ("m7", "Send the extra data points you mentioned", "I will fold them into the method and the roadmap before Phase 4."),
]
p.append(sec(6, "YOUR MOVES", 'Seven things <span class="accent">only you can do.</span>',
  'Tick them off as you go. The ticks are saved in this browser only.',
  '<ul class="own-list">' + "".join('<li><input type="checkbox" id="%s"><label for="%s"><b>%s.</b> %s</label></li>' % (i, i, t, d) for i, t, d in moves) + '</ul>'))

p.append(sec(7, "PRESERVE", 'What stays <span class="accent">exactly as it is.</span>',
  'The move changes where the repos live and what runs their checks. These hold throughout.',
  '<div class="grid c2">'
  '<div class="card"><h3>Rules</h3><p>Human gates stay human. No test is skipped or weakened. No storage key, format, route, id, gate or security header changes. No history is rewritten. RenderBrief\'s exact-head release review is never claimed on its behalf.</p></div>'
  '<div class="card"><h3>Authority</h3><p>Your video-research slices stay drafts until you say merge. The only merge you have authorised is Editor #25. The four runner pull requests also wait on your word.</p></div>'
  '</div>'))

p.append(sec(8, "METHOD", 'How this plan <span class="accent">was built.</span>',
  'What I read, and what I could not check.',
  '<div class="grid c2">'
  '<div class="card"><h3>Read directly</h3><p>The four workflow files, every reference to the old owner on each main branch, the open pull request listings, and the repository list this session can see.</p></div>'
  '<div class="card"><h3>Not verified</h3><p>Anything inside the organisation: its handle, its plan, its Actions settings, and how Blacksmith labels its runners there. Transfer behaviour is described from GitHub\'s documented behaviour, not from a test transfer.</p></div>'
  '</div>'))

footer2 = '<footer><div class="wrap"><div class="f-mark">IDC</div><div class="f-line">Snapshot <em>30 NOV 2026</em> · Evidence <em>repo workflows, GitHub listings, owner decisions</em> · Design: <em>Signal enhanced</em> · theme <em>Edit Bay Signal</em><br>Plan of Attack v1 for moving the video suite. Companion: Video Suite State of the Union.</div></div></footer>'

T2 = [dict(t) for t in TRACKS] + [{"name": "Hub", "clips": ["hub", "hub", "hub"]}]
(OUT / "suite-plan-of-attack.html").write_text(page("Video Suite Plan of Attack", "report", "idc-video-suite-edit-bay-v2",
  'IDC VIDEO SUITE <span>/ PLAN OF ATTACK</span>', ["Verdict", "Evidence", "Decision", "Architecture", "Roadmap", "Risk", "Your moves", "Preserve", "Method"],
  hero2, {"tracks": T2, "transfer": True, "unit": "one clip per open pull request"}, p, footer2))
print("ok")
