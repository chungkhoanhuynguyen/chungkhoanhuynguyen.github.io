/* ================= HIỆU ỨNG TRẬN + CHỦ TƯỚNG (3/12/2026) =================
 Chủ tướng 2 bên: hào quang, vòng phù văn (thời thần linh), cánh ánh sáng (Cửu Thiên/tầng trời), áo choàng, đại kỳ.
 Tuyệt kỹ: ⚡ lôi, 🗡 kiếm vũ, 🔥 hỏa, ❄ băng (thời thần linh trở đi); thời phàm nhân: hỏa tiễn, lăn đá.
 Ánh sáng dùng ảnh vẽ sẵn (glowSpr) + globalAlpha, KHÔNG dùng shadowBlur (rất tốn máy). */
const GLOW={};function glowSpr(col){let c=GLOW[col];if(c)return c;c=document.createElement('canvas');c.width=c.height=96;const g=c.getContext('2d'),gr=g.createRadialGradient(48,48,0,48,48,48);
 gr.addColorStop(0,col);gr.addColorStop(.3,col+'aa');gr.addColorStop(.65,col+'33');gr.addColorStop(1,col+'00');g.fillStyle=gr;g.fillRect(0,0,96,96);return GLOW[col]=c}
function bName(s){try{const b=B;if(s==0)return pname(P0());const d=b.cfg.D&&b.cfg.D[0];if(d)return pname(d);if(b.cfg.s)return (b.cfg.s.name||b.cfg.s.n||'')}catch(e){}return ''}
function capeAt(x,sy,f,S,col,t){X.fillStyle=col;X.beginPath();X.moveTo(x-f*1.5*S,sy);X.quadraticCurveTo(x-f*12*S,sy+3*S+Math.sin(t*4)*S,x-f*14*S,sy+15*S+Math.sin(t*5)*1.5*S);X.lineTo(x-f*5*S,sy+13*S);X.quadraticCurveTo(x-f*3*S,sy+6*S,x+f*1.5*S,sy+1*S);X.closePath();X.fill();
 X.fillStyle='rgba(0,0,0,.25)';X.beginPath();X.moveTo(x-f*10*S,sy+5*S);X.quadraticCurveTo(x-f*13*S,sy+10*S,x-f*14*S,sy+15*S+Math.sin(t*5)*1.5*S);X.lineTo(x-f*11*S,sy+14*S);X.closePath();X.fill()}
function wings(x,y,S,t,col){X.save();X.translate(x,y);X.globalCompositeOperation='lighter';X.globalAlpha=.42+.2*Math.sin(t*2.2);X.fillStyle=col+'cc';
 for(const sg of[-1,1]){const fl=Math.sin(t*2.4)*2*S;X.beginPath();X.moveTo(0,0);X.bezierCurveTo(sg*10*S,-14*S-fl,sg*27*S,-17*S-fl,sg*34*S,-9*S-fl);X.bezierCurveTo(sg*27*S,-7*S,sg*25*S,-2*S,sg*19*S,0);X.bezierCurveTo(sg*21*S,4*S,sg*14*S,5*S,sg*9*S,4*S);X.bezierCurveTo(sg*7*S,7*S,sg*3*S,5*S,0,3*S);X.fill()}
 X.globalAlpha=1;X.globalCompositeOperation='source-over';X.restore()}
