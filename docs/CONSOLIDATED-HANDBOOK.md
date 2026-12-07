# Meeting Intelligence — Consolidated Project Handbook

**What this is:** one organised view of everything in the `SaurabhT2/meeting-intelligence` documentation hub — all four folders (`docs/`, `trackers/`, `source-workbook-snapshot/`, `tools/`) plus the root README — read in full and merged.

**Source state:** repository `main` at commit `fb46828` ("Retire superseded live tracker security-compliance-register.md"). Content baseline: **5 December 2026**. Compiled 6 December 2026. CI results and repository HEADs were re-checked live against GitHub on 6 December 2026 (see [code repository review](reviews/code-repositories-review-2026-12-06.md)).

> **How to read it.** Parts A–I are the project content, regrouped by topic instead of by file. Part J is the audit of the repository itself (broken links, duplicates, inconsistencies) with a proposed cleanup. The appendix maps every source file to the section that absorbed it.

---

## Contents

- **A.** Executive summary
- **B.** Product and architecture
- **C.** Approved decisions and constraints
- **D.** Roadmap (Phases 0–10)
- **E.** Feature status and verification
- **F.** Open work: the 60 features not yet Implemented
- **G.** Testing and quality
- **H.** Privacy and security
- **I.** API surface
- **J.** CI and release evidence, with history
- **K.** Governance rules
- **L.** Repository audit and proposed restructure
- **Appendix.** Where every source file went

---

## A. Executive summary

**The product.** *Meeting Intelligence* (user-facing name **Meeting Workspace**) captures or imports meetings, turns audio into searchable transcripts, produces structured notes, and builds retrievable memory of decisions, commitments and follow-ups. It is local-first and privacy-led, with Android, iOS and Web clients, a shared API, and an owner-controlled Windows GPU agent.

**The headline numbers (5 Dec 2026)**

| Measure | Value |
|---|---|
| Roadmap features (Phases 0–6) | **173** |
| Implemented / Partial / Pending / Deferred / Not implemented | **113** / 48 / 9 / 2 / 1 |
| Verified / Partially verified / Not verified | **11** / 62 / 100 |
| Test scenarios (distinct IDs) | **590** |
| Automated / Being automated / Not automated | **30** / 148 / 412 |
| Scenarios with a mapped test file | 178 (22 of them need path remapping) |
| Repositories | 6 (5 implementation + this hub), all `main` only |

**What the numbers say.** Roughly two thirds of the roadmap has code. The gap is *evidence*: only 11 of 173 features meet the repo's own definition of Verified, and 100 have no passing acceptance evidence on record. Implemented does not mean accepted, and the repo is explicit about that.

**Latest CI on `main` (re-checked 6 Dec):** all five code repositories are green. Android's 5 Dec failure (emulator auth-callback tests) was fixed by PR #24; run 47656940586 on `5428131` passed both `build` and the self-hosted `emulator-acceptance` job.

**What blocks a release** (full list in section E.4):
1. No approved production API endpoint, and no signed client smoke tests.
2. No end-to-end live-transcription run with consent-cleared audio on a live GPU worker.
3. Local Agent 2.0 / API broker is on `main` but **not deployed**: it needs the dedicated token, feature flags and an API deployment.
4. No GPU/VRAM measurements on the target workstation.
5. Multilingual ASR and diarisation have no real-audio benchmarks.
6. Live-chunk retention cleanup stays **disabled** until acceptance passes.
7. Security: one Auth hardening setting is still disabled and provider-level encryption is unverified.
8. CI success is not multi-user browser or physical-device acceptance.

**Repository health (Part L).** The 5 Dec restructure moved most trackers into `trackers/archive/` but left the README, the validator and several cross-links pointing at the old locations. 16 links are broken and the validation script crashes.

---

## B. Product and architecture

### B.1 Product characteristics

- **Multiple processing paths:** Android on-device transcription; explicitly chosen **Shared GPU** transcription via the API and a Windows Local Agent; optional modes stay consent- and feature-flag-controlled.
- **Shared workspace:** Android, iOS and Web use one identity and backend for owner-scoped meetings, transcripts and notes.
- **API-owned orchestration:** the API owns authentication, job creation, queue selection, leases, retries, cancellation, signed URLs and persistence.
- **Thin local inference:** the Local Agent only runs Faster-Whisper (and optional pyannote diarisation) on the Windows host.
- **Separate assistant runtime:** notes, Q&A and embeddings run in an API-owned worker against local Ollama. This is *not* the Local Agent.
- **Progressive intelligence:** transcription → notes → cross-meeting retrieval → memory → decision/commitment intelligence → agents and integrations → consent-based location context.

### B.2 Component map

```
Android / iOS / Web ──► Meeting Intelligence API ◄──► Supabase (Postgres + Auth + private Storage)
                               │
                               ├─► authenticated broker ──► Windows Local Agent (Faster-Whisper / pyannote)
                               └─► API-owned worker ──────► Ollama (notes, assistant Q&A, embeddings)
```

### B.3 Repositories and platform support

