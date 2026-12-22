// kp_run.js (QL1 22/12/2026) – hẹn Short kênh phụ theo _video/yt/kp_lich_2312_2201.json. Dán vào javascript_tool ở Studio ĐÚNG kênh rồi: __K('@4','2026-12-30','2026-12-23') ; đọc __st.join(' | ') tới DONE.
// File mp4 lấy từ nhánh kp-tam (chạy workflow kp_tam.yml với a,b = dòng lịch trước, chờ ~35 phút). Đổi kênh: avatar → Chuyển đổi tài khoản.
window.__K=async(hd,den,tu='')=>{const S=ms=>new Promise(r=>setTimeout(r,ms));const L=m=>__st.push(m);window.__st=[];
const G=async(u,j)=>{for(let t=0;t<9;t++){try{const r=await fetch(u+'?v='+Date.now(),{cache:'no-store'});if(r.ok)return j?await r.json():await r.blob();}catch(e){}await S(7000);}throw Error('fetch '+u.slice(-20));};
const B='https://raw.githubusercontent.com/chungkhoanhuynguyen/chungkhoanhuynguyen.github.io/';
const P=(await G(B+'main/_video/yt/kp_lich_2312_2201.json',1)).filter(p=>p.kenh===hd&&p.ngay<=den&&p.ngay>=tu&&!p.xong&&!p.nghi);
const ten=(document.querySelector('#entity-name')||{}).innerText.trim();if(!P.length){L('DONE khong con dong');return;}if(ten!==P[0].ten_kenh){L('ERR KENH '+ten);return;}
const btn=re=>[...document.querySelectorAll('ytcp-button,button')].find(x=>x.offsetParent&&re.test(x.innerText.trim()));
for(const p of P){try{const vb=await G(p.url);if(vb.size<3e5)throw Error('mp4');
for(let k=0;k<3;k++){const c=btn(/^(Đóng|Đã hiểu)$/);if(!c)break;c.click();await S(1500);}
btn(/^Tạo$/).click();await S(1500);[...document.querySelectorAll('tp-yt-paper-item')].find(x=>/Tải video lên/.test(x.innerText)).click();await S(2500);
const D=document.querySelector('ytcp-uploads-dialog'),q=s=>D.querySelector(s);const lim=()=>/giới hạn tải video lên|giới hạn tải lên/i.test(D.innerText);const dt=new DataTransfer();dt.items.add(new File([vb],p.key+'.mp4',{type:'video/mp4'}));const inp=q('input[type=file]');inp.files=dt.files;inp.dispatchEvent(new Event('change',{bubbles:true}));
for(let k=0;k<50&&D.querySelectorAll('#textbox').length<2;k++)await S(500);await S(2500);if(lim()){L('ERR GIOI HAN '+p.ngay);return;}
const tb=[...D.querySelectorAll('#textbox')];const setT=(el,t)=>{el.focus();document.execCommand('selectAll');document.execCommand('insertText',false,t);el.dispatchEvent(new Event('input',{bubbles:true}));};setT(tb[0],p.title);await S(500);setT(tb[1],p.mo_ta);await S(700);
q('tp-yt-paper-radio-button[name="VIDEO_MADE_FOR_KIDS_NOT_MFK"]').click();await S(400);const b=[...D.querySelectorAll('ytcp-button,button')].find(x=>/Hiện thêm/.test(x.innerText));if(b){b.click();await S(1500);}q('tp-yt-paper-radio-button[name="VIDEO_HAS_ALTERED_CONTENT_NO"]')?.click();await S(400);if(lim()){L('ERR GIOI HAN '+p.ngay);return;}
for(let k=0;k<3;k++){q('#next-button').click();await S(1900);}q('#second-container-expand-button').click();await S(1200);
const [y,m,d]=p.ngay.split('-').map(Number),want=d+' thg '+m+', '+y;for(let t=0;t<4&&q('#datepicker-trigger').innerText.trim()!==want;t++){q('#datepicker-trigger').click();await S(1200);const di=[...document.querySelectorAll('ytcp-date-picker input,tp-yt-paper-dialog input')].find(x=>x.offsetParent&&/thg/.test(x.value));if(di){di.focus();di.select();document.execCommand('insertText',false,want);await S(300);di.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter',keyCode:13,bubbles:true}));await S(1200);}}
const h=q('#time-of-day-container input');h.click();await S(1200);const its=[...document.querySelectorAll('tp-yt-paper-item')].filter(x=>x.innerText.trim()===p.gio);const it=its.find(x=>x.offsetParent)||its[0];if(it){it.scrollIntoView();it.click();}await S(800);
const got=q('#datepicker-trigger').innerText.trim()+' '+h.value;if(got!==want+' '+p.gio){L('ERR LICH '+got);return;}if(lim()){L('ERR GIOI HAN '+p.ngay);return;}
for(let k=0;k<60&&/Đang tải lên/.test(D.innerText);k++)await S(1000);q('#done-button').click();let t='';for(let k=0;k<15&&!t;k++){await S(1000);t=(document.body.innerText.match(/công khai vào[^\n]{0,45}/)||[''])[0];const o=btn(/^Đã hiểu$/);if(!t&&o)o.click();}
if(!t){L('ERR KHONG THAY LICH '+p.ngay);return;}L('OK '+p.ngay.slice(5)+' '+t.slice(18,45));for(let k=0;k<8;k++){const c=btn(/^Đóng$/);if(c){c.click();break;}await S(1000);}await S(2000);
}catch(e){L('ERR '+p.ngay+' '+e.message);return;}}L('DONE')};'kp_run san sang'
