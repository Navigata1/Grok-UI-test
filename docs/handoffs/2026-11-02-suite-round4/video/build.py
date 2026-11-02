"""Build the video-insights page from the storyboard frames, the analysis notes,
and the owner's transcript-grounded research bundle.

Run: python3 -I build.py <videos dir> <out.html> [<research bundle dir>]

The bundle is read as data only (selected-frames JSON and still JPEGs); none of
its scripts are run. Fonts are inlined from ./fonts so the page makes no
external request.
"""
import base64
import html
import json
import os
import sys

VIDEOS = sys.argv[1]
OUT = sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__))
BUNDLE = sys.argv[3] if len(sys.argv) > 3 else os.path.join(
    HERE, "..", "upload-handoff", "production-suite-video-handoff-2026-11-01")

V = {
    "v1": {
        "id": "AtjFk9f44HE",
        "title": "Nate Herk Breaks Down His 3 Most Powerful AI Automations",
        "channel": "Matt Wolfe",
        "length": "38:09",
        "frames": 230,
        "format": "Two-person remote interview with screen shares",
        "thesis": "Three workflows the guest uses every day: Claude Code that edits videos in their style, an AI expert panel called The Roast Room for decisions, and an AI social media manager for Instagram.",
    },
    "v2": {
        "id": "YT0u2eQ-Aj4",
        "title": "My AI Setup Feels Like Cheating (Here's All of It)",
        "channel": "Riley Brown",
        "length": "31:28",
        "frames": 190,
        "format": "Solo walkthrough of a tool stack, mostly screen recording",
        "thesis": "The agent stack the creator uses to make content and run a business: when to use Claude Code, Codex and GrokBot, with apps, slides, video editing, voice and shared skills.",
    },
}

# (timecode, caption, my_read) per video, in running order, grouped by chapter.
KEY = {
    "v1": [
        ("Show Me Your Workflow · 0:00", [
            ("0040", "A full-screen card: <q>AUTOMATED AI EDITING WORKFLOW</q>.", False),
            ("0100", "The show's own title card: <q>SHOW ME YOUR WORKFLOW</q>.", False),
        ]),
        ("Teaching AI to Edit Videos in Your Style · 1:03", [
            ("0159", "Proof first: a finished reel captioned <q>Edited with AI</q>.", False),
            ("0209", "<q>27 REELS THAT ALREADY WORKED</q>: past winners as the style reference.", False),
            ("0229", "<q>/REEL-EDIT</q> over <q>how it was built</q>: a named command with its own write-up.", False),
            ("0239", "<q>ONE RECORDING, TWO EDITORS</q>: the same footage cut twice.", False),
            ("0319", "A player labelled <q>RAW</q> beside the edit.", False),
            ("0339", "A chapter card: <q>MUSIC &amp; SOUND DESIGN</q>.", False),
            ("0558", "A spectrogram across a whole clip.", False),
        ]),
        ("How the AI Editing Workflow Works · 6:33", [
            ("0808", "<q>/YOUTUBE-EDIT</q>, how the long-form videos get edited. Lower third: <q>…O RECORDINGS IN, ONE EDIT OUT</q>.", True),
            ("0937", "Two panels labelled <q>Human Edit</q> and <q>AI Edit</q>.", False),
            ("1207", "<q>Listen first.</q> The speaker beside a column of words, each with its own time.", False),
            ("1246", "<q>Never clip a word.</q> over the waveform.", False),
            ("1256", "Two cut lines bracket a word under an orange label, which I read as <q>TRANSCRIPT SAID: CUT HERE</q>.", True),
            ("1306", "<q>Everything lands on something.</q> and <q>Captions light up on the exact word.</q>", False),
        ]),
        ("The Roast Room · 13:50, and its test · 20:37", [
            ("1426", "A row of portrait seats over <q>Bring a decision to the Roast Room</q>.", False),
            ("1815", "One markdown file per seat, each written as a named real person.", False),
            ("2413", "The panel's scored list, one number per line.", False),
            ("2543", "It ends on a verdict page with a green <q>GO</q> badge.", False),
        ]),
        ("Automating Instagram Research, Content, and Posting · 26:49", [
            ("2742", "A generated post: <q>AI MOVES FAST, SO WE SHARE WHAT'S IMPORTANT TO KNOW</q>.", True),
            ("2842", "<q>Comment this word. We'll DM you the PDF and the full guide.</q>", False),
            ("3600", "A spreadsheet log of the posts.", False),
        ]),
    ],
    "v2": [
        ("Intro · 0:00", [
            ("0010", "A stakes card: <q>I'VE SPENT OVER $10,000</q>, over a row of tool icons.", False),
            ("0020", "The face-cam with a list of what's covered: video editing, content creation, app building, documents.", True),
            ("0030", "<q>My full agent stack</q>: a grid with one row per tool and one column per use.", False),
        ]),
        ("Claude Projects · 1:01, and apps · 5:53", [
            ("0129", "Hand-drawn notes over a black canvas: <q>local</q>, with arrows.", False),
            ("0358", "A phone capture, framed as a device on a cream page.", False),
            ("0528", "Hand-drawn split: one agent coordinates Claude sessions, the other Codex sessions.", True),
        ]),
        ("Design & Slides · 8:45, and Video Editing · 11:30", [
            ("0857", "A deck made with Claude: <q>Anthropic's S-1</q>, <q>By the numbers</q>.", False),
            ("0926", "<q>Six months of costs vs. six months of revenue</q>.", False),
            ("1146", "<q>Published videos</q>, with numbers for each video.", False),
            ("1225", "The editing view: a vertical frame in the middle that changes as the edit goes on.", False),
            ("1434", "The sponsor read, with its line on screen beside the face-cam.", False),
        ]),
        ("Voice, Codex, Composio, Memory · 15:45 to the end", [
            ("1554", "Voice mode: a red recording pill at the top right.", False),
            ("1913", "The stack grid returns with more cells lit.", False),
            ("2221", "Three tools, with a <q>?</q> in the middle slot.", False),
            ("2959", "Near the end, the grid with most cells lit.", False),
        ]),
    ],
}

PATTERNS = [
    ("Proof before process", "Video 1 shows an AI-edited reel before it explains anything. Video 2 states its stakes before its tools.", [("v1", "0159"), ("v2", "0010")]),
    ("A map the viewer can see", "Video 2 brings its stack grid back more than ten times, one more cell lit each time. Video 1 opens each part with a full-screen card.", [("v2", "0030"), ("v2", "1913"), ("v1", "0339")]),
    ("Comparison as the argument", "Human edit against AI edit, raw against edited, one recording cut by two editors.", [("v1", "0937"), ("v1", "0319"), ("v1", "0239")]),
    ("Rules a person can check", "The editing system states its rules as four short sentences.", [("v1", "1207"), ("v1", "1246"), ("v1", "1306")]),
    ("Commands that explain themselves", "Each editing command has its own “how it was built” page.", [("v1", "0229"), ("v1", "0808")]),
    ("A panel that ends in a verdict", "Named seats score a decision, and the page ends on a readable verdict.", [("v1", "1426"), ("v1", "2543")]),
    ("People stay on screen", "During screen work both videos keep a small face-cam in a corner.", [("v1", "1207"), ("v2", "0030")]),
    ("Vertical footage is framed", "Phone captures sit inside a device frame on a calm page, never stretched to 16:9.", [("v2", "0358")]),
]

