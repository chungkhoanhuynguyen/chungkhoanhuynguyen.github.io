// ===== Huyền Kiếm Tiên Đồ — tài khoản ID + mật khẩu, tối đa 5 nhân vật, chơi chung bản đồ =====
// Dùng thẳng REST API của Firebase (không tải SDK 500KB) — project riêng cho game `thuthanhlacduong`.
// Bảng: tkm_players/{uid} {j: JSON hồ sơ}, tkm_online/{uid} {j, t}, tkm_chat/{auto} {n, m, t}
var TKACCT = (function () {
  var KEY = 'AIzaSyDuPm6aG0nltOIrTbtKMKMWgzGtQk5k7n8', PID = 'thuthanhlacduong';
  var FS = 'https://firestore.googleapis.com/v1/projects/' + PID + '/databases/(default)/documents';
  var KEYS = ['tkm_inv', 'tkm_pk', 'tkm_tl', 'tkm_bc', 'tkm_look2', 'tkm_guild', 'tkm_social'], MAXC = 5;
  var user = null, prof = null, slot = -1, denied = false, tok = null, tokExp = 0;
  var ls = function (k, v) { try { if (v === undefined) return localStorage.getItem(k); if (v === null) localStorage.removeItem(k); else localStorage.setItem(k, v); } catch (e) { } };
  var ss = function (k, v) { try { if (v === undefined) return sessionStorage.getItem(k); if (v === null) sessionStorage.removeItem(k); else sessionStorage.setItem(k, v); } catch (e) { } };
  function mail(id) { return id.toLowerCase().replace(/[^a-z0-9_.]/g, '') + '@tkm.game'; }
  function err(code, msg) { var e = new Error(msg || code); e.code = code; return e; }
  function post(url, body, form) {
    var ctl = new AbortController(); var tm = setTimeout(function () { ctl.abort(); }, 15000);
    return fetch(url, { method: 'POST', signal: ctl.signal, headers: { 'Content-Type': form ? 'application/x-www-form-urlencoded' : 'application/json' }, body: form ? body : JSON.stringify(body) })
      .then(function (r) { clearTimeout(tm); return r.json().then(function (j) { if (!r.ok) throw err((j.error && j.error.message) || ('HTTP' + r.status)); return j; }); },
        function (e) { clearTimeout(tm); throw err('NETWORK', e && e.name === 'AbortError' ? 'Máy chủ phản hồi quá lâu' : 'Mất mạng'); });
  }
  function setTok(j) { user = { uid: j.localId || j.user_id, email: j.email }; tok = j.idToken || j.id_token; tokExp = Date.now() + (+(j.expiresIn || j.expires_in || 3600) - 60) * 1000; ls('tkm_auth', JSON.stringify({ r: j.refreshToken || j.refresh_token, u: user.uid, e: user.email })); }
  function token() {
    if (tok && Date.now() < tokExp) return Promise.resolve(tok);
    var a; try { a = JSON.parse(ls('tkm_auth') || 'null'); } catch (e) { }
    if (!a || !a.r) return Promise.reject(err('NO_SESSION'));
    return post('https://securetoken.googleapis.com/v1/token?key=' + KEY, 'grant_type=refresh_token&refresh_token=' + encodeURIComponent(a.r), true).then(function (j) { j.email = a.e; setTok(j); return tok; });
  }
  function fsReq(method, path, body) {
    return token().then(function (t) {
      return fetch(FS + path, { method: method, headers: { 'Authorization': 'Bearer ' + t, 'Content-Type': 'application/json' }, body: body ? JSON.stringify(body) : undefined })
        .then(function (r) { if (r.status === 404 && method === 'GET') return null; return r.json().then(function (j) { if (!r.ok) { var c = (j.error && j.error.status) || 'HTTP' + r.status; if (c === 'PERMISSION_DENIED') { denied = true; c = 'permission-denied'; } throw err(c); } return j; }); });
    });
  }
  function viErr(e) {
    var c = (e && e.code) || '';
    var M = { EMAIL_EXISTS: 'ID này đã có người dùng — chọn ID khác hoặc bấm Đăng nhập', INVALID_LOGIN_CREDENTIALS: 'Sai ID hoặc mật khẩu', INVALID_PASSWORD: 'Sai mật khẩu', EMAIL_NOT_FOUND: 'Chưa có tài khoản này — bấm Tạo tài khoản', TOO_MANY_ATTEMPTS_TRY_LATER: 'Thử lại sau ít phút', OPERATION_NOT_ALLOWED: 'Máy chủ chưa bật đăng nhập bằng mật khẩu (chủ game cần bật Email/Password trong Firebase)', NETWORK: (e && e.message) || 'Mất mạng', 'permission-denied': 'Máy chủ chưa mở quyền lưu nhân vật (chủ game cần thêm quy tắc Firestore)' };
    if (M[c]) return M[c]; if (/WEAK_PASSWORD/.test(c)) return 'Mật khẩu cần ít nhất 6 ký tự';
    return 'Không kết nối được (' + (c || 'lỗi lạ') + ')';
  }
  function readProf() {
    return fsReq('GET', '/tkm_players/' + user.uid).then(function (d) {
      var p = null; try { p = d && d.fields && JSON.parse(d.fields.j.stringValue); } catch (e) { }
      prof = p || { id: (user.email || '').split('@')[0], chars: [] }; if (!prof.chars) prof.chars = []; return prof;
    }).catch(function (e) { prof = { id: (user.email || '').split('@')[0], chars: [] }; if (e.code === 'permission-denied') denied = true; return prof; });
  }
  function writeProf() { return fsReq('PATCH', '/tkm_players/' + user.uid, { fields: { j: { stringValue: JSON.stringify(prof) }, t: { integerValue: String(Date.now()) } } }).catch(function () { }); }
  function snapshot() { var o = {}; KEYS.forEach(function (k) { var v = ls(k); if (v != null) o[k] = v; }); return JSON.stringify(o); }
  /* 30/11: Bảo Khố dùng chung cả tài khoản (lưu ở prof.bank, không theo nhân vật); lần đầu gộp bảo khố cũ của mọi nhân vật */
  /* 3/12: Thương Thành (ngọc, VIP, mã quà, thẻ) theo TÀI KHOẢN, lưu đám mây — trước chỉ nằm trong máy, đổi máy là mất */
  function acctShop() { try { if (prof && prof.shop != null) ls('tkm_shop', prof.shop); } catch (e) { } }
  function acctBank() { try { if (!prof) return; if (prof.bank == null) { var st = 0, its = [];(prof.chars || []).forEach(function (c) { if (!c || !c.save) return; try { var b = JSON.parse(JSON.parse(c.save).tkm_bank || 'null'); if (b) { st += +b.stone || 0; (b.items || []).forEach(function (x) { if (x) its.push(x) }) } } catch (e) { } }); prof.bank = JSON.stringify({ stone: st, items: its, bal: 1 }) } ls('tkm_bank', prof.bank) } catch (e) { } }
  function restore(save) { KEYS.forEach(function (k) { ls(k, null); }); if (!save) return; try { var o = JSON.parse(save); Object.keys(o).forEach(function (k) { if (KEYS.indexOf(k) >= 0) ls(k, o[k]); }); } catch (e) { } }
  /* 26/11: đổi/tạo nhân vật — trang cũ lúc đóng vẫn ghi dữ liệu nhân vật cũ vào máy, nên phải nạp lại dữ liệu đúng nhân vật NGAY khi trang mới mở, trước khi game đọc (trước đây tạo mới bị lẫn dữ liệu nhân vật cũ rồi ghi đè lên) */
  (function () { var pd = ss('tkm_pend'); if (pd == null) return; ss('tkm_pend', null); if (pd === 'wipe') restore(null); else if (pd.charAt(0) === 'L') restore(pd.slice(1) || null); })();
  var lastSave = 0;
  function save(force) {
    if (!user || !prof || slot < 0 || denied) return Promise.resolve();
    var now = Date.now(); if (!force && now - lastSave < 20000) return Promise.resolve(); lastSave = now;
    var g = window.TKGAME || {}; prof.chars[slot] = { name: g.name ? g.name() : 'Đại hiệp', lv: g.lv ? g.lv() : '', save: snapshot(), updated: now }; { var bk = ls('tkm_bank'); if (bk != null) prof.bank = bk; } { var sh = ls('tkm_shop'); if (sh != null) prof.shop = sh; } prof.updated = now;
    return writeProf();
  }
  // ---------- trực tuyến: vị trí + chat thế giới (thăm dò định kỳ) ----------
  function setOnline(o) { o.t = Date.now(); return fsReq('PATCH', '/tkm_online/' + user.uid, { fields: { j: { stringValue: JSON.stringify(o) }, t: { integerValue: String(o.t) } } }); }
  function delOnline() { if (!user || !tok) return; try { fetch(FS + '/tkm_online/' + user.uid, { method: 'DELETE', keepalive: true, headers: { 'Authorization': 'Bearer ' + tok } }); } catch (e) { } }
  function query(col, since, lim) {
    return token().then(function (t) {
      return fetch(FS + ':runQuery', { method: 'POST', headers: { 'Authorization': 'Bearer ' + t, 'Content-Type': 'application/json' }, body: JSON.stringify({ structuredQuery: { from: [{ collectionId: col }], where: { fieldFilter: { field: { fieldPath: 't' }, op: 'GREATER_THAN', value: { integerValue: String(since) } } }, limit: lim || 60 } }) })
        .then(function (r) { return r.json().then(function (j) { if (!r.ok) { var c = (j[0] && j[0].error && j[0].error.status) || (j.error && j.error.status) || 'HTTP' + r.status; if (c === 'PERMISSION_DENIED') c = 'permission-denied'; throw err(c); } return (Array.isArray(j) ? j : []).filter(function (x) { return x.document; }).map(function (x) { var f = x.document.fields || {}, id = x.document.name.split('/').pop(), o = {}; Object.keys(f).forEach(function (k) { var v = f[k]; o[k] = v.stringValue != null ? v.stringValue : v.integerValue != null ? +v.integerValue : v.doubleValue; }); o._id = id; return o; }); }); });
    });
  }
  function queryOnline() { return query('tkm_online', Date.now() - 90000, 80).then(function (a) { return a.map(function (o) { var d = {}; try { d = JSON.parse(o.j); } catch (e) { } d.t = o.t; d._id = o._id; return d; }); }); }
  function sendChat(n, m) { return fsReq('POST', '/tkm_chat', { fields: { n: { stringValue: n }, m: { stringValue: m }, t: { integerValue: String(Date.now()) } } }); }
  function pollChat(since) { return query('tkm_chat', since, 30); }
  // ---------- giao diện: gọn, vừa màn ngang điện thoại ----------
  var box = null;
  function css() {
    var st = document.createElement('style'); st.textContent =
      '#acctov{position:fixed;inset:0;z-index:40;display:flex;flex-direction:column;align-items:center;justify-content:flex-start;overflow:auto;background:#0d1220 url(login_bg.jpg?v=5) center/cover no-repeat;font-family:"Noto Serif",serif;color:#f3e6c8;animation:azin 1s ease}' +
      '#acctov::after{content:"";position:fixed;inset:0;background:url(login_bg.jpg?v=5) center/cover;z-index:-1;animation:azoom 40s ease-in-out infinite alternate}@keyframes azoom{to{transform:scale(1.08)}}@keyframes azin{from{opacity:0}}' +
      '#acctov::before{content:"";position:fixed;inset:0;pointer-events:none;background:linear-gradient(180deg,rgba(0,0,0,.25),transparent 18%,transparent 70%,rgba(0,10,20,.45)),url("data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 width=%27100%25%27 height=%27100%25%27%3E%3C/svg%3E")}' +
      '#acctov .lvid{position:fixed;inset:0;width:100%;height:100%;object-fit:cover;z-index:-1;pointer-events:none}#acctov.hasv::after{display:none}' +
      '#acctov .logo{position:relative;margin-top:max(2vh,6px);text-align:center;padding:0;pointer-events:none}#acctov .logo:before{display:none}#acctov .emb{display:block;width:clamp(110px,30vh,240px);height:auto;margin:0 auto;filter:drop-shadow(0 0 16px rgba(110,150,255,.55)) drop-shadow(0 6px 10px rgba(0,0,0,.8));animation:embf 5s ease-in-out infinite}@keyframes embf{50%{transform:translateY(-4px);filter:drop-shadow(0 0 26px rgba(150,180,255,.8)) drop-shadow(0 6px 10px rgba(0,0,0,.8))}}' +
      '#acctov .logo:before{content:"";position:absolute;inset:-10px -30px;z-index:-1;background:radial-gradient(ellipse at 50% 45%,rgba(120,40,170,.85),rgba(70,20,120,.55) 40%,rgba(40,10,80,0) 70%);filter:blur(4px)}' +
      '#acctov .logo b{display:block;font:900 clamp(30px,5.4vw,62px) "Noto Serif",serif;letter-spacing:3px;line-height:1.02;background:linear-gradient(#fffbe6,#ffd36b 42%,#c07a1c 75%,#ffe9a8);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 0 10px rgba(255,170,40,.8)) drop-shadow(0 3px 2px rgba(40,10,0,.9))}' +
      '#acctov .logo i{display:inline-block;margin-top:6px;font:800 clamp(11px,1.6vw,16px) "Noto Serif",serif;font-style:normal;color:#fff;letter-spacing:4px;padding:3px 26px;background:linear-gradient(90deg,transparent,rgba(110,30,160,.9) 18%,rgba(110,30,160,.9) 82%,transparent);text-shadow:0 0 8px #d08aff}' +
      '#acctov .ab{position:relative;margin:min(3vh,20px) auto 70px;width:min(480px,94vw);padding:30px 46px 30px;box-sizing:border-box;background:radial-gradient(ellipse 70% 60% at 50% 50%,rgba(14,18,28,.9),rgba(12,16,24,.82) 70%,rgba(12,16,24,.7));-webkit-mask:linear-gradient(180deg,transparent,#000 26px,#000 calc(100% - 26px),transparent),linear-gradient(90deg,transparent,#000 10%,#000 90%,transparent);-webkit-mask-composite:source-in;mask:linear-gradient(180deg,transparent,#000 26px,#000 calc(100% - 26px),transparent),linear-gradient(90deg,transparent,#000 10%,#000 90%,transparent);mask-composite:intersect}#acctov .ab:before,#acctov .ab:after{content:"";position:absolute;left:14%;right:14%;height:1px;background:linear-gradient(90deg,transparent,rgba(255,211,107,.7),transparent);box-shadow:0 0 8px rgba(255,190,80,.5)}#acctov .ab:before{top:22px}#acctov .ab:after{bottom:22px}' +
      '' +
      '#acctov h2{margin:0 0 2px;color:#ffd36b;font-size:17px;letter-spacing:1px;text-align:center}#acctov .sub{text-align:center;font-size:11.5px;opacity:.8;margin:0 0 8px}' +
      '#acctov .fr{display:flex;align-items:center;gap:12px}#acctov .fr .col{flex:1}' +
      '#acctov input{width:100%;box-sizing:border-box;height:34px;margin:0 0 7px;border-radius:17px;border:1px solid rgba(232,194,106,.55);background:rgba(0,0,0,.6);color:#fff;font:600 14px system-ui,sans-serif;padding:0 14px}#acctov input:focus{outline:none;border-color:#ffd36b;box-shadow:0 0 0 2px rgba(255,211,107,.25)}' +
      '#acctov button{width:100%;height:36px;margin:3px 0;border-radius:18px;border:1px solid #b8893a;background:linear-gradient(180deg,#f7d270,#b8862a);color:#2a1606;font:800 14px "Noto Serif",serif;cursor:pointer}#acctov button.alt{background:rgba(0,0,0,.45);color:#f0dcae}#acctov button:disabled{opacity:.5}' +
      '#acctov button.go{width:78px;height:78px;flex:none;border-radius:50%;border:3px solid #6a4a1a;background:radial-gradient(circle at 40% 35%,#fff2b0,#f2b93a 45%,#9a5a10);box-shadow:0 0 0 3px #e8c06a,0 0 18px rgba(255,190,60,.8),inset 0 -4px 8px rgba(80,30,0,.5);font:900 15px/1.05 "Noto Serif",serif;color:#3a1a00;padding:0}#acctov button.go:hover{filter:brightness(1.1)}' +
      '#acctov .links{display:flex;gap:8px;margin-top:4px}#acctov .links button{height:30px;font-size:12.5px}' +
      '#acctov .row2{display:flex;gap:6px}#acctov .msg{min-height:16px;font-size:12px;color:#ff9a7a;text-align:center;margin:2px 0 4px}#acctov small{opacity:.75}' +
      '#acctov .ch{display:flex;align-items:center;gap:8px;border:1px solid rgba(184,137,58,.55);border-radius:10px;padding:7px 12px;margin:5px 0;background:rgba(0,0,0,.4);cursor:pointer}#acctov .ch:hover{border-color:#ffd36b}#acctov .ch b{color:#ffd36b}#acctov .ch .x{margin-left:auto;width:auto;height:26px;padding:0 10px;font-size:11px}' +
      '#acctov .srvs{display:grid;grid-template-columns:1fr 1fr;gap:5px;margin:0 0 9px}#acctov .sv{display:flex;align-items:center;gap:6px;padding:5px 9px;border-radius:8px;border:1px solid rgba(184,137,58,.45);background:rgba(0,0,0,.4);font:700 12.5px "Noto Serif",serif;color:#f0dcae;cursor:pointer}#acctov .sv.on{border-color:#ffd36b;background:rgba(120,80,10,.45);box-shadow:0 0 8px rgba(255,211,107,.4)}#acctov .sv em{margin-left:auto;font:800 10.5px system-ui,sans-serif;font-style:normal;padding:1px 6px;border-radius:8px;color:#fff}#acctov .sv em.r{background:#c0262a}#acctov .sv em.o{background:#d07a10}#acctov .sv i{width:8px;height:8px;border-radius:50%;background:#ff4a3a;box-shadow:0 0 6px #ff4a3a}#acctov .sv i.o{background:#ffb02a;box-shadow:0 0 6px #ffb02a}' +
      '#acctov .lb2{position:fixed;left:8vw;right:8vw;bottom:10px;text-align:center;font:600 12px "Noto Serif",serif;color:#fff;text-shadow:0 1px 3px #000}#acctov .lb2 div{height:6px;border-radius:4px;background:rgba(0,0,0,.35);border:1px solid rgba(255,211,107,.5);overflow:hidden;margin-bottom:3px}#acctov .lb2 div i{display:block;height:100%;width:0;background:linear-gradient(90deg,#c99a3e,#ffe9a8);transition:width .4s}' +
      '#acctov .ver{position:fixed;right:10px;top:8px;font-size:11px;color:#fff;text-shadow:0 1px 2px #000;opacity:.85}' +
      '@media (max-height:520px){#acctov .emb{width:86px}#acctov .logo{margin-top:2px;padding:0}#acctov .logo b{font-size:24px}#acctov .logo i{font-size:10px;margin-top:2px}#acctov .ab{margin:4px auto 34px;padding:22px 32px;-webkit-mask-size:100% 100%}#acctov .ab:before{top:14px}#acctov .ab:after{bottom:14px}#acctov h2{font-size:13px}#acctov .srvs{grid-template-columns:repeat(4,1fr);gap:4px;margin-bottom:6px}#acctov .sv{padding:3px 6px;font-size:11px;flex-wrap:wrap}#acctov .sv em{margin-left:0;font-size:9px}#acctov input{height:30px;margin-bottom:5px}#acctov button.go{width:64px;height:64px;font-size:13px}#acctov .links button{height:26px}#acctov .msg{min-height:0}#acctov .lb2{bottom:3px}#acctov .lb2 span{font-size:10px}#acctov .ch{padding:6px 12px!important;margin:4px 0!important;min-height:0!important}#acctov .ch b{font-size:14px!important}#acctov .ch small{font-size:11px!important}#acctov .ch button{height:26px!important;padding:0 12px!important;font-size:12px!important;min-height:0!important}#acctov #anew,#acctov #aout{height:32px!important;min-height:0!important;font-size:13px!important;margin:5px 0!important;padding:0 14px!important}#acctov .sub{font-size:11px!important;margin:0 0 4px!important}#acctov h2{margin:4px 0!important}}' +
      /* 12/12: màn đăng nhập/chọn nhân vật — điện thoại ngang: logo cột trái, bảng cột phải tự cuộn, thanh tải + bản quyền không đè chữ */
      '#acctov .cpy{position:fixed;left:0;right:0;bottom:2px;text-align:center;font-size:10px;color:rgba(240,224,192,.55);pointer-events:none;white-space:nowrap}#acctov .lb2{bottom:16px}#acctov.rdy .lb2 div{opacity:0;transition:opacity 1s}' +
      '#acctov .ab>h2{display:flex;align-items:center;justify-content:center;gap:10px}#acctov .ab>h2:before,#acctov .ab>h2:after{content:"";flex:0 1 54px;height:1px;background:linear-gradient(90deg,transparent,#e8c06a)}#acctov .ab>h2:after{transform:scaleX(-1)}' +
      '#acctov .ab .crn{display:none;position:absolute;width:18px;height:18px;border:2px solid rgba(255,211,107,.75);pointer-events:none}#acctov .crn.a{left:6px;top:6px;border-right:0;border-bottom:0}#acctov .crn.b{right:6px;top:6px;border-left:0;border-bottom:0}#acctov .crn.c{left:6px;bottom:6px;border-right:0;border-top:0}#acctov .crn.d{right:6px;bottom:6px;border-left:0;border-top:0}' +
      '#acctov .ch{position:relative;overflow:hidden;transition:transform .15s,border-color .15s}#acctov .ch:active{transform:scale(.98)}#acctov .ch:before{content:"";position:absolute;left:0;top:0;bottom:0;width:3px;background:linear-gradient(#ffe9a8,#b8862a)}' +
      '#acctov .ab>.alt{display:inline-block;width:calc(50% - 4px)}#acctov #ac2{margin-right:8px}' +
      '@media (orientation:landscape) and (max-height:520px){#acctov{flex-direction:row;justify-content:flex-end;align-items:center;overflow:hidden}#acctov .logo{position:fixed;left:0;top:0;bottom:30px;width:36vw;display:flex;align-items:center;justify-content:center;margin:0}#acctov .emb{width:min(28vw,58vh)}' +
      '#acctov .ab{margin:6px 2.5vw 6px auto;width:min(560px,60vw);max-height:calc(100% - 12px);overflow-y:auto;overscroll-behavior:contain;padding:16px 28px;-webkit-mask:none;mask:none;background:linear-gradient(180deg,rgba(10,14,24,.88),rgba(16,12,8,.84));border:1px solid rgba(232,192,106,.35);border-radius:6px;box-shadow:0 10px 40px rgba(0,0,0,.6),inset 0 0 30px rgba(255,190,80,.06)}#acctov .ab:before,#acctov .ab:after{display:none}#acctov .ab .crn{display:block}' +
      '#acctov .lb2{left:3vw;right:auto;width:30vw;bottom:14px}#acctov .lb2 span{display:block;font-size:10px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}#acctov .cpy{left:0;right:auto;width:36vw;font-size:9px}#acctov .ver{top:auto;bottom:46px;left:0;right:auto;width:36vw;text-align:center}#acctov .sv{display:grid;grid-template-columns:auto 1fr;align-items:center;column-gap:6px;row-gap:3px}#acctov .sv em{grid-column:1/-1;justify-self:start}}';
    document.head.appendChild(st);
  }
  var LMUS = null;
  function lmusStart() { try { if (window.__ONCG || /crazygames/.test(location.hostname)) return; /* 1/12: trên CrazyGames không phát nhạc tự làm (chưa rõ bản quyền) */ if (!LMUS) { LMUS = new Audio('audio/login.mp3?v=3012'); LMUS.loop = true; LMUS.volume = 0.55; } if (LMUS.paused && !LMUS._stop) LMUS.play().catch(function () { }); } catch (e) { } }
  window.tkLoginMusStop = function () { if (!LMUS) { LMUS = { _stop: 1 }; return; } LMUS._stop = 1; var a = LMUS; if (!a.pause) return; var t = setInterval(function () { a.volume = Math.max(0, a.volume - 0.05); if (a.volume <= 0.01) { clearInterval(t); a.pause(); } }, 120); };
  (function () { var f = function () { if (document.getElementById('acctov') || (document.getElementById('load') && document.getElementById('load').style.display !== 'none') || document.querySelector('#cgo')) lmusStart(); document.removeEventListener('pointerdown', f, true); document.removeEventListener('keydown', f, true); }; document.addEventListener('pointerdown', f, true); document.addEventListener('keydown', f, true); setTimeout(lmusStart, 300); })();
  var SRV = [['Thanh Long', 'Đông nghịt', 'r'], ['Bạch Hổ', 'Rất đông', 'r'], ['Chu Tước', 'Rất đông', 'r'], ['Huyền Vũ', 'Đông', 'o']];
  function srvName() { var v = +(ls('tkm_srv') || 0); return SRV[v] ? SRV[v][0] : SRV[0][0]; }
  window.tkSrvName = srvName;
  window.tkAcctId = function () { return user && user.uid || ''; };
  window.tkAcctEmail = function () { return (user && user.email || '').toLowerCase(); };
  window.tkCodeClaim = function (id) { if (!user) return Promise.reject(err('NO_SESSION')); return fsReq('POST', '/tkm_chat?documentId=code_' + encodeURIComponent(id), { fields: { n: { stringValue: '#code' }, m: { stringValue: id + '|' + user.uid }, t: { integerValue: String(Date.now()) } } }); };
  function srvHtml() { var v = +(ls('tkm_srv') || 0); return '<div class="srvs">' + SRV.map(function (s, i) { return '<div class="sv' + (i === v ? ' on' : '') + '" data-sv="' + i + '"><i class="' + (s[2] === 'o' ? 'o' : '') + '"></i>' + s[0] + '<em class="' + s[2] + '">' + s[1] + '</em></div>'; }).join('') + '</div>'; }
  function srvWire(b) { b.querySelectorAll('.sv').forEach(function (x) { x.onclick = function () { ls('tkm_srv', x.dataset.sv); b.querySelectorAll('.sv').forEach(function (y) { y.classList.toggle('on', y === x); }); var v = document.querySelector('#acctov .ver'); if (v) v.textContent = 'Máy chủ ' + srvName() + ' · bản 1.0'; }; }); }
  function show(html) { if (!box) { css(); box = document.createElement('div'); box.id = 'acctov'; document.body.appendChild(box); } var _ov = box.querySelector('.lvid'), _vt = _ov ? _ov.currentTime : 0; box.innerHTML = '<video class="lvid" data-src="login_bg.mp4?v=3" poster="login_bg.jpg?v=5" autoplay muted loop playsinline preload="none"></video><div class="logo"><img class="emb" src="emblem.webp?v=1" alt="Huyền Kiếm Tiên Đồ"></div><div class="ab"><i class="crn a"></i><i class="crn b"></i><i class="crn c"></i><i class="crn d"></i>' + html + '</div><div class="cpy">© 2026 Huyền Kiếm Tiên Đồ · Chứng Khoán Huy Nguyễn</div><div class="lb2"><div><i id="albi"></i></div><span id="albt">Đang tải thế giới…</span></div><div class="ver">Máy chủ ' + srvName() + ' · bản 1.0</div>'; srvWire(box); box.classList.add('hasv'); try { var v = box.querySelector('.lvid'); v.muted = true; (function(){var c=navigator.connection||{};if(c.saveData||/2g/.test(c.effectiveType||''))return;var go=function(){try{var w=box.querySelector('.lvid');if(w&&!w.getAttribute('src')){w.src=w.dataset.src;var q=w.play();if(q&&q.catch)q.catch(function(){})}}catch(e){}};var t=performance.now();if(t>9000)go();else setTimeout(go,9000-t)})();/* 1/12: video nền 1,8 MB tải sau 9 giây để nhường đường truyền cho game (CrazyGames đòi vào game < 20 s) */ if (_vt) { try { v.currentTime = _vt; } catch (e) { } } var pp = v.play(); if (pp && pp.catch) pp.catch(function () { }); } catch (e) { } lbTick(); box.style.display = 'flex'; return box; }
  var lbT = 0;
  function lbTick() { if (lbT) return; lbT = setInterval(function () { var t = document.getElementById('albt'), i = document.getElementById('albi'); if (!t || !box || box.style.display === 'none') { clearInterval(lbT); lbT = 0; return; } var txt = (typeof window.loadTxt === 'function') ? window.loadTxt() : ''; var pc = parseInt(txt) || 0; var ready = !!document.querySelector('#cgo:not([disabled])') || !document.getElementById('load'); if (ready) pc = 100; i.style.width = Math.max(3, pc) + '%'; box.classList.toggle('rdy', pc >= 100); t.textContent = pc >= 100 ? '✓ Thế giới đã tải xong — đăng nhập là vào ngay' : 'Đang tải thế giới ' + txt + ' — đăng nhập trong lúc chờ'; }, 400); }
  function hide() { if (box) box.style.display = 'none'; }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  /* 12/12 anh Huy: MẬT KHẨU CẤP 2 — tài khoản phụ <id>@c2.tkm.game (mật khẩu = MK cấp 2) giữ MK đăng nhập đã mã hóa AES-GCM bằng khóa suy ra từ MK cấp 2 (tkm_players/<uid phụ>.c2). Quên MK: nhập ID + MK cấp 2 → lấy lại MK. */
  var IT = 'https://identitytoolkit.googleapis.com/v1/accounts:';
  function c2Key(p2, id) { var e = new TextEncoder(); return crypto.subtle.importKey('raw', e.encode(p2), 'PBKDF2', false, ['deriveKey']).then(function (k) { return crypto.subtle.deriveKey({ name: 'PBKDF2', salt: e.encode('tkm-c2-' + id), iterations: 150000, hash: 'SHA-256' }, k, { name: 'AES-GCM', length: 256 }, false, ['encrypt', 'decrypt']); }); }
  function c2b(a) { return btoa(String.fromCharCode.apply(null, new Uint8Array(a))); }
  function c2u(x) { return Uint8Array.from(atob(x), function (c) { return c.charCodeAt(0); }); }
  function c2Auth(id, p2, reg) { return post(IT + (reg ? 'signUp' : 'signInWithPassword') + '?key=' + KEY, { email: id + '@c2.tkm.game', password: p2, returnSecureToken: true }); }
  function c2Save(id, p1, p2) {
    return c2Auth(id, p2, false).catch(function () { return c2Auth(id, p2, true).catch(function (e) { throw e.code === 'EMAIL_EXISTS' ? err('C2_WRONG') : e; }); }).then(function (j) {
      var iv = crypto.getRandomValues(new Uint8Array(12));
      return c2Key(p2, id).then(function (k) { return crypto.subtle.encrypt({ name: 'AES-GCM', iv: iv }, k, new TextEncoder().encode(p1)); }).then(function (ct) {
        return fetch(FS + '/tkm_players/' + j.localId, { method: 'PATCH', headers: { 'Authorization': 'Bearer ' + j.idToken, 'Content-Type': 'application/json' }, body: JSON.stringify({ fields: { c2: { stringValue: c2b(iv) + '.' + c2b(ct) }, t: { integerValue: String(Date.now()) } } }) }).then(function (r) { if (!r.ok) throw err('permission-denied'); });
      });
    });
  }
  function c2Get(id, p2) {
    return c2Auth(id, p2, false).catch(function (e) { throw err(e.code === 'NETWORK' ? 'NETWORK' : 'C2_BAD', e.message); }).then(function (j) {
      return fetch(FS + '/tkm_players/' + j.localId, { headers: { 'Authorization': 'Bearer ' + j.idToken } }).then(function (r) { return r.ok ? r.json() : null; });
    }).then(function (d) {
      var v = d && d.fields && d.fields.c2 && d.fields.c2.stringValue; if (!v) throw err('C2_BAD'); var a = v.split('.');
      return c2Key(p2, id).then(function (k) { return crypto.subtle.decrypt({ name: 'AES-GCM', iv: c2u(a[0]) }, k, c2u(a[1])); }).then(function (b) { return new TextDecoder().decode(b); });
    });
  }
  function c2View() {
    var v = (prof && prof.id) || (user && user.email || '').split('@')[0];
    var b = show('<h2>🔐 Mật khẩu cấp 2</h2><div class="sub">Tài khoản ' + esc(v) + '. Quên mật khẩu đăng nhập thì bấm "Quên mật khẩu" ở màn đăng nhập, nhập ID + mật khẩu cấp 2 để lấy lại.</div>' +
      '<div class="col"><input id="c2a" type="password" placeholder="Mật khẩu đăng nhập hiện tại" autocomplete="current-password"><input id="c2b" type="password" placeholder="Mật khẩu cấp 2 (ít nhất 6 ký tự)" autocomplete="off"></div>' +
      '<div class="msg" id="c2m"></div><div class="links"><button id="c2ok" class="go">Lưu</button><button id="c2x" class="alt">Quay lại</button></div>');
    var a = b.querySelector('#c2a'), c = b.querySelector('#c2b'), m = b.querySelector('#c2m');
    [a, c].forEach(function (x) { x.onkeydown = function (e) { e.stopPropagation(); }; });
    b.querySelector('#c2x').onclick = function () { charView(); };
    b.querySelector('#c2ok').onclick = function () {
      if (c.value.length < 6 || c.value === a.value) { m.style.color = '#ff9a7a'; m.textContent = 'Mật khẩu cấp 2 cần ít nhất 6 ký tự và khác mật khẩu đăng nhập'; return; }
      m.style.color = '#ffe9b0'; m.textContent = 'Đang lưu…';
      post(IT + 'signInWithPassword?key=' + KEY, { email: mail(v), password: a.value, returnSecureToken: true }).then(function () { return c2Save(v, a.value, c.value); })
        .then(function () { m.style.color = '#9fe0a0'; m.textContent = '✓ Đã lưu mật khẩu cấp 2.'; })
        .catch(function (e) { m.style.color = '#ff9a7a'; m.textContent = e.code === 'C2_WRONG' ? 'Tài khoản đã có mật khẩu cấp 2 khác — nhập đúng mật khẩu cấp 2 cũ' : /LOGIN|PASSWORD/.test(e.code || '') ? 'Sai mật khẩu đăng nhập hiện tại' : viErr(e); });
    };
  }
  function loginView(msg) {
    var b = show('<h2>Chọn máy chủ</h2>' + srvHtml() +
      '<div class="fr"><div class="col"><input id="aid" placeholder="Tài khoản (3–16 ký tự không dấu)" autocomplete="username" maxlength="16" autocapitalize="none" spellcheck="false">' +
      '<input id="apw" type="password" placeholder="Mật khẩu (ít nhất 6 ký tự)" autocomplete="current-password"><input id="apw2" type="password" placeholder="Mật khẩu cấp 2 (để lấy lại mật khẩu khi quên)" autocomplete="off" style="display:none"></div><button id="alog" class="go">Vào<br>game</button></div>' +
      '<div class="msg" id="amsg">' + (msg || '') + '</div><div class="links"><button id="areg" class="alt">Tạo tài khoản</button><button id="aoff" class="alt">Chơi thử ngay</button><button id="afg" class="alt">Quên mật khẩu</button></div>');
    var id = b.querySelector('#aid'), pw = b.querySelector('#apw'), pw2 = b.querySelector('#apw2'), m = b.querySelector('#amsg');
    function need2(t) { if (pw2.style.display !== 'none') return false; pw2.style.display = ''; pw2.focus(); m.style.color = '#ffe9b0'; m.textContent = t; return true; }
    pw2.onkeydown = function (e) { e.stopPropagation(); };
    b.querySelector('#afg').onclick = function () {
      if (need2('Nhập ID và mật khẩu cấp 2, rồi bấm "Quên mật khẩu" lần nữa')) return;
      var v = id.value.trim().toLowerCase(); if (!/^[a-z0-9_.]{3,16}$/.test(v) || pw2.value.length < 6) { m.style.color = '#ff9a7a'; m.textContent = 'Nhập ID và mật khẩu cấp 2 (ít nhất 6 ký tự)'; return; }
      m.style.color = '#ffe9b0'; m.textContent = 'Đang tìm lại mật khẩu…';
      c2Get(v, pw2.value).then(function (p1) { pw.value = p1; pw.type = 'text'; m.style.color = '#9fe0a0'; m.textContent = 'Mật khẩu của bạn là: ' + p1 + ' — đang vào game…'; setTimeout(function () { go(false); }, 1500); })
        .catch(function (e) { m.style.color = '#ff9a7a'; m.textContent = e.code === 'NETWORK' ? viErr(e) : 'Sai mật khẩu cấp 2, hoặc tài khoản này chưa đặt mật khẩu cấp 2'; });
    };
    id.value = ls('tkm_lastid') || '';
    function go(reg) {
      var v = id.value.trim().toLowerCase(); if (!/^[a-z0-9_.]{3,16}$/.test(v)) { m.textContent = 'ID 3–16 ký tự: chữ không dấu, số, _ hoặc .'; return; }
      if (pw.value.length < 6) { m.textContent = 'Mật khẩu cần ít nhất 6 ký tự'; return; }
      if (reg) { if (need2('Đặt thêm mật khẩu cấp 2 (dùng để lấy lại mật khẩu khi quên), rồi bấm "Tạo tài khoản" lần nữa')) return; if (pw2.value.length < 6 || pw2.value === pw.value) { m.style.color = '#ff9a7a'; m.textContent = 'Mật khẩu cấp 2 cần ít nhất 6 ký tự và khác mật khẩu đăng nhập'; return; } }
      m.style.color = '#ffe9b0'; m.textContent = 'Đang kết nối máy chủ…'; b.querySelectorAll('button').forEach(function (x) { x.disabled = true; });
      post('https://identitytoolkit.googleapis.com/v1/accounts:' + (reg ? 'signUp' : 'signInWithPassword') + '?key=' + KEY, { email: mail(v), password: pw.value, returnSecureToken: true })
        .then(function (j) { setTok(j); ls('tkm_lastid', v); if (reg) c2Save(v, pw.value, pw2.value).catch(function () { }); return readProf(); }).then(function () { if (!prof.id) prof.id = v; charView(); })
        .catch(function (e) { m.style.color = '#ff9a7a'; m.textContent = viErr(e); b.querySelectorAll('button').forEach(function (x) { x.disabled = false; }); });
    }
    b.querySelector('#alog').onclick = function () { go(false); }; b.querySelector('#areg').onclick = function () { go(true); };
    pw.onkeydown = function (e) { e.stopPropagation(); if (e.key === 'Enter') go(false); }; id.onkeydown = function (e) { e.stopPropagation(); };
    b.querySelector('#aoff').onclick = function () { ss('tkm_slot', 'off'); hide(); };
  }
  function charView() {
    var cs = prof.chars || [], n = cs.filter(Boolean).length, h = '<h2>Chọn máy chủ</h2>' + srvHtml() + '<h2>Chọn nhân vật</h2><div class="sub">' + esc(prof.id || '') + ' · ' + n + '/' + MAXC + ' nhân vật</div>';
    cs.forEach(function (c, i) { if (c) h += '<div class="ch" data-i="' + i + '"><div><b>' + esc(c.name || 'Nhân vật ' + (i + 1)) + '</b><br><small>' + esc(c.lv || '') + '</small></div><button class="x" data-del="' + i + '">Xóa</button></div>'; });
    if (n < MAXC) h += '<button id="anew">+ Tạo nhân vật mới</button>';
    h += (denied ? '<div class="msg">Máy chủ chưa mở quyền lưu — nhân vật chỉ lưu trên máy này.</div>' : '') + '<button id="ac2" class="alt">🔐 Mật khẩu cấp 2</button><button id="aout" class="alt">Đăng xuất</button>';
    var b = show(h);
    b.querySelectorAll('.ch').forEach(function (el) { el.onclick = function (ev) { if (ev.target.dataset.del) return; pick(+el.dataset.i); }; });
    b.querySelectorAll('[data-del]').forEach(function (el) { el.onclick = function (ev) { ev.stopPropagation(); var i = +el.dataset.del; /* 11/12 anh Huy: nút xóa nhân vật tạo thử — bấm lần 2 trong 4 giây mới xóa */ if (!el.dataset.ok) { el.dataset.ok = '1'; el.textContent = 'Bấm lần nữa để xóa vĩnh viễn'; el.style.background = '#8a1f1f'; el.style.color = '#fff'; setTimeout(function () { if (el.isConnected) { el.dataset.ok = ''; el.textContent = 'Xóa'; el.style.background = ''; el.style.color = ''; } }, 4000); return; } cs[i] = null; while (cs.length && !cs[cs.length - 1]) cs.pop(); writeProf(); charView(); }; });
    var nb = b.querySelector('#anew'); if (nb) nb.onclick = function () { var i = cs.findIndex(function (c) { return !c; }); if (i < 0) i = cs.length; ss('tkm_slot', user.uid + ':' + i); ss('tkm_new', '1'); ss('tkm_auto', '1'); ss('tkm_pend', 'wipe'); restore(null); acctBank(); acctShop(); location.reload(); };
    b.querySelector('#ac2').onclick = function () { c2View(); };
    b.querySelector('#aout').onclick = function () { ls('tkm_auth', null); user = null; prof = null; tok = null; ss('tkm_slot', null); loginView(); };
  }
  function pick(i) { ss('tkm_slot', user.uid + ':' + i); ss('tkm_new', null); ss('tkm_auto', '1'); ss('tkm_pend', 'L' + (prof.chars[i].save || '')); restore(prof.chars[i].save); acctBank(); acctShop(); location.reload(); }
  function resume() { var a; try { a = JSON.parse(ls('tkm_auth') || 'null'); } catch (e) { } if (!a) return Promise.reject(err('NO_SESSION')); user = { uid: a.u, email: a.e }; return token(); }
  function boot() {
    if (/noacct/.test(location.search) || window.__ONCG || /crazygames/.test(location.hostname)) return; /* 1/12: trên CrazyGames không dùng đăng nhập riêng (CrazyGames cấm đăng nhập ngoài) — chơi lưu trên máy */
    var s = ss('tkm_slot');
    /* 26/11: tải lại trang (F5) thì về màn chọn máy chủ / nhân vật — chỉ vào thẳng game ngay sau khi vừa bấm chọn hoặc tạo nhân vật */
    if (s === 'off') { ss('tkm_slot', null); s = null; }
    if (s && s.indexOf(':') > 0 && ss('tkm_auto') !== '1') { ss('tkm_slot', null); ss('tkm_new', null); s = null; }
    if (s && s.indexOf(':') > 0) {
      show('<h2>Huyền Kiếm Tiên Đồ</h2><div class="sub">Đang vào thế giới…</div>');
      var uid = s.split(':')[0], i = +s.split(':')[1];
      resume().then(function () { if (user.uid !== uid) throw err('NO_SESSION'); return readProf(); }).then(function () {
        slot = i; hide(); if (window.TKGAME && window.TKGAME.ready) window.TKGAME.ready(ss('tkm_new') === '1', ss('tkm_auto') === '1'); ss('tkm_auto', null); ss('tkm_new', null);
      }).catch(function () { ss('tkm_slot', null); loginView('Phiên đăng nhập đã hết, hãy đăng nhập lại.'); });
      return;
    }
    if (!ls('tkm_auth')) { loginView(); return; }
    show('<h2>Huyền Kiếm Tiên Đồ</h2><div class="sub">Đang kết nối…</div>');
    resume().then(readProf).then(charView).catch(function () { loginView(); });
  }
  setInterval(function () { save(false); }, 30000);
  addEventListener('pagehide', function () { save(true); delOnline(); });
  document.addEventListener('visibilitychange', function () { if (document.hidden) save(true); });
  return { fs: fsReq, boot: boot, save: save, viErr: viErr, setOnline: setOnline, delOnline: delOnline, queryOnline: queryOnline, sendChat: sendChat, pollChat: pollChat,
    get user() { return user; }, get slot() { return slot; }, get online() { return !!(user && slot >= 0 && !denied); }, get denied() { return denied; }, set denied(v) { denied = v; },
    switchChar: function () { save(true).then(function () { ss('tkm_slot', null); location.reload(); }); } };
})();
