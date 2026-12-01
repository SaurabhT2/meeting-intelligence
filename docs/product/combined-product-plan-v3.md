# Meeting Intelligence: Combined Product Plan and Roadmap

**Version:** 3.0 · **Date:** 28 November 2026

This document merges three earlier plans into one. Where they disagreed, Section 2 records the decision and the reason.

| Tag | Source document |
| --- | --- |
| **[O]** | *Phase-wise Product Roadmap and Otter.ai Parity*, v2.0. Its phase structure and feature IDs (`P0-01` and so on) are the backbone of this plan. |
| **[P]** | *Plaud Parity Plan*. Written against an earlier code state (agent v1.1.0, live transcription as a side branch). |
| **[D]** | *Feature Development Plan*, v1.0. Engineering designs: scheduler, retention, search, actions, privacy. |
| **[N]** | New in this merge. |

> **Reading the numbers.** Effort figures are rough planning estimates for one developer already familiar with the code, excluding iOS and design time (±40%). Parity percentages come from [O]; they are directional estimates of feature scope, not measures of quality. Section 9 proposes a scored method to replace them.

---

## 1. Summary

**Goal.** Become a credible alternative to Otter.ai and Plaud in the core meeting-assistant category, then win on what they are structurally poor at: private, local-first processing; evidence-linked answers; durable decision and commitment memory; and approval-gated automation.

**Strategy in one line.** Match on capture, transcription, summaries, search and AI chat. Differentiate on privacy, provenance and follow-through. Treat hardware and wearables as optional later tracks.

**What the merge changed**

1. **Ordering follows [O] and [P], not [D].** Playback, search, editing and templates now come before "Ask your meetings" (reasons in Section 2).
2. **Live transcription ships as a labelled beta** and gets no further investment until Phase 3. It is built and tested; the remaining work is server-side retention, an end-to-end test and accurate privacy copy.
3. **Action items are pulled forward.** A "My Actions" list with reminders moves from Phase 5 to Phase 2; the verifying Commitment Ledger stays in Phase 4.
4. **Phase 0 gains decisions and engineering prerequisites:** product direction, scheduler v2, PC-online status, a golden evaluation set and a parity scorecard.
5. **The notes contract is generalised in Phase 1** (core fields plus sections). Risks, next steps and templates all need it.

---

## 2. Where the plans disagreed, and the decision

| # | Topic | [O] | [P] | [D] | Decision in this plan | Reason |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Live transcription** | Close V1 release gates (P0-01, P1-04) | Finish, ship experimental, or park | Built end to end | **Ship as labelled beta.** Close gates in Phase 0. No more live work until real-time Q&A in Phase 3. | It already exists and passed device testing. Value in this category is mostly post-recording. |
| 2 | **Templates versus Ask first** | Templates (P2), Ask (P3) | Basics, templates, then Ask | Ask first | **Basics, then templates, then Ask.** | Ask needs playback (citations), indexing shared with global search, and an evaluation harness. Indexing starts in Phase 2 so Ask lands with less risk. |
| 3 | **Action items** | Items in notes (P1), ledger (P4), My Actions and reminders (P5) | Not covered | Own feature, early | **Rows, My Actions and local reminders in Phase 2; verified Commitment Ledger in Phase 4.** | Cheap, highly visible, and the data already exists in notes. |
| 4 | **Speaker identity** | Rename in P2; avoid unconsented voiceprints | Rename in Phase 2; diarization default later | Opt-in voiceprints in P3 | **Rename in Phase 2. Diarization default-on for shared-GPU jobs after accuracy is measured (Phase 2). Opt-in voiceprints in Phase 4 with legal review.** | Labels are low risk. Voiceprints are biometric data. |
| 5 | **Privacy controls** | Docs in P0, basics in P1, centre in P2 | Data-flow table in Phase 0 | Whole feature in P3 | **Docs in Phase 0, cascade delete and retention in Phase 1, privacy centre, consent kit and export/delete-all in Phase 2.** | Deletion is a Phase 1 exit requirement in [O]. |
| 6 | **Product direction** | Commercialisation in Phase 10 | Decide hosted, self-hosted or hybrid in Phase 0 | Assumes self-hosted | **Decide in Phase 0 (blocker); build per the decision in Phase 10.** | A hosted product changes scheduler, quotas and compliance work. |
| 7 | **Desktop capture, hardware** | Hardware in Phases 7 to 9 | Out of scope | Windows capture client as next bet | **Phases 7 to 10 are gated tracks.** A Windows capture client is added as a candidate in Phase 7. | It reuses the existing Windows agent and covers online meetings a phone cannot. |
| 8 | **Notes schema** | Adds risks and next steps (P1-14, P1-15) | Strict, fixed schema blocks templates | Core plus sections | **Generalise in Phase 1.** | One change serves risks, next steps and templates. |
| 9 | **Parity percentages** | 15% rising to 100% | Not used | Not used | **Keep as directional; recompute with a scorecard in Phase 0.** | Section 9 shows how sensitive they are to weighting. |

---

## 3. Verified baseline (28 Nov 2026)

Corrects the stale parts of [P] using the state of the code after our recent work.

