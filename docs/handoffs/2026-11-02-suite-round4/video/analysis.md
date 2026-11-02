# Two videos, read for the suite: frames first, transcripts pending

## What this rests on

- **Frames: real frames from inside both videos**, not the thumbnail. They come from YouTube's own scrub-preview storyboard (the strip you see when you hover the progress bar):
  - 230 frames from video 1 and 190 from video 2, one every 10 seconds across the whole runtime;
  - 160×90 px each, so big type, layouts and page structure are readable and small UI text is not;
  - every frame is in `S/w32/videos/<id>/sb-frames/` as `f_NNN_tMMSS.jpg`, with labelled contact sheets in `.../sb-sheets/`.
- **Words: the creators' own chapter lists and descriptions** from each video's page.
- **Not yet: the transcripts.** YouTube refused captions to this machine (rate limit), and the owner is sending them.
  - Anything about what was *said* is marked **unverified** until the transcripts arrive.
  - A 10-second sample can also miss a short on-screen moment, so the frames are a sample, not the whole video.
- **Citations:**
  - `V1 12:46` means video 1's frame at 12:46.
  - "(chapter)" and "(description)" quote the creator's page text.
  - "my read" marks small text I could only partly make out.

| | Video 1 | Video 2 |
|---|---|---|
| Link | https://youtu.be/AtjFk9f44HE | https://youtu.be/YT0u2eQ-Aj4 |
| Title | Nate Herk Breaks Down His 3 Most Powerful AI Automations | My AI Setup Feels Like Cheating (Here's All of It) |
| Channel | Matt Wolfe | Riley Brown |
| Length | 38:09 | 31:28 |
| Published | 2026-10-28 | 2026-10-28 |
| Format | Two-person remote interview with screen shares | Solo walkthrough of a tool stack, mostly screen recording |

---

## Video 1: "Show Me Your Workflow" with Nate Herk

**Thesis (description):** three workflows the guest uses every day:
- "using Claude Code to automatically edit videos";
- "an AI expert panel called The Roast Room to make better decisions";
- "an AI social media manager that researches, creates, and publishes Instagram content".

It also covers "using AI to replicate his editing style" and "systems that keep improving over time."

### Section by section (chapters, with what the frames show)

1. **Show Me Your Workflow (0:00–1:03).**
   - A cold open with one talking head (`V1 00:00–00:50`), then the guest's channel page (`V1 00:30`).
   - A full-screen white-on-black card reads **"AUTOMATED AI EDITING WORKFLOW"** (`V1 00:40`).
   - The show's own pixel-art title card follows: **"SHOW ME YOUR WORKFLOW"** (`V1 01:00`).
2. **Teaching AI to Edit Videos in Your Style (1:03–6:33).** It opens on a finished reel captioned "Edited with AI" (`V1 01:59`), then the system's own pages:
   - **"27 REELS THAT ALREADY WORKED"**, a grid of past reels used as the reference set (`V1 02:09`);
   - **"/REEL-EDIT — how it was built"**, a named command with its own write-up (`V1 02:29`);
   - **"ONE RECORDING, TWO EDITORS"**, the same footage cut twice and compared (`V1 02:39`);
   - a **"RAW"**-labelled player beside an edited version (`V1 03:19`), and two versions of a vertical clip side by side (`V1 05:18`);
   - chapter-style cards: **"MUSIC & SOUND DESIGN"** (`V1 03:39`) and **"HOW THEY GOT THERE"** (`V1 04:59`);
   - an audio spectrogram across a whole clip (`V1 05:58–06:08`), a grid of sampled frames (`V1 06:18`), and a dashboard of three coloured result boxes (`V1 06:28`; the labels are unreadable).
3. **How the AI Editing Workflow Works (6:33–13:50).**
   - **"/YOUTUBE-EDIT — how the long-form videos get edited"**, with a lower third reading **"…O RECORDINGS IN, ONE EDIT OUT"** (`V1 08:08`; my read: "TWO RECORDINGS IN").
   - A terminal session (`V1 08:18`), and a page of clips with thumbnails in a row like a timeline (`V1 08:57`, `09:27`).
   - Two panels labelled **"Human Edit"** and **"AI Edit"** side by side (`V1 09:37`).
   - Then a polished explainer, apparently the system's own output, with large kinetic statements (`V1 11:27–13:06`):
     - **"Listen first."**, the speaker's video beside a column of words, each with its own time (`V1 12:07`, `12:26`);
     - **"Never clip a word."** over a waveform (`V1 12:46`); in the next frame two vertical cut lines bracket a word, under an orange label (`V1 12:56`; my read: "TRANSCRIPT SAID: CUT HERE");
     - **"Everything lands on something."** and **"Captions light up on the exact word."** beside two vertical clips (`V1 13:06`).
4. **The Roast Room: Build Your Own AI Expert Panel (13:50–20:37).**
   - A web page with a row of about ten portrait "seats" over **"Bring a decision to the Roast Room"**, plus a text field and buttons (`V1 14:26`, `19:24`).
   - A decision page with a score beside each numbered line (`V1 14:56`).
   - A three-column table of seats (`V1 15:55`; header words unreadable).
   - In a code editor, one markdown file per seat, for example **"Gary Vaynerchuk seat: hot sheet"** with sections such as "Worldview in three sentences" (`V1 18:15`). **The seats imitate real, named people.**
5. **Testing the Roast Room on Matt's Newsletter Strategy (20:37–26:49).**
   - The panel runs on a real question: the current speaker is lit, and their words show under the row of portraits (`V1 22:24–25:13`).
   - A scored list sits on the right (`V1 24:13`).
   - It ends on a verdict page with a green **"GO"** badge (`V1 25:43`) and a white report with a bar per item (`V1 26:02`).
6. **Automating Instagram Research, Content, and Posting (26:49–36:24).**
   - A research grid of news thumbnails (`V1 27:12`), an Instagram profile (`V1 27:22`, `29:31`), and generated carousel posts with bold captions:
     - "AI MOVES FAST, SO WE SHARE WHAT'S IMPORTANT TO KNOW" (`V1 27:42`);
     - "Anthropic got more valuable. On paper, that's a loss." (`V1 28:12`).
   - A comment-to-DM call to action: **"CLAWD — Comment this word. We'll DM you the PDF and the full guide."** (`V1 28:42`).
   - Grids of generated designs (`V1 31:51–33:50`), and a spreadsheet log of posts (`V1 36:00`).
7. **How to Try Nate's AI Workflows (36:24–end).** The host talks to camera (`V1 36:20–37:59`).

### What the frames add that the chapter list never says

- The editing system **learns from proof**: a fixed set of 27 reels "that already worked" is the style reference (`V1 02:09`).
- It **compares its cut against a human's cut of the same recording** (`V1 02:39`, `09:37`), and shows raw and edited versions side by side (`V1 03:19`, `05:18`).
- It **states its rules in plain words**, as a short list (`V1 12:07–13:06`):
  - listen first;
  - never clip a word;
  - everything lands on something;
  - captions light up on the exact word.
- Each editing command has its own **"how it was built"** page (`V1 02:29`, `08:08`).
- The decision panel **scores and ends in a verdict card** (`V1 24:13`, `25:43`). It is a page the viewer can read, not a chat log.
- **Video craft:**
  - full-screen bold cards open each part (`V1 00:40`, `01:00`, `03:39`, `04:59`);
  - during screen shares both speakers stay on screen as small round face-cams in the bottom corners (`V1 01:59–13:06`, `14:26–35:20`);
  - every screen share sits on the same blue-violet gradient frame.

### Claims worth checking against the transcript

- How "your style" is learned from the 27 reels: rules, examples, or measurements? (unverified)
- What "two recordings in" means: two cameras, or two takes? (unverified)
- Whether the cut lines snap to word timings from the transcript, as `V1 12:56` suggests. (unverified)
- Whether posting to Instagram is fully automatic or approved by a person. The description says it "publishes". (unverified)

---

## Video 2: "My AI Setup Feels Like Cheating"

**Thesis (description):** "I spent $10,000 testing AI agent tools. Here's the stack I actually use to create content and run my business, and how I decide when to use Claude Code, Codex, and GrokBot." It covers building apps, editing videos, voice with Dots, and Composio "so my agents can share skills and plugins." Sponsored by Superhuman.

### Section by section

1. **Intro (0:00–1:01).**
   - A stakes card, **"I'VE SPENT OVER $10,000"**, over a row of tool icons (`V2 00:10`).
   - A face-cam with an on-screen list of what is covered: "For Video Editing / Content Creation / App Building / Document Creation / and more" (`V2 00:20`, my read).
   - Then the device the whole video hangs on: **"My full agent stack"**, a grid with one row per tool and one column per use (`V2 00:30`).
2. **Claude Projects (1:01–5:53).**
   - Screen recordings of a desktop chat app.
   - Hand-drawn notes over a black canvas: the word "local" with arrows (`V2 01:29`), and "cloud" and "local" arrows (`V2 01:59`).
   - Phone captures, shown as a phone mock-up on a cream page (`V2 03:58–04:58`).
3. **Building Apps with Claude Code (5:53–8:45).**
   - The grid returns with its first cell lit (`V2 05:08`).
   - A hand-drawn split: one coding agent "coordinate[s] claude sessions" and the other "coordinate[s] codex sessions" (`V2 05:28`), then two model names, one noted as "best at coding frontend" (`V2 08:17–08:27`, my read).
4. **Design & Slides with Claude (8:45–11:30).** A finished slide deck, dark slides with one red accent (`V2 08:57–10:36`):
   - **"Anthropic's S-1 / By the numbers"**;
   - "Six months of costs vs. six months of revenue";
   - customer tiers and a timeline.
5. **Video Editing with Claude (11:30–15:45).**
   - The grid's video-editing cell lights (`V2 11:26`).
   - A **"Published videos"** list with per-video numbers (`V2 11:46`).
   - A dark editor with a vertical frame in the middle that changes as the edit goes on (`V2 11:55–13:45`).
   - A card reading roughly "building the … for video editing" (`V2 14:05`, my read).
   - The sponsor read: "What if your inbox could become a plan you actually…" over the face-cam (`V2 14:34`), the product's screens (`V2 14:44–15:24`), and a sponsor lower third (`V2 15:34`).
6. **Codex & Dots Voice Assistant (15:45–18:57).**
   - A chat with blue user bubbles and a red recording pill at the top right, in voice mode (`V2 15:54–18:33`).
7. **Codex Computer Use, Claude vs Codex, Email & Slack, Composio, Memory, GrokBot (18:57–end).**
   - The grid comes back again and again, filling cell by cell (`V2 18:43–21:42`, `26:50–30:58`), with a three-icon diagram whose middle slot is "?" (`V2 22:21`).
   - A plugins page (`V2 22:51–23:31`) and light-themed connection and inbox pages (`V2 23:41–26:00`).
   - Close on the face-cam (`V2 31:08`).

### What the frames add

- **One map, shown again and again.** "My full agent stack" comes back more than ten times, one more cell lit each time (`V2 00:30` to `30:58`). In a 31-minute video the viewer always knows where they are and what is left.
- **Promise, then map.** The stakes card (`V2 00:10`) is followed at once by the list of what is covered (`V2 00:20`), all inside 30 seconds.
- **Every phone capture is framed** as a device on a calm cream page (`V2 03:58`, `06:37`, `07:17`). Vertical footage never fills a 16:9 frame raw.
- **Hand-drawn notes** carry the reasoning (`V2 01:29`, `05:28`, `08:17`). They are cheap to make and clearly separate from captured product UI.
- **A small face-cam stays in the top right** through the screen recordings (`V2 00:30` onward).

### Claims worth checking against the transcript

- What the editing tool at `V2 11:55–13:45` is, and what Claude changes in it. (unverified)
- "Claude vs Codex: How I Split Usage": what the split actually is. (unverified)
- "The Memory Problem": what it is and what fixes it. (unverified)

---

## Patterns across both videos

1. **Proof before process.**
   - Video 1 shows an AI-edited reel before explaining anything (`V1 01:59`).
   - Video 2 states the stakes before the tools (`V2 00:10`).
2. **A visible map of the whole thing:**
   - video 2's stack grid (`V2 00:30` onward);
   - video 1's chapter cards (`V1 00:40`, `01:00`, `03:39`, `04:59`).
3. **Comparison as the argument:**
   - Human Edit against AI Edit (`V1 09:37`);
   - raw against edited (`V1 03:19`);
   - one recording, two editors (`V1 02:39`).
4. **Rules written as short sentences** a person can check (`V1 12:07–13:06`).
5. **Named commands with their own "how it was built" pages** (`V1 02:29`, `08:08`).
6. **A panel of named seats ending in a readable verdict** (`V1 14:26–26:12`).
7. **People stay on screen during screen work**, as face-cams in the corners (both videos).
8. **Vertical footage is framed, never stretched** (`V2 03:58`, `V1 02:49`).

## Ideas for the suite (what each would mean here)

Every idea keeps the suite's rules:
- local only, with no new runtime dependency or remote resource;
- human gates stay human;
- nothing changes an existing storage key, format, route or id;
- no app posts to any account.

| # | Idea | Evidence | Where in the suite | What we'd build | Size and risk |
|---|---|---|---|---|---|
| 1 | **Never clip a word** | `V1 12:46`, `12:56` | Video Editor › Story Workbench and Cuts | The Workbench already knows each recording's words and the pauses between them, and `production_transcript.py propose` adds 120 ms of breathing room around speech. Flag any keeper edge that falls inside a transcript entry instead of in a pause. Name the words it cuts, and offer "Move to the pause at 0:12.4". It stays a warning and never moves anything by itself. | Small, from data the Editor has. Highest value per line of code. |
| 2 | **Two edits side by side** | `V1 02:39`, `03:19`, `05:18`, `09:37` | Video Editor › Drafts and the review page | Compare two drafts of the same recording, or source against draft, with one shared play/pause and time. It approves nothing, like the review page. | Medium. Must keep the review page's CSP as approved. |
| 3 | **"How this draft was built"** | `V1 02:29`, `08:08` | Video Editor › Drafts; Lab › the Edit stage | A plain list of what made the draft: the recipe operators used, style rules applied, words and pauses removed, and keepers chosen. Built from the existing recipe and plan files. In the Lab it would sit beside the Edit stage's How card, which today holds only the Editor's import commands. | Small to medium. Read-only. |
| 4 | **Proven references for style** | `V1 02:09` | Booster › Videos and Retro → Lab handoff → Editor › Style & review | Mark the channel's own past winners as style references. The Editor's Style & review lists them beside the rules, and rules still enter the style profile only when the director selects them (the skill's existing rule). | Medium. Crosses apps, so it goes through the Lab's handoff, not new storage. |
| 5 | **A panel of seats before a packaging decision** | `V1 14:26–26:12` | Booster › Package and Thumbnail (the existing packaging review draft) | Run the packaging review as named *role* seats: the scrolling phone viewer, the returning subscriber, the skeptic, the search viewer. Each asks its one question and gives a score with one sentence. It ends in a verdict card. The pick stays the person's, through the existing `pick-package` gate. | Medium. Prompt and display work in the existing AI draft path. **Role seats only, never real people's personas.** |
| 6 | **A map that returns** | `V2 00:30` to `30:58` | RenderBrief › Scene Plan; Booster › Script (retention map) | Suggest a recurring "map" beat for videos over about 8 minutes: the same layout each time, one more cell lit, used as the rehook. In the Booster's retention map it is a named rehook type. | Small to medium. RenderBrief must not add a new shot kind to the brief format, so build it from existing beats and shots. |
| 7 | **Chapter cards and face-cam screens** | `V1 00:40`, `03:39`, `04:59`; `V1 01:59` onward; `V2 00:30` onward | RenderBrief › Scene Plan presets | Presets that lay out a full-screen chapter card at each chapter start, and screen-share shots that keep the speaker as a small face-cam. | Small, as presets on the existing format. |
| 8 | **Frame vertical footage** | `V2 03:58`, `06:37`; `V1 02:49` | Video Editor recipe (fit, fill, punch-in); RenderBrief storyboard | A "device frame on a calm page" treatment for 9:16 inside 16:9, next to the existing "fit". | Medium. A new recipe operator needs render evidence (the skill's rule). |
| 9 | **Promise, then map, in the first 30 seconds** | `V2 00:10`, `00:20`; `V1 00:40` | Booster › Script (first 30 seconds); the landing pages | The opening checklist asks for one stakes line and one "what's inside" list. The same order applies to the four landing pages: show the result first, then the map. | Small. Wording and layout only. |
| 10 | **Captions on the exact word** | `V1 13:06` | Video Editor recipe captions | Word-by-word caption highlight needs word-level times. The Editor's transcripts are mostly phrase-level (Whisper segments), so this waits for word timings. | Later. Needs word timings first. |

**Not taken:**
- auto-posting to Instagram or any account (`V1 26:49–36:10`): no app may post;
- comment-to-DM keyword bots (`V1 28:42`): outside the suite, and they would need account access;
- voice assistants (`V2 15:54`): browser speech input sends audio off the machine;
- personas of real people (`V1 18:15`).

## What the transcripts will change

- They give the spoken spine: why each step exists and the numbers behind it.
- They correct my "my read" lines.
- They settle the four unverified claims above, before any of ideas 1 to 6 is built to match what the creators actually do.
