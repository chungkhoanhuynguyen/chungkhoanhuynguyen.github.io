/* ================= QUẢNG CÁO + CRAZYGAMES (3/12/2026) =================
 - Trên CrazyGames (tên miền crazygames hoặc ?cg): nạp SDK v3, báo gameplayStart/Stop, happytime khi chiếm thành,
   quảng cáo giữa trận (midgame, tối đa 3 phút/lần, không trong 2 phút đầu), quảng cáo thưởng (rewarded), lưu ván qua SDK.data (CGS).
   KHÔNG dùng đăng nhập riêng trên CrazyGames (CrazyGames cấm).
 - Trên web riêng: Google H5 Games Ads (cùng mã AdSense với Huyền Kiếm Tiên Đồ). Nếu Google không có quảng cáo thì nút 📺 tự ẩn.
 - Thưởng xem quảng cáo: 💰 vàng (≈4 ngày thu nhập) · 🪖 +15% quân · 💎 linh thạch (từ Cửu Thiên) · sau khi thua: lấy lại 50% quân đã mất. Hồi 90 giây. */
const ADS_CLIENT='ca-pub-1473458130993450';
const ADS=(()=>{let prov=null,lastMid=Date.now(),t0=Date.now(),busy=0,lastRw=0,ggReady=0;
 const sc=(src,a)=>new Promise((ok,no)=>{const s=document.createElement('script');s.src=src;s.async=true;if(a)for(const k in a)s.setAttribute(k,a[k]);s.onload=ok;s.onerror=no;document.head.appendChild(s)});
 function hold(on){window.__ADON=on;try{if(typeof AC!='undefined'&&AC){on?AC.suspend():AC.resume()}}catch(e){}if(on){ADS.wasP=paused;paused=true}else{paused=ADS.wasP&&$('#menu').style.display!='none'}}
 if(window.Y8CFG&&Y8CFG.force&&Y8CFG.appId){addEventListener('y8sdk.ready',()=>{try{window.y8Sdk=y8.sdk();y8Sdk.init({appId:Y8CFG.appId,autoLogin:false},{gameId:Y8CFG.gameId,preloadAdBreaks:'on',sound:'on',onReady:()=>{}});prov='y8';adBtn()}catch(e){}},{once:true});
   sc('https://cdn.y8.com/minimal-sdk/2-0/y8.min.js').then(()=>{try{if(window.y8&&y8.emitReadyEvent)y8.emitReadyEvent()}catch(e){}}).catch(()=>{})}
 else if(__ONCG){sc('https://sdk.crazygames.com/crazygames-sdk-v3.js').then(async()=>{try{await window.CrazyGames.SDK.init();prov='cg';window.__CG=1;const g=CrazyGames.SDK.game;
   try{g.loadingStop()}catch(e){}let on=false;setInterval(()=>{try{const play=!document.hidden&&!window.__ADON&&(mode=='map'||mode=='battle')&&typeof G!='undefined'&&G&&G.L&&!paused;if(play!==on){on=play;on?g.gameplayStart():g.gameplayStop()}}catch(e){}},1000);
   CGS.boot();adBtn()}catch(e){console.warn('cg',e)}}).catch(()=>{})}
 else if(/^ca-pub-\d+$/.test(ADS_CLIENT)&&!/localhost|127\.0\.0\.1/.test(location.hostname)){window.adsbygoogle=window.adsbygoogle||[];window.adBreak=window.adConfig=function(o){adsbygoogle.push(o)};
   sc('https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client='+ADS_CLIENT,{crossorigin:'anonymous','data-ad-frequency-hint':'60s'}).then(()=>{try{adConfig({preloadAdBreaks:'on',sound:'on',onReady:()=>{ggReady=1;prov='gg';adBtn()}})}catch(e){}}).catch(()=>{})}
 function reward(done){if(!prov||busy){done(false);return}busy=1;let fin=0;const end=ok=>{if(fin)return;fin=1;busy=0;hold(false);if(ok)lastRw=Date.now();done(ok)};hold(true);
  try{if(prov=='y8'){let got=0;y8Sdk.showAd({type:'reward',name:'ltlc_reward',beforeReward:sw=>sw(),adViewed:()=>{got=1},adDismissed:()=>{},adBreakDone:()=>end(!!got)});return}
   if(prov=='cg'){CrazyGames.SDK.ad.requestAd('rewarded',{adStarted:()=>{},adFinished:()=>end(true),adError:()=>end(false)});return}
   if(prov=='gg'){let got=0,shown=0;adBreak({type:'reward',name:'ltlc_reward',beforeReward:sw=>{shown=1;sw()},adDismissed:()=>{},adViewed:()=>{got=1},afterAd:()=>{},adBreakDone:()=>{if(!shown)toast('📺 Hiện chưa có quảng cáo — thử lại sau ít phút','#ffe9a8');end(!!got)}});return}}catch(e){}end(false)}
 function mid(){if(!prov||busy||Date.now()-lastMid<180000||Date.now()-t0<120000)return;lastMid=Date.now();busy=1;let fin=0;const end=()=>{if(fin)return;fin=1;busy=0;hold(false)};hold(true);
  try{if(prov=='y8'){y8Sdk.showAd({type:'next',name:'ltlc_next',adBreakDone:end});return}
   if(prov=='cg'){CrazyGames.SDK.ad.requestAd('midgame',{adStarted:()=>{},adFinished:end,adError:end});return}if(prov=='gg'){adBreak({type:'next',name:'ltlc_next',afterAd:end,adBreakDone:end});return}}catch(e){}end()}
 function happy(){if(prov=='cg')try{CrazyGames.SDK.game.happytime()}catch(e){}}
 const cd=()=>Math.max(0,Math.ceil((lastRw+90000-Date.now())/1000));
 return{reward,mid,happy,cd,get ok(){return !!prov},get prov(){return prov},wasP:false}})();
