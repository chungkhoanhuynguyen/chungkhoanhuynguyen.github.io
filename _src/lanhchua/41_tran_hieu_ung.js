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
 const r=32*S;X.globalAlpha=.5+.18*Math.sin(t*3+s*2);X.drawImage(glowSpr(gold),x-r,y-r*.5,2*r,r);X.globalAlpha=1;
 if(b.dvb&&!ULQ){X.save();X.translate(x,y);X.scale(1,.36);X.strokeStyle=cult?'rgba(255,226,140,.85)':col;X.lineWidth=1.3*S;X.beginPath();X.arc(0,0,19*S,t*1.4,t*1.4+4.4);X.stroke();X.lineWidth=.8*S;X.beginPath();X.arc(0,0,14*S,-t*2,-t*2+3.8);X.stroke();X.restore()}
 if(cult&&!ULQ)wings(x-dir*4*S,y-44*S,S*.75,t+s,s?'#ffb09a':'#fff2c8');
 // đại kỳ
 const px=x-dir*24*S,PY=26*S;X.fillStyle='#3a2a1a';X.fillRect(px-.7*S,y-50*S-PY,1.4*S,50*S+PY);X.fillStyle='#ffd23a';CI(X,px,y-50.5*S-PY,1.4*S);X.save();X.translate(0,-PY);
 const wv=Math.sin(t*3+s)*2*S;X.fillStyle=col;X.beginPath();X.moveTo(px,y-49*S);X.quadraticCurveTo(px-dir*9*S,y-51*S+wv,px-dir*18*S,y-47*S+wv);X.lineTo(px-dir*18*S,y-36*S+wv);X.quadraticCurveTo(px-dir*9*S,y-39*S+wv,px,y-37*S);X.fill();
 X.fillStyle='rgba(255,255,255,.85)';X.font=`900 ${7*S}px system-ui`;X.textAlign='center';X.fillText(s?'⚔':'★',px-dir*9*S,y-40.5*S+wv);X.restore();
 drawGeneral(x,y,72*S,dir,s?'#c8321e':'#2f6fd8',cult?2:1,b.rc[s],Math.abs(Math.sin(t*2.2))*1.2*S);
 if(H.c>0){X.globalAlpha=Math.min(1,H.c*2);X.drawImage(glowSpr(gold),x+dir*16*S-14*S,y-78*S,28*S,28*S);X.globalAlpha=1}
 const nm=bName(s);if(nm){const fs=Math.max(4.5*S,10/z);X.font=`800 ${fs}px system-ui,sans-serif`;X.textAlign='center';X.lineWidth=fs*.28;X.strokeStyle='rgba(0,0,0,.8)';X.strokeText(nm,x,y-80*S);X.fillStyle=s?'#ffb0a0':'#bfe3ff';X.fillText(nm,x,y-80*S)}}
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
 if(cult&&pl&&!LOWQ)wings(x,y-34,.75,t,'#fff2c8');
}
/* ===== TƯỚNG CƯỠI NGỰA VẼ CHI TIẾT (3/12 tối): thay hình người que phóng to. Vẽ 1 lần vào ảnh đệm (genSpr), mỗi khung chỉ drawImage.
 Hệ tọa độ gốc: chân ngựa chạm đất tại (0,0), quay mặt sang phải, cao ~78 đơn vị. kind: 0 tướng thường, 1 vua/người chơi (giáp vàng, mũ lông vũ to), 2 tu tiên (giáp trắng-vàng, áo bào bay). */
