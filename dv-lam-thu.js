/* Phòng Web 22/12/2026 – bước 2 dịch vụ kênh YouTube: form làm thử 1 video.
   Không lưu, không gửi dữ liệu lên máy chủ nào: chỉ soạn sẵn tin nhắn để khách tự gửi qua Zalo. */
(function(){var f=document.getElementById("ltf");if(!f)return;var o=document.getElementById("ltmsg"),s=document.getElementById("ltst");
function v(id){var x=document.getElementById(id);return x?x.value.trim():""}
function msg(){var L=["Chào anh Huy, tôi muốn làm thử 1 video cho kênh YouTube.","- Tên kênh / tên tôi: "+(v("lt1")||"(chưa điền)"),"- Khách tôi muốn có: "+v("lt2"),"- Đề tài video thử (mã hoặc sự kiện): "+(v("lt3")||"(để anh gợi ý)"),"- Giọng đọc: "+v("lt4"),"- Nhịp mong muốn: "+v("lt5")];if(v("lt6"))L.push("- Ghi chú: "+v("lt6"));L.push("(Gửi từ trang chungkhoanhuynguyen.com/dich-vu-kenh-youtube.html)");return L.join("\n")}
f.addEventListener("input",function(ev){if(ev.target!==o)o.value=msg()});f.addEventListener("change",function(ev){if(ev.target!==o)o.value=msg()});o.value=msg();
document.getElementById("ltgo").addEventListener("click",function(){var t=o.value||msg();var done=function(ok){s.textContent=ok?"Đã chép tin nhắn. Zalo đang mở: dán vào ô chat rồi gửi.":"Chưa chép tự động được: bấm vào ô tin nhắn bên dưới, chọn tất cả, chép rồi dán vào Zalo."};
try{if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(t).then(function(){done(1)},function(){o.select();done(0)})}else{o.select();done(document.execCommand&&document.execCommand("copy"))}}catch(e){done(0)}
try{window.posthog&&posthog.capture&&posthog.capture("dv_lam_thu_gui",{khach:v("lt2"),giong:v("lt4"),nhip:v("lt5"),co_de_tai:!!v("lt3")})}catch(e){}
setTimeout(function(){window.open("https://zalo.me/0365188286","_blank","noopener")},350)});
})();
