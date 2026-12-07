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
   - The Local Agent is a thin, owner-controlled inference runtime. Faster-Whisper is the default ASR provider; an explicitly selected local whisper.cpp CLI adapter is available for batch transcription. Optional pyannote diarization remains separate. Live transcription currently requires Faster-Whisper.
   - It has no Supabase service-role credential, PostgREST adapter or direct Storage access. It authenticates to the API's `/api/v1/local-worker` broker with a dedicated `LOCAL_AGENT_TOKEN`, receives a short-lived signed audio URL, runs inference, and returns the result.
   - The API and Supabase own durable job creation, queue eligibility/claim, lease validation, retries, cancellation, state transitions, signed URL issuance, transcript persistence and worker status. The Local Agent scheduler prioritizes latency-sensitive live chunks and bounds batch starvation; the separate API-side local-model scheduler checks interactive assistant jobs before meeting-notes jobs. These are distinct execution pools, not one global cross-process queue.
   - The Local Agent retains a thin polling/execution loop and lease-heartbeat client so long-running local inference can prove that its API-issued lease is still valid. It does not choose persisted retry state or write database rows.
   - Meeting-notes and assistant Q&A remain API-owned local-model workflows, executed by the separate API-side worker runner against local Ollama. They are not part of the Local Agent.
   - The API broker and Local Agent source are committed on `main`; API and Local Agent CI pass. The whisper.cpp adapter's mocked CLI/configuration tests pass in CI; real binary/model/audio validation remains a workstation acceptance gate. Production cutover still requires configuring the dedicated token and feature flags and deploying the existing API project. No deployment is implied by this documentation update.
   - The GitHub Actions runner installed under the Samvad Local Agent host directory is separate CI/emulator test infrastructure; it is not the inference runtime.
5. **Intelligence and workflow services**
   - Phase 3: evidence-grounded Q&A, retrieval and saved answers.
   - Phase 4: Executive Memory, Decision Ledger, Commitment Ledger and briefings.
   - Phase 5: bounded specialist agents, approval-gated workflow proposals, reminders, audit trail and integrations.
   - Phase 6: consented location context, snapshots, search, entity association, briefings, travel timeline and independent export/deletion.

## Processing flow

1. A user records or imports audio in a client.
2. Depending on the selected privacy/processing mode, audio remains local or is explicitly uploaded to private storage through an authenticated flow.
3. The API creates durable, owner-scoped processing jobs.
4. The API broker claims eligible work and issues a short-lived audio URL; the Windows Local Agent downloads it, performs local inference and returns the result to the API for persistence.
5. Clients poll authenticated job status and render transcript/notes.
6. Later intelligence features operate on permitted meeting data and must preserve owner/tenant boundaries and evidence provenance.
7. Actions with external or consequential effects require explicit approval according to the workflow control-plane contract.

## Security and privacy boundaries

- Never place Supabase service-role/secret keys, Hugging Face tokens, worker secrets or Ollama endpoints in client code or this public documentation repository.
- The Supabase service-role key remains server-side in API configuration and is never stored by the Local Agent. The Local Agent uses only the dedicated API broker token.
- Data access is owner-scoped; database RLS supplements, but does not replace, server-side authorization.
- Local inference is not a claim that all processing is local: shared-GPU mode uploads audio and must be clearly disclosed and user-selected.
- Location tagging is off by default. Global preference and per-meeting consent are distinct. Exact precision requires separate explicit consent. Location data must remain separately exportable/deletable from meeting content.
- No silent cloud-model fallback.
- AI outputs must be evidence-linked where the product contract requires it; unsupported questions should abstain rather than invent.

## Architecture status

This is a logical architecture synthesized from the current project README and phase documentation. It is not a substitute for detailed, versioned API schemas, database ERDs or deployment topology. Those remain owned by the implementation repositories and should be linked here as they are reconciled.

## Repository ownership

The implementation is split across five code repositories: Android, iOS, Web, API and Windows Local Agent. The central `meeting-intelligence` repository owns cross-platform documentation and governance. See [repository map](repository-map.md) and [platform repository and feature dependency map](../../trackers/archive/platform-repository-dependency-map-2026-12-05.md) for the feature-level ownership and runtime dependency matrix.
