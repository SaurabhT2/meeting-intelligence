# P0-14 — Privacy disclosure gap audit

Audit date: 2 December 2026

## Current decision

**P0-14 remains Partial and the parity scorecard remains Red.** The iOS upload and transcript-processing disclosures are not complete or merged to `main`. Do not mark this feature Implemented based on the existing tracker references.

## Evidence checked

### iOS

Repository: `SaurabhT2/meeting-workspace-ios`

- GitHub repository metadata reports `archived: true`; GitHub rejects writes because the repository is read-only.
- `main` currently contains only the repository initialization commit. The implementation inspected is on `feature/phase0-foundation-closure`, 124 commits ahead of `main`, and is not represented by an open PR targeting `main`.
- Current open iOS PRs are #1 (M0 foundation) and #2 (Phase 6 location intelligence). Neither is the claimed P0-14 PR #4. PR #2 targets `feature/phase4-5-executive-memory-agents`; it is unrelated to this privacy gap.
- `Views/RecordingView.swift` (blob `e67639c35896c91f5fcef02bdf9fe841ecc6ad8e`) says audio stays on the iPhone until explicit upload, but the upload button directly calls `store.uploadRecording`; it does not ask for an informed confirmation at the point of upload.
- `Views/MeetingDetailView.swift` (blob `db4093bc778fcfccc712a059718c167f7f16f8c2`) starts notes generation and regeneration without a disclosure that the transcript is sent to the shared notes-processing service.
- The iOS UI does not state a fixed audio/transcript retention period. Do not invent one; the approved retention policy and user-facing wording must be supplied/verified before closure.
- The iOS workflow on the inspected branch is configured to run syntax validation, Info.plist validation and an Xcode simulator build. No fresh run for a P0-14 patch exists because the repository is archived and code writes are blocked.

### Android and Web

The canonical inventory currently records Android per-upload confirmation and transcript-to-notes disclosure, and Web upload-consent and notes-disclosure PR evidence. Those references were not revalidated against current source and CI during this audit. Treat them as historical evidence, not as proof of current cross-client acceptance. Refresh source paths, merged PRs and CI runs before closing P0-14.

### Live-chunk and retention

P0-14 must describe the actual processing path for every client that exposes it:

- Live-chunk capture/upload must disclose that audio chunks leave the device during the live session and are processed by the shared transcription service.
- Non-live upload must disclose the explicit upload destination and transcription processing.
- Transcript-to-notes processing is a separate action and must disclose that transcript text is sent to the notes-processing service.
- Retention language must match the implemented server policy. Do not promise a duration or deletion behavior that is not enforced and evidenced. P0-19 remains Partial; its cleanup gate is not enabled until final-transcript completion is wired to the marker RPC and retention acceptance passes.

## Required closure work

1. Restore write access to the iOS repository (unarchive it only with owner authorization).
2. Add an explicit iOS confirmation immediately before uploading audio. State that audio leaves the device, is stored in the private Meeting Workspace storage and is processed by the shared GPU transcription service.
3. Add a separate confirmation before generating or regenerating notes. State that transcript text is sent to the shared notes-processing service and that notes are saved in the workspace.
4. Publish only retention wording that matches the approved, enforced policy. If no fixed retention period is defined, say so plainly rather than implying a duration.
5. Reconcile Android, Web and iOS disclosures against the live-chunk, upload, transcript-to-notes and retention paths in a single source-of-truth matrix.
6. Run client CI and the relevant consent-flow tests; perform authenticated client acceptance where available. Then merge the iOS change to `main`, refresh the parity scorecard and re-evaluate the critical P0 override.

## Acceptance matrix

| Surface | Required disclosure | Audit result |
|---|---|---|
| Android Shared GPU upload | Explicit upload consent, private destination, transcription processing | Historical tracker evidence exists; source/CI refresh required |
| Android live chunks | Audio leaves device during live capture; shared transcription processing; retention | Not revalidated in this audit |
| Web upload | Explicit upload consent, private destination, transcription processing | Historical tracker evidence exists; source/CI refresh required |
| Web notes | Transcript sent to notes-processing service | Historical tracker evidence exists; source/CI refresh required |
| iOS upload | Point-of-upload confirmation and processing destination | **Gap confirmed** |
| iOS notes | Point-of-action transcript-processing disclosure | **Gap confirmed** |
| All applicable clients | Retention copy matches enforced server policy | **Open; P0-19 dependency** |

## Repository-safety boundary

No repository settings were changed. The iOS repository was not unarchived, no production database was touched, and no Vercel deployment or preview was triggered.