const GSP=new Map();
function shade(hex,k){const n=parseInt(hex.slice(1),16);let r=n>>16,g=n>>8&255,b=n&255;const f=v=>Math.max(0,Math.min(255,Math.round(k<0?v*(1+k):v+(255-v)*k)));return'#'+((1<<24)|(f(r)<<16)|(f(g)<<8)|f(b)).toString(16).slice(1)}
function genSpr(col,kind,rc){col=/^#[0-9a-f]{6}$/i.test(col)?col:'#4a7bd0';const key=col+kind+'|'+rc;let cv=GSP.get(key);if(cv)return cv;
 const S=3,W0=120,H0=96;cv=document.createElement('canvas');cv.width=W0*S;cv.height=H0*S;const g=cv.getContext('2d');g.scale(S,S);g.translate(58,90);g.lineJoin='round';g.lineCap='round';
 const P=(pts,fill,st,lw)=>{g.beginPath();g.moveTo(pts[0],pts[1]);for(let i=2;i<pts.length;i+=2)g.lineTo(pts[i],pts[i+1]);g.closePath();if(fill){g.fillStyle=fill;g.fill()}if(st){g.strokeStyle=st;g.lineWidth=lw||.8;g.stroke()}};
 const gold=kind?'#ffd25a':'#d9b25a',goldD='#9a6a1c',dark=shade(col,-.45),lite=shade(col,.35),und=rc==4,cult=kind==2;
 const hb=und?'#cfc8b8':rc==7?'#3a1010':kind==1?'#f2efe6':'#6b4226',hd=und?'#8f877a':rc==7?'#1a0606':kind==1?'#bdb6a6':'#3e2414',mane=und?'#e8e0d0':rc==7?'#ff5a2a':kind==1?'#d8d2c4':'#1e140c';
 // bóng
 g.fillStyle='rgba(0,0,0,.28)';g.beginPath();g.ellipse(0,0,30,5,0,0,7);g.fill();
 // áo choàng sau lưng (bay về sau)
 const cg=g.createLinearGradient(-30,-60,0,-20);cg.addColorStop(0,shade(col,-.25));cg.addColorStop(1,dark);
 g.beginPath();g.moveTo(-3,-56);g.bezierCurveTo(-18,-58,-34,-50,-44,-40);g.bezierCurveTo(-38,-39,-36,-33,-40,-27);g.bezierCurveTo(-30,-30,-20,-34,-8,-40);g.closePath();g.fillStyle=cg;g.fill();g.strokeStyle='rgba(0,0,0,.35)';g.lineWidth=.6;g.stroke();
 g.strokeStyle=gold;g.lineWidth=.9;g.beginPath();g.moveTo(-44,-40);g.bezierCurveTo(-38,-39,-36,-33,-40,-27);g.stroke();
 // đuôi ngựa
 g.fillStyle=mane;g.beginPath();g.moveTo(-22,-30);g.bezierCurveTo(-32,-30,-36,-20,-33,-8);g.bezierCurveTo(-29,-16,-27,-22,-21,-25);g.closePath();g.fill();
 // chân sau (xa) + chân trước (xa)
 const leg=(x,y,kx,c)=>{g.strokeStyle=c;g.lineWidth=3.2;g.beginPath();g.moveTo(x,y);g.lineTo(x+kx,y+9);g.lineTo(x+kx*.4,y+17);g.stroke();g.fillStyle='#222';g.fillRect(x+kx*.4-2,y+16,4.2,2.6)};
 leg(-14,-20,-3,hd);leg(14,-20,3,hd);
 // thân ngựa
 const bg=g.createLinearGradient(0,-34,0,-14);bg.addColorStop(0,shade(hb,.18));bg.addColorStop(.55,hb);bg.addColorStop(1,hd);
 g.beginPath();g.ellipse(0,-25,22,10.5,0,0,7);g.fillStyle=bg;g.fill();
 // cổ + đầu ngựa
 g.beginPath();g.moveTo(13,-31);g.bezierCurveTo(18,-40,22,-48,26,-52);g.lineTo(33,-50);g.bezierCurveTo(37,-47,39,-43,38,-40);g.lineTo(33,-39);g.bezierCurveTo(30,-38,27,-34,24,-24);g.closePath();g.fillStyle=bg;g.fill();
 g.fillStyle=hd;g.beginPath();g.ellipse(36.5,-41,2.4,1.8,.3,0,7);g.fill();g.fillStyle='#111';g.beginPath();g.arc(31,-47,1,0,7);g.fill();
 P([27,-52,28.5,-57,30,-51.5],hb,hd,.5);
 // bờm
 g.fillStyle=mane;g.beginPath();g.moveTo(26,-53);g.bezierCurveTo(20,-50,16,-42,12,-32);g.lineTo(15,-33);g.bezierCurveTo(18,-41,22,-47,28,-51);g.closePath();g.fill();
 // giáp ngựa + yên (màu phe, viền vàng)
 const sg=g.createLinearGradient(0,-34,0,-16);sg.addColorStop(0,lite);sg.addColorStop(1,dark);
 g.beginPath();g.moveTo(-12,-34);g.lineTo(8,-34);g.lineTo(11,-19);g.quadraticCurveTo(0,-15,-14,-19);g.closePath();g.fillStyle=sg;g.fill();g.strokeStyle=gold;g.lineWidth=1.1;g.stroke();
 g.strokeStyle=gold;g.lineWidth=.6;for(let i=0;i<4;i++){g.beginPath();g.moveTo(-12+i*.6,-30+i*3.4);g.lineTo(9-i*.2,-30+i*3.4);g.stroke()}
 // giáp đầu ngựa
 P([24,-50,33,-51,35,-46,27,-45],kind==1||cult?gold:shade(col,-.1),goldD,.5);
 // chân gần
 leg(-10,-18,-4,shade(hd,.1));leg(17,-20,5,shade(hd,.1));
 // ===== người cưỡi =====
 // chân
 g.strokeStyle=dark;g.lineWidth=3.4;g.beginPath();g.moveTo(-2,-37);g.lineTo(3,-27);g.lineTo(1,-20);g.stroke();g.fillStyle='#2a1a0e';g.fillRect(-1,-21,5,2.5);
 // thân giáp vảy
 const ag=g.createLinearGradient(-6,-58,6,-36);ag.addColorStop(0,cult?'#ffffff':kind==1?'#fff0b0':lite);ag.addColorStop(1,cult?'#d8e2ee':kind==1?gold:col);
 g.beginPath();g.moveTo(-6,-55);g.lineTo(5,-55);g.lineTo(6,-38);g.lineTo(-7,-38);g.closePath();g.fillStyle=ag;g.fill();g.strokeStyle=goldD;g.lineWidth=.6;g.stroke();
 g.strokeStyle='rgba(80,50,10,.55)';g.lineWidth=.45;for(let y=-52;y<-39;y+=2.4){g.beginPath();for(let x=-6;x<6;x+=2.2){g.moveTo(x,y);g.quadraticCurveTo(x+1.1,y+1.6,x+2.2,y)}g.stroke()}
 // đai lưng + vạt giáp
 g.fillStyle=gold;g.fillRect(-7,-40,13.5,2.4);g.fillStyle='#b02a1a';g.beginPath();g.arc(0,-38.8,1.4,0,7);g.fill();
 P([-7,-38,6,-38,8,-32,-9,-32],shade(cult?'#cfd8e6':col,-.2),goldD,.5);
 // giáp vai
 g.fillStyle=gold;g.beginPath();g.ellipse(-5,-54,4.2,3,-.3,0,7);g.fill();g.beginPath();g.ellipse(5,-54,4.2,3,.3,0,7);g.fill();g.strokeStyle=goldD;g.lineWidth=.5;g.stroke();
 // tay cầm thương (đại đao)
 g.strokeStyle=cult?'#e8ecf2':dark;g.lineWidth=2.6;g.beginPath();g.moveTo(5,-53);g.lineTo(11,-46);g.lineTo(15,-49);g.stroke();
 g.strokeStyle='#5a3a1a';g.lineWidth=1.3;g.beginPath();g.moveTo(-6,-30);g.lineTo(26,-72);g.stroke();
 const bl=g.createLinearGradient(24,-80,32,-66);bl.addColorStop(0,'#ffffff');bl.addColorStop(1,cult?'#9fe8ff':'#aab4c0');
 g.beginPath();g.moveTo(25,-71);g.quadraticCurveTo(33,-80,30,-88);g.quadraticCurveTo(36,-78,28,-68);g.closePath();g.fillStyle=bl;g.fill();g.strokeStyle='#59626e';g.lineWidth=.4;g.stroke();
 g.fillStyle='#c0201a';g.beginPath();g.moveTo(25.5,-70);g.lineTo(22,-66);g.lineTo(24.5,-64);g.closePath();g.fill();
 // đầu + mũ giáp
 g.fillStyle='#f0c8a0';g.beginPath();g.arc(0,-60,4.2,0,7);g.fill();g.fillStyle='#2a1a10';g.beginPath();g.moveTo(1,-57);g.quadraticCurveTo(3.5,-55,4,-57.5);g.lineTo(2.5,-56.8);g.fill();
 g.fillStyle='#2a1a10';g.beginPath();g.arc(2.2,-60.4,.6,0,7);g.fill();
 const hg=g.createLinearGradient(-4,-68,4,-60);hg.addColorStop(0,'#fff6c8');hg.addColorStop(1,goldD);
 g.beginPath();g.arc(0,-61.5,5,Math.PI*1.02,-.02);g.lineTo(6,-60.6);g.lineTo(-6,-60.6);g.closePath();g.fillStyle=kind==0?shade('#8d939b',.1):hg;g.fill();
 g.fillStyle=gold;g.fillRect(-6.2,-61.4,12.4,1.5);g.fillRect(-6,-61,1.8,4.5);
 // chóp mũ + lông vũ / tua đỏ
 g.strokeStyle=gold;g.lineWidth=.9;g.beginPath();g.moveTo(0,-65);g.lineTo(0,-70);g.stroke();
 g.fillStyle=kind==1?'#ff3a2a':cult?'#7fe0ff':'#c8231b';g.beginPath();g.moveTo(0,-70);g.bezierCurveTo(-6,-73,-11,-70,-15,-63);g.bezierCurveTo(-10,-66,-5,-67,0,-68);g.closePath();g.fill();
 if(kind){g.strokeStyle=kind==1?'#ffd25a':'#ffffff';g.lineWidth=.7;for(const s of[-1,1]){g.beginPath();g.moveTo(-2*s+0,-66);g.quadraticCurveTo(-9*s,-80,-3*s,-88);g.stroke()}}
 // cờ lưng nhỏ (2 lá) màu phe
 for(let i=0;i<2;i++){const bx=-5-i*3;g.strokeStyle='#3a2a1a';g.lineWidth=.7;g.beginPath();g.moveTo(bx,-50);g.lineTo(bx-2,-74+i*4);g.stroke();P([bx-2,-74+i*4,bx-10,-72+i*4,bx-9,-66+i*4,bx-1.5,-67+i*4],i?shade(col,-.15):col,gold,.5)}
 GSP.set(key,cv);if(GSP.size>120)GSP.delete(GSP.keys().next().value);return cv}
/* Vẽ tướng: x,y = chân ngựa, h = chiều cao mong muốn (đơn vị thế giới), f = hướng (1 phải, -1 trái), bob = nhấp nhô */
function drawGeneral(x,y,h,f,col,kind,rc,bob){const cv=genSpr(col,kind,rc),k=h/90,w=120*k,hh=96*k;X.save();X.translate(x,y-(bob||0));if(f<0)X.scale(-1,1);X.drawImage(cv,-58*k,-90*k,w,hh);X.restore()}
