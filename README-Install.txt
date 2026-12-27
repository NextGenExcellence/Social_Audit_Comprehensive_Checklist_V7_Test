SOCIAL AUDIT COMPREHENSIVE CHECKLIST – V7.3.0
Complete GitHub Pages deployment package

WHAT IS INCLUDED
- Complete existing Social Audit Comprehensive Checklist interface and question set.
- Existing local/offline audit storage, evidence attachments, camera/photo-document workflow, evidence gallery, response summary, print/PDF controls, and audit manager.
- Google Drive sign-in, folder selection, connection test, manual snapshot upload, cloud backup listing, restore, and guarded Sync Now workflow.
- Google Drive code is now isolated in drive-sync.js, separate from the main checklist script. This prevents a checklist-side runtime exception from silently preventing the cloud controls from registering.
- Capture-phase tap diagnostics provide immediate visible feedback for Find cloud backups and Sync Now.
- Updated service-worker cache version includes drive-sync.js and removes older app-shell caches on activation.

IMPORTANT SAFETY STATUS
This is a troubleshooting/rebuild package, not a certified production release. The JavaScript and package structure have been syntax/integrity checked, but real mobile Google OAuth, Drive access, backup/restore, and simultaneous-edit conflict protection must still be tested on your devices. Do not use this build for confidential/live factory audits until those tests pass. Keep using the SYNC TEST FACTORY demo audit.

GITHUB DEPLOYMENT – NEW TEST REPOSITORY
1. Download and extract this ZIP on your computer.
2. Open your V7 test repository: https://github.com/nextgenexcellence/Social_Audit_Comprehensive_Checklist_V7_Test
3. In the repository, replace the existing files with ALL files and folders from this ZIP. Upload to the repository root, not inside an extra enclosing folder.
4. Confirm these files are at the root: index.html, drive-sync.js, sw.js, manifest.webmanifest, README-Install.txt, and the README notes. Confirm icons/icon-192.png and icons/icon-512.png are present.
5. Commit the changes to the main branch.
6. Open Settings → Pages and confirm Deploy from a branch, main, /(root).
7. Wait for the Pages deployment to finish.

PUBLISHED TEST URL
https://nextgenexcellence.github.io/Social_Audit_Comprehensive_Checklist_V7_Test/

MOBILE REFRESH AFTER DEPLOYMENT
- Close the installed app/tab fully.
- Reopen the test URL above in the browser.
- If the old page remains, use the browser's site settings to clear only the cached website files for this test site, then reopen. Do NOT clear site data/storage: that can remove local audit data.
- Confirm the heading says V7.3.0 – Isolated Drive Module.

GOOGLE CLOUD SETTINGS
Use the same existing OAuth Web Client ID, restricted API key, and numeric Project Number already configured for the GitHub Pages origin https://nextgenexcellence.github.io. Do not share credentials, access tokens, or secrets in chat.
- OAuth authorized JavaScript origin: https://nextgenexcellence.github.io
- API key website referrer must include: https://nextgenexcellence.github.io/*
- Required APIs: Google Drive API and Google Picker API.
- Scope used: https://www.googleapis.com/auth/drive.file

TEST ORDER – DEMO AUDIT ONLY
1. Open SYNC TEST FACTORY on laptop. Verify local checklist and evidence are present.
2. Sign in, select the existing Social_Audit_Sync_Data parent folder if prompted, then run Test create/read/delete.
3. Find cloud backups. It should immediately show a tap-received message, then list snapshots or a visible error.
4. On the second device, open the same test URL, sign in, select the same parent Drive folder if prompted, and run the connection test.
5. Confirm both devices can list the cloud snapshots. Do not assume a device has a sync baseline merely because it can list backups.
6. Test one-way laptop edit → Sync Now → mobile Sync Now/restore; then test mobile edit → Sync Now → laptop Sync Now/restore. Confirm evidence is preserved.
7. Test simultaneous edits to the same response on both devices without syncing either one first. Sync one device, then attempt Sync Now on the other. Expected: CONFLICT; no upload or restore; both local and cloud versions remain preserved.
8. Repeat with roles reversed. Do not proceed to live audits unless both directions reliably block the conflict.

CONFLICT SAFETY
The Sync Now workflow compares the local version and cloud version with a per-device baseline and checks a conservative local-edit marker. If both sides appear changed, it must stop and report CONFLICT without uploading or restoring. This still requires real two-device validation. Do not manually restore or upload during the simultaneous-edit test.

DATA PROTECTION
- Do not delete Drive snapshots during testing.
- Do not clear browser site data/storage; this may erase locally stored audits and evidence.
- Keep a separate local JSON export of the demo audit before restore tests.
- GitHub Pages is public static hosting. Anyone with the URL can load the app; do not store confidential audit information in the app until your access and privacy design is independently validated.

PACKAGE CONTENTS
- index.html – complete checklist application
- drive-sync.js – isolated Google Drive module
- sw.js – updated offline cache and activation logic
- manifest.webmanifest – PWA metadata
- icons/ – application icons
- README-Install.txt – this guide
- README-V7-Google-Drive-Test.txt and README-V7-Sync-Stage2.txt – retained historical notes
