# Security and Compliance Register

This consolidated register combines the privacy disclosure audit and the authentication/isolation/RLS assessment. Feature-level implementation status remains governed by [master-engineering-tracker.csv](master-engineering-tracker.csv).

# P0-14 — Privacy disclosure and consent audit

Audit date: 2 December 2026

## Current status

**P0-14 is Implemented.** Point-of-upload consent exists in Android, Web and iOS; manual and automatic transcript-to-notes processing disclosures are present on all three clients. Retention wording remains configuration-dependent and does not promise a fixed duration while P0-19 cleanup acceptance is incomplete.

## Client evidence

### iOS — `meeting-intelligence-ios`

- **Original audio upload:** `Views/RecordingView.swift` presents `showingUploadConsent` before `uploadCompletedRecording()`. The alert states that original audio leaves the iPhone, is uploaded to the private Meeting Intelligence workspace for the configured GPU worker, and transcript/meeting metadata are stored in the workspace.
- **Manual notes generation:** iOS PR #11 merged as `af80f14`. `Views/MeetingDetailView.swift` asks for confirmation before generating or regenerating notes and discloses transcript text transfer to the configured notes inference endpoint. Pre-merge CI run `46856091495` and post-merge main CI run `46858451877` passed.
- **Automatic notes:** `Views/WorkspaceView.swift` has an explicit opt-in toggle. PR #13 merged as `d53b520`; CI run `46865977606` passed. The copy states that transcript text is sent to the configured notes inference endpoint and endpoint location/retention depend on workspace configuration.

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
| iOS automatic notes | Opt-in copy describes transcript transfer and workspace-controlled retention | PR #13 merged as `d53b520`; CI passed |
| All clients | No unsupported fixed retention promise | Copy is configuration-dependent; P0-19 cleanup remains gated |

## Closure criteria

P0-14 implementation and configured CI acceptance are complete. Keep upload and notes consent gates intact across all clients. Keep retention language configuration-dependent until P0-19's 24-hour retention and terminal-chunk acceptance is complete. Refresh this matrix if processing or retention behavior changes.

No repository settings, hosted database policies or production deployments were changed during this audit.


---

# P1-28 — Authentication, isolation, encryption and RLS assessment

Audit date: 2 December 2026

## Current status

**P1-28 remains Partial.** The live Whisper Supabase project has a strong baseline for public-schema RLS, private audio storage and device session protection. The audit also found one Auth hardening setting that remains disabled. Broader adversarial cross-owner coverage and provider-level at-rest encryption verification are not yet complete.

## Live Supabase metadata checks

Read-only inspection was performed against the active `Whisper` project. No schema, policy, auth or storage settings were changed.

| Check | Observed result | Assessment |
|---|---|---|
| Public tables with RLS | 55 of 55 enabled | Pass |
| Public tables with RLS disabled | 0 | Pass |
| Direct `anon` SELECT grants on public tables | None observed | Pass |
| `meeting-audio` Storage bucket | `public = false` | Pass |
| Worker/internal tables without policies | 4 tables; no direct `anon` or `authenticated` CRUD grants; `service_role` has CRUD | Expected service-only pattern; keep service credentials server-side |

The four RLS-enabled, no-policy service tables are:

- `meeting_assistant_chunks`
- `meeting_assistant_jobs`
- `meeting_notes_jobs`
- `worker_heartbeats`

They are not directly accessible to `anon` or `authenticated`; the service role is the intended access path. Do not add client-facing policies unless a demonstrated client access requirement exists.

## Supabase Security Advisor

- **INFO — RLS enabled, no policy:** reported for the four service-only tables above. This aligns with their absence of direct `anon`/`authenticated` table grants.
- **WARN — leaked password protection disabled:** Supabase Auth's compromised-password protection is currently disabled. Enabling it can affect password-based sign-in; this setting has not been changed.

## Client-side session protection

- **Android:** `SecureSessionStore` encrypts serialized session tokens with `KeystoreBox`, backed by Android Keystore.
- **iOS:** `SessionStore` stores the encoded session in Keychain with `kSecAttrAccessibleAfterFirstUnlockThisDeviceOnly`.
- **Audio storage:** iOS recording files use app-private Application Support storage, are excluded from backup and receive file protection. The Supabase `meeting-audio` bucket is private.
- **Service credentials:** Android, iOS and Web use publishable/client credentials; service-role operations remain server-side.

These source checks establish client session-storage controls and private-bucket configuration. They do not independently prove the cloud provider's underlying database/storage encryption-at-rest configuration or key-management posture.

## CI and adversarial isolation evidence

- API PR #17 added per-meeting Q&A owner-isolation regression coverage and merged as `7d5fd0c`.
- API PR #19 added foreign-owner negative tests for assistant jobs, vector chunks and saved answers; merged as `c6e1308`.
- API CI run `46865437591` passed Quality/tests, Web browser acceptance, local Supabase Phase 0 security acceptance and P6 location acceptance.
- API PR #18 added owner-validated final-transcript marker checks and its local Supabase Phase 0 security acceptance passed in run `46863472988`.

## Remaining closure work

1. Obtain owner approval before enabling Supabase Auth leaked-password protection.
2. Expand two-owner RLS tests across the remaining user-owned public tables and Storage object paths, including update/owner-reassignment attempts.
3. Independently verify provider-level database and Storage encryption-at-rest and key-management settings.
4. Run authenticated device/browser acceptance with two distinct test identities.
5. Re-run Security Advisor after any approved Auth or policy change.

No production schema or policy mutation was performed during this audit. P1-28 must remain Partial until the remaining security controls and adversarial acceptance are evidenced.
