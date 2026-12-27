SOCIAL AUDIT COMPREHENSIVE CHECKLIST – V7 SYNC STAGE 2.1 – CONFLICT PROTECTION

VERSION LABEL
- The application panel identifies this build as V7 Stage 2.1 – Conflict Protection.
- The service-worker cache name is versioned for Stage 2.1 so browsers can fetch the updated app shell.

WHAT IS INCLUDED
- Existing V7 checklist and Stage 1 Google Drive manual upload, backup listing and restore.
- Sync Now compares the active audit on this device with the newest matching cloud snapshot.
- A per-device shared baseline is stored in this browser's localStorage.
- Local-only changes are uploaded as a NEW snapshot; previous snapshots are preserved.
- Cloud-only changes are offered for restore after confirmation.
- If both local and cloud fingerprints differ from the stored baseline, the sync check reports CONFLICT and does not upload or restore.
- A local input/change marker is used as an additional conservative signal when the form has been edited.
- Restore clears that local dirty marker only after the selected snapshot has been written locally.

IMPORTANT LIMITATIONS
- This is a controlled, user-initiated sync prototype for the ACTIVE audit only. It is not background or automatic sync.
- The baseline and local dirty marker are stored separately in each browser. A device without a baseline must first restore the intended cloud snapshot or deliberately upload a starting version. Do not force a sync when BASELINE REQUIRED is shown.
- Conflict detection is client-side and based on the newest cloud snapshot observed at the time of the check. It is not a server-side transaction or distributed lock; simultaneous uploads can race. Do not edit/sync the same audit simultaneously during normal use.
- The manual Restore button can replace the active local audit after confirmation. Do not use it to resolve a suspected conflict until both versions have been preserved and reviewed.
- Conflict resolution is manual in this build. The app does not merge two edited audits. Keep both cloud snapshots and do not delete either version.
- The previous conflict test demonstrated a restore where a conflict should have been raised. Therefore, Stage 2.1 is still an experimental test build and is NOT approved for real factory audits. The conflict test must be repeated and pass before operational use.
- Test only with SYNC TEST FACTORY and harmless sample evidence.
- Google Drive stores audit snapshots and evidence. Do not put audit data, evidence, OAuth tokens or client secrets in GitHub.
- API key and OAuth Client ID are browser configuration values; access tokens remain memory-only.

DEPLOYMENT
1. Keep V6 unchanged.
2. Extract this ZIP.
3. Upload/replace all files and folders at the ROOT of the V7 test repository.
4. Commit the changes and wait for GitHub Pages to publish.
5. Close existing V7 tabs, reopen the site, then hard refresh (Ctrl+Shift+R). If installed as a PWA, close and reopen it after the service worker updates.
6. Confirm the panel heading says: Google Drive Sync – V7 Stage 2.1 – Conflict Protection.

VALIDATION
1. Use only SYNC TEST FACTORY. Preserve all existing cloud snapshots.
2. Establish the same baseline on both devices by restoring the same chosen cloud snapshot on each device. Run Sync Now on each and verify SYNCED.
3. Make a local edit on Device A and Sync Now; verify a new cloud snapshot is created.
4. Make a different local edit on Device B based on its prior baseline, without syncing it. Run Sync Now on Device B. It MUST report CONFLICT and MUST NOT upload or restore.
5. Verify Device B still shows its own unsynced edit and Device A's cloud snapshot remains in Drive.
6. If the app reports RESTORE SUCCESS, SYNCED, or uploads a new snapshot instead of CONFLICT in step 4, stop testing and report failure. Do not use real audit data.
