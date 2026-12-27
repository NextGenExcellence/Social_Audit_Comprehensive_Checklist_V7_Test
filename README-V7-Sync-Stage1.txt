SOCIAL AUDIT COMPREHENSIVE CHECKLIST – V7 SYNC STAGE 1

WHAT THIS STAGE ADDS
- Manual upload of the currently active factory audit to Google Drive.
- Includes checklist form data and all evidence stored for the active audit, including multi-page photo documents.
- Each upload creates a new timestamped JSON snapshot in Social_Audit_Sync_Data/V7_App_Data. Earlier snapshots are not overwritten.
- Lists the latest cloud snapshots and lets the user restore a selected snapshot after a confirmation prompt.
- Restore writes the selected audit and evidence into this browser's IndexedDB and reloads that audit.
- Existing offline/local storage remains the working copy. No background or automatic sync is enabled in this stage.

IMPORTANT SAFETY NOTES
- Keep the existing V6 repository unchanged.
- Deploy this package only to the separate V7 test repository.
- Before restoring a cloud snapshot, export a local backup of the current audit if it must be retained.
- Cloud snapshots contain sensitive factory audit information and evidence. The GitHub Pages source repository is public, but audit data is uploaded only to the signed-in user's Google Drive. Never place audit records, photos, access tokens, or client secrets in the GitHub repository.
- The OAuth access token is held in memory only. It expires; sign in again when required. The app does not store a refresh token.
- The Client ID and API key are browser identifiers. Keep the API key restricted in Google Cloud as configured.
- The Drive scope is drive.file. The app creates/uses app-managed files in V7_App_Data. It does not scan or modify the user's existing audit files outside this app folder.
- This is a manual snapshot/restore stage, not yet conflict-resolving two-way or automatic synchronization.

DEPLOYMENT
1. Extract this ZIP.
2. Upload the CONTENTS of the extracted folder (index.html, sw.js, manifest.webmanifest, icons, and README files) to the root of the separate Social_Audit_Comprehensive_Checklist_V7_Test repository.
3. Commit changes and wait for GitHub Pages to publish.
4. Open the V7 test site and sign in using the same Workspace account.
5. If needed, reselect Social_Audit_Sync_Data using Picker. The V7_App_Data folder is remembered on this browser.
6. Use the manual upload button to create a cloud snapshot of the active audit.
7. Use Find cloud backups on another device, sign in, select the same parent folder if prompted, and restore the chosen snapshot.

TEST PLAN
- First test with a small, non-sensitive test audit and one small evidence file.
- Upload a snapshot and confirm a JSON file appears in V7_App_Data in Drive.
- On a second device/browser, open V7, configure Client ID/API key/project number if needed, sign in, select the same Drive parent folder, and list snapshots.
- Restore the test snapshot and verify form answers and evidence.
- Do not use real sensitive audits until this round-trip test succeeds.

KNOWN LIMITATIONS
- Upload creates a complete JSON snapshot; large evidence collections may exceed browser memory or request limits. Test with small data first.
- This stage does not automatically merge simultaneous edits. Do not edit the same audit on multiple devices concurrently.
- No automatic background sync or offline upload queue is enabled yet.
