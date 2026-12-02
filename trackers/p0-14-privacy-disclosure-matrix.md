# P0-14 — Privacy disclosure gap audit

Audit date: 2 December 2026

## Current decision

**P0-14 remains Partial and the parity scorecard remains Red.** The iOS upload and transcript-processing disclosures are not complete or merged to `main`. Do not mark this feature Implemented based on the existing tracker references.

## Evidence checked

### iOS

Repository: `SaurabhT2/meeting-intelligence-ios`

- The active iOS repository is `meeting-intelligence-ios`; do not use the archived legacy repository `meeting-workspace-ios`.
- PR #11, `P0-14: require consent before transcript notes processing`, merged to `main` as commit `af80f14`.
- The merged `MeetingDetailView` now asks for confirmation before generating or regenerating notes and states that transcript text is sent to the configured notes inference endpoint and generated notes are saved in the workspace.
- Pre-merge iOS CI run `46856091495` passed. No post-merge CI run was returned for the merge commit.
- The point-of-upload confirmation is still not evidenced in the current iOS source audit; inspect the upload action and add an explicit confirmation before sending audio.
- Do not claim a fixed retention period; approved policy and P0-19 enforcement evidence are still required.
### Android and Web

The canonical inventory currently records Android per-upload confirmation and transcript-to-notes disclosure, and Web upload-consent and notes-disclosure PR evidence. Those references were not revalidated against current source and CI during this audit. Treat them as historical evidence, not as proof of current cross-client acceptance. Refresh source paths, merged PRs and CI runs before closing P0-14.

### Live-chunk and retention

P0-14 must describe the actual processing path for every client that exposes it:

- Live-chunk capture/upload must disclose that audio chunks leave the device during the live session and are processed by the shared transcription service.
- Non-live upload must disclose the explicit upload destination and transcription processing.
- Transcript-to-notes processing is a separate action and must disclose that transcript text is sent to the notes-processing service.
- Retention language must match the implemented server policy. Do not promise a duration or deletion behavior that is not enforced and evidenced. P0-19 remains Partial; its cleanup gate is not enabled until final-transcript completion is wired to the marker RPC and retention acceptance passes.

## Required closure work

1. Add an explicit iOS confirmation immediately before uploading audio, using the actual configured storage/transcription destination.
2. Audit Android and Web source and CI for upload, live-chunk and notes-processing confirmations; refresh this matrix with current merged evidence.
3. Publish only retention wording that matches the approved, enforced policy. If no fixed retention period is defined, say so plainly rather than implying a duration.
4. Reconcile Android, Web and iOS disclosures against live-chunk, upload, transcript-to-notes and retention paths.
5. Run client CI and consent-flow tests; perform authenticated client acceptance where available. Then refresh the parity scorecard and re-evaluate the critical P0 override.

## Acceptance matrix

| Surface | Required disclosure | Audit result |
|---|---|---|
| Android Shared GPU upload | Explicit upload consent, private destination, transcription processing | Historical tracker evidence exists; source/CI refresh required |
| Android live chunks | Audio leaves device during live capture; shared transcription processing; retention | Not revalidated in this audit |
| Web upload | Explicit upload consent, private destination, transcription processing | Historical tracker evidence exists; source/CI refresh required |
| Web notes | Transcript sent to notes-processing service | Historical tracker evidence exists; source/CI refresh required |
| iOS upload | Point-of-upload confirmation and processing destination | **Open; not evidenced in current source audit** |
| iOS notes | Point-of-action transcript-processing disclosure | **Merged in PR #11; pre-merge CI passed** |
| All applicable clients | Retention copy matches enforced server policy | **Open; P0-19 dependency** |

## Repository-safety boundary

No repository settings were changed. The iOS repository was not unarchived, no production database was touched, and no Vercel deployment or preview was triggered.
