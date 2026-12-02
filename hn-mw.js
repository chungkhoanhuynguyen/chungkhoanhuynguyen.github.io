/* Tách từ index.html (E3 – 02/12/2026): chỉ tải khi cuộn gần mục. */
(function(){
var $=function(i){return document.getElementById(i)};if(!$('mw-lead'))return;
var NS='http://www.w3.org/2000/svg',UP='#1f8a57',DN='#c43c32',MID='#d8b24a';
var esc=function(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})};
var nf=function(x,d){return x==null?'–':Number(x).toLocaleString('vi-VN',{minimumFractionDigits:d||0,maximumFractionDigits:d||0})};
var pc=function(x){return x==null?'–':(x>0?'+':x<0?'−':'')+Math.abs(x).toFixed(2).replace('.',',')+'%'};
function svg(w,h,inner){return '<svg viewBox="0 0 '+w+' '+h+'" role="img" preserveAspectRatio="xMidYMid meet">'+inner+'</svg>'}
// tabs
var tabs=document.querySelectorAll('.mw-tabs .mt');
tabs.forEach(function(b){b.addEventListener('click',function(){tabs.forEach(function(x){x.setAttribute('aria-pressed',x===b)});
 document.querySelectorAll('#thitruong .mw-grid').forEach(function(g){var on=g.dataset.p===b.dataset.t;g.hidden=!on;if(on){g.style.animation='none';g.offsetHeight;g.style.animation='';}});});});
// biểu đồ đường 2 trục
function line(el,D,S,opt){
 var W=360,H=190,L=38,R=34,T=10,B=22,n=D.length;if(n<2){el.innerHTML='<p class="note">Chưa đủ dữ liệu.</p>';return}
 var x=function(i){return L+(W-L-R)*i/(n-1)};
 function rng(arr){var v=arr.filter(function(a){return a!=null}),mn=Math.min.apply(0,v),mx=Math.max.apply(0,v),p=(mx-mn)*.08||1;return[mn-p,mx+p]}
 var lv=[],rv=[];S.forEach(function(s){(s.ax==='r'?rv:lv).push.apply(s.ax==='r'?rv:lv,s.v)});
 var lr=rng(lv),rr=opt&&opt.rr?opt.rr:rng(rv);
 var y=function(v,r){return T+(H-T-B)*(1-(v-r[0])/(r[1]-r[0]))};
 var g='';for(var k=0;k<=4;k++){var yy=T+(H-T-B)*k/4,vl=lr[1]-(lr[1]-lr[0])*k/4,vr=rr[1]-(rr[1]-rr[0])*k/4;
  g+='<line x1="'+L+'" x2="'+(W-R)+'" y1="'+yy+'" y2="'+yy+'" stroke="#ebe7f0"/><text x="'+(L-5)+'" y="'+(yy+4)+'" text-anchor="end">'+nf(vl)+'</text><text x="'+(W-R+5)+'" y="'+(yy+4)+'">'+nf(vr,opt&&opt.rd!=null?opt.rd:0)+'</text>';}
 var st=Math.max(1,Math.round(n/4));for(var i=0;i<n;i+=st){var d=D[i];g+='<text x="'+x(i)+'" y="'+(H-5)+'" text-anchor="middle">'+d.slice(8,10)+'/'+d.slice(5,7)+'</text>';}
 if(opt&&opt.avg!=null){var ya=y(opt.avg,rr);g+='<line x1="'+L+'" x2="'+(W-R)+'" y1="'+ya+'" y2="'+ya+'" stroke="#6a2d86" stroke-dasharray="4 4" opacity=".55"/><text x="'+(W-R-2)+'" y="'+(ya-4)+'" text-anchor="end" style="fill:#6a2d86">TB '+nf(opt.avg,2)+'</text>';}
 S.forEach(function(s){var r=s.ax==='r'?rr:lr,p=[];s.v.forEach(function(v,i){if(v!=null)p.push(x(i).toFixed(1)+','+y(v,r).toFixed(1))});
  if(s.fill){g+='<polygon points="'+x(0)+','+(H-B)+' '+p.join(' ')+' '+x(n-1)+','+(H-B)+'" fill="'+s.c+'" opacity=".09"/>'}
  g+='<polyline class="lr" pathLength="1" points="'+p.join(' ')+'" fill="none" stroke="'+s.c+'" stroke-width="'+(s.w||1.8)+'" stroke-linejoin="round"/>';});
 el.innerHTML=svg(W,H,g);
}
function ranges(key,draw){var box=document.querySelector('.mw-rg[data-c="'+key+'"]');var R=[['3T',63],['6T',126],['1N',250]];
 box.innerHTML=R.map(function(r,i){return '<button type="button" data-n="'+r[1]+'" aria-pressed="'+(i===2)+'">'+r[0]+'</button>'}).join('');
 box.querySelectorAll('button').forEach(function(b){b.addEventListener('click',function(){box.querySelectorAll('button').forEach(function(x){x.setAttribute('aria-pressed',x===b)});draw(+b.dataset.n)})});draw(250);}