| Area | Status | Notes |
| --- | --- | --- |
| Android recording | Built | Pause and resume in a foreground service; survives rotation and backgrounding; audio import |
| Live transcription (beta) | Built, device-tested on a Pixel | Android capture, chunk upload, SQL migration with RLS (tested on real Postgres), agent queue. **Gaps:** server-side chunk retention, end-to-end test through the final transcript, privacy copy |
| Android sign-in and sync | Built | PKCE magic link, automatic token refresh, offline queue with background retry |
| Windows agent 1.3.1 | Built | large-v3 on GPU, optional diarization, Ollama notes with a tolerant parser, retry when saving results, live-chunk queue; 157 tests |
| Speaker labels | Built, opt-in | Agent `-EnableDiarization`; Android renders speaker turns and talk time |
| Android CI | Green per owner | NDK r28, lint, unit tests, 16 KB alignment check |
| iOS and Web | **Unverified** | Parity with the Android fixes is unknown |
| Vercel API (`whisper-platform-api`) | **Not reviewed** | Contract for notes, templates, delete and cancel endpoints unconfirmed |

**Not built** (per [P] and [O]): audio playback, search (in-transcript and global), share and export, rename and delete, transcript editing, speaker renaming, job cancellation in the client, templates (one fixed schema), Ask, auto-pipeline, bookmarks and human notes, privacy centre.

### Competitive gaps

| Area | Otter [O] | Plaud (per [P]) | Us today |
| --- | --- | --- | --- |
| Summary templates | Summaries, takeaways | 10,000+ templates, custom, several per recording | One fixed schema |
| Ask your recordings | AI Chat across meetings | Answers linked to source audio | None |
| Automation | Follow-up and action automation | Auto transcribe, summarise, deliver | Three manual steps |
| Basics | Playback, search, sharing | Playback, global search, share, edit, highlights | None |
| Speaker labels | Recognition | Default and editable | Render-only; diarization opt-in |
| Capture extras | Desktop, browser, meeting agent | Highlights, text, photos | None |
| Distribution | Teams, integrations, MCP | Wearable, desktop, team workspace | Phone app plus PC worker |

**Structural constraint [P].** Quality transcription needs the owner's own GPU PC. The Phase 0 product-direction decision determines how much scale work is worthwhile.

---

## 4. Decisions required in Phase 0 (blockers)

- [ ] **Target user and direction:** self-hosted or small-team tool (A), hosted product (B), or hybrid with on-device free tier and hosted GPU upgrade (C). *[P]*
- [ ] **Live transcription:** confirm "ship as beta" (recommended) or park. *[P]*
- [ ] **Templates:** curated built-ins only, or user-created too. *[P]*
- [ ] **Opt-in cloud model** for hard Q&A questions, clearly labelled as leaving the device. *[D]*
- [ ] **Languages in scope** for benchmarks and embeddings (Hindi, Marathi, Hinglish, others). *[O][D]*
- [ ] **iOS parity:** required each phase, or batched. *[D]*
- [ ] **API repo access** to change contracts. *[P][D]*
- [ ] **Legal review** of recording-consent wording and any voiceprint plan. *[D]*

---

## 5. Guiding principles

1. **Close what exists before adding surface area.** *[P][O]*
2. **Ship cheap, visible basics before expensive AI.** *[P]*
3. **Local-first, honest privacy.** Anything leaving the device is opt-in and documented, including live chunks. *[all]*
4. **One notes pipeline, many templates.** Do not fork the worker per feature. *[P]*
5. **Every AI answer is checkable:** linked to meeting, speaker and timestamp. *[O][D]*
6. **Enhancements never block the core result.** Diarization, live text and notes failures must not lose a transcript. *[D]*
7. **Additive, numbered, idempotent migrations**, with row-level-security tests against a real Postgres. *[D]*
8. **Feature-flagged rollout:** launcher switch and app toggle per feature. *[D]*
9. **A feature counts only when implemented, integrated, validated and usable.** *[O]*
10. **Every phase ends with tests and updated docs.** *[P]*

---

## 6. Phase-wise roadmap

**How to read the tables.** `Src` is the source tag from the top of this document. IDs from [O] are kept; new rows continue each phase's numbering. [O]'s "Otter relevance" column is omitted to keep tables readable; it remains in the v2.0 document. Phase effort figures combine the three sources.

### Phase 0: Decisions, hygiene and foundation closure

**Effort:** 3 to 4 weeks · **Cumulative parity:** 15% [O] · **Release:** none (internal baseline)

