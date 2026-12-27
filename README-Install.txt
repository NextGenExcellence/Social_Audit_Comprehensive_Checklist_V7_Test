SOCIAL AUDIT COMPREHENSIVE CHECKLIST
GitHub Pages repository package

REVISED BUILD
This revision addresses the requested corrections:
1. The 12-month audit scope generates month options for the three sampled-month dropdowns. Each sampled month has a classification dropdown: Recent Month, Peak Month, Non-Peak Month, or Random Month.
2. Checklist entry fields, auditor remarks, and evidence panels remain hidden until Yes or Partial Yes is selected. This also applies to Dormitory and the four independent information sections.
3. Auditor Remarks appear after the question's entry fields.
4. Q42 generates 12 monthly entries for ESI and 12 for EPF based on the audit scope.
5. Q72 and Dormitory D8 allow additional equipment entries.
6. Free-text checklist fields use wrapping text areas so entered content remains visible.
7. Dormitory questions include the entry fields specified in the supplied Word checklist.
8. Youngest Employee Date of Joining and Date of Birth use date pickers; ages are calculated against Date of Joining and Audit Start Date.
9. Camera-captured document pages can be reviewed and removed before conversion. Click “Convert to PDF & Upload” to combine the captured pages, in order, into one PDF evidence file. A single captured page also becomes a one-page PDF.
10. Files selected through Choose File are attached in their original format and are not converted.

INSTALLATION
1. Extract this ZIP file.
2. Create a new public GitHub repository named Social_Audit_Comprehensive_Checklist_Sync.
3. Upload all files and folders from this package into the repository root (not the enclosing folder).
4. Open repository Settings > Pages.
5. Select Deploy from a branch, choose main and /(root), then Save.
6. Open the published GitHub Pages URL.

DATA AND PRIVACY – CURRENT STAGE
- This repository package is the checklist frontend only. Google Drive synchronisation has not yet been connected.
- Until the sync integration stage is completed, audit data and evidence remain stored locally in the browser/device.
- Use JSON backup and restore to move or protect audit data.
- GitHub Pages is public static hosting; anyone with the URL can open the application. Do not enter live confidential audit information until the private Google Drive sync layer is integrated and tested.

TESTING NOTE
The inline JavaScript has been syntax-checked. Please test the complete workflow in your target desktop and mobile browsers before using this build for live audits, especially large evidence uploads, PDF printing, and backup restoration.


Repository files required at the root:
- index.html
- manifest.webmanifest
- sw.js
- README-Install.txt
- icons/icon-192.png
- icons/icon-512.png


LATEST UPDATE – REPEATING ROW SERIAL NUMBERS
- Point 19 shift rows are numbered Shift No. 1, Shift No. 2, etc., based on the selected shift count.
- Repeating rows in Points 23, 24, 30, 33, 39, 45, 57–62, 66–68, 79, 80, 86 and 87 show serial numbers and renumber after rows are added or removed.
- Points 48, 51, 52, 53 and 54 show Meeting No. for each meeting.
- Point 71 and Dormitory Point D7 show Drill No. for each drill.
- Point 72 and Dormitory Point D8 display fire-safety equipment as individual numbered items, one below another. Additional equipment can still be added.
- Certification Details displays a serial number for each certification entry.

After replacing the files in GitHub, refresh the application. The service worker cache version has been updated to help browsers load the new version.


LATEST UPDATE – CLEAR ENTRIES FIX (v4)
- Clear all entries now removes the active factory audit's per-audit localStorage snapshot and IndexedDB record before reloading the blank checklist.
- This fixes the previous issue where the old per-audit snapshot was restored after clearing.
- The reset also clears generated/dynamic rows, final remarks, dropdowns, and captured evidence by rebuilding the blank page.
- Other factory audits in the Factory Audit Manager are not deleted.
- Service worker cache updated to v4 so the browser can fetch the corrected app.


LATEST UPDATE – CLEAR ALL ENTRIES FIX (v5)
- Clear operation now suppresses visibility/pagehide autosave while clearing.
- Removes the active audit localStorage snapshots and IndexedDB record.
- Removes the legacy IndexedDB "current" record when clearing the default audit, preventing migration from restoring old entries.
- Service worker cache version updated to v5.

LATEST UPDATE – CLEAR ALL ENTRIES (VERSION 6)
- Clear All now resets every editable input, select and textarea across the entire checklist, including question-specific details, dynamic/repeating rows, monthly tables, final remarks and evidence controls.
- It clears the active factory audit's localStorage and IndexedDB snapshots and resets the visible form before reload.
- The service worker cache is version 6 and now prefers the latest online GitHub Pages files, falling back to cached files only when offline.