IDEAS = [
    {
        "name": "Never clip a word",
        "app": "Video Editor",
        "where": "Story Workbench and Cuts",
        "ev": [("v1", "1246"), ("v1", "1256")],
        "build": "The Workbench already knows each recording's words and the pauses between them. Flag any keeper edge that falls inside a transcript entry instead of in a pause, name the words it cuts, and offer to move it to the nearest pause. It warns and never moves anything by itself.",
        "size": "Small",
        "note": "Uses data the Editor already has.",
    },
    {
        "name": "Two edits side by side",
        "app": "Video Editor",
        "where": "Drafts and the review page",
        "ev": [("v1", "0239"), ("v1", "0319"), ("v1", "0937")],
        "build": "Compare two drafts of one recording, or source against draft, with one shared play button and clock. Like the review page, it approves nothing.",
        "size": "Medium",
        "note": "Keeps the review page's approved security policy.",
    },
    {
        "name": "How this draft was built",
        "app": "Video Editor and Lab",
        "where": "Drafts; the Lab's Edit stage",
        "ev": [("v1", "0229"), ("v1", "0808")],
        "build": "A plain list of what made a draft: the recipe steps, the style rules applied, the words and pauses removed, and the keepers chosen. It reads the existing recipe and plan files and changes nothing.",
        "size": "Small to medium",
        "note": "Read-only.",
    },
    {
        "name": "Proven references for style",
        "app": "Booster, Lab and Editor",
        "where": "Videos and Retro, then the Editor's Style & review",
        "ev": [("v1", "0209")],
        "build": "Mark the channel's own past winners as style references, sent through the Lab's handoff. The Editor lists them beside its rules. A rule still enters the style profile only when the director selects it.",
        "size": "Medium",
        "note": "Crosses apps through the existing handoff, with no new storage.",
    },
    {
        "name": "A panel of seats before a packaging pick",
        "app": "Booster Desk",
        "where": "Package and Thumbnail",
        "ev": [("v1", "1426"), ("v1", "2413"), ("v1", "2543")],
        "build": "Run the packaging review as role seats: the scrolling phone viewer, the returning subscriber, the skeptic, the search viewer. Each asks one question and gives a score with one sentence, and the review ends on a verdict card. The pick stays yours, through the existing pick-package gate.",
        "size": "Medium",
        "note": "Role seats only, never personas of real people.",
    },
    {
        "name": "A map that returns",
        "app": "RenderBrief and Booster",
        "where": "Scene Plan; the Script's retention map",
        "ev": [("v2", "0030"), ("v2", "1913"), ("v2", "2959")],
        "build": "For videos longer than about eight minutes, suggest a recurring map beat: the same layout each time, one more part lit, used as the rehook. In the retention map it becomes a named rehook.",
        "size": "Small to medium",
        "note": "Built from existing beats and shots, so the brief format doesn't change.",
    },
    {
        "name": "Chapter cards and face-cam screens",
        "app": "RenderBrief",
        "where": "Scene Plan presets",
        "ev": [("v1", "0040"), ("v1", "0339"), ("v1", "1207")],
        "build": "Presets that place a full-screen card at each chapter start, and screen-share shots that keep the speaker as a small face-cam.",
        "size": "Small",
        "note": "Presets on the existing format.",
    },
    {
        "name": "Frame vertical footage",
        "app": "Video Editor and RenderBrief",
        "where": "The recipe's fit and fill; the storyboard",
        "ev": [("v2", "0358")],
        "build": "A device frame on a calm page for 9:16 footage inside 16:9, offered next to the existing fit.",
        "size": "Medium",
        "note": "A new recipe step needs render evidence before it counts.",
    },
    {
        "name": "Promise, then map, in 30 seconds",
        "app": "Booster and the landing pages",
        "where": "The Script's first 30 seconds; the four landing pages",
        "ev": [("v2", "0010"), ("v2", "0020"), ("v1", "0040")],
        "build": "The opening checklist asks for one stakes line and one list of what's inside. The landing pages follow the same order: the result first, then the map.",
        "size": "Small",
        "note": "Words and layout only.",
    },
    {
        "name": "Captions on the exact word",
        "app": "Video Editor",
        "where": "The recipe's captions",
        "ev": [("v1", "1306")],
        "build": "Highlight each caption word as it's spoken. The Editor's transcripts are mostly phrase-level, so this waits for word-level times.",
        "size": "Later",
        "note": "Needs word timings first.",
    },
]

NOT_TAKEN = [
    ("Auto-posting to Instagram or any account", "No app in the suite may post for you.", ("v1", "3600")),
    ("Comment-to-DM keyword bots", "Outside the suite, and they need account access.", ("v1", "2842")),
    ("Voice assistants", "Browser speech input sends audio off your machine.", ("v2", "1554")),
    ("Personas of real people", "Seats stay roles, never imitations of a named person.", ("v1", "1815")),
]


# ---------------------------------------------------------------------------
# v2: the owner's transcript-grounded research, folded in.
# Cites are (video letter, seconds, owner still frame or None). A still links to
# the embedded full-resolution excerpt; otherwise the chip jumps to the nearest
# storyboard frame on this page.
# ---------------------------------------------------------------------------

LETTER = {"v1": "A", "v2": "B"}
VKEY = {"A": "v1", "B": "v2"}

# Short notes added under key frames where the transcript changes the reading.
FRAME_NOTES = {
    ("v1", "0808"): "Transcript: the two recordings are a face camera and a screen capture, not two cameras or two takes.",
    ("v1", "1256"): "Transcript: this is the failure case. Transcript timing alone clipped word endings, so a waveform check was added.",
    ("v1", "1815"): "Transcript: each seat file says it is a simulation, not the real person, and all seats run on the same model.",
    ("v1", "3600"): "Transcript: the 24-hour metric cells are blank, and Herk says the feedback loop isn't set up yet.",
    ("v2", "1225"): "Transcript: this is “V2”, a version and review page with prompt history and an approval button. Its public page is an early-access sign-up.",
    ("v2", "1554"): "Transcript: the voice assistant (Dot) is a coordinator that starts local and cloud workers, not dictation.",
    ("v2", "2221"): "Transcript: the next section brings in Composio as the shared middle layer, so the “?” probably stands for it. Not confirmed.",
}

STATUS_CLASS = {"shown": "ok", "speaker report": "warn", "unproven": "bad"}

# (claim, what the transcript says, status, cites)
CLAIMS = {
    "A": [
        ("Style is learned from 27 reels that already worked",
         "He analysed 27 of his own human-edited reels, pulled pacing, type, transitions, music and effects into a pattern bank, and turned that into an editing skill with three recurring layouts.",
         "speaker report", [("A", 128.3, "f_0015"), ("A", 357.5, "f_0040")]),
        ("The AI edit is as good as the human edit",
         "Shown as one comparison, where the human version was already published and the skill may have reused its clip. An on-screen page says blind judges couldn't tell them apart; no protocol or sample size is given.",
         "unproven", [("A", 192.5, "f_0022"), ("A", 301, None)]),
        ("About twenty reels in one morning",
         "His anecdote, covering ideas, scripts, teleprompter recording and B-roll. No timing record is shown.",
         "speaker report", [("A", 91, None)]),
        ("Music and sound design still need a person",
         "Herk says human music and sound judgement is still stronger. His library stores preferred sounds with notes on when to use them, and a voice/bed analysis page is shown.",
         "speaker report", [("A", 213, None), ("A", 366.7, "f_0041")]),
        ("Two recordings in, one edit out",
         "A face-camera recording and a separate screen recording. The skill keeps his two-scene layout, switches to full presenter when the screen stops helping, and zooms so small UI stays readable.",
         "shown", [("A", 485.8, "f_0054"), ("A", 540.8, "f_0060")]),
        ("Cuts follow word timings, checked against the waveform",
         "Word-level timestamps (from ElevenLabs, or local Whisper) place cuts and overlays. Transcript timing alone sometimes cut the end of a word, so he added a waveform check.",
         "shown", [("A", 733.3, "f_0081"), ("A", 779.2, "f_0086")]),
        ("The Roast Room is a panel of experts",
         "Each seat is a simulation built from public sources, labelled as not the real person, with a small reading budget and source IDs. All seats run on the same model and debate one after another.",
         "unproven", [("A", 1054.2, "f_0116"), ("A", 1477, None)]),
        ("The panel ends in a scored verdict",
         "Options, assumptions, objections and weighted scores end in a downloadable verdict. The table recomputes to 7.62 against 7.38, matching the 7.6 and 7.4 shown. That checks the arithmetic only, not the advice.",
         "shown", [("A", 1576.7, "f_0173")]),
        ("The Instagram account runs itself",
         "He reports about 2,000 followers in a month for a few hours of his time, but also describes revising and deleting posts by hand.",
         "speaker report", [("A", 1632, None)]),
        ("It publishes to Instagram",
         "A post reaches a review-ready state, the source is re-checked, and publishing is a separate request from him through Blotato.",
         "shown", [("A", 2117.5, None)]),
        ("The system keeps improving from results",
         "Asked about it, Herk checks the tracker and says the analytics loop isn't set up. The 24-hour metric cells are blank.",
         "unproven", [("A", 2156, None)]),
    ],
    "B": [
        ("$10,000 spent testing agent tools",
         "His own figure, given as context. Nothing in the video measures it.",
         "speaker report", [("B", 10, None)]),
        ("A coordinator sends work to local or cloud workers",
         "Shown: worker threads, a group of items waiting on a person, a local-device marker, and a running worker with a take-over button. It doesn't show the requested clips finished.",
         "shown", [("B", 181.8, "f_0025"), ("B", 325.7, "f_0044"), ("B", 1045.2, "f_0139")]),
        ("Clips are scored on five points",
         "Hook, stands alone, payoff, specificity and audience fit. The 15 of 25 on screen is a demo state, not a measured result.",
         "shown", [("B", 272.7, "f_0037")]),
        ("A spoken request changed his app",
         "Before and after frames show the Kanban title and filter moved together, and the pinned section and subtitle removed.",
         "shown", [("B", 409, "f_0055"), ("B", 484.8, "f_0065")]),
        ("One model is better at frontend work",
         "His opinion from his own projects, not a benchmark.",
         "speaker report", [("B", 497, None)]),
        ("Every edit is a version with its history",
         "The V2 page shows versions, alternate encodes, prompt history, project files, forks and an approval button. Its public page is an early-access sign-up, so availability is unproven.",
         "shown", [("B", 818, "f_0109"), ("B", 840.7, "f_0112")]),
        ("The agent normalised the audio",
         "An agent message claims caption cleanup, audio normalisation and B-roll. No measurement is shown.",
         "unproven", [("B", 166.6, None)]),
        ("The sponsor's calendar workflow works end to end",
         "The calendar still needs configuring, and the agent says a weekly request limit blocked the final readback.",
         "unproven", [("B", 931.6, None)]),
        ("Uploads stop at a YouTube draft for his review",
         "Narrated over a slide. No upload is shown.",
         "speaker report", [("B", 1144, None)]),
        ("Claude for creative work, Codex for admin",
         "Claude for assets, visual explanations and editing; Codex with Dot for email, Slack and calendar; GrokBot for X research. His split as of October.",
         "speaker report", [("B", 1204, None)]),
        ("One connector and skill layer serves every agent",
         "Composio shows a connector catalogue, an activity log with status marks, and a skill library. Permissions, prices and cross-platform behaviour weren't tested.",
         "shown", [("B", 1461.8, "f_0194"), ("B", 1499.7, "f_0199")]),
        ("Memory follows him from agent to agent",
         "He says it doesn't. The memory service he tried didn't update often enough, so the Memory box on his map is still a gap.",
         "unproven", [("B", 1618, None), ("B", 1636, "f_0217")]),
    ],
}

