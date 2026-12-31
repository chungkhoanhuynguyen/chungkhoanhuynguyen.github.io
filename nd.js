/* Trang /lai-suat-va-chung-khoan.html: gửi bảng ảnh cho bạn; đoạn chữ được chép tự kèm dòng nguồn. */
(function(){var d=document,U="https://chungkhoanhuynguyen.com/lai-suat-va-chung-khoan.html",T="Lãi suất 2027 và chứng khoán, Chứng Khoán Huy Nguyễn";
d.querySelectorAll(".nd-gui").forEach(function(b){var F=null,cu=b.textContent;
function nap(){return F||(F=fetch(b.dataset.a).then(function(r){if(!r.ok)throw 0;return r.blob()}).then(function(x){return new File([x],"chung-khoan-huy-nguyen.png",{type:"image/png"})}))}
function bao(t){b.textContent=t;setTimeout(function(){b.textContent=cu},2500)}
function link(){if(navigator.share)return navigator.share({title:T,url:U}).catch(function(){});
if(navigator.clipboard)return navigator.clipboard.writeText(U).then(function(){bao("Đã chép đường dẫn")},function(){bao("Bấm Lưu ảnh rồi gửi")});bao("Bấm Lưu ảnh rồi gửi")}
if(navigator.canShare&&"IntersectionObserver" in window)new IntersectionObserver(function(x,o){if(x[0].isIntersecting){o.disconnect();nap().catch(function(){F=null})}}).observe(b);
b.addEventListener("click",function(){if(!navigator.canShare)return link();
nap().then(function(f){if(!navigator.canShare({files:[f]}))return link();return navigator.share({files:[f],title:T,text:T+"\n"+U}).catch(function(e){if(e&&e.name!=="AbortError")link()})},function(){F=null;link()})})});
var a=d.querySelector("main article");if(a)a.addEventListener("copy",function(e){var s=String(d.getSelection()||"");if(s.length<40||!e.clipboardData)return;
e.clipboardData.setData("text/plain",s+"\n\nNguồn: Chứng Khoán Huy Nguyễn, "+U);e.preventDefault()})})();
