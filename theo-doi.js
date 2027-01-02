/* C4 (Phòng Web 1/1/2027) "Mã của tôi": lưu tối đa 10 mã trong máy người dùng (không tài khoản), mỗi lần vào thấy giá phiên gần nhất, đèn Soi 3 dòng, tin mới.
   Dùng chung danh sách hn_watch với nút ☆ ở trang chủ. Nút: [data-td="MÃ"] · Khung: #td. Dữ liệu: _soi.bin, live.bin, news.bin. */
(function(){
var W=window,K="hn-ck-2026-x7",MAX=10,box=document.getElementById("td"),btns=[].slice.call(document.querySelectorAll("[data-td]")),C={},NEO=null;
var D={xanh:"ổn",vang:"cần để ý",do:"cảnh báo",xam:"thiếu số",na:"không áp dụng"};
function e(x){return String(x==null?"":x).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}
function ok(x){return /^[A-Z0-9]{3}$/.test(x)}
function raw(){if(W.HN&&HN.watch)return HN.watch.list();try{var v=JSON.parse(localStorage.getItem("hn_watch")||"[]");return Array.isArray(v)?v.filter(function(x){return /^[A-Z0-9]{2,10}$/.test(x)}):[]}catch(x){return NEO||[]}}
function list(){return raw().filter(ok)}
function toggle(m){var on;if(W.HN&&HN.watch)on=HN.watch.toggle(m);else{var l=raw(),i=l.indexOf(m);on=i<0;if(on)l.unshift(m);else l.splice(i,1);l=l.slice(0,30);NEO=l;try{localStorage.setItem("hn_watch",JSON.stringify(l))}catch(x){}}
 try{if(on&&W.hnDo)hnDo("theo_doi_ma",{ma:m,noi:location.pathname})}catch(x){}return on}
function seed(n){var h=2166136261,s=K+"|"+n;for(var i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,16777619)>>>0}return h||1}
function get(p){if(C[p])return C[p];var n=p.split("/").pop().replace(".bin","");
 return C[p]=(W.DecompressionStream?fetch(p):Promise.reject(new Error("old"))).then(function(r){if(!r.ok)throw new Error(r.status);return r.arrayBuffer()}).then(function(b){var u=new Uint8Array(b),s=seed(n);for(var i=0;i<u.length;i++){s^=s<<13;s>>>=0;s^=s>>>17;s^=s<<5;s>>>=0;u[i]^=s&255}return new Response(new Blob([u]).stream().pipeThrough(new DecompressionStream("deflate"))).json()}).catch(function(){return null})}
function so(x){return Math.abs(x).toLocaleString("vi-VN",{minimumFractionDigits:2,maximumFractionDigits:2})}
function dm(d){var p=String(d||"").split("-");return p.length===3?p[2]+"/"+p[1]:""}
function link(u){return /^https:\/\/[a-z0-9.-]+\.(vn|com)\//i.test(String(u||""))?u:""}
function css(){if(document.getElementById("tdcss"))return;var s=document.createElement("style");s.id="tdcss";s.textContent=
 "section#td.td{margin:16px 0 20px;padding:14px 16px!important;border:1px solid var(--line);border-radius:12px;background:var(--panel);max-width:100%;box-sizing:border-box}section#td.td[hidden]{display:none}section#td.td h2{margin:0 0 4px!important;font-size:19px;border-top:0;padding-top:0}.td p{margin:4px 0 8px;font-size:14px;line-height:1.5;color:var(--mute)}"+
 ".td ul{list-style:none;margin:0;padding:0}.td li{display:grid;grid-template-columns:58px minmax(0,1fr) auto 44px;gap:2px 10px;align-items:center;padding:8px 0;border-top:1px solid var(--line);margin:0}.td li>a.m{font-weight:800;font-size:17px;display:flex;align-items:center;min-height:44px}"+
 ".td .g{font-size:15px;font-weight:600;font-variant-numeric:tabular-nums}.td .up{color:#0a8a4a}.td .dn{color:#c0392b}.td .d{display:flex;gap:6px}.td .d i{width:14px;height:14px;border-radius:50%;background:#9a95a3;box-sizing:border-box}.td .d .xanh{background:#0a8a4a}.td .d .vang{background:#e0a419}.td .d .do{background:#c0392b}.td .d .na{background:transparent;border:2px solid #b9b4c2}"+
 ".td .t{grid-column:1/-1;font-size:14px;line-height:1.5;color:var(--mute);overflow-wrap:anywhere}.td .x{width:44px;height:44px;border:0;background:none;color:var(--mute);font-size:20px;cursor:pointer;border-radius:10px;padding:0}.td .x:hover{background:rgba(128,110,150,.14)}"+
 ".td form{display:flex;gap:8px;margin:10px 0 4px;max-width:420px}.td input{flex:1 1 0;min-width:0;min-height:44px;box-sizing:border-box;padding:8px 12px;font:700 16px inherit;font-family:inherit;text-transform:uppercase;border:1px solid var(--line);border-radius:10px;background:var(--bg);color:var(--fg)}.td form button{min-height:44px;padding:0 16px;border:1px solid var(--gold);border-radius:10px;background:transparent;color:inherit;font-weight:700;font-size:15px;font-family:inherit;cursor:pointer;transition:transform .12s ease-out}.td form button:active{transform:scale(.97)}.td form button:hover{background:rgba(214,170,88,.16)}";document.head.appendChild(s)}
function nut(){var l=list();btns.forEach(function(b){var m=b.getAttribute("data-td"),on=l.indexOf(m)>=0;b.setAttribute("aria-pressed",String(on));b.textContent=(on?"★ Đang theo dõi ":"☆ Theo dõi ")+m})}
var nhac="",lan=0;
function ve(){if(!box)return;var l=list().slice(0,MAX),an=box.hasAttribute("data-an"),id=++lan;if(!l.length&&an){box.hidden=true;return}box.hidden=false;
 (l.length?Promise.all([get("/data/bctc/_soi.bin"),get("/data/c/live.bin"),get("/data/news.bin")]):Promise.resolve([0,0,0])).then(function(r){if(id!==lan)return;var S=r[0]||{},L=r[1]||{},N=(r[2]||{}).n||[];
  var h="<h2>Mã của tôi</h2><p>"+(l.length?(L.d?"Giá phiên "+dm(L.d)+" (nghìn đồng), ":"")+"đèn Soi 3 dòng theo thứ tự: lỗ lũy kế, lãi vay, dòng tiền kinh doanh.":"Lưu tối đa "+MAX+" mã đang cầm hoặc đang để ý. Mỗi lần quay lại sẽ thấy giá, đèn Soi 3 dòng và tin mới của từng mã. Danh sách chỉ nằm trong máy này, không cần đăng ký.")+"</p>";
  if(l.length)h+="<ul>"+l.map(function(m){var q=(L.b||{})[m],s=S[m],g="Chưa có giá",t=null,i;if(q&&q[3]){var p=q[5]?(q[3]/q[5]-1)*100:0;g=so(q[3]/100)+' <span class="'+(p>.004?"up":p<-.004?"dn":"")+'">'+(p>.004?"+":p<-.004?"−":"")+so(p)+"%</span>"}
   for(i=0;i<N.length;i++)if(N[i][3]===m){t=N[i];break}
   var u=t&&link(t[6]),den=s?s.rows.map(function(x){return e(x.ten)+": "+(D[x.den]||"")}).join("; "):"";
   return '<li><a class="m" href="/ma/'+m+'.html">'+m+'</a><span class="g">'+g+"</span>"+(s?'<span class="d" role="img" aria-label="'+den+'" title="'+den+'">'+s.rows.map(function(x){return '<i class="'+e(x.den)+'"></i>'}).join("")+"</span>":"<span></span>")+'<button type="button" class="x" data-x="'+m+'" aria-label="Bỏ theo dõi '+m+'">×</button>'+
    (t?'<span class="t">'+dm(t[1])+": "+(u?'<a href="'+e(u)+'" target="_blank" rel="noopener nofollow">'+e(t[5])+"</a>":e(t[5]))+"</span>":"")+"</li>"}).join("")+"</ul>";
  h+='<form autocomplete="off"><input maxlength="3" placeholder="Thêm mã, VD: HPG" aria-label="Thêm mã theo dõi" autocapitalize="characters"><button type="submit">Thêm mã</button></form><p aria-live="polite">'+e(nhac)+"</p>";
  h+=cai();box.innerHTML=h;nhac=""})}
/* E8: mời thêm vào màn hình chính. Android/Chrome: nút mở hộp thoại của máy. iPhone: Safari không cho mở tự động nên ghi cách làm. */
function cai(){if(W.navigator.standalone||(W.matchMedia&&matchMedia("(display-mode:standalone)").matches))return"";
 if(W.hnCai)return'<p class="cai">Mở lại nhanh, xem được cả khi mất mạng:</p><form class="cai" onsubmit="return false"><button type="button" data-cai>Thêm vào màn hình chính</button></form>';
 return /iPhone|iPad/.test(navigator.userAgent)&&/Safari/.test(navigator.userAgent)&&!/CriOS|FxiOS|FBAN|FBAV|Zalo/.test(navigator.userAgent)?'<p class="cai">Mở lại nhanh trên iPhone: bấm nút Chia sẻ của Safari, chọn "Thêm vào MH chính".</p>':""}
function moi(){nut();ve()}
css();nut();
document.addEventListener("click",function(v){var b=v.target.closest&&v.target.closest("[data-td]");if(b){toggle(b.getAttribute("data-td"));moi()}});
if(box){box.addEventListener("click",function(v){var k=v.target.closest("[data-cai]");if(k&&W.hnCai){var H=W.hnCai;W.hnCai=null;H.prompt();H.userChoice.then(function(r){try{if(W.hnDo)hnDo("moi_man_hinh_chinh",{chon:r.outcome})}catch(x){}ve()}).catch(ve);return}var b=v.target.closest("[data-x]");if(b){toggle(b.getAttribute("data-x"));moi()}});
 box.addEventListener("submit",function(v){v.preventDefault();var m=(box.querySelector("input").value||"").trim().toUpperCase(),l=list();
  if(!ok(m))nhac="Mã cổ phiếu gồm 3 ký tự, ví dụ HPG.";else if(l.indexOf(m)>=0)nhac=m+" đã có trong danh sách.";else if(l.length>=MAX)nhac="Đã đủ "+MAX+" mã. Bỏ bớt một mã rồi thêm "+m+".";
  else{get("/data/c/live.bin").then(function(L){if(L&&L.b&&!L.b[m])nhac="Chưa thấy mã "+m+" trên bảng giá, anh chị kiểm tra lại.";else{toggle(m);nhac="Đã lưu "+m+"."}moi()});return}ve()});
 if(W.HN&&HN.watch)HN.watch.on(moi);document.addEventListener("hn-cai",function(){if(!box.contains(document.activeElement))ve()});W.addEventListener("storage",function(v){if(v.key==="hn_watch"&&!W.HN)moi()});ve()}
})();