| ID | Feature | Type | Src | Status / action |
| --- | --- | --- | --- | --- |
| P0-01 | Android live transcription V1 closure | Recording | O | Pixel tested; verify formal release gates; test three phones, Android 13 to 15 |
| P0-02 | Verify live-chunk backend end to end | AI Infrastructure | O D | Record, chunks, worker, live text, final transcript; add automated test |
| P0-03 | Verify migrations, RLS, storage policies | Security | O D | Real-user isolation tests (pattern already used for live SQL) |
| P0-04 | Verify offline recording and upload recovery | Reliability | O | Interruption, retry, duplicate prevention |
| P0-05 | Verify GPU worker processing and recovery | AI Infrastructure | O | Heartbeat, leases, retries, failure recovery |
| P0-06 | Confirm production API configuration | Platform | O | Set `RELEASE_API_BASE_URL`; validate Android, Web, iOS |
| P0-07 | PC/GPU agent online-offline status | Reliability | O D | `agent_status` heartbeat table and in-app banner |
| P0-08 | Processing progress and job status visibility | UX | O | Planned |
| P0-09 | Structured error reporting and actionable messages | Reliability | O P | Surface the agent's stable error codes in the UI |
| P0-10 | Android CI, lint, unit tests, APK, alignment | Engineering | O | Keep required; add instrumented smoke test (record to local transcript) |
| P0-11 | iOS and Web integration verification | Platform | O | Document status; claim nothing unverified |
| P0-12 | Crash reporting and recording recovery | Reliability | O D | Planned |
| P0-13 | Document local, shared-GPU, live and cloud data flows | Security | O P | One table: what leaves the phone, where stored, how long |
| P0-14 | Privacy copy matches actual processing | Security | O P | **Live mode uploads audio chunks; say so** |
| P0-15 | Feature flags and release configuration | Engineering | O D | Launcher switches and app toggles |
| P0-16 | Record Phase 0 decisions (Section 4) | Planning | P | Blocker for later phases |
| P0-17 | Docs match code | Engineering | P | NDK 28 in CI versus NDK 25 in docs; add live and notes endpoints to the API table |
| P0-18 | Agent scheduler v2 and VRAM measurement | AI Infrastructure | D | Threads per queue class, GPU semaphore, strict priority; measure large-v3 plus Ollama together |
| P0-19 | Server-side live-chunk retention and storage cleanup | Security | P D | Delete chunk audio after the final transcript or N hours; remove orphans |
| P0-20 | Golden-meeting evaluation set (first 10) | AI Quality | D | Includes target languages |
| P0-21 | Parity scorecard baseline | Planning | N | Section 9 |
| P0-22 | Port hardening fixes to iOS | Platform | D | Session refresh and retry, PKCE, background recording, offline sync |

**Exit criteria**
- A recording-to-transcript-to-notes flow works repeatedly; live release gates are green and the APK is archived and tagged.
- Schema, RLS, storage policies and worker deployment are reproducible.
- No lost or duplicated meetings under retry and recovery tests.
- The user can see where processing happens and whether the PC agent is online.
- Decisions recorded; docs and privacy copy match the code.
- A long transcription and a short interactive job run together without starving each other.

---

### Phase 1: Foundation, complete meeting intelligence (V1.0)

**Effort:** 4 to 6 weeks · **Cumulative parity:** 45% [O]

| ID | Feature | Type | Src | Status / action |
| --- | --- | --- | --- | --- |
| P1-01 | Native recording, pause and resume, background capture | Recording | O | Existing; verify across devices |
| P1-02 | Import existing audio | Recording | O | Existing; verify formats and size limits |
| P1-03 | Offline recording and reliable upload and sync | Reliability | O | Existing; harden |
| P1-04 | Live transcription (beta) | Recording | O | Existing; close gates in Phase 0; labelled beta |
| P1-05 | Whisper transcription and on-device path | Transcription | O | Benchmark quality and device limits |
| P1-06 | Shared GPU transcription path | AI Infrastructure | O | Verify availability and recovery |
| P1-07 | Multilingual and automatic language detection | Transcription | O P | Validate Hindi, English, Marathi, Hinglish; **document accuracy per language and model size** |
| P1-08 | Speaker diarization and attributed transcript | Transcription | O | Validate per mode |
| P1-09 | **Executive Summary** | Summaries | O | Existing pipeline; verify quality |
| P1-10 | Key discussion points | Summaries | O | Verify schema |
| P1-11 | Decisions (proposed versus confirmed) | Summaries | O | Existing/planned |
| P1-12 | Action items (owner and due date only when stated) | Summaries | O | Existing/planned |
| P1-13 | Open questions | Summaries | O | Existing schema |
| P1-14 | Risks and blockers | Summaries | O | Needs P1-31 |
| P1-15 | Next steps | Summaries | O | Needs P1-31 |
| P1-16 | Timestamp-linked notes and transcript references | Evidence | O | Planned |
| P1-17 | Full audio playback | Playback | O P | Media3; signed-URL streaming; local file for on-device meetings |
| P1-18 | Tap timestamp to seek audio | Playback | O P | From transcript lines and note points |
| P1-19 | Highlight active segment during playback | Playback | O | Planned |
| P1-20 | Search within the current transcript | Search | O P | Planned |
| P1-21 | Rename and delete meeting with all associated data | Management | O P | Server-side delete removes audio, chunks, embeddings and derived data |
| P1-22 | Basic sharing of notes | Collaboration | O | Permission-aware |
| P1-23 | Export transcript and notes | Export | O | Copy and share sheet |
| P1-24 | Markdown, PDF and structured JSON export | Export | O P | Planned |
| P1-25 | Local-only processing mode | Privacy | O | Validate; make scope explicit |
| P1-26 | Optional shared-GPU processing | Privacy | O | Explicit choice and disclosure; never switch silently |
| P1-27 | Optional cloud processing with consent | Privacy | O | Depends on the Phase 0 decision |
| P1-28 | Authentication, isolation, encryption, RLS | Security | O | Validate comprehensively |
| P1-29 | Basic retention and live-chunk cleanup | Security | O | Policy and implementation |
| P1-30 | Recording integrity checks and idempotent sync | Reliability | O | Planned |
| P1-31 | **Generalise the notes contract: core fields plus ordered sections** | AI Infrastructure | D | Keeps existing fields; enables P1-14, P1-15 and Phase 2 templates; extend the tolerant parser |
| P1-32 | "Speakers unavailable in this mode" message | UX | P | Instead of a silent plain transcript |
| P1-33 | State the language-picker limit | UX | P | On-device language is always auto-detected |
| P1-34 | Client job cancellation | Reliability | P | Server endpoint exists; client does not call it |
| P1-35 | Split `MainActivity.kt` into per-screen files | Engineering | P | Do alongside the UI work |

