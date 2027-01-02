!function(t,e){var o,n,p,r;e.__SV||(window.posthog=e,e._i=[],e.init=function(i,s,a){function g(t,e){var o=e.split(".");2==o.length&&(t=t[o[0]],e=o[1]),t[e]=function(){t.push([e].concat(Array.prototype.slice.call(arguments,0)))}}(p=t.createElement("script")).type="text/javascript",p.crossOrigin="anonymous",p.async=!0,p.src=s.api_host.replace(".i.posthog.com","-assets.i.posthog.com")+"/static/array.js",(r=t.getElementsByTagName("script")[0]).parentNode.insertBefore(p,r);var u=e;for(void 0!==a?u=e[a]=[]:a="posthog",u.people=u.people||[],u.toString=function(t){var e="posthog";return"posthog"!==a&&(e+="."+a),t||(e+=" (stub)"),e},u.people.toString=function(){return u.toString(1)+".people (stub)"},o="init capture register register_once unregister identify reset get_distinct_id set_config opt_in_capturing opt_out_capturing captureException".split(" "),n=0;n<o.length;n++)g(u,o[n]);e._i.push([i,s,a])},e.__SV=1)}(document,window.posthog||[]);
/* D3 (Phòng Web 2/1/2027) Khách vào từ kênh nào: utm_source trên link → mã của Facebook/TikTok/Google → trang giới thiệu → trình duyệt trong app (Zalo, Facebook, TikTok thường không gửi trang giới thiệu).
   Giữ trong phiên (sessionStorage), gắn "nguon" vào mọi sự kiện PostHog và sự kiện ra khách GA4. Chỉ ghi tên kênh, không ghi ai. */