function bHero(s,t,z){const b=B,H=b.hero[s];if(!b.ac[s][0]&&!b.ac[s][1]&&!b.ac[s][2])return;const dir=s?-1:1,S=Math.max(2.4,1.35/z)*(b.dvb?1.2:1),x=H.x,y=H.y,col=b.cols[s],gold=b.dvb?'#ffd56a':col,cult=!!(G.xian||G.tang||G.lk);
 const vx0=BC.x-W/2/z-60*S,vx1=BC.x+W/2/z+60*S;if(x<vx0||x>vx1)return;
 const r=24*S;X.globalAlpha=.5+.18*Math.sin(t*3+s*2);X.drawImage(glowSpr(gold),x-r,y-r*.5,2*r,r);X.globalAlpha=1;
 if(b.dvb&&!ULQ){X.save();X.translate(x,y);X.scale(1,.36);X.strokeStyle=cult?'rgba(255,226,140,.85)':col;X.lineWidth=1.3*S;X.beginPath();X.arc(0,0,19*S,t*1.4,t*1.4+4.4);X.stroke();X.lineWidth=.8*S;X.beginPath();X.arc(0,0,14*S,-t*2,-t*2+3.8);X.stroke();X.restore()}
 if(cult&&!ULQ)wings(x,y-21*S,S,t+s,s?'#ff9a7a':'#ffe7a0');
 // đại kỳ
 const px=x-dir*10*S;X.fillStyle='#3a2a1a';X.fillRect(px-.7*S,y-50*S,1.4*S,50*S);X.fillStyle='#ffd23a';CI(X,px,y-50.5*S,1.4*S);
 const wv=Math.sin(t*3+s)*2*S;X.fillStyle=col;X.beginPath();X.moveTo(px,y-49*S);X.quadraticCurveTo(px-dir*9*S,y-51*S+wv,px-dir*18*S,y-47*S+wv);X.lineTo(px-dir*18*S,y-36*S+wv);X.quadraticCurveTo(px-dir*9*S,y-39*S+wv,px,y-37*S);X.fill();
 X.fillStyle='rgba(255,255,255,.85)';X.font=`900 ${7*S}px system-ui`;X.textAlign='center';X.fillText(s?'⚔':'★',px-dir*9*S,y-40.5*S+wv);
 capeAt(x,y-25*S,dir,S,s?'#8a1d14':'#173f8a',t);
 X.save();X.translate(x,y);X.scale(S,S);soldier(0,0,'cav',col,dir,0,b.rc[s]);X.restore();
 if(H.c>0){X.globalAlpha=Math.min(1,H.c*2);X.drawImage(glowSpr(gold),x+dir*9*S-10*S,y-44*S,20*S,20*S);X.strokeStyle='#fff';X.lineWidth=1.6*S;X.beginPath();X.moveTo(x+dir*5*S,y-26*S);X.lineTo(x+dir*12*S,y-42*S);X.stroke();X.globalAlpha=1}
 const nm=bName(s);if(nm){const fs=Math.max(4.5*S,10/z);X.font=`800 ${fs}px system-ui,sans-serif`;X.textAlign='center';X.lineWidth=fs*.28;X.strokeStyle='rgba(0,0,0,.8)';X.strokeText(nm,x,y-56*S);X.fillStyle=s?'#ffb0a0':'#bfe3ff';X.fillText(nm,x,y-56*S)}}