function hist(h){
 var sl=function(a,n){return a.slice(-n)};
 try{flowp(h)}catch(e){}
 
 function val(k,lab){var all=h[k].filter(function(v){return v!=null}),avg=all.reduce(function(a,b){return a+b},0)/all.length;
  ranges(k,function(n){line($('mw-'+k),sl(h.dates,n),[{v:sl(h.vn,n),c:'#8d8899',fill:1,w:1.6},{v:sl(h[k],n),c:'#6a2d86',ax:'r',w:2}],{rd:k==='pb'?2:1,avg:avg})});
  var cur=all[all.length-1],mn=Math.min.apply(0,all),mx=Math.max.apply(0,all),pct=Math.round(100*all.filter(function(v){return v<=cur}).length/all.length);
  return {lab:lab,cur:cur,avg:avg,mn:mn,mx:mx,pct:pct};}
 window.__khMA=function(){var el=document.getElementById('kh-ma');if(!el||el.dataset.on)return;el.dataset.on='1';el.classList.remove('mw-lock');el.innerHTML='<header><b>Phân bổ thị trường</b><span class="mw-rg" data-c="ma"></span></header><div class="mw-c" id="mw-ma"></div><p class="mw-f"><span class="lgi"><i class="lg vn"></i>VN-Index (trái)</span> <span class="lgi"><i class="lg a50"></i>Tỷ lệ mã trên MA50</span> <span class="lgi"><i class="lg a200"></i>Trên MA200 (% phải)</span></p>';ranges('ma',function(n){line($('mw-ma'),sl(h.dates,n),[{v:sl(h.vn,n),c:'#8d8899',fill:1,w:1.6},{v:sl(h.a50,n),c:'#6a2d86',ax:'r'},{v:sl(h.a200,n),c:'#d08a1e',ax:'r'}],{rr:[0,100]})})};
 window.__khMA();
 var a=val('pe','P/E'),b=val('pb','P/B');
 function lv(p){return p<=30?['#e6f3ec','#1f8a57','Thấp trong 1 năm']:p>=70?['#fbeceb','#c43c32','Cao trong 1 năm']:['#f6f0dc','#8a6a12','Quanh mức trung bình']}
 $('mw-dg-note').innerHTML=[a,b].map(function(o){var l=lv(o.pct);return '<span class="pill" style="background:'+l[0]+';color:'+l[1]+'">'+o.lab+' '+nf(o.cur,2)+' lần</span>'+l[2]+': trung bình 1 năm '+nf(o.avg,2)+', thấp nhất '+nf(o.mn,2)+', cao nhất '+nf(o.mx,2)+'. Hiện cao hơn '+o.pct+'% số phiên trong năm.'}).join('<br>')+
 '<br><span style="color:var(--mute);font-size:13px">Định giá thấp chưa chắc là tín hiệu mua, cần đọc cùng xu hướng lợi nhuận và dòng tiền.</span>';
}

