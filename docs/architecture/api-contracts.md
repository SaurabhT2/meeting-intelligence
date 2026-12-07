<!-- Imported from SaurabhT2/whisper-platform-api/docs/api-contracts.md at feature/phase0-foundation-closure. Source blob: 55e7fad762040ff8d7d8c269e4a940fa8b57b242. Snapshot: 2026-12-07. Keep the API repository as implementation owner. -->

# API contracts

Base prefix: `/api/v1`

## Design rules

1. Android and web clients use the same versioned backend contract.
2. Android offline transcription remains client-side and can sync without uploading audio.
3. Audio upload is an explicit user action and uses a short-lived signed URL to a private bucket.
4. Server inference is provider-neutral. The Local Agent defaults to Faster-Whisper and supports an explicitly configured local whisper.cpp CLI provider for batch jobs; live transcription currently requires Faster-Whisper.
5. Long-running transcription is asynchronous and represented by a stable job ID.
6. Transcripts, timestamped segments, speaker attribution, and generated meeting notes are persisted separately.
7. API errors use stable machine-readable codes.

## Endpoints

| Method | Path | Purpose |
|---|---|---|
| GET | `/health/live` | Process liveness |
| GET | `/health/ready` | Application readiness |
| GET | `/api/v1/meta` | API identity and capabilities |
| GET | `/api/v1/providers` | Provider capability discovery |
| GET | `/api/v1/me` | Verified caller identity |
| POST | `/api/v1/transcriptions/upload` | Create job and signed audio-upload URL |
| POST | `/api/v1/transcriptions/{job_id}/complete-upload` | Verify object exists and enqueue job |
| GET | `/api/v1/transcriptions/{job_id}` | Read an owner-scoped job |
| POST | `/api/v1/transcriptions/{job_id}/cancel` | Cancel upload-pending or queued job |
| POST | `/api/v1/meetings/sync` | Idempotently sync an Android offline transcript |
| GET | `/api/v1/meetings/{meeting_id}` | Read meeting, transcript, segments and speakers |
| POST | `/api/v1/meetings/{meeting_id}/notes` | Queue structured meeting-notes generation (HTTP 202) |
| GET | `/api/v1/meetings/{meeting_id}/notes/status` | Read latest meeting-notes job status |
| GET | `/api/v1/meetings/{meeting_id}/notes/jobs/{job_id}` | Poll an owner-scoped meeting-notes job |
| GET | `/api/v1/meetings/{meeting_id}/notes` | Retrieve latest persisted meeting notes |

## Current assistant, workflow and executive intelligence endpoints

The following routes are implemented in the API source and are grouped by router. They are authenticated and owner-scoped unless explicitly described otherwise. Exact request/response schemas remain owned by the API repository's OpenAPI document and app/schemas/.

| Router group | Route family | Purpose |
|---|---|---|
| Assistant jobs | POST /api/v1/assistant/jobs, GET /api/v1/assistant/jobs/{job_id} | Queue and poll durable local-model Q&A/analysis jobs |
| Assistant analysis | POST /api/v1/assistant/analyze | Analyze selected meeting context, including unanswered questions and potential contradictions with evidence references |
| Assistant indexing | POST /api/v1/assistant/index | Queue assistant evidence indexing |
| Selected-meeting reports | POST /api/v1/assistant/reports | Generate evidence-grounded reports from 1–20 selected meetings |
| Saved assistant answers | GET/POST /api/v1/assistant/answers | List and persist owner-scoped answers and citations |
| Workflow actions | GET/POST /api/v1/workflows/actions | List and create governed actions |
| Workflow approvals | GET /api/v1/workflows/approvals, POST /api/v1/workflows/approvals/{approval_id}/decision | Review and decide approval requests |
| Workflow control plane | GET /api/v1/workflows/my-actions, GET /api/v1/workflows/audit | Unified My Actions dashboard and audit history |
| Action lifecycle | GET /api/v1/workflows/actions/{action_id}/attempts, POST /api/v1/workflows/actions/{action_id}/rollback | Inspect attempts and request rollback |
| Commitments | /api/v1/commitments | List, review, carry forward, close commitments and inspect events |
| Agents | GET /api/v1/agents, POST /api/v1/agents/{agent_name}/run | Discover and invoke registered agents |
| Notifications | /api/v1/notifications | List/update notifications, preferences and push subscriptions |
| Integrations | /api/v1/integrations/providers, /api/v1/integrations/webhooks | Discover providers and manage owner-scoped webhooks |
| Calendar | GET /api/v1/calendar/ics | Export calendar entries as ICS |
| Executive memory | /api/v1/executive-memory | Search, brief, export and manage entities, decisions, observations, relationships and timeline |
| Meeting library | /api/v1/library | Manage preferences, folders, tags, meeting search, clips, marks, human notes and action items |
| Location intelligence | /api/v1/locations | Manage location preferences, consent, snapshots, venues, events, map views and travel timeline |
| MCP | POST /api/v1/mcp | Authenticated MCP request entry point |

