SOCIAL AUDIT COMPREHENSIVE CHECKLIST – V7 SYNC STAGE 2

WHAT IS INCLUDED
- Existing V7 checklist and Stage 1 Google Drive manual upload, backup listing and restore.
- Sync Now compares the active audit on this device with the newest matching cloud snapshot.
- A per-device shared baseline is stored in this browser's localStorage.
- Local-only changes are uploaded as a NEW snapshot; previous snapshots are preserved.
- Cloud-only changes are offered for restore after confirmation.
- If both local and cloud changed since the baseline, the app reports CONFLICT and does not upload or restore.
- Existing Stage 1 version-1 cloud snapshots remain readable.

IMPORTANT LIMITATIONS / TESTING
- This is a controlled, user-initiated sync prototype for the ACTIVE audit only. It is not background or automatic sync.
- The baseline is stored separately in each browser. A device without a baseline must first restore the intended cloud snapshot or deliberately upload a starting version. Do not force a sync when BASELINE REQUIRED is shown.
- Conflict detection is based on the latest cloud snapshot observed at the time of the check. It is not a server-side transaction or distributed lock; avoid editing/syncing the same audit simultaneously on multiple devices. If another device uploads immediately after the check, a race is possible.
- Conflict resolution is intentionally manual in this stage. Keep both copies and use backup history; do not delete snapshots.
- Test only with SYNC TEST FACTORY and harmless sample evidence first. Do not use sensitive factory/worker data until the full workflow has been tested.
- Google Drive stores the audit snapshot and evidence. Do not put audit data, evidence, OAuth tokens or client secrets in GitHub.
- API key and OAuth Client ID are browser configuration values; access tokens remain memory-only.

DEPLOYMENT
1. Keep V6 unchanged.
2. Extract this ZIP.
3. Upload/replace all files and folders at the ROOT of the V7 test repository.
4. Commit the changes and wait for GitHub Pages to publish.
5. Hard refresh the V7 page (Ctrl+Shift+R). If installed as a PWA, close and reopen it after the service worker updates.
6. Re-enter/save Google connection settings if needed, sign in, select Social_Audit_Sync_Data, and run the folder test if needed.

FIRST STAGE 2 TEST
1. On the device that has the restored SYNC TEST FACTORY audit, click Sync Now. If the local content matches the latest cloud snapshot, it should establish a baseline and report SYNCED.
2. Make one harmless change on Device A, save, then click Sync Now. It should create a new cloud snapshot and report SYNCED TO CLOUD.
3. On Device B, sign in, select the same parent folder, and click Find cloud backups. Restore the latest snapshot. This establishes Device B's baseline.
4. Change one harmless field on Device B and click Sync Now. It should upload a new snapshot.
5. To test conflict protection, make a different harmless change on Device A without syncing, then click Sync Now. Since Device A and cloud both changed from its baseline, it should report CONFLICT and must not overwrite either version.
6. Confirm both snapshots remain in Drive. Do not use real audit data for this test.
