/* ================= NGÔN NGỮ (3/12/2026): Tiếng Việt / English =================
 Dịch lúc hiển thị: chữ vẽ lên canvas (fillText/strokeText/measureText), chữ trong giao diện (MutationObserver), alert/confirm.
 Từ điển ở _src/lanhchua/i18n_en.json (build.py chèn vào chỗ __DICT__). Phần không có trong từ điển (tên riêng) được bỏ dấu.
 Muốn thêm câu: thêm "câu tiếng Việt":"English" vào i18n_en.json rồi build lại. */
const __ONCG=/crazygames/.test(location.hostname)||/[?&]cg\b/.test(location.search);
const LANG=(()=>{try{const v=localStorage.getItem('ltlc-lang');if(v=='vi'||v=='en')return v}catch(e){}return !__ONCG&&/^vi/i.test(navigator.language||'')?'vi':'en'})();
const EN=LANG=='en';
function setLang(l){try{localStorage.setItem('ltlc-lang',l)}catch(e){}try{if(typeof G!='undefined'&&G&&G.L&&typeof save=='function')save()}catch(e){}if(typeof NOSAVE!='undefined')NOSAVE=1;location.reload()}
const VNRE=/[À-ỹđĐ]/;
const DEACC=s=>s.normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/đ/g,'d').replace(/Đ/g,'D');
const TRDBG=(()=>{try{return localStorage.getItem('ltlc-trdbg')?(window.__TRMISS=new Set()):null}catch(e){return null}})();let TRD=null,TRX=null;const TRC=new Map();
/* Tra cứu theo từ đầu (nhanh, không dùng regex khổng lồ): mỗi vị trí đầu từ chỉ thử các câu bắt đầu bằng đúng từ đó, dài trước.
 Câu viết hoa (tên riêng) không thay khi đứng ngay sau một từ viết hoa khác, hoặc khi còn từ viết hoa nối theo — tránh dịch nửa tên người/thành. */
let IDX=null;const LET=/[\p{L}\p{N}]/u,WRD=/^[\p{L}\p{N}]+/u,UPW=/\p{Lu}\p{Ll}*\s$/u,UPN=/^\s\p{Lu}/u;
function trInit(){TRD=__DICT__;for(const k of Object.keys(TRD))if(k.length>=4){const u=k.toUpperCase();if(u!==k&&TRD[u]===undefined)TRD[u]=TRD[k].toUpperCase()}
 const PRE=new Set(["Bá tước", "Bầy", "Chuẩn Đế", "Chân Tiên", "Công tước", "Cửu Ngũ Chí Tôn", "Cửu U Tiên Tôn", "Dòng", "Gia tộc", "Hiệp sĩ", "Hoàng tử", "Hoàng tử vong quốc", "Hoàng đế", "Huyền Hoang Tiên Tôn", "Hóa Thần", "Hóa Thần Lão Tổ", "Hầu tước", "Hợp Thể", "Kim Tiên", "Kim Tiên Chiến Thần", "Kim Đan", "Kim Đan Chân Nhân", "Kinh đô", "Lang Hoàng", "Lang Thần Đế", "Luyện Hư", "Luyện Khí", "Làng", "Lâu đài", "Lính đánh thuê", "Ma Thần Chí Tôn", "Ma Vương", "Minh Hoàng", "Minh Thần Đế", "Nam tước", "Nguyên Anh", "Nhiếp Chính Vương", "Nhà", "Nhà vua", "Nhân Hoàng", "Nhân Thần Đế", "Nhân Tiên", "Quân đoàn", "Quận Vương", "Quỷ Thần", "Sơn Thần Đế", "Thiên Binh", "Thiên Hạ Đệ Nhất Tướng", "Thiên Hầu", "Thiên Nguyên Soái", "Thiên Nguyên Tiên Tôn", "Thiên Quân", "Thiên Thần Vương", "Thiên Tiên", "Thiên Tôn", "Thiên Tướng", "Thiên Vương", "Thiên Úy", "Thiên Đế Tướng", "Thành", "Thái tử", "Thánh Chủ", "Thân Vương", "Thôn", "Thạch Hoàng", "Thần Đế", "Thổ phỉ", "Thủ lĩnh phỉ", "Tinh Hoàng", "Tinh Linh Thần Đế", "Titan Chí Tôn", "Titan Thần", "Tiên Soái", "Tiên Vương", "Tiên Đế", "Trúc Cơ", "Trại", "Tán tu", "Tướng", "Tử Vương", "Tử tước", "Viện binh", "Vua", "Vương", "Vạn Giới Thần Tướng", "Vạn Yêu Chi Chủ", "Yêu Thần", "Đại Thừa", "Đại Vương", "Đại tướng", "Đại Đế", "Địa Tiên", "Độ Kiếp"]);
 IDX=new Map();for(const k of Object.keys(TRD)){if(!k)continue;const m=WRD.exec(k),h=m?m[0]:String.fromCodePoint(k.codePointAt(0)),w=k.split(' '),up=/^\p{Lu}/u.test(k);
  const e={k,v:TRD[k],up,ga:up&&/^\p{Lu}/u.test(w[w.length-1])&&!PRE.has(k),el:/\p{L}$/u.test(k)};let L=IDX.get(h);if(!L)IDX.set(h,L=[]);L.push(e)}
 for(const L of IDX.values())L.sort((a,b)=>b.k.length-a.k.length);TRX=1}