The list is a route-family index, not a substitute for generated OpenAPI. Verify exact methods, request bodies and response schemas against the API repository before client integration.

### Assistant analysis evidence fields

The selected-meeting analysis response retains the backward-compatible string arrays `unanswered_questions` and `contradictions`, and can additionally return structured evidence:

- `unanswered_question_evidence`: items with `text` and `evidence_ids`; each item must reference at least one evidence ID present in the selected meeting context.
- `contradiction_evidence`: items with `text` and `evidence_ids`; each item must reference at least two distinct evidence IDs present in the selected meeting context.
- Unknown or malformed evidence references are discarded by API validation. The model is instructed not to emit a structured item when it cannot ground the finding.

Clients should preserve the legacy strings for compatibility and use structured evidence IDs for per-finding evidence navigation when supported. The active prompt version is `phase3-grounded-qa-v3`.


## Local Agent task broker (machine-to-API contract)

The Windows Local Agent is not a public client. It authenticates with `X-Local-Agent-Token` and uses `GET /api/v1/local-worker/health`, `POST /api/v1/local-worker/claim`, `POST /api/v1/local-worker/heartbeat`, `POST /api/v1/local-worker/complete`, `POST /api/v1/local-worker/fail`, and `POST /api/v1/local-worker/status`. Claim responses contain only the local inference payload and an expiring signed audio URL. The API validates worker leases and persists all state transitions. `FEATURE_SHARED_GPU_TRANSCRIPTION_ENABLED` gates batch claims; `FEATURE_LIVE_TRANSCRIPTION_ENABLED` gates live-chunk claims. The dedicated token is stored only in API and owner-controlled Local Agent configuration; never in client apps or this public repository.

## Authentication and ownership

All meeting and transcription endpoints require `Authorization: Bearer <Supabase access token>`. The API verifies signature, issuer, audience, expiry, and subject. The service-role key is server-side only. API reads and writes are owner-scoped. RLS remains enabled.

## W0.7 / M2.0 — shared asynchronous meeting notes

Meeting notes are an explicit action from either Android or web. `POST /api/v1/meetings/{meeting_id}/notes` validates the owner-scoped meeting and transcript, then creates or reuses a durable row in `meeting_notes_jobs` and returns HTTP 202 with a job ID and status. When notes already exist, the default request returns the existing artifact rather than creating a duplicate. Pass `{"regenerate": true}` to explicitly request a fresh generation.

Clients poll `GET /api/v1/meetings/{meeting_id}/notes/jobs/{job_id}` or query `GET /api/v1/meetings/{meeting_id}/notes/status`. Once the job is succeeded, clients retrieve the shared artifact through `GET /api/v1/meetings/{meeting_id}/notes`. Both applications therefore read the same persisted `meeting_artifacts` record. A notes job is completed in the same database transaction that writes its artifact; a succeeded job cannot be visible before the notes have been saved.

The Vercel API does not call back into a workstation or hold a synchronous request open to an LLM. Meeting-notes and assistant Q&A remain API-owned local-model workflows, executed by the separate API-side worker runner against the local OpenAI-compatible Ollama endpoint. The API creates and owns durable jobs, leases, heartbeats, bounded retries and result persistence. These workflows are separate from the Windows Local Agent, which now handles only local Whisper inference and optional diarization through the dedicated Local Agent task broker.

For this Windows/WSL2 setup, the API repository's separate local-model worker runner connects to Ollama running on Windows through a private relay bound to the WSL host-gateway interface. Ollama itself remains on Windows localhost. No Cloudflare tunnel, public model endpoint, or inbound internet port is needed. The default model is `qwen2.5:7b`; it must already be installed in Ollama. This runner is API-owned notes/assistant processing, not the Windows Local Agent.

Generated fields: title, executive summary, key points, decisions, action items (owner and due date remain null unless explicit), open questions, participants. Evidence timestamps are included when supported by transcript segments. The service does not invent decisions, owners, or deadlines. Long meetings are summarized in bounded transcript windows rather than silently truncated. `MEETING_NOTES_CHUNK_CHARS` controls each window (default 16,000 characters), `MEETING_NOTES_MAX_CHUNKS` caps model calls (default 40), and `MEETING_NOTES_MAX_TRANSCRIPT_CHARS` sets the overall input ceiling (default 640,000 characters). Timestamped segments keep their original start times and speaker IDs. Partial outputs are merged with duplicate evidence removed.

