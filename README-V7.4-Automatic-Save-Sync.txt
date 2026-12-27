V7.4 TEST PLAN – AUTOMATIC SAVE & SYNC

TEST ONLY WITH SYNC TEST FACTORY.

A. LOCAL AUTO-SAVE
1. Open the demo audit on mobile.
2. Change a harmless answer and add a remark. Do not press Save Now.
3. Wait 2–3 seconds. Confirm the page reports the local save.
4. Reload the page only after confirming the local save; verify the edit remains.

B. AUTOMATIC CLOUD UPLOAD
1. Confirm Google sign-in and V7_App_Data setup.
2. Ensure the demo audit has a known shared baseline.
3. Make one harmless edit and wait 30 seconds after the last change.
4. Confirm cloud status changes to AUTOMATIC SYNC / SYNCED TO CLOUD and a new snapshot appears in Find cloud backups.
5. Repeat on the laptop.

C. AUTOMATIC CLOUD PULL
1. Make and auto-sync an edit on mobile.
2. On laptop, open the app, sign in, and reconnect Drive if needed.
3. Confirm the app checks the active audit and safely retrieves the newer cloud version only when laptop has no local changes since baseline.
4. Verify the edit appears.

D. CONFLICT PROTECTION
1. Start both devices from the same shared baseline.
2. Make different edits on both devices before either syncs.
3. Let one device upload after the 30-second delay.
4. Trigger sync on the other device. Expected: CONFLICT; no upload or restore; both local versions preserved.
5. Export both versions before manual resolution.

E. OFFLINE RETRY
1. Turn off internet on the mobile device.
2. Make and save a harmless edit. Confirm local save.
3. Restore internet and keep the app open. Confirm it retries after connectivity returns or after the next saved change.

PASS CRITERIA
- Local saving succeeds without pressing Save Now.
- Cloud upload begins after the 30-second quiet period.
- A newer cloud version is pulled only if local version is unchanged since baseline.
- Simultaneous edits always stop with CONFLICT; no automatic overwrite.
- Evidence remains available on both devices after sync.

Do not use live factory audit data until all sections pass.


V7.4.1 SAFETY CORRECTION
- Drive connection test now only locates V7_App_Data and creates/reads/deletes a temporary test file. It does not start Sync Now.
- Google sign-in may start a safe comparison only after a previously authorised app folder is reconnected.
- Safe comparison restores a cloud snapshot automatically only when the local version matches its shared baseline and has no local dirty marker. If both sides changed, it reports CONFLICT and performs no upload or restore.
- Manual Restore from the cloud backup list still asks for confirmation.
- Automatic local save and 30-second debounced cloud upload remain.
- Keep using SYNC TEST FACTORY until all two-device tests pass. Export both device versions before deployment.
