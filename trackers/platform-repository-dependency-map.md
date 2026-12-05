# Platform repository and feature dependency map

**Verified:** 5 December 2026 against the five implementation repositories and the central documentation repository. All six repositories currently expose only `main`.

## Repository inventory

| Role | Repository | Responsibility | Runtime / governance boundary |
|---|---|---|---|
| Android client | [meeting-intelligence-android](https://github.com/SaurabhT2/meeting-intelligence-android) | Native capture, live-chunk upload, local workspace and Android acceptance | Client application; does not hold server-side worker credentials |
| iOS client | [meeting-intelligence-ios](https://github.com/SaurabhT2/meeting-intelligence-ios) | Native capture, upload, transcript and notes workspace | Client application |
| Web client | [meeting-intelligence-web](https://github.com/SaurabhT2/meeting-intelligence-web) | Browser workspace and cross-meeting intelligence UI | Client application |
| Backend | [meeting-intelligence-api](https://github.com/SaurabhT2/meeting-intelligence-api) | Authenticated APIs, queue contracts, job persistence, Supabase integration and authorization | Shared control/data API; no local worker process is assumed to run inside the API deployment |
| Local inference runtime | [meeting-intelligence-local-agent](https://github.com/SaurabhT2/meeting-intelligence-local-agent) | Windows Faster-Whisper/GPU transcription and optional local pyannote diarization | Owner-controlled workstation; API-brokered tasks and signed URLs; no direct Supabase credentials |
| Central governance | [meeting-intelligence](https://github.com/SaurabhT2/meeting-intelligence) | Roadmap, canonical feature inventory, architecture, acceptance evidence and release governance | Documentation and tracker only; not a runtime service |

The platform therefore has **five implementation repositories plus one central governance repository**. The 173-feature product inventory remains the same; adding the Local Agent changes repository ownership/dependency visibility, not the feature denominator.

## Current main-branch heads

| Repository | Branch | HEAD |
|---|---|---|
| meeting-intelligence-android | `main` | `bf4934f155b47696af403818b86864bd47c348f4` |
| meeting-intelligence-ios | `main` | `5e16fa5f8af06be9c9d2eaf4c64ddf1b6caaff49` |
| meeting-intelligence-web | `main` | `c6bc39ee4e0f7d34205c72453c7a6460030290a8` |
| meeting-intelligence-api | `main` | `00a3993d91646b4fb278e96540976a9285ca7815` |
| meeting-intelligence-local-agent | `main` | `b8fe819b27640f94839952bb4061b4cf8b7b0bd2` |
| meeting-intelligence | `main` | updated by this tracker reconciliation |

This is a branch/HEAD audit, not a fresh CI or production-health certification. No CI result, deployment, hosted Supabase migration or release acceptance is inferred from a branch existing on `main`.

## Runtime dependency flow

```text
Android / iOS / Web
        |
        | authenticated requests, uploads, status polling
        v
meeting-intelligence-api  <---->  Supabase
        |                         jobs, private audio,
        |                         transcripts, notes, metadata
        |
        | authenticated task broker + signed audio URLs
        v
meeting-intelligence-local-agent (Windows host)
        |-- Faster-Whisper transcription (GPU)
        |-- optional pyannote diarization
        |
        +---- inference result + lease heartbeat ----> API / Supabase ----> clients

API-side local worker runner (separate process)
        |-- Ollama meeting notes
        +-- assistant Q&A / embeddings
```

The Local Agent is a **runtime execution dependency**, not another client application and not a replacement for the API. The API is the control plane for queue claims, leases, retries, signed URLs and persistence. Supabase remains the data plane. The Local Agent has no Supabase credentials and performs only local inference; the separate API-side local worker runner continues to execute Ollama notes and assistant workflows.

## Feature dependency mapping

The feature IDs below are cross-referenced to the canonical 173-row inventory. “Direct” means the feature's runtime or acceptance path explicitly needs the Windows worker/GPU. “Integration gate” means the feature is implemented in other repositories but cannot be fully accepted without a live compatible worker. “Needs confirmation” means the master inventory describes a local worker dependency, but the current Local Agent README does not establish that the capability is implemented in this repository.

| Feature IDs | Capability | Primary implementation owner | Local Agent relationship | End-to-end state from current inventory |
|---|---|---|---|---|
| P0-02 | Live-chunk backend E2E | API + Android | Direct: worker must claim and transcribe queued chunks | Partial; authenticated real-GPU run remains |
| P0-05, P0-18 | GPU processing, scheduler and VRAM | API + Local Agent | Direct: target Windows GPU, model load, VRAM and contention validation | Partial; hardware benchmark remains |
| P0-07, P0-08 | Worker online/offline and processing progress | API + clients | Direct: worker heartbeat and job lifecycle updates | Partial; live heartbeat freshness requires running worker |
| P0-20 | Golden-meeting evaluation | API + Local Agent | Direct for audio-backed inference/evaluation artifacts | Partial; audio fixtures and reviewed references remain |
| P1-05, P1-06, P1-07, P1-26 | Whisper / shared-GPU / multilingual processing | Android + API; Local Agent runtime | Direct: Faster-Whisper execution and model/runtime configuration | P1-05, P1-06 and P1-26 are marked Implemented; P1-07 remains Partial pending multilingual benchmark |
| P1-08, P2-38 | Speaker diarization | API + clients; Local Agent runtime | Optional direct dependency when diarization is enabled; off by default | P1-08 Partial pending accuracy evaluation; P2-38 Pending pending accuracy measurement |
| P2-15 | Word-level timestamps and confidence | API + Android; Local Agent payload compatibility | Direct compatibility gate: current Local Agent README says segment payload omits optional word-level timestamps | Partial; payload and quality evidence remain |
| P2-26 | Automatic transcription-to-summary pipeline | API + clients + Local Agent runtime | Queue/processor integration; notes queue remains disabled until contract parity | Marked Implemented in inventory; Local Agent notes parity is a separate integration gate |
| P3-02, P3-08, P3-10 | Cross-meeting retrieval and semantic search | API + Supabase | Inventory refers to a local Ollama embedding worker; current Local Agent README does not list an embeddings package or confirm this worker path | Partial/Pending; repository ownership and runtime placement need code-level confirmation |
| P3-13, P3-14, P3-16 | Unanswered questions, contradictions and evaluation | API/Web + evaluation pipeline | Inventory refers to local-worker predictions/artifacts; direct ownership by this Local Agent repo is not yet confirmed | Partial; human-reviewed annotations and prediction artifacts remain |
| P3-18 | Interactive job priority | API + worker | Worker scheduling/runtime behavior must honour queue priority | Partial; target-GPU latency/VRAM acceptance remains |

Other features can rely on the API or clients without requiring the Local Agent as their primary implementation repository. A runtime dependency should only be added where the feature's queue, inference, heartbeat, payload or acceptance flow actually invokes the worker.

## Local Agent integration gaps recorded in its README

These are explicit compatibility boundaries, not assumptions:

1. **Meeting-notes contract parity:** API supports `template_id`, template-defined sections and human notes; the Local Agent currently generates the generic notes schema. Keep the notes queue disabled and `MEETING_NOTES_BASE_URL` blank until parity is implemented.
2. **Live-chunk retry cap:** API `claim_live_chunk` currently requeues expired leases without checking `attempt_count` against `max_attempts`; a follow-up API migration is required. No production migration was applied as part of the documented review.
3. **Word-level timestamps:** Local Agent segment payload omits optional word-level timestamps supported by the API schema.
4. **Audio MIME allowlist:** private `meeting-audio` bucket has a 50 MB object limit; the worker's extra `.mkv` and `.mov` extensions are not in the current bucket MIME allowlist.
5. **GPU contention:** monitor VRAM before running a local LLM concurrently with transcription on the 8 GB RTX 3070 target workstation.
6. **Diarization:** optional and off by default; requires the separately configured model access and runtime.

See the [Local Agent README](https://github.com/SaurabhT2/meeting-intelligence-local-agent/blob/main/README.md) for setup, package boundaries and operational details.

## Samvad GitHub Actions runner is not the transcription worker

The Local Agent repository also documents the Windows `github-runner/` installation under the Samvad host directory. This is a separate process registered to the Android repository for CI/emulator acceptance:

- **Transcription worker:** `worker/runner.py`, launched by `Start-MeetingWorkspace.ps1`; polls Supabase queues and processes jobs.
- **GitHub Actions runner:** official runner under `github-runner/`; executes trusted Android CI/emulator jobs.

The runner's location inside the Local Agent package root does not make it part of the transcription runtime. It is test infrastructure, not a product feature dependency. Keep public-repository self-hosted runner workflows restricted to trusted changes; do not execute fork pull-request code on Samvad.

## Inventory column definitions

The canonical `master-feature-inventory.csv` now includes three additional fields:

- **Primary implementation repository (inferred):** first repository/layer named in the existing Repository / layer field. Cross-platform rows without a single owner are explicitly labelled.
- **Dependency repositories (inferred):** other repositories/layers named in the existing row, with explicit Local Agent runtime dependencies added where the dependency text identifies a local/GPU worker. These are inferred mappings and should be refined when code-level ownership is confirmed.
- **End-to-end verification status:** conservative status separate from implementation status. “Implemented” is not treated as proof of integrated E2E acceptance; open implementation statuses remain open.

The original feature IDs, implementation statuses, wave allocations and 173-row denominator are unchanged. Review inferred ownership on cross-platform and legacy-worker rows before using it for staffing or release accountability.
