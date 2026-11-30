## Source note
build.py has no `CHAPTERS` name. I took the chapter findings from `ACCOUNTS` (build.py:370–428), `CLAIMS` (242–316) and `CHECKS` (321–368). I also read R0–R12 (447–511) and analysis.md's Patterns (151–167), Ideas (169–188) and Not taken (190–194). The numbers in brackets below are build.py lines.

## Problems the suite can address

| # | Cite | What went wrong, or what was done by hand | Roadmap | Owner, and why |
|---|---|---|---|---|
| P1 | A 0:00–2:23 [373] | Time saved by AI editing was lost fixing bad cuts. | R3, R2 | Editor. It owns cuts and keepers. |
| P2 | A 12:13, 12:59; f_0081, f_0086 [263, 335, 380] | Transcript timing alone clipped word endings, so he added a waveform check. | R3. PR #25 flags edges inside words. The listening and audio check is still "next" [463]. | Editor. Its transcripts are Whisper segments, not words (video-editor/production_transcript.py:20, 88–120), with 120 ms handles (:125). That is the same phrase-level risk. |
| P3 | B 2:46 [298] | An agent message claimed audio normalisation and caption cleanup. Nothing was measured. | R12 | Editor. It owns the exact render, so measurements can bind to that file. |
| P4 | A 3:33, 6:06; f_0041 [254, 376] | Music and sound still need a person. He keeps a library of preferred sounds with notes. | R12 | Editor. An audio plan the person reviews and picks from. |
| P5 | B 3:01, 15:31, 17:25, 28:04; f_0025, f_0139 [284, 301, 410, 413, 426] | Items wait on him across many workers, and he takes over workers by hand. A job stalled at a weekly limit. An expired-access message asked him what to send. | R6 | Lab. It sees every production, so it can name the next blocker and the app that owns it. |
| P6 | A 26:48–35:55; A 27:12 [269, 387] | The account "runs itself", yet he revises and deletes posts by hand. He re-checks the source before publishing. | R9, R4 | Booster. It owns the publish pack (channel-booster/channel-booster/src/workflow.ts:277) and the confirm-publish gate (channel-booster/channel-booster/skills/booster-agent/references/gates.md:13). |
| P7 | B 19:04 [305, 416] | He stops uploads at a YouTube draft so he can review it. This is narrated, not shown. | R9 | Booster. It keeps publish-ready, draft, private and public as separate states. |
| P8 | A 2:23–8:03; f_0015, f_0040 [333, 376] | He built a style reference from 27 reels by hand and saved feedback into skills. The set was picked for success. | R2 | Booster knows the past winners. Editor proposes a recipe you can read. |
| P9 | A 35:56–38:09 [275, 391] | The feedback loop isn't built. The 24-hour metric cells are blank. | R10 | Booster. It already asks for 48-hour postmortem numbers (workflow.ts:307). |
| P10 | A 3:12, 5:01; f_0022, f_0060 [248, 349] | The AI-vs-human test reused a published clip. "Blind judges" had no protocol. | R8, plus idea 2 (now part of R5 and R8) | Editor. Side-by-side drafts on a review page that approves nothing. |
| P11 | A 13:49–26:47; f_0116, f_0173 [264, 267, 382] | All seats run on one model and speak in turn, so they aren't independent. Agent teams cost too much, so he went back to subagents. The verdict's arithmetic checks out; the advice is never checked. | R4 | Booster's packaging review and RenderBrief's critique, as role lenses. |
| P12 | B 4:32; f_0037 [286] | The 15/25 clip score is a demo state, not a result. | R4, R8 | Booster. |
| P13 | A 8:05; f_0054 [378] | Face-cam and screen recordings must be paired, and repeated takes cut. | R1 | Editor and Lab. R1's denied-permission and dropped-device cases [455] aren't in the videos (unverified as a creator pain). |
| P14 | B 11:31–14:11; f_0109, f_0112 [296, 407] | He relies on an early-access tool (V2) for versions, prompt history and approval. | R5 | Editor and Lab. Approval binds to the exact bytes, through the handoff. |
| P15 | B 22:27–28:03; f_0194, f_0217 [310, 313, 422] | Each agent platform needs its own setup. Memory doesn't follow him, and the memory service he tried lagged. | R7 | Lab, as local files only. |
| P16 | B 8:16–11:28 [405] | The deck's figures were never checked against the filing. This is the research's note, not something he admits. | R4 (claim support), R8 | RenderBrief. Briefs can link each claim to its source. |

All 16 fit the rules on these conditions:
- P3, P4: the person still picks the audio, and an agent's message never clears a check.
- P5: the Lab shows the state only. It never holds or refreshes access.
- P6, P7: the work stays local. Nothing uploads.
- P9: numbers are typed in by the person. No analytics are pulled.
- P11, P12: role seats only. A score is never an approval.
- P15: no account permissions or private memory leave the machine.

## Must not
- **Auto-posting** (A 26:48–35:55, a separate publish request [272]): no app posts.
- **Comment-to-DM bots** (A 28:42 [211]): they need account access.
- **The voice coordinator** (B 15:46–18:55 [212, 413]): browser speech sends audio off the machine.
- **Seats as named real people** (A 18:15 [213]): no personas.
- **Fixing expired access, request limits or live metrics** (P5, P9): these need accounts or remote calls. The suite can only show the state and take typed numbers.
- **A hosted connector or memory layer** (P15): local only.

## Ranked by how much a suite user would feel it
1. **P1 and P2, clipped words.** This hits every cut of every recording. The Editor's phrase-level timing has the same flaw. PR #25 starts the fix, and the listening check is the open half.
2. **P3 and P4, unmeasured audio.** Every render ships audio, and the suite has no loudness or peak check yet. I found no loudness code in video-editor/*.py (unverified for other folders).
3. **P5, not knowing what needs you.** Blocked and waiting jobs are spread across apps.
4. **P6 and P7, hand fixes before publish.** These are the last-mile edits and the draft stop.
5. **P8, building a style reference by hand.** It is a big one-time job and drifts after that.
6. **P10, no fair comparison.** Without one, nobody can say whether a recipe change helped.
7. **P9, no learning loop.** It is felt weekly, and it is cheap to start from typed numbers.
8. **P11 and P12, critique theatre.** A score can be mistaken for proof.
9. **P13, pairing face-cam and screen.**
10. **P14, versions and approval lineage.**
11. **P16, unsourced figures.**
12. **P15, context across agents.** It is real, but mostly outside a local suite.