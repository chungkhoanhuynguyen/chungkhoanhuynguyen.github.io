/* C2 (Phòng Web 29/11): Phép thử nợ của nhà mình – 3 câu. Tính hoàn toàn trên máy người dùng, không gửi số đi đâu. */
(function(){
var $=function(i){return document.getElementById(i)},F=$('nof');if(!F)return;
function num(i){var v=String($(i).value).replace(/\./g,'').replace(',','.');v=parseFloat(v);return isFinite(v)&&v>=0?v:0}
function vn(x,d){return (+x).toLocaleString('vi-VN',{maximumFractionDigits:d==null?0:d})}
function den(c){return '<span class="nd nd-'+c+'" aria-hidden="true"></span>'}
function the(c,t,h){return '<div class="nt nt-'+c+'">'+den(c)+'<div><b>'+t+'</b><p>'+h+'</p></div></div>'}
function tinh(){var tn=num('no-thu'),tra=num('no-tra'),chi=num('no-chi'),tm=num('no-tm'),ts=num('no-ts'),du=num('no-du'),gg=Math.min(num('no-gg'),90),o=$('no-o');
 if(!tn){o.innerHTML='<p>Nhập thu nhập gia đình mỗi tháng để bắt đầu.</p>';return}
 var h='',c,x;
 /* Câu 1: thu nhập giảm một nửa còn trụ được bao lâu */
 var hut=chi+tra-tn/2;
 if(hut<=0){c='xanh';x='Thu nhập giảm một nửa vẫn đủ chi thiết yếu và trả nợ, còn dư <b>'+vn(-hut,1)+' triệu/tháng</b>.'}
 else{var th=tm/hut;c=th>=6?'xanh':(th>=3?'vang':'do');x='Thu nhập giảm một nửa thì mỗi tháng thiếu <b>'+vn(hut,1)+' triệu</b>. Tiền dự phòng '+vn(tm,0)+' triệu đỡ được khoảng <b>'+vn(th,1)+' tháng</b>'+(th>=6?' (đạt mốc 6 tháng).':' (chưa tới mốc 6 tháng).')}
 h+=the(c,'1. Thu nhập giảm một nửa, còn trả nổi 6 tháng?',x);
 /* Câu 2: trả nợ chiếm bao nhiêu phần thu nhập */
 var p=tra/tn*100;c=p<=30?'xanh':(p<=50?'vang':'do');
 h+=the(c,'2. Trả nợ có quá 30% thu nhập?','Tiền trả nợ mỗi tháng '+vn(tra,1)+' triệu = <b>'+vn(p,0)+'% thu nhập</b>. '+(p<=30?'Trong mốc 30%.':'Vượt mốc 30%: lãi tăng hoặc thu nhập giảm là áp lực ngay.'));
 /* Câu 3: bán gấp tài sản còn bao nhiêu sau khi trả hết nợ */
 if(ts||du){var thu=ts*(1-gg/100),con=thu+tm-du;c=con>=0?(du>0&&con<du*0.2?'vang':'xanh'):'do';
  h+=the(c,'3. Bán gấp tài sản, trả hết nợ còn bao nhiêu?','Bán gấp tài sản '+vn(ts,0)+' triệu, giả sử phải hạ giá '+vn(gg,0)+'%, thu về '+vn(thu,0)+' triệu. Cộng tiền dự phòng, trừ dư nợ '+vn(du,0)+' triệu: '+(con>=0?'còn lại <b>'+vn(con,0)+' triệu</b>.':'vẫn <b>thiếu '+vn(-con,0)+' triệu</b>.'))}
 else h+=the('xam','3. Bán gấp tài sản, trả hết nợ còn bao nhiêu?','Nhập giá trị tài sản và dư nợ còn lại để xem câu này.');
 o.innerHTML=h+'<p class="vgt">Đèn xanh, vàng, đỏ là mốc tự kiểm tra cho gia đình, không phải quy định của ngân hàng hay lời khuyên vay hoặc trả nợ.</p>'}
F.addEventListener('input',tinh);F.addEventListener('submit',function(e){e.preventDefault();tinh()});tinh();
})();