function trRep(s){let o='',i=0;const n=s.length;while(i<n){const ch=String.fromCodePoint(s.codePointAt(i));let h;
  if(LET.test(ch)){h=WRD.exec(s.slice(i,i+48))[0];if(i>0&&LET.test(s[i-1])){o+=h;i+=h.length;continue}}else h=ch;
  const L=IDX.get(h);let hit=null;if(L){const pre=i?s.slice(Math.max(0,i-24),i):'';for(const e of L){if(!s.startsWith(e.k,i))continue;const q=i+e.k.length;if(e.el&&q<n&&LET.test(s[q]))continue;
   if(e.up&&UPW.test(pre))continue;if(e.ga&&UPN.test(s.slice(q,q+3)))continue;hit=e;break}}
  if(hit){o+=hit.v;i+=hit.k.length}else{o+=h;i+=h.length}}return o}
function tr(s){if(!EN||typeof s!='string'||!s)return s;if(!TRX)trInit();if(!VNRE.test(s)&&!/\d ?tr\b/.test(s)){const q=TRD[s.trim()];if(q!==undefined)return s.replace(s.trim(),q);return /\bVua\b|^Ta\b/.test(s)?s.replace(/\bVua\b/g,'King').replace(/^Ta\b/,'Us'):s}let r=TRC.get(s);if(r!==undefined)return r;
 const t=s.trim();
 if(TRD[t]!==undefined)r=s.replace(t,TRD[t]);else r=trRep(s);
 if(TRDBG&&/(^|[\s(])([a-zà-ỹđ]*[à-ỹđ][a-zà-ỹđ]*|[A-ZÀ-ỸĐ]*[À-ỸĐ][A-ZÀ-ỸĐ]+)(?=$|[\s.,:!?)])/.test(r.replace(/<[^>]*>/g,'')))TRDBG.add(r);
 r=DEACC(r.replace(/(\d) ?tr\b/g,'$1M').replace(/(\d) ?tỷ/g,'$1B'));
 if(TRC.size>6000)TRC.clear();TRC.set(s,r);return r}
if(EN){
 document.documentElement.lang='en';
 const CP=CanvasRenderingContext2D.prototype;for(const f of ['fillText','strokeText','measureText']){const o=CP[f];CP[f]=function(t,...a){return o.call(this,typeof t=='string'?tr(t):t,...a)}}
 const tN=n=>{if(n.nodeType==3){const v=n.nodeValue;if(v&&v.trim()){const w=tr(v);if(w!==v)n.nodeValue=w}}else if(n.nodeType==1){if(n.tagName=='SCRIPT'||n.tagName=='STYLE'||(n.classList&&n.classList.contains('notr')))return;for(const a of ['title','placeholder','aria-label'])if(n.hasAttribute&&n.hasAttribute(a)){const v=n.getAttribute(a);if(VNRE.test(v))n.setAttribute(a,tr(v))}let c=n.firstChild;while(c){tN(c);c=c.nextSibling}}};
 const go=()=>{tN(document.body);document.title=tr(document.title);new MutationObserver(ms=>{for(const m of ms){if(m.type=='characterData')tN(m.target);else for(const n of m.addedNodes)tN(n)}}).observe(document.body,{childList:true,subtree:true,characterData:true})};
 if(document.body)go();else addEventListener('DOMContentLoaded',go);
 const oa=window.alert,oc=window.confirm;window.alert=m=>oa(tr(String(m)));window.confirm=m=>oc(tr(String(m)));
}
