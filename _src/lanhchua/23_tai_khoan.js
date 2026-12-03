/* ================= TÀI KHOẢN ID + MẬT KHẨU, LƯU VÁN TRÊN MÂY (3/12/2026) =================
 Người dùng muốn "lưu acc chứ đừng kiểu file save". Dùng REST API Firebase (không tải SDK), project riêng của game `thuthanhlacduong`
 (KHÔNG phải Firebase của web chứng khoán). Đăng nhập = ID@ltlc.game + mật khẩu.
 Bảng Firestore: ltlc_players/{uid} — trường z1..z5 (ván từng ô, nén gzip base64), m (thông tin ô, JSON), s (ô đang chơi), t (giờ lưu).
 Quy tắc Firestore cần có: match /ltlc_players/{uid} { allow read, write: if request.auth != null && request.auth.uid == uid; }
 Trên CrazyGames KHÔNG dùng đăng nhập riêng (CrazyGames cấm) — lưu qua SDK của CrazyGames (file 24_crazygames.js). */
const LTA=(()=>{const KEY_='AIzaSyDuPm6aG0nltOIrTbtKMKMWgzGtQk5k7n8',FS='https://firestore.googleapis.com/v1/projects/thuthanhlacduong/databases/(default)/documents/ltlc_players/';
 let user=null,tok=null,exp=0,denied=0,last=0,busy=0,dirty=0;
 const ls=(k,v)=>{try{if(v===undefined)return localStorage.getItem(k);if(v===null)localStorage.removeItem(k);else localStorage.setItem(k,v)}catch(e){}};
 const er=(c,m)=>{const e=new Error(m||c);e.code=c;return e};
 const mail=id=>id.toLowerCase().replace(/[^a-z0-9_.]/g,'')+'@ltlc.game';
 function post(url,body,form){const ctl=new AbortController(),tm=setTimeout(()=>ctl.abort(),15000);
  return fetch(url,{method:'POST',signal:ctl.signal,headers:{'Content-Type':form?'application/x-www-form-urlencoded':'application/json'},body:form?body:JSON.stringify(body)})
   .then(r=>{clearTimeout(tm);return r.json().then(j=>{if(!r.ok)throw er((j.error&&j.error.message)||('HTTP'+r.status));return j})},e=>{clearTimeout(tm);throw er('NETWORK')})}
 function setTok(j){user={uid:j.localId||j.user_id,id:(j.email||'').split('@')[0]};tok=j.idToken||j.id_token;exp=Date.now()+((+(j.expiresIn||j.expires_in||3600))-60)*1000;
  ls('ltlc-auth',JSON.stringify({r:j.refreshToken||j.refresh_token,u:user.uid,e:j.email||(user.id+'@ltlc.game')}))}
 function token(){if(tok&&Date.now()<exp)return Promise.resolve(tok);let a=null;try{a=JSON.parse(ls('ltlc-auth')||'null')}catch(e){}
  if(!a||!a.r)return Promise.reject(er('NO_SESSION'));
  return post('https://securetoken.googleapis.com/v1/token?key='+KEY_,'grant_type=refresh_token&refresh_token='+encodeURIComponent(a.r),true).then(j=>{j.email=a.e;setTok(j);return tok})}
 function fs(method,q,body,keep){return token().then(t=>fetch(FS+user.uid+(q||''),{method,keepalive:!!keep,headers:{Authorization:'Bearer '+t,'Content-Type':'application/json'},body:body?JSON.stringify(body):undefined})
  .then(r=>{if(r.status==404&&method=='GET')return null;return r.json().then(j=>{if(!r.ok){let c=(j.error&&j.error.status)||'HTTP'+r.status;if(c=='PERMISSION_DENIED'){denied=1;c='permission-denied'}throw er(c)}return j})}))}
 function msg(e){const c=(e&&e.code)||'';const M={EMAIL_EXISTS:'ID này đã có người dùng — chọn ID khác hoặc bấm Đăng nhập',INVALID_LOGIN_CREDENTIALS:'Sai ID hoặc mật khẩu',INVALID_PASSWORD:'Sai mật khẩu',EMAIL_NOT_FOUND:'Chưa có tài khoản này — bấm Tạo tài khoản',TOO_MANY_ATTEMPTS_TRY_LATER:'Thử lại sau ít phút',NETWORK:'Mất mạng — kiểm tra kết nối rồi thử lại','permission-denied':'Máy chủ chưa mở quyền lưu ván — ván vẫn được lưu trên máy này'};
  if(M[c])return M[c];if(/WEAK_PASSWORD/.test(c))return 'Mật khẩu cần ít nhất 6 ký tự';if(c=='BADID')return e.message;return 'Không kết nối được ('+(c||'?')+')'}
 /* ---- dữ liệu ô lưu trên máy ---- */
 const slotRaw=async k=>{if(k==curSlot()){const r=ls(KEY);return r?await gzB64(r):null}return ls('ltlc-sz-'+k)};
 async function push(force,keep){if(!user||denied||busy||typeof CompressionStream=='undefined')return;const now=Date.now();if(!force&&now-last<45000){dirty=1;return}
  busy=1;last=now;dirty=0;try{const k=curSlot(),z=await slotRaw(k);if(!z){busy=0;return}const m=slMeta();
   const f={['z'+k]:{stringValue:z},m:{stringValue:JSON.stringify(m)},s:{integerValue:String(k)},t:{integerValue:String(now)},map:{stringValue:ls('ltlc-map')||'2'}};
   const q='?'+Object.keys(f).map(x=>'updateMask.fieldPaths='+x).join('&');
   await fs('PATCH',q,{fields:f},keep&&z.length<60000);ls('ltlc-cloud-t',''+now)}catch(e){if(e.code=='permission-denied')console.warn('ltlc cloud: rules')}busy=0}
 async function pushAll(){if(!user||denied||typeof CompressionStream=='undefined')return;const f={},m=slMeta();for(let k=1;k<=SLN;k++){const z=await slotRaw(k);if(z)f['z'+k]={stringValue:z}}
  f.m={stringValue:JSON.stringify(m)};f.s={integerValue:String(curSlot())};f.t={integerValue:String(Date.now())};f.map={stringValue:ls('ltlc-map')||'2'};
  await fs('PATCH','?'+Object.keys(f).map(x=>'updateMask.fieldPaths='+x).join('&'),{fields:f});last=Date.now();ls('ltlc-cloud-t',''+last)}
 /* Kéo ván từ mây: ô nào trên mây mới hơn trên máy thì lấy về. Trả về số ô đã cập nhật. */
 async function pull(){if(!user)return 0;const d=await fs('GET');if(!d||!d.fields){await pushAll().catch(()=>{});return 0}
  const F=d.fields,cm=(()=>{try{return JSON.parse(F.m.stringValue)}catch(e){return {}}})(),lm=slMeta(),cur=curSlot();let n=0;
  for(let k=1;k<=SLN;k++){const z=F['z'+k]&&F['z'+k].stringValue;if(!z)continue;const ct=(cm[k]||{}).t||0,lt=slHas(k)?((lm[k]||{}).t||0):-1;if(ct<=lt)continue;
   if(k==cur){const raw=await unGzB64(z);NOSAVE=1;ls(KEY,raw);ls('ltlc-map',(cm[k]||{}).m||(F.map&&F.map.stringValue)||'2')}else ls('ltlc-sz-'+k,z);slMetaSet(k,cm[k]||{t:ct});n++}
  let localNewer=0;for(let k=1;k<=SLN;k++){if(!slHas(k))continue;const ct=(cm[k]||{}).t||0,lt=(slMeta()[k]||{}).t||0;if(lt>ct||!F['z'+k])localNewer=1}
  if(localNewer&&!n)await pushAll().catch(()=>{});return n}
 function login(id,pw,reg){if(!/^[a-zA-Z0-9_.]{3,16}$/.test(id||''))return Promise.reject(er('BADID',tr('ID 3–16 ký tự: chữ không dấu, số, _ hoặc .')));
  return post('https://identitytoolkit.googleapis.com/v1/accounts:'+(reg?'signUp':'signInWithPassword')+'?key='+KEY_,{email:mail(id),password:pw,returnSecureToken:true}).then(j=>{setTok(j);denied=0;return reg?pushAll().catch(()=>{}).then(()=>0):pull()})}
 function logout(){user=null;tok=null;ls('ltlc-auth',null)}
 function resume(){let a=null;try{a=JSON.parse(ls('ltlc-auth')||'null')}catch(e){}if(!a||!a.r)return Promise.resolve(0);user={uid:a.u,id:(a.e||'').split('@')[0]};return token().then(()=>pull()).catch(e=>{if(e.code!='NETWORK'&&e.code!='permission-denied')logout();return 0})}
 return{login,logout,resume,push,pushAll,pull,msg,get user(){return user},get denied(){return denied},get dirty(){return dirty}}})();