window.hnNguon=(function(){var K="hn_nguon",q=location.search,a=navigator.userAgent||"",h="",v="",m;
function kenh(x){x=String(x).toLowerCase();return /youtu/.test(x)?"youtube":/zalo/.test(x)?"zalo":/tiktok|musical_ly|bytedance|trill/.test(x)?"tiktok":/facebook|fb\.|^fb|messenger/.test(x)?"facebook":/instagram/.test(x)?"instagram":/threads/.test(x)?"threads":/mail\.google|gmail/.test(x)?"email":/google/.test(x)?"google":/bing\./.test(x)?"bing":/coccoc/.test(x)?"coccoc":/chatgpt|openai|perplexity|gemini|claude|copilot/.test(x)?"ai":""}
try{h=document.referrer?new URL(document.referrer).hostname:""}catch(x){}
if(m=q.match(/[?&]utm_source=([^&#]+)/)){try{m=decodeURIComponent(m[1])}catch(x){m=m[1]}v=kenh(m)||m.toLowerCase().replace(/[^a-z0-9_.-]/g,"").slice(0,30)}
if(!v)v=/[?&]gclid=/.test(q)?"google_ads":/[?&]ttclid=/.test(q)?"tiktok":/[?&]fbclid=/.test(q)?(/instagram/.test(h)?"instagram":"facebook"):/[?&]zarsrc=/.test(q)?"zalo":"";
var nha=h===location.hostname;
if(!v&&h&&!nha)v=kenh(h)||"web_khac";
try{if(!v)v=sessionStorage.getItem(K)||""}catch(x){}
if(!v)v=/Zalo/i.test(a)?"zalo":/FBAN|FBAV|FB_IAB/.test(a)?"facebook":/Instagram/.test(a)?"instagram":/musical_ly|BytedanceWebview|TikTok|trill/i.test(a)?"tiktok":"truc_tiep";
try{sessionStorage.setItem(K,v)}catch(x){}return v})();
/* E2 tốc độ (Phòng Web 11/12/2026): nạp PostHog sau lần chạm/cuộn đầu tiên hoặc 4 giây sau khi trang tải xong, để không chặn luồng chính lúc mở trang (Lighthouse 11/12: PostHog ~600–900 ms). Lượt xem trang vẫn được ghi khi thư viện nạp. */
(function(){var d=0,ev=["pointerdown","keydown","touchstart","scroll"];function go(){if(d)return;d=1;ev.forEach(function(k){removeEventListener(k,go,true)});
posthog.init("phc_kBiqTFqjEgpzyWq8hkNSfSAk258vUHAEiTr65P3uDHjz",{api_host:"https://eu.i.posthog.com",person_profiles:"identified_only",capture_pageview:false,capture_pageleave:true,autocapture:true});
posthog.register({nguon:hnNguon});posthog.capture("$pageview");}
ev.forEach(function(k){addEventListener(k,go,{capture:true,passive:true})});
if(document.readyState=="complete")setTimeout(go,4000);else addEventListener("load",function(){setTimeout(go,4000)});})();
document.addEventListener("click",function(ev){var a=ev.target&&ev.target.closest?ev.target.closest("a"):null;if(!a||!a.href)return;var h=a.href,k=h.indexOf("zalo.me")>=0?"bam_zalo":h.indexOf("youtube.com")>=0||h.indexOf("youtu.be")>=0?"bam_youtube":h.indexOf("tiktok.com")>=0?"bam_tiktok":h.indexOf("facebook.com")>=0?"bam_facebook":h.indexOf("tel:")==0?"bam_goi":null;if(k&&posthog.capture)posthog.capture(k,{den:h,trang:location.pathname});},true);
/* A4 (26/11/2026) đo nút ra khách – dùng chung mọi trang: zalo_1_1, zalo_nhom, mo_tk, soi_ma; gửi PostHog + gtag (nếu trang có), kèm tham số trang */
window.hnDo=function(ev,p){p=p||{};p.trang=location.pathname;p.nguon=hnNguon;try{if(window.gtag)gtag("event",ev,p)}catch(x){}try{if(window.posthog&&posthog.capture)posthog.capture(ev,p)}catch(x){}};
document.addEventListener("click",function(ev){var a=ev.target&&ev.target.closest?ev.target.closest("a[href]"):null;if(!a)return;var h=a.getAttribute("href")||"",u=a.href||h,k=null;
if(/zalo\.me\/0365188286/.test(u))k="zalo_1_1";else if(/zalo\.me\/g\/|\/z\/web\.html/.test(u)||/^z\/web\.html/.test(h))k="zalo_nhom";else if(/openaccount\.|\/mo-tai-khoan-chung-khoan\.html/.test(u))k="mo_tk";
if(k)hnDo(k,{den:u,chu:(a.textContent||"").trim().slice(0,60)});},true);
/* Nút "Gửi mã này để em soi cùng" (thẻ Soi 3 dòng): chép câu hỏi rồi mở Zalo 1:1 – cùng cơ chế ô id soima trang chủ */
document.addEventListener("click",function(ev){var b=ev.target&&ev.target.closest?ev.target.closest("[data-soima]"):null;if(!b)return;ev.preventDefault();
var m=(b.getAttribute("data-soima")||"").toUpperCase().replace(/[^A-Z0-9]/g,"");if(m.length<3)return;var c="Em chào anh Huy, anh xem giúp em mã "+m+" với ạ.";
var t=b.parentNode&&b.parentNode.querySelector(".s3t");try{navigator.clipboard.writeText(c);if(t)t.textContent="Đã chép sẵn câu hỏi về mã "+m+". Mở Zalo xong anh chị chỉ cần dán và gửi.";}catch(x){if(t)t.textContent="Mở Zalo xong anh chị nhắn: "+c;}
hnDo("soi_ma",{ma:m,noi:"the_soi3"});window.open("https://zalo.me/0365188286","_blank","noopener");});

/* E8 (Phòng Web 2/1/2027) Mở lại được khi mất mạng (/sw.js) + lời mời "Thêm vào màn hình chính" (theo-doi.js hiện nút). Không chạy ở trang game, truyện. */
(function(){var W=window,N=navigator,d=document;if(/^\/(nhandinhthitruong|game|thienkiemmon|thuthanhlacduong|loanthelanhchua|tienlo|kiemtong|vuongquoc)(\/|$)/.test(location.pathname))return;
W.addEventListener("beforeinstallprompt",function(e){W.hnCai=e;d.dispatchEvent(new Event("hn-cai"))});
W.addEventListener("appinstalled",function(){W.hnCai=null;hnDo("them_man_hinh_chinh");am();d.dispatchEvent(new Event("hn-cai"))});
function am(){if(N.serviceWorker)N.serviceWorker.ready.then(function(r){r.active.postMessage("am")}).catch(function(){})}
if(!N.serviceWorker||!(location.hostname==="chungkhoanhuynguyen.com"||W.hnThuSW))return;
var bar;function bao(t){if(!t){if(bar)bar.hidden=true;return}if(!bar){bar=d.createElement("p");bar.id="hnmang";bar.setAttribute("role","status");bar.style.cssText="margin:0;padding:10px 16px;background:#f3d27a;color:#2a1640;font:600 14px/1.45 system-ui,sans-serif;text-align:center";d.body.insertBefore(bar,d.body.firstChild)}bar.hidden=false;bar.textContent=t}
function gio(t){var x=new Date(t),z=function(n){return(n<10?"0":"")+n};return z(x.getHours())+":"+z(x.getMinutes())+" ngày "+z(x.getDate())+"/"+z(x.getMonth()+1)}
var cu=0;function xem(){bao(cu?"Đang mất mạng. Đây là bản lưu lúc "+gio(cu)+", giá và tin có thể đã cũ.":N.onLine===false?"Đang mất mạng. Giá và tin trên trang có thể đã cũ.":"")}
function chay(){if(N.serviceWorker.controller){var c=new MessageChannel();c.port1.onmessage=function(e){cu=e.data||0;xem()};N.serviceWorker.controller.postMessage("luu?",[c.port2])}else xem();
W.addEventListener("offline",xem);W.addEventListener("online",function(){if(cu)bao("Đã có mạng lại. Tải lại trang để xem số mới.");else xem()})}
if(d.body)chay();else d.addEventListener("DOMContentLoaded",chay);
function dk(){setTimeout(function(){N.serviceWorker.register("/sw.js",{updateViaCache:"none"}).catch(function(){});if(W.matchMedia&&matchMedia("(display-mode:standalone)").matches)am()},3000)}
if(d.readyState==="complete")dk();else W.addEventListener("load",dk)})();
