/* C3 + B2 (Phòng Web 24/12/2026): so sánh 100 triệu (tiết kiệm – vàng SJC – VN-Index) và tính lãi theo số tiền gửi. Chạy trên máy người dùng, cùng cách tính với ma.py. */
(function(){
var $=function(i){return document.getElementById(i)};
function num(i){var v=parseFloat(String($(i).value).replace(/\./g,'').replace(',','.'));return isFinite(v)&&v>0?v:0}
function vn(x,d){return (+x).toLocaleString('vi-VN',{maximumFractionDigits:d==null?0:d})}
function tr(x){return vn(x,x>=1000?0:1)}
function pc(x){return (x>=0?'+':'−')+vn(Math.abs(x),1)+'%'}
// --- B2: tiền lãi theo số tiền gửi
var L=$('ls-tien');
if(L){var f=function(){var t=num('ls-tien');document.querySelectorAll('#ls-b [data-r]').forEach(function(c){c.textContent=t?(t*c.getAttribute('data-r')/100).toLocaleString('vi-VN',{minimumFractionDigits:2,maximumFractionDigits:2}):'–'})};
 L.form.addEventListener('submit',function(e){e.preventDefault();f()});L.addEventListener('input',f);f()}
// --- C3
var F=$('ssf');if(!F)return;
var D=JSON.parse($('ss-o').getAttribute('data-t')),N=D.length,o=$('ss-o'),S=$('ss-thang');
// điểm: [ngày, vni, sjc mua vào, sjc bán ra, lãi 12 tháng]
function ngay(s){return Date.parse(s+'T00:00:00Z')/864e5}
function gui(i,j){var v=1,k=i;while(k+12<=j&&ngay(D[k+12][0])-ngay(D[k][0])>=360){v*=1+D[k][4]/100;k+=12}
 return v*(1+D[k][4]/100*(ngay(D[j][0])-ngay(D[k][0]))/365)}
function dmy(s){var a=s.split('-');return +a[2]+'/'+(+a[1])+'/'+a[0]}
function ve(R){var W=640,H=230,l=46,r=10,t=12,b=26,all=[].concat(R[0],R[1],R[2]),lo=Math.min.apply(0,all),hi=Math.max.apply(0,all),p=(hi-lo)*.06||1;lo-=p;hi+=p;var n=R[0].length;
 function X(i){return l+i*(W-l-r)/(n-1)}function Y(v){return t+(hi-v)*(H-t-b)/(hi-lo)}
 var g=[.08,.5,.92].map(function(q){var v=lo+(hi-lo)*q;return '<line x1="'+l+'" x2="'+(W-r)+'" y1="'+Y(v)+'" y2="'+Y(v)+'" class="gl"/><text x="'+(l-6)+'" y="'+(Y(v)+4)+'" text-anchor="end">'+vn(v)+'</text>'}).join('');
 var i0=N-n;[0,Math.floor(n/2),n-1].forEach(function(i,k){var d=D[i0+i][0].split('-');g+='<text x="'+X(i)+'" y="'+(H-6)+'" text-anchor="'+['start','middle','end'][k]+'">'+(+d[1])+'/'+d[0]+'</text>'});
 return '<figure class="vg"><svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="Số tiền theo từng tháng của ba cách để tiền">'+g+R.map(function(a,k){return '<polyline class="s'+k+'" points="'+a.map(function(v,i){return X(i).toFixed(1)+','+Y(v).toFixed(1)}).join(' ')+'"/>'}).join('')+'</svg><figcaption><i class="c0"></i>Tiết kiệm <i class="c1"></i>Vàng SJC <i class="c2"></i>VN-Index (triệu đồng)</figcaption></figure>'}
function tinh(){var P=num('ss-tien'),i=+S.value;if(!P){o.innerHTML='<p>Nhập số tiền ban đầu.</p>';return}
 var R=[[],[],[]];for(var j=i;j<N;j++){R[0].push(P*gui(i,j));R[1].push(P*D[j][2]/D[i][3]);R[2].push(P*D[j][1]/D[i][1])}
 var T=['Gửi tiết kiệm','Mua vàng SJC','Theo VN-Index'],h='<div class="vk ss3">';
 R.forEach(function(a,k){var c=a[a.length-1],m=Math.min.apply(0,a);h+='<div><p class="k">'+T[k]+'</p><p class="v">'+tr(c)+' tr</p><p class="k">'+pc((c/P-1)*100)+(k?'<br>Thấp nhất: '+tr(m)+' tr':'<br>Không có lúc giảm')+'</p></div>'});
 h+='</div>'+ve(R)+'<p class="vgt">Từ '+dmy(D[i][0])+' đến '+dmy(D[N-1][0])+'. "Thấp nhất" là mức thấp nhất tính theo cuối mỗi tháng trên đường đi. Quá khứ không đảm bảo tương lai.</p>';o.innerHTML=h}
F.addEventListener('input',tinh);F.addEventListener('change',tinh);F.addEventListener('submit',function(e){e.preventDefault();tinh()});tinh();
})();
