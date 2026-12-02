/* Tách từ index.html (E3 – 02/12/2026): chỉ tải khi cuộn gần mục. */
/* Hỏi đáp chuyên sâu PRO: mở bằng mã VIP (chỉ lưu bản băm), 2 câu/ngày, trả lời từ dữ liệu trên web. Không đưa điểm mua/bán. */
(function(){
var W=window,H=W.HN,sec=document.getElementById('hoidap');if(!H||!sec)return;
var $=function(i){return document.getElementById(i)},esc=H.esc,nf=H.nf;
var LIM=2;
var FD=null,KQ=null,NX=null,MED=null,busy=false,tries=0;
function g(k,d){try{var v=localStorage.getItem(k);return v?JSON.parse(v):d}catch(e){return d}}
function s(k,v){try{if(v==null)localStorage.removeItem(k);else localStorage.setItem(k,JSON.stringify(v))}catch(e){}}
function today(){return H.vnNow().d}
var WL=5,QS=null;/* QS: {day,wk,n,wn} từ máy chủ (theo tài khoản) */
function dayN(){return Math.floor((Date.now()+252e5)/864e5)}function wkN(d){return Math.floor((d+3)/7)}
function cnt(q){var d=dayN(),w=wkN(d);q=q||{};return{n:q.day===d?(q.n|0):0,wn:q.wk===w?(q.wn|0):0}}
function local(){return g('hn_q2',{})}
function remain(){var c=cnt(QS||local());return Math.max(0,Math.min(LIM-c.n,WL-c.wn))}
function AU(){return W.HN_AU||null}
function me(){var a=AU();return a&&a.user()}
function qref(){var a=AU(),u=me();return a&&u&&a.db()?a.db().collection('quota').doc(u.uid):null}
function pull(){var r=qref();if(!r)return Promise.resolve();return r.get().then(function(d){QS=d.exists?d.data():{}}).catch(function(e){QS=null})}
function charge(){var r=qref(),d=dayN(),w=wkN(d);function nx(q){var c=cnt(q);if(c.n>=LIM||c.wn>=WL)throw new Error('limit');return{day:d,wk:w,n:c.n+1,wn:c.wn+1}}
 if(!r)return Promise.reject(new Error('login'));
 var db=AU().db();return db.runTransaction(function(t){return t.get(r).then(function(s0){var v=nx(s0.exists?s0.data():{});t.set(r,v);return v})}).then(function(v){QS=v}).catch(function(e){if(e&&e.message==='limit')throw e;if(e&&/permission|PERMISSION/.test(e.code||e.message||'')){var v=nx(local());s('hn_q2',v);return}throw e})}
function hex(b){return Array.prototype.map.call(new Uint8Array(b),function(x){return('0'+x.toString(16)).slice(-2)}).join('')}
function sha(t){if(!(W.crypto&&crypto.subtle&&W.TextEncoder))return Promise.reject(new Error('nocrypto'));return crypto.subtle.digest('SHA-256',new TextEncoder().encode(t)).then(hex)}
function n(x,d){return x==null||!isFinite(x)?'–':nf(x,d)}
function pct(x){return x==null||!isFinite(x)?'–':(x>=0?'+':'−')+nf(Math.abs(x),1)+'%'}
function cl(x){return x>0?'up':x<0?'dn':''}

/* ---------- dữ liệu ---------- */
function fund(){if(FD)return Promise.resolve(FD);return H.get('data/fund.bin').then(function(j){var v=j.v||j||{f:[],d:{}},F=v.f||[],o={};Object.keys(v.d||{}).forEach(function(k){var a=v.d[k],r={};F.forEach(function(f,i){r[f]=a[i]});o[k]=r});FD=o;
 var big=Object.keys(o).map(function(k){return o[k]}).filter(function(r){return r.mc>=1000&&r.v10>=50000});MED={};
 ['pe','pb','roe','roa','dy'].forEach(function(k){var a=big.map(function(r){return r[k]}).filter(function(x){return x!=null&&isFinite(x)&&(k==='roe'||k==='roa'||x>0)}).sort(function(a,b){return a-b});MED[k]=a.length?a[a.length>>1]:null});return o})}
function kqkd(){if(KQ)return Promise.resolve(KQ);return H.get('data/kqkd.bin').then(function(j){var v=j.v||j||{};KQ={};(v.items||[]).forEach(function(x){if(x&&x.s&&!KQ[x.s])KQ[x.s]=x});return KQ}).catch(function(){KQ={};return KQ})}
function nx(){if(NX)return Promise.resolve(NX);return H.get('data/nx.bin').then(function(j){NX=(j&&j.v)||j||{};return NX}).catch(function(){NX={};return NX})}

/* ---------- hiểu câu hỏi ---------- */
var STOP={MUA:1,HAY:1,NAO:1,SAO:1,THE:1,CON:1,LAI:1,GIA:1,NEN:1,BAO:1,CHO:1,VAY:1,ROI:1,DAU:1,KIA:1,NAY:1,DAN:1,TAI:1,TOI:1,ANH:1,CHI:1,EM:1,PE:1,PB:1,ROE:1,ROA:1,EPS:1,MA:1,RSI:1,NN:1,USD:1,VND:1,BCTC:1,CP:1,CK:1,LN:1,LNST:1,DT:1,Q:1,QUY:1,NAM:1,VS:1,VOI:1,VA:1,HOI:1,BAN:1,LO:1,LOI:1,TOT:1,XAU:1,DINH:1,DAY:1,KHI:1,SAU:1,MOT:1,HAI:1,BA:1};
var IDX={VNINDEX:1,VN30:1,HNX:1,VN30F1M:1,UPCOM:1};
function tickers(q){var out=[],seen={};function add(t){t=t.toUpperCase();if(seen[t]||STOP[t]||IDX[t]||!H.SM[t])return;seen[t]=1;out.push(t)}
 (q.match(/\b[A-Z][A-Z0-9]{1,3}\b/g)||[]).forEach(add);
 if(!out.length)(q.match(/\b[a-zA-Z][a-zA-Z0-9]{2}\b/g)||[]).forEach(add);
 return out.slice(0,2)}
var INT={dg:/định giá|đắt|rẻ|p\/?e\b|p\/?b\b|giá trị|eps|bvps|hợp lý/i,kt:/kỹ thuật|xu hướng|\bma\s?\d|rsi|hỗ trợ|kháng cự|đỉnh|đáy|chart|biểu đồ|trend|sóng|tích lũy/i,bc:/bctc|báo cáo|kết quả|lợi nhuận|doanh thu|quý|kinh doanh|lãi|lỗ/i,ct:/cổ tức|chia/i,nn:/khối ngoại|nước ngoài|room/i};
function intents(q){var o=[];Object.keys(INT).forEach(function(k){if(INT[k].test(q))o.push(k)});return o}

/* ---------- kiến thức chung (khi câu hỏi không có mã) ---------- */
var FAQ=[
 [/p\/?e|hệ số giá trên lợi nhuận/i,'<b>P/E</b> = giá cổ phiếu ÷ lợi nhuận trên mỗi cổ phiếu (EPS). P/E 10 nghĩa là trả 10 đồng cho 1 đồng lợi nhuận mỗi năm. P/E thấp chưa chắc rẻ: cần so cùng ngành và xem lợi nhuận có bền không. Trung vị P/E thị trường hiện khoảng <b>{pe}</b> lần.'],
 [/p\/?b|giá trị sổ sách/i,'<b>P/B</b> = giá ÷ giá trị sổ sách mỗi cổ phiếu. Hay dùng cho ngân hàng, chứng khoán, doanh nghiệp nhiều tài sản. P/B dưới 1 có thể là rẻ, cũng có thể do tài sản kém chất lượng. Trung vị P/B thị trường hiện khoảng <b>{pb}</b> lần.'],
 [/roe|hiệu quả vốn/i,'<b>ROE</b> = lợi nhuận ÷ vốn chủ sở hữu, cho biết 100 đồng vốn của cổ đông tạo ra bao nhiêu đồng lãi mỗi năm. Doanh nghiệp tốt thường duy trì ROE trên 15% nhiều năm liền. Trung vị ROE thị trường hiện khoảng <b>{roe}%</b>.'],
 [/cắt lỗ|stop ?loss/i,'Cắt lỗ là đặt trước mức giá sẽ bán nếu mình sai. Nguyên tắc Huy Nguyễn hay nhắc: xác định mức cắt lỗ <b>trước</b> khi mua, thường 7–8% với cổ phiếu tăng trưởng, và không bình quân giá xuống khi xu hướng đã gãy. Công cụ tính ở mục <a href="#congcu">Quản trị rủi ro</a>.'],
 [/lãi suất|ngân hàng nhà nước|nhnn|bơm|hút|liên ngân hàng/i,'Lãi suất và thanh khoản là "nhịp thở" của chứng khoán: <b>nhà băng rút ống thở thì xách dép mà chạy, nhà băng bơm oxy thì xắn tay mà vào.</b> Lãi suất tiết kiệm tăng, NHNN hút tiền: thị trường thường khó lên. Lãi suất giảm, NHNN bơm ròng: dòng tiền quay lại cổ phiếu. Xem thêm mục <a href="#vimo">Vĩ mô</a> và <a href="#thegioi">lãi suất Fed</a>.'],
 [/cổ tức/i,'Cổ tức tiền mặt là tiền về tài khoản; cổ tức cổ phiếu chỉ chia nhỏ phần sở hữu, giá được điều chỉnh giảm tương ứng nên tổng tài sản không đổi ngay lúc chia. Tỷ suất cổ tức trung vị của các mã có chia hiện khoảng <b>{dy}%</b>.'],
 [/margin|vay ký quỹ|đòn bẩy/i,'Margin khuếch đại cả lãi lẫn lỗ: giảm 30% với tỷ lệ vay 1:1 là mất khoảng 60% vốn, chưa tính lãi vay. Chỉ nên dùng khi xu hướng thị trường thuận và luôn có mức cắt lỗ rõ ràng.'],
 [/bắt đáy|đáy thị trường/i,'Bắt đáy là đoán, còn mua khi xu hướng xác nhận là theo. Dấu hiệu đáy thường gặp: giá giữ được nền trong nhiều phiên, khối lượng giảm khi chỉnh, lãi suất và thanh khoản hệ thống chuyển sang thuận lợi. Đừng mua đuổi phiên tăng mạnh nhất.'],
 [/phân bổ|chia vốn|danh mục/i,'Một cách phân bổ đơn giản: không quá 20–25% vốn cho một mã, không quá 40% cho một ngành, luôn giữ một phần tiền mặt khi thị trường chưa rõ xu hướng. Danh mục cụ thể theo số vốn và khẩu vị rủi ro, Huy Nguyễn hỗ trợ riêng 1:1.']
];
function faq(q){for(var i=0;i<FAQ.length;i++)if(FAQ[i][0].test(q))return FAQ[i][1].replace('{pe}',n(MED&&MED.pe,1)).replace('{pb}',n(MED&&MED.pb,2)).replace('{roe}',n(MED&&MED.roe,1)).replace('{dy}',n(MED&&MED.dy,1));return null}

/* ---------- tính toán ---------- */
function ma(c,p){if(c.length<p)return null;var t=0;for(var i=c.length-p;i<c.length;i++)t+=c[i];return t/p}
function rsi(c,p){if(c.length<=p)return null;var gg=0,ll=0,i;for(i=1;i<=p;i++){var d=c[i]-c[i-1];d>0?gg+=d:ll-=d}gg/=p;ll/=p;for(i=p+1;i<c.length;i++){var e=c[i]-c[i-1];gg=(gg*(p-1)+Math.max(e,0))/p;ll=(ll*(p-1)+Math.max(-e,0))/p}return ll?100-100/(1+gg/ll):100}
function chg(c,k){return c.length>k?(c[c.length-1]/c[c.length-1-k]-1)*100:null}
function tech(b){var c=b.map(function(x){return x.close}).filter(function(x){return x>0});if(c.length<30)return null;var p=c[c.length-1],y=b.slice(-250),hi=0,lo=1e18;y.forEach(function(x){if(x.high>hi)hi=x.high;if(x.low>0&&x.low<lo)lo=x.low});
 var m20=ma(c,20),m50=ma(c,50),m200=ma(c,200),ab=[m20,m50,m200].filter(function(m){return m!=null&&p>m}).length,tot=[m20,m50,m200].filter(function(m){return m!=null}).length;
 return{p:p,t:b[b.length-1].time,m20:m20,m50:m50,m200:m200,rsi:rsi(c,14),w:chg(c,5),m:chg(c,21),q:chg(c,63),y:chg(c,250),hi:hi,lo:lo,tr:ab===tot?'Xu hướng tăng':ab===0?'Xu hướng giảm':'Giằng co',ab:ab,tot:tot}}
function dmy(d){var p=String(d||'').split('-');return p.length===3?p[2]+'/'+p[1]+'/'+p[0]:esc(d||'')}

/* ---------- trình bày ---------- */
function row(a,b,c){return '<tr><td>'+a+'</td><td class="r"><b>'+b+'</b></td><td class="r hd-s">'+(c||'')+'</td></tr>'}
function tbl(rows){return '<div class="kh-tw"><table class="kh-t">'+rows.join('')+'</table></div>'}
function vs(v,m,lowGood){if(v==null||m==null)return '';var hi=v>m;return (hi?'Cao hơn':'Thấp hơn')+' trung vị '+n(m,m<10?2:1)}
function block(t,body,on){return '<div class="hd-c'+(on?' on':'')+'"><h4>'+t+'</h4>'+body+'</div>'}
function secDG(sym,r){if(!r)return block('Định giá','<p class="hd-s">Chưa có chỉ số cơ bản cho '+esc(sym)+'.</p>');
 return tbl([row('P/E',n(r.pe,1),vs(r.pe,MED.pe)),row('P/B',n(r.pb,2),vs(r.pb,MED.pb)),row('EPS (đồng)',n(r.eps,0),''),row('BVPS (đồng)',n(r.bvps,0),''),row('ROE',n(r.roe,1)+'%',vs(r.roe,MED.roe)),row('ROA',n(r.roa,1)+'%',vs(r.roa,MED.roa)),row('Vốn hóa (tỷ)',n(r.mc,0),''),row('Beta',n(r.beta,2),r.beta>1.1?'Dao động mạnh hơn thị trường':r.beta<0.9?'Dao động ít hơn thị trường':'Gần thị trường')])+'<p class="hd-s">Trung vị tính trên các mã vốn hóa từ 1.000 tỷ, thanh khoản đủ lớn. Chỉ số cao hay thấp cần xem cùng ngành và chất lượng lợi nhuận.</p>'}
function secKT(sym,t){if(!t)return '<p class="hd-s">Chưa đủ dữ liệu giá cho '+esc(sym)+'.</p>';
 var r=[row('Giá đóng cửa '+dmy(t.t),n(t.p,2),''),row('Trạng thái',esc(t.tr),'Giá trên '+t.ab+'/'+t.tot+' đường trung bình')];
 [[20,t.m20],[50,t.m50],[200,t.m200]].forEach(function(m){if(m[1]!=null){var d=(t.p/m[1]-1)*100;r.push(row('MA'+m[0],n(m[1],2),'<span class="'+cl(d)+'">'+(d>=0?'Trên ':'Dưới ')+n(Math.abs(d),1)+'%</span>'))}});
 r.push(row('RSI 14',n(t.rsi,0),t.rsi>=70?'Vùng nóng':t.rsi<=30?'Vùng lạnh':'Trung tính'));
 r.push(row('1 tuần / 1 tháng','<span class="'+cl(t.w)+'">'+pct(t.w)+'</span> / <span class="'+cl(t.m)+'">'+pct(t.m)+'</span>',''));
 r.push(row('3 tháng / 1 năm','<span class="'+cl(t.q)+'">'+pct(t.q)+'</span> / <span class="'+cl(t.y)+'">'+pct(t.y)+'</span>',''));
 r.push(row('Đỉnh / đáy 1 năm',n(t.hi,2)+' / '+n(t.lo,2),'Cách đỉnh '+pct((t.p/t.hi-1)*100)));
 return tbl(r)+'<p class="hd-s">Giá điều chỉnh, nghìn đồng. Xem biểu đồ đầy đủ ở mục <a href="#soichart" data-ma="'+esc(sym)+'">Soi chart</a>.</p>'}
function secBC(sym,k){if(!k)return '<p class="hd-s">Chưa có đánh giá kết quả kinh doanh gần nhất của '+esc(sym)+'.</p>';var V={pos:['up','Tích cực'],mid:['mid','Trung tính'],neg:['dn','Tiêu cực']}[k.v]||['mid','Trung tính'];
 function ul(a){return a&&a.length?'<ul>'+a.map(function(x){return '<li>'+esc(x)+'</li>'}).join('')+'</ul>':''}
 return '<p><span class="hd-tag '+V[0]+'">'+V[1]+'</span> '+esc(k.q||'')+'</p>'+ul(k.info)+(k.good&&k.good.length?'<p class="hd-sub up">Điểm cộng</p>'+ul(k.good):'')+(k.bad&&k.bad.length?'<p class="hd-sub dn">Điểm cần lưu ý</p>'+ul(k.bad):'')}
function secCT(sym,r){return tbl([row('Tỷ suất cổ tức',n(r&&r.dy,1)+'%',r&&r.dy?vs(r.dy,MED.dy):'Chưa ghi nhận cổ tức tiền mặt gần đây')])}
function secNN(sym,r){return tbl([row('Khối ngoại sở hữu',n(r&&r.fo,1)+'%',''),row('Tỷ lệ cổ phiếu tự do',n(r&&r.ff,0)+'%','')])}
function one(sym,q){var it=intents(q),all=!it.length,r=FD[sym],k=KQ[sym],x=NX[sym],e=H.SM[sym]||[];
 return H.bars(sym).catch(function(){return []}).then(function(b){var t=tech(b||[]),P=[];
  function add(key,title,html){P.push([it.indexOf(key)>=0?0:1,block(title,html,it.indexOf(key)>=0)])}
  add('dg','Định giá & hiệu quả',secDG(sym,r));add('bc','Kết quả kinh doanh',secBC(sym,k));add('kt','Xu hướng giá',secKT(sym,t));
  if(all||it.indexOf('ct')>=0)add('ct','Cổ tức',secCT(sym,r));if(all||it.indexOf('nn')>=0)add('nn','Khối ngoại',secNN(sym,r));
  P.sort(function(a,b){return a[0]-b[0]});
  var head='<div class="hd-h"><b>'+esc(sym)+'</b> <span>'+esc(e[2]||'')+'</span>'+(t?' · <b>'+n(t.p,2)+'</b> <span class="'+cl(t.w)+'">'+pct(t.w)+' 1 tuần</span>':'')+'</div>';
  var nhd=x?block('Nhận định Huy Nguyễn','<p>'+esc(x)+'</p>',true):'';
  return head+nhd+P.map(function(p){return p[1]}).join('')})}
function two(a,b){return Promise.all([H.bars(a).catch(function(){return[]}),H.bars(b).catch(function(){return[]})]).then(function(bb){var ta=tech(bb[0]),tb=tech(bb[1]),ra=FD[a]||{},rb=FD[b]||{},ka=KQ[a],kb=KQ[b];
 var L={pos:'Tích cực',mid:'Trung tính',neg:'Tiêu cực'};
 function r(l,x,y){return '<tr><td>'+l+'</td><td class="r">'+x+'</td><td class="r">'+y+'</td></tr>'}
 var h='<div class="hd-h"><b>So sánh '+esc(a)+' và '+esc(b)+'</b></div><div class="kh-tw"><table class="kh-t"><thead><tr><th></th><th class="r">'+esc(a)+'</th><th class="r">'+esc(b)+'</th></tr></thead><tbody>'+
  r('Giá',ta?n(ta.p,2):'–',tb?n(tb.p,2):'–')+r('P/E',n(ra.pe,1),n(rb.pe,1))+r('P/B',n(ra.pb,2),n(rb.pb,2))+r('ROE',n(ra.roe,1)+'%',n(rb.roe,1)+'%')+r('Cổ tức',n(ra.dy,1)+'%',n(rb.dy,1)+'%')+r('Vốn hóa (tỷ)',n(ra.mc,0),n(rb.mc,0))+r('Khối ngoại',n(ra.fo,1)+'%',n(rb.fo,1)+'%')+
  r('Xu hướng',ta?esc(ta.tr):'–',tb?esc(tb.tr):'–')+r('1 tháng',ta?pct(ta.m):'–',tb?pct(tb.m):'–')+r('1 năm',ta?pct(ta.y):'–',tb?pct(tb.y):'–')+r('BCTC gần nhất',ka?esc(L[ka.v]||'')+' '+esc(ka.q||''):'–',kb?esc(L[kb.v]||'')+' '+esc(kb.q||''):'–')+'</tbody></table></div>';
 [a,b].forEach(function(s){if(NX[s])h+=block('Nhận định Huy Nguyễn về '+esc(s),'<p>'+esc(NX[s])+'</p>',true)});
 return h})}

/* ---------- giao diện ---------- */
var EX=['Định giá FPT hiện tại thế nào?','MSR kết quả kinh doanh quý 3?','So sánh VCB và TCB','HPG đang xu hướng gì?','P/E là gì?'];
function left(){var u=me();if(!u){$('hdleft').innerHTML='<button type="button" class="hd-b hd-lg" id="hdlg">Đăng nhập để đặt câu hỏi</button>';$('hdsb').disabled=true;return 0}var c=cnt(QS||local()),l=remain();$('hdleft').innerHTML='Hôm nay còn <b>'+Math.max(0,LIM-c.n)+'/'+LIM+'</b> câu · tuần này còn <b>'+Math.max(0,WL-c.wn)+'/'+WL+'</b>';$('hdsb').disabled=l<=0||busy;return l}
function isPro(){var a=AU(),p=a&&a.prof&&a.prof();return !!(me()&&p&&p.active)}
function view(){var on=isPro();$('hdlock').hidden=on;$('hdapp').hidden=!on;if(on){left();pull().then(left);if(!$('hdex').innerHTML)$('hdex').innerHTML=EX.map(function(x){return '<button type="button" class="hd-e">'+esc(x)+'</button>'}).join('');var hs=g('hn_qh',[]);if(hs.length&&!$('hda').innerHTML)$('hda').innerHTML='<p class="hd-s">Câu hỏi gần đây của anh chị:</p>'+hs.map(function(x){return '<div class="hd-q">'+esc(x.q)+' <small>'+esc(x.d)+'</small></div>'}).join('')}}
function ans(html,q){var d=new Date(Date.now()+7*36e5).toISOString().slice(11,16);return '<article class="hd-a"><div class="hd-q">'+esc(q)+' <small>'+d+'</small></div>'+html+'<p class="hd-foot">Thông tin tổng hợp từ dữ liệu trên web, tham khảo. Kế hoạch mua bán theo số vốn và khẩu vị rủi ro của từng người: <a href="https://zalo.me/0365188286" target="_blank" rel="noopener">trao đổi 1:1 với Huy Nguyễn</a>.</p></article>'}
function ask(q){q=String(q||'').replace(/\s+/g,' ').trim().slice(0,300);var out=$('hda');if(q.length<3||busy)return;if(!me()){var a=AU();if(a)a.open();return}if(left()<=0){out.insertAdjacentHTML('afterbegin','<p class="hd-m">Anh chị đã dùng hết lượt hỏi (tối đa '+LIM+' câu/ngày, '+WL+' câu/tuần). Nhắn Zalo 0365.188.286 nếu cần hỗ trợ thêm.</p>');return}
 busy=true;left();out.insertAdjacentHTML('afterbegin','<p class="hd-m" id="hdld">Đang tổng hợp dữ liệu…</p>');
 Promise.all([H.syms(),fund(),kqkd(),nx()]).then(function(){var t=tickers(q);
  if(!t.length){var f=faq(q);if(!f)return {h:'<p>Em chưa thấy mã cổ phiếu trong câu hỏi. Anh chị ghi rõ mã (ví dụ <b>FPT</b>, <b>MSR</b>) hoặc hỏi về P/E, P/B, ROE, cổ tức, cắt lỗ, lãi suất, margin, phân bổ vốn. Câu này không tính vào lượt hỏi.</p>',c:false};return {h:'<p>'+f+'</p><p class="hd-s">Thư viện bài học: <a href="/hoc/">chungkhoanhuynguyen.com/hoc</a></p>',c:true}}
  return (t.length>1?two(t[0],t[1]):one(t[0],q)).then(function(h){return {h:h,c:true}})})
 .then(function(r){return (r.c?charge():Promise.resolve()).then(function(){return r})}).then(function(r){var ld=$('hdld');if(ld)ld.remove();if(r.c){var hs=g('hn_qh',[]);hs.unshift({q:q,d:today().split('-').reverse().join('/')});s('hn_qh',hs.slice(0,6))}out.insertAdjacentHTML('afterbegin',ans(r.h,q));$('hdq').value=''})
 .catch(function(e){var ld=$('hdld');if(ld)ld.remove();var m=e&&e.message==='limit'?'Anh chị đã dùng hết lượt hỏi (tối đa '+LIM+' câu/ngày, '+WL+' câu/tuần).':e&&e.message==='login'?'Anh chị đăng nhập tài khoản để đặt câu hỏi.':'Dữ liệu đang cập nhật, anh chị thử lại sau ít phút. Lần này không tính lượt hỏi.';out.insertAdjacentHTML('afterbegin','<p class="hd-m">'+m+'</p>')})
 .then(function(){busy=false;left()})}
$('hdact').addEventListener('click',function(){var a=AU();if(a){a.load().catch(function(){});a.open()}else $('hdcm').textContent='Hệ thống tài khoản đang tải, anh chị thử lại sau vài giây.'});
$('hdqf').addEventListener('submit',function(e){e.preventDefault();ask($('hdq').value)});
$('hdq').addEventListener('keydown',function(e){if(e.key==='Enter'&&!e.shiftKey){e.preventDefault();ask(this.value)}});
$('hdex').addEventListener('click',function(e){var b=e.target.closest('.hd-e');if(b){$('hdq').value=b.textContent;$('hdq').focus()}});
$('hdleft').addEventListener('click',function(e){if(e.target.id==='hdlg'){var a=AU();if(a)a.open()}});
(function wait(k){var a=AU();if(!a){if(k<40)setTimeout(function(){wait(k+1)},300);return}var auto=false;try{auto=localStorage.getItem('hn_au')==='1'}catch(e){}if(auto)a.load().catch(function(){});var st='';setInterval(function(){var u=me(),p=a.prof&&a.prof(),k2=(u?u.uid:'')+'|'+(p&&p.active?1:0);if(k2!==st){st=k2;view();if(u&&p&&p.active)pull().then(left)}},1200)})(0);
$('hda').addEventListener('click',function(e){var a=e.target.closest('a[data-ma]');if(a&&H.chart&&H.chart.open){e.preventDefault();H.chart.open(a.getAttribute('data-ma'),true)}});
view();
})();