/* Tự lưu lên mây: sau mỗi lần save() (giới hạn 45 giây/lần), khi rời trang thì đẩy ngay */
setInterval(()=>{if(LTA.user&&LTA.dirty&&typeof G!='undefined'&&G&&G.L)LTA.push(1)},50000);
addEventListener('visibilitychange',()=>{if(document.hidden&&LTA.user)setTimeout(()=>LTA.push(1,1),50)});
function acctMenu(back){const u=LTA.user,b=back||(()=>{close();if(mode=='title')titleMenu()});
 if(u){menu('👤 Tài khoản',`<p>Đang đăng nhập: <b>${u.id}</b>.</p><p style="font-size:12.5px">Ván chơi tự lưu lên tài khoản. Sang máy khác chỉ cần đăng nhập ID này là chơi tiếp.${LTA.denied?'<br><span style="color:#f99">Máy chủ chưa mở quyền lưu — ván vẫn lưu trên máy này.</span>':''}</p>`,
  [['☁️ Lưu lên mây ngay',async()=>{try{if(G&&G.L&&mode!='title')save();await LTA.pushAll();toast('☁️ Đã lưu ván lên tài khoản','#9f9')}catch(e){toast(LTA.msg(e),'#f88')}}],['🚪 Đăng xuất',()=>{LTA.logout();toast('Đã đăng xuất','#ffe9a8');b()}],['Đóng',b]]);return}
 menu('👤 Đăng nhập / Tạo tài khoản',`<p style="font-size:12.5px">Lưu ván vào tài khoản để không bao giờ mất, chơi tiếp trên mọi máy.</p>
 <div style="display:flex;flex-direction:column;gap:7px;margin:6px 0"><input id="acId" maxlength="16" autocomplete="username" placeholder="ID (3–16 ký tự, không dấu)" style="padding:9px;border-radius:8px;border:1px solid #a8823e;background:#1c140c;color:#f3e6c4;font-size:15px;user-select:text;-webkit-user-select:text">
 <input id="acPw" type="password" autocomplete="current-password" placeholder="Mật khẩu (ít nhất 6 ký tự)" style="padding:9px;border-radius:8px;border:1px solid #a8823e;background:#1c140c;color:#f3e6c4;font-size:15px;user-select:text;-webkit-user-select:text"><div id="acEr" style="color:#f99;font-size:12.5px;min-height:15px"></div></div>`,
 [['🔑 Đăng nhập',()=>acGo(0,b)],['🆕 Tạo tài khoản mới',()=>acGo(1,b)],['⬅ Quay lại',b]])}
async function acGo(reg,b){const id=($('#acId')||{}).value||'',pw=($('#acPw')||{}).value||'',e=$('#acEr');if(e)e.textContent=tr('⏳ Đang kết nối...');
 if(pw.length<6){if(e)e.textContent=tr('Mật khẩu cần ít nhất 6 ký tự');return}
 try{if(G&&G.L&&mode!='title')save();const n=await LTA.login(id.trim(),pw,reg);toast(tr(reg?'✅ Đã tạo tài khoản — ván của bạn được lưu lên mây':'✅ Đã đăng nhập')+(n?' · ☁️ '+n+tr(' ô lưu được tải về'):''),'#9f9',1);
  if(n){NOSAVE=1;location.reload();return}b()}catch(x){if(e)e.textContent=tr(LTA.msg(x))}}
