# Beta QA traceability remediation — stale mappings

**Audit date:** 8 December 2026  
**Scope:** Test catalogue repair only. No product implementation or feature behavior changed.

## Decision

All 19 `REMAP_REQUIRED` records were inspected against the current Android/API `main` test trees. Seventeen reference test files that no longer exist on current `main`; two have at least one extant path but still need method/behavior-level confirmation. The old method names must not be treated as executed evidence.

**No row was promoted to `FILE_PATHS_PRESENT_ON_MAIN` in this pass.** This is deliberate: several similarly named current tests cover only a subset of the expected behavior. A path that exists is not proof that it covers the scenario.

## Case-by-case assessment

| Case ID | Feature | Current-main candidate evidence | Audit decision |
|---|---|---|---|
| AND-P0-01-005 | P0-01 live transcription | `RecordingStateTest.kt` covers monotonic elapsed time and paused-time exclusion; it does not test recorder/service start-pause-resume-stop lifecycle | Keep REMAP_REQUIRED; add lifecycle/device test |
| AND-P0-01-006 | P0-01 live transcription | No current `RecordingLifecycleTest.kt`; state tests do not prove rapid UI start/stop creates one recorder/session | Keep REMAP_REQUIRED |
| AND-P1-01-003 | P1-01 native recording | `RecordingStateTest.kt` partially covers paused-time accounting, not meeting persistence or same-recorder resume | Keep REMAP_REQUIRED |
| AND-P1-01-004 | P1-01 native recording | No current lifecycle test proves MediaRecorder file finalization while paused | Keep REMAP_REQUIRED |
| AND-P1-01-008 | P1-01 native recording | Current state test covers paused-time accounting, not rapid device pause/resume and audio continuity | Keep REMAP_REQUIRED |
| AND-P1-02-001 | P1-02 audio import | Old `MediaUtilsTest.kt` is absent; no current focused provider-URI/file-format import test was found | Keep REMAP_REQUIRED |
| AND-P1-02-002 | P1-02 audio import | Old `RecordingImportValidationTest.kt` is absent; no current zero-byte import validation test was found | Keep REMAP_REQUIRED |
| AND-P1-02-004 | P1-02 audio import | Old `MediaUtilsTest.kt` is absent; current source does not have a current-main test proving provider MIME precedence/content validation | Keep REMAP_REQUIRED |
| AND-P2-37-003 | P2-37 My Actions reminders | Old `ActionRemindersTimeTest.kt` is absent; no current-main test proves local reminder scheduling, timezone/DST and WorkManager delivery | Keep REMAP_REQUIRED |
| AND-P0-01-101 | P0-01 recorder lifecycle | Current `RecordingStateTest.kt` does not test idempotent recorder start/pause/resume/stop | Keep REMAP_REQUIRED |
| AND-P0-01-102 | P0-01 recorder lifecycle | No current-main test for pause-before-start and resume-after-stop no-op behavior | Keep REMAP_REQUIRED |
| AND-P0-01-103 | P0-01 recorder lifecycle | No current-main test for double-stop finalization and one-time file publication | Keep REMAP_REQUIRED |
| AND-P0-01-104 | P0-01 recorder lifecycle | No current-main test for one-time consumption of a completed recording | Keep REMAP_REQUIRED |
| AND-P0-01-105 | P0-01 recorder lifecycle | No current-main test for recorder-start exception and retry | Keep REMAP_REQUIRED |
| AND-P0-01-106 | P0-01 recorder lifecycle | No current-main test for failed/too-short finalization and cleanup | Keep REMAP_REQUIRED |
| AND-P0-05-101 | P0-05 worker state | Current `WorkspaceProgressContractTest.kt` covers queued, processing and succeeded; it does not test unknown future status normalization | Keep REMAP_REQUIRED |
| AND-P1-01-101 | P1-01 native recording | `RecordingPermissionContractTest.kt` covers permission denial, not contention with another real microphone owner | Keep REMAP_REQUIRED |
| AND-P1-02-101 | P1-02 audio import | Current main has no replacement for old MIME/extension test; no content-byte validation test for misleading extension was found | Keep REMAP_REQUIRED |
| AND-P1-04-102 | P1-04 live transcription | Partial candidates exist: Android `AudioProcessingTest.silenceDetection`, API `test_meeting_notes_rejects_empty_transcript`, API `test_answer_abstains_when_model_returns_no_valid_citations`. These do not prove the complete empty-live-session UI/no-summary path | Keep REMAP_REQUIRED; build integrated acceptance |

## Execution prerequisites

- Android emulator/device runner for recorder lifecycle, permission contention, import picker, reminders and real audio.
- Consent-cleared short audio fixtures, including silence and supported/unsupported container/codec cases.
- API test environment for notes/Q&A empty-input behavior.
- For reminder delivery, test notification permission, timezone, WorkManager scheduling and reboot/reschedule behavior.

## Next test-only work

1. Add or restore deterministic JVM tests for recorder state transitions, idempotent start/stop and import validation where current code supports those contracts.
2. Add Android instrumentation tests for document-picker URI handling, recorder service lifecycle, microphone contention and reminder scheduling.
3. Extend worker status contract tests for unknown/future states.
4. Add one integrated no-speech live-session acceptance path that proves no transcript/summary is invented.
5. Run Android/API current-main CI and update each scenario with the exact test path, method, commit SHA and workflow run URL. Keep physical-device gates open until run on devices.

A scenario remains `NOT_RUN` until execution evidence is attached. Test authoring or path mapping alone does not make it verified.