VERDICT_CLASS = {"right": "ok", "incomplete": "warn", "wrong": "bad", "answered": "info"}

# (what my frames-only analysis said, verdict, what the transcript account says, cites)
CHECKS = [
    ("“Claims worth checking”, video A", None, None, None),
    ("How “your style” is learned from the 27 reels: rules, examples or measurements?", "right",
     "All three. Owned examples are measured into a pattern bank and written up as a skill. My reading that it “learns from proof” holds. Caveat: the reference set was chosen for success, and the shown comparison reused a published clip.",
     [("A", 128.3, "f_0015"), ("A", 366.7, "f_0041")]),
    ("What “two recordings in” means: two cameras, or two takes?", "wrong",
     "Neither. It is one face-camera recording plus one screen recording. My partial read of the lower third (“TWO RECORDINGS IN”) was right; both of my guesses were wrong.",
     [("A", 485.8, "f_0054")]),
    ("Whether the cut lines snap to word timings from the transcript, as 12:56 suggests.", "incomplete",
     "Word timings do drive the cuts, but the frame I read as the method is the warning: the transcript's cut lands while the waveform is still active. That is why he added a waveform check. Idea 1 now needs a listening step, not only a transcript check.",
     [("A", 733.3, "f_0081"), ("A", 779.2, "f_0086")]),
    ("Whether posting to Instagram is fully automatic or approved by a person.", "right",
     "Approved. Posts reach a review-ready state and publishing is a separate request from him; he also revises and deletes posts by hand. My caution about the description's “publishes” was right.",
     [("A", 2117.5, None)]),
    ("“Claims worth checking”, video B", None, None, None),
    ("What the editing tool at 11:55–13:45 is, and what Claude changes in it.", "incomplete",
     "It is “V2”, a version and review page: versions, encodes, prompt history, files, forks and an approval button. The change shown keeps material in frame and zooms out. I described it as an editor; it is mainly a version record, and its public page is a waitlist.",
     [("B", 818, "f_0109"), ("B", 840.7, "f_0112")]),
    ("“Claude vs Codex: How I Split Usage”: what the split actually is.", "answered",
     "Creative work (assets, visuals, editing) goes to Claude; business admin (email, Slack, calendar) to Codex with Dot; X research to GrokBot. It is his preference this month, not a benchmark.",
     [("B", 1204, None)]),
    ("“The Memory Problem”: what it is and what fixes it.", "answered",
     "Context doesn't follow him between agent platforms. A memory service he tried didn't update often enough, and nothing fixes it yet. Shared tools are not shared memory.",
     [("B", 1618, None), ("B", 1636, "f_0217")]),
    ("Other frames-only readings", None, None, None),
    ("The Roast Room seats imitate real, named people.", "incomplete",
     "Right that the seats are named people, but each file says it is a simulation, not the person. All seats share one model and debate in turn, so they are lenses, not independent experts.",
     [("A", 1054.2, "f_0116")]),
    ("Human Edit against AI Edit is the argument.", "incomplete",
     "Comparison is the device, but it isn't a fair test: the human version was already published and its clip may have been reused.",
     [("A", 192.5, "f_0022"), ("A", 540.8, "f_0060")]),
    ("A spreadsheet log of the posts; “systems that keep improving over time”.", "incomplete",
     "The log is real, but its 24-hour metric cells are blank and Herk says the loop isn't built. The description overstates it.",
     [("A", 2156, None)]),
    ("One map, shown again and again, one more cell lit each time.", "right",
     "It is his role map. One slot, Memory, is a gap rather than a tool.",
     [("B", 30, None), ("B", 1636, "f_0217")]),
    ("Voice mode, with a red recording pill.", "incomplete",
     "Voice is how he runs a coordinator (Dot) that starts local and cloud workers, with a panel showing each worker and a take-over button.",
     [("B", 1045.2, "f_0139")]),
    ("Phone captures framed as a device on a calm page.", "right",
     "The craft reading stands. The transcript adds that the phone is his control and review surface; one capture holds the five-point clip scorecard.",
     [("B", 272.7, "f_0037")]),
    ("Captions on the exact word wait for word-level times.", "right",
     "Herk gets word times from ElevenLabs or local Whisper, so the gap is ours: the Editor still has mostly phrase-level timing.",
     [("A", 733.3, "f_0081")]),
]

# Section-by-section accounts. (time range, heading, summary, [still frames])
ACCOUNTS = {
    "A": [
        ("0:00–2:23", "Three workflows, and why editing needed a system",
         "Wolfe introduces editing automation, the Roast Room and a social media manager. Both describe the old failure: time saved by AI editing was lost fixing bad cuts. Herk credits saved feedback and reusable skills, and reports about twenty reels that morning.",
         ["f_0015"]),
        ("2:23–8:03", "Reverse-engineering his own reference reels",
         "He starts from 27 human-edited reels that worked, extracts pacing, type, transitions, music and effects into a pattern bank, and builds a skill with three layouts. He compares an AI cut with a published human cut and concedes music and sound are still better by hand.",
         ["f_0022", "f_0040", "f_0041"]),
        ("8:05–13:49", "Long-form editing as a comprehension problem",
         "Separate camera and screen recordings feed a two-scene layout. The skill handles repeated takes, looks for gaps from the viewer's side, and zooms for readability. Word timestamps place cuts and overlays, and a waveform check was added after transcript timing clipped word endings.",
         ["f_0054", "f_0060", "f_0081", "f_0086"]),
        ("13:49–20:00", "What the Roast Room is",
         "Simulated advisers built from public sources, one small file set each, labelled as simulations with source IDs. They run on one model; he moved from agent teams back to subagents because the extra cost didn't pay.",
         ["f_0116"]),
        ("20:00–26:47", "A decision record, with its assumptions",
         "A live question about Wolfe's newsletter becomes five options, opening positions, objections, votes and a downloadable verdict with weighted scores and assumptions. The debate runs in turn, not in parallel.",
         ["f_0173"]),
        ("26:48–35:55", "Research to carousel, with a publish checkpoint",
         "A link becomes context, imagery, clips and branded carousel slides. He reports fast follower growth but also edits and deletes posts. Before publishing, the source is re-checked and he sends a separate publish request. Your research left the publish frame out to keep account details private.",
         []),
        ("35:56–38:09", "The loop that isn't built",
         "Wolfe suggests feeding metrics back. Herk opens the tracker, finds blank 24-hour cells and says the loop needs more work. The close points to his public repositories.",
         []),
    ],
    "B": [
        ("0:00–1:01", "A stack of roles, not one agent",
         "Claude, Codex with Dot, and GrokBot split the work, with a shared tool and skill layer in the middle. Spend and quality claims are his own.",
         []),
        ("1:02–5:40", "A coordinator picks local or cloud",
         "Local sessions reach his recordings; cloud ones do research and shareable output. Work fans out into worker threads, the phone becomes a review surface, and clips get a five-point scorecard.",
         ["f_0025", "f_0037", "f_0044"]),
        ("5:54–8:13", "A spoken change becomes a visible revision",
         "He describes a Kanban cleanup by phone, and the app's layout changes between two frames.",
         ["f_0055", "f_0065"]),
        ("8:16–11:28", "Design work made reviewable",
         "A dense document becomes a slide deck and a board of design options. The deck's figures weren't checked against a filing.",
         []),
        ("11:31–14:11", "Video as versions",
         "V2 shows versions, encodes, prompt history, files, forks and an approval button. Its public page is early access.",
         ["f_0109", "f_0112"]),
        ("14:36–15:45", "Sponsored: a content calendar",
         "Email and docs become a calendar with next actions. On screen it still needs configuring and the final readback hit a weekly limit.",
         []),
        ("15:46–18:55", "Voice runs inspectable workers",
         "Dot starts a local app change, then a separate cloud research job, with a worker panel and a take-over control.",
         ["f_0139"]),
        ("19:04–22:26", "Upload stops at a draft; creative versus admin",
         "He describes an agent preparing a YouTube draft for his review (narrated, not shown), then splits creative work to Claude and admin to Codex.",
         []),
        ("22:27–26:55", "One connector and skill layer",
         "Composio holds his connected apps, an activity log and a skill library, so each agent platform doesn't need its own setup.",
         ["f_0194", "f_0199"]),
        ("26:58–28:03", "Memory is unsolved",
         "He wants context to follow him between platforms; the service he tried didn't keep up.",
         ["f_0217"]),
        ("28:04–31:27", "Bounded delegation, and a provisional stack",
         "A GrokBot job runs X research while an account message reports expired access and asks what to send. He expects the stack to change and keeps the roles.",
         []),
    ],
}

