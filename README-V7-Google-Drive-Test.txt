SOCIAL AUDIT COMPREHENSIVE CHECKLIST – V7 GOOGLE DRIVE CONNECTION TEST

IMPORTANT
- This is a separate V7 test package based on the supplied V6 ZIP.
- V6 is not changed.
- Existing local audit records and evidence remain in the browser's IndexedDB/localStorage.
- This V7 stage tests Google sign-in, selecting the existing Drive folder, and basic create/read/delete operations.
- It does NOT yet upload or synchronize audit records or evidence.

FILES
- index.html: V6 checklist plus the V7 Google Drive connection test panel.
- sw.js: V7 service-worker cache name to avoid serving the V6 shell cache.
- manifest.webmanifest and icons: retained from V6.

GOOGLE CLOUD VALUES
The app asks for three values locally in the V7 page:
1. OAuth 2.0 Web Client ID
2. Restricted API key
3. Google Cloud project number
These are browser app identifiers, not client secrets. Do not put any client secret or access token in the app.

GOOGLE CLOUD CONFIGURATION EXPECTED
- Google Drive API enabled.
- Google Picker API enabled.
- OAuth client type: Web application.
- Authorized JavaScript origin: https://nextgenexcellence.github.io
- OAuth scope: https://www.googleapis.com/auth/drive.file
- API key website restrictions include:
  https://nextgenexcellence.github.io/*
  https://docs.google.com/*
- API key API restrictions include Google Picker API and Google Drive API.
- OAuth audience: Internal, for the ngexcellence.com Workspace organization.

TEST STEPS
1. Deploy this V7 package to a TEST branch or separate GitHub Pages repository first. Do not overwrite the current V6 production files yet.
2. Open the test site over HTTPS.
3. In the Google Drive Connection – V7 Setup Test panel, enter Client ID, API key and project number.
4. Click Save connection settings on this device.
5. Click Sign in with Google and sign in using the ngexcellence.com account that owns Social_Audit_Sync_Data.
6. Click Select Drive folder and select the existing Social_Audit_Sync_Data folder.
7. Click Test create / read / delete.
8. A V7_App_Data subfolder will be created inside the selected folder if it does not already exist. A temporary JSON test file will be created, read back, then deleted.
9. Confirm the success message. If an error appears, copy the error text for troubleshooting (do not share access tokens or secrets).

DATA SAFETY
- No audit checklist entries or evidence are uploaded in this test stage.
- The temporary test file is deleted after a successful read-back.
- The V7_App_Data folder remains in Drive for the next integration stage.
- Disconnect clears the in-memory access token. The app does not store access tokens or refresh tokens.
- API key and Client ID are stored in local browser storage for convenience. They are not passwords or client secrets.

KNOWN LIMITATION / NEXT STAGE
The drive.file scope grants per-file access. Selecting an existing folder does not automatically grant access to every pre-existing child file. The test creates a dedicated V7_App_Data folder and app-managed files there. Full audit synchronization, evidence upload, conflict handling and restore logic are not enabled until this connection test passes.
