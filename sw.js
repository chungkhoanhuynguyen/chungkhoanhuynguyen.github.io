/* E8 (Phòng Web 2/1/2027) Mở lại được khi mất mạng. LUÔN lấy bản mới trên mạng trước; chỉ khi mất mạng mới trả bản đã lưu
   và báo cho trang biết bản đó lưu lúc nào (ph.js hiện dòng "Đang mất mạng").
   Không đụng trang game, truyện, trang riêng, tệp tải về, tên miền khác (giá trực tiếp, đo khách, quảng cáo).
   Muốn tắt hẳn: thay cả tệp bằng  self.addEventListener("install",function(){self.skipWaiting()});
   self.addEventListener("activate",function(e){e.waitUntil(caches.delete("hn-v1").then(function(){return self.registration.unregister()}))}); */
var KHO="hn-v1",MAX=140,LUU={};
var BO=/^\/(nhandinhthitruong|game|thienkiemmon|thuthanhlacduong|loanthelanhchua|tienlo|kiemtong|vuongquoc|z|tai|cdn-cgi|_[a-z]+)(\/|$)|\.(enc|mp4|mp3|xlsx|zip|xml|txt)$|\/sw\.js$/;
var LOI=["/","/soi-ma-mien-phi.html","/soima.js","/theo-doi.js","/ph.js","/hnbar.js","/data/bctc/_soi.bin","/data/c/live.bin","/data/news.bin"];
self.addEventListener("install",function(){self.skipWaiting()});
self.addEventListener("activate",function(e){e.waitUntil(caches.keys().then(function(k){return Promise.all(k.map(function(x){return /^hn-/.test(x)&&x!==KHO?caches.delete(x):0}))}).then(function(){return self.clients.claim()}))});
function khoa(u){return u.origin+u.pathname.replace(/\/index\.html$/,"/")}
function luu(k,r){if(!r||r.status!==200||r.type!=="basic"||r.redirected)return Promise.resolve();
 return r.blob().then(function(b){var h=new Headers(r.headers);h.set("x-hn-luu",String(Date.now()));h.delete("content-encoding");h.delete("content-length");
  return caches.open(KHO).then(function(c){return c.delete(k).then(function(){return c.put(k,new Response(b,{status:200,headers:h}))}).then(function(){return c.keys()}).then(function(ks){return Promise.all(ks.slice(0,Math.max(0,ks.length-MAX)).map(function(x){return c.delete(x)}))})})}).catch(function(){})}
function cu(k){return caches.open(KHO).then(function(c){return c.match(k)})}
var TRANG='<!doctype html><html lang="vi"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Đang mất mạng</title><style>body{margin:0;min-height:100vh;display:grid;place-items:center;background:#221535;color:#fff;font:16px/1.6 system-ui,sans-serif;text-align:center}main{padding:24px;max-width:420px}h1{font-size:24px;color:#f3d27a;margin:0 0 8px}a{display:inline-block;margin:12px 6px 0;padding:11px 18px;border-radius:10px;background:#f3d27a;color:#2a1640;font-weight:700;text-decoration:none}</style><main><h1>Đang mất mạng</h1><p>Trang này chưa được lưu trong máy. Khi có mạng lại, anh chị bấm Thử lại.</p><a href="">Thử lại</a><a href="/">Về trang chủ</a></main></html>';
self.addEventListener("fetch",function(e){var q=e.request,u;if(q.method!=="GET"||q.headers.has("range"))return;u=new URL(q.url);
 if(u.origin!==self.location.origin||BO.test(u.pathname))return;var k=khoa(u);
 var nav=q.mode==="navigate";
 e.respondWith(fetch(q).then(function(r){var b=r.clone();e.waitUntil(luu(k,b));return r},function(x){return cu(k).then(function(c){
  if(c){if(nav&&e.resultingClientId)LUU[e.resultingClientId]=+c.headers.get("x-hn-luu")||1;return c}
  if(nav)return new Response(TRANG,{status:503,headers:{"content-type":"text/html; charset=utf-8"}});throw x})}))});
/* trang hỏi: "luu?" = mình đang xem bản lưu lúc nào (0 = bản mới); "am" = lưu sẵn trang chủ + Soi mã khi người dùng thêm vào màn hình chính */
self.addEventListener("message",function(e){var i=e.source&&e.source.id;
 if(e.data==="luu?"&&e.ports[0])e.ports[0].postMessage(LUU[i]||0);
 if(e.data==="am")e.waitUntil(Promise.all(LOI.map(function(p){return fetch(p,{cache:"no-cache"}).then(function(r){return luu(self.location.origin+p,r)}).catch(function(){})})))});