| Component | Repository | Role | Head (5 Dec) |
|---|---|---|---|
| Android | [meeting-intelligence-android](https://github.com/SaurabhT2/meeting-intelligence-android) | Capture, on-device transcription, Shared GPU flow, workspace, playback | `5428131` (6 Dec; was `bf4934f`) |
| iOS (17+) | [meeting-intelligence-ios](https://github.com/SaurabhT2/meeting-intelligence-ios) | Recording, upload, shared workspace, transcript and notes | `5e16fa5` |
| Web | [meeting-intelligence-web](https://github.com/SaurabhT2/meeting-intelligence-web) | Browser workspace, cross-meeting intelligence UI | `c6bc39e` |
| Backend API | [meeting-intelligence-api](https://github.com/SaurabhT2/meeting-intelligence-api) | Shared authenticated API, queue control plane, assistant worker | `2c0f1a3` |
| Windows Local Agent | [meeting-intelligence-local-agent](https://github.com/SaurabhT2/meeting-intelligence-local-agent) | Owner-controlled GPU inference; **no Supabase credentials** | `e3a91a5` (v2.0.0) |
| Central hub | [meeting-intelligence](https://github.com/SaurabhT2/meeting-intelligence) | Governance and documentation only; not a runtime service | n/a |

The Local Agent is a runtime dependency, not a fourth end-user client. A GitHub Actions runner installed on the same host is separate test infrastructure registered to the Android repo.

### B.4 Responsibility boundary

| Owner | Responsibilities |
|---|---|
| **API + Supabase** | Authentication, job creation, queue eligibility and claim, lease validation, retries, cancellation, state transitions, signed URLs, transcript persistence, notifications, audit, worker status |
| **Local Agent** | Download audio through an expiring URL, load local models, transcribe, optional local diarisation, return results, lease heartbeats |
| **Local Agent must not** | Hold Supabase service-role credentials, query tables or RPCs directly, choose retry state, persist transcript rows, or orchestrate notes/assistant work |

### B.5 Processing flow

1. User records or imports audio in a client.
2. Depending on the chosen mode, audio stays local or is explicitly uploaded to private storage.
3. The API creates a durable, owner-scoped job.
4. The API broker claims eligible work and issues a short-lived audio URL; the Local Agent downloads it, runs inference and returns results for the API to persist.
5. Clients poll authenticated job status and render the transcript and notes.
6. Later intelligence features work only on permitted data and keep owner boundaries and evidence provenance.
7. Anything with external or consequential effect requires explicit approval.

### B.6 Scheduler priority

One GPU semaphore serialises model work, in strict priority order: **live chunks → interactive meeting Q&A → meeting notes → batch transcription**. There is no preemption.

### B.7 Platform coverage by capability

`✅` means at least one child feature is explicitly mapped to that repository. `—` is a *mapping gap*, not proof the platform is unsupported. A ✅ does not mean the child features are complete.

| Capability | Android | iOS | Web | API | Local Agent |
|---|:-:|:-:|:-:|:-:|:-:|
| Platform foundation, integration & engineering | ✅ | ✅ | ✅ | ✅ | — |
| Product governance & parity | — | — | — | — | — |
| Meeting capture, live sessions & recovery | ✅ | ✅ | ✅ | ✅ | ✅ |
| Transcription & speaker intelligence | ✅ | ✅ | ✅ | ✅ | ✅ |
| Playback & transcript workspace | ✅ | ✅ | ✅ | ✅ | — |
| Meeting notes & summaries | ✅ | ✅ | ✅ | ✅ | ✅ |
| Meeting library, sharing & export | ✅ | ✅ | ✅ | ✅ | — |
| Runtime operations & job orchestration | ✅ | ✅ | ✅ | ✅ | ✅ |
| Privacy, security & platform controls | ✅ | ✅ | ✅ | ✅ | — |
| Privacy, security & processing controls | ✅ | ✅ | ✅ | ✅ | ✅ |
| Quality, evaluation & acceptance | — | — | — | ✅ | ✅ |
| AI assistant, retrieval & evaluation | ✅ | ✅ | ✅ | ✅ | ✅ |
| Personal, people & relationship memory | ✅ | ✅ | ✅ | ✅ | — |
| Decision, commitment & action intelligence | ✅ | ✅ | ✅ | ✅ | — |
| Agentic workflows & integrations | ✅ | ✅ | ✅ | ✅ | — |
| Location & contextual intelligence | ✅ | ✅ | ✅ | ✅ | — |

---

## C. Approved decisions and constraints

All 11 decisions were approved by the product owner on **30 November 2026**. Approval sets direction; it does not waive any acceptance gate.

| # | Decision | Approved direction | Guardrail |
|---:|---|---|---|
| 1 | Target user | Self-hosted / small-team first; keep architecture portable for hosting later | No paid hosted inference or provider lock-in during foundation closure |
| 2 | Live transcription | Ship only as a **labelled beta**, after capture-to-final-transcript acceptance | Not "release-ready" before device, retention and E2E gates pass |
| 3 | Templates | Curated built-ins first; user-created templates after foundations stabilise | Defer custom-template complexity |
| 4 | Cloud model / hard Q&A | **Disabled by default**; explicit opt-in with clear disclosure; no silent fallback | No external transcript processing without opt-in |
| 5 | Benchmark languages | English, Hindi, Marathi, Hinglish | Add languages only by deliberate scope decision |
| 6 | iOS parity | Required for every technically applicable Phase 0 capability; document Android-only gaps | No silent cross-platform gaps |
| 7 | API hosting | Existing Supabase test project; local/non-Vercel API for Phase 0; production host chosen later | Vercel integration, deployments and previews stay disabled |
| 8 | Consent / biometrics | Explicit recording consent in every capture mode; no voiceprints before legal review | No voiceprint implementation before legal review |
| 9 | Crash telemetry | Local-only markers and sanitised diagnostics; no third-party crash SDK | Zero cost; no meeting content leaves |
| 10 | Live chunk retention | Needs durable final-transcript marker, closed session and terminal chunks; then keep 24 h. Orphans: 24 h | Cleanup disabled until marker and acceptance pass |
| 11 | Parity scorecard | Provisional weights, treated as a capability baseline, not a quality score | See E.5 for the approved scorecard |

**Standing operational constraints**
- No Vercel deployments or previews. No production API endpoint is approved.
- No paid infrastructure or provider activation without separate approval.
- Cloud inference stays off by default. Live-audio deletion stays off until the retention gate passes.
- Do not call the product release-ready until the mandatory completion rule is met.

---

## D. Roadmap (Phases 0–10)

Source: Combined Product Plan v3.0 (28 Nov 2026), which merged three earlier plans: the Otter parity roadmap **[O]**, the Plaud parity plan **[P]**, and an engineering development plan **[D]**.

**Strategy.** Match core capture, transcription, summaries, search and AI chat; differentiate on **local-first privacy, evidence-linked answers, durable decision/commitment memory, and approval-gated automation**. Treat hardware and wearables as later, gated tracks.

### D.1 Phases

| Phase | Theme | Features | Effort (plan) | Release |
|---|---|---:|---|---|
| **0** | Decisions, hygiene and foundation closure | 22 | 3–4 wks | Internal baseline |
| **1** | Complete meeting intelligence: capture, transcripts, summaries, playback, export, privacy | 35 | 4–6 wks | V1.0 |
| **2** | Product completeness: search, editing, templates, My Actions, privacy centre | 39 | 8–11 wks | V1.1 |
| **3** | Conversational and cross-meeting intelligence: Ask, citations, semantic search | 19 | 5–7 wks | V2 |
| **4** | Executive memory: people/customer/project memory, Decision and Commitment ledgers, briefings | 26 | 8–12 wks | V2.1 |
| **5** | Agents and workflows: specialist agents, integrations, approvals, audit | 22 | 8–12 wks | V2.2 |
| **6** | Contextual and location intelligence (consent-based) | 10 | n/a | V2.3 |
| 7 | External hardware ecosystem; Windows capture client candidate | gated | n/a | V3 |
| 8 | Branded recorder | gated | n/a | V4 |
| 9 | Wearables and enterprise intelligence | gated | n/a | V5 |
| 10 | Commercialisation and scale | gated | n/a | n/a |

Phases 7–10 start only after a go/no-go gate (demonstrated demand, unit economics, proven tenant isolation). Phase 0–6 totals add up to the **173** features tracked today.

### D.2 Guiding principles

1. Close what exists before adding surface area.
2. Ship cheap, visible basics before expensive AI.
3. Local-first, honest privacy: anything leaving the device is opt-in and documented.
4. One notes pipeline, many templates.
5. Every AI answer is checkable (meeting, speaker, timestamp).
6. Enhancements never block the core result.
7. Additive, numbered, idempotent migrations with real-Postgres RLS tests.
8. Feature-flagged rollout.
9. A feature counts only when implemented, integrated, validated and usable.
10. Every phase ends with tests and updated docs.

### D.3 Key ordering decisions (where the source plans disagreed)

| Topic | Decision | Why |
|---|---|---|
| Live transcription | Ship as labelled beta; no further work until Phase 3 | Already built; most value is post-recording |
| Templates vs Ask | Basics → templates → Ask | Ask needs playback (citations), shared indexing and an evaluation harness |
| Action items | Rows, My Actions and reminders in Phase 2; verified Commitment Ledger in Phase 4 | Cheap, visible, data already exists |
| Speaker identity | Rename in Phase 2; diarisation default-on after accuracy is measured; voiceprints in Phase 4 after legal review | Voiceprints are biometric data |
| Privacy | Docs in P0, deletion and retention in P1, privacy centre and export/delete-all in P2 | Deletion is a Phase 1 exit requirement |
| Notes schema | Generalise in Phase 1 (core fields plus ordered sections) | One change serves risks, next steps and templates |

### D.4 Phase exit criteria (condensed)

- **Phase 0:** a record → transcript → notes flow works repeatedly; schema, RLS and worker deployment are reproducible; no lost or duplicated meetings; the user can see where processing happens and whether the PC agent is online; decisions recorded; docs and privacy copy match the code.
- **Phase 1:** record or import, read the transcript and Executive Summary, play audio, jump transcript→audio, search, rename, share, export and delete. Deleting a meeting leaves nothing behind (automated test).
- **Phase 2:** a growing library can be organised, searched and replayed; transcripts and speaker names correctable; templates don't overwrite the original summary; follow-up drafts need approval; privacy controls usable and tested.
- **Phase 3:** questions over one meeting and over permitted history; answers cite exact evidence; retrieval respects ownership; the system abstains rather than inventing; evaluation tracks correctness, citation precision, recall and latency.
- **Phase 4:** every decision and commitment has provenance; users can correct or reject AI-extracted records; later meetings can supersede a decision without destroying history; personal and shared memory stay separate.
- **Phase 5:** agents propose from grounded evidence; external actions need explicit approval; every action is audited with a recoverable failure path.

### D.5 Technical designs (condensed)

- **Scheduler v2 and PC status:** separate threads for GPU transcription, LLM work and live chunks; GPU semaphore; heartbeat every 30 s; banner when stale beyond 90 s; measure VRAM with large-v3 plus the notes model.
- **Live-chunk retention:** delete chunk audio after the session closes and the final transcript exists; sweep orphans after N hours.
- **Notes contract:** core fields (title, executive summary, participants) plus ordered `sections` with items carrying evidence timestamps; older fields stay readable.
- **Search and Ask:** `meeting_chunks` with full-text and vector columns (hybrid retrieval, reciprocal rank fusion), a `qa_jobs` queue with citations, RLS on everything.
- **Action items, decisions, commitments:** owner-scoped tables with evidence timestamps; AI suggestions need one-tap human confirmation and never close items silently; a later meeting supersedes a decision, never edits it.
- **Bookmarks and templates:** `meeting_marks` steer the notes prompt; `notes_templates` hold built-in and user templates.

### D.6 Risk register

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| Hosted vs self-hosted undecided | High | High | Resolved by decision 1 (self-hosted first) |
| Local LLM too weak for Q&A or templates | Medium | High | Evaluation harness first; per-template validation; optional opt-in cloud model |
| GPU contention (Whisper + Ollama) | Medium | High | Scheduler v2 and VRAM measurement |
| PC agent offline makes the product feel broken | High | Medium | Status banner; queue-and-wait messaging |
| Live feature leaves audio behind | Medium | High | Retention job; honest privacy copy; keep beta |
| Cross-owner leak in search or Q&A | Low | Critical | RLS on chunks and embeddings; automated cross-user tests |
| Voiceprint legal exposure | Medium | High | Opt-in per person; legal review before P4-26 |
| Percentages mistaken for quality | Medium | Medium | Scorecard; keep coverage and quality separate |
| Scope creep (sales suite, hardware, enterprise) | Medium | Medium | Gated Phases 6–10 |
| Single-developer bottleneck | High | Medium | Flag-gated, independent features |

### D.7 Open items listed in the plan (section 12), and where they stand

The plan's checklist is still unticked in the source file, but most items have since been settled elsewhere in the repo:

| Plan open item | Status now |
|---|---|
| Target user and hosting direction | Resolved: decision 1 (self-hosted / small-team first) |
| User-created templates wanted? | Resolved: decision 3 (built-ins first, custom later) |
| Opt-in cloud model acceptable? | Resolved: decision 4 (off by default, explicit opt-in) |
| Languages for the quality benchmark | Resolved: decision 5 (English, Hindi, Marathi, Hinglish) |
| iOS and Web status vs Android fixes | Resolved: decision 6 and the 5 Dec repository audit |
| Owner's parity-scorecard weights | Resolved: scorecard approved 2 Dec 2026 (see E.5) |
| Target GPU and its VRAM | **Open:** measurement still required (gate 4 in E.4) |
| Legal review of consent wording and voiceprint plan | **Open:** voiceprints (P4-26) remain Not implemented pending review |

---

## E. Feature status and verification

### E.1 Two separate questions

The repo deliberately tracks **code status** and **verification** as independent fields:

| Field | Values | Meaning |
|---|---|---|
| **Code status** | Implemented · Partial · Pending · Deferred · Not implemented | What exists in the code. Never upgraded just because CI passes. |
| **Verification** | Verified · Partially verified · Not verified | Verified = acceptance explicitly recorded as Accepted/Implemented with no "tests not run" caveat. Partially = CI/unit/component evidence exists but integrated, real-device, real-audio, live-worker or owner acceptance is open. Not verified = no passing evidence recorded. |

The verification column is derived conservatively from existing evidence. Missing evidence therefore reads as "Not verified", which is not the same as "failed".

### E.2 Status by phase

| Phase | Features | Implemented | Partial | Pending | Deferred | Not impl. | Verified | Partially verified | Not verified |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Phase 0 | 22 | 9 | 13 | 0 | 0 | 0 | 4 | 14 | 4 |
| Phase 1 | 35 | 25 | 10 | 0 | 0 | 0 | 0 | 7 | 28 |
| Phase 2 | 39 | 26 | 6 | 7 | 0 | 0 | 0 | 17 | 22 |
| Phase 3 | 19 | 8 | 7 | 2 | 2 | 0 | 1 | 7 | 11 |
| Phase 4 | 26 | 25 | 0 | 0 | 0 | 1 | 6 | 0 | 20 |
| Phase 5 | 22 | 13 | 9 | 0 | 0 | 0 | 0 | 7 | 15 |
| Phase 6 | 10 | 7 | 3 | 0 | 0 | 0 | 0 | 10 | 0 |
| **Total** | **173** | **113** | **48** | **9** | **2** | **1** | **11** | **62** | **100** |

**Reading it:** Phase 4 is almost fully coded (25/26) but has only 6 verified features; Phase 1 has 25 of 35 implemented and **none** verified; Phase 6 has no "not verified" rows but nothing fully verified either, since every row still has open device or browser acceptance.

### E.3 Status by capability

The 173 features are grouped into 16 capabilities (a taxonomy added on 5 Dec to give a top-down view).

| Capability | Features | Implemented | Partial | Pending / Deferred / Not impl. | Verified | Partially verified | Not verified |
|---|---:|---:|---:|---:|---:|---:|---:|
| Platform foundation, integration & engineering | 7 | 4 | 3 | 0 | 0 | 6 | 1 |
| Product governance & parity | 2 | 2 | 0 | 0 | 1 | 0 | 1 |
| Meeting capture, live sessions & recovery | 11 | 4 | 6 | 1 | 0 | 6 | 5 |
| Transcription & speaker intelligence | 13 | 6 | 4 | 3 | 0 | 3 | 10 |
| Playback & transcript workspace | 12 | 10 | 2 | 0 | 0 | 8 | 4 |
| Meeting notes & summaries | 18 | 17 | 1 | 0 | 0 | 3 | 15 |
| Meeting library, sharing & export | 11 | 10 | 1 | 0 | 0 | 4 | 7 |
| Runtime operations & job orchestration | 6 | 1 | 5 | 0 | 0 | 4 | 2 |
| Privacy, security & platform controls | 4 | 3 | 1 | 0 | 3 | 1 | 0 |
| Privacy, security & processing controls | 10 | 2 | 5 | 3 | 0 | 3 | 7 |
| Quality, evaluation & acceptance | 1 | 0 | 1 | 0 | 0 | 0 | 1 |
| AI assistant, retrieval & evaluation | 19 | 8 | 7 | 4 | 1 | 7 | 11 |
| Personal, people & relationship memory | 10 | 10 | 0 | 0 | 0 | 0 | 10 |
| Decision, commitment & action intelligence | 17 | 16 | 0 | 1 | 6 | 0 | 11 |
| Agentic workflows & integrations | 22 | 13 | 9 | 0 | 0 | 7 | 15 |
| Location & contextual intelligence | 10 | 7 | 3 | 0 | 0 | 10 | 0 |

> Two capability sections carry the **same description** ("Identity, isolation, RLS, consent, retention, processing-mode controls and secure data handling"): *Privacy, security & platform controls* (4 features) and *Privacy, security & processing controls* (10 features). They look like one capability split by accident (see Part L).

**Progress over time** (feature code status)

| Date | Source | Implemented | Partial | Pending | Deferred | Unverified + Not impl. |
|---|---|---:|---:|---:|---:|---:|
| 30 Nov 2026 | Workbook phase summary | 85 | 71 | 13 | 2 | 2 |
| 3 Dec 2026 | Main-branch reconciliation | 112 | 45 | 13 | 2 | 1 |
| 5 Dec 2026 | Product Status Register | **113** | 48 | 9 | 2 | 1 |

**Original four-wave allocation** (69 of the 173 features; 104 were never allocated to a wave)

| Wave | Allocated | Implemented | Partial |
|---|---:|---:|---:|
| Wave 1 | 15 | 7 | 8 |
| Wave 2 | 16 | 7 | 9 |
| Wave 3 | 18 | 4 | 14 |
| Wave 4 | 20 | 6 | 14 |
| **Total** | **69** | **24** | **45** |

A separate 15-feature **Wave 2 fast-track** (selected from the Partial backlog; all 15 implementation slices accepted by 3 Dec) is a stream inside this data, not an extra allocation. Do not add it to the 69.

### E.4 System-level acceptance gates

These stay visible even when individual rows say Implemented.

1. **Production API and release configuration.** Approved endpoint, production health and signed client smoke tests. No Vercel preview or production deployment is authorised.
2. **Live transcription.** Authenticated, consent-cleared audio plus a live GPU worker run for full live-chunk end-to-end acceptance.
3. **Local Agent runtime.** API broker deployed, worker token set, feature flags on, host reachable, fresh heartbeat. (On 3 Dec a live query returned zero heartbeat rows.)
4. **GPU performance.** Large-model inference, VRAM headroom, concurrency and contention measured on the target workstation.
5. **Multilingual ASR and diarisation.** Reviewed real-audio benchmarks and speaker-attribution accuracy, distinct from unit tests.
6. **Retention.** Cleanup stays disabled until terminal-chunk and final-transcript-marker acceptance; promise no fixed period unless enforced.
7. **Security.** Local two-owner RLS and Storage tests are evidence, but provider-level encryption and key management and the open Auth hardening decision are separate.
8. **Cross-client acceptance.** CI and build evidence does not replace authenticated multi-user browser tests or signed physical-device acceptance.

### E.5 Parity scorecard (P0-21)

An evidence-based scoring standard, **owner-approved 2 Dec 2026**, covering 173 features × Android / Web / iOS = **519 rows**. API/backend is the shared evidence source, not a fourth client.

| Dimension | Weight |
|---|---:|
| Capability coverage | 30% |
| Behavioural / workflow equivalence | 25% |
| Data and API-contract parity | 15% |
| Security, privacy and permissions | 15% |
| Reliability and recovery | 10% |
| UX and accessibility consistency | 5% |

Each cell is scored 0–4 on an evidence scale. **First baseline (2 Dec): status RED, weighted evidence score ≈ 25–27% per client** (Android 25.36%, Web 26.86%, iOS 25%; evidence coverage 3.6%, 4.5%, 1.7%). These are *evidence* scores, not completion or readiness percentages, and the baseline is explicitly **historical**: it was computed on legacy repository commits. Since then two of its automatic Red overrides closed (P0-03 expiry soak passed; P0-14 upload and notes disclosures merged on all three clients). P0-19 retention acceptance remains open. The baseline must be recalculated against the active repos before any release decision.

---

## F. Open work: the 60 features not yet Implemented

48 Partial, 9 Pending, 2 Deferred and 1 Not implemented. Source: the Product Status Register. Long evidence text is shortened; the full text is in the register.

| ID | Feature | Code status | Verification | Owner | Next evidence / action |
|---|---|---|---|---|---|
| P0-01 | Android live transcription V1 | Partial | Partially verified | android | Run live transcription on supported Android versions and at least two device classes; validate capture, chunk upload, live text and final transcript. |
| P0-02 | Live-chunk backend E2E | Partial | Partially verified | api | Run scripts/accept_live_chunk_pipeline.py and verify session closure, language, all chunks succeeded with non-empty text, and Android final transcript. |
| P0-04 | Offline recording and upload recovery | Partial | Partially verified | android | Exercise process death, offline/online transition, retry exhaustion, cancellation and imported content URI persistence on devices. |
| P0-05 | GPU worker processing and recovery | Partial | Partially verified | api | Run large-v3 inference with interactive workload; record VRAM headroom, queue wait, concurrency and recovery behavior. |
| P0-06 | Production API configuration | Partial | Not verified | api | Approve a non-preview API hostname, configure release environments, and validate connectivity on all clients without enabling Vercel preview deployments. |
| P0-07 | PC/GPU agent online-offline status | Partial | Partially verified | api | Code and automated acceptance are complete. Live Whisper query on 3 Dec returned 0 heartbeat rows. Start the current main-branch meeting-workspace-local-agent on the … |
| P0-08 | Processing progress and job visibility | Partial | Partially verified | api | API #24, Android #21, iOS #19 and Web #29 are all open/draft with passing CI. Validate heartbeat freshness and stale/offline transitions against a running worker; no … |
| P0-11 | iOS and Web integration verification | Partial | Partially verified | web | Re-run the credential-gated Playwright suite with two isolated test users and execute sign-in, upload, transcript and owner-isolation flows against an approved test API; … |
| P0-12 | Crash reporting and recording recovery | Partial | Partially verified | android | Force-stop/kill during recording, relaunch, verify marker/orphan recovery and interrupted MediaRecorder file integrity. |
| P0-18 | Scheduler v2 and VRAM measurement | Partial | Not verified | api | Run scripts/measure_gpu_vram.py on target workstation with large-v3 plus interactive model; capture metrics and test priority behavior. |
| P0-19 | Server-side live-chunk retention | Partial | Partially verified | api | Run non-production marker-to-retention acceptance; keep cleanup disabled until acceptance and approval. |
| P0-20 | Golden-meeting evaluation set | Partial | Not verified | api | Add consent-cleared or synthetic audio, approve language coverage, add human reference transcripts/annotations and execute ASR evaluation. |
| P0-22 | Port hardening fixes to iOS | Partial | Partially verified | ios | Run device-lock/reboot, session restore/refresh/logout, interrupted recording recovery and secure-storage checks on a physical iPhone; compare the same flows with … |
| P1-03 | Offline recording and reliable upload/sync | Partial | Partially verified | android | Code and CI are complete. After the Samvad hold is lifted, exercise airplane-mode recording, process death, reconnect, retry/backoff, duplicate sync, cancellation and … |
| P1-07 | Multilingual transcription and language detection | Partial | Not verified | android | Run scripts/evaluate_multilingual_asr.py against the supplied manifest; compare CPU/GPU paths and review language accuracy and WER. |
| P1-08 | Speaker diarisation | Partial | Not verified | api | Run scripts/evaluate_diarization.py with consent-cleared audio and human-annotated RTTM references after configuring authorized HF_TOKEN; review DER, overlap and speaker … |
| P1-16 | Timestamp-linked notes | Partial | Partially verified | api | iOS PR meeting-intelligence-ios PR #16. CI 47352695508 passed; validate note tap → signed audio load → seek with an authenticated timestamped recording on a physical … |
| P1-17 | Full audio playback | Partial | Partially verified | android | Android #20, iOS #17 and Web #28 remain open/draft with passing CI. Validate signed playback, seek, URL refresh and owner isolation on real devices/browser before merge. |
| P1-21 | Rename and delete meeting | Partial | Partially verified | api | API PR meeting-intelligence-api PR #22; iOS PR meeting-intelligence-ios PR #22; Web PR meeting-intelligence-web PR #30. All configured CI passed; per |
| P1-27 | Optional cloud processing with consent | Partial | Not verified | api | Keep cloud inference disabled until owner approval; define provider, data sent, retention, region and fallback policy; implement explicit consent and negative tests … |
| P1-28 | Authentication, isolation, encryption and RLS | Partial | Partially verified | api | API PR meeting-intelligence-api PR #26. CI run 47355092802 passed all configured jobs. Local synthetic acceptance covers owner isolation and signed-URL-only Storage … |
| P1-29 | Retention and live-chunk cleanup | Partial | Not verified | api | Server-side live-chunk retention worker, repository queries, guarded terminal-session deletion and orphan cleanup are implemented; non-production retention acceptance … |
| P1-35 | Split MainActivity into per-screen files | Partial | Partially verified | android | Sign-in, brand mark, overview/live transcript, transcription, History, Ask meetings, workspace navigation and the 313-line workspace root composable are extracted into … |
| P2-13 | Alternative ASR adapters | Partial | Partially verified | api | A concrete local whisper.cpp provider is registered and selectable alongside Faster-Whisper, with a worker adapter and normalized output. Remaining: validate on a … |
| P2-15 | Word-level timestamps and confidence | Partial | Partially verified | api | API persists word-level timestamps and optional probability metadata; Android PR #19 now renders expandable word-level intervals at millisecond precision, shows optional … |
| P2-27 | Completion and failure notifications | Partial | Partially verified | api | API enqueues deduplicated owner-scoped notifications only for terminal transcription success/failure; retryable failures do not notify. iOS exposes an authenticated … |
| P2-29 | Tone and language selection | Partial | Partially verified | api | Language selection and translation. |
| P2-32 | Consent kit and participant notification | Partial | Partially verified | governance | Participant consent kit and legal review. |
| P2-35 | Explicit local-only mode UX | Partial | Partially verified | android | Complete privacy controls and verification. |
| P3-02 | Ask across permitted meetings | Partial | Partially verified | api | Full-library Ask now enumerates owner-scoped meeting IDs using bounded PostgREST pages. A durable index-only job can be queued through `POST /api/v1/assistant/index` for … |
| P3-07 | Reports from selected meetings | Partial | Partially verified | api | iOS PR meeting-intelligence-ios PR #20. Xcode CI run 47343319968 passed. Next: validate 1–20 selected meetings, citations and saved report behavior with the local worker. |
| P3-08 | Semantic search | Partial | Partially verified | api | API PR meeting-intelligence-api PR #27. Run 47354475047 passed the added index endpoint, 1,000-meeting bound, index-worker and unchanged-content idempotency tests. Next … |
| P3-13 | Detect unanswered questions | Partial | Partially verified | api | Android Ask > Analyze and Ask responses surface evidence-backed unanswered questions. An offline deterministic evaluation runner and synthetic Phase 3 fixtures now score … |
| P3-14 | Contradiction detection | Partial | Partially verified | api | API PR meeting-intelligence-api PR #25. Token-boundary citation regression passed in run 47347840655. Next: evaluate reviewed conflict labels with local predictions. |
| P3-16 | Evaluation harness | Partial | Partially verified | api | Offline evaluation harness and synthetic golden fixtures are implemented for decisions, unanswered questions, contradictions, actions, citation provenance, abstention … |
| P3-18 | Interactive job priority | Partial | Not verified | api | Interactive Q&A is scheduled ahead of notes and batch transcription after latency-sensitive live chunks; strict next-job priority is implemented. |
| P5-11 | My Actions dashboard | Partial | Partially verified | api | iOS PR meeting-intelligence-ios PR #21. Post-fix CI run 47346887106 passed. Web My Actions remains on main; no merge/deployment. |
| P5-12 | Due-date reminders and push notifications | Partial | Partially verified | api | Android includes notification preferences, FCM token registration/rotation/unregister and permission flow. API includes optional Firebase HTTP v1 sender, owner … |
| P5-13 | Calendar integration | Partial | Partially verified | api | Real Calendar OAuth integration. |
| P5-14 | Email integration | Partial | Partially verified | api | Provider OAuth and approved email sending. |
| P5-15 | Task manager integration | Partial | Partially verified | api | Working task/project provider adapters. |
| P5-16 | CRM integration | Partial | Partially verified | api | One working CRM connector. |
| P5-17 | Approved follow-up execution | Partial | Not verified | api | Android expiry-aware approve/reject UI, optional rejection reason and server-authoritative decisions are implemented; authenticated live API execution acceptance remains. |
| P5-20 | Webhooks and external API | Partial | Partially verified | api | DNS-pinned HTTPS webhook delivery, TLS verification, HMAC signing, stable idempotency, retry classification and local TLS/SSRF acceptance tests are implemented and … |
| P5-22 | Approval, audit and rollback | Partial | Not verified | api | Android per-action audit and execution-attempt history, rollback proposal with required reason and idempotency key are implemented; live rollback/failure-recovery … |
| P6-03 | Venue identification | Partial | Partially verified | android | Saved owner-scoped venue library, proximity suggestions and explicit user application are implemented on Android, iOS, Web and API. Manual/user-confirmed venue … |
| P6-04 | Location map on meeting record | Partial | Partially verified | android | Provider-free in-record map plotting and explicitly disclosed external-map handoff are implemented on Android, iOS, Web and API. The plot loads no third-party basemap … |
| P6-08 | Location-aware briefing and conference/offsite mode | Partial | Partially verified | android | Conference/offsite event creation, explicit meeting attach/detach and per-day event-time-zone briefing are implemented across Android, iOS, Web and API. API and Android … |
| P2-14 | Transcript translation | Pending | Not verified | api | Translation pipeline and UX. |
| P2-16 | Noise reduction and audio-quality checks | Pending | Not verified | api | Audio enhancement and quality analysis. |
| P2-31 | Privacy centre and data-flow view | Pending | Not verified | Cross-platform / owner not explicit | User-facing privacy centre. |
| P2-33 | Independent audio/transcript/embedding retention | Pending | Not verified | api | Independent policies and cleanup. |
| P2-34 | Export-all and delete-all | Pending | Not verified | api | Account-wide operations. |
| P2-38 | Default-on shared-GPU diarization | Pending | Not verified | api | Accuracy measurement before default activation. |
| P2-39 | Photos attached to recording | Pending | Not verified | android | Photo attachment support. |
| P3-10 | Multilingual semantic retrieval | Pending | Not verified | api | Multilingual embedding validation. |
| P3-19 | Optional cloud model | Pending | Not verified | api | Explicit Phase 0 decision and consent model. |
| P3-11 | Real-time meeting Q&A | Deferred | Not verified | api | Future capability. |
| P3-12 | Ask while recording | Deferred | Not verified | api | Future capability. |
| P4-26 | Persistent speaker voiceprints | Not implemented | Not verified | governance | Separate opt-in, consent, deletion and legal review. |

**Notes on the Pending and Deferred group**
- *Pending (9):* photos on recordings (P2-39), transcript translation (P2-14), noise reduction (P2-16), default-on diarisation (P2-38), privacy centre (P2-31), independent retention policies (P2-33), export-all / delete-all (P2-34), multilingual semantic retrieval (P3-10), optional cloud model (P3-19).
- *Deferred (2):* real-time meeting Q&A (P3-11) and Ask-while-recording (P3-12).
- *Not implemented (1):* persistent speaker voiceprints (P4-26), pending consent design and legal review.

**Who owns the work.** In the register, 116 of 173 features name the API as primary owner, 42 Android, 2 Web, 1 iOS, 3 central governance, and 9 are marked "cross-platform / owner not explicit". The API repository is the biggest dependency on the project.

---

## G. Testing and quality

### G.1 Principles

- Automation status and execution status are separate. *A mapped test is evidence of coverage, not a pass.*
- Feature implementation status and acceptance status are separate.
- Prefer deterministic unit and contract tests for business rules, API integration tests for service boundaries, DB/RLS acceptance for isolation, and emulator/device tests for lifecycle and hardware.
- Never mark a scenario non-automatable just because an environment, device, account or harness is missing.
- Use synthetic or consent-cleared audio. Never run destructive acceptance on production data. No deployment is implied by CI.

### G.2 Ten test layers

1 Static checks · 2 Unit · 3 Contract · 4 API integration · 5 Database acceptance (migrations, RLS, retention) · 6 Client UI · 7 Emulator/simulator · 8 Physical device · 9 Cross-client E2E · 10 AI quality evaluation (golden meetings, language benchmarks, grounding, citation precision, abstention, diarisation, factuality).

### G.3 Scenario automation states

| State | Meaning |
|---|---|
| `AUTOMATED` | A matching executable test is mapped. Execution is tracked separately. |
| `BEING_AUTOMATED` | Partial or helper coverage exists; the scenario-level test is not complete. |
| `NOT_AUTOMATED` | No sufficient mapping recorded. |
| `CANNOT_BE_AUTOMATED` | Only after a documented feasibility review with a human-validation alternative. Currently **0**. |

For every claimed pass, record: repo and branch, commit SHA, run URL, test file and method, timestamp, result and skip caveats.

### G.4 The 590-scenario register (row-level facts)

| Measure | Count |
|---|---:|
| Scenarios / unique case IDs | 590 / 590 |
| Automated · Being automated · Not automated | 30 · 148 · 412 |
| Execution `NOT_RUN` | 413 |
| Rows with a mapped test file | 178 |
| ...file paths all present on current `main` | 156 |
| ...needing a path remap (`REMAP_REQUIRED`) | 22 (23 missing references across 8 unique paths; 6 of them labelled `AUTOMATED`) |
| No test mapping | 412 |

By phase: P0 110 · P1 156 · P2 125 · P3 58 · P4 61 · P5 48 · P6 32.

`FILE_PATHS_PRESENT_ON_MAIN` only proves a file exists, not that the named method exists or passed. The 8 stale paths are five Android test files plus mis-assigned cross-repo entries (an Android file listed under API, and two API test files listed under Android).

**Known discrepancy.** The old workbook summary says 23 / 34 / 533; the row-level CSV says **30 / 148 / 412**. The CSV is the authority. The workbook's Phase 0 and Phase 6 counts also differ from the feature CSV (1/21 vs 2/20 and 7/3 vs 9/1).

### G.5 Definition of done

A feature is **Accepted** only when all hold: (1) traceable to a stable ID; (2) platform implementation exists; (3) API and DB contracts integrated; (4) security, privacy, ownership and consent tested; (5) unit/contract/integration tests pass on the relevant commit; (6) UI validated on supported clients; (7) device/simulator acceptance where hardware or OS lifecycle matters; (8) cross-client behaviour verified where shared workflows are claimed; (9) limitations and deferred scope explicit; (10) docs and tracker cite the exact commit and run.

Three independent status axes: **implementation** (Implemented … Not implemented), **verification** (Not run, In progress, Passed, Failed, Blocked, Skipped), **release** (Draft, Internal, Candidate, Released). A CI pass alone never implies release.

### G.6 Legacy test registers (30 Nov workbook)

163 P0/P1 test cases (65 Phase 0 + 98 Phase 1), all **Not executed** on the frozen cross-repository baseline. Phase 2–5 had feature-level test references but no formal executable acceptance suites.

---

## H. Privacy and security

### H.1 Data flow by processing mode

| Mode | Audio leaves device? | Where processed | What is stored | Required disclosure |
|---|---|---|---|---|
| **Android local transcription** | No | On-device whisper.cpp | Audio stays app-private; transcript text and metadata may sync | Workspace sync sends transcript and metadata, not audio |
| **Shared GPU transcription** | **Yes** | Owner-controlled GPU worker | Audio in private `meeting-audio` bucket via short-lived signed URL; job, transcript and metadata in Supabase | User must explicitly choose it and confirm audio leaves the phone |
| **Live transcription (beta)** | **Yes, in chunks** | Live-chunk worker | Chunks at `live/{owner_id}/{session_id}/{chunk_index}.aac` plus session and chunk rows | Audio uploads before the final transcript exists; deletion not yet verified |
| **Notes / summaries** | Transcript text goes to the configured notes endpoint | Endpoint from `MEETING_NOTES_BASE_URL` (commonly local Ollama) | Notes jobs and artifacts in Supabase | Never call it local-only unless the endpoint is confirmed local |
| **Cloud Q&A / routing** | Not an approved path | None approved | Nothing | Disabled; no silent fallback; explicit opt-in first |

### H.2 Controls observed

- Auth: Supabase PKCE magic link (Android); Keychain-backed sessions (iOS); Android Keystore encryption of session tokens.
- Clients use only publishable keys and the user session. Service-role keys, Hugging Face tokens, worker secrets and Ollama endpoints never go in client code or this public repo.
- `meeting-audio` bucket: private, 50 MiB limit, MIME allowlist. Live-chunk insert policy scoped to the caller's own prefix.
- Live-session and chunk policies enforce owner identity and state. `worker_heartbeats` is service-managed with client privileges revoked.
- iOS recordings: app-private storage, excluded from backup, file protection on.
- Database RLS supplements, never replaces, server-side authorisation.

### H.3 Security assessment (P1-28, audited 2 Dec — still Partial)

| Check | Result |
|---|---|
| Public tables with RLS | 55 of 55 enabled ✅ |
| Direct `anon` SELECT on public tables | None ✅ |
| `meeting-audio` bucket | Private ✅ |
| Service-only tables with RLS but no policy | 4 (`meeting_assistant_chunks`, `meeting_assistant_jobs`, `meeting_notes_jobs`, `worker_heartbeats`), expected pattern ✅ |
| Auth leaked-password protection | **Disabled** ⚠️ (not changed; needs owner approval) |
| Provider-level encryption at rest, key management | **Not independently verified** |

**Remaining closure work:** (1) approve leaked-password protection; (2) extend two-owner RLS tests to all user-owned tables and Storage paths, including update and owner-reassignment attempts; (3) verify encryption at rest and key management; (4) authenticated device and browser tests with two real identities; (5) re-run Security Advisor after any change. Cross-owner regression tests for per-meeting Q&A, assistant jobs, vector chunks and saved answers are already merged.

### H.4 Retention and deletion

- Server-side live-chunk cleanup exists but is **off by default** and has deleted nothing.
- Approved windows: 24 h after a closed session with all chunks terminal, and 24 h for orphans, **only after** the final-transcript marker and acceptance pass. Owner-validated final-transcript marker checks were added (API PR #18), but acceptance (P0-19) is still open.
- Do not promise immediate live-audio deletion or a fixed retention period. Cascade behaviour for deleting a meeting must be validated separately.
- Pending privacy features: privacy centre (P2-31), independent audio/transcript/embedding retention (P2-33), export-all and delete-all (P2-34).

### H.5 Consent disclosures (P0-14, Implemented)

Point-of-upload consent exists on Android, Web and iOS. Manual and automatic transcript-to-notes disclosures exist on all three; automatic notes are an explicit opt-in toggle. Retention wording stays configuration-dependent.

### H.6 Location privacy rules (Phase 6)

Off by default; global preference and per-meeting consent are separate; exact precision needs both plus its own opt-in; approximate coordinates are rounded to 3 decimals and checked by a DB constraint; snapshots are user-triggered start/end events only (no background tracking); venue labels are manual (no reverse geocoding); associations are explicit and never inferred from proximity; export and delete cover location data only and leave meetings, transcripts, notes and audio untouched.

---

## I. API surface

Base prefix `/api/v1`; all errors carry an `X-Request-ID` header and a stable JSON envelope (`detail`, `error.code`, `error.message`, `error.retryable`, `request_id`).

| Group | Endpoints (summary) |
|---|---|
| Health and meta | `GET /health/live`, `GET /health/ready`, `GET /api/v1/meta`, `GET /api/v1/providers`, `GET /api/v1/me`, `GET /api/v1/features` |
| Transcription | `POST /transcriptions/upload` (job + signed upload URL) · `POST /transcriptions/{id}/complete-upload` · `GET /transcriptions/{id}` · `POST /transcriptions/{id}/cancel` |
| Meetings and notes | `POST /meetings/sync` (idempotent offline sync via `client_event_id`) · `GET /meetings/{id}` · `POST /meetings/{id}/notes` (HTTP 202) · `GET /meetings/{id}/notes`, `/notes/status`, `/notes/jobs/{job_id}` |
| Local Agent broker | `GET /local-worker/health` · `POST /local-worker/claim`, `/heartbeat`, `/complete`, `/fail`, `/status`; authenticated by `X-Local-Agent-Token` |
| Location (Phase 6) | 16 routes: preferences, per-meeting consent, snapshots, search, entity associations, briefings, travel timeline, export, and three levels of delete |
| Live transcription (beta) | Android writes `live_sessions` / `live_chunks` via the Supabase Data API; the broker claims chunks through `claim_live_chunk`; results return through `complete_live_chunk` / `fail_live_chunk` |

**Release feature flags** (`GET /api/v1/features`): `live_transcription`, `shared_gpu_transcription`, `meeting_notes`, `meeting_assistant`, `cloud_inference` (defaults off). Clients must fail closed if flags cannot be loaded.

**Key configuration defaults:** `JOB_STORE_BACKEND=disabled`, `WHISPER_MODEL_SIZE=medium`, `WHISPER_DEVICE=cuda`, `WHISPER_COMPUTE_TYPE=int8_float16`, `DIARIZATION_ENABLED=false` (default model `pyannote/speaker-diarization-3.1`, needs an HF token).

**Notes generation** produces title, executive summary, key points, decisions, action items (owner and due date null unless stated), open questions and participants, with evidence timestamps when supported. It never invents decisions, owners or deadlines. Notes and assistant Q&A run asynchronously on the API-side worker against local Ollama; the hosted API never calls back into the PC.

> The API contract and data-flow documents are 1 Dec snapshots imported from the API repo, which remains the implementation owner. Check there for the current schema.

---

## J. CI and release evidence, with history

### J.1 Latest `main` CI (5 Dec 2026, Android re-checked 6 Dec)

| Platform | Main commit | Run | Result |
|---|---|---|---|
| Android | `5428131` | [47656940586](https://github.com/SaurabhT2/meeting-intelligence-android/actions/runs/47656940586) | ✅ Passed on 6 Dec: `build` and self-hosted `emulator-acceptance`. (5 Dec run [47490167713](https://github.com/SaurabhT2/meeting-intelligence-android/actions/runs/47490167713) on `bf4934f` failed in the emulator step; fixed by PR #24) |
| iOS | `5e16fa5` | [47395228759](https://github.com/SaurabhT2/meeting-intelligence-ios/actions/runs/47395228759) | ✅ Passed |
| Web | `c6bc39e` | [47388666778](https://github.com/SaurabhT2/meeting-intelligence-web/actions/runs/47388666778) | ✅ Passed |
| API | `2c0f1a3` | [47499504389](https://github.com/SaurabhT2/meeting-intelligence-api/actions/runs/47499504389) | ✅ 590 tests (re-run independently, all pass); Ruff lint and format; browser; P6 location; Phase 0 security; P1-28 two-owner isolation; signed-upload contract; Phase 5 control plane. P0-03 two-hour soak **skipped** |
| Local Agent | `e3a91a5` | [47499091773](https://github.com/SaurabhT2/meeting-intelligence-local-agent/actions/runs/47499091773) | ✅ 88 tests (re-run independently, all pass); `ruff check`. CI does **not** run `ruff format --check`. Mocked HTTP, no GPU or Supabase needed |

CI is commit-specific and scoped to configured checks. It is not production deployment, migration approval, release sign-off, physical-device acceptance or real-data acceptance. **Local Agent 2.0 cutover:** source is on `main`; the API broker is *not deployed*; activation needs `LOCAL_AGENT_TOKEN`, feature flags, deployment of the API project, then migrating the Windows `worker.env` with the v2.0 launcher.

### J.2 Timeline

| Date | Event |
|---|---|
| 28 Nov | Combined Product Plan v3.0 written |
| 30 Nov | Workbook snapshot (85 / 71 / 13 / 2 / 2); 11 owner decisions approved; Phase 0 data-flow map |
| 1 Dec | Central hub created and imported (plan, 173-row inventory, 590-row register, architecture, CI snapshot). Web, API CI green on consolidated branches; Android queued |
| 2 Dec | Parity scorecard approved; first baseline (RED, historical); P0-14 privacy audit (Implemented); P1-28 security assessment (Partial) |
| 3 Dec | Main-branch reconciliation: 112 / 45 / 13 / 2 / 1; 590-scenario path audit; Wave 1 and Wave 2 status pages |
| 4 Dec | P1-17 audio playback implemented on Android, iOS and Web (draft PRs); Wave 2 slice status |
| 5 Dec | Local Agent 2.0 API-broker source on `main`; baseline 113 / 48 / 9 / 2 / 1; trackers consolidated into the Product Status Register; superseded registers archived |

**Repository names.** Older documents use the earlier names `voice-transcriber-android`, `whisper-platform-api`, `whisper-platform-web` and `meeting-workspace-ios`. They correspond to today's `meeting-intelligence-android`, `-api`, `-web` and `-ios` (inferred from the 3 Dec reconciliation, which replaced the old names; confirm against GitHub if it matters). The 1 Dec CI evidence in `docs/releases/release-history.md` still uses the old names.

### J.3 Live re-check of the code repositories (6 Dec)

All five repos still have only `main` and no open PRs. Only Android's HEAD changed since the 5 Dec baseline. Full results and 11 findings: [code repository review](reviews/code-repositories-review-2026-12-06.md).

---

## K. Governance rules

**Hub rules (README)**
1. One project-wide feature inventory and one 590-scenario traceability register live in this repo.
2. Implementation status and verification status are separate.
3. A mapped test is not a passing test; execution status must cite a run and commit.
4. Do not mark a scenario "Cannot be automated" before a documented feasibility review.
5. Do not delete or retire source docs in the code repos until compared and reconciled with this hub.
6. Platform-specific detail stays in the owning repo; cross-platform plans, status, decisions and governance stay here.
7. No Vercel deployment is part of this workflow.

**Tracker rules (5 Dec)**
- The **Product Status Register is the only live status file.** Do not keep separate live feature, phase, parity, security or repository trackers.
- Update the register whenever scope, platform support, capability mapping, code status, evidence or dependencies change, in the same change as the row.
- Keep Code status, Verified? and Depends on as independent fields.
- Don't mark a platform "Yes" merely because an API exists; require an explicit client mapping or verified integration.
- Don't mark a feature Verified just because it merged or CI passed.
- Every feature must belong to a capability; no orphan IDs.
- Refresh the six repository HEAD baselines whenever they are re-audited.
- Archived files are audit evidence only. Do not update them.
- Branch policy: `main` only; use reviewed, short-lived PRs if isolation is needed and delete them after merge.

**Tracker validation tool.** `tools/tracker-validation/validate_trackers.py` (standard library only) checks required columns, blank and duplicate IDs and allowed status values, and prints row counts and status distributions. It deliberately does not enforce fixed row counts. **It currently crashes** (see L.1 #2).

---

## L. Repository audit and proposed restructure

> **Status note.** Written against `main` at `fb46828`. Items 1, 2, 3, 5 (non-archive links) and 6 are fixed in the pull request that adds this file. For the five code repositories, see the separate [code repository review](reviews/code-repositories-review-2026-12-06.md): iOS has no automated tests, Web has no lockfile, and API CI depends on an unpinned Web `main`.

### L.1 Findings

Ordered by how much they get in your way.

| # | Severity | Finding | Evidence | Suggested fix |
|---:|---|---|---|---|
| 1 | **High** | The root README is out of date after the 5 Dec restructure. 8 of its links point to `trackers/` files that now live in `trackers/archive/`. It never mentions the Product Status Register. It also repeats the CI disclaimer twice. | `README.md` links to `trackers/master-feature-inventory.csv`, `phase-wise-status.md`, `ci-validation-matrix.md` etc. | Replace with the README delivered alongside this handbook. |
| 2 | **High** | The validation script crashes with `FileNotFoundError`. | It reads `trackers/master-feature-inventory.csv` and `trackers/automation-590-scenario-traceability.csv`, both moved to `archive/`. | Re-point it, or better, validate the live register (see L.3). |
| 3 | **High** | The **live** 590-scenario register has no live home. Governance rule 1 says it lives in the hub and must be updated as automation progresses, but it only exists inside `archive/`, which says "do not update archived files". | `trackers/archive/automation-590-scenario-traceability.csv` | Promote one copy to a live path, e.g. `trackers/test-traceability.csv`. |
| 4 | Medium | **Two pairs of byte-identical files** (~600 KB duplicated). | `automation-590-scenario-traceability.csv` = `automation-traceability-register-2026-12-05.csv`; `parity-scorecard-baseline.csv` = `platform-parity-register-2026-12-05.csv` | Keep one of each; note the alias in the archive README. |
| 5 | Medium | 16 broken Markdown links in total (8 README, 1 architecture doc, 1 workbook README, 5 inside archive docs, 1 in the register). | e.g. `phase-wise-status-2026-12-05.md` links to `master-engineering-tracker.csv`, which is dated `…-2026-12-05.csv` | Fix targets; archive docs can take a one-line "paths renamed" note instead of edits. |
| 6 | Medium | `docs/decisions/phase0-owner-decisions.md` names `phase0-parity-scorecard.md` (doesn't exist; the scorecard is `archive/parity-scorecard-proposal.md`), and the register cites `docs/phase0-owner-decisions.md` (actual path `docs/decisions/…`). The decisions file also calls the scorecard weights "provisional" while the scorecard says "owner approved 2 Dec". | grep output | Fix both paths; update the wording. |
| 7 | Medium | **Register row P0-03 is marked Verified but its evidence cell cites a "failed job".** Wave 1 status says the two-hour soak passed. | P0-03: "run 46716580246; failed job 142890178619. Other jobs in the run passed." | Rewrite the evidence cell to the passing run, or explain the failed job. Check P0-14 too: its evidence cell reads like a to-do list ("Complete … CI and merge"), not like evidence for "Verified". |
| 8 | Medium | The two privacy capabilities share one description (4 + 10 features). | Register section 4 | Merge into one 14-feature capability, or rewrite the descriptions. |
| 9 | Medium | The **archive naming scheme is inconsistent.** The archive README lists 8 dated files, but 12 other undated files sit beside them, and 2 more carry dates in a different style (`…-2026-12-03`, `…-2026-12-04`). | `ls trackers/archive` | Date or group them (`archive/2026-12-05/`, `archive/2026-12-03/`, …). |
| 10 | Medium | **Stale imports.** `api-contracts.md` and `data-flows-and-privacy.md` are 30 Nov / 1 Dec snapshots from the API repo's old feature branch. They still say work is "on feature branches pending review", mention "the Vercel API", and the data-flow doc says the final-transcript FK is missing. | Header comments in both files | Add a "last verified" line or replace with a link and a short summary. |
| 11 | Low | `release-history.md` stops at 1 Dec and uses retired repo names. Later CI evidence lives only in archived reports. | | Append a dated entry per snapshot, or point to the CI section. |
| 12 | Low | Workbook CSVs carry export artefacts: a leading `index` column, `Unnamed: 3–5` columns in the Android QA sheet, counts like `22.0`. | `source-workbook-snapshot/*.csv` | Leave as is (they are intentionally unchanged) but note it in the README. |
| 13 | Low | The README mixes 6-, 7- and 40-character SHAs; the repository map shows the Local Agent as `2.0.0` instead of a SHA. | | Use short 7-character SHAs consistently, with the full SHA in the register. |
| 14 | Low | The historical parity baseline (RED, "do not use as readiness") is still in archive with no live replacement score. | | Recalculate on the current repos, or state that none is planned. |
| 15 | Low | `trackers/product-status-register.md` is 61 KB of hand-maintained tables. Counts and statuses can silently drift from the 173-row data. | | See L.3. |

### L.2 What checks out

- All 173 feature IDs appear exactly once in the register and match the archived inventory, with **0 status mismatches**.
- Counts agree across the README, register, 5 Dec dashboard and the inventory CSV (113 / 48 / 9 / 2 / 1).
- The 590 scenario CSV has 590 unique IDs and the 30 / 148 / 412 split is reproducible.
- No secrets or credentials appear in the files reviewed.

### L.3 Proposed structure

The aim is one obvious entry point, one live status file, a live test register, and an archive that is tidy and indexed.

```
README.md                            Landing page: what it is, status snapshot, links
docs/
  product/    combined-product-plan-v3.md
  architecture/
    system-architecture.md  repository-map.md
    api-contracts.md        data-flows-and-privacy.md     (add "last verified" headers)
  decisions/  phase0-owner-decisions.md
  testing/    test-strategy.md  acceptance-criteria.md
  releases/   release-history.md  ci-evidence.md          (dated CI snapshots go here)
  CONSOLIDATED-HANDBOOK.md           This document (optional single-file overview)
trackers/
  README.md
  product-status-register.md         The one live status file
  test-traceability.csv              Live 590-scenario register (promoted from archive)
  archive/
    README.md                        Index: file, date, what superseded it
    2026-12-05/  2026-12-03/  2026-12-02/  ...
source-workbook-snapshot/            Unchanged; README updated with correct links
tools/tracker-validation/            Fixed to validate the register + test CSV
```

**Suggested order of work (about half a day)**
1. Replace `README.md` with the new version.
2. Promote the 590 CSV to `trackers/test-traceability.csv` and fix the validator paths. Better: make the validator parse `product-status-register.md` (feature IDs, status values, 173 total, capability membership), so the register can never drift from its own rules.
3. Fix the 16 broken links and the two wrong doc names.
4. Correct the P0-03 evidence cell and merge the duplicate capability.
5. De-duplicate and date-group the archive; update the archive README as an index.
6. Add "last verified" headers to the two imported architecture docs and append a release-history entry for 3–5 Dec.

### L.4 What I did not check

- I read all four folders and the root README in full, and read the Markdown reports in the archive. For the large CSVs (parity matrix, master tracker, classification, 590-scenario rows) I verified structure, counts, duplicates and cross-consistency programmatically rather than reading every row.
- I did not open the five implementation repositories, so CI results, commit SHAs and PR states are as recorded in this hub as of 5 Dec, not independently re-checked.
- The shallow clone has only the latest commit, so I could not review change history inside the hub.

---

## Appendix. Where every source file went

| Source file | Absorbed into | Live or archived |
|---|---|---|
| `README.md` | A, J.1, K | Live (needs refresh) |
| `docs/product/combined-product-plan-v3.md` | D | Live |
| `docs/architecture/system-architecture.md` | B, H.2 | Live |
| `docs/architecture/repository-map.md` | B.3, K | Live |
| `docs/architecture/api-contracts.md` | I, H.6 | Live (1 Dec snapshot) |
| `docs/architecture/data-flows-and-privacy.md` | H.1, H.4 | Live (30 Nov snapshot) |
| `docs/decisions/phase0-owner-decisions.md` | C | Live |
| `docs/testing/test-strategy.md` | G.1–G.3 | Live |
| `docs/testing/acceptance-criteria.md` | G.5 | Live |
| `docs/releases/release-history.md` | J.2 | Live (stops 1 Dec) |
| `trackers/README.md` | K | Live |
| `trackers/product-status-register.md` | A, B, E, F, K | **Live: the only status source** |
| `trackers/archive/README.md` | L.1 | Archive index |
| `trackers/archive/master-feature-inventory.csv` | E.2 (cross-check) | Archive |
| `trackers/archive/master-engineering-tracker-2026-12-05.csv` | E (superseded) | Archive |
| `trackers/archive/master-feature-classification.csv` | E (autonomy classification: 99 "Yes", 68 "Partially", 6 "No" or other) | Archive |
| `trackers/archive/partial-feature-delivery-status.csv` | E.3 (36-row delivery stages) | Archive |
| `trackers/archive/automation-590-scenario-traceability.csv` | G.4 | Archive, **duplicate** of the dated copy |
| `trackers/archive/automation-traceability-register-2026-12-05.csv` | G.4 | Archive, duplicate |
| `trackers/archive/parity-scorecard-proposal.md` | E.5 | Archive |
| `trackers/archive/parity-scorecard-baseline.md` / `.csv` | E.5 | Archive; CSV duplicates the register CSV |
| `trackers/archive/platform-parity-register-2026-12-05.md` / `.csv` | E.5 | Archive |
| `trackers/archive/phase-wise-status-2026-12-05.md` | E.2, E.3 | Archive |
| `trackers/archive/platform-repository-dependency-map-2026-12-05.md` | B.3 | Archive |
| `trackers/archive/repository-inventory-2026-12-05.csv` | B.3 | Archive |
| `trackers/archive/security-compliance-register-2026-12-05.md` | H.3, H.5 | Archive (combines the two files below) |
| `trackers/archive/p0-14-privacy-disclosure-matrix.md` | H.5 | Archive |
| `trackers/archive/p1-28-security-assessment.md` | H.3 | Archive |
| `trackers/archive/ci-validation-matrix.md` | J.1 | Archive (1 Dec + 5 Dec cutover) |
| `trackers/archive/main-branch-reconciliation-2026-12-03.md` | E.3, G.4, J.2 | Archive |
| `trackers/archive/wave-1-execution-status.md` | E.3 | Archive |
| `trackers/archive/wave-2-execution-status.md` | E.3 | Archive |
| `trackers/archive/wave1-p1-17-wave2-status-2026-12-04.md` | J.2 | Archive |
| `source-workbook-snapshot/README.md` and 8 CSVs | E.3 (30 Nov counts), G.4, G.6 | Historical, intentionally unchanged |
| `tools/tracker-validation/README.md`, `validate_trackers.py` | K, L.1 | Live (broken) |