**Exit criteria**
- A user can record or import, see the transcript, read the Executive Summary, review structured notes, play audio, jump from transcript to audio, search, rename, share, export and delete.
- Deleting a meeting leaves nothing behind (verified by an automated test).
- Privacy modes are understandable and technically accurate.
- Summaries are evaluated on a representative set, including mixed-language meetings.
- Gaps on iOS and Web are documented.

**Product rule.** The Executive Summary belongs in this phase, not in template customisation. [O]

---

### Phase 2: Product completeness and workflow fit (V1.1)

**Effort:** 8 to 11 weeks · **Cumulative parity:** 60% [O]

| ID | Feature | Type | Src | Status / action |
| --- | --- | --- | --- | --- |
| P2-01 | Global meeting search | Search | O P | Postgres full-text first |
| P2-02 | Search by topic, participant, customer, project | Search | O | Planned |
| P2-03 | Date, speaker and meeting filters | Search | O | Planned |
| P2-04 | Playback speed and skip silence | Playback | O | Planned |
| P2-05 | Speaker navigation and waveform | Playback | O | Planned |
| P2-06 | Trim recording and audio highlights | Playback | O | Planned |
| P2-07 | Folders, tags, categories | Management | O | Planned |
| P2-08 | Audio export and shareable clips | Export | O | Planned |
| P2-09 | Editable transcript | Transcription | O P | Planned |
| P2-10 | Rename and correct speaker labels | Identity | O P | Find and replace across a transcript; needs an update function |
| P2-11 | Custom vocabulary and jargon | Transcription | O P | Passed to Whisper as a prompt |
| P2-12 | Language-specific model selection | AI Infrastructure | O | Planned |
| P2-13 | Alternative ASR model adapters | AI Infrastructure | O | Planned |
| P2-14 | Transcript translation | Transcription | O | Planned |
| P2-15 | Word-level timestamps and confidence evaluation | Transcription | O | Enables splitting segments at speaker changes |
| P2-16 | Noise reduction and audio-quality checks | Audio | O | Planned |
| P2-17 | Recording bookmarks and timestamped highlights | Recording | O P D | Time counted in recorded samples so pauses do not skew it |
| P2-18 | Human text notes during recording | Recording | O P D | Planned |
| P2-19 | Built-in summary templates | Templates | O P | 8 to 12 curated; General meeting is the default |
| P2-20 | Multiple summaries per recording, individually regenerable | Templates | O P | Never replaces an earlier summary |
| P2-21 | User-created templates | Templates | O P | Subject to the Phase 0 decision; private by default |
| P2-22 | Template auto-detection with override | Templates | O D | Short classifier prompt |
| P2-23 | 1:1, sales discovery (BANT), interview, project review | Templates | O P | Planned |
| P2-24 | Stand-up, lecture, SOAP, customer, leadership | Templates | O P | Planned |
| P2-25 | Human notes combined with AI notes | Templates | O D | Bookmarks and notes steer the prompt |
| P2-26 | Automatic transcription-to-summary pipeline | Automation | O P | Never silently switch local and shared GPU |
| P2-27 | Completion and failure notifications | Reliability | O | Cancellation moved to P1-34 |
| P2-28 | Follow-up email and message drafts | Workflow | O D | Never invent commitments |
| P2-29 | Tone and language selection for drafts | Workflow | O | Planned |
| P2-30 | Share-sheet handoff, no autonomous sending | Integration | O | Planned |
| P2-31 | Privacy centre and data-flow view | Security | O D | Planned |
| P2-32 | Consent kit and participant notification | Security | O D | Legal review |
| P2-33 | Independent retention for audio, transcript, embeddings | Security | O D | Planned |
| P2-34 | Export-all and delete-all | Security | O D | Cascade test against a real database; consider backups |
| P2-35 | Explicit local-only mode UX | Privacy | O | Planned |
| P2-36 | **Search foundation: chunk and index transcripts** | AI Infrastructure | D | Full-text now; embedding-ready; shared with Phase 3 |
| P2-37 | **My Actions list with local reminders** (pulled forward from P5-11, P5-12) | Workflow | D | Action items stored as rows; evidence timestamp; ICS export |
| P2-38 | Diarization default-on for shared-GPU jobs | Transcription | P | After measuring speaker accuracy on real meetings |
| P2-39 | Photos attached to a recording | Recording | P | Later |

**Exit criteria**
- A growing library can be organised, searched and replayed.
- Transcripts and speaker names can be corrected.
- Templates cover several professional scenarios without overwriting the original summary.
- Follow-up drafts are source-grounded and need approval to send.
- Privacy, retention, export and deletion controls are usable and tested.
- Open action items are visible in one place with reminders.

---

### Phase 3: Conversational and cross-meeting intelligence (V2)

**Effort:** 5 to 7 weeks · **Cumulative parity:** 75% [O]

Build per-meeting Q&A first, then cross-meeting. [P]