## W0.8 — speaker diarization

Speaker diarization is optional and disabled by default. Enable with `DIARIZATION_ENABLED=true`, install `pip install -e ".[diarization]"`, and configure `DIARIZATION_HF_TOKEN` with access to the selected gated Hugging Face model. Default model: `pyannote/speaker-diarization-3.1`. Configure `DIARIZATION_DEVICE=cpu` for the conservative default or `cuda` after validating GPU memory. Optional minimum/maximum speaker counts can constrain the pipeline.

The worker diarizes the same temporary audio file after ASR, maps diarization turns to Whisper timestamped segments using temporal overlap, and persists `speaker_id` on each segment plus a speaker roster with speaking duration. Labels are anonymous (Speaker 1, Speaker 2, ...), not real-world identity claims. The diarization model/provider is stored with the transcript. If diarization is disabled, the transcript path remains unchanged and all speaker fields are empty/null.

The pyannote model may require accepting its model terms on Hugging Face. A token and model access are required; no token is committed to the repository. GPU diarization can increase VRAM use; CPU is the safe default for a single-GPU workstation running ASR. Run a real multi-speaker sample before choosing CUDA.

## W0.5 — private audio and GPU inference

Client requests an upload session, uploads directly to a private Supabase Storage bucket using a short-lived signed URL, then completes the upload. The worker downloads audio and runs faster-whisper. Provision the private bucket with `python -m app.storage.setup`. Default ASR model is `medium`, CUDA, `int8_float16` as a starting configuration for the current RTX 3070-class GPU. Validate actual VRAM and throughput with representative recordings.

## P0-01 / P0-02 — live transcription beta

Live capture is an Android beta path that is separate from the final full-recording transcription:

1. Android creates an owner-scoped row in `public.live_sessions` through the Supabase Data API.
2. The capture service encodes 16 kHz mono AAC and emits approximately 30-second ADTS chunks. Paused time is excluded from timestamps.
3. Each chunk is uploaded with the signed-in user's JWT to the private `meeting-audio` bucket under `live/{owner_id}/{session_id}/{chunk_index}.aac`.
4. Android inserts the matching `public.live_chunks` row. The insert policy verifies the caller owns the session, the session is recording, the object path matches the caller/session/chunk, and the initial queue state is valid.
5. The API's Local Agent broker claims chunks through the server-side `claim_live_chunk` repository/RPC, returns a signed audio URL, and validates lease heartbeat/completion/failure calls from the Windows Local Agent.
6. The live-chunk worker reuses the Faster-Whisper processor, supplies the previous successful chunk as prompt context, and writes provisional text/segments through `rpc/complete_live_chunk`. Failures use `rpc/fail_live_chunk` with bounded retries.
7. Android polls completed chunk rows and displays provisional text. The full recording is still processed through the normal transcription path; live text is not the final transcript of record.

The local worker scheduler checks queues in strict priority order: live chunks, interactive meeting Q&A, meeting notes, then batch transcription. Model work is serialized through a single GPU semaphore in this process; it does not preempt an active inference task.

**Retention caveat:** P0-19 now has an opt-in server-side cleanup worker. It is disabled by default. When enabled, it deletes chunk audio for closed sessions whose chunks are all terminal after LIVE_CHUNK_RETENTION_HOURS, and removes old objects under the live Storage prefix that have no matching chunk row after LIVE_CHUNK_ORPHAN_RETENTION_HOURS. Proposed defaults are 24 hours, pending owner approval. No live-audio objects have been deleted by this implementation. The current schema does not link a session to the final full-transcript record; eligibility is closed session + terminal chunks + grace period.

## P0-09 — structured API errors

All API errors include an X-Request-ID response header and a backward-compatible JSON envelope:

```json
{
  "detail": "Human-readable message",
  "error": {
    "code": "HTTP_409",
    "message": "Human-readable message",
    "retryable": false
  },
  "request_id": "correlation-id"
}
```

- HTTP errors use a stable HTTP_<status> code unless the endpoint supplies an explicit code.
- Validation errors use VALIDATION_ERROR, are non-retryable, and omit raw input values.
- Unhandled server errors use INTERNAL_SERVER_ERROR, return a generic client message, and log the request ID for server-side correlation.
- Existing detail is preserved so current Android/Web/iOS clients remain compatible while they adopt the structured fields.

## P0-15 — release feature flags

GET /api/v1/features returns the current release switches:

- live_transcription
- shared_gpu_transcription
- meeting_notes
- meeting_assistant
- cloud_inference

Flags are controlled by environment variables. Notes and assistant are reported unavailable when the configured local inference endpoint is absent; assistant additionally requires an explicit owner ID. Cloud inference defaults to disabled. Clients should fail closed when a flag cannot be loaded and should not infer availability from a local UI toggle alone.

