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
| meeting-intelligence-api | `main` | `2c0f1a360edc7c8571ac7f2918eb790bd7872f44` |
| meeting-intelligence-local-agent | `main` | `e3a91a5fb5ba5588c981801231539119dec54867` |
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
| P2-15 | Word-level timestamps and confidence | API + Android; Local Agent payload compatibility | Direct compatibility gate: verify the v2.0 result payload carries word-level timestamps where the API/client contract expects them | Partial; payload and quality evidence remain |
| P2-26 | Automatic transcription-to-summary pipeline | API + clients + API-side local-model worker | Not a Local Agent responsibility; notes orchestration and persistence are API-owned, with local Ollama execution in the API runner | Marked Implemented in inventory; API-side template/human-note E2E remains a separate acceptance gate |
| P3-02, P3-08, P3-10 | Cross-meeting retrieval and semantic search | API + Supabase + API-side local-model worker | Embedding generation and assistant orchestration are API-owned; local Ollama execution is in the API worker runner, not the Local Agent | Partial/Pending; end-to-end retrieval quality and runtime acceptance remain |
| P3-13, P3-14, P3-16 | Unanswered questions, contradictions and evaluation | API/Web + API-owned evaluation pipeline | Not a Local Agent responsibility; predictions/artifacts are owned by API-side assistant/evaluation services | Partial; human-reviewed annotations and prediction artifacts remain |
| P3-18 | Interactive job priority | API + worker | Worker scheduling/runtime behavior must honour queue priority | Partial; target-GPU latency/VRAM acceptance remains |

Other features can rely on the API or clients without requiring the Local Agent as their primary implementation repository. A runtime dependency should only be added where the feature's queue, inference, heartbeat, payload or acceptance flow actually invokes the worker.

## Local Agent boundary and remaining integration gates

The Local Agent 2.0 source is now inference-only and CI-tested. These are separate rollout/acceptance gates:

1. **API broker production cutover:** the broker endpoints are implemented and tested, but the existing API project still needs `LOCAL_AGENT_TOKEN`, `FEATURE_SHARED_GPU_TRANSCRIPTION_ENABLED=true`, and a deployment before the new Windows agent can authenticate. No deployment has been made.
2. **Live-chunk retry exhaustion:** the regression fix is committed and CI acceptance passes, but the separate `20261205120000_live_chunk_lease_retry_exhaustion.sql` migration has not yet been applied to hosted production.
3. **Word-level timestamps:** verify that the Local Agent segment payload supplies the optional word-level timestamps expected by downstream API/client contracts.
4. **Audio MIME allowlist:** confirm that the API upload/storage allowlist covers every extension accepted by the local inference runtime.
5. **GPU contention:** validate VRAM and latency with the separate API-side Ollama notes/assistant worker running alongside Faster-Whisper on the target Windows GPU.
6. **Diarization:** optional and off by default; requires the separately configured model access and runtime.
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