| ID | Feature | Type | Src | Status / action |
| --- | --- | --- | --- | --- |
| P3-01 | Ask questions about one meeting | Conversational AI | O P | First deliverable |
| P3-02 | Ask across all permitted meetings | Conversational AI | O P | After P3-15 and P3-16 are ready |
| P3-03 | Evidence-linked answers with transcript citations | Trust | O P D | Core differentiator |
| P3-04 | Click evidence to play source audio | Playback | O P | Depends on P1-17 |
| P3-05 | Abstain when evidence is insufficient | AI Quality | O P | Grounding rule |
| P3-06 | Save an answer as a note or report | Conversational AI | O P | Planned |
| P3-07 | Reports from selected meetings | Conversational AI | O | Planned |
| P3-08 | Semantic search by topic, person, customer, project | Search | O | Planned |
| P3-09 | Hybrid lexical and vector retrieval | AI Infrastructure | O D | Reciprocal rank fusion |
| P3-10 | Multilingual semantic retrieval | AI Infrastructure | O D | Multilingual embedding model; check licence |
| P3-11 | Real-time meeting Q&A | Conversational AI | O | Future; latency validation |
| P3-12 | Ask while recording | Conversational AI | O | Future |
| P3-13 | Detect unanswered questions | Meeting Intelligence | O | Planned |
| P3-14 | Detect contradictions across meetings | Meeting Intelligence | O | Planned |
| P3-15 | Retrieval permissions scoped to user and tenant | Security | O | Mandatory; automated cross-user tests |
| P3-16 | Evaluation harness: correctness and citation precision | AI Quality | O D | Fixed set of real meetings; gate for release |
| P3-17 | Prompt versioning and output validation | AI Infrastructure | O | Planned |
| P3-18 | Interactive job priority in the scheduler | AI Infrastructure | D | Depends on P0-18 |
| P3-19 | Optional opt-in cloud model for hard questions | Privacy | D | Subject to the Phase 0 decision; labelled |

**Exit criteria**
- Natural-language questions work over one meeting and over permitted history.
- Answers cite the exact meeting and transcript or audio evidence.
- Retrieval respects ownership, tenant and sharing boundaries.
- The system abstains rather than inventing answers.
- Evaluation tracks correctness, citation precision, retrieval recall and latency.

---

### Phase 4: Executive memory and business intelligence (V2.1)

**Effort:** 8 to 12 weeks · **Cumulative parity:** 80% [O]

Mostly differentiation rather than direct feature parity.

| ID | Feature | Type | Src | Status / action |
| --- | --- | --- | --- | --- |
| P4-01 | Personal Executive Memory | Memory | O | Planned |
| P4-02 | People Memory | Memory | O | Planned |
| P4-03 | Customer and Account Memory | Memory | O | Planned |
| P4-04 | Project Memory | Memory | O | Planned |
| P4-05 | Relationship Graph | Relationship Intelligence | O | Planned |
| P4-06 | Interaction Timeline | Relationship Intelligence | O | Planned |
| P4-07 | Decision Ledger with evidence and rationale | Decision Intelligence | O | Planned |
| P4-08 | Decision ownership and approval state | Decision Intelligence | O | Planned |
| P4-09 | Decision lifecycle: proposed, confirmed, implemented | Decision Intelligence | O | Planned |
| P4-10 | Decision revision and reversal history | Decision Intelligence | O | Planned |
| P4-11 | Decision contradiction detection | Decision Intelligence | O | Planned |
| P4-12 | Commitment Ledger | Commitment Intelligence | O | Builds on P2-37 |
| P4-13 | Commitment owner, recipient, due date | Commitment Intelligence | O | Human confirmation |
| P4-14 | Commitment status and carry-forward | Commitment Intelligence | O D | Suggestions only; never close silently |
| P4-15 | Commitment closure verification | Commitment Intelligence | O D | Evidence from later meetings |
| P4-16 | Pending decision dashboard | Executive Intelligence | O | Planned |
| P4-17 | Historical context retrieval | Memory | O | Planned |
| P4-18 | Daily and weekly briefings | Executive Intelligence | O | Planned |
| P4-19 | Customer and account briefing | Executive Intelligence | O | Planned |
| P4-20 | Meeting preparation assistant | Executive Intelligence | O | Planned |
| P4-21 | Strategic priority tracking | Business Intelligence | O | Planned |
| P4-22 | Promise-to-delivery tracking | Business Intelligence | O | Planned |
| P4-23 | Cross-meeting risk detection | Business Intelligence | O | Planned |
| P4-24 | Commitment escalation suggestions | Commitment Intelligence | O | Planned |
| P4-25 | Memory correction, export and deletion | Governance | O | Planned |
| P4-26 | **Opt-in persistent speaker voiceprints** | Identity | D | Per-person consent, confirm before applying, easy deletion; legal review first |

**Exit criteria**
- Every decision and commitment has provenance: source meeting, speaker and timestamp.
- Users can correct or reject AI-extracted records.
- A later meeting can amend or supersede a decision without destroying history.
- Users can prepare for a customer or project meeting from prior interactions and open commitments.
- Personal memory stays separate from explicitly shared project or organisation memory.

---

### Phase 5: Agents and workflow execution (V2.2)

**Effort:** 8 to 12 weeks · **Cumulative parity:** 90% [O]

Start with deterministic workflows. Add agent orchestration only after identity, permissions, decisions and commitments are dependable.

