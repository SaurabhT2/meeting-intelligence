# P0-14 — Privacy disclosure and consent audit

Audit date: 2 December 2026

## Current status

**P0-14 is close to closure but remains Partial until the iOS automatic-summary copy change in PR #13 passes CI and merges.** Point-of-upload consent exists in Android, Web and iOS; transcript-to-notes processing confirmation is now present on all three clients. Retention wording remains configuration-dependent and must not promise a fixed duration while P0-19 cleanup acceptance is incomplete.

## Client evidence

### iOS — `meeting-intelligence-ios`

- **Original audio upload:** `Views/RecordingView.swift` presents `showingUploadConsent` before `uploadCompletedRecording()`. The alert states that original audio leaves the iPhone, is uploaded to the private Meeting Intelligence workspace for the configured GPU worker, and transcript/meeting metadata are stored in the workspace.
- **Manual notes generation:** iOS PR #11 merged as `af80f14`. `Views/MeetingDetailView.swift` asks for confirmation before generating or regenerating notes and discloses transcript text transfer to the configured notes inference endpoint. Pre-merge CI run `46856091495` and post-merge main CI run `46858451877` passed.
- **Automatic notes:** `Views/WorkspaceView.swift` has an explicit opt-in toggle. The revised copy now states that transcript text is sent to the configured notes inference endpoint and that endpoint location/retention depend on workspace configuration. PR #13 is open; CI run `46865977606` is queued. Do not mark P0-14 Implemented until this change passes and merges.

### Android — `meeting-intelligence-android`

- **Original audio upload:** `MainActivity.kt`'s `TranscribeContent` presents `showCloudConsent` before invoking `onCloudTranscribe`. It states that original audio is uploaded to the private workspace for the configured GPU worker and that transcript/meeting metadata are stored there.
- **Live chunks:** the recording UI labels live transcript as beta and explicitly says it sends 30-second pieces to the PC while recording; the full transcript still follows.
- **Manual notes generation:** Android PR #14 merged as `0b54275`. The history action requires confirmation and discloses transcript text/template transfer to the configured notes inference endpoint, with location/retention determined by workspace configuration. CI run `46864816390` passed Android build, unit tests and lint.

### Web — `meeting-intelligence-web`

- **Original audio upload:** `src/app/page.tsx` requires the upload-consent checkbox before `uploadAudio` proceeds. The copy states that original audio leaves the device for the private workspace/GPU worker and that transcript/meeting metadata are stored there. The handler also fails closed if consent is absent.
- **Manual notes generation:** Web PR #26 merged as `76f0d78`. Generating or regenerating notes now requires confirmation and discloses that transcript text and the selected template go to the configured notes inference endpoint; endpoint location/retention depend on workspace configuration. CI run `46864878290` passed Web lint/typecheck/build and Playwright browser acceptance.
- Web does not expose live-chunk streaming; browser-recorded audio is staged locally and uploaded only after the same upload-consent checkbox is selected.

## Retention and policy wording

- Do not promise a fixed deletion or retention duration unless it is approved and enforced.
- Current client wording describes endpoint/workspace-configured retention rather than claiming a guaranteed duration.
- P0-19 now has an owner-validated final-transcript marker path merged in API PR #18 (`a0ebe91`) and Android PR #13 (`184c311`). The 24-hour retention/terminal-chunk gate and production runtime acceptance are still open; cleanup remains disabled.
- P0-14 disclosure acceptance and P0-19 enforcement acceptance are related but separate feature gates.

## Acceptance matrix

| Surface | Required disclosure | Current evidence |
|---|---|---|
| Android Shared GPU upload | Explicit pre-upload consent, private destination and GPU processing | Present in `TranscribeContent`; upload action is gated by confirmation |
| Android live chunks | 30-second chunks leave device during recording and are processed by PC worker | Explicit beta copy present in recording UI |
| Android notes | Transcript/template sent to configured notes endpoint | PR #14 merged; CI passed |
| Web upload | Explicit consent before original audio transfer | Checkbox and handler guard present |
| Web notes | Transcript/template sent to configured notes endpoint | PR #26 merged; CI passed |
| iOS upload | Explicit consent before original audio transfer | Alert in `RecordingView.swift` |
| iOS manual notes | Transcript text sent to configured notes endpoint | PR #11 merged; post-merge CI passed |
| iOS automatic notes | Opt-in copy describes transcript transfer and workspace-controlled retention | PR #13 pending CI/merge |
| All clients | No unsupported fixed retention promise | Copy is configuration-dependent; P0-19 cleanup remains gated |

## Closure criteria

1. Merge iOS PR #13 after successful Xcode CI.
2. Keep upload and notes consent gates intact across all clients.
3. Keep retention language configuration-dependent until P0-19's 24-hour retention and terminal-chunk acceptance is complete.
4. Refresh this matrix and the parity scorecard after PR #13 merges.

No repository settings, hosted database policies or production deployments were changed during this audit.
