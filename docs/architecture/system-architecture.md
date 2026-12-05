# System architecture

## Product shape

Meeting Intelligence is a multi-client meeting capture and intelligence system with local-first processing options. The product roadmap aims to match core capture, transcription, summaries, playback and search capabilities, then differentiate through evidence-linked answers, durable decision/commitment memory and approval-gated follow-through.

## Logical components

1. **Client applications**
   - Android native application: recording/import, local meeting workspace, transcript and notes presentation, playback/search and explicit user controls.
   - iOS native application: recording, authenticated upload, transcript and asynchronous notes workflow, with cross-meeting intelligence surfaces.
   - Web application: authenticated meeting workspace and browser-based access to shared meeting intelligence.
2. **Shared API**
   - FastAPI service exposes authenticated, owner-scoped operations.
   - API persists jobs and product data and enforces request validation and authorization.
3. **Supabase data plane**
   - PostgreSQL stores owner-scoped meeting metadata, transcripts, notes, jobs and feature-specific records.
   - Row-level security and server-side ownership checks are core isolation boundaries.
   - Private object storage holds audio; signed upload/download flows are used instead of exposing service credentials to clients.
4. **Windows Local Agent runtime** ([meeting-intelligence-local-agent](https://github.com/SaurabhT2/meeting-intelligence-local-agent))
   - A separately versioned Windows workstation repository runs the background worker and processes eligible durable Supabase jobs.
   - Faster-Whisper handles batch/live transcription on the NVIDIA GPU; optional pyannote diarization and optional Ollama notes generation are separately configured.
   - The worker owns queue polling, leases/heartbeats, processing, completion/failure handling and adapter composition. It does not expose a local API server or replace the FastAPI API.
   - The agent uses server-side Supabase credentials only on the owner-controlled host. Those credentials must never enter client code or this public documentation repository.
   - Notes processing remains disabled by default until the Local Agent supports the API's template-defined sections and human-note inputs. Its README also records live-chunk retry-cap, word-timestamp and storage MIME compatibility gaps.
   - The GitHub Actions runner installed under the Samvad Local Agent host directory is separate CI/emulator test infrastructure; it is not the transcription worker.
5. **Intelligence and workflow services**
   - Phase 3: evidence-grounded Q&A, retrieval and saved answers.
   - Phase 4: Executive Memory, Decision Ledger, Commitment Ledger and briefings.
   - Phase 5: bounded specialist agents, approval-gated workflow proposals, reminders, audit trail and integrations.
   - Phase 6: consented location context, snapshots, search, entity association, briefings, travel timeline and independent export/deletion.

## Processing flow

1. A user records or imports audio in a client.
2. Depending on the selected privacy/processing mode, audio remains local or is explicitly uploaded to private storage through an authenticated flow.
3. The API creates durable, owner-scoped processing jobs.
4. The Windows Local Agent claims eligible work, downloads permitted audio, performs inference and persists results.
5. Clients poll authenticated job status and render transcript/notes.
6. Later intelligence features operate on permitted meeting data and must preserve owner/tenant boundaries and evidence provenance.
7. Actions with external or consequential effects require explicit approval according to the workflow control-plane contract.

## Security and privacy boundaries

- Never place Supabase service-role/secret keys, Hugging Face tokens, worker secrets or Ollama endpoints in client code or this public documentation repository.
- The service-role key remains in private worker/API configuration.
- Data access is owner-scoped; database RLS supplements, but does not replace, server-side authorization.
- Local inference is not a claim that all processing is local: shared-GPU mode uploads audio and must be clearly disclosed and user-selected.
- Location tagging is off by default. Global preference and per-meeting consent are distinct. Exact precision requires separate explicit consent. Location data must remain separately exportable/deletable from meeting content.
- No silent cloud-model fallback.
- AI outputs must be evidence-linked where the product contract requires it; unsupported questions should abstain rather than invent.

## Architecture status

This is a logical architecture synthesized from the current project README and phase documentation. It is not a substitute for detailed, versioned API schemas, database ERDs or deployment topology. Those remain owned by the implementation repositories and should be linked here as they are reconciled.

## Repository ownership

The implementation is split across five code repositories: Android, iOS, Web, API and Windows Local Agent. The central `meeting-intelligence` repository owns cross-platform documentation and governance. See [repository map](repository-map.md) and [platform repository and feature dependency map](../../trackers/platform-repository-dependency-map.md) for the feature-level ownership and runtime dependency matrix.