| ID | Feature | Type | Src | Status / action |
| --- | --- | --- | --- | --- |
| P5-01 to P5-10 | Meeting, Executive, Account, Project, Decision, Commitment, Follow-up, Briefing, Research, Workflow and Escalation Agents | Agent | O | Planned; bounded autonomy |
| P5-11 | My Actions dashboard | Workflow | O | Largely delivered in P2-37; extend to cross-meeting |
| P5-12 | Due-date reminders and push notifications | Workflow | O | Local reminders in P2-37; add push |
| P5-13 | Calendar integration | Integration | O | Planned |
| P5-14 | Email integration | Integration | O | Scoped permissions |
| P5-15 | Task manager and project tool integration | Integration | O | Planned |
| P5-16 | CRM integration and field mapping | Integration | O | Start with one CRM |
| P5-17 | Approved follow-up execution | Workflow | O | Explicit approval |
| P5-18 | Automatic carry-forward of open commitments | Workflow | O | User review |
| P5-19 | ICS export and reminders | Integration | O | ICS export begins in P2-37 |
| P5-20 | Webhooks and external API | Platform | O P | Start with share-to-email and a webhook; Notion and Drive by demand |
| P5-21 | MCP server and external AI access | Platform | O | Permission-scoped |
| P5-22 | Approval, audit and rollback for consequential actions | Governance | O | Mandatory |

**Exit criteria**
- Agents propose and prepare actions from grounded evidence.
- Sending messages or changing external systems needs an explicit approval policy.
- Every action has an audit record and a recoverable failure path.
- Users can inspect what an agent did, why, and with which evidence.

---

### Phases 6 to 10: gated future tracks

These do not block individual-product adoption. Each starts only after its go or no-go gate. Feature IDs from [O] are preserved.

| Phase | Scope | Parity [O] | Gate before starting |
| --- | --- | --- | --- |
| **6. Contextual and location intelligence (V2.3)** | P6-01 to P6-10: opt-in location tagging, approximate or exact precision, venue, map, start and end snapshots, location search, customer or project association, location-aware briefings, travel timeline, independent export and delete | 90% | Privacy design approved; exact GPS never on by default; location never used for sensitive inferences |
| **7. External hardware ecosystem (V3)** | P7-01 to P7-08: external recorder import, PLAUD file compatibility, generic Bluetooth recorder, external microphones, hardware SDK, pairing, secure sync, offline storage. **Candidate [D]:** Windows capture client for online meetings, extending the existing agent | 92% | Demonstrated user demand; imported audio follows the same retention and deletion rules |
| **8. Branded recorder (V4)** | P8-01 to P8-07: industrial design, record and bookmark buttons, microphone array, encrypted storage, battery status, mobile sync | 92% | User demand and viable unit economics; no weaker privacy model than mobile |
| **9. Wearables and enterprise intelligence (V5)** | P9-01 to P9-20: smart glasses and wearables, enterprise rooms, device fleet management, ambient memory (strict opt-in), shared workspaces and records, shared project and customer memory, team ledgers, org-wide search, analytics, SSO, audit and compliance, retention policy, data residency, model governance, CRM and collaboration connectors, API and MCP ecosystem | 100%\* | Proven tenant isolation and role-based access; personal, project and organisation memory kept separate |
| **10. Commercialisation and scale** | P10-01 to P10-13: Free, Pro, Professional and Enterprise plans; usage credits and quotas; optional cloud upgrade; local processing as a privacy and cost option; storage tiers; billing; hardware sales; enterprise licensing; API plans; individual-to-team expansion. Build according to the Phase 0 direction (A, B or C) | 100%\* | Known unit economics for local, shared-GPU and cloud processing; measurable per-user cost |

\* 100% means the roadmap covers the major capability dimensions benchmarked against Otter. It does not mean every Otter feature, integration, language, workflow, performance level or certification is matched. [O]

---

## 7. Technical designs (condensed)

Designs from [D], adjusted to this plan's ordering. All migrations are additive, numbered and idempotent.

### 7.1 Agent scheduler v2 and PC status (P0-07, P0-18)

- Separate worker threads for **GPU transcription**, **LLM** (notes, Q&A, drafts) and **live chunks**, with a GPU semaphore so Whisper and Ollama do not exhaust VRAM together.
- Strict priority: live chunks, then interactive LLM jobs, then batch. Preemption is not attempted.
- **Measure VRAM** with large-v3 plus the notes model loaded; if they do not fit, unload the notes model between jobs.
- `agent_status(worker_id, last_heartbeat, capabilities, queue_depth)` written every 30 s; the app shows a banner when the heartbeat is stale for more than 90 s.

### 7.2 Live-chunk retention (P0-19)

- After a session closes and the final transcript exists, the agent deletes `live/<user>/<session>/…` objects.
- A periodic job removes orphans older than N hours.
- Test: after a live session, no chunk objects remain within the configured window.

### 7.3 Notes contract: core plus sections (P1-31)

```json
{
  "title": "…", "executive_summary": "…", "participants": ["speaker_1"],
  "sections": [
    {"key": "key_points",  "heading": "Key points",  "items": [{"text": "…", "start_seconds": 12.5}]},
    {"key": "decisions",   "heading": "Decisions",   "items": [{"text": "…", "rationale": null, "state": "proposed"}]},
    {"key": "actions",     "heading": "Action items","items": [{"text": "…", "owner": null, "due_date": null, "status": "open"}]},
    {"key": "risks",       "heading": "Risks",       "items": []}
  ]
}
```

Existing top-level fields stay readable for backward compatibility. The tolerant parser (agent 1.3.1) is extended to sections. Each template defines its prompt and expected sections; notes jobs gain `template_id`, and a meeting may hold several notes.

### 7.4 Search and Ask (P2-36, Phase 3)