APPS = [
    ("lab", "Production Lab"),
    ("rb", "RenderBrief"),
    ("ed", "Video Editor"),
    ("bo", "Booster Desk"),
]
APP_NAME = dict(APPS)

ROAD_STATUS = {
    "in progress": "prog",
    "next, as draft PRs": "next",
    "planned": "plan",
    "proposed": "prop",
}

# id, title, phase, apps, status, what it means here, evidence cites, acceptance, absorbs [(idea, part?)]
ROADMAP = [
    ("R0", "Reconcile the older functional work with W31", "P0", ["lab", "rb", "ed", "bo"], "next, as draft PRs",
     "Bring the open functional PRs (Video Editor #18 and #19, Lab #24, RenderBrief #5, Booster #34 and #35) onto the W31 mains as fresh draft PRs, keeping W31's look and each production's identity.",
     [], "The combined heads keep W31 behaviour and production identity, the standing gates rerun on each new head, and no approval carries over from an old PR head.",
     []),
    ("R1", "Capture preflight and source pairing", "P1", ["ed", "lab"], "proposed",
     "Pair camera, screen and audio imports for one production, with sync anchors and a preview check, before anyone builds a recorder.",
     [("A", 196, None), ("A", 485.8, "f_0054")],
     "An import session attaches to the selected production and shows a recoverable state for denied permission, missing audio or a dropped device.",
     []),
    ("R2", "Approved reference bank → editable style recipe", "P1", ["ed", "bo"], "proposed",
     "Mark the channel's own approved past videos as references. The Editor extracts a pattern profile you can read, and exports it as a proposed recipe, never an automatic keeper decision.",
     [("A", 128.3, "f_0015"), ("A", 357.5, "f_0040")],
     "Every pattern names its source example and time, and a rejected edit never changes the original media.",
     [(4, False)]),
    ("R3", "Never clip a word: word-boundary edit proposals", "P2", ["ed"], "in progress",
     "The Video Editor's draft PR #25, “Never clip a word”, flags any keeper edge that falls inside a transcript word and offers to move it into the pause. Next it adds listening across the cut and an audio check, per the waveform lesson at A 12:13 and 12:59.",
     [("A", 733.3, "f_0081"), ("A", 779.2, "f_0086"), ("A", 540.8, "f_0060")],
     "A synthetic speech-boundary fixture is never clipped across an accepted cut, and bad alignment shows a warning with a manual override.",
     [(1, False), (10, True), (7, True)]),
    ("R4", "Bounded creative critique", "P2", ["rb", "bo"], "planned",
     "Named lenses (hook, clarity, proof, pacing, brand fit, claim support) give objections linked to evidence. In the Booster this becomes the packaging review's seats, as roles, never real people. You choose.",
     [("A", 1054.2, "f_0116"), ("A", 1477, None), ("B", 272.7, "f_0037")],
     "Each lens is labelled as simulated with its model, and a score is never an approval or an engagement forecast.",
     [(5, False)]),
    ("R5", "Versioned artifacts and review lineage", "P1", ["ed", "lab"], "planned",
     "One record per version: parent, source and recipe hashes, prompts, files and preview encodes, carried through the Lab handoff. Approval binds to the exact bytes, not a friendly label.",
     [("B", 772.6, None), ("B", 818, "f_0109"), ("B", 840.7, "f_0112")],
     "Changing the bytes of a reviewed version invalidates its approval.",
     [(2, False), (3, False)]),
    ("R6", "A work queue that says what needs you", "P1", ["lab"], "planned",
     "One queue per production in the Lab: waiting on source, rendering, retry, missing access, review and export, with the next blocker and a link to the app that owns it.",
     [("B", 181.8, "f_0025"), ("B", 931.6, None), ("B", 1045.2, "f_0139")],
     "Statuses come from observed events, and a blocked job can never show as ready.",
     []),
    ("R7", "Portable project context and capability adapters", "P3", ["lab"], "proposed",
     "A versioned task and context package, plus a manifest of what each host may do, kept apart from account permissions and private memory.",
     [("B", 1461.8, "f_0194"), ("B", 1618, None), ("B", 1636, "f_0217")],
     "A second host resumes a synthetic project from files alone, with no credentials copied.",
     []),
    ("R8", "A controlled variant matrix", "P2", ["rb", "ed"], "proposed",
     "Extend RenderBrief's existing variants with one-variable hypotheses and provenance, compared side by side as approved previews in the Editor.",
     [("A", 337.5, None), ("B", 272.7, "f_0037"), ("B", 772.6, None)],
     "Each variant changes one thing, and every ad claim links to approved evidence.",
     [(2, True), (8, True)]),
    ("R9", "Draft-ready publishing with exact confirmation", "P3", ["bo", "lab"], "proposed",
     "Improve the Booster's local publish pack and review screen first. Any later upload adapter targets one channel and stops before public.",
     [("B", 1144, None), ("A", 2117.5, None)],
     "Publish-ready, Studio draft, private upload and public are separate states, and changing the file, account, visibility or sponsor links needs a fresh approval.",
     []),
    ("R10", "Close the measurement loop with observations first", "P3", ["bo", "rb"], "proposed",
     "Link each released variant to its hypothesis and its real metric window, and summarise for a human learning review. Studio 24 and 48-hour reads stay as you type them.",
     [("A", 2156, None)],
     "Every recommendation names its metric source, time window and content version.",
     []),
    ("R11", "Adaptive task layouts with stable review controls", "P1–P3", ["lab", "rb", "ed", "bo"], "proposed",
     "Fit information density to the task (capture, Story, recipe, variants, review) while preview and decision controls stay put. Spectacle stays on marketing pages.",
     [("B", 484.8, "f_0065"), ("B", 818, "f_0109")],
     "No page overflow at 375, 768 or 1440 px, and every action works by keyboard and touch.",
     []),
    ("R12", "Dialogue-first sound design and measured output checks", "P2", ["ed"], "proposed",
     "A separate, reviewable audio plan: speech, music and effect stems, gain curves, audition controls, and loudness and peak measurements on the exact render.",
     [("A", 213, None), ("A", 366.7, "f_0041"), ("B", 166.6, None)],
     "An audio check clears only with measurements bound to the exact rendered file; an agent's message can't clear it.",
     []),
]


def tc(t):
    return f"{int(t[:2])}:{t[2:]}"


def mmss(sec):
    s = int(sec)
    return f"{s // 60}:{s % 60:02d}"


def frames(vkey):
    d = os.path.join(VIDEOS, V[vkey]["id"], "sb-frames")
    out = []
    for name in sorted(os.listdir(d)):
        if not name.endswith(".jpg"):
            continue
        t = name.rsplit("_t", 1)[1][:4]
        with open(os.path.join(d, name), "rb") as fh:
            out.append((t, "data:image/jpeg;base64," + base64.b64encode(fh.read()).decode("ascii")))
    return out


def load_stills():
    """The owner's selected full-resolution stills, with their captions and limits."""
    out = {}
    for letter, vkey in VKEY.items():
        vid = V[vkey]["id"]
        with open(os.path.join(BUNDLE, "evidence", f"{vid}-selected-frames.json"), encoding="utf-8") as fh:
            sel = json.load(fh)
        for f in sel["frames"]:
            frame = f["frame"].rsplit(".", 1)[0]
            with open(os.path.join(BUNDLE, f["file"]), "rb") as fh:
                raw = fh.read()
            out[(letter, frame)] = {
                "sec": f["timestamp_seconds"],
                "caption": f["caption"],
                "limit": f["limit"],
                "src": "data:image/jpeg;base64," + base64.b64encode(shrink(raw)).decode("ascii"),
            }
    return out


