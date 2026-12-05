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