```sql
create extension if not exists vector;

create table meeting_chunks (
  id uuid primary key default gen_random_uuid(),
  meeting_id uuid not null,
  owner_id uuid not null default auth.uid(),
  chunk_index int not null,
  start_seconds numeric not null, end_seconds numeric not null,
  speaker_ids text[] not null default '{}',
  text text not null,
  tsv tsvector generated always as (to_tsvector('simple', text)) stored,
  embedding vector(1024),            -- dimension follows the chosen model
  embedding_model text,              -- re-index lazily when it changes
  unique (meeting_id, chunk_index)
);
create index on meeting_chunks using gin (tsv);
create index on meeting_chunks using hnsw (embedding vector_cosine_ops);

create table qa_jobs (               -- same lease and claim pattern as the notes queue
  id uuid primary key default gen_random_uuid(),
  owner_id uuid not null default auth.uid(),
  question text not null,
  scope jsonb not null default '{}', -- {meeting_id?, from?, to?}
  status text not null default 'queued',
  answer text,
  citations jsonb not null default '[]'  -- [{chunk_id, meeting_id, start_seconds}]
);
```

- Phase 2 indexes with full-text search only (embeddings left null); Phase 3 fills them in.
- Answering uses retrieved excerpts only; citations are validated and anything unsupported is dropped.
- RLS on both tables with real-Postgres tests that one user can never retrieve another's rows.

### 7.5 Action items (P2-37, later P4-12 to P4-15)

```sql
create table action_items (
  id uuid primary key default gen_random_uuid(),
  owner_id uuid not null default auth.uid(),
  meeting_id uuid not null,
  text text not null, assignee text, due_date date,
  status text not null default 'open' check (status in ('open','done','dropped')),
  evidence_start_seconds numeric,
  carried_from uuid references action_items(id),
  suggested_status text, suggestion_evidence jsonb,   -- set by a follow-up check; user confirms
  created_at timestamptz not null default now(), completed_at timestamptz
);
```

Regenerating notes must never duplicate or resurrect a dropped item. Suggestions are shown with the supporting excerpt and need one tap to accept.

### 7.6 Decision and commitment ledgers (Phase 4) [N]

- `decisions(id, owner_id, meeting_id, text, rationale, state, decided_by, superseded_by, evidence)` with state `proposed | confirmed | implemented | reversed`; a new meeting can supersede an old decision, never edit it.
- `commitments(id, owner_id, promiser, recipient, text, due_date, status, closure_evidence)`; closure is *proposed* from later meetings and confirmed by the user.
- Every row carries `meeting_id`, `speaker_id` and `start_seconds`. Users can reject or correct any extracted record.
- Detailed design happens at the start of Phase 4, once Phases 2 and 3 show how users actually correct AI output.

### 7.7 Bookmarks and templates (P2-17, P2-19 to P2-22)

- `meeting_marks(meeting_id, owner_id, t_seconds, kind, label, text)`; marks reach the notes job as high-priority emphasis. Needs a change wherever notes jobs are created (API repo).
- `notes_templates(id, owner_id nullable, name, description, prompt, sections jsonb, is_builtin)`.

---

## 8. Cross-phase engineering requirements

Delivered incrementally, not at the end. Merges [O]'s table with [D] and [P] workstreams.

| Capability | What must be in place |
| --- | --- |
| Model-independent architecture | Swappable ASR and LLM providers; per-template model choice |
| Local and cloud routing | Policy-driven by user choice, device capability, latency, cost; **never silent** switching |
| GPU scheduler | VRAM awareness, concurrency limits, live-job priority, worker health (P0-18) |
| Worker reliability | Heartbeat, leases, retries, idempotency, cancellation; result delivery retries on network errors (done in agent 1.3.1) |
| Offline-first sync | Durable local queue, resumable uploads, duplicate prevention |
| Retrieval | Full-text, vector and hybrid, multilingual |
| AI quality | Golden-meeting set, prompt versioning, structured validation, regression tests |
| Evidence provenance | Answers, decisions and commitments link to meeting, speaker, timestamp |
| Security | RLS and isolation tests against a real Postgres, least privilege, service-role-only functions, secrets in the agent's private config |
| Privacy | Consent, transparent modes, retention, export, deletion |
| Observability | Job ids, latency, failure codes, queue depth; structured error codes shown in the app |
| Cost controls | Per-user metering and quotas (needed for direction B or C) |
| Mobile quality | Battery, thermal, storage, background service, **real-device testing** |
| Platform consistency | Shared backend contracts; Android, Web, iOS parity tracking |
| Tests and CI | Add backend-client and ViewModel tests (current Android tests cover core logic); instrumented smoke test; lint and unit tests required |
| Documentation | Update `architecture.md` in the same pull request as any API or data-flow change |

**Definition of done for any feature:** launcher switch and app toggle, tests at the right layers, a CHANGES entry, a README or architecture update, and an accurate privacy note if data moves.

---

## 9. Parity scoring

### Method [O]

A feature counts toward parity only when it is **implemented, integrated, validated and usable** on the promised platform. Score each capability: `0` not available · `0.25` prototype or partial · `0.5` implemented with important gaps · `0.75` production-ready for limited scope or platform · `1.0` production-ready and validated. Weight by user importance and keep **parity coverage** separate from **quality score**.

### Starter scorecard [N]

These weights and scores are my proposal, to be replaced by the owner's weights in P0-21.