def shrink(raw):
    """At most 960 px wide at quality ~80 when Pillow is available; otherwise unchanged."""
    try:
        from PIL import Image
    except ImportError:
        return raw
    import io
    im = Image.open(io.BytesIO(raw))
    if im.width > 960:
        im = im.resize((960, round(im.height * 960 / im.width)), Image.LANCZOS)
    buf = io.BytesIO()
    im.convert("RGB").save(buf, "JPEG", quality=80, optimize=True)
    return buf.getvalue()


def font_faces():
    """Inline the page's fonts so it makes no external request. Falls back to system fonts."""
    d = os.path.join(HERE, "fonts")
    faces = [
        ("Instrument Serif", "normal", "400", "InstrumentSerif-normal-400.woff2"),
        ("IBM Plex Sans", "normal", "400 600", "IBMPlexSans-normal-var.woff2"),
        ("IBM Plex Sans", "italic", "400", "IBMPlexSans-italic-400.woff2"),
        ("IBM Plex Mono", "normal", "400", "IBMPlexMono-normal-400.woff2"),
        ("IBM Plex Mono", "normal", "500", "IBMPlexMono-normal-500.woff2"),
    ]
    css = []
    for fam, style, weight, fn in faces:
        p = os.path.join(d, fn)
        if not os.path.exists(p):
            continue
        with open(p, "rb") as fh:
            b = base64.b64encode(fh.read()).decode("ascii")
        css.append(f"@font-face {{ font-family: '{fam}'; font-style: {style}; font-weight: {weight}; font-display: swap; "
                   f"src: url(data:font/woff2;base64,{b}) format('woff2'); }}")
    return "\n".join(css)


ALL = {k: frames(k) for k in V}
SRC = {k: dict(ALL[k]) for k in V}
SECS = {k: [(int(t[:2]) * 60 + int(t[2:]), t) for t, _ in ALL[k]] for k in V}
KEYED = {(k, t) for k in KEY for _, rows in KEY[k] for t, _, _ in rows}
STILLS = load_stills()


def anchor(vkey, t):
    return f"{vkey}-{t}" if (vkey, t) in KEYED else f"all-{vkey}-{t}"


def chip(vkey, t):
    label = f"{LETTER[vkey]} {tc(t)}"
    return f'<a class="tc" href="#{anchor(vkey, t)}" data-open="{vkey}">{label}</a>'


def nearest(vkey, sec):
    return min(SECS[vkey], key=lambda p: abs(p[0] - sec))[1]


def cite(letter, sec, still=None):
    vkey = VKEY[letter]
    if still and (letter, still) in STILLS:
        return (f'<a class="tc tc-still" href="#st-{letter}-{still}" '
                f'title="Your still, {html.escape(STILLS[(letter, still)]["caption"])}">{letter} {mmss(sec)}</a>')
    t = nearest(vkey, sec)
    return (f'<a class="tc" href="#{anchor(vkey, t)}" data-open="{vkey}" '
            f'title="Nearest storyboard frame, {tc(t)}">{letter} {mmss(sec)}</a>')


def cites(items):
    return '<span class="cites">' + "".join(cite(*c) for c in items) + "</span>"


def pill(text, cls):
    return f'<span class="pill pill-{cls}">{html.escape(text)}</span>'


ABSORBED = {}
for rid, _t, _p, _a, status, *_rest, absorbs in ROADMAP:
    for idea, part in absorbs:
        ABSORBED.setdefault(idea, []).append((rid, status, part))


def still_figure(letter, frame):
    s = STILLS[(letter, frame)]
    return (f'<figure class="still" id="st-{letter}-{frame}">'
            f'<img src="{s["src"]}" alt="Video {letter} at {mmss(s["sec"])}: {html.escape(s["caption"])}" width="1280" height="720" loading="lazy" decoding="async">'
            f'<figcaption><span class="row"><span class="tc">{letter} {mmss(s["sec"])}</span><span class="excerpt">research excerpt, not reusable B-roll</span></span>'
            f'<span>{html.escape(s["caption"])}</span><span class="note">{html.escape(s["limit"])}</span></figcaption></figure>')


parts = []
add = parts.append