/* Lưu ván qua tài khoản CrazyGames (SDK.data: người chơi đăng nhập CrazyGames thì lưu lên mây, khách thì lưu trên máy) */
const CGS={l:0,boot(){try{const v=CrazyGames.SDK.data.getItem('ltlc-s');if(!v)return;const o=JSON.parse(v),lt=slHas(curSlot())?((slMeta()[curSlot()]||{}).t||0):0;
  if(o&&o.z&&o.t>lt+5000&&mode=='title')unGzB64(o.z).then(raw=>{NOSAVE=1;localStorage.setItem(KEY,raw);localStorage.setItem('ltlc-map',o.map||'2');slMetaSet(curSlot(),o.m||{t:o.t});location.reload()}).catch(()=>{})}catch(e){}},
 save(f){if(!window.__CG||typeof CompressionStream=='undefined')return;if(!f&&Date.now()-this.l<30000)return;this.l=Date.now();const raw=localStorage.getItem(KEY);if(!raw)return;
  gzB64(raw).then(z=>{try{CrazyGames.SDK.data.setItem('ltlc-s',JSON.stringify({t:Date.now(),z,map:localStorage.getItem('ltlc-map')||'2',m:slMeta()[curSlot()]}))}catch(e){}}).catch(()=>{})}};
addEventListener('visibilitychange',()=>{if(document.hidden&&window.__CG)CGS.save(1)});
function adBtn(){const b=$('#zAd');if(b)b.style.display=ADS.ok?'':'none'}
function adGold(){return Math.max(1500,Math.round(income()*4))}
function adMenu(){if(!G||!G.L)return;const c=ADS.cd(),pl=P0(),cap=rank(pl)[1],add=Math.max(0,Math.min(Math.round(cap*.15),cap-tot(pl.t)));
 if(!ADS.ok){toast('📺 Quảng cáo chưa sẵn sàng','#ffe9a8');return}
 const go=f=>()=>{close();if(ADS.cd()){toast(`⏳ Chờ ${ADS.cd()} giây nữa`,'#ffe9a8');return}ADS.reward(ok=>{if(!ok){toast('📺 Chưa xem hết quảng cáo — chưa nhận thưởng','#f99');return}f();SFX.fan&&SFX.fan();hud();save()})};
 const b=[[`💰 +${fmt(adGold())} vàng`,go(()=>{const g=adGold();G.gold+=g;toast(`📺 Nhận ${fmt(g)} vàng!`,'#9f9')})]];
 if(add>0)b.push([`🪖 +${fmt(add)} quân (15% giới hạn)`,go(()=>{pl.t.inf+=Math.round(add*.5);pl.t.arc+=Math.round(add*.3);pl.t.cav+=add-Math.round(add*.5)-Math.round(add*.3);toast(`📺 ${fmt(add)} quân gia nhập!`,'#9f9')})]);
 if(G.xian&&typeof G.ls=='number'){const ls=Math.max(5,Math.round(((G.cg||0)+1)**2*2));b.push([`💎 +${fmt(ls)} hạ phẩm linh thạch`,go(()=>{G.ls+=ls;toast(`📺 Nhận ${fmt(ls)} linh thạch!`,'#9f9')})])}
 b.push(['Đóng',close]);menu('📺 Xem quảng cáo nhận thưởng',`<p>Xem hết một quảng cáo ngắn để chọn 1 phần thưởng.${c?` <b>Chờ ${c} giây</b> cho lần tiếp theo.`:''}</p>`,b)}
function adLost(lost){if(!ADS.ok||lost<20)return null;return [`📺 Xem quảng cáo: lấy lại ${fmt(Math.round(lost/2))} quân đã mất`,()=>{close();ADS.reward(ok=>{if(!ok){toast('📺 Chưa xem hết quảng cáo — chưa nhận thưởng','#f99');return}const pl=P0(),a=Math.round(lost/2);pl.t.inf+=Math.round(a*.6);pl.t.arc+=Math.round(a*.25);pl.t.cav+=a-Math.round(a*.6)-Math.round(a*.25);toast(`📺 ${fmt(a)} tàn quân quay về!`,'#9f9');hud();save()})}]}
{const b=$('#zAd');if(b)b.onclick=()=>adMenu()}
/* Nhắc quà quảng cáo: nút 📺 nhấp nháy khi hết thời gian chờ; 6 phút nhắc 1 lần bằng thông báo nhỏ */
let ADNT=Date.now();setInterval(()=>{const b=$('#zAd');if(!b||!ADS.ok)return;b.classList.toggle('adready',!ADS.cd());if(G&&G.L&&mode=='map'&&!paused&&!ADS.cd()&&Date.now()-ADNT>360000){ADNT=Date.now();toast('📺 Quà miễn phí đã sẵn sàng — bấm 📺 để nhận vàng / quân','#ffe9a8')}},3000);
