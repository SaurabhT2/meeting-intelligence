# Windows Local Agent Audio-Capture Feasibility Audit

**Date:** 15 December 2026  
**Repository inspected:** `SaurabhT2/meeting-intelligence-local-agent`, default branch `main`  
**Purpose:** Determine whether the existing Local Agent can provide an attendee-side capture fallback without a paid provider.

## Finding

The current Local Agent is an inference runtime, not an audio acquisition runtime. It can transcribe media files and process live audio chunks after those chunks have already been created and staged by the API. The inspected repository does not contain a Windows microphone or WASAPI loopback capture source.

Do not describe the current Local Agent as capable of capturing Teams/Meet/Zoom desktop audio by itself.

## Inspected code

- `README.md`: defines the Local Agent as machine-dependent inference only (Faster-Whisper, Ollama and optional diarization). It explicitly says the API owns orchestration and data, and the agent has no Supabase credentials.
- `transcription/cli.py`: accepts a local media file path and transcribes it. It does not open an audio input device.
- `transcription/audio_utils.py`: validates and probes existing media files; no acquisition.
- `transcription/device_utils.py`: resolves CUDA/CPU inference settings; unrelated to audio capture devices.
- `worker/live_processor.py`: downloads a pre-existing audio object from the API broker into a temporary file and transcribes one live chunk. It assumes the chunk has already been captured, uploaded and assigned a session/chunk identity.
- `integrations/api/client.py`: communicates with API-owned transcription/live-chunk/Ollama queues. It has no capture-session creation or audio-upload initiation method in the inspected client.
- `worker/queue_worker.py`: generic claim/process/complete lifecycle; it does not acquire media.

The repository root contains transcription, worker, integrations, models and tests modules; no dedicated capture-device module was present in the inspected root structure.

## Consequence for the attendee fallback

A local capture mode is feasible as a separate extension, but it is not a small switch on the existing worker. It requires a new, explicit acquisition subsystem:

1. User-initiated capture session with an obvious active indicator and start/stop controls.
2. Windows audio endpoint selection and explicit permission checks.
3. WASAPI loopback for system output, plus optional microphone capture; keep the two channels distinguishable where practical.
4. A consent confirmation and visible notice before any audio is acquired. Never silently capture or auto-start on meeting detection.
5. Bounded local buffering and chunking, with backpressure and explicit stop behavior.
6. Authenticated API-broker session/chunk upload contracts; the Local Agent must not receive Supabase credentials or write directly to Supabase.
7. Session ownership, timestamps, retry/idempotency and transcript provenance remain API-owned.
8. Existing Local Agent live-chunk queue can then process uploaded chunks through the already implemented Faster-Whisper path.
9. Add explicit privacy controls: local-only buffer option, retention duration, delete/cancel, device failure state, and no background capture after agent restart.

## Recommended implementation boundary

- Keep acquisition in a new `capture/` package in the Windows Local Agent.
- Keep the existing `worker/live_processor.py` as the inference processor. Do not embed WASAPI acquisition inside it.
- Add an API-owned capture-session contract and authenticated upload path before wiring the device source.
- Do not add a browser extension, meeting bot, hidden microphone hook or automatic meeting interception as a workaround.
- Do not enable this until legal/consent wording, UX, OS permissions and end-to-end security acceptance are defined.

## Decision

The Local Agent is a viable zero-incremental-vendor-cost inference endpoint for a future explicit local capture mode, but **it does not currently capture audio**. The implementation effort must include the acquisition source and API session/upload contract. This route avoids Pub/Sub billing exposure but transfers the capture responsibility to the user's Windows device and requires explicit consent.