add("""<title>Two AI Workflow Videos</title>
<meta name="claude:viewport-fit-sides" content="cover">
<style>
""" + font_faces() + """
/* Layout: one reading column with frame grids that break wider; frames read like an editor's bin, timecodes in mono. */
:root {
  --paper: #f3f4f6;
  --sheet: #ffffff;
  --ink: #16181d;
  --muted: #565c67;
  --rule: #d8dbe1;
  --tc: #a34a06;
  --tc-bg: #fbeee2;
  --flag: #6b4fa0;
  --flag-bg: #efeaf7;
  --ok: #1d6b3a; --ok-bg: #e2f1e7;
  --warn: #7f5300; --warn-bg: #f8edd2;
  --bad: #a2262b; --bad-bg: #f8e2e2;
  --info: #1f5a9a; --info-bg: #e1ebf7;
  --frame-bg: #0f1013;
  --display: "Instrument Serif", "Iowan Old Style", Georgia, serif;
  --body: "IBM Plex Sans", system-ui, -apple-system, "Segoe UI", sans-serif;
  --mono: "IBM Plex Mono", ui-monospace, "SFMono-Regular", Menlo, monospace;
}
@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) {
    --paper: #111317; --sheet: #191c21; --ink: #e9ebef; --muted: #a3a9b4; --rule: #2b2f37;
    --tc: #f3ad6b; --tc-bg: #2d2219; --flag: #c3b0ea; --flag-bg: #262035; --frame-bg: #050506;
    --ok: #8fd6a8; --ok-bg: #17301f; --warn: #efc56b; --warn-bg: #2f2814; --bad: #f2a0a0; --bad-bg: #371c1e; --info: #9fc4ef; --info-bg: #182638;
    color-scheme: dark;
  }
}
:root[data-theme="dark"] {
  --paper: #111317; --sheet: #191c21; --ink: #e9ebef; --muted: #a3a9b4; --rule: #2b2f37;
  --tc: #f3ad6b; --tc-bg: #2d2219; --flag: #c3b0ea; --flag-bg: #262035; --frame-bg: #050506;
  --ok: #8fd6a8; --ok-bg: #17301f; --warn: #efc56b; --warn-bg: #2f2814; --bad: #f2a0a0; --bad-bg: #371c1e; --info: #9fc4ef; --info-bg: #182638;
  color-scheme: dark;
}
* { box-sizing: border-box; }
body {
  background: var(--paper); color: var(--ink); font-family: var(--body); font-size: 16px; line-height: 1.55;
  padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: max(16px, env(safe-area-inset-right, 0px));
  padding-block: 32px 64px; margin: 0;
}
main { max-width: 1120px; margin: 0 auto; display: grid; gap: 56px; min-width: 0; }
h1, h2, h3, h4 { font-weight: 400; text-wrap: balance; margin: 0; }
h1 { font-family: var(--display); font-size: clamp(2.4rem, 6vw, 3.6rem); line-height: 1.02; letter-spacing: -0.01em; }
h2 { font-family: var(--display); font-size: clamp(1.8rem, 4vw, 2.4rem); line-height: 1.1; }
h3 { font-family: var(--body); font-weight: 600; font-size: 1.02rem; }
h4 { font-family: var(--body); font-weight: 600; font-size: 1rem; }
p { margin: 0; max-width: 68ch; }
q { quotes: "\\201C" "\\201D"; }
a { color: inherit; }
.eyebrow { font-family: var(--mono); font-size: 0.78rem; letter-spacing: 0.08em; text-transform: uppercase; color: var(--muted); }
.lede { font-size: 1.12rem; color: var(--muted); }
section { display: grid; gap: 20px; min-width: 0; }
.head { display: grid; gap: 16px; }
.status { display: flex; flex-wrap: wrap; gap: 8px 20px; font-family: var(--mono); font-size: 0.86rem; }
.status span b { font-weight: 500; }
.toc ol { list-style: none; margin: 0; padding: 0; display: flex; flex-wrap: wrap; gap: 6px 18px; font-size: 0.92rem; }
.toc a { color: var(--muted); text-underline-offset: 3px; }
.toc a:hover { color: var(--ink); }
.videos { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(300px, 100%), 1fr)); gap: 16px; }
.video { background: var(--sheet); border: 1px solid var(--rule); border-radius: 6px; padding: 18px 20px; display: grid; gap: 10px; min-width: 0; }
.video h3 { font-size: 1.08rem; }
.video dl { display: grid; grid-template-columns: auto 1fr; gap: 4px 14px; margin: 0; font-size: 0.92rem; }
.video dt { color: var(--muted); }
.video dd { margin: 0; font-variant-numeric: tabular-nums; min-width: 0; overflow-wrap: anywhere; }
.tc { display: inline-block; font-family: var(--mono); font-size: 0.8rem; font-weight: 500; color: var(--tc); background: var(--tc-bg); border-radius: 4px; padding: 1px 7px; text-decoration: none; white-space: nowrap; font-variant-numeric: tabular-nums; }
a.tc:hover { text-decoration: underline; }
a.tc-still { box-shadow: inset 0 0 0 1px var(--tc); }
a.tc:focus-visible, summary:focus-visible, a:focus-visible { outline: 2px solid var(--tc); outline-offset: 2px; }
.flag { font-family: var(--mono); font-size: 0.72rem; color: var(--flag); background: var(--flag-bg); border-radius: 4px; padding: 1px 6px; white-space: nowrap; }
.pill { display: inline-block; font-family: var(--mono); font-size: 0.74rem; font-weight: 500; border-radius: 999px; padding: 1px 9px; white-space: nowrap; }
.pill-ok { color: var(--ok); background: var(--ok-bg); }
.pill-warn { color: var(--warn); background: var(--warn-bg); }
.pill-bad { color: var(--bad); background: var(--bad-bg); }
.pill-info { color: var(--info); background: var(--info-bg); }
.pill-prog { color: var(--tc); background: var(--tc-bg); }
.pill-next { color: var(--info); background: var(--info-bg); }
.pill-plan { color: var(--flag); background: var(--flag-bg); }
.pill-prop { color: var(--muted); background: transparent; box-shadow: inset 0 0 0 1px var(--rule); }
.app { display: inline-block; font-size: 0.8rem; border: 1px solid var(--rule); border-radius: 4px; padding: 0 6px; white-space: nowrap; color: var(--ink); }
.chapter { display: grid; gap: 12px; }
.chapter > h3 { font-family: var(--mono); font-weight: 500; font-size: 0.82rem; letter-spacing: 0.04em; text-transform: uppercase; color: var(--muted); border-top: 1px solid var(--rule); padding-top: 12px; }
.bin { display: grid; grid-template-columns: repeat(auto-fill, minmax(min(230px, 100%), 1fr)); gap: 18px 16px; }
figure { margin: 0; display: grid; gap: 8px; align-content: start; min-width: 0; scroll-margin-top: 24px; }
figure img { display: block; width: 100%; max-width: 100%; height: auto; aspect-ratio: 16 / 9; object-fit: cover; background: var(--frame-bg); border-radius: 4px; }
figcaption { font-size: 0.92rem; display: grid; gap: 4px; }
figcaption .row { display: flex; gap: 6px; align-items: center; flex-wrap: wrap; }
figcaption .fix { font-size: 0.86rem; color: var(--ok); }
figure.hit img { outline: 3px solid var(--tc); outline-offset: 2px; }
.excerpt { font-family: var(--mono); font-size: 0.7rem; letter-spacing: 0.03em; color: var(--muted); border: 1px dashed var(--rule); border-radius: 4px; padding: 0 6px; }
.patterns { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(260px, 100%), 1fr)); gap: 22px 28px; }
.pattern { display: grid; gap: 6px; align-content: start; }
.pattern p { color: var(--muted); font-size: 0.95rem; }
.cites { display: flex; flex-wrap: wrap; gap: 6px; }
.ideas { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(300px, 100%), 1fr)); gap: 16px; }
.idea, .card { background: var(--sheet); border: 1px solid var(--rule); border-radius: 6px; padding: 18px 20px; display: grid; gap: 10px; align-content: start; min-width: 0; }
.idea header, .card header { display: grid; gap: 4px; }
.idea .rank, .card .rank { font-family: var(--mono); font-size: 0.78rem; color: var(--muted); }
.idea h3, .card h3 { font-family: var(--display); font-weight: 400; font-size: 1.5rem; line-height: 1.15; }
.meta { display: flex; flex-wrap: wrap; gap: 6px 12px; font-size: 0.86rem; color: var(--muted); align-items: center; }
.meta b { color: var(--ink); font-weight: 600; }
.idea p, .card p { font-size: 0.95rem; }
.note { font-size: 0.86rem; color: var(--muted); }
.list { display: grid; gap: 12px; padding: 0; margin: 0; list-style: none; }
.list li { display: grid; grid-template-columns: auto 1fr; gap: 4px 12px; align-items: baseline; }
.list li p { color: var(--muted); font-size: 0.95rem; grid-column: 2; }
details { background: var(--sheet); border: 1px solid var(--rule); border-radius: 6px; }
summary { cursor: pointer; padding: 14px 18px; font-weight: 600; }
.strip { display: grid; grid-template-columns: repeat(auto-fill, minmax(132px, 1fr)); gap: 10px 8px; padding: 4px 18px 18px; }
.strip figure { gap: 3px; }
.strip figcaption { font-family: var(--mono); font-size: 0.74rem; color: var(--muted); }
.method { display: grid; gap: 10px; font-size: 0.95rem; color: var(--muted); }
.method p { max-width: 80ch; }
.sheet { background: var(--sheet); border: 1px solid var(--rule); border-radius: 6px; padding: 6px 20px 14px; min-width: 0; }
.legend { display: flex; flex-wrap: wrap; gap: 8px 18px; font-size: 0.9rem; color: var(--muted); align-items: baseline; }
.legend span { display: inline-flex; gap: 8px; align-items: baseline; }
.callout { border-left: 3px solid var(--tc); background: var(--sheet); padding: 14px 18px; border-radius: 0 6px 6px 0; display: grid; gap: 6px; }
.callout p { font-size: 0.95rem; }
/* Claims table: a real table at width, stacked rows on a phone. */
.claims { width: 100%; border-collapse: collapse; font-size: 0.95rem; }
.claims caption { text-align: left; font-family: var(--display); font-size: 1.5rem; padding: 14px 0 6px; }
.claims th, .claims td { text-align: left; vertical-align: top; padding: 12px 14px 12px 0; border-top: 1px solid var(--rule); }
.claims thead th { font-family: var(--mono); font-weight: 500; font-size: 0.74rem; letter-spacing: 0.06em; text-transform: uppercase; color: var(--muted); border-top: 0; padding-bottom: 6px; }
.claims tbody th { font-weight: 600; width: 27%; }
.claims td.says { max-width: 62ch; }
.claims td.says .cites { margin-top: 6px; }
.claims td.st, .claims th.st { width: 1%; white-space: nowrap; padding-right: 0; }
.claims tr.grp th { width: auto; font-family: var(--display); font-weight: 400; font-size: 1.45rem; padding-top: 22px; border-top: 0; }
@media (max-width: 720px) {
  .claims, .claims tbody, .claims tr, .claims th, .claims td { display: block; width: auto; }
  .claims thead { display: none; }
  .claims tr { border-top: 1px solid var(--rule); padding: 12px 0; display: grid; gap: 6px; }
  .claims th, .claims td { border: 0; padding: 0; }
  .claims tbody th { width: auto; }
  .claims td.st { order: -1; }
  .claims tr.grp { border-top: 0; padding-top: 4px; }
  .claims tbody:first-of-type tr.grp th { padding-top: 6px; }
}
/* My reading, checked */
.checks { list-style: none; margin: 0; padding: 0; display: grid; gap: 0; }
.checks li { display: grid; grid-template-columns: 7.5rem minmax(0, 1fr); gap: 4px 16px; padding: 14px 0; border-top: 1px solid var(--rule); }
.checks li.grp { display: block; border-top: 0; padding: 18px 0 4px; font-family: var(--mono); font-size: 0.78rem; letter-spacing: 0.06em; text-transform: uppercase; color: var(--muted); }
.checks .said { font-style: italic; }
.checks .body { display: grid; gap: 6px; min-width: 0; }
.checks .body p:not(.said) { color: var(--muted); font-size: 0.95rem; }
@media (max-width: 560px) { .checks li { grid-template-columns: minmax(0, 1fr); } }
/* Two accounts side by side */
.accounts { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(420px, 100%), 1fr)); gap: 28px 32px; align-items: start; }
.account { display: grid; gap: 0; min-width: 0; }
.account > header { display: grid; gap: 4px; padding-bottom: 12px; }
.account > header h3 { font-family: var(--display); font-weight: 400; font-size: 1.6rem; line-height: 1.15; }
.acct { display: grid; gap: 8px; padding: 16px 0; border-top: 1px solid var(--rule); min-width: 0; }
.acct p { font-size: 0.95rem; }
.acct .stills { display: grid; gap: 14px; margin-top: 6px; }
/* Roadmap */
.byapp { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(230px, 100%), 1fr)); gap: 14px; }
.byapp .col { background: var(--sheet); border: 1px solid var(--rule); border-radius: 6px; padding: 14px 16px; display: grid; gap: 8px; align-content: start; min-width: 0; }
.byapp h3 { font-family: var(--display); font-weight: 400; font-size: 1.35rem; }
.byapp ul { list-style: none; margin: 0; padding: 0; display: grid; gap: 6px; }
.byapp li { display: grid; grid-template-columns: 2.6rem minmax(0, 1fr); gap: 2px 8px; font-size: 0.9rem; align-items: baseline; }
.byapp li a { text-decoration: none; font-family: var(--mono); font-size: 0.82rem; color: var(--muted); }
.byapp li .pill { grid-column: 2; justify-self: start; }
.phase { display: grid; gap: 14px; }
.phase > h3 { font-family: var(--mono); font-weight: 500; font-size: 0.82rem; letter-spacing: 0.04em; text-transform: uppercase; color: var(--muted); border-top: 1px solid var(--rule); padding-top: 12px; }
.rcards { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(330px, 100%), 1fr)); gap: 16px; }
.card { scroll-margin-top: 24px; }
.card dl { margin: 0; display: grid; gap: 8px; font-size: 0.93rem; }
.card dt { font-family: var(--mono); font-size: 0.72rem; letter-spacing: 0.06em; text-transform: uppercase; color: var(--muted); }
.card dd { margin: 0; min-width: 0; }
.card.is-prog { border-color: var(--tc); }
.ideamap { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(250px, 100%), 1fr)); gap: 8px 24px; list-style: none; margin: 0; padding: 0; }
.ideamap li { display: grid; grid-template-columns: 1.6rem minmax(0, 1fr); gap: 2px 8px; font-size: 0.93rem; padding: 6px 0; border-top: 1px solid var(--rule); }
.ideamap .n { font-family: var(--mono); color: var(--muted); font-size: 0.82rem; }
.ideamap .to { grid-column: 2; display: flex; flex-wrap: wrap; gap: 6px; align-items: baseline; font-size: 0.86rem; color: var(--muted); }
@media (prefers-reduced-motion: no-preference) { html { scroll-behavior: smooth; } }
</style>
<main>
""")

