SOCIAL AUDIT COMPREHENSIVE CHECKLIST – V7.4
AUTOMATIC SAVE & SYNC – COMPLETE GITHUB PAGES PACKAGE

WHAT CHANGED IN V7.4
- Checklist responses and text fields continue to save locally automatically while you work.
- After a successful local save, the app waits 30 seconds after the latest edit, then starts Google Drive Sync automatically when online, signed in, and connected to V7_App_Data.
- Repeated edits reset the 30-second timer, so the app uploads the latest saved state rather than creating a snapshot for every keystroke.
- Evidence file uploads and completed camera/photo-document conversions also schedule automatic cloud sync after successful local storage.
- On Google sign-in / Drive setup, the app checks the active audit against the cloud. If the local device has not changed since its shared baseline, a newer cloud copy can be restored automatically.
- If both local and cloud copies changed since the shared baseline, V7.4 blocks the operation and reports CONFLICT. It does not upload or restore either side.
- Offline changes remain saved locally; the app schedules a retry when connectivity returns and after a later successful save.
- Save Now (optional), Sync Now, manual snapshot upload, cloud backup listing, restore, JSON export and the V7.3 conflict-protection logic remain available.

IMPORTANT FIRST-TIME SETUP
1. Deploy the complete package to the existing V7 test repository root.
2. Open the app on each device and sign in to Google.
3. Select the existing Social_Audit_Sync_Data parent folder if prompted.
4. Run Test create/read/delete once on each device to locate/create V7_App_Data.
5. For an audit that has never been backed up to Drive, use Upload active audit + evidence once to establish its first cloud snapshot and shared baseline. This is a one-time initialization per audit/device as needed. Do not use Sync Now to initialize an audit with no baseline.
6. After a baseline exists, successful local saves automatically schedule cloud sync after 30 seconds. You do not need to click Save Now or Sync Now for each edit.

HOW TO USE DURING AN AUDIT
- Work normally. Checklist fields are saved locally automatically (the app writes form data synchronously to browser storage and commits the full audit/evidence to IndexedDB shortly afterwards).
- When Google Drive is connected, the latest successfully saved changes are uploaded after 30 seconds of inactivity.
- Wait for the cloud status message to report SYNCED TO CLOUD / SYNCED before switching devices if you need the other device to receive the latest work immediately.
- On another device, sign in and establish its baseline first. The app checks cloud changes when Drive is connected; you can also press Sync Now to check immediately.
- Do not edit the same audit on two devices at the same time. If both have changed, the app reports CONFLICT and stops. Export both copies and resolve deliberately.
- If offline, continue working. Local saves continue; automatic cloud upload waits until internet is available and the app is active. Keep the page open until the local save status confirms the save.

SAFETY NOTES
- Automatic sync is not guaranteed while the browser/app is closed or suspended by the mobile operating system. Open the app and allow it to reconnect; the app retries when online or after a subsequent save.
- The 30-second delay is a debounce window after the last saved edit, not a promise of continuous background sync.
- Conflict protection is preserved from the tested V7.3 workflow, but V7.4 automatic scheduling is a new change and must be tested on SYNC TEST FACTORY on both devices before any live audit.
- Keep independent JSON backups. Do not clear browser site data/storage. Do not delete cloud snapshots during testing.
- GitHub Pages is public static hosting. Do not place confidential factory audit information in the app until your access/privacy controls are independently validated.

GITHUB DEPLOYMENT
Repository: https://github.com/nextgenexcellence/Social_Audit_Comprehensive_Checklist_V7_Test
Published URL: https://nextgenexcellence.github.io/Social_Audit_Comprehensive_Checklist_V7_Test/
1. Extract the ZIP.
2. Replace all existing repository files with all files from this package, directly in the repository root.
3. Preserve the icons folder.
4. Commit to main and wait for GitHub Pages deployment.
5. Close old app tabs; reopen the published URL. Do not clear site data/storage.

PACKAGE CONTENTS
- index.html – full checklist and local auto-save
- drive-sync.js – isolated Google Drive module with 30-second auto-sync scheduler and guarded conflict checks
- sw.js – updated service-worker cache version
- manifest.webmanifest and icons/
- README files
