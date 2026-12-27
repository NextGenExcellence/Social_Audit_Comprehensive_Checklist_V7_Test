from pathlib import Path
p=Path('/mnt/data/v7_build/index.html')
s=p.read_text()
insert='''
<style>
.cloud-panel{border:2px solid #0e7490;background:#f0fdfa}.cloud-panel h2{color:#0f3b52}.cloud-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:10px;margin:12px 0}.cloud-grid label{display:block;font-weight:600;font-size:13px;margin-bottom:5px}.cloud-grid input{width:100%;box-sizing:border-box;padding:10px;border:1px solid #cbd5e1;border-radius:7px}.cloud-status{padding:10px;background:#fff;border:1px solid #cbd5e1;border-radius:7px;white-space:pre-wrap;margin-top:10px;font-size:13px}.cloud-actions{display:flex;flex-wrap:wrap;gap:8px}
</style>
<section class="panel cloud-panel" id="cloudSetupPanel">
 <h2 style="margin-top:0">Google Drive Connection – V7 Setup Test</h2>
 <p class="stats">This is a connection test only. Your V6 local checklist, audits and evidence remain stored on this device. No audit data will be uploaded during this test.</p>
 <div class="cloud-grid">
  <div><label for="cloudClientId">OAuth Client ID</label><input id="cloudClientId" type="text" autocomplete="off" placeholder="Paste your Web application Client ID"></div>
  <div><label for="cloudApiKey">Google API Key</label><input id="cloudApiKey" type="password" autocomplete="off" placeholder="Paste your restricted API key"></div>
  <div><label for="cloudProjectNumber">Google Cloud Project Number</label><input id="cloudProjectNumber" type="text" inputmode="numeric" autocomplete="off" placeholder="Enter project number"></div>
 </div>
 <div class="cloud-actions">
  <button class="secondary" id="cloudSaveConfig" type="button">Save connection settings on this device</button>
  <button class="primary" id="cloudConnectBtn" type="button">1. Sign in with Google</button>
  <button class="secondary" id="cloudPickFolderBtn" type="button" disabled>2. Select Drive folder</button>
  <button class="secondary" id="cloudTestBtn" type="button" disabled>3. Test create / read / delete</button>
  <button class="secondary" id="cloudDisconnectBtn" type="button">Disconnect</button>
 </div>
 <div class="cloud-status" id="cloudStatus" role="status" aria-live="polite">Not connected. Enter your three Google Cloud values to begin.</div>
</section>
'''
s=s.replace('<main>\n<section class="panel"><h2 style="margin-top:0;color:var(--navy)">Audit Information</h2>', '<main>\n'+insert+'\n<section class="panel"><h2 style="margin-top:0;color:var(--navy)">Audit Information</h2>')
js='''
// V7 Google Drive connection test. Access tokens are memory-only and never persisted.
(function(){
 const SCOPE='https://www.googleapis.com/auth/drive.file';
 const $=id=>document.getElementById(id);
 let tokenClient=null, accessToken=null, pickerReady=false, selectedFolder=null, appFolder=null;
 const status=(msg)=>{$('cloudStatus').textContent=msg};
 const setButtons=()=>{$('cloudPickFolderBtn').disabled=!accessToken;$('cloudTestBtn').disabled=!accessToken||!selectedFolder};
 function loadScript(src){return new Promise((resolve,reject)=>{const existing=[...document.scripts].find(x=>x.src===src);if(existing){if(existing.dataset.loaded==='1')return resolve();existing.addEventListener('load',resolve,{once:true});existing.addEventListener('error',reject,{once:true});return}const el=document.createElement('script');el.src=src;el.async=true;el.onload=()=>{el.dataset.loaded='1';resolve()};el.onerror=reject;document.head.appendChild(el)})}
 function config(){return {clientId:$('cloudClientId').value.trim(),apiKey:$('cloudApiKey').value.trim(),projectNumber:$('cloudProjectNumber').value.trim()}}
 function valid(){const c=config();if(!c.clientId||!c.apiKey||!/^\\d+$/.test(c.projectNumber)){status('Please enter the OAuth Client ID, API key and numeric Project Number.');return false}return true}
 try{const c=JSON.parse(localStorage.getItem('socialAuditV7GoogleConfig')||'{}');$('cloudClientId').value=c.clientId||'';$('cloudApiKey').value=c.apiKey||'';$('cloudProjectNumber').value=c.projectNumber||''}catch(e){}
 $('cloudSaveConfig').addEventListener('click',()=>{if(!valid())return;localStorage.setItem('socialAuditV7GoogleConfig',JSON.stringify(config()));status('Connection settings saved in this browser. API key and client ID are public app identifiers; no access token is stored.');});
 $('cloudConnectBtn').addEventListener('click',async()=>{if(!valid())return;localStorage.setItem('socialAuditV7GoogleConfig',JSON.stringify(config()));try{status('Loading Google sign-in…');await loadScript('https://accounts.google.com/gsi/client');await loadScript('https://apis.google.com/js/api.js');await new Promise((resolve,reject)=>{if(window.gapi){gapi.load('picker',resolve);return}reject(new Error('Google API library did not load'))});pickerReady=true;tokenClient=google.accounts.oauth2.initTokenClient({client_id:config().clientId,scope:SCOPE,callback:(response)=>{if(response.error){status('Google sign-in failed: '+response.error);return}accessToken=response.access_token;status('Google sign-in successful. Token is held only in memory. Next, select your existing Social_Audit_Sync_Data folder.');setButtons()}});tokenClient.requestAccessToken({prompt:'consent'});}catch(e){status('Could not initialize Google sign-in: '+(e.message||e));}});
 $('cloudPickFolderBtn').addEventListener('click',()=>{if(!accessToken||!pickerReady)return;const view=new google.picker.DocsView(google.picker.ViewId.FOLDERS).setIncludeFolders(true).setSelectFolderEnabled(true).setMode(google.picker.DocsViewMode.LIST);const picker=new google.picker.PickerBuilder().setAppId(config().projectNumber).setDeveloperKey(config().apiKey).setOAuthToken(accessToken).setOrigin(window.location.origin).addView(view).setTitle('Select your Social_Audit_Sync_Data folder').setCallback(async data=>{if(data.action!==google.picker.Action.PICKED)return;const doc=data[google.picker.Response.DOCUMENTS][0];selectedFolder={id:doc.id,name:doc.name};appFolder=null;status('Selected folder: '+doc.name+'\nFolder ID received. Click “Test create / read / delete” to verify access and create a dedicated V7_App_Data subfolder.');setButtons()}).build();picker.setVisible(true)});
 async function drive(path,options={}){const res=await fetch('https://www.googleapis.com/drive/v3/'+path,{...options,headers:{Authorization:'Bearer '+accessToken,...(options.headers||{})}});if(!res.ok){let body='';try{body=await res.text()}catch(e){}throw new Error('Drive API '+res.status+': '+body.slice(0,700))}if(res.status===204)return null;return res.json()}
 $('cloudTestBtn').addEventListener('click',async()=>{if(!selectedFolder||!accessToken)return;const btn=$('cloudTestBtn');btn.disabled=true;try{status('Checking selected folder and creating the V7 test area…');const folder=await drive('files?fields= id,name,mimeType&q='+encodeURIComponent("name='V7_App_Data' and mimeType='application/vnd.google-apps.folder' and '"+selectedFolder.id+"' in parents and trashed=false"));appFolder=folder.files?.[0]||null;if(!appFolder){appFolder=await drive('files?fields=id,name,mimeType',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({name:'V7_App_Data',mimeType:'application/vnd.google-apps.folder',parents:[selectedFolder.id]})})}status('V7_App_Data folder ready. Creating a temporary test file…');const payload={test:'Google Drive connection test',createdAt:new Date().toISOString(),app:'Social Audit Checklist V7'};const created=await drive('files?fields=id,name,mimeType',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({name:'V7_Connection_Test.json',mimeType:'application/json',parents:[appFolder.id]})});const uploaded=await fetch('https://www.googleapis.com/upload/drive/v3/files/'+encodeURIComponent(created.id)+'?uploadType=media',{method:'PATCH',headers:{Authorization:'Bearer '+accessToken,'Content-Type':'application/json'},body:JSON.stringify(payload)});if(!uploaded.ok)throw new Error('Test file upload failed: '+uploaded.status+' '+(await uploaded.text()).slice(0,500));const read=await drive('files/'+encodeURIComponent(created.id)+'?alt=media');const text=typeof read==='string'?read:JSON.stringify(read);if(!text.includes('Google Drive connection test'))throw new Error('Test file read-back did not match expected content.');await drive('files/'+encodeURIComponent(created.id),{method:'DELETE'});status('SUCCESS: Google sign-in works, the selected parent folder is accessible, V7_App_Data was created/located, and a test file was created, read back and deleted.\n\nSelected folder: '+selectedFolder.name+'\nV7 folder ID: '+appFolder.id+'\nTemporary test file: deleted.\n\nNo audit data or evidence was uploaded.');}catch(e){status('Drive test did not complete: '+(e.message||e)+'\n\nNo existing audit data has been changed. Please share the error text (remove any IDs if you prefer).')}finally{btn.disabled=!selectedFolder||!accessToken}});
 $('cloudDisconnectBtn').addEventListener('click',()=>{if(accessToken&&window.google?.accounts?.oauth2)google.accounts.oauth2.revoke(accessToken,()=>{});accessToken=null;tokenClient=null;selectedFolder=null;appFolder=null;setButtons();status('Disconnected. Access token cleared from memory. Saved configuration remains on this device.')});
})();
'''
s=s.replace('// Restore the active audit every time the installed app/page opens.\nrestore();','// Restore the active audit every time the installed app/page opens.\nrestore();\n'+js)
p.write_text(s)