function flowp(h){
 if(!h.ms||!h.sg)return; var box=$('mw-flow-box');box.hidden=false;
 var D=h.dates,V=h.vn,M=h.ms,G=h.sg,N=D.length,last=N-1;
 while(last>0&&M[last]==null)last--;
 var cur=M[last],sgn=G[last],prev=M[Math.max(0,last-5)];
 var st=$('fl-st');
 if(sgn===1){st.className='fl-st bot';st.innerHTML='<small>Trạng thái hiện tại</small><b>Thị trường đang tạo đáy</b><small>Dòng tiền đã rút mạnh, lực bán đang ở vùng cạn kiệt.</small>'}
 else if(sgn===-1){st.className='fl-st top';st.innerHTML='<small>Trạng thái hiện tại</small><b>Thị trường đang tạo đỉnh</b><small>Dòng tiền hưng phấn rất cao, rủi ro điều chỉnh lớn.</small>'}
 else if(sgn===-2){st.className='fl-st top';st.innerHTML='<small>Trạng thái hiện tại</small><b>Thị trường đang tạo đỉnh ngắn hạn</b><small>Dòng tiền đã nóng, dễ có nhịp điều chỉnh ngắn.</small>'}
 else{var up=cur>=prev;st.className='fl-st neu';st.innerHTML='<small>Trạng thái hiện tại</small><b>Dòng tiền '+(up?'đang mạnh dần':'đang yếu dần')+'</b><small>Thị trường ở vùng trung tính, chưa có tín hiệu tạo đáy hay tạo đỉnh.</small>'}
 $('fl-g').innerHTML='<div class="val">Sức mạnh dòng tiền: <b>'+nf(cur)+'</b>/100</div><div class="bar"><span class="mk" style="left:'+Math.max(0,Math.min(100,cur))+'%"></span></div><div class="lb"><span>Tạo đáy</span><span>Trung tính</span><span>Đỉnh ngắn hạn</span><span>Tạo đỉnh</span></div>';
 function draw(n){
  var a=Math.max(0,N-n),d=D.slice(a),v=V.slice(a),m=M.slice(a),g=G.slice(a),k=d.length;if(k<2)return;
  var cw=($('mw-fl').clientWidth||(window.innerWidth<600?380:700)),W=cw<520?420:720,H=cw<520?300:280,L=44,R=12,T1=10,B1=cw<520?178:168,T2=cw<520?192:182,B2=cw<520?268:252,x=function(i){return L+(W-L-R)*i/(k-1)},bw=(W-L-R)/(k-1);
  var vv=v.filter(function(z){return z!=null}),mn=Math.min.apply(0,vv),mx=Math.max.apply(0,vv),pd=(mx-mn)*.08||1;mn-=pd;mx+=pd;
  var y1=function(z){return T1+(B1-T1)*(1-(z-mn)/(mx-mn))},y2=function(z){return T2+(B2-T2)*(1-z/100)},o='';
  for(var i=0;i<k;i++){if(g[i]){o+='<rect x="'+(x(i)-bw/2).toFixed(1)+'" y="'+T1+'" width="'+(bw+.6).toFixed(1)+'" height="'+(B1-T1)+'" fill="'+(g[i]>0?'#bfe3cc':g[i]===-1?'#e9a39b':'#f8dcd8')+'" opacity=".8"/>'}}
  for(var j=0;j<=3;j++){var yy=T1+(B1-T1)*j/3,vl=mx-(mx-mn)*j/3;o+='<line x1="'+L+'" x2="'+(W-R)+'" y1="'+yy+'" y2="'+yy+'" stroke="#ebe7f0"/><text x="'+(L-5)+'" y="'+(yy+4)+'" text-anchor="end">'+nf(vl)+'</text>'}
  o+='<rect x="'+L+'" y="'+y2(25)+'" width="'+(W-L-R)+'" height="'+(y2(0)-y2(25))+'" fill="#e6f3ec"/><rect x="'+L+'" y="'+y2(100)+'" width="'+(W-L-R)+'" height="'+(y2(75)-y2(100))+'" fill="#f6d3cf"/><rect x="'+L+'" y="'+y2(75)+'" width="'+(W-L-R)+'" height="'+(y2(55)-y2(75))+'" fill="#fcefed"/>';
  o+='<line x1="'+L+'" x2="'+(W-R)+'" y1="'+y2(50)+'" y2="'+y2(50)+'" stroke="#ebe7f0"/><text x="'+(L-5)+'" y="'+(y2(100)+8)+'" text-anchor="end">Đỉnh</text><text x="'+(L-5)+'" y="'+(y2(0)-1)+'" text-anchor="end">Đáy</text>';
  var pv=[],pm=[];for(i=0;i<k;i++){if(v[i]!=null)pv.push(x(i).toFixed(1)+','+y1(v[i]).toFixed(1));if(m[i]!=null)pm.push(x(i).toFixed(1)+','+y2(m[i]).toFixed(1))}
  o+='<polygon points="'+x(0)+','+B1+' '+pv.join(' ')+' '+x(k-1)+','+B1+'" fill="#8d8899" opacity=".08"/><polyline class="lr" pathLength="1" points="'+pv.join(' ')+'" fill="none" stroke="#8d8899" stroke-width="1.7"/>';
  o+='<polygon points="'+x(0)+','+B2+' '+pm.join(' ')+' '+x(k-1)+','+B2+'" fill="#6a2d86" opacity=".14"/><polyline class="lr" pathLength="1" points="'+pm.join(' ')+'" fill="none" stroke="#6a2d86" stroke-width="2"/>';
  var s5=Math.max(1,Math.round(k/(W<500?3:5)));for(i=0;i<k;i+=s5){o+='<text x="'+x(i)+'" y="'+(H-10)+'" text-anchor="middle">'+d[i].slice(8,10)+'/'+d[i].slice(5,7)+'/'+d[i].slice(2,4)+'</text>'}
  $('mw-fl').innerHTML=svg(W,H,o);
 }
 ranges('fl',draw);var lw=$('mw-fl').clientWidth;window.addEventListener('resize',function(){var w=$('mw-fl').clientWidth;if(w&&w!==lw){lw=w;var b=document.querySelector('.mw-rg[data-c="fl"] [aria-pressed="true"]');draw(b?+b.dataset.n:250)}});
 // các giai đoạn tín hiệu
 var E=[],cu=null;for(var i=0;i<N;i++){var s=G[i];if(s){if(cu&&cu.s===s&&i-cu.e<=5){cu.e=i}else{cu={s:s,b:i,e:i};E.push(cu)}}}
 if(!E.length){$('fl-tb').innerHTML='';return}
 var pc2=function(a,b){if(a==null||b==null)return '–';var r=(b/a-1)*100;return '<span style="color:'+(r>=0?UP:DN)+'">'+(r>=0?'+':'−')+Math.abs(r).toFixed(1).replace('.',',')+'%</span>'};
 var fd=function(z){return z.slice(8,10)+'/'+z.slice(5,7)+'/<span class="y4">'+z.slice(0,2)+'</span>'+z.slice(2,4)};
 var rows=E.slice(-6).reverse().map(function(e){var a20=Math.min(N-1,e.b+20);return '<tr><td class="gd">'+fd(D[e.b])+(e.e>e.b?'<span class="e"> – '+fd(D[e.e])+'</span>':'')+'</td><td class="th"><span class="tg '+(e.s>0?'b':'t')+'">'+(e.s>0?'Tạo đáy':e.s===-1?'Tạo đỉnh':'Đỉnh ngắn hạn')+'</span></td><td class="r" data-l="VN-Index lúc đó">'+nf(V[e.b],2)+'</td><td class="r" data-l="Sau 20 phiên">'+(e.b+20<N?pc2(V[e.b],V[a20]):'–')+'</td><td class="r" data-l="Đến nay">'+pc2(V[e.b],V[last])+'</td></tr>'}).join('');
 $('fl-tb').innerHTML='<p style="font-size:13px;color:var(--mute);margin:10px 0 0">Những lần dòng tiền báo tín hiệu, VN-Index sau đó đi thế nào:</p><table data-tb="ok"><thead><tr><th>Ngày</th><th>Tín hiệu</th><th class="r">VN-Index lúc đó</th><th class="r">Sau 20 phiên</th><th class="r">Đến nay</th></tr></thead><tbody>'+rows+'</tbody></table>';
}
function meters(m){return [['Mã trên MA50 (xu hướng ngắn)',m.a50],['Mã trên MA200 (xu hướng dài)',m.a200]].map(function(r){var c=r[1]<20?DN:r[1]>80?UP:'#6a2d86';return '<div style="margin:8px 0 0"><div style="display:flex;justify-content:space-between;font-size:12.5px"><span>'+r[0]+'</span><b style="color:'+c+'">'+nf(r[1],1)+'%</b></div><div class="mw-bar" style="height:8px;background:#efebf4"><i style="width:'+r[1]+'%;background:'+c+'"></i></div></div>'}).join('')}
function live(m){
 $('mwu').textContent='Cập nhật '+m.updated+'.';
 // nhóm dẫn dắt
 var L=m.up.slice(0,10).concat(m.dn.slice(0,10).reverse()),W=360,H=170,T=14,B=30,mu=Math.max.apply(0,m.up.map(function(r){return r[1]}).concat([.01])),md=Math.max.apply(0,m.dn.map(function(r){return -r[1]}).concat([.01])),sc=(H-T-B)/(mu+md),z=T+mu*sc,bw=(W-6)/L.length,g='';
 g+='<line x1="0" x2="'+W+'" y1="'+z.toFixed(1)+'" y2="'+z.toFixed(1)+'" stroke="#d9d3e3"/>';
 L.forEach(function(r,i){var hh=Math.abs(r[1])*sc,xx=3+i*bw+bw*.14,w=bw*.72,up=r[1]>0,cx=(xx+w/2).toFixed(1);
  g+='<rect x="'+xx.toFixed(1)+'" y="'+(up?z-hh:z).toFixed(1)+'" width="'+w.toFixed(1)+'" height="'+Math.max(1,hh).toFixed(1)+'" rx="2" fill="'+(up?UP:DN)+'"><title>'+esc(r[0])+': '+(up?'+':'')+nf(r[1],2)+' điểm</title></rect>';
  g+='<text x="'+cx+'" y="'+(up?z-hh-3:z+hh+9).toFixed(1)+'" text-anchor="middle" style="font-size:7.5px">'+nf(Math.abs(r[1]),Math.abs(r[1])<1?2:1)+'</text>';
  g+='<text class="tk" x="'+cx+'" y="'+(H-4-(i%2)*11)+'" text-anchor="middle" style="font-size:8.5px">'+esc(r[0])+'</text>';});
 $('mw-lead').innerHTML=svg(W,H,g);
 var su=m.up.reduce(function(a,r){return a+r[1]},0),sd=m.dn.reduce(function(a,r){return a+r[1]},0);
 $('mw-lead-f').innerHTML='<span><i class="lg up"></i>10 mã kéo +'+nf(su,2)+' điểm</span><span><i class="lg dn"></i>10 mã giữ chân '+nf(sd,2)+' điểm</span>'+(m.vn&&m.vn[0]?'<span>VN-Index '+nf(m.vn[0],2)+' <b style="color:'+(m.vn[1]>=0?UP:DN)+'">'+pc(m.vn[1])+'</b></span>':'');
 // độ rộng
 var b=m.breadth,tot=b[0]+b[1]+b[2]||1;$('mw-br-n').textContent=tot+' mã';
 $('mw-br-big').innerHTML='<div class="u"><b>'+b[0]+'</b><small>Tăng '+Math.round(100*b[0]/tot)+'%</small></div><div class="m"><b>'+b[1]+'</b><small>Đứng '+Math.round(100*b[1]/tot)+'%</small></div><div class="d"><b>'+b[2]+'</b><small>Giảm '+Math.round(100*b[2]/tot)+'%</small></div>';
 var I=m.intraday||[];
 if(I.length>2){var w2=360,h2=120,n=I.length,X=function(i){return 30+(w2-36)*i/(n-1)},Y=function(v){return 6+(h2-26)*(1-v/tot)};
  var a1=[],a2=[];I.forEach(function(r,i){a1.push(X(i).toFixed(1)+','+Y(r[1]).toFixed(1));a2.push(X(i).toFixed(1)+','+Y(r[1]+r[2]).toFixed(1))});
  var gg='<polygon points="'+X(0)+','+Y(tot)+' '+a2.join(' ')+' '+X(n-1)+','+Y(tot)+'" fill="'+DN+'" opacity=".85"/>'+
   '<polygon points="'+X(0)+','+Y(0)+' '+a2.join(' ')+' '+X(n-1)+','+Y(0)+'" fill="'+MID+'" opacity=".9"/>'+
   '<polygon points="'+X(0)+','+Y(0)+' '+a1.join(' ')+' '+X(n-1)+','+Y(0)+'" fill="'+UP+'" opacity=".9"/>';
  [0,.5,1].forEach(function(k){gg+='<text x="26" y="'+(Y(tot*k)+4)+'" text-anchor="end">'+Math.round(100*k)+'%</text>'});
  var st=Math.max(1,Math.round(n/4));for(var i=0;i<n;i+=st)gg+='<text x="'+X(i)+'" y="'+(h2-4)+'" text-anchor="middle">'+I[i][0]+'</text>';
  $('mw-br').innerHTML=svg(w2,h2,gg)+meters(m);}
 else $('mw-br').innerHTML='<div class="mw-bar"><i style="flex-grow:'+b[0]+';background:'+UP+'"></i><i style="flex-grow:'+b[1]+';background:'+MID+'"></i><i style="flex-grow:'+b[2]+';background:'+DN+'"></i></div><p class="note" style="margin:6px 0 10px">Diễn biến theo giờ hiển thị khi thị trường mở cửa.</p>'+meters(m);
 // thanh khoản
 var V=m.topv,vm=V[0]?V[0][1]:1,h3=V.length*22+6,g3='';
 V.forEach(function(r,i){var y=i*22+4,w=Math.max(2,(360-120)*r[1]/vm);g3+='<text class="tk" x="0" y="'+(y+13)+'">'+esc(r[0])+'</text><rect x="44" y="'+y+'" width="'+w.toFixed(1)+'" height="16" rx="3" fill="'+(r[2]>0?UP:r[2]<0?DN:MID)+'" opacity=".85"/><text x="'+(48+w).toFixed(1)+'" y="'+(y+12)+'">'+nf(r[1],0)+' · '+pc(r[2])+'</text>'});
 $('mw-tv').innerHTML=svg(360,h3,g3);
 // bản đồ nhiệt
 function hc(c){var k=Math.min(1,Math.abs(c)/4);if(Math.abs(c)<0.005)return '#b8962e';return c>0?'rgb('+Math.round(120-90*k)+','+Math.round(170-50*k)+','+Math.round(130-60*k)+')':'rgb('+Math.round(214-30*k)+','+Math.round(110-70*k)+','+Math.round(100-60*k)+')'}
 $('mw-heat').innerHTML=m.heat.map(function(r,i){return '<div data-sym="'+esc(r[0])+'" class="'+(i<4?'h2':i<12?'h1':'')+'" style="background:'+hc(r[2])+'" title="'+esc(r[0])+' · '+esc(r[3])+' · vốn hóa '+nf(r[1])+' tỷ"><b>'+esc(r[0])+'</b><small>'+pc(r[2])+'</small></div>'}).join('');
 // ngành
 var Sx=m.sec.filter(function(r){return r[0]!=='Khác'}),sm=Math.max.apply(0,Sx.map(function(r){return Math.abs(r[1])}))||1,h4=Sx.length*21+6,g4='<line x1="230" x2="230" y1="0" y2="'+h4+'" stroke="#d9d3e3"/>';
 Sx.forEach(function(r,i){var y=i*21+3,w=Math.max(1.5,110*Math.abs(r[1])/sm),p=r[1]>=0;g4+='<text x="0" y="'+(y+12)+'" style="fill:var(--fg)">'+esc(r[0])+'</text><rect x="'+(p?230:230-w).toFixed(1)+'" y="'+y+'" width="'+w.toFixed(1)+'" height="15" rx="3" fill="'+(p?UP:DN)+'" opacity=".85"/><text x="'+(p?234+w:226-w).toFixed(1)+'" y="'+(y+12)+'" text-anchor="'+(p?'start':'end')+'">'+pc(r[1])+'</text>'});
 $('mw-sec').innerHTML=svg(360,h4,g4).replace('viewBox="0 0 360','viewBox="-4 0 368');
}
function load(){HN.get('data/mw.bin',1).then(live).catch(function(){$('mw-lead').innerHTML='<p class="note">Đang cập nhật số liệu thị trường.</p>'})}
var mwOn=false;HN.near('thitruong',function(){mwOn=true;load();HN.get('data/mwh.bin').then(hist).catch(function(){})},500);
setInterval(function(){if(mwOn&&!document.hidden&&HN.inSession())load()},300000);
// máy tính tích lũy
var A=$('tlA'),M=$('tlM');if(A&&M){var tr=function(v){return v>=1000?nf(v/1000,v%1000?2:0)+' tỷ':nf(v)+' triệu'};
 var upd=function(){var a=+A.value,mo=+M.value,i=a*0.10*mo/12;$('tlAo').textContent=tr(a);$('tlMo').textContent=mo+' tháng';$('tlR').textContent=tr(Math.round(i*10)/10);$('tlT').textContent='Tổng nhận về khoảng '+tr(Math.round((a+i)*10)/10);};
 A.addEventListener('input',upd);M.addEventListener('input',upd);upd();}
})();