function bolt(x0,y0,x1,y1,r,seed){X.beginPath();X.moveTo(x0,y0);const n=8;for(let k=1;k<n;k++){const q=k/n,j=(r[(k+seed)%r.length]-.5)*46;X.lineTo(x0+(x1-x0)*q+j,y0+(y1-y0)*q)}X.lineTo(x1,y1)}
function bFx(t,z){const b=B;if(!b.fx.length)return;const lw=Math.max(1,1/z);X.globalCompositeOperation='lighter';
 for(const f of b.fx){const p=f.t/f.d,a=Math.max(0,1-p),R=f.R,r=f.r;
  if(b.dvb&&p<.3){X.globalAlpha=(1-p/.3)*.8;X.strokeStyle=f.s?'#ffb08a':'#bfe8ff';X.lineWidth=3*lw;X.beginPath();X.moveTo(f.hx,f.hy-40);X.lineTo(f.x,f.y);X.stroke();X.globalAlpha=1}
  const k=f.k;
  if(k==0){if(p<.5){const sd=Math.floor(f.t*22);X.strokeStyle='rgba(140,200,255,.45)';X.lineWidth=7*lw;for(let j=0;j<3;j++){bolt(f.x+(r[j]-.5)*R,f.y-460,f.x+(r[j+3]-.5)*R*.6,f.y+(r[j+6]-.5)*R*.3,r,sd+j*3);X.stroke()}
    X.strokeStyle='#fff';X.lineWidth=2*lw;for(let j=0;j<3;j++){bolt(f.x+(r[j]-.5)*R,f.y-460,f.x+(r[j+3]-.5)*R*.6,f.y+(r[j+6]-.5)*R*.3,r,sd+j*3);X.stroke()}}
   X.globalAlpha=a;X.drawImage(glowSpr('#bfe4ff'),f.x-R*1.2,f.y-R*.6,R*2.4,R*1.2);X.globalAlpha=1;X.strokeStyle=`rgba(160,215,255,${a})`;X.lineWidth=3*lw;X.beginPath();X.ellipse(f.x,f.y,R*(.3+p),R*(.3+p)*.45,0,0,7);X.stroke()}
  else if(k==1){X.lineWidth=2.4*lw;for(let j=0;j<16;j++){const q=cl(p*1.7-r[j]*.6,0,1);if(q<=0)continue;const sx=f.x+(r[j]-.5)*1.6*R,sy=f.y+(r[(j+5)%18]-.5)*.8*R,yy=sy-260*(1-q);
    if(q<1){X.strokeStyle='#ffe9a0';X.beginPath();X.moveTo(sx,yy-26);X.lineTo(sx,yy);X.stroke();X.fillStyle='#fff';CI(X,sx,yy,2*lw)}else{X.globalAlpha=a;X.drawImage(glowSpr('#ffd56a'),sx-14,sy-7,28,14);X.globalAlpha=1}}
   X.strokeStyle=`rgba(255,215,110,${a})`;X.lineWidth=2.5*lw;X.beginPath();X.ellipse(f.x,f.y,R*(.4+.8*p),R*(.4+.8*p)*.45,0,0,7);X.stroke()}
  else if(k==2||k==10){const big=k==2,s2=big?R*2.2*(.5+p*.6):R*1.4;X.globalAlpha=a*(big?.95:.7);X.drawImage(glowSpr('#ff6a1a'),f.x-s2/2,f.y-s2*.3,s2,s2*.6);X.globalAlpha=1;
   if(big){X.fillStyle=`rgba(255,${150+60*a|0},60,${a})`;for(let j=0;j<12;j++){const fx=f.x+(r[j]-.5)*1.5*R,fy=f.y+(r[(j+4)%18]-.5)*.6*R,hh=(18+r[(j+7)%18]*34)*(.4+Math.sin(p*Math.PI));TRI(X,fx-6,fy,fx+6,fy,fx+(Math.sin(t*9+j)*4),fy-hh)}}
   else{X.strokeStyle='#ffb050';X.lineWidth=2*lw;for(let j=0;j<14;j++){const q=cl(p*1.6-r[j]*.5,0,1);if(q<=0||q>=1)continue;const tx=f.x+(r[j]-.5)*1.5*R,ty2=f.y+(r[(j+3)%18]-.5)*.6*R,sx=f.hx,sy=f.hy-30,px=sx+(tx-sx)*q,py=sy+(ty2-sy)*q-Math.sin(q*Math.PI)*120;X.beginPath();X.moveTo(px,py);X.lineTo(px-(tx-sx)*.03,py+6);X.stroke()}}}
  else if(k==3){X.globalAlpha=a;X.drawImage(glowSpr('#9ae6ff'),f.x-R*1.1,f.y-R*.55,R*2.2,R*1.1);X.globalAlpha=1;X.strokeStyle=`rgba(220,250,255,${a})`;X.lineWidth=2*lw;X.beginPath();
   for(let j=0;j<14;j++){const an=r[j]*6.28,ln=R*(.3+r[(j+2)%18]*.7)*Math.min(1,p*3);X.moveTo(f.x,f.y);X.lineTo(f.x+Math.cos(an)*ln,f.y+Math.sin(an)*ln*.45)}X.stroke()}
  else if(k==11){X.fillStyle='#6b5a48';for(let j=0;j<10;j++){const q=cl(p*1.8-r[j]*.6,0,1);if(q<=0||q>=1)continue;const sx=f.x+(r[j]-.5)*1.5*R,sy=f.y+(r[(j+5)%18]-.5)*.6*R;CI(X,sx,sy-200*(1-q),6+r[j]*6)}
   X.globalAlpha=a*.6;X.drawImage(glowSpr('#c8b090'),f.x-R,f.y-R*.4,R*2,R*.8);X.globalAlpha=1}}X.globalCompositeOperation='source-over'}
/* Hào quang + áo choàng cho tướng lớn trên bản đồ (người chơi, vua, tướng bậc ≥3) */
function mapHero(p,x,y,t,cav){const c=facC(p.fac),pl=p.kind=='pl',big=pl||p.kind=='king'||(p._gl||0)>=5,cult=!!(G&&(G.lk||G.xian||G.tang));
 const gc=pl?'#ffd56a':p.kind=='king'?'#e9b0ff':c.length==7?c:'#ffd56a';X.globalAlpha=.45+.2*Math.sin(t*3+x*.01);X.drawImage(glowSpr(gc),x-26,y-9,52,20);X.globalAlpha=1;
 if(cult&&big&&!LOWQ){X.save();X.translate(x,y+1);X.scale(1,.38);X.strokeStyle=pl?'rgba(255,225,130,.9)':'rgba(230,190,255,.8)';X.lineWidth=1.4;X.beginPath();X.arc(0,0,21,t*1.6,t*1.6+4.3);X.stroke();X.restore();
  for(let j=0;j<3;j++){const q=(t*.6+j/3+x*.001)%1;X.globalAlpha=1-q;X.fillStyle=pl?'#fff2b0':'#f0d0ff';CI(X,x+Math.sin(j*2.1+t)*12,y-q*34,1.4);X.globalAlpha=1}}
 if(cult&&pl&&!LOWQ)wings(x,y-(cav?30:24),.9,t,'#ffe7a0');
 capeAt(x,y-(cav?33:26),p.face||1,1.3,pl?'#8a1d14':c,t)}