| Capability area | Weight | Score today | Basis | Raised by |
| --- | ---: | ---: | --- | --- |
| Capture | 15 | 0.50 | Android only, device testing still limited | Phase 0, 1 |
| Transcription | 15 | 0.50 | Strong GPU path; weak on-device model; speakers opt-in; no editing | Phase 1, 2 |
| Summaries | 15 | 0.50 | One fixed schema, works | Phase 1, 2 |
| Search | 10 | 0 | None | Phase 1, 2, 3 |
| AI chat | 15 | 0 | None | Phase 3 |
| Briefings | 5 | 0 | None | Phase 4 |
| Live assistance | 5 | 0.25 | Live transcript beta only | Phase 3 |
| Integrations | 10 | 0 | None | Phase 5 |
| Enterprise governance | 10 | 0.10 | RLS and isolation; no SSO, teams or certifications | Phase 9 |

Weighted coverage today under these weights is **about 25%**, compared with 15% in [O]. The difference shows how sensitive these headline numbers are to weighting; treat all percentages in this document as directional until the scorecard is agreed.

---

## 10. Risk register

| Risk | Likelihood | Impact | Mitigation |
| --- | --- | --- | --- |
| Hosted versus self-hosted undecided [P] | High | High | Phase 0 decision before scale features |
| Local LLM too weak for Q&A or template output [P][D] | Medium | High | Evaluation harness first; per-template validation and bounded retries; larger model per template; optional opt-in cloud model |
| GPU contention between Whisper and Ollama [D] | Medium | High | Scheduler v2 and VRAM measurement in Phase 0 |
| PC agent offline makes the product feel broken [D] | High | Medium | Status banner; queue-and-wait messaging; hosted worker under direction B or C |
| Live feature leaks or leaves audio behind [P] | Medium | High | Retention job (P0-19); privacy copy; keep labelled beta |
| Live-capture bugs on some devices [D] | Medium | Medium | Automatic fallback to the plain recorder on startup failure; device matrix |
| Cross-owner data leak in search or Q&A [P] | Low | Critical | RLS on chunks and embeddings; automated cross-user tests |
| On-device quality in some languages [P] | Medium | Medium | Benchmark; recommend shared GPU where needed |
| Voiceprint legal exposure [D] | Medium | High | Opt-in per person, deletion, legal review before P4-26 |
| API repo and iOS unreviewed [P][D] | High | Medium | Review before Phases 2 and 3; document status |
| Percentages mistaken for product quality [O] | Medium | Medium | Scorecard; keep coverage and quality separate |
| Scope creep into sales suite, hardware, enterprise [D] | Medium | Medium | Gated tracks (Phases 6 to 10) |
| Single-developer bottleneck [D] | High | Medium | Flag-gated, independent features; finish each phase before the next |

---

## 11. Sequencing and first sprint

### Dependencies

```
Phase 0 ──► Phase 1 ──► Phase 2 ──► Phase 3 ──► Phase 4 ──► Phase 5 ──► (6..10 gated)
  scheduler, retention,   playback, notes      search          indexing, eval,    My Actions,    deterministic
  decisions, eval set     contract (P1-31)     foundation      citations,         templates      workflows first
                                               (P2-36)         playback (P1-17)   → ledgers
```

### Release train

| Release | Phases | Headline |
| --- | --- | --- |
| V1.0 | 0 and 1 | Complete everyday meeting assistant |
| V1.1 | 2 | Searchable, editable, templated, with My Actions |
| V2 | 3 | Ask your meetings, with evidence |
| V2.1 to V2.2 | 4 and 5 | Executive memory, approved workflows |

### First two weeks (Phase 0)

1. Record the Section 4 decisions; confirm live beta status.
2. Merge the hardening work once CI is green; set the production API URL.
3. Test live transcription on three phones and log defects.
4. Scheduler v2 skeleton with the GPU semaphore; **measure VRAM**.
5. `agent_status` heartbeat and the in-app banner.
6. Live-chunk retention job and an end-to-end live test.
7. Start the golden evaluation set (10 meetings) and the parity scorecard.
8. Fix docs: NDK 28, live and notes endpoints, privacy copy for live mode.

**Exit:** the agent runs a long transcription and a short interactive job without starving either; the app shows whether the PC is online; no orphaned live audio remains after a session.

---

## 12. Open items to confirm

- [ ] Contents of `whisper-platform-api`: notes, template, delete and cancel endpoints, and how notes jobs are created.
- [ ] Target user and hosting direction (Section 4).
- [ ] Target GPU and its VRAM.
- [ ] Languages and models in scope for the quality benchmark.
- [ ] iOS and Web status against the Android fixes.
- [ ] Whether a user-created-template feature is wanted.
- [ ] Whether an opt-in cloud model is acceptable for hard questions.
- [ ] Owner's weights for the parity scorecard.
- [ ] Legal review of consent wording and any voiceprint plan.

---

## Appendix: What came from where

| Document | Main contributions kept | Changed or superseded |
| --- | --- | --- |
| **[O] Otter roadmap v2.0** | Phase structure, feature IDs, parity percentages, exit criteria, cross-phase table, scoring method, match-versus-win strategy | Action items pulled forward; notes contract and decisions added to Phase 0 and 1; "Otter relevance" column omitted |
| **[P] Plaud plan** | Phase 0 decisions, docs hygiene, privacy copy for live mode, template and Ask design points, auto-pipeline, language benchmarking, direction options A, B, C, risks | "Where we are" corrected to current code; live transcription no longer treated as unbuilt; Phase 5 and 6 items redistributed |
| **[D] Dev plan** | Scheduler, agent status, retention, evaluation set, SQL designs, consent kit, voiceprint caution, action items | Ask moved after playback, search and templates; privacy and speaker work spread across phases |