# ---- Header -----------------------------------------------------------------
n_prog = sum(1 for r in ROADMAP if r[4] == "in progress")
add('<header class="head">')
add('<p class="eyebrow">Video analysis · for the suite · updated 2 Nov 2026</p>')
add('<h1>Two AI workflow videos, read frame by frame and checked against the transcripts</h1>')
add('<p class="lede">What the two videos you shared show on screen, what your transcript research says was actually claimed and demonstrated, and how both become one roadmap across Production Lab, RenderBrief, the Video Editor and the Booster Desk.</p>')
add('<div class="status">'
    '<span><b>420 frames</b> from the storyboards</span>'
    '<span><b>Transcripts</b> read in full in your research, 1 Nov</span>'
    '<span><b>21 stills</b> from your research</span>'
    f'<span><b>R0–R12</b> mapped, {n_prog} in progress</span></div>')
add('<div class="videos">')
for k in ("v1", "v2"):
    v = V[k]
    add(f'<article class="video"><p class="eyebrow">Video {LETTER[k]}</p><h3>{html.escape(v["title"])}</h3>'
        f'<p>{html.escape(v["thesis"])}</p><dl>'
        f'<dt>Channel</dt><dd>{html.escape(v["channel"])}</dd>'
        f'<dt>Length</dt><dd>{v["length"]}, published 28 Oct 2026</dd>'
        f'<dt>Format</dt><dd>{html.escape(v["format"])}</dd>'
        f'<dt>Link</dt><dd><a href="https://youtu.be/{v["id"]}">youtu.be/{v["id"]}</a></dd>'
        f'<dt>Frames</dt><dd>{v["frames"]} at 160×90, plus {sum(1 for (l, _f) in STILLS if l == LETTER[k])} of your stills at full size</dd></dl></article>')
add('</div>')
add('<nav class="toc" aria-label="On this page"><ol>'
    '<li><a href="#h-settle">What the transcripts settle</a></li>'
    '<li><a href="#h-accounts">The two accounts</a></li>'
    '<li><a href="#h-road">Roadmap R0–R12</a></li>'
    '<li><a href="#h-v1">Video A frames</a></li>'
    '<li><a href="#h-v2">Video B frames</a></li>'
    '<li><a href="#h-patterns">Patterns</a></li>'
    '<li><a href="#h-ideas">Ten ideas</a></li>'
    '<li><a href="#h-all">Every frame</a></li>'
    '<li><a href="#h-method">How this was made</a></li></ol></nav>')
add('</header>')

# ---- 1. What the transcripts settle -----------------------------------------
add('<section aria-labelledby="h-settle"><h2 id="h-settle">What the transcripts settle</h2>')
add('<p><b>Video A</b> is Matt Wolfe\'s interview with Nate Herk (38:09), on Wolfe\'s channel. <b>Video B</b> is Riley Brown\'s tour of his own agent stack (31:28). '
    'This page calls them A and B, as your research does.</p>')
add('<div class="legend">'
    f'<span>{pill("shown", "ok")} visible on screen in the video</span>'
    f'<span>{pill("speaker report", "warn")} said, not demonstrated</span>'
    f'<span>{pill("unproven", "bad")} claimed or implied, and the video itself doesn\'t support it</span></div>')
add('<div class="sheet"><table class="claims">'
    '<thead><tr><th scope="col">Claim</th><th scope="col">What the transcript says</th><th scope="col" class="st">Status</th></tr></thead>')
for letter, label in (("A", "Video A · Nate Herk on Matt Wolfe's show"), ("B", "Video B · Riley Brown's stack")):
    add(f'<tbody><tr class="grp"><th colspan="3" scope="colgroup">{html.escape(label)}</th></tr>')
    for claim, says, status, cs in CLAIMS[letter]:
        add(f'<tr><th scope="row">{html.escape(claim)}</th>'
            f'<td class="says">{html.escape(says)}{cites(cs)}</td>'
            f'<td class="st">{pill(status, STATUS_CLASS[status])}</td></tr>')
    add('</tbody>')
add('</table></div>')

add('<h3 style="font-family:var(--display);font-weight:400;font-size:1.6rem;margin-top:12px">My frames-only reading, checked</h3>')
add('<p>Each line of my “claims worth checking”, plus the readings the transcripts changed most. '
    f'{pill("right", "ok")} {pill("incomplete", "warn")} {pill("wrong", "bad")} {pill("answered", "info")} (an open question, now answered).</p>')
add('<ul class="checks">')
for said, verdict, now, cs in CHECKS:
    if verdict is None:
        add(f'<li class="grp">{html.escape(said)}</li>')
        continue
    add(f'<li><span>{pill(verdict, VERDICT_CLASS[verdict])}</span><div class="body">'
        f'<p class="said">{html.escape(said)}</p><p>{html.escape(now)}</p>{cites(cs)}</div></li>')
add('</ul></section>')

# ---- 2. The two accounts -----------------------------------------------------
add('<section aria-labelledby="h-accounts"><h2 id="h-accounts">The two accounts, side by side</h2>')
add('<p>A short, section-by-section summary of each video from your transcript research, with your selected stills at full size. '
    'Chips with an outline jump to one of these stills; plain chips jump to the nearest storyboard frame.</p>')
add('<div class="callout"><p><b>Research excerpts, not reusable B-roll.</b> These stills are third-party frames kept as evidence for the readings above. '
    'Don\'t cut them into a video, thumbnail or landing page. Your research left out four frames that held account or personal details (A 35:17, A 36:03, B 26:38, B 29:24).</p></div>')
add('<div class="accounts">')
heads = {"A": ("Video A", "Matt Wolfe with Nate Herk", "Editing, a decision panel, and an Instagram pipeline"),
         "B": ("Video B", "Riley Brown's stack tour", "Coordinators, versions, connectors, and an unsolved memory")}
for letter in ("A", "B"):
    e, t, sub = heads[letter]
    add(f'<article class="account" aria-labelledby="acct-{letter}"><header><p class="eyebrow">{e}</p>'
        f'<h3 id="acct-{letter}">{html.escape(t)}</h3><p class="note">{html.escape(sub)}</p></header>')
    for rng, title, summary, stills in ACCOUNTS[letter]:
        add(f'<div class="acct"><p class="row"><span class="tc">{letter} {rng}</span></p><h4>{html.escape(title)}</h4><p>{html.escape(summary)}</p>')
        if stills:
            add('<div class="stills">' + "".join(still_figure(letter, f) for f in stills) + '</div>')
        add('</div>')
    add('</article>')
add('</div></section>')

# ---- 3. Roadmap ----------------------------------------------------------------
add('<section aria-labelledby="h-road"><h2 id="h-road">Roadmap: R0–R12 across the four apps</h2>')
add('<p>Your research\'s thirteen items, each read for what it means in this suite, with its source evidence, a one-line acceptance test and where it stands. '
    'It ranks by dependency and risk, not by promised return.</p>')
add('<div class="callout"><p><b>What stays with you.</b> Publication, OAuth, spend and merges are yours to approve. '
    'Work drawn from these videos stays in draft PRs until you say merge.</p></div>')
add('<div class="legend">'
    f'<span>{pill("in progress", "prog")} a draft PR is open</span>'
    f'<span>{pill("next, as draft PRs", "next")} starts next</span>'
    f'<span>{pill("planned", "plan")} queued after that</span>'
    f'<span>{pill("proposed", "prop")} from your research, not scheduled</span></div>')