## W0.6 — Android offline sync

Android can continue transcribing locally. It sends final transcript text with a stable `client_event_id` to `POST /api/v1/meetings/sync`; retries return the original meeting/transcript IDs. Audio stays on the phone unless separately uploaded.

## Configuration and safety

- `JOB_STORE_BACKEND=disabled` is the safe default; `supabase` enables durable storage.
- `WHISPER_MODEL_SIZE=medium`, `WHISPER_DEVICE=cuda`, `WHISPER_COMPUTE_TYPE=int8_float16`.
- `DIARIZATION_ENABLED=false` by default.
- `MEETING_NOTES_BASE_URL` is configured privately by the local worker launcher; the hosted API only enqueues notes jobs.
- Keep Supabase service-role keys and Hugging Face tokens in worker-only secrets. Never include them in Android/browser builds.
- The M2.0 notes-queue migration is included in this branch and has been applied to the dedicated Whisper Supabase project for validation. The API and web changes remain on feature branches pending review and deployment.


## Phase 6 — contextual and location intelligence (V2.3)

All routes require a verified Supabase bearer token. The API derives `owner_id` from the verified JWT; clients cannot submit an owner identity.

| Method | Path | Purpose |
|---|---|---|
| GET | `/api/v1/locations/preferences` | Read global location and exact-precision consent |
| GET | `/api/v1/locations/meetings` | List owner-scoped meetings for the location workspace picker |
| GET | `/api/v1/locations/meetings/{meeting_id}/consent` | Read the current per-meeting consent state |
| PATCH | `/api/v1/locations/preferences` | Enable/disable global location; exact precision is a separate opt-in |
| PUT | `/api/v1/locations/meetings/{meeting_id}/consent` | Grant or revoke per-meeting consent |
| POST | `/api/v1/locations/meetings/{meeting_id}/snapshots` | Idempotently upsert one start/end snapshot |
| GET | `/api/v1/locations/meetings/{meeting_id}/snapshots` | Read snapshots for one meeting |
| GET | `/api/v1/locations/search` | Search by venue, meeting title, date, entity, or radius |
| POST | `/api/v1/locations/snapshots/{snapshot_id}/associations` | Explicitly associate a snapshot with an account or project |
| DELETE | `/api/v1/locations/snapshots/{snapshot_id}/associations/{entity_id}` | Remove one explicit association |
| GET | `/api/v1/locations/briefings/{entity_id}` | Return consented locations explicitly associated with an account/project |
| GET | `/api/v1/locations/travel-timeline` | Chronological start/end snapshots with straight-line distances |
| GET | `/api/v1/locations/export` | Export location preferences, consent, snapshots, links and consent events |
| DELETE | `/api/v1/locations/snapshots/{snapshot_id}` | Delete one location snapshot |
| DELETE | `/api/v1/locations/meetings/{meeting_id}` | Delete only location data for one meeting |
| DELETE | `/api/v1/locations` | Delete all location data without deleting meetings, transcripts or recordings |

### Privacy and data rules

- Global location tagging is disabled until the owner explicitly enables it.
- Every meeting needs its own active consent. Disabling global location revokes all meeting consents; re-enabling global location does not restore them.
- Exact precision is disabled by default and requires both global and per-meeting exact consent.
- Approximate coordinates are rounded to three decimal places before persistence and checked again by a database constraint.
- A snapshot is only a user-triggered start/end event. The API has no background tracking or continuous location ingestion.
- Venue labels may be entered manually. No reverse geocoding or third-party venue lookup occurs in this API.
- Account associations use the existing `memory_entities.entity_type='account'`; project associations use `entity_type='project'`. Associations are explicit and never inferred from proximity.
- Location-aware meeting preparation includes only explicitly associated locations while global and meeting consent are active. No sensitive inference is generated.
- The travel timeline reports straight-line distance between consecutive captured points; it is not a road route or an estimate of actual travel.
- Location tables have owner-scoped RLS, composite owner/meeting/entity foreign keys, and service-role-only API writes. The API derives the owner from JWT claims and never accepts owner_id from the request body.
- Location export and deletion operate only on the location tables. Deleting location metadata does not delete the source meeting, transcript, notes, decisions, commitments or audio.
- No exact GPS permission is requested by the API; mobile clients must request foreground location only after explicit user action.

The database migrations are `20261129171303_p6_location_intelligence.sql`, `20261129172306_p6_location_integrity_guards.sql`, `20261129172327_p6_location_fk_indexes.sql`, and `20261129172352_p6_location_consent_guard.sql`. The location search RPC is SECURITY INVOKER and executable only by the server-side service role.
