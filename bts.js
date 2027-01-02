/* C6 (Phòng Web 26/12/2026): nút gửi bản tin sáng – mở bảng chia sẻ của máy (Zalo, Messenger…); máy không có thì chép vào bộ nhớ tạm. Không gửi dữ liệu đi đâu. */
(function(){
var b=document.getElementById('bts-gui'),o=document.getElementById('bts-5'),m=document.getElementById('bts-bao');
if(!b||!o)return;
var U=location.origin+'/ban-tin-sang.html?utm_source=chia_se';
function tin(){var d=document.querySelector('.meta'),t=['BẢN TIN SÁNG – '+(d?d.textContent.replace(/^Cập nhật /,''):'')];
[].forEach.call(o.children,function(l){var h=l.querySelector('.h');t.push('• '+h.textContent+': '+l.textContent.slice(h.textContent.length).trim())});return t.join('\n')}
function bao(s){m.textContent=s}
function chep(s){if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(s).then(function(){bao('Đã chép bản tin. Mở Zalo và dán vào khung chat.')},function(){bao('Máy không cho chép tự động. Anh chị sao chép đường dẫn: '+U)});else bao('Anh chị sao chép đường dẫn: '+U)}
b.hidden=false;
b.addEventListener('click',function(){var s=tin();
if(navigator.share)navigator.share({title:document.title,text:s,url:U}).catch(function(x){if(!x||x.name!=='AbortError')chep(s+'\n'+U)});else chep(s+'\n'+U)});
})();
