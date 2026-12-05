# Wave 1 P1-17 and Wave 2 implementation status — 4 December 2026

## P1-17 — full audio playback

Implemented in all three client repositories. CI passed for all three implementation PRs.

| Client | Change | PR | CI | Merge/deploy |
|---|---|---|---|---|
| Android | Secure signed-URL streaming in the existing in-app player | [meeting-intelligence-android #20](https://github.com/SaurabhT2/meeting-intelligence-android/pull/20) | Passed | Open draft; not merged or deployed |
| iOS | Duration-aware playback and seek slider using AVPlayer | [meeting-intelligence-ios #17](https://github.com/SaurabhT2/meeting-intelligence-ios/pull/17) | Passed | Open draft; not merged or deployed |
| Web | Native audio controls and signed-link expiry recovery | [meeting-intelligence-web #28](https://github.com/SaurabhT2/meeting-intelligence-web/pull/28) | Passed | Open draft; not merged or deployed |

The API already provides owner-authenticated short-lived signed audio URLs. Android and iOS refresh the URL by requesting it again; Web presents a recovery message when the current link fails. CI is green, but playback/seek acceptance with real recordings on physical devices and a browser remains outstanding. No production data or deployment was touched.

## Wave 2

| Feature | Implementation | PRs | Remaining acceptance |
|---|---|---|---|
| P1-07 multilingual transcription and language detection | Automatic language detection regression tests for Hindi, Marathi and English; offline WER/language-accuracy benchmark harness | [API #23](https://github.com/SaurabhT2/meeting-intelligence-api/pull/23) | Requires consent-cleared Hindi, Marathi, Hinglish and English audio plus human-reviewed references; benchmark has not been run on real samples |
| P1-08 speaker diarisation | Added overlap-attribution regression test and an RTTM-based DER evaluation harness; optional pyannote adapter and speaker display/correction paths already exist across clients | [API #23](https://github.com/SaurabhT2/meeting-intelligence-api/pull/23) | Requires authorized access to the gated pyannote model and annotated multi-speaker recordings; diarization remains disabled by default |
| P2-13 alternative ASR adapters | Added local whisper.cpp provider behind the registry, worker adapter, opt-in settings and provider contract tests; Faster-Whisper remains default | [API #23](https://github.com/SaurabhT2/meeting-intelligence-api/pull/23) | Requires a local whisper-cli binary/model and real-audio comparison; no model weights or hosted provider are bundled |
| P2-27 completion/failure notifications | Owner-scoped, deduplicated terminal inbox events; retryable failures do not notify; optional FCM HTTP v1 sender; iOS inbox added while Android/Web inboxes already existed | [API #23](https://github.com/SaurabhT2/meeting-intelligence-api/pull/23), [iOS #18](https://github.com/SaurabhT2/meeting-intelligence-ios/pull/18) | API CI run `47353991942` passed after fixing UUID serialization in terminal notification payloads; iOS PR #18 CI run `47332964059` passed. Live FCM requires owner-provided project/service-account credentials, push opt-in and a non-production Android device |

## Latest CI reconciliation

- API PR #23 run `47353991942` passed quality/tests, browser acceptance, local Phase 0 security acceptance and local P6 acceptance after UUID-safe notification serialization.
- iOS notification inbox PR #18 run `47332964059` passed.
- P2-13's local whisper.cpp adapter is implemented and covered by provider contract tests; actual local binary/model execution remains an owner-workstation acceptance gate.
- P2-27 terminal notifications are implemented and tested; authenticated inbox delivery remains a runtime gate.
- P5-12 FCM sender and Android token lifecycle code are implemented; live push remains gated on owner-provided credentials and a non-production device.

## Controls and constraints

- Samvad remains out of scope.
- Faster-Whisper remains the default; whisper.cpp is opt-in and local.
- Pyannote diarization remains disabled by default.
- FCM delivery occurs only when the owner has enabled push and configured credentials.
- No paid inference provider, Vercel preview deployment, production deployment or hosted data mutation was used.
- All implementation PRs remain draft/open; CI passing does not equal merged or production acceptance.

## Outstanding external inputs

1. Consent-cleared multilingual benchmark recordings and reference transcripts.
2. Authorized Hugging Face access and annotated multi-speaker audio for diarization acceptance.
3. A local whisper.cpp executable/model for workstation-level provider comparison.
4. Firebase service-account configuration and a non-production Android device for live push acceptance.
