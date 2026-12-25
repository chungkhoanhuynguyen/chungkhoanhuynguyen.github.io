/* Tách từ index.html (E3 – 02/12/2026): chỉ tải khi cuộn gần mục. */
(function(){
var $=function(i){return document.getElementById(i)},sec=$('soichart');if(!sec)return;
var UP='#1f8a57',DN='#c43c32',COL={ma20:'#d08a1e',ma50:'#6a2d86',ma200:'#2b6cb0'};
var H=window.HN,esc=H.esc,nf=H.nf,pc=H.pc,vf=H.vf,cls=H.cls,ls=H.ls,mob=H.mob,FL=H.FL,SM=H.SM;
var IDXN={VNINDEX:'VN-Index',VN30:'VN30',VN30F1M:'Phái sinh',HNX:'HNX-Index',VN100:'VN100'};
var st={sym:'VNINDEX',tf:'D',r:126,ind:{ma20:1,ma50:1,ma200:0,bb:0,rsi:1,macd:0}},sv=ls.get('hn_ch',null);
if(sv&&typeof sv==='object'){if(/^[A-Z0-9]{2,10}$/.test(sv.sym||''))st.sym=sv.sym;if(/^[DWM]$/.test(sv.tf||''))st.tf=sv.tf;if([0,63,126,250].indexOf(sv.r)>=0)st.r=sv.r;if(sv.ind)for(var k in st.ind)if(k in sv.ind)st.ind[k]=sv.ind[k]?1:0}
var save=function(){ls.set('hn_ch',st)};
var KQ=null,TOP=null,EV=null,NW=null,chart=null,ser={},cur=null,inited=false,seq=0,A={},L=null;
function kq(){if(KQ)return Promise.resolve(KQ);return H.get('data/kqkd.bin').then(function(j){KQ={};(j.items||[]).forEach(function(x){if(!KQ[x.s]||x.date>KQ[x.s].date)KQ[x.s]=x});return KQ}).catch(function(){KQ={};return KQ})}
function top(){if(TOP)return Promise.resolve(TOP);return H.get('data/rs.bin').then(function(j){TOP=(j.top||[]).map(function(r){return r.s});return TOP}).catch(function(){TOP=[];return TOP})}
function evn(){if(EV&&NW)return Promise.resolve();return Promise.all([H.get('data/ev.bin').then(function(j){EV=j.e||[]}).catch(function(){EV=[]}),H.get('data/news.bin').then(function(j){NW=j.n||[]}).catch(function(){NW=[]})])}
var iso=H.iso,row=H.row;
function agg(b,tf){if(tf==='D')return b;var out=[],k0=null,g=null;b.forEach(function(x){var k;if(tf==='W'){var d=Date.parse(x.time+'T00:00:00Z'),w=(new Date(d).getUTCDay()+6)%7;k=iso(d-w*864e5)}else k=x.time.slice(0,7);if(k!==k0){if(g)out.push(g);k0=k;g={time:x.time,open:x.open,high:x.high,low:x.low,close:x.close,volume:x.volume}}else{if(x.high>g.high)g.high=x.high;if(x.low<g.low)g.low=x.low;g.close=x.close;g.volume+=x.volume}});if(g)out.push(g);return out}
function sma(c,n){var o=[],s=0;for(var i=0;i<c.length;i++){s+=c[i];if(i>=n)s-=c[i-n];o.push(i>=n-1?s/n:null)}return o}
function ema(c,n){var o=[],k=2/(n+1),e=null,s=0,cnt=0;for(var i=0;i<c.length;i++){var v=c[i];if(v==null){o.push(null);continue}if(e==null){s+=v;cnt++;if(cnt===n){e=s/n;o.push(e)}else o.push(null);continue}e=v*k+e*(1-k);o.push(e)}return o}
function rsi(c,n){var o=[null],g=0,l=0;for(var i=1;i<c.length;i++){var d=c[i]-c[i-1],u=d>0?d:0,w=d<0?-d:0;if(i<=n){g+=u;l+=w;if(i===n){g/=n;l/=n;o.push(l===0?100:100-100/(1+g/l))}else o.push(null)}else{g=(g*(n-1)+u)/n;l=(l*(n-1)+w)/n;o.push(l===0?100:100-100/(1+g/l))}}return o}
function boll(c,n,k){var m=sma(c,n),u=[],d=[];for(var i=0;i<c.length;i++){if(m[i]==null){u.push(null);d.push(null);continue}var s=0;for(var j=i-n+1;j<=i;j++)s+=(c[j]-m[i])*(c[j]-m[i]);var sd=Math.sqrt(s/n);u.push(m[i]+k*sd);d.push(m[i]-k*sd)}return[m,u,d]}
function ln(b,v){var o=[];for(var i=0;i<b.length;i++)if(v[i]!=null)o.push({time:b[i].time,value:v[i]});return o}
function msg(t){if(chart){chart.remove();chart=null}$('chv').style.height='';$('chv').innerHTML='<div class="ch-load">'+esc(t)+'</div>';$('chlg').innerHTML=''}
function isIdx(e){return e&&e[1]==='I'}
function head(){var e=cur.e,b=cur.bars,x=b[b.length-1],p=b.length>1?b[b.length-2].close:x.open,ch=x.close-p;
 $('chp').textContent=nf(x.close,2);$('chd').className=cls(ch);$('chd').textContent=(ch>0?'+':ch<0?'−':'')+nf(Math.abs(ch),2)+' ('+pc(ch/p*100)+')';
 var t=x.time.split('-'),u=(isIdx(e)?'điểm':'nghìn đồng')+' · phiên '+t[2]+'/'+t[1]+'/'+t[0],sym=cur.sym;$('cht').textContent=u;
 H.live().then(function(v){if(cur&&cur.sym===sym&&v&&v.d===x.time&&v.t)$('cht').textContent=u+', cập nhật '+v.t})}
function setHead(e){$('chs').textContent=e[0];$('chn').textContent=e[2]||'';$('chx').textContent=FL[e[1]]||'';$('chp').textContent='';$('chd').textContent='';$('cht').textContent=''}
function render(keep){
 var LW=window.LightweightCharts,b=agg(cur.bars,st.tf),el=$('chv'),m=mob(),prev=null;
 if(chart&&keep){try{prev=chart.timeScale().getVisibleLogicalRange()}catch(e){}}
 if(chart){chart.remove();chart=null}el.innerHTML='';ser={};
 var hR=m?84:100,hM=m?96:112,ext=(st.ind.rsi?hR:0)+(st.ind.macd?hM:0),hMain=m?300:400;
 if(sec.classList.contains('chmax')){var avail=window.innerHeight-el.getBoundingClientRect().top-14;hMain=Math.max(260,avail-ext)}
 el.style.height=(hMain+ext)+'px';
 var pf={type:'custom',minMove:0.01,formatter:function(p){return nf(p,2)}};
 el.classList.add('wmk');chart=LW.createChart(el,{autoSize:true,
  layout:{background:{type:'solid',color:'#ffffff'},textColor:'#5f5a69',fontSize:m?10:11,fontFamily:getComputedStyle(document.body).fontFamily,attributionLogo:true,panes:{separatorColor:'#ebe7f0',separatorHoverColor:m?'rgba(0,0,0,0)':'rgba(106,45,134,.10)',enableResize:!m}},
  grid:{vertLines:{color:'#f4f1f7'},horzLines:{color:'#f4f1f7'}},
  rightPriceScale:{borderColor:'#e1dde8',scaleMargins:{top:.08,bottom:.24}},
  timeScale:{borderColor:'#e1dde8',rightOffset:4,minBarSpacing:1.2,tickMarkFormatter:function(t,ty){var s=typeof t==='string'?t:typeof t==='object'?t.year+'-'+String(t.month).padStart(2,'0')+'-'+String(t.day).padStart(2,'0'):iso(t*1000);if(ty===0)return s.slice(0,4);if(ty===1)return 'T'+(+s.slice(5,7));return s.slice(8,10)+'/'+s.slice(5,7)}},
  crosshair:{mode:0,vertLine:{color:'rgba(106,45,134,.4)',labelBackgroundColor:'#4c2766'},horzLine:{color:'rgba(106,45,134,.4)',labelBackgroundColor:'#4c2766'}},
  localization:{locale:'vi-VN',dateFormat:'dd/MM/yyyy'},
  handleScroll:{mouseWheel:false,pressedMouseMove:true,horzTouchDrag:true,vertTouchDrag:false},
  handleScale:{mouseWheel:false,pinch:true,axisPressedMouseMove:true}});
 var c=b.map(function(x){return x.close});
 ser.k=chart.addSeries(LW.CandlestickSeries,{upColor:UP,downColor:DN,borderUpColor:UP,borderDownColor:DN,wickUpColor:UP,wickDownColor:DN,priceFormat:pf,priceLineColor:'rgba(106,45,134,.6)'},0);
 ser.k.setData(b.map(function(x){return{time:x.time,open:x.open,high:x.high,low:x.low,close:x.close}}));
 ser.v=chart.addSeries(LW.HistogramSeries,{priceFormat:{type:'volume'},priceScaleId:'vol',lastValueVisible:false,priceLineVisible:false},0);
 ser.v.priceScale().applyOptions({scaleMargins:{top:.8,bottom:0}});
 ser.v.setData(b.map(function(x){return{time:x.time,value:x.volume,color:x.close>=x.open?'rgba(31,138,87,.32)':'rgba(196,60,50,.32)'}}));
 var line=function(v,col,w,pane,dash){var s=chart.addSeries(LW.LineSeries,{color:col,lineWidth:w,lineStyle:dash?2:0,priceLineVisible:false,lastValueVisible:false,crosshairMarkerVisible:false,priceFormat:pf},pane||0);s.setData(ln(b,v));return s};
 A={};['ma20','ma50','ma200'].forEach(function(k){if(st.ind[k]){A[k]=sma(c,+k.slice(2));line(A[k],COL[k],k==='ma200'?2:1.5)}});
 if(st.ind.bb){var q=boll(c,20,2);A.bb=q;line(q[1],'rgba(141,136,153,.9)',1);line(q[2],'rgba(141,136,153,.9)',1);line(q[0],'rgba(141,136,153,.7)',1,0,1)}
 var pane=1,rp=0,mp=0;
 if(st.ind.rsi){rp=pane++;A.rsi=rsi(c,14);var s=chart.addSeries(LW.LineSeries,{color:'#6a2d86',lineWidth:1.5,priceLineVisible:false,lastValueVisible:true,crosshairMarkerVisible:false,priceFormat:{type:'custom',minMove:.1,formatter:function(p){return nf(p,0)}},autoscaleInfoProvider:function(){return{priceRange:{minValue:0,maxValue:100}}}},rp);s.setData(ln(b,A.rsi));s.priceScale().applyOptions({scaleMargins:{top:.1,bottom:.1}});
  s.createPriceLine({price:70,color:'rgba(196,60,50,.55)',lineWidth:1,lineStyle:2,axisLabelVisible:false});s.createPriceLine({price:30,color:'rgba(31,138,87,.55)',lineWidth:1,lineStyle:2,axisLabelVisible:false})}
 if(st.ind.macd){mp=pane++;var e12=ema(c,12),e26=ema(c,26),md=c.map(function(_,i){return e12[i]!=null&&e26[i]!=null?e12[i]-e26[i]:null}),sg=ema(md,9),hs=md.map(function(v,i){return v!=null&&sg[i]!=null?v-sg[i]:null});A.macd=[md,sg,hs];
  var mf={type:'custom',minMove:.01,formatter:function(p){return nf(p,2)}};var h=chart.addSeries(LW.HistogramSeries,{priceLineVisible:false,lastValueVisible:false,priceFormat:mf},mp);h.setData(ln(b,hs).map(function(p){return{time:p.time,value:p.value,color:p.value>=0?'rgba(31,138,87,.45)':'rgba(196,60,50,.45)'}}));
  var l1=chart.addSeries(LW.LineSeries,{color:'#2b6cb0',lineWidth:1.5,priceLineVisible:false,lastValueVisible:false,crosshairMarkerVisible:false,priceFormat:mf},mp);l1.setData(ln(b,md));
  var l2=chart.addSeries(LW.LineSeries,{color:'#d08a1e',lineWidth:1.5,priceLineVisible:false,lastValueVisible:false,crosshairMarkerVisible:false,priceFormat:mf},mp);l2.setData(ln(b,sg));h.priceScale().applyOptions({scaleMargins:{top:.12,bottom:.08}})}
 try{var ps=chart.panes();ps[0].setStretchFactor(hMain);if(rp&&ps[rp])ps[rp].setStretchFactor(hR);if(mp&&ps[mp])ps[mp].setStretchFactor(hM)}catch(e){}
 try{LW.createTextWatermark(chart.panes()[0],{horzAlign:'center',vertAlign:'center',lines:[{text:cur.sym,color:'rgba(106,45,134,0.07)',fontSize:m?46:76,fontStyle:'bold'}]})}catch(e){}
 var n=b.length,ts=chart.timeScale();
 if(prev)ts.setVisibleLogicalRange(prev);else if(!st.r)ts.fitContent();else{var k=Math.max(12,Math.round(st.r/(st.tf==='W'?5:st.tf==='M'?21:1)));ts.setVisibleLogicalRange({from:n-k,to:n+3})}
 cur.view=b;leg(n-1);
 chart.subscribeCrosshairMove(function(p){var i=p&&p.point&&p.logical!=null?Math.round(p.logical):n-1;if(i<0||i>=n)i=n-1;leg(i)});
 el.onpointerdown=function(){if(chart&&!el.classList.contains('act')){chart.applyOptions({handleScroll:{mouseWheel:true},handleScale:{mouseWheel:true}});el.classList.add('act')}};
 el.onmouseleave=function(){if(chart){chart.applyOptions({handleScroll:{mouseWheel:false},handleScale:{mouseWheel:false}})}el.classList.remove('act')};
}
function leg(i){var b=cur.view,x=b&&b[i];if(!x)return;var p=i>0?b[i-1].close:x.open,ch=(x.close/p-1)*100,c=cls(ch),t=x.time.split('-');
 var h='<span class="lg-d">'+(st.tf==='M'?'Tháng '+(+t[1])+'/'+t[0]:(st.tf==='W'?'Tuần từ ':'')+t[2]+'/'+t[1]+'/'+t[0])+'</span><span>Mở <b>'+nf(x.open)+'</b></span><span>Cao <b>'+nf(x.high)+'</b></span><span>Thấp <b>'+nf(x.low)+'</b></span><span>Đóng <b class="'+c+'">'+nf(x.close)+'</b> <i class="'+c+'">'+pc(ch)+'</i></span><span>KL <b>'+vf(x.volume)+'</b></span>';
 ['ma20','ma50','ma200'].forEach(function(k){if(A[k]&&A[k][i]!=null)h+='<span style="color:'+COL[k]+'">'+k.toUpperCase()+' <b style="color:inherit">'+nf(A[k][i])+'</b></span>'});
 if(A.rsi&&A.rsi[i]!=null)h+='<span>RSI <b>'+nf(A.rsi[i],1)+'</b></span>';
 if(A.macd&&A.macd[0][i]!=null)h+='<span>MACD <b>'+nf(A.macd[0][i])+'</b></span>';
 $('chlg').innerHTML=h}
function lockCard(sym){var ix=SM[sym]&&SM[sym][1]==='I';if(ix)return '<div class="ci"><b>Nhận định thị trường</b><p>Huy Nguyễn chia sẻ nhận định thị trường hằng ngày trong nhóm Zalo miễn phí.</p><a class="ci-a" href="/z/web.html" target="_blank" rel="noopener">Vào nhóm Zalo</a></div>';
 var B=(cur&&cur.sym===sym&&cur.bars||[]).slice(-250),hi=null,lo=null;B.forEach(function(x){if(x.high>0&&(hi==null||x.high>hi))hi=x.high;if(x.low>0&&(lo==null||x.low<lo))lo=x.low});
 return '<div class="ci"><b>Mốc giá 52 tuần · '+esc(sym)+'</b>'+(hi&&lo?'<dl class="ci-m"><dt>Cao nhất 52 tuần</dt><dd>'+nf(hi)+'</dd><dt>Thấp nhất 52 tuần</dt><dd>'+nf(lo)+'</dd><dt>Biên độ</dt><dd>'+nf((hi/lo-1)*100,1)+'%</dd></dl>':'<p>Chưa có dữ liệu 52 tuần.</p>')+'<p>Kế hoạch giao dịch phụ thuộc số vốn và mức chịu rủi ro của từng người, Huy Nguyễn hỗ trợ riêng 1:1.</p><a class="ci-a" href="https://zalo.me/0365188286" target="_blank" rel="noopener">Hỏi về '+esc(sym)+' qua Zalo</a></div>'}
function kqCard(sym){var r=KQ&&KQ[sym],V={pos:['up','Tích cực'],mid:['mid','Trung tính'],neg:['dn','Tiêu cực']};
 if(!r)return '<div class="ci"><b>Đánh giá BCTC</b><p>Chưa có đánh giá kết quả kinh doanh cho '+esc(sym)+'.</p><a class="ci-a" href="https://zalo.me/0365188286" target="_blank" rel="noopener">Nhắn Zalo để hỏi về '+esc(sym)+' →</a></div>';
 var v=V[r.v]||V.mid;return '<div class="ci"><b>Đánh giá BCTC '+esc(r.q||'')+'</b><p><span class="pl '+v[0]+'">'+v[1]+'</span></p>'+((r.good||[]).length?'<ul class="g">'+r.good.slice(0,2).map(function(x){return '<li>'+esc(x)+'</li>'}).join('')+'</ul>':'')+((r.bad||[]).length?'<ul class="b">'+r.bad.slice(0,2).map(function(x){return '<li>'+esc(x)+'</li>'}).join('')+'</ul>':'')+'<button type="button" class="ci-a" data-kq="'+esc(sym)+'">Xem đánh giá đầy đủ →</button></div>'}
function info(){var e=cur.e,sym=cur.sym,b=cur.bars,c=b.map(function(x){return x.close}),n=c.length,x=c[n-1];
 var ma=function(k){return n>=k?c.slice(n-k).reduce(function(a,v){return a+v},0)/k:null},m20=ma(20),m50=ma(50),m200=ma(200),r=rsi(c,14)[n-1];
 var chg=function(k){return n>k?(x/c[n-1-k]-1)*100:null},y=b.slice(-250),hh=Math.max.apply(0,y.map(function(v){return v.high})),lw=Math.min.apply(0,y.map(function(v){return v.low}));
 var pv=b.slice(Math.max(0,n-21),n-1),av=pv.reduce(function(a,v){return a+v.volume},0)/Math.max(1,pv.length),vr=av?b[n-1].volume/av:null;
 var mas=[['MA20',m20],['MA50',m50],['MA200',m200]].filter(function(z){return z[1]!=null}),up=mas.filter(function(z){return x>=z[1]}).length;
 var tr=up===mas.length&&mas.length?['up','Xu hướng tăng','Giá nằm trên cả '+mas.length+' đường trung bình.']:up===0&&mas.length?['dn','Xu hướng giảm','Giá nằm dưới cả '+mas.length+' đường trung bình.']:['mid','Giằng co','Giá nằm trên '+up+'/'+mas.length+' đường trung bình.'];
 var rz=r==null?'':r>=70?'<span class="pl dn">Quá mua</span>':r<=30?'<span class="pl up">Quá bán</span>':'<span class="pl mid">Trung tính</span>';
 var h='<div class="ci"><b>Xu hướng giá</b>'+(TOP&&TOP.indexOf(sym)>=0?'<span class="top10b">★ Đang trong Top 10 khỏe #'+(TOP.indexOf(sym)+1)+'</span>':'')+'<p><span class="pl '+tr[0]+'">'+tr[1]+'</span> '+tr[2]+'</p><dl>'+mas.map(function(z){var d=(x/z[1]-1)*100;return '<dt>So với '+z[0]+' ('+nf(z[1])+')</dt><dd class="'+cls(d)+'">'+pc(d,1)+'</dd>'}).join('')+(r!=null?'<dt>RSI 14 phiên</dt><dd>'+nf(r,1)+' '+rz+'</dd>':'')+'</dl></div>';
 h+='<div class="ci"><b>Biến động giá</b><dl>'+[['1 tuần',5],['1 tháng',21],['3 tháng',63],['6 tháng',126],['1 năm',250]].map(function(z){var v=chg(z[1]);return '<dt>'+z[0]+'</dt><dd class="'+cls(v)+'">'+pc(v,1)+'</dd>'}).join('')+'<dt>Đỉnh 1 năm</dt><dd>'+nf(hh)+' <small class="neg">('+pc((x/hh-1)*100,1)+')</small></dd><dt>Đáy 1 năm</dt><dd>'+nf(lw)+' <small class="pos">('+pc((x/lw-1)*100,1)+')</small></dd>'+(vr?'<dt>KL so với TB 20 phiên</dt><dd>'+nf(vr,1)+' lần</dd>':'')+'</dl></div>';
 h+=isIdx(e)?'<div class="ci"><b>Toàn cảnh thị trường</b><p>Độ rộng, nhóm dẫn dắt, định giá P/E, P/B và bản đồ nhiệt sàn HOSE cập nhật trong phiên.</p><a class="ci-a" href="#thitruong">Xem mục Thị trường hôm nay →</a></div>':kqCard(sym);
 h+=lockCard(sym);$('chinfo').innerHTML=h}
function infoTV(e){$('chinfo').innerHTML='<div class="ci"><b>Biểu đồ TradingView</b><p>Mã sàn '+FL[e[1]]+' hiển thị bằng biểu đồ TradingView, có sẵn công cụ vẽ và hơn 100 chỉ báo (nút “Các chỉ báo” phía trên biểu đồ).</p></div>'+kqCard(e[0])+lockCard(e[0])}
/* ma chua co du lieu gia rieng (UPCoM, HNX, ma vua chuyen sang HOSE) dung bieu do TradingView */
function TV(e){return e[1]==='X'||e[1]==='U'||(e[1]==='H'&&!e[3])}
function tv(e){if(chart){chart.remove();chart=null}var el=$('chv'),m=mob();el.style.height=(sec.classList.contains('chmax')?Math.max(320,window.innerHeight-el.getBoundingClientRect().top-40):m?440:560)+'px';
 var cfg={autosize:true,symbol:(e[1]==='X'?'HNX:':e[1]==='H'?'HOSE:':'UPCOM:')+e[0],interval:'D',timezone:'Asia/Ho_Chi_Minh',theme:'light',style:'1',locale:'vi_VN',allow_symbol_change:false,hide_side_toolbar:m,withdateranges:true,details:false,hotlist:false,calendar:false,save_image:false,support_host:'https://www.tradingview.com','page-uri':location.host+location.pathname,utm_source:location.hostname,utm_medium:'widget',utm_campaign:'advanced-chart'};
 el.innerHTML='<iframe title="Biểu đồ '+esc(e[0])+'" src="https://www.tradingview-widget.com/embed-widget/advanced-chart/?locale=vi_VN#'+encodeURIComponent(JSON.stringify(cfg))+'" style="width:100%;height:100%;border:0;display:block" allowtransparency="true"></iframe>';
 var tc=document.querySelector('#chc .ch-tvc');if(!tc){tc=document.createElement('p');tc.className='ch-tvc';$('chc').appendChild(tc)}tc.innerHTML='Biểu đồ <a href="https://www.tradingview.com/" target="_blank" rel="noopener nofollow">TradingView</a>';$('chlg').innerHTML=''}
var EVC={tien:'t',cp:'c',dhcd:'d',ph:'p',cb:'w'},NWL={bctc:'BCTC',quyen:'Cổ tức & quyền',dhcd:'ĐHCĐ & nghị quyết',ns:'Nhân sự',nb:'Giao dịch nội bộ',khac:'Công bố khác'};
function dmy(d){var p=String(d||'').split('-');return p.length===3?p[2]+'/'+p[1]+'/'+p[0]:''}
function evCard(sym){var box=$('chinfo');if(!box)return;var old=box.querySelector('.ci-ev');if(old)old.remove();var today=H.vnNow().d;
 var ev=(EV||[]).filter(function(x){return x[0]===sym&&x[5]>=today}).slice(0,4),nw=(NW||[]).filter(function(x){return x[3]===sym}).slice(0,4);
 var h='<div class="ci ci-ev"><b>Sự kiện &amp; công bố của '+esc(sym)+'</b><div class="ci-ev2"><div><small class="ci-sub">Sự kiện sắp tới</small>'+(ev.length?'<ul class="evx">'+ev.map(function(x){return '<li><span class="evt '+(EVC[x[1]]||'')+'">'+esc(x[2])+'</span> '+esc(x[4])+' <b>'+dmy(x[5])+'</b>'+(x[6]?' · '+esc(x[6])+' '+dmy(x[7]):'')+(x[3]?'<br><span class="evn">'+esc(x[3])+'</span>':'')+'</li>'}).join('')+'</ul>':'<p class="evn">Chưa có sự kiện trong 75 ngày tới.</p>')+'</div>'+
  '<div><small class="ci-sub">Công bố thông tin 7 ngày</small>'+(nw.length?'<ul class="evx">'+nw.map(function(x){return '<li><span class="nwd">'+dmy(x[1]).slice(0,5)+'</span> <span class="evt n">'+esc(NWL[x[4]]||'')+'</span> '+esc(x[5])+(x[6]?' <a class="nwl" href="'+esc(/^https?:\/\//i.test(x[6])?x[6]:'#')+'" target="_blank" rel="noopener nofollow">Văn bản ↗</a>':'')+'</li>'}).join('')+'</ul>':'<p class="evn">Không có công bố mới trong 7 ngày.</p>')+'</div></div>'+
  '<a class="ci-a" href="#lichsk">Lịch sự kiện toàn thị trường →</a></div>';
 box.insertAdjacentHTML('beforeend',h)}
function markWatch(){var on=H.watch.has(st.sym);$('chw').setAttribute('aria-pressed',on);$('chw').textContent=on?'★ Đang theo dõi':'☆ Theo dõi'}
function chip(c,lab){return '<button type="button" class="qk'+(c===st.sym?' on':'')+'" data-q="'+esc(c)+'">'+esc(lab||c)+'</button>'}
function chips(){var h='<span class="qk-l">Chỉ số</span>'+['VNINDEX','VN30','VN30F1M','HNX'].filter(function(c){return c!=='HNX'||H.vnNow().d<'2026-12-28'}).map(function(c){return chip(c,IDXN[c])}).join('');
 var wl=H.watch.list();if(wl.length)h+='<span class="qk-l">★ Theo dõi</span>'+wl.slice(0,12).map(function(c){return chip(c)}).join('');
 if(TOP&&TOP.length)h+='<span class="qk-l">Top 10 khỏe</span>'+TOP.map(function(c){return chip(c)}).join('');$('chk').innerHTML=h}
function open(sym,scroll,user){sym=String(sym||'').toUpperCase().replace(/[^A-Z0-9]/g,'');if(!sym)return;init();
 if(scroll)H.scrollTo(sec);
 var tok=++seq;H.syms().then(function(){if(tok!==seq)return;var e=SM[sym];if(!e){msg('Không tìm thấy mã '+sym+'.');return}
  st.sym=sym;save();setHead(e);markWatch();chips();if(user){try{history.replaceState(null,'','#ma='+sym)}catch(_){}}
  var tc=document.querySelector('#chc .ch-tvc');if(tc&&!TV(e))tc.remove();
  if(TV(e)){sec.classList.add('tvmode');tv(e);kq().then(function(){if(tok===seq){infoTV(e);evn().then(function(){if(tok===seq)evCard(e[0])})}});return}
  sec.classList.remove('tvmode');if(!e[3]){msg('Mã '+sym+' chưa có dữ liệu biểu đồ.');$('chinfo').innerHTML='';return}
  if(!chart)$('chv').innerHTML='<div class="ch-load">Đang tải biểu đồ '+esc(sym)+'…</div>';
  Promise.all([H.lib(),H.bars(sym),kq(),top()]).then(function(a){if(tok!==seq)return;cur={sym:sym,e:e,bars:a[1]};render(false);head();info();chips();if(!isIdx(e))evn().then(function(){if(tok===seq)evCard(sym)})}).catch(function(){if(tok===seq)msg('Chưa tải được dữ liệu '+sym+', anh chị thử lại sau ít phút.')})}).catch(function(){msg('Chưa tải được danh sách mã, thử lại sau ít phút.')})}
function seg(id,key,get,set,keep){var box=$(id);var mark=function(){box.querySelectorAll('button').forEach(function(b){b.setAttribute('aria-pressed',String(get(b.dataset[key])))})};mark();
 box.addEventListener('click',function(ev){var b=ev.target.closest('button');if(!b)return;set(b.dataset[key]);save();mark();if(cur&&!sec.classList.contains('tvmode'))render(keep)})}
function init(){if(inited)return;inited=true;
 seg('chtf','tf',function(v){return v===st.tf},function(v){st.tf=v},false);
 seg('chr','r',function(v){return +v===st.r},function(v){st.r=+v},false);
 seg('chi','i',function(v){return !!st.ind[v]},function(v){st.ind[v]=st.ind[v]?0:1},true);
 $('chk').addEventListener('click',function(ev){var b=ev.target.closest('[data-q]');if(b)open(b.dataset.q,false,true)});
 $('chw').addEventListener('click',function(){H.watch.toggle(st.sym)});H.watch.on(function(){markWatch();chips()});
 $('chf').addEventListener('click',function(){var on=!sec.classList.contains('chmax');sec.classList.toggle('chmax',on);var g=sec.closest('.grp');if(g)g.classList.toggle('cvoff',on);document.documentElement.style.overflow=on?'hidden':'';this.setAttribute('aria-pressed',String(on));this.textContent=on?'✕ Thu nhỏ':'⤢ Phóng to';
  if(on)$('chc').scrollTop=0;var e=SM[st.sym];if(e&&TV(e))tv(e);else if(cur)render(true);if(!on)H.scrollTo(sec)});
 document.addEventListener('keydown',function(ev){if(ev.key==='Escape'&&sec.classList.contains('chmax'))$('chf').click()});
 $('chinfo').addEventListener('click',function(ev){var b=ev.target.closest('[data-kq]');if(!b)return;var s=$('kqs');if(s){s.value=b.dataset.kq;s.dispatchEvent(new Event('input',{bubbles:true}))}var t=$('bctc');if(t)H.scrollTo(t)});
 H.suggest($('chq'),$('chl'),function(c){open(c,false,true)});
 var rt;window.addEventListener('resize',function(){clearTimeout(rt);rt=setTimeout(function(){if(cur&&!sec.classList.contains('tvmode'))render(true)},250)});
 setInterval(function(){if(document.hidden||!cur||sec.classList.contains('tvmode')||!H.inSession())return;var sym=cur.sym;
  H.refreshLive().then(function(){return H.bars(sym)}).then(function(b){if(!cur||cur.sym!==sym)return;cur.bars=b;render(true);head()}).catch(function(){})},300000);
}
document.addEventListener('click',function(ev){var a=ev.target.closest('[data-sym]');if(!a||a.closest('#soichart .ch-quick'))return;ev.preventDefault();open(a.dataset.sym,true,true)});
H.chart={open:function(s,scroll){open(s,scroll!==false,true)}};
var hm=/^#ma=([A-Za-z0-9]{2,10})$/.exec(location.hash);
if(hm){st.sym=hm[1].toUpperCase();open(st.sym,true,false)}
else if('IntersectionObserver' in window){var watchSec=function(){var io=new IntersectionObserver(function(en){if(en.some(function(x){return x.isIntersecting})){io.disconnect();open(st.sym,false,false)}},{rootMargin:'350px 0px'});io.observe(sec)};if(document.readyState==='complete')watchSec();else window.addEventListener('load',function(){setTimeout(watchSec,300)},{once:true})}
else open(st.sym,false,false);
})();