add('<div class="byapp">')
for akey, aname in APPS:
    add(f'<div class="col"><h3>{aname}</h3><ul>')
    for rid, title, _p, apps, status, *_rest in ROADMAP:
        if akey in apps:
            add(f'<li><a href="#r-{rid}">{rid}</a><span>{html.escape(title)}</span>{pill(status, ROAD_STATUS[status])}</li>')
    add('</ul></div>')
add('</div>')

PHASES = [("P0", "P0 · Reconcile before expanding"), ("P1", "P1 · Make work and artifacts inspectable"),
          ("P2", "P2 · Help with the actual edit and creative decisions"), ("P3", "P3 · Optional operations and measured learning"),
          ("P1–P3", "P1 to P3 · Runs alongside")]
for ph, label in PHASES:
    items = [r for r in ROADMAP if r[2] == ph]
    if not items:
        continue
    add(f'<div class="phase"><h3>{html.escape(label)}</h3><div class="rcards">')
    for rid, title, _p, apps, status, means, ev, accept, absorbs in items:
        apps_html = " ".join(f'<span class="app">{APP_NAME[a]}</span>' for a in apps)
        if ev:
            ev_html = cites(ev)
        else:
            ev_html = '<span class="note">Repository state, not the videos.</span>'
        if absorbs:
            ab = ", ".join(f'idea {i}{" (in part)" if part else ""}' for i, part in absorbs)
        else:
            ab = "None of my ten; this is new from your research."
        cls = " is-prog" if status == "in progress" else ""
        add(f'<article class="card{cls}" id="r-{rid}"><header><span class="rank">{rid} · {ph}</span><h3>{html.escape(title)}</h3></header>'
            f'<div class="meta">{pill(status, ROAD_STATUS[status])} {apps_html}</div>'
            f'<dl><div><dt>What it means here</dt><dd>{html.escape(means)}</dd></div>'
            f'<div><dt>Source evidence</dt><dd>{ev_html}</dd></div>'
            f'<div><dt>Accepted when</dt><dd>{html.escape(accept)}</dd></div>'
            f'<div><dt>Absorbs</dt><dd>{html.escape(ab)}</dd></div></dl></article>')
    add('</div></div>')

add('<h3 style="font-family:var(--display);font-weight:400;font-size:1.6rem;margin-top:12px">Where my ten ideas went</h3>')
add('<ul class="ideamap">')
for i, idea in enumerate(IDEAS, 1):
    dest = ABSORBED.get(i, [])
    if dest:
        to = " ".join(f'<a class="tc" href="#r-{rid}">{rid}{" (part)" if part else ""}</a>{"" if part else pill(st, ROAD_STATUS[st])}' for rid, st, part in dest)
        if all(part for _r, _s, part in dest):
            to += '<span>only in part; the rest is not scheduled</span>'
    else:
        to = 'Not in R0–R12; stays a craft idea for RenderBrief and the Booster. ' + pill("proposed", "prop")
    add(f'<li><span class="n">{i}</span><span>{html.escape(idea["name"])}</span><span class="to">{to}</span></li>')
add('</ul></section>')

# ---- Existing sections ---------------------------------------------------------
for k in ("v1", "v2"):
    v = V[k]
    add(f'<section aria-labelledby="h-{k}"><h2 id="h-{k}">Video {LETTER[k]}: what the frames show</h2>')
    add('<p class="note">My first pass, from the 160×90 storyboard frames before the transcripts arrived. Each frame is cited by its timecode, <span class="flag">my read</span> marks small text I could only partly make out, and a green line gives the transcript\'s correction where it changes the reading.</p>')
    for chapter, rows in KEY[k]:
        add(f'<div class="chapter"><h3>{html.escape(chapter)}</h3><div class="bin">')
        for t, cap, mine in rows:
            flag = ' <span class="flag">my read</span>' if mine else ''
            fix = FRAME_NOTES.get((k, t))
            fix_html = f'<span class="fix">{html.escape(fix)}</span>' if fix else ''
            add(f'<figure id="{k}-{t}"><img src="{SRC[k][t]}" alt="Video {LETTER[k]} at {tc(t)}" width="160" height="90" loading="lazy">'
                f'<figcaption><span class="row"><span class="tc">{LETTER[k]} {tc(t)}</span>{flag}</span><span>{cap}</span>{fix_html}</figcaption></figure>')
        add('</div></div>')
    add('</section>')

add('<section aria-labelledby="h-patterns"><h2 id="h-patterns">Patterns across both videos</h2><div class="patterns">')
for name, text, pc in PATTERNS:
    add(f'<div class="pattern"><h3>{html.escape(name)}</h3><p>{html.escape(text)}</p><div class="cites">{"".join(chip(a, b) for a, b in pc)}</div></div>')
add('</div></section>')

add('<section aria-labelledby="h-ideas"><h2 id="h-ideas">Ten ideas for the suite</h2>')
add('<p>My first-pass ideas, ranked by value for the work it takes. Each card now says which roadmap item carries it. Every idea keeps the suite\'s rules: it runs locally with no new dependency, human gates stay human, nothing changes a stored format, and no app posts to any account.</p>')
add('<div class="ideas">')
for i, idea in enumerate(IDEAS, 1):
    dest = ABSORBED.get(i, [])
    if dest:
        road = "Roadmap: " + " ".join(f'<a class="tc" href="#r-{rid}">{rid}{" (part)" if part else ""}</a> {"" if part else pill(st, ROAD_STATUS[st])}' for rid, st, part in dest)
    else:
        road = 'Roadmap: not in R0–R12 ' + pill("proposed", "prop")
    add(f'<article class="idea"><header><span class="rank">{i} of 10</span><h3>{html.escape(idea["name"])}</h3></header>'
        f'<div class="meta"><span><b>{html.escape(idea["app"])}</b> · {html.escape(idea["where"])}</span><span>Size: <b>{idea["size"]}</b></span></div>'
        f'<p>{html.escape(idea["build"])}</p><p class="note">{html.escape(idea["note"])}</p>'
        f'<div class="meta">{road}</div>'
        f'<div class="cites">{"".join(chip(a, b) for a, b in idea["ev"])}</div></article>')
add('</div></section>')

add('<section aria-labelledby="h-not"><h2 id="h-not">Seen, and not taken</h2><ul class="list">')
for name, why, (a, b) in NOT_TAKEN:
    add(f'<li>{chip(a, b)}<h3>{html.escape(name)}</h3><p>{html.escape(why)}</p></li>')
add('</ul></section>')

add('<section aria-labelledby="h-all"><h2 id="h-all">Every frame</h2>')
add('<p class="note">All 420 storyboard frames in order, so you can check any reading above against its neighbours.</p>')
for k in ("v1", "v2"):
    add(f'<details id="all-{k}"><summary>Video {LETTER[k]}: all {len(ALL[k])} frames</summary><div class="strip">')
    for t, src in ALL[k]:
        add(f'<figure id="all-{k}-{t}"><img src="{src}" alt="Video {LETTER[k]} at {tc(t)}" width="160" height="90" loading="lazy"><figcaption>{tc(t)}</figcaption></figure>')
    add('</div></details>')
add('</section>')

add('<section class="method" aria-labelledby="h-method"><h2 id="h-method">How this was made</h2>')
add('<p>The frames are YouTube\'s own scrub-preview storyboard for each video: the small pictures you see when you hover the progress bar. They are real frames from across the whole runtime, one every 10 seconds at 160×90. Large type and layouts are readable; small interface text is not. A 10-second sample can miss a moment that flashes by.</p>')
add('<p>YouTube refused the captions to this machine, so my first pass worked from frames, chapters and descriptions only. The transcripts arrived with your research bundle of 1 November: complete automatic-caption reads of both videos, 21 full-resolution stills, and the R0–R12 proposals. The transcript sections above summarise that research and keep its labels for what was shown, said or unproven. Nothing here retests a tool, account or claim.</p>')
add('<p>The page loads nothing from the network: frames, stills and fonts are all inline.</p>')
add('</section>')

add("""</main>
<script>
(function () {
  function show(id) {
    var el = document.getElementById(id);
    if (!el) return;
    var d = el.closest('details');
    if (d && !d.open) d.open = true;
    document.querySelectorAll('figure.hit').forEach(function (f) { f.classList.remove('hit'); });
    if (el.tagName === 'FIGURE') el.classList.add('hit');
    el.scrollIntoView({ block: 'center' });
  }
  document.addEventListener('click', function (e) {
    var a = e.target.closest('a.tc');
    if (!a) return;
    e.preventDefault();
    var id = a.getAttribute('href').slice(1);
    try { history.replaceState(null, '', '#' + id); } catch (err) {}
    show(id);
  });
  if (location.hash) show(location.hash.slice(1));
  window.addEventListener('hashchange', function () { show(location.hash.slice(1)); });
})();
</script>
""")

with open(OUT, "w", encoding="utf-8") as fh:
    fh.write("\n".join(parts))
print(OUT, os.path.getsize(OUT))
