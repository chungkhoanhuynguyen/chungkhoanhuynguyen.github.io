// ===== ĐIỀU KHIỂN TRÒ CHƠI, GIAO DIỆN, BOT CHAT =====
PLAT.ready.then(() => {
  const S = Sim, $ = (id) => document.getElementById(id);
  let ME = 0, OP = 1, NET = null;
  let G = null, running = false, acc = 0, speed = 1, slow = 1, slowT = 0, view = { lane: 0 }, diff = 'normal', myMascot = 'honglien', opMascot = 'bachy';
  let PNAME = ''; try { PNAME = localStorage.getItem('ttld_name') || ''; } catch (e) {}
  let selCard = null, selUnitId = null, hoverCell = null, mySect = 'thieulam';
  try { const sc = localStorage.getItem('ttld_sect'); if (sc && S.SECTS[sc]) mySect = sc; } catch (e) {}
  const rndSect = (not) => { const o = S.SECT_ORDER.filter((k) => k !== not); return o[Math.floor(Math.random() * o.length)]; };
  const ICON = {};
  try { const m = localStorage.getItem('ttld_mascot'); if (m && R.MASCOTS[m]) myMascot = m; const d = localStorage.getItem('ttld_diff'); if (d) diff = d; } catch (e) {}

  // ---------- khởi tạo đồ hoạ ----------
  V.init($('c3d'), $('ov'));
  window.addEventListener('resize', () => { V.resize(); V.setView(view.lane); });

  // ảnh thẻ: dựng nhân vật 3D rồi chụp
  function makeIcons() {
    const T = THREE, rr = new T.WebGLRenderer({ alpha: true, antialias: true, preserveDrawingBuffer: true });
    const sc = new T.Scene(); sc.add(new T.HemisphereLight('#ffe0c0', '#40283a', 0.9));
    const dl = new T.DirectionalLight('#ffffff', 0.8); dl.position.set(2, 4, 5); sc.add(dl);
    const cam = new T.PerspectiveCamera(30, 1, 0.1, 50);
    function shot(obj, size, h, d, face) {
      rr.setSize(size, size, false); if (face) { cam.position.set(0, h * 0.97, d * 0.36); cam.lookAt(0, h * 0.9, 0); } else { cam.position.set(0.0, h * 0.62, d); cam.lookAt(0, h * 0.5, 0); }
      obj.rotation.y = 0.35; sc.add(obj); rr.render(sc, cam); const url = rr.domElement.toDataURL(); sc.remove(obj); return url;
    }
    const bust = (obj, size) => { rr.setSize(size, size, false); cam.position.set(0.3, 1.5, 3.3); cam.lookAt(0, 1.2, 0); obj.rotation.y = 0.45; sc.add(obj); rr.render(sc, cam); const url = rr.domElement.toDataURL(); sc.remove(obj); return url; };
    const pose = (o) => { if (o.userData.mixer) o.userData.mixer.update(0.4); return o; };
    const um = (k) => { const m = V.UNIT_MODEL[k]; return (V.modelsReady() && V.makeModel(m[0], m[1], 1.55)) || V.makeHuman(S.UNITS[k].look, { weapon: S.UNITS[k].weapon }); };
    iconOf = (k) => ICON[k] || (ICON[k] = bust(V.makeHuman(S.UNITS[k].look, { weapon: S.UNITS[k].weapon, cape: S.UNITS[k].cape || null, wglow: S.UNITS[k].wglow || null }), 128));
    S.SEND_ORDER.forEach((k) => { const m = V.CREEP_MODEL[k]; const o = S.CREEPS[k].beast ? V.makeBeast(k) : V.makeHuman(R.CLOOK[k], { weapon: R.CLOOK[k].weapon }); ICON['s_' + k] = shot(pose(o), 128, 1.3, 3.4); });
    R.MASCOT_ORDER.forEach((k) => { ICON['m_' + k] = A3.portrait('m_' + k, 256, false); ICON['f_' + k] = A3.portrait('m_' + k, 128, true); if (!ICON['m_' + k]) { const o = V.makeMascot(k); o.scale.setScalar(1); ICON['m_' + k] = shot(pose(o), 256, 1.9, 4.2); ICON['f_' + k] = shot(pose(V.makeMascot(k)), 128, 2.4, 4.2, true); } });
  }
  let iconOf = () => '';

  // ---------- thẻ môn phái ----------
  const cardsEl = $('cards');
  function buildCards() { const sk = G && G.sects ? G.sects[ME] : mySect; cardsEl.innerHTML = S.SECTS[sk].units.map((k) => (iconOf(k), k)).map((k) => `<button class="card" data-u="${k}" aria-label="${S.UNITS[k].name}" style="--c:${S.UNITS[k].col}"><img src="${ICON[k]}" alt=""><span class="nm">${S.UNITS[k].name}</span><span class="cost"><span class="coin"></span><b class="cv">${G ? S.placeCost(G, ME, k) : S.UNITS[k].cost}</b></span></button>`).join(''); }
  cardsEl.addEventListener('click', (e) => {
    const b = e.target.closest('.card'); if (!b) return; Sfx.init(); Sfx.play('click');
    const k = b.dataset.u; selCard = selCard === k ? null : k; selUnitId = null; hidePanels(); showUnitInfo(k); refreshCards(); if (selCard) tutEv('card');
    if (pcell && selCard) { hoverCell = Object.assign({}, pcell); } else if (!selCard) clearPend();
    if (!selCard) $('pUnit').hidden = true;
  });
  function refreshCards() {
    const P = G ? G.players[ME] : null;
    cardsEl.querySelectorAll('.card').forEach((c) => { const pc = G ? S.placeCost(G, ME, c.dataset.u) : S.UNITS[c.dataset.u].cost; c.classList.toggle('sel', c.dataset.u === selCard); c.classList.toggle('poor', !!P && P.gold < pc); const ce = c.querySelector('.cv'); if (ce && ce.textContent !== String(pc)) ce.textContent = pc; });
  }

  // ---------- bảng thông tin ----------
  function statBlock(d, u) {
    const st = (k) => u ? S.stat(u, k) : d[k];
    const hp = u ? S.stat(u, 'hp') : d.hp;
    return (__EN?`<div class="stats"><div>HP<b>${Math.round(u ? u.hp : hp)}${u ? '/' + hp : ''}</b></div><div>ATK<b>${d.heal ? st('heal') + '♥' : st('dmg')}</b></div><div>SPD<b>${d.cd}s</b></div><div>RNG<b>${st('range')}</b></div></div>`:`<div class="stats"><div>Máu<b>${Math.round(u ? u.hp : hp)}${u ? '/' + hp : ''}</b></div><div>Công<b>${d.heal ? st('heal') + '♥' : st('dmg')}</b></div><div>Tốc<b>${d.cd}s</b></div><div>Tầm<b>${st('range')}</b></div></div>`);
  }
  function skillDesc(d) {
    const s = d.skill;
    const m = { summon: (__EN?'When chi is full, summons ':'Tích đủ nội lực thì triệu hồi ') + (s.unit ? S.UNITS[s.unit].name : (__EN?'disciples':'đệ tử')) + (__EN?' to fight alongside':' ra đánh cùng'), drain: (__EN?'Drains chi from nearby foes and heals allies':'Hút nội lực giặc quanh mình, hồi máu cho đồng môn'), whirl: (__EN?'Spins its weapon, slashing every nearby enemy':'Xoay vũ khí chém mọi kẻ địch xung quanh'), shock: (__EN?'Golden palm that stuns nearby foes':'Chưởng vàng làm choáng giặc quanh mình'), fan: (__EN?'Fires a fan of piercing hidden weapons':'Phóng một quạt ám khí xuyên hàng'), cloud: (__EN?'Releases a poison cloud that deals damage over time':'Thả mây độc gây sát thương liên tục'), massheal: (__EN?'Big heal for nearby allies':'Hồi máu lớn cho đồng môn quanh mình'), swordrain: (__EN?'Calls down a rain of swords from the sky':'Gọi mưa kiếm từ trời giáng xuống'), thunder: (__EN?'Strikes with giant lightning that stuns':'Giáng sét khổng lồ, làm choáng'), dragon: (__EN?'A golden dragon charges through enemy ranks':'Rồng vàng lao xuyên qua hàng giặc'), dash: (__EN?'Dashes in a line, striking every enemy in the path':'Lao thẳng một đường, chém mọi giặc trên đường đi'), shield: (__EN?'Shields nearby allies, absorbing incoming damage':'Tạo khiên hộ thể chặn sát thương cho đồng môn quanh mình'), vortex: (__EN?'Creates a venom vortex that pulls enemies to its center':'Tạo xoáy độc hút giặc vào giữa'), orbit: (__EN?'Spinning sword qi orbits the hero, cutting enemies that come close':'Kiếm khí xoay quanh người, chém giặc lại gần'), meteor: (__EN?'Calls down a meteor that explodes over a wide area':'Gọi thiên thạch rơi xuống nổ diện rộng') };
    if (s.ice) m.shock = (__EN?'A frost quake that freezes nearby enemies':'Băng chấn đóng băng giặc quanh mình'); if (s.arrow) m.swordrain = (__EN?'Looses a rain of arrows over an area':'Bắn mưa tên trút xuống một vùng');
    return `<div class="skill">${d.ult ? (__EN?'Signature Ultimate':'Tuyệt kỹ trấn phái') : (__EN?'Skill':'Tuyệt chiêu')}: <b>${s.name}</b> — ${m[s.type]}${s.type === 'summon' ? (__EN?' (full chi after ~10s)':' (nội lực đầy sau ~10s)') : (__EN?' (cooldown ':' (hồi ') + s.cd + 's)'}</div>`;
  }
  function showUnitInfo(k) {
    const d = S.UNITS[k], p = $('pUnit');
    p.innerHTML = (__EN?`<button class="x" data-x>×</button><h3>${d.name}</h3><div class="sub">${d.role} · ${G ? S.placeCost(G, ME, k) : d.cost} gold${G && S.placeCost(G, ME, k) > d.cost ? (__EN?' (+20% per duplicate)':' (mua trùng +20%/con)') : ''} · Tap a tile on your field to place</div>${statBlock(d)}${skillDesc(d)}`:`<button class="x" data-x>×</button><h3>${d.name}</h3><div class="sub">${d.role} · ${G ? S.placeCost(G, ME, k) : d.cost} vàng${G && S.placeCost(G, ME, k) > d.cost ? (__EN?' (+20% per duplicate)':' (mua trùng +20%/con)') : ''} · Chạm ô trên sân của bạn để đặt</div>${statBlock(d)}${skillDesc(d)}`);
    p.hidden = false; p.classList.add('ci'); botH();
  }
  // panel tướng luôn nằm trên thanh thẻ, không che thẻ (đỡ bấm nhầm)
  function botH() { const b = $('bottom'); if (!b) return; const r = b.getBoundingClientRect(); document.documentElement.style.setProperty('--botH', Math.round(innerHeight - r.top) + 'px'); }
  addEventListener('resize', () => setTimeout(botH, 100));
  function showUnit(u) {
    $('pUnit').classList.remove('ci'); botH();
    const d = S.UNITS[u.type], p = $('pUnit'), mine = u.owner === ME, P = G.players[ME];
    const canUp = mine && u.tier < S.MAX_TIER && (G.phase === 'build' || !u.active), uc = S.upCost(u), refund = u.fresh ? u.spent : Math.floor(u.spent * 0.6);
    p.innerHTML = (__EN?`<button class="x" data-x>×</button><h3>${u.tier >= S.MAX_TIER ? d.up.name : d.name} <span style="color:#ffd740">${'★'.repeat(u.tier + 1)}${'☆'.repeat(S.MAX_TIER - u.tier)}</span></h3><div class="sub">Level ${u.tier + 1}/5 · ${d.role}${mine ? '' : (__EN?' · opponent\'s':' · của đối thủ')}</div>${statBlock(d, u)}${skillDesc(d)}`:`<button class="x" data-x>×</button><h3>${u.tier >= S.MAX_TIER ? d.up.name : d.name} <span style="color:#ffd740">${'★'.repeat(u.tier + 1)}${'☆'.repeat(S.MAX_TIER - u.tier)}</span></h3><div class="sub">Cấp ${u.tier + 1}/5 · ${d.role}${mine ? '' : (__EN?' · opponent\'s':' · của đối thủ')}</div>${statBlock(d, u)}${skillDesc(d)}`) +
      (mine ? (__EN?`<div class="row">${u.tier < S.MAX_TIER ? (__EN?`<button class="big bUp" data-up ${canUp && P.gold >= uc ? '' : 'disabled'}>Upgrade ${u.tier + 2} · ${uc}</button>`:`<button class="big bUp" data-up ${canUp && P.gold >= uc ? '' : 'disabled'}>Lên cấp ${u.tier + 2} · ${uc}</button>`) : (__EN?'<span style="align-self:center;color:#ffd740;font-weight:800">Maxed</span>':'<span style="align-self:center;color:#ffd740;font-weight:800">Tối thượng</span>')}<button class="big bSell" data-sell ${G.phase === 'build' || !u.active ? '' : 'disabled'}>Sell +${refund}</button></div>`:`<div class="row">${u.tier < S.MAX_TIER ? (__EN?`<button class="big bUp" data-up ${canUp && P.gold >= uc ? '' : 'disabled'}>Upgrade ${u.tier + 2} · ${uc}</button>`:`<button class="big bUp" data-up ${canUp && P.gold >= uc ? '' : 'disabled'}>Lên cấp ${u.tier + 2} · ${uc}</button>`) : (__EN?'<span style="align-self:center;color:#ffd740;font-weight:800">Maxed</span>':'<span style="align-self:center;color:#ffd740;font-weight:800">Tối thượng</span>')}<button class="big bSell" data-sell ${G.phase === 'build' || !u.active ? '' : 'disabled'}>Bán +${refund}</button></div>`) : '');
    p.hidden = false; p.dataset.id = u.id;
  }
  $('avaMe').addEventListener('click', () => { if (!G || !running) return; const h = G.units.find((u) => u.hero && u.owner === ME); if (h) { Sfx.init(); Sfx.play('click'); hidePanels(); selCard = null; selUnitId = h.id; showUnit(h); refreshCards(); } });
  $('pUnit').addEventListener('click', (e) => {
    if (e.target.closest('[data-x]')) { hidePanels(); selCard = null; selUnitId = null; refreshCards(); return; }
    const id = +$('pUnit').dataset.id;
    const nowT = performance.now(); if (nowT - (window.__lastPB || 0) < 280) return; window.__lastPB = nowT;
    if (e.target.closest('[data-up]')) { if (doCmd({ t: 'upgrade', id })) { const u = S.findUnit(G, id); flushEvents(); if (u) showUnit(u); } else Sfx.play('deny'); }
    const sb = e.target.closest('[data-sell]');
    if (sb && !sb.classList.contains('cf')) { sb.classList.add('cf'); sb.dataset.t0 = sb.innerHTML; sb.innerHTML = (__EN?'Sell it?<small>tap again</small>':'Bán thật?<small>chạm lần nữa</small>'); setTimeout(() => { if (sb.isConnected && sb.classList.contains('cf')) { sb.classList.remove('cf'); sb.innerHTML = sb.dataset.t0; } }, 2500); Sfx.play('click'); return; }
    if (sb) { if (doCmd({ t: 'sell', id })) { flushEvents(); hidePanels(); selUnitId = null; } else Sfx.play('deny'); }
  });
  function hidePanels() { $('pUnit').hidden = true; $('pSend').hidden = true; $('quick').hidden = true; V.setSelected(null); }

  // phái quân
  $('btnSend').addEventListener('click', () => {
    Sfx.init(); Sfx.play('click');
    const p = $('pSend'); if (!p.hidden) { p.hidden = true; return; }
    hidePanels(); selCard = null; refreshCards();
    renderSend(); p.hidden = false;
  });
  function renderSend() {
    const P = G.players[ME];
    $('pSend').innerHTML = (__EN?`<button class="x" data-x>×</button><h3>Send Troops</h3><div class="sub">Send enemies to attack your opponent next wave. Every send permanently boosts your income.</div>`:`<button class="x" data-x>×</button><h3>Phái quân</h3><div class="sub">Gửi giặc sang đánh đối thủ ở đợt kế tiếp. Mỗi lần gửi tăng thu nhập vĩnh viễn.</div>`) +
      S.SEND_ORDER.map((k) => { const s = S.SENDS[k], c = S.CREEPS[k]; return (__EN?`<button class="sendrow" data-k="${k}" ${P.gold >= s.cost ? '' : 'disabled'}><img src="${ICON['s_' + k]}" alt=""><span><span class="nm">${c.name}</span><br><span class="ds">If it leaks: −${c.leak} enemy HP</span></span><span class="pr">${s.cost} gold<small>+${s.inc} income</small></span></button>`:`<button class="sendrow" data-k="${k}" ${P.gold >= s.cost ? '' : 'disabled'}><img src="${ICON['s_' + k]}" alt=""><span><span class="nm">${c.name}</span><br><span class="ds">Lọt thành: −${c.leak} máu địch</span></span><span class="pr">${s.cost} vàng<small>+${s.inc} thu nhập</small></span></button>`); }).join('');
  }
  $('pSend').addEventListener('click', (e) => {
    if (e.target.closest('[data-x]')) { $('pSend').hidden = true; return; }
    const b = e.target.closest('[data-k]'); if (!b) return;
    if (doCmd({ t: 'send', k: b.dataset.k })) { flushEvents(); renderSend(); } else Sfx.play('deny');
  });
  $('btnReady').addEventListener('click', () => { Sfx.init(); if (G && G.phase === 'build') { doCmd({ t: 'ready' }); Sfx.play('click'); toast((__EN?'Ready — waiting for opponent':'Đã sẵn sàng — chờ đối thủ')); } });

  // công cụ
  $('tView').addEventListener('click', () => { view.lane = 1 - view.lane; V.setView(view.lane); $('tView').innerHTML = view.lane === ME ? (__EN?'View<br>other side':'Xem<br>bên kia') : 'Xem<br>ta'; Sfx.play('click'); });
  const QN = [(__EN?'Ultra smooth':'Siêu mượt'), (__EN?'Smooth':'Mượt'), (__EN?'Beautiful':'Đẹp')];
  $('btnQ').textContent = (__EN?'⚙ Graphics: ':'⚙ Đồ hoạ: ') + QN[V.Q];
  const nextQ = () => { const q = (V.Q + 2) % 3; if (G && running && !confirm((__EN?'Switch graphics to "':'Đổi đồ hoạ sang "') + QN[q] + (__EN?'"? The page will reload and leave the current match.':'" sẽ tải lại trang, thoát trận hiện tại?'))) return; V.setQ(q); };
  $('btnQ').addEventListener('click', nextQ); $('tQ').addEventListener('click', nextQ);
  $('tMenu').addEventListener('click', (e) => { e.stopPropagation(); Sfx.init(); Sfx.play('click'); $('setp').hidden = !$('setp').hidden; });
  document.addEventListener('pointerdown', (e) => { if (!$('setp').hidden && !e.target.closest('#setp,#tMenu')) $('setp').hidden = true; });
  $('tSpeed').hidden = true; // đấu rank/online: không cho tua nhanh, thời gian mỗi đợt có hạn
  $('tSpeed').addEventListener('click', () => { speed = speed === 1 ? 2 : speed === 2 ? 3 : 1; $('tSpeed').textContent = 'x' + speed; Sfx.play('click'); });
  $('tSound').addEventListener('click', () => { Sfx.init(); const on = Sfx.toggle(); $('tSound').classList.toggle('off', !on); });
  $('tMusic').addEventListener('click', () => { Sfx.init(); const on = Sfx.toggleMusic(); $('tMusic').classList.toggle('off', !on); });
  $('tSound').classList.toggle('off', !Sfx.isOn()); $('tMusic').classList.toggle('off', !Sfx.isMusic());
  const QUICK = [['hello', (__EN?'Hi there 👋':'Chào nha 👋')], ['gg', 'GG'], ['praise', (__EN?'Awesome!':'Đỉnh quá!')], ['taunt', (__EN?'Just you wait!':'Chờ đấy!')], ['haha', 'Haha 😂'], ['gift', (__EN?'Here\'s a gift 🎁':'Gửi quà nè 🎁')]];
  $('quick').innerHTML = QUICK.map((q) => `<button data-q="${q[0]}">${q[1]}</button>`).join('') + (__EN?'<form id="chatForm" class="chatf"><input id="chatIn" maxlength="80" placeholder="Type a message…" autocomplete="off"><button>Send</button></form>':'<form id="chatForm" class="chatf"><input id="chatIn" maxlength="80" placeholder="Nhập tin nhắn…" autocomplete="off"><button>Gửi</button></form>');
  $('chatForm').addEventListener('submit', (e) => { e.preventDefault(); const t = ($('chatIn').value || '').trim().replace(/[<>]/g, '').slice(0, 80); if (!t) return; $('chatIn').value = ''; $('quick').hidden = true; chatMsg((__EN?'You':'Bạn'), t, true); Sfx.init(); if (NET) NET.send({ t: 'chat', s: t }); else Bot.replyText(t); });
  $('tChat').addEventListener('click', () => { const q = $('quick'); const was = q.hidden; hidePanels(); q.hidden = !was; });
  $('quick').addEventListener('click', (e) => { const b = e.target.closest('[data-q]'); if (!b) return; $('quick').hidden = true; chatMsg((__EN?'You':'Bạn'), b.textContent, true); if (NET) NET.send({ t: 'chat', s: b.textContent }); else Bot.reply(b.dataset.q); });

  // ---------- chạm / kéo trên sân ----------
  const cv = $('c3d'), ptrs = new Map(); let drag = null, pinch0 = 0, zoom0 = 1;
  V.cam.zoom = 1;
  cv.addEventListener('pointerdown', (e) => { cv.setPointerCapture(e.pointerId); ptrs.set(e.pointerId, { x: e.clientX, y: e.clientY, x0: e.clientX, y0: e.clientY, t: performance.now() });
    if (ptrs.size === 2) { const [a, b] = [...ptrs.values()]; pinch0 = Math.hypot(a.x - b.x, a.y - b.y); zoom0 = V.cam.zoom; drag = 'pinch'; } else drag = null; Sfx.init(); });
  cv.addEventListener('pointermove', (e) => {
    const p = ptrs.get(e.pointerId);
    if (!p) { if (e.pointerType === 'mouse' && selCard && G) { const h = V.pick(e.clientX, e.clientY); hoverCell = h && h.lane === ME ? h : null; } return; }
    const dx = e.clientX - p.x, dy = e.clientY - p.y; p.x = e.clientX; p.y = e.clientY;
    if (ptrs.size === 2) { const [a, b] = [...ptrs.values()]; const d = Math.hypot(a.x - b.x, a.y - b.y); V.cam.zoom = Math.max(0.55, Math.min(1.6, zoom0 * pinch0 / d)); V.cam.tdist = V.fitDist() * V.cam.zoom; return; }
    if (drag !== 'pan' && drag !== 'pinch' && Math.hypot(p.x - p.x0, p.y - p.y0) > (e.pointerType === 'mouse' ? 8 : 16)) drag = 'pan';
    if (drag === 'pan') { placeHint(null); const k = V.cam.dist / 520; V.cam.tx -= dx * k; V.cam.tz -= dy * k * 1.4; V.cam.x = V.cam.tx; V.cam.z = V.cam.tz; V.cam.tx = Math.max(-10, Math.min(V.LCX[1] + 10, V.cam.tx)); V.cam.tz = Math.max(-8, Math.min(14, V.cam.tz)); }
    if (e.pointerType === 'mouse' && selCard) { const h = V.pick(e.clientX, e.clientY); hoverCell = h && h.lane === ME ? h : null; }
  });
  const up = (e) => { const p = ptrs.get(e.pointerId); ptrs.delete(e.pointerId); if (!p) return; if (!drag && performance.now() - p.t < 450 && Math.hypot(e.clientX - p.x0, e.clientY - p.y0) < (e.pointerType === 'mouse' ? 8 : 16)) tap(e.clientX, e.clientY, e.pointerType); if (ptrs.size === 0) drag = null; };
  cv.addEventListener('pointerup', up); cv.addEventListener('pointercancel', (e) => { ptrs.delete(e.pointerId); drag = null; });
  cv.addEventListener('wheel', (e) => { V.cam.zoom = Math.max(0.55, Math.min(1.6, V.cam.zoom * (e.deltaY > 0 ? 1.08 : 0.93))); V.cam.tdist = V.fitDist() * V.cam.zoom; }, { passive: true });
  let pcell = null; // ô đang xem trước (cảm ứng)
  function placeHint(x, y) { const b = $('placeOk'); if (!b) return; if (x == null) { b.hidden = true; return; } b.hidden = false; b.style.left = Math.max(40, Math.min(innerWidth - 40, x)) + 'px'; b.style.top = Math.max(70, y - 64) + 'px'; }
  function clearPend() { pcell = null; hoverCell = null; placeHint(null); }
  $('placeOk').addEventListener('click', (e) => { e.stopPropagation(); if (!pcell || !selCard || !G || !running) { clearPend(); return; } const h = pcell; clearPend(); placeAt(h); });
  function placeAt(h) {
    if (G.players[ME].gold < S.placeCost(G, ME, selCard)) { toast((__EN?'Not enough gold':'Không đủ vàng')); Sfx.play('deny'); return; }
    if (S.popOf(G, ME) >= S.popCap(G)) { toast((__EN?'Army full ':'Đủ quân số ') + S.popCap(G) + (__EN?' — upgrade your heroes instead (+1 army slot each wave)':' — hãy nâng cấp tướng (mỗi đợt +1 quân số)')); Sfx.play('deny'); return; }
    if (doCmd({ t: 'place', u: selCard, cx: h.cx, cy: h.cy })) { flushEvents(); if (G.phase === 'fight') toast((__EN?'New disciples join the fight next wave':'Đệ tử mới sẽ vào trận từ đợt sau')); }
  }
  function tap(x, y, pt) {
    if (!G || !running) return;
    const h = V.pick(x, y); if (!h) { clearPend(); return; }
    $('quick').hidden = true; $('pSend').hidden = true;
    if (selCard && h.lane === ME) {
      if (h.cy < S.BUILD_Y0 || h.cy > S.BUILD_Y1 || h.cx < 0 || h.cx > S.LANE_W - 1) { clearPend(); toast((__EN?'You can only place in the build zone (lit tiles)':'Chỉ đặt được trong khu xây (ô sáng)')); Sfx.play('deny'); return; }
      const ex = G.units.find((u) => u.owner === ME && u.cx === h.cx && u.cy === h.cy);
      if (ex) { clearPend(); selectUnit(ex); return; }
      if (pt !== 'mouse' && !(pcell && pcell.cx === h.cx && pcell.cy === h.cy)) { pcell = { cx: h.cx, cy: h.cy, lane: h.lane }; hoverCell = h; placeHint(x, y); Sfx.play('click'); tutEv('preview'); return; }
      clearPend(); placeAt(h); return;
    }
    clearPend();
    // chọn đệ tử gần điểm chạm
    if (h.lane >= 0) {
      let best = null, bd = 0.85;
      G.units.forEach((u) => { if (u.owner !== h.lane) return; const d = Math.hypot(u.x - h.x, u.y - h.y); if (d < bd) { bd = d; best = u; } });
      if (best) { selectUnit(best); return; }
    }
    selUnitId = null; hidePanels();
  }
  function selectUnit(u) { selUnitId = u.id; selCard = null; refreshCards(); hidePanels(); showUnit(u); Sfx.play('click'); if (u.owner === ME) tutEv('unit'); }

  // ---------- thông báo ----------
  function toast(s, warn) { const d = document.createElement('div'); d.textContent = s; if (warn) d.className = 'warn'; $('toast').appendChild(d); setTimeout(() => d.remove(), 2600); while ($('toast').children.length > 3) $('toast').firstChild.remove(); }
  let annT = 0;
  function announce(big, small, red) {
    const a = $('announce'); a.className = red ? 'red' : ''; a.innerHTML = `<span class="t">${big}</span>${small ? `<span class="s">${small}</span>` : ''}`;
    clearTimeout(annT); annT = setTimeout(() => { a.innerHTML = ''; }, 1900);
  }
  function chatMsg(name, text, me, typing) {
    const c = $('chat'), d = document.createElement('div'); d.className = 'msg' + (me ? ' me' : '') + (typing ? ' typing' : '');
    d.innerHTML = `<b>${name}:</b> `; d.appendChild(document.createTextNode(text)); c.appendChild(d);
    while (c.children.length > 4) c.firstChild.remove();
    if (!typing) setTimeout(() => { d.style.transition = 'opacity .6s'; d.style.opacity = '0'; setTimeout(() => d.remove(), 700); }, 7000);
    return d;
  }

  // ---------- BOT CHAT có cảm xúc ----------
  const Bot = (() => {
    const NAMES = window.__EN ? ['xXShadowBladeXx', 'noodle_king', 'kiwi_ninja', 'DragonFist99', 'sir_taps_alot', 'moonlit_ronin', 'TofuWarrior', 'ghostpanda', 'LuckyLotus7', 'zenmaster_jo', 'crimsonfan', 'bambooBoi', 'PixelMonk', 'lazy_tiger', 'sneakyDumpling', 'IronCrane', 'BigBrainBen', 'tea_samurai', 'foxy_wuxia', 'NoScopeNinja', 'lil_sifu', 'qwertyHero', 'snek_lord', 'ProTowerGuy', 'misty_peak', 'RiceCakeRage', 'turtle_tank', 'yoloMonk', 'juniper88', 'captain_crit'] : ['deoyeuanh2005', 'hoangtucodon9x', 'boyhanoi_97', 'tieuthu_kute', 'xxsatthuxx', 'conan_vn', 'anhbaduoc123', 'meomeo2k3', 'buonvl_9x', 'kiemsi_codon', 'chimse_nho', 'datvietpro', 'langtu_ha', 'tuanbeo98', 'congchua_bongbong', 'quanghai_fan', 'thanhnien_nghiem', 'saobang9x', 'hoaxuong_rong', 'zZbatbaiZz', 'nhoxkute2006', 'vuaphongthu', 'anhtrai_mua', 'pikachu_vn', 'lananh_99', 'sieunhan_do', 'khongten123', 'thichthiquay', 'tuyetnhi_vl', 'kenzie_sg'];
    const L = {
      greet: { k: [(__EN?'come on, i\'ll give you 5 waves head start':'vào đi, chấp 5 đợt'), (__EN?'another noob huh':'lại gà nào nữa đây'), (__EN?'this castle\'s gonna be mine':'thành này sắp của t r'), (__EN?'hurry up or i\'m going afk':'chơi nhanh đi ko t afk')], v: ['hi ae', (__EN?'hey gl hf':'chào nha gl hf'), (__EN?'this one\'s gonna be close hehe':'trận này căng đây hihi'), (__EN?'hello, have fun!':'hello, chơi vui vẻ nha')], c: [(__EN?'who did i get matched with now':'lại ghép trúng ai đây'), (__EN?'hurry up':'nhanh lên'), (__EN?'k':'ờ'), (__EN?'how does this matchmaking even work':'ghép kiểu j vậy trời')] },
      pLeak: { k: [(__EN?'your wall\'s busted lol':'thủng thành r kìa haha'), (__EN?'defense made of paper':'phòng thủ như giấy'), (__EN?'leak leak leak':'lọt kìa lọt kìa'), (__EN?'can\'t even count them all':'đếm ko xuể luôn')], v: [(__EN?'oof a few got through':'ối lọt mấy con kìa'), (__EN?'hang in there!':'cố lên b ơi'), (__EN?'that\'s dangerous':'nguy hiểm v')], c: [(__EN?'deserved':'đáng đời'), (__EN?'told ya':'thấy chưa'), (__EN?'leak some more':'lọt nữa đi'), (__EN?'haha noob':'haha gà')] },
      bLeak: { k: [(__EN?'tiny mistake':'sơ suất tí thôi'), (__EN?'lucky you':'may cho m đấy'), (__EN?'won\'t leak next wave':'đợt sau ko lọt nữa đâu')], v: [(__EN?'ouch, they got through':'ui da lọt r'), (__EN?'sloppy build':'xây ẩu quá'), 'toang r toang r'], c: [(__EN?'what the heck':'gì v trời'), (__EN?'lag?':'lag à'), (__EN?'is the game bugged':'game bug à'), (__EN?'so annoying':'bực vl'), (__EN?'ugh lag':'đm lag')] },
      pSend: { k: [(__EN?'sending troops? not scared':'gửi quân à, sợ j'), (__EN?'more snacks for my disciples':'thêm đồ ăn cho đệ t'), (__EN?'that tiny army won\'t break my wall':'chút quân đó mà đòi phá thành')], v: [(__EN?'wait you actually sent':'ơ gửi thật à'), (__EN?'welp, gotta build more':'thôi xong phải xây thêm'), (__EN?'that\'s harsh':'ác quá à')], c: [(__EN?'dirty play':'chơi bẩn v'), (__EN?'ok i\'ll remember that':'ok nhớ mặt'), (__EN?'send more, let\'s see':'gửi nữa đi xem nào')] },
      bSend: { k: [(__EN?'a little gift for you':'quà cho m đấy'), (__EN?'can you hold it?':'đỡ đc ko'), (__EN?'have a taste':'nếm thử đi')], v: [(__EN?'sending a small gift hehe':'gửi xíu quà nha hihi'), (__EN?'little challenge':'thử thách xíu')], c: [(__EN?'take that':'nhận lấy'), (__EN?'payback time':'trả đũa nè')] },
      boss: { k: [(__EN?'{b} incoming, no fear':'{b} tới, sợ j'), (__EN?'let\'s see who survives {b}':'xem ai trụ đc {b}')], v: [(__EN?'{b} is here':'{b} kìa'), (__EN?'boss incoming guys':'boss tới r ae')], c: [(__EN?'{b} again':'lại {b}'), (__EN?'hate {b} so much':'ghét con {b} vl')] },
      bPerfect: { k: [(__EN?'zero leaks, see?':'ko lọt con nào, thấy chưa'), (__EN?'easy as pie':'dễ như ăn cháo'), (__EN?'wall of steel':'tường thép')], v: [(__EN?'yeah held it':'yeah giữ đc r'), (__EN?'phew, clean':'phù sạch sẽ')], c: [(__EN?'at least that one went ok':'ít ra lần này ổn')] },
      pPerfect: { k: [(__EN?'not bad':'cũng đc đấy'), (__EN?'meh':'tạm')], v: [(__EN?'nice build':'b xây khéo ghê'), (__EN?'that\'s legit good':'đỉnh thật')], c: [(__EN?'just lucky':'hên thôi'), (__EN?'copied a build online?':'xây copy mạng à')] },
      bAhead: { k: [(__EN?'gg early, save us both time':'gg sớm cho đỡ mệt'), (__EN?'just quit':'out đi'), (__EN?'you\'re not on my level':'ko phải đối thủ của t')], v: [(__EN?'i\'m ahead hehe':'dẫn r nè hihi'), (__EN?'keep going!':'cố lên nha b')], c: [(__EN?'smart move is to gg':'biết điều thì gg đi'), (__EN?'so easy':'dễ vl')] },
      bBehind: { k: [(__EN?'wait, i\'m just warming up':'đợi đấy mới khởi động'), (__EN?'it\'s still early':'còn sớm'), (__EN?'just lucky':'gặp may thôi')], v: [(__EN?'you\'re strong':'b mạnh quá'), (__EN?'teach me your secrets':'cho xin bí kíp với'), (__EN?'nooo i\'m losing':'huhu sắp thua')], c: [(__EN?'so salty rn':'cay thật sự'), (__EN?'my pc is lagging':'máy lag quá'), (__EN?'how did i get matched with you':'ghép kiểu j v')] },
      pCombo: { k: [(__EN?'lucky':'ăn may'), (__EN?'small combo':'combo nhỏ thôi')], v: [(__EN?'wow nice':'wow đẹp'), (__EN?'a penta kill!':'ngũ sát luôn kìa')], c: [(__EN?'hacks?':'hack à'), (__EN?'wait what??':'ủa??')] },
      win: { k: [(__EN?'this castle\'s mine, gg':'Lạc Dương của t r gg'), (__EN?'go practice more':'về luyện thêm đi')], v: [(__EN?'gg that was a good one':'gg b ơi trận hay'), (__EN?'close win, gg wp':'thắng sát nút, gg wp')], c: ['gg ez', (__EN?'told ya':'thấy chưa')] },
      lose: { k: [(__EN?'revenge next time':'lần sau phục thù'), (__EN?'hmph gg':'hừ gg')], v: [(__EN?'gg you played so well':'gg b chơi hay quá'), (__EN?'fair loss':'thua tâm phục')], c: [(__EN?'lag doesn\'t count':'lag ko tính'), (__EN?'gg... rematch?':'gg... ván nữa ko')] },
      r_hello: { k: [(__EN?'hi, get ready to lose':'ờ chào, chuẩn bị thua đi'), (__EN?'hmph':'hừ')], v: [(__EN?'hey':'chào b'), 'hi hi', 'hello'], c: [(__EN?'yeah':'ừ'), (__EN?'oh hi':'ờ chào'), 'j'] },
      r_gg: { k: [(__EN?'it\'s not over yet':'chưa xong đâu'), (__EN?'gg? we\'re still fighting':'gg j còn đánh')], v: ['gg', 'gg wp'], c: ['gg', (__EN?'yeah gg':'ừ gg')] },
      r_praise: { k: [(__EN?'it\'s nothing':'bt mà'), (__EN?'of course':'đương nhiên')], v: [(__EN?'hehe thanks':'hehe cảm ơn nha'), (__EN?'you\'re good too':'b cũng đỉnh mà')], c: [(__EN?'just average':'thường thôi'), (__EN?'k':'ờ')] },
      r_taunt: { k: [(__EN?'i\'m waiting':'t chờ'), (__EN?'ooh so scary':'sợ quá cơ'), (__EN?'less talk more play':'nói ít làm nhiều')], v: [(__EN?'haha i\'m shaking':'haha run quá'), (__EN?'don\'t do it':'đừng mà')], c: [(__EN?'who\'s scared':'ai sợ ai'), (__EN?'come at me':'lại đây'), (__EN?'talk talk talk':'nói nhiều')] },
      r_haha: { k: [(__EN?'what\'s so funny':'cười j'), (__EN?'laughing too early':'cười sớm thế')], v: ['=))', 'hihi', 'kkk'], c: [(__EN?'that funny huh':'hài lắm à'), '-_-', '??'] },
      r_q_sect: { k: [(__EN?'my sect is the best, obviously':'phái t mạnh nhất khỏi hỏi'), (__EN?'secrets aren\'t shared':'bí kíp ko truyền')], v: [(__EN?'i main this sect, the ultimate looks sick':'t hay chơi phái này, tuyệt kỹ đẹp lắm'), (__EN?'try Kunlun, the lightning is so satisfying':'thử côn lôn đi sét đã lắm')], c: [(__EN?'figure it out yourself':'tự tìm hiểu đi'), (__EN?'why do you ask':'hỏi chi')] },
      r_q_tip: { k: [(__EN?'upgrade expensive heroes, spamming cheap ones loses':'nâng cấp tướng đắt ấy, rải lính rẻ là thua'), (__EN?'tuition fee first':'học phí đâu')], v: [(__EN?'upgrades matter a lot, don\'t spam cheap heroes':'nâng cấp quan trọng lắm, đừng rải toàn tướng rẻ'), (__EN?'save gold past the thresholds for interest':'để dành vàng qua mốc đc cộng lãi đó')], c: [(__EN?'check the how-to-play':'xem cách chơi ấy'), 'ko bt'] },
      r_bot: { k: [(__EN?'beep boop, still winning 🤖':'bot cái j, t cao thủ'), (__EN?'takes one to know one':'m mới là bot')], v: [(__EN?'the AI tag doesn\'t lie lol':'ơ người thật mà'), (__EN?'running on pure coffee.exe':'bot đâu, đang ngồi cafe nè')], c: [(__EN?'bot and proud 🤖':'bot cái đầu'), (__EN?'saying that means you\'re losing':'nói v là thua r đó'), 'bot j'] },
      r_insult: { k: [(__EN?'beat me first, then talk':'thắng t r hẵng nói'), (__EN?'all talk':'mồm mép thôi')], v: [(__EN?'chill':'bình tĩnh b ơi'), (__EN?'it\'s just for fun':'chơi vui thôi mà')], c: [(__EN?'keep talking':'nói nữa đi'), (__EN?'who\'s the noob now':'ai gà hơn ai'), (__EN?'salty?':'cay à')] },
      r_thanks: { k: [(__EN?'no need':'ko cần'), (__EN?'yeah':'ừ')], v: [(__EN?'no problem':'ko có j nha'), 'ok b'], c: [(__EN?'k':'ờ'), 'ok'] },
      r_where: { k: [(__EN?'why ask':'hỏi làm j'), (__EN?'secret':'bí mật')], v: [(__EN?'europe':'hn nè'), 'sg nha b'], c: ['vn', (__EN?'not far':'gần đây thôi')] },
      r_age: { k: [(__EN?'old enough to beat you':'đủ tuổi thắng m'), (__EN?'why ask my age':'hỏi tuổi làm j')], v: [(__EN?'old enough lol':'2k mấy nè'), (__EN?'i\'m ancient':'già r b ơi')], c: [(__EN?'not telling':'ko nói'), (__EN?'guess':'đoán đi')] },
      r_misc: { k: [(__EN?'worry about your defense':'lo mà phòng thủ đi'), (__EN?'less talking':'nói ít thôi'), (__EN?'hmm':'hừm')], v: [(__EN?'yeah yeah let\'s keep playing':'ừ ừ chơi tiếp nha'), (__EN?'haha true':'haha đúng r'), (__EN?'busy building rn':'đang bận xây thành xíu'), 'ok b'], c: [(__EN?'k':'ờ'), '?', (__EN?'focus':'tập trung đi'), (__EN?'mhm':'ừm'), 'r sao'] },
      r_gift: { k: [(__EN?'weak gift':'quà yếu quá'), (__EN?'thanks, my disciples were hungry':'cảm ơn, đệ t đang đói')], v: [(__EN?'please don\'t':'thôi đừng mà'), (__EN?'what kind of gift is this':'quà j ghê v')], c: [(__EN?'ok i\'ll remember that':'ok nhớ đấy'), (__EN?'send more':'gửi nữa đi')] }
    };
    // gõ như người thật: viết tắt, bỏ dấu, chữ thường, thỉnh thoảng gõ sai rồi sửa
    const ABBR = [[/không/g, 'ko'], [/được/g, 'dc'], [/vậy/g, 'v'], [/rồi/g, 'r'], [/gì/g, 'j'], [/biết/g, 'bt'], [/bạn/g, 'b'], [/với/g, 'vs'], [/thôi/g, 'thoi'], [/quá/g, (__EN?'too':'qá')]];
    function humanize(t) {
      if (window.__EN) { if (Math.random() < 0.35) t = t.toLowerCase(); if (Math.random() < 0.25) t = t.replace(/[.!]$/, '') + ' ' + pick(['lol', 'xD', '😂', '😏', 'lmao', ':P']); return t; }
      if (Math.random() < 0.5) ABBR.forEach(([a, b]) => { if (Math.random() < 0.7) t = t.replace(a, b); });
      if (Math.random() < 0.3) t = t.normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/đ/g, 'd');
      if (Math.random() < 0.25) t = t.replace(/[.!]$/, '') + (Math.random() < 0.5 ? '' : ' ' + ['=))', ':))', 'kk', '😂', '😏', '-_-'][Math.floor(Math.random() * 6)]);
      return t;
    }
    const EN_FIX = { 'hi ae': 'hi all', 'toang r toang r': "we're doomed lol", 'hi hi': 'hehe', 'ko bt': 'idk', 'bot j': 'bot? lol', 'sg nha b': 'west coast', 'ok b': 'ok', 'j': 'what', 'vn': 'eu', 'r sao': 'so?', 'hihi': 'hehe', 'kkk': 'lmao', '=))': 'lol' };
    let name = '', per = 'v', busy = false, lastT = -99, mood = 0;
    function pick(arr) { return arr[Math.floor(Math.random() * arr.length)]; }
    function say(cat, force, vars) {
      if (G && G.pve) return;
      const now = performance.now() / 1000;
      if (!force && (busy || now - lastT < 6)) return;
      const set = L[cat]; if (!set) return;
      let line = pick(set[per] || set.v); if (window.__EN && EN_FIX[line]) line = EN_FIX[line]; if (vars) Object.keys(vars).forEach((k) => { line = line.replace('{' + k + '}', vars[k]); });
      line = humanize(line); busy = true; lastT = now;
      const typing = chatMsg(name, (__EN?'typing…':'đang gõ…'), false, true);
      const typo = Math.random() < 0.12 && line.length > 6;
      setTimeout(() => { typing.remove(); if (typo) { const k = 1 + Math.floor(Math.random() * (line.length - 2)); chatMsg(name, line.slice(0, k) + line[k + 1] + line[k] + line.slice(k + 2)); const ws = line.lastIndexOf(' ', k) + 1, we = line.indexOf(' ', k + 1); setTimeout(() => chatMsg(name, '*' + line.slice(ws, we < 0 ? line.length : we)), 900); } else chatMsg(name, line); Sfx.play('msg'); busy = false; }, 1500 + line.length * 95 + Math.random() * 2000);
    }
    return {
      start(nm) { name = nm || pick(NAMES); per = pick(['k', 'v', 'c']); mood = 0; busy = false; lastT = -99; setTimeout(() => say('greet', true), 2200); return name; },
      get name() { return name; }, randName() { return pick(NAMES); },
      ev(cat, p, vars) { if (Math.random() < p) say(cat, false, vars); },
      force(cat, vars) { say(cat, true, vars); },
      reply(q) { setTimeout(() => say('r_' + q, true), 1800 + Math.random() * 3000); },
      replyText(t) {
        const x = t.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/đ/g, 'd');
        const has = (...w) => w.some((k) => x.includes(k));
        if (window.__EN) {
          const q = /\b(bot|ai|robot|human|real)\b/.test(x) ? 'bot' : /\b(hi+|hello|hey|yo|sup|howdy)\b/.test(x) ? 'hello' : /\b(gg|good game)\b/.test(x) ? 'gg' : /\b(noob|trash|bad|ez|easy|loser|sucks?|garbage|stupid)\b/.test(x) ? 'insult'
            : /\b(nice|good|wow|pro|gj|wp|cool|great|insane|op)\b/.test(x) ? 'praise' : /\b(lol|lmao|ha(ha)+|xd|rofl)\b/.test(x) ? 'haha' : /\b(thx|thanks|thank|ty)\b/.test(x) ? 'thanks'
            : /\b(sect|class|clan|which|best|main)\b/.test(x) ? 'q_sect' : /\b(how|tips?|help|guide|strat|strategy)\b/.test(x) ? 'q_tip' : /\b(where|from|country)\b/.test(x) ? 'where' : /\b(age|old|years)\b/.test(x) ? 'age'
            : /\b(wait|come|die|lose|dead|scared)\b/.test(x) ? 'taunt' : 'misc';
          setTimeout(() => say('r_' + q, true), 2200 + Math.random() * 3500); return;
        }
        const q = has('bot', 'may a', 'nguoi that', 'ai ', 'ai?') && has('bot', 'that', 'may') ? 'bot' : has('chao', 'hello', 'hi ', 'hi!', 'xin chao', 'alo') || x === 'hi' ? 'hello' : has('gg', 'good game') ? 'gg' : has('ga', 'non', 'ngu', 'dot', 'kem', 'cui') ? 'insult'
          : has('hay', 'gioi', 'dinh', 'pro', 'manh', 'ghe') ? 'praise' : has('haha', 'hihi', 'kk', 'lol', '=))', ':))') ? 'haha' : has('cam on', 'thank', 'tks', 'thanks') ? 'thanks'
          : has('phai', 'mon phai', 'he phai') ? 'q_sect' : has('cach', 'meo', 'bi kip', 'lam sao', 'the nao', 'chi', 'huong dan') ? 'q_tip' : has('o dau', 'que', 'ha noi', 'sai gon') ? 'where' : has('tuoi', 'bao nhieu', 'nam sinh') ? 'age'
          : has('cho', 'doi day', 'chet', 'thua', 'de') ? 'taunt' : 'misc';
        setTimeout(() => say('r_' + q, true), 2200 + Math.random() * 3500); // đọc tin rồi mới gõ, như người thật
      }
    };
  })();

  // ---------- xử lý sự kiện ----------
  let streak = 0, streakT = 0, totalKills = 0;
  const STREAK = { 2: (__EN?'Double Kill':'Song Sát'), 3: (__EN?'Triple Kill':'Tam Sát'), 4: (__EN?'Quadra Kill':'Tứ Sát'), 5: (__EN?'Penta Kill':'Ngũ Sát'), 7: (__EN?'Bloodbath':'Huyết Tẩy Giang Hồ'), 10: (__EN?'Unstoppable':'Vô Địch Thiên Hạ'), 15: (__EN?'Godlike':'Thần Cản Sát Thần') };
  function handle(e) {
    V.onEvent(e, G);
    const vis = (lane) => lane === view.lane;
    switch (e.e) {
      case 'kill':
        if (e.lane === ME) {
          totalKills++;
          Sfx.play('kill', e.boss);
          if (e.fb) { announce((__EN?'First Blood!':'Nhất Huyết!'), (__EN?'First enemy slain this match':'Hạ địch đầu tiên của trận')); Sfx.play('jackpot', 4); V.cheer(ME); }
          const now = G.time;
          streak = now - streakT < 1.4 ? streak + 1 : 1; streakT = now;
          if (STREAK[streak]) { announce(STREAK[streak] + '!', streak >= 5 ? (__EN?'The master is pleased':'Chưởng môn hài lòng') : ''); Sfx.play('jackpot', Math.min(14, streak * 2)); V.cheer(ME); if (streak === 5) botEv('pCombo', 0.6); }
          if (e.boss) { slow = 0.35; slowT = 0.9; announce((__EN?'Slain ':'Hạ ') + S.CREEPS[e.type].name + '!', '+' + e.g + (__EN?' gold':' vàng')); Sfx.play('gong', true); }
        } else if (vis(OP)) Sfx.play('kill', e.boss);
        if (e.g && e.lane === ME) coinFly(e, Math.min(e.boss ? 18 : 6, 2 + e.g));
        break;
      case 'hit': if (vis(e.lane)) { if (e.k === 'slash') { Sfx.play('slash'); Sfx.play('clang'); } else if (e.k === 'dart' || e.k === 'fandart') Sfx.play('thud'); else if (e.k === 'sword') Sfx.play('sword'); else if (e.k === 'poison') Sfx.play('poison'); else if (e.k === 'dragon') Sfx.play('boom'); else Sfx.play('magic'); } break;
      case 'shoot': if (vis(e.lane)) Sfx.play(e.k === 'dart' ? 'dart' : e.k === 'sword' ? 'sword' : 'magic'); break;
      case 'chain': if (vis(e.lane)) Sfx.play('zap'); break;
      case 'chit': if (vis(e.lane)) Sfx.play(e.boss ? 'boom' : 'thud'); break;
      case 'skill': if (vis(e.lane)) { if (e.big) Sfx.play('ult');
        Sfx.play(e.k === 'dash' ? (e.palm ? 'palm' : 'windsword') : e.k === 'shield' ? 'lotus' : e.k === 'vortex' ? 'poison' : e.k === 'orbit' ? 'windsword' : e.k === 'meteor' ? 'fire' : e.k === 'shock' ? (e.ice ? 'ice' : e.toad ? 'toad' : e.big ? 'palm' : 'boom') : e.k === 'fan' ? (e.big ? 'needles' : 'dart') : e.k === 'cloud' ? (e.fire ? 'fire' : 'poison') : e.k === 'swordrain' ? (e.wind ? 'windsword' : e.big && e.c === '#80deea' ? 'ice' : 'swordrain') : e.k === 'dragon' ? (e.n > 1 ? 'roar' : 'dragon') : e.k === 'thunder' ? (e.fx === 'fire' ? 'fire' : e.fx === 'palm' ? 'palm' : 'thunder') : e.k === 'whirl' ? (e.sw ? 'windsword' : 'whirl') : e.k === 'massheal' ? 'heal' : e.k); } break;
      case 'strike': if (vis(e.lane)) Sfx.play(e.fx === 'thunder' ? 'thunder' : e.fx === 'fire' ? 'fire' : e.fx === 'palm' ? 'boom' : e.sty === 'ice' ? 'ice' : 'sword'); break;
      case 'gateHit':
        if (e.lane === ME) { Sfx.play('gateHit'); $('vig').style.opacity = 1; setTimeout(() => { $('vig').style.opacity = 0; }, 350); botEv('pLeak', 0.3); }
        else { if (vis(OP)) Sfx.play('gateHit'); botEv('bLeak', 0.4); }
        break;
      case 'leak': if (e.lane === ME) toast((__EN?'Enemies broke through the line!':'Giặc lọt qua phòng tuyến!'), true); break;
      case 'waveStart': { tutEv('fight');
        Sfx.setFight(true); Sfx.play('gong', e.boss); streak = 0;
        const pat = S.WAVE_PATTERNS[e.w - 1], boss = pat.find((x) => S.CREEPS[x[0]].boss);
        if (boss) { announce(S.CREEPS[boss[0]].name, (__EN?'Wave ':'Đợt ') + e.w + (__EN?' — the boss appears!':' — trùm xuất hiện!'), true); botEv('boss', 0.6, { b: S.CREEPS[boss[0]].name }); }
        else announce((__EN?'Wave ':'Đợt ') + e.w, pat.map((x) => x[1] + ' ' + S.CREEPS[x[0]].name).join(' · '));
        hidePanels(); selUnitId = null;
        break;
      }
      case 'laneClear':
        if (e.lane === ME && e.perfect) { announce((__EN?'Perfect!':'Hoàn Hảo!'), (__EN?'Not a single enemy got through':'Không để lọt tên giặc nào')); Sfx.play('perfect'); V.cheer(ME); botEv('pPerfect', 0.3); }
        if (e.lane === OP && e.perfect) botEv('bPerfect', 0.25);
        break;
      case 'income': if (e.p === ME) { toast('+' + e.g + (__EN?' gold income':' vàng thu nhập')); Sfx.play('coin'); } break;
      case 'waveEnd': { tutEv('build');
        Sfx.setFight(false);
        const d = G.players[OP].hp - G.players[ME].hp;
        if (d >= 8) botEv('bAhead', 0.4); else if (d <= -8) botEv('bBehind', 0.45);
        break;
      }
      case 'send':
        if (e.p === OP) { toast((__EN?'Opponent sent ':'Đối thủ phái ') + S.CREEPS[e.k].name + (__EN?' to your castle!':' sang thành bạn!'), true); botEv('bSend', 0.5); }
        else { toast((__EN?'Sent ':'Đã phái ') + S.CREEPS[e.k].name + (__EN?' — arriving next wave':' — tới đợt sau')); Sfx.play('send'); botEv('pSend', 0.7); }
        break;
      case 'place': if (e.p === ME) { Sfx.play('place'); tutEv('place'); } break;
      case 'upgrade': if (e.p === ME) { Sfx.play('upgrade'); tutEv('upgrade'); } break;
      case 'sell': if (e.p === ME) Sfx.play('sell'); break;
      case 'unitDie': if (vis(e.p)) Sfx.play('thud'); break;
      case 'over': setTimeout(endGame, 1200); break;
    }
  }
  function botEv(c, p, v) { if (!NET) Bot.ev(c, p, v); }
  function botForce(c, v) { if (!NET) Bot.force(c, v); }
  function doCmd(c) {
    c.p = ME;
    if (NET && NET.role === 'guest') { NET.send({ t: 'cmd', c: c }); Sfx.play('click'); return true; }
    if (NET && NET.role === 'host') { NET.q.push(c); Sfx.play('click'); return true; }
    const ok = S.apply(G, c); if (!ok) Sfx.play('deny'); return ok;
  }
  function flushEvents() { for (const e of G.ev) handle(e); G.ev.length = 0; refreshCards(); updateHUD(true); }

  // ---------- Tiền bay về túi kiểu máy xèng ----------
  let goldShown = 0, coinT = 0;
  function coinFly(e, n) {
    const tgt = $('gold').getBoundingClientRect(), tx = tgt.left + 8, ty = tgt.top + tgt.height / 2;
    setTimeout(() => {
      const sp = V.screenOf(e.lane, e.x, e.y, 0.3);
      for (let i = 0; i < n; i++) {
        const d = document.createElement('div'); d.className = 'flycoin';
        const ox = (Math.random() - 0.5) * 60, oy = (Math.random() - 0.5) * 30;
        d.style.transform = `translate(${sp.x + ox}px,${sp.y + oy}px)`; document.body.appendChild(d);
        setTimeout(() => { d.style.transition = `transform ${0.45 + Math.random() * 0.25}s cubic-bezier(.5,-0.4,.7,1), opacity .2s ${0.5}s`; d.style.transform = `translate(${tx}px,${ty}px) scale(.6)`; }, 20 + i * 45);
        setTimeout(() => { d.remove(); Sfx.play('coin'); const g = $('res'); g.classList.remove('bump'); void g.offsetWidth; g.classList.add('bump'); }, 560 + i * 45);
      }
    }, 450);
  }
  // ---------- HUD ----------
  let hudT = 0;
  // chỉ ghi DOM khi giá trị đổi — tránh tính lại bố cục mỗi khung hình (đỡ giật trên điện thoại)
  const sT = (id, v) => { const e = $(id); if (e && e._t !== v) { e._t = v; e.textContent = v; } };
  const sH = (id, v) => { const e = $(id); if (e && e._h !== v) { e._h = v; e.innerHTML = v; } };
  const sW = (id, f) => { const e = $(id); const v = (Math.round(f * 2) / 2) + '%'; if (e && e._w !== v) { e._w = v; e.style.width = v; } };
  const sD = (id, v) => { const e = $(id); if (e && e._d !== v) { e._d = v; e.style.display = v; } };
  function updateHUD(force) {
    if (!G) return; hudT -= 1; if (!force && hudT > 0) return; hudT = 2;
    const P = G.players[ME], O = G.players[OP], maxA = G.maxHp[ME], maxB = G.maxHp[OP];
    sT('wave', (__EN?'Wave ':'Đợt ') + G.wave + '/' + (G.maxWave || S.MAX_WAVE));
    sH('phase', G.phase === 'build' ? (__EN?'Build <b>':'Xây dựng <b>') + Math.max(0, Math.ceil(G.phaseT)) + 's</b>' : G.phase === 'fight' ? (__EN?'Battle':'Giao chiến') : (__EN?'Finished':'Kết thúc'));
    goldShown += (P.gold - goldShown) * 0.25; if (Math.abs(P.gold - goldShown) < 0.6) goldShown = P.gold; sT('gold', String(Math.round(goldShown))); { let tr = 0; S.SAVE.forEach((m, i) => { if (P.gold >= m[0]) tr = i + 1; }); const nx = S.SAVE[tr]; sT('inc', '+' + P.income + (__EN?'/wave · Interest ':'/đợt · Lãi ') + tr + '/5' + (tr ? ' +' + Math.round(S.SAVE[tr - 1][1] * 100) + '%' : '') + (nx && innerWidth > 700 ? (__EN?' · next tier ':' · mốc sau ') + nx[0] : '') + (__EN?' · Army ':' · Quân ') + S.popOf(G, ME) + '/' + S.popCap(G) + (function () { const sy = S.synOf(G, ME); return (__EN?' · Synergy ':' · Đồng môn ') + sy.n + '/8' + (sy.b ? ' +' + Math.round(sy.b * 100) + '%' : ''); })()); }
    sW('hpMe', 100 * P.hp / maxA); sW('hpOp', 100 * O.hp / maxB);
    sT('hpMeN', (__EN?'Castle ':'Thành ') + P.hp + '/' + maxA + (__EN?' · Power ':' · Lực ') + P.value); sT('hpOpN', (__EN?'Castle ':'Thành ') + O.hp + '/' + maxB + (__EN?' · Power ':' · Lực ') + O.value);
    const rb = $('btnReady'), rbd = G.phase !== 'build' || P.ready; if (rb.disabled !== rbd) rb.disabled = rbd; sT('btnReady', G.phase === 'build' ? (P.ready ? (__EN?'Waiting…':'Chờ…') : (__EN?'Ready':'Sẵn sàng')) : (__EN?'Fight':'Chiến'));
    // thanh boss
    const boss = G.creeps.find((c) => c.lane === view.lane && S.CREEPS[c.type].boss && c.hp > 0);
    if (boss) { sD('bossbar', 'block'); sT('bossN', S.CREEPS[boss.type].name); sW('bossB', 100 * boss.hp / boss.max); } else sD('bossbar', 'none');
    refreshCards();
    if (selUnitId && !$('pUnit').hidden) { const u = S.findUnit(G, selUnitId); if (u) { V.setSelected(u); const hp = $('pUnit').querySelector('.stats b'); if (hp) hp.textContent = Math.round(u.hp) + '/' + S.stat(u, 'hp'); } else { hidePanels(); selUnitId = null; } }
    if (!$('pSend').hidden) { $('pSend').querySelectorAll('.sendrow').forEach((b) => { b.disabled = P.gold < S.SENDS[b.dataset.k].cost; }); }
  }

  // ---------- vòng lặp ----------
  let last = performance.now();
  let loopErr = 0;
  function loop(now) { try { loopBody(now); } catch (e) { console.error(e); if (loopErr++ < 3) toast((__EN?'Error: ':'Lỗi: ') + (e && e.message || e), true); } requestAnimationFrame(loop); }
  function loopBody(now) {
    let dt = Math.min(0.05, (now - last) / 1000); last = now;
    if (catchN > 0 && G && running && !NET && !G.over) { const m = Math.min(catchN, 240); for (let i = 0; i < m && !G.over; i++) { S.aiThink(G, OP, diff); S.step(G); for (const e of G.ev) if (e.e === 'over') catchOver = e; G.ev.length = 0; } catchN -= m; for (const o of G.units) { o.px = o.x; o.py = o.y; } for (const o of G.creeps) { o.px = o.x; o.py = o.y; } $('phase').textContent = (__EN?'Syncing match… ':'Đồng bộ trận… ') + Math.round(catchN * S.DT) + 's'; if (catchN <= 0 || G.over) { catchN = 0; if (catchOver) { G.ev.push(catchOver); catchOver = null; flushEvents(); } else { refreshCards(); updateHUD(true); } } }
    if (G && running && !G.over) {
      if (slowT > 0) { slowT -= dt; if (slowT <= 0) slow = 1; }
      acc += dt * (NET ? 1 : speed) * slow; if (NET && NET.role === 'guest' && NET.frames.length > 4) acc += S.DT * Math.min(6, NET.frames.length - 3);
      let n = 0;
      while (acc >= S.DT && n < 8) {
        acc -= S.DT; n++;
        for (const o of G.units) { o.px = o.x; o.py = o.y; }
        for (const o of G.creeps) { o.px = o.x; o.py = o.y; }
        for (const o of G.projs) { o.px = o.x; o.py = o.y; }
        if (NET && NET.role === 'guest') { const f = NET.frames.shift(); if (!f) { acc = 0; break; } f.c.forEach((c) => S.apply(G, c)); }
        else if (NET && NET.role === 'host') { const cs = NET.q.splice(0); cs.forEach((c) => S.apply(G, c)); NET.send({ t: 'f', k: G.tick, c: cs }); if (NET.lost) S.aiThink(G, OP, 'normal'); }
        else S.aiThink(G, OP, diff);
        if (G.phase === 'build' && tutHold()) G.phaseT = Math.max(G.phaseT, 8); S.step(G);
        flushEvents();
      }
    } else if (G && G.over) { acc = 0; if (running && G.ev.length) flushEvents(); }
    if (G) {
      V.setGhost(selCard && hoverCell && view.lane === ME ? selCard : null, hoverCell, hoverCell && G.players[ME].gold >= (selCard ? S.placeCost(G, ME, selCard) : 0) && hoverCell.cy >= S.BUILD_Y0 && hoverCell.cy <= S.BUILD_Y1 && !G.units.some((u) => u.owner === ME && u.cx === hoverCell.cx && u.cy === hoverCell.cy));
      V.frame(G, Math.min(1, acc / S.DT), dt, view);
      if (now - lastSave > 3000) { lastSave = now; saveMatch(); }
      updateHUD();
    }
  }

  // ---------- bắt đầu / kết thúc ----------
  function newGame(rs) {
    if (NET) { try { NET.close(); } catch (e) {} } NET = null; ME = 0; OP = 1; $('btnSend').hidden = false;
    const others = R.MASCOT_ORDER.filter((k) => k !== myMascot); opMascot = others[Math.floor(Math.random() * others.length)];
    if (rs) { G = S.revive(rs.G); myMascot = G.mascots[0]; opMascot = G.mascots[1]; mySect = G.sects[0]; diff = rs.diff || diff; RANK.botPts = rs.botPts || 0; }
    else { const base = { seed: (Math.random() * 1e9) | 0, mascots: [myMascot, opMascot], sects: [mySect, rndSect(mySect)] }; if (camp) Object.assign(base, campCfg(camp.L, camp.d)); G = S.create(base); } buildCards(); $('btnSend').hidden = !!G.pve;
    G.maxHp = [G.players[0].hp, G.players[1].hp];
    V.initMascots(G.mascots); view.lane = 0; V.cam.orbit = false; V.setView(0, true); $('tView').innerHTML = (__EN?'View<br>enemy':'Xem<br>địch');
    $('avaMe').style.backgroundImage = `url(${ICON['f_' + myMascot]})`; $('avaOp').style.backgroundImage = `url(${ICON['f_' + opMascot]})`;
    const bn = Bot.start(rs ? rs.bn : nextBn); matchBn = bn; nextBn = null; V.setCastleNames([(__EN?'Castle ':'Thành ') + PNAME, (__EN?'Castle ':'Thành ') + bn]); { const a = RANK.info(RANK.pts), b2 = RANK.info(RANK.botPts); V.setTitles([[a.hero, a.col, a.t], [b2.hero, b2.col, b2.t]]); }
    $('nmMe').innerHTML = PNAME.replace(/&/g,'&amp;') + ' <small>' + R.MASCOTS[myMascot].name + '</small>';
    $('nmOp').innerHTML = bn + (window.__EN ? ' <span class="aitag">AI</span>' : '') + ' <small>' + S.SECTS[G.sects[1]].name + ' · ' + RANK.title(RANK.botPts) + '</small>';
    $('nmMe').innerHTML = PNAME.replace(/&/g,'&amp;') + ' <small>' + S.SECTS[mySect].name + '</small>';
    $('chat').innerHTML = ''; streak = 0; totalKills = 0; selCard = null; selUnitId = null; hidePanels();
    running = true; acc = 0; flushEvents();
    toast((__EN?'Tap a ':'Chạm thẻ tướng ') + S.SECTS[mySect].name + (__EN?' hero card, then tap a tile to place it':', rồi chạm ô trên sân để đặt'));
    revived = false; reviveOffered = false; PLAT.play(); tutStart(); Sfx.setFight(false);
    if (G.pve && warChest) { G.players[ME].gold += warChest; toast((__EN?'War chest: +':'Rương chiến: +') + warChest + (__EN?' gold':' vàng')); warChest = 0; }
    if (G.pve) { matchBn = ''; $('nmOp').innerHTML = (__EN?'Imperial Army <small>ally · AI</small>':'Quân triều đình <small>đồng minh · máy</small>'); V.setCastleNames([(__EN?'Castle ':'Thành ') + PNAME, (__EN?'Imperial Outpost':'Đồn triều đình')]); announce((__EN?'Stage ':'Ải ') + camp.L + ': ' + campName(camp.L), DIFFS[camp.d][0] + (__EN?' · survive ':' · trụ vững ') + G.maxWave + (__EN?' waves':' đợt giặc')); }
  }
  let matchBn = '', lastSave = 0, nextBn = null, mmTimer = null;
  function saveMatch() { if (!G || !running || NET || G.over || !matchBn) return; try { const o = {}; for (const k in G) if (k !== 'rng' && k !== 'ev') o[k] = G[k]; localStorage.setItem('ttld_match', JSON.stringify({ G: o, bn: matchBn, diff, botPts: RANK.botPts, name: PNAME, t: Date.now() })); } catch (e) {} }
  function clearMatch() { try { localStorage.removeItem('ttld_match'); } catch (e) {} }
  function loadMatch() { try { const j = JSON.parse(localStorage.getItem('ttld_match') || 'null'); if (j && j.G && Date.now() - j.t < 6 * 3600e3) return j; } catch (e) {} clearMatch(); return null; }
  window.addEventListener('pagehide', saveMatch); document.addEventListener('visibilitychange', () => { if (document.hidden) saveMatch(); });
  $('tGiveUp').addEventListener('click', () => {
    if (!G || !running || G.over) return; Sfx.init();
    if (!confirm(G.pve ? (__EN?'Abandon this stage? It will count as a loss.':'Bỏ ải này? Sẽ tính là thua ải.') : (__EN?'Surrendering counts as a LOSS and costs rank points. Are you sure?':'Đầu hàng sẽ tính THUA và bị trừ điểm rank. Bạn chắc chắn?'))) return;
    G.players[ME].hp = 0; G.over = true; G.winner = OP; G.phase = 'over'; clearMatch(); if (NET) { try { NET.send({ t: 'chat', s: (__EN?'(surrendered)':'(đã đầu hàng)') }); NET.close(); } catch (e) {} } endGame();
  });
  let revived = false, reviveOffered = false, lastJade = 0, rkD = 0;
  function endGame() {
    if (G && !G.over) return; rkD = 0;
    clearMatch(); PLAT.stop(); if (tutStep < 9) tutEnd(); else tutEnd(true);
    running = false; const w = G.winner === -1 ? -1 : (G.winner === ME ? 0 : 1), P = G.players[ME];
    const coop = NET && NET.mode === 'coop', okc = coop && G.players[0].hp > 0 && G.players[1].hp > 0; $('endT').textContent = coop ? (okc ? (__EN?'Castles Defended':'Thủ Thành Thành Công') : (__EN?'Castle Fallen':'Thất Thủ')) : w === 0 ? (__EN?'Victory':'Chiến Thắng') : w === 1 ? (__EN?'Castle Fallen':'Thất Thủ') : (__EN?'Draw':'Hoà');
    $('endT').style.color = (coop ? okc : w === 0) ? '#ffdf8a' : '#ff7a6a';
    $('endS').textContent = coop ? (okc ? (__EN?'Both castles held all 20 waves':'Hai thành cùng trụ vững 20 đợt giặc') : (__EN?'A castle has fallen — train up and take revenge':'Một thành đã thất thủ — cùng luyện thêm rồi phục thù')) : w === 0 ? (__EN?'Luoyang stands firm as a rock':'Thành Lạc Dương vững như bàn thạch') : w === 1 ? (__EN?'Your castle fell — train up and take revenge':'Thành đã bị phá — luyện thêm rồi phục thù') : (__EN?'An even match':'Hai bên ngang tài ngang sức');
    $('endStats').innerHTML = (__EN?`<div>Wave<b>${G.wave}</b></div><div>Kills<b>${P.kills}</b></div><div>Castle HP<b>${P.hp}</b></div>`:`<div>Đợt<b>${G.wave}</b></div><div>Hạ giặc<b>${P.kills}</b></div><div>Máu thành<b>${P.hp}</b></div>`);
    document.querySelectorAll('#end .rk,#end .stars,#end .rew,#end .rwrow').forEach((x) => x.remove());
    const won = coop ? okc : w === 0;
    if (G.pve) {
      const hpF = P.hp / (G.maxHp ? G.maxHp[0] : 30), st = w === 0 ? (hpF >= 0.8 ? 3 : hpF >= 0.4 ? 2 : 1) : 0, k = campKey(camp.L, camp.d), first = !CS[k] && st > 0;
      if (st > (CS[k] || 0)) { CS[k] = st; try { localStorage.setItem('ttld_camp', JSON.stringify(CS)); } catch (e) {} }
      $('endT').textContent = w === 0 ? (__EN?'Stage Cleared':'Phá Ải Thành Công') : (__EN?'Castle Fallen':'Thất Thủ'); $('endS').textContent = (__EN?'Stage ':'Ải ') + camp.L + ': ' + campName(camp.L) + ' · ' + DIFFS[camp.d][0];
      $('endStats').insertAdjacentHTML('beforebegin', `<div class="stars">${[1, 2, 3].map((i) => `<span class="${i <= st ? 'on' : ''}" style="animation-delay:${0.35 * i}s">★</span>`).join('')}</div>`);
      const nx = camp.L < 15 && campOpen(camp.L + 1, 0);
      $('endStats').insertAdjacentHTML('afterend', `<div class="rew">${w === 0 ? (first ? (__EN?'🎉 First clear! ':'🎉 Lần đầu phá ải! ') : '') + (nx && camp.L < 15 ? (__EN?'Unlocked <b>Stage ':'Đã mở <b>Ải ') + (camp.L + 1) + ': ' + campName(camp.L + 1) + '</b>' : camp.L === 15 ? (__EN?'You\'ve brought peace to the realm!':'Bạn đã dẹp yên thiên hạ!') : '') + (camp.d < 3 ? (__EN?' · Unlocked difficulty <b>':' · Mở độ khó <b>') + DIFFS[camp.d + 1][0] + '</b>' : '') : (__EN?'3 stars requires keeping ≥ 80% castle HP. Try upgrading stronger heroes!':'3 sao cần giữ ≥ 80% máu thành. Thử nâng cấp tướng mạnh hơn!')}</div>`);
      $('btnAgain').textContent = w === 0 && camp.L < 15 ? (__EN?'⚔ Next stage':'⚔ Ải tiếp theo') : (__EN?'↻ Retry stage':'↻ Đánh lại ải');
      lastJade = w === 0 ? 15 + 3 * camp.L + 10 * st + (first ? 25 : 0) : 5; if (first && camp.L >= 1) PLAT.happy();
      if (w === 0 && camp.L === 1) tutEnd(true);
      if (w === 0 && camp.L >= 3) { let was = false; try { was = !!localStorage.getItem('ttld_rkopen'); localStorage.setItem('ttld_rkopen', '1'); } catch (x) {} if (!was) setTimeout(() => announce((__EN?'Ranked Unlocked!':'Đã mở Đấu Rank!'), (__EN?'Head to the lobby to fight masters from everywhere':'Về sảnh để đấu với cao thủ khắp nơi')), 600); }
    } else { $('btnAgain').textContent = (__EN?'⚔ Find next match':'⚔ Tìm trận tiếp'); rkD = rankResult(coop ? (okc ? 0 : 1) : w) || 0; lastJade = NET ? 20 : w === 0 ? 30 : w === 1 ? 10 : 15; }
    addJade(lastJade);
    const shield = !G.pve && !NET && rkD < 0 && !cdLeft('rk');
    const offer = shield ? (__EN?`<button class="big rwd" data-rw="rk">${adTxt((__EN?'Keep my rank':'Giữ nguyên rank'), (__EN?'Keep my rank':'Giữ nguyên rank'))}<small>Don't lose ${-rkD} pts</small></button>`:`<button class="big rwd" data-rw="rk">${adTxt((__EN?'Keep my rank':'Giữ nguyên rank'), (__EN?'Keep my rank':'Giữ nguyên rank'))}<small>Không bị trừ ${-rkD} điểm</small></button>`)
      : G.pve && w === 1 && !revived ? (__EN?`<button class="big rwd" data-rw="rv">${adTxt((__EN?'Second chance':'Cơ hội thứ hai'), (__EN?'Second chance':'Cơ hội thứ hai'))}<small>Restore 50% castle HP and keep fighting</small></button>`:`<button class="big rwd" data-rw="rv">${adTxt((__EN?'Second chance':'Cơ hội thứ hai'), (__EN?'Second chance':'Cơ hội thứ hai'))}<small>Hồi 50% máu thành rồi đánh tiếp</small></button>`)
      : lastJade >= 10 ? (__EN?`<button class="big rwd" data-rw="x2">${adTxt((__EN?'Double Jade':'Nhân đôi Ngọc'), (__EN?'Double Jade':'Nhân đôi Ngọc'))}<small>+${lastJade} ◆ more</small></button>`:`<button class="big rwd" data-rw="x2">${adTxt((__EN?'Double Jade':'Nhân đôi Ngọc'), (__EN?'Double Jade':'Nhân đôi Ngọc'))}<small>+${lastJade} ◆ nữa</small></button>`) : '';
    reviveOffered = G.pve && w === 1 && !revived && adOK();
    $('endStats').insertAdjacentHTML('afterend', (__EN?`<div class="rew jd">+${lastJade} ◆ Jade <small>(total ◆ <span class="jadeN">${JADE}</span>)</small></div>${offer && adOK() ? '<div class="row rwrow">' + offer + '</div>' : ''}`:`<div class="rew jd">+${lastJade} ◆ Ngọc <small>(có ◆ <span class="jadeN">${JADE}</span>)</small></div>${offer && adOK() ? '<div class="row rwrow">' + offer + '</div>' : ''}`));
    $('end').hidden = false; $('end').classList.add('nolk'); setTimeout(() => $('end').classList.remove('nolk'), 900); clearPend(); Sfx.play(won ? 'win' : 'lose'); Sfx.setFight(false); if (won) celebrate();
    botForce(w === 1 ? 'win' : 'lose');
  }
  document.addEventListener('click', (e) => {
    const b = e.target.closest('[data-rw]'); if (!b || b.disabled) return;
    if (b.dataset.rw === 'rk') { rewarded('rk', 600, () => { const d = -rkD; rkD = 0; RANK.add(d); if (window.ACCT && ACCT.user) ACCT.saveResult(RANK.pts, -1).catch(() => {}); showRank(); const r = RANK.info(RANK.pts), tg = document.querySelector('#end .rk'); if (tg) tg.innerHTML = (__EN?`Rank: <b style="color:${r.col}">${r.name}</b> (±0 pts) · 🛡 rank protected`:`Rank: <b style="color:${r.col}">${r.name}</b> (±0 điểm) · 🛡 đã giữ nguyên rank`); b.disabled = true; b.innerHTML = (__EN?'✓ Rank protected':'✓ Đã giữ nguyên rank'); toast((__EN?'Your rank is safe!':'Rank được giữ nguyên!')); }); return; }
    if (b.dataset.rw === 'x2') rewarded('x2', 0, () => { addJade(lastJade); b.disabled = true; b.innerHTML = '✓ +' + lastJade + ' ◆'; });
    else rewarded('rv', 0, () => {
      revived = true; const P = G.players[ME]; P.hp = Math.ceil(G.maxHp[ME] * 0.5); G.over = false; G.winner = -1; if (G.wave < G.maxWave) G.wave++; G.phase = 'build'; G.phaseT = 25; G.players[0].ready = G.players[1].ready = false;
      $('end').hidden = true; running = true; acc = 0; PLAT.play(); announce((__EN?'Second chance!':'Cơ hội thứ hai!'), (__EN?'Castle restored to 50% HP — hold the line':'Thành hồi 50% máu — giữ vững nhé')); Sfx.play('gong', true);
    });
  });
  $('btnAgain').addEventListener('click', () => { if (NET) { $('end').hidden = true; showStart(); return; }
    if (!reviveOffered) { $('btnAgain').disabled = true; PLAT.ad('midgame').then(() => { $('btnAgain').disabled = false; again(); }); } else again(); });
  function again() {
    if (camp) { const won = G.winner === ME; const L = won && camp.L < 15 ? camp.L + 1 : camp.L, d = won && camp.L < 15 ? 0 : camp.d; campSel = { L, d }; startCamp(L, d); return; } findMatch(); }
  // pháo hoa + mưa vàng khi thắng — cảm giác thành tựu
  function celebrate() {
    const c = $('fw'), g = c.getContext('2d'); c.width = innerWidth; c.height = innerHeight; c.hidden = false; const P = [];
    const boom = (x, y, col) => { for (let i = 0; i < 60; i++) { const a = Math.random() * 6.28, v = 2 + Math.random() * 5; P.push({ x, y, vx: Math.cos(a) * v, vy: Math.sin(a) * v, l: 1, c: col, s: 2 + Math.random() * 2 }); } Sfx.play('coin'); };
    let n = 0; const iv = setInterval(() => { boom(innerWidth * (0.15 + Math.random() * 0.7), innerHeight * (0.12 + Math.random() * 0.35), ['#ffd740', '#ff5252', '#69f0ae', '#40c4ff', '#ea80fc'][n % 5]); if (++n > 9) clearInterval(iv); }, 320);
    for (let i = 0; i < 70; i++) P.push({ x: Math.random() * innerWidth, y: -Math.random() * innerHeight * 0.6, vx: 0, vy: 2 + Math.random() * 3, l: 3, c: '#ffd740', s: 4, coin: 1 });
    const t0 = performance.now(); (function f() { g.clearRect(0, 0, c.width, c.height); for (const p of P) { p.x += p.vx; p.y += p.vy; p.vy += p.coin ? 0.05 : 0.08; p.vx *= 0.98; p.l -= p.coin ? 0.004 : 0.016; if (p.l <= 0) continue; g.globalAlpha = Math.min(1, p.l); g.fillStyle = p.c; g.beginPath(); if (p.coin) g.ellipse(p.x, p.y, p.s, p.s * 0.7, 0, 0, 6.3); else g.arc(p.x, p.y, p.s, 0, 6.3); g.fill(); }
      if (performance.now() - t0 < 5500) requestAnimationFrame(f); else { c.hidden = true; } })();
  }
  $('btnMenu').addEventListener('click', () => { $('end').hidden = true; showStart(); });

  // màn hình chọn linh vật
  function showStart(keepPage) {
    $('start').hidden = false; running = false; PLAT.stop(); tutEnd(); updJade(); updRankBtn(); Sfx.setMenu(); document.body.classList.add('menu'); $('pname').value = /^(hiepkhach|Hero)\d+$/.test(PNAME) ? '' : PNAME; showRank(); document.querySelectorAll('.rk').forEach((x) => x.remove());
    $('mrow').innerHTML = R.MASCOT_ORDER.map((k) => `<button class="mc${k === myMascot ? ' sel' : ''}" data-m="${k}"><img src="${ICON['m_' + k]}" alt=""><div class="nm">${R.MASCOTS[k].name}</div><div class="bn">${R.MASCOTS[k].bonus}</div></button>`).join('');
    renderSects(); updPick(); if (!keepPage) goPage('home');
    document.querySelectorAll('#diff button').forEach((b) => b.classList.toggle('on', b.dataset.d === diff));
    G = S.create({ seed: 1, mascots: [myMascot, R.MASCOT_ORDER.find((k) => k !== myMascot)] }); G.maxHp = [G.players[0].hp, G.players[1].hp];
    V.initMascots(G.mascots); V.cam.orbit = true; V.cam.zoom = 0.85; V.setView(0, true);
  }
  function goPage(pg) { document.querySelectorAll('#start .pg').forEach((x) => { x.hidden = x.dataset.pg !== pg; }); const bx = document.querySelector('#start .box'); if (bx) bx.scrollTop = 0; }
  document.addEventListener('click', (e) => { const b = e.target.closest('[data-go]'); if (!b || $('start').hidden) return; Sfx.init(); Sfx.play('click'); goPage(b.dataset.go); if (b.dataset.go === 'home') { pickS = mySect; updPick(); } if (b.dataset.go === 'pick') { pickS = mySect; renderSects(); } if (b.dataset.go === 'camp') renderCamp(); });
  function updPick() { if (!$('pkHero')) return; $('pkImg').src = ICON['f_' + myMascot] || ICON['m_' + myMascot] || ''; $('pkHero').textContent = R.MASCOTS[myMascot].name; $('pkSect').textContent = S.SECTS[mySect].name; $('pkSect').style.color = S.SECTS[mySect].col; }
  let acctTab = 'login';
  document.querySelectorAll('[data-tab]').forEach((b) => b.addEventListener('click', () => { acctTab = b.dataset.tab; document.querySelectorAll('[data-tab]').forEach((x) => x.classList.toggle('on', x === b)); $('btnLogin').hidden = acctTab !== 'login'; $('btnReg').hidden = acctTab !== 'reg'; $('pw2Row').hidden = acctTab !== 'reg'; $('ppw').autocomplete = acctTab === 'reg' ? 'new-password' : 'current-password'; $('acctMsg').textContent = ''; }));
  function stars(pw) { const n = Math.max(1, Math.min(5, Math.round((pw - 0.93) / 0.025) + 1)); return '★'.repeat(n) + '☆'.repeat(5 - n); }
  function renderSects() {
    const box = $('srow'); if (!box) return;
    box.innerHTML = S.SECT_ORDER.map((k) => { const c = S.SECTS[k]; return `<button class="sc${k === pickS ? ' sel' : ''}${sectOpen(k) ? '' : ' lk'}" data-s="${k}" style="--c:${c.col}"><b>${c.ch}</b><span>${sectOpen(k) ? '' : '🔒'}${c.name}</span></button>`; }).join('');
    const c = S.SECTS[pickS];
    $('sinfo').innerHTML = (__EN?`<div class="sh"><b style="color:${c.col}">${c.name}</b> <span class="st">${stars(c.pw)}</span></div><div class="sm">${c.motto}</div><div class="su">Ultimate: <b>${c.ult || ''}</b></div><div class="sl">${c.units.map((k, i) => `<span>${S.UNITS[k].name}<i>${S.UNITS[k].cost}</i></span>`).join('')}</div>`:`<div class="sh"><b style="color:${c.col}">${c.name}</b> <span class="st">${stars(c.pw)}</span></div><div class="sm">${c.motto}</div><div class="su">Tuyệt kỹ: <b>${c.ult || ''}</b></div><div class="sl">${c.units.map((k, i) => `<span>${S.UNITS[k].name}<i>${S.UNITS[k].cost}</i></span>`).join('')}</div>`)
      + (sectOpen(pickS) ? '' : (__EN?`<div class="unl"><b>🔒 This sect is locked</b><div class="ur">${adOK() ? (cdLeft('sect') ? `<button class="sbtn" disabled>${AD} ${cdLeft('sect')}s</button>` : `<button class="sbtn gold" data-unl="ad">${adTxt((__EN?'Watch ad to unlock':'Xem quảng cáo để mở'), (__EN?'Unlock for free':'Mở miễn phí'))}</button>`) : noAdNote()}<button class="sbtn" data-unl="jade" ${JADE >= SECT_PRICE ? '' : 'disabled'}>◆ ${SECT_PRICE} Jade</button></div><small>You have ◆ <span class="jadeN">${JADE}</span> Jade · win matches to earn more</small></div>`:`<div class="unl"><b>🔒 Phái này chưa mở</b><div class="ur">${adOK() ? (cdLeft('sect') ? `<button class="sbtn" disabled>${AD} ${cdLeft('sect')}s</button>` : `<button class="sbtn gold" data-unl="ad">${adTxt((__EN?'Watch ad to unlock':'Xem quảng cáo để mở'), (__EN?'Unlock for free':'Mở miễn phí'))}</button>`) : noAdNote()}<button class="sbtn" data-unl="jade" ${JADE >= SECT_PRICE ? '' : 'disabled'}>◆ ${SECT_PRICE} Ngọc</button></div><small>Bạn có ◆ <span class="jadeN">${JADE}</span> Ngọc · thắng trận để nhận thêm</small></div>`));
  }
  $('srow') && $('srow').addEventListener('click', (e) => { const b = e.target.closest('[data-s]'); if (!b) return; Sfx.init(); Sfx.play('click'); pickS = b.dataset.s; if (sectOpen(pickS)) { mySect = pickS; try { localStorage.setItem('ttld_sect', mySect); } catch (x) {} } renderSects(); });
  $('mrow').addEventListener('click', (e) => { const b = e.target.closest('[data-m]'); if (!b) return; Sfx.init(); Sfx.play('click'); myMascot = b.dataset.m; try { localStorage.setItem('ttld_mascot', myMascot); } catch (x) {} showStart(true); });
  $('diff').addEventListener('click', (e) => { const b = e.target.closest('[data-d]'); if (!b) return; diff = b.dataset.d; try { localStorage.setItem('ttld_diff', diff); } catch (x) {} Sfx.init(); Sfx.play('click'); document.querySelectorAll('#diff button').forEach((x) => x.classList.toggle('on', x.dataset.d === diff)); });
  // Tìm trận rank: chờ 8–15 giây như ghép người thật, có thể huỷ
  function findMatch() {
    if (!nameOk()) return; camp = null; Sfx.init(); Sfx.play('click'); $('end').hidden = true; $('mm').hidden = false; $('mmFound').hidden = true; $('mmCancel').hidden = false;
    const wait = 8 + Math.random() * 7, t0 = Date.now(); clearInterval(mmTimer);
    mmTimer = setInterval(() => {
      const el = (Date.now() - t0) / 1000; $('mmTime').textContent = '00:' + String(Math.floor(el)).padStart(2, '0');
      if (el >= wait) {
        clearInterval(mmTimer); diff = RANK.pickBot(); nextBn = Bot.randName(); const r = RANK.info(RANK.botPts);
        $('mmCancel').hidden = true; $('mmFound').hidden = false; $('mmFound').innerHTML = (__EN?`Opponent found<br><b>${nextBn}</b>${window.__EN ? ' <span class="aitag">AI</span>' : ''} · <span style="color:${r.col}">${r.name}</span>`:`Đã tìm thấy đối thủ<br><b>${nextBn}</b>${window.__EN ? ' <span class="aitag">AI</span>' : ''} · <span style="color:${r.col}">${r.name}</span>`); Sfx.play('gong', true);
        setTimeout(() => { $('mm').hidden = true; $('start').hidden = true; document.body.classList.remove('menu'); V.cam.zoom = 1; newGame(); }, 1800);
      }
    }, 250);
  }
  $('mmCancel').addEventListener('click', () => { clearInterval(mmTimer); $('mm').hidden = true; Sfx.play('click'); if ($('start').hidden) showStart(); });
  $('btnPlay').addEventListener('click', () => { if (!rankOpen()) { Sfx.play('deny'); toast((__EN?'Clear Stage 3 in Campaign to unlock Ranked':'Phá Ải 3 trong Vượt Ải để mở Đấu Rank'), true); renderCamp(); goPage('camp'); return; } findMatch(); });
  // ---------- TÀI KHOẢN ----------
  function acctUI(u, pf) {
    $('acctOut').hidden = !!(u && pf); $('acctIn').hidden = !(u && pf);
    if (u && pf) { PNAME = pf.name; $('pname').value = pf.name; $('acctName').textContent = pf.name; RANK.set(pf.pts || 0); showRank(); }
  }
  if (window.ACCT && ACCT.ok()) { ACCT.init(); ACCT.on(acctUI); }
  function acctDo(kind) {
    const id = ($('pname').value || '').trim(), pw = $('ppw').value || '';
    if (!window.ACCT || !ACCT.ok()) { $('acctMsg').textContent = (__EN?'Couldn\'t load accounts, check your connection':'Chưa tải được phần tài khoản, kiểm tra mạng'); return; }
    if (!/^[a-zA-Z0-9_.]{3,16}$/.test(id)) { $('acctMsg').textContent = (__EN?'ID must be 3–16 characters: letters, numbers, _ or .':'ID 3–16 ký tự, chỉ chữ không dấu, số, dấu _ hoặc .'); return; }
    if (pw.length < 6) { $('acctMsg').textContent = (__EN?'Password needs at least 6 characters':'Mật khẩu cần ít nhất 6 ký tự'); return; }
    if (kind === 'reg' && pw !== $('ppw2').value) { $('acctMsg').textContent = (__EN?'Passwords don\'t match':'Hai lần nhập mật khẩu không khớp'); return; }
    $('acctMsg').textContent = kind === 'reg' ? (__EN?'Creating account…':'Đang tạo tài khoản…') : (__EN?'Signing in…':'Đang đăng nhập…');
    (kind === 'reg' ? ACCT.register(id, pw, myMascot) : ACCT.login(id, pw)).then(() => { $('acctMsg').textContent = ''; $('ppw').value = ''; $('ppw2').value = ''; toast(kind === 'reg' ? (__EN?'Account created!':'Tạo tài khoản thành công!') : (__EN?'Signed in':'Đăng nhập thành công')); goPage('home'); }).catch((e) => { $('acctMsg').textContent = ACCT.viErr(e); });
  }
  $('btnLogin').addEventListener('click', () => acctDo('login'));
  $('btnReg').addEventListener('click', () => acctDo('reg'));
  $('btnOut').addEventListener('click', () => { ACCT.logout(); });
  $('btnTop').addEventListener('click', () => { const b = $('topBox'); if (!b.hidden) { b.hidden = true; return; } b.hidden = false; b.textContent = (__EN?'Loading…':'Đang tải…'); ACCT.top(20).then((L) => { b.innerHTML = (__EN?'<b>Leaderboard</b><br>':'<b>Bảng xếp hạng</b><br>') + L.map((p, i) => { const r = RANK.info(p.pts || 0); return `${i + 1}. ${esc(p.name)} — <span style="color:${r.col}">${r.name}</span>`; }).join('<br>'); }).catch((e) => { b.textContent = ACCT.viErr(e); }); });

  // ---------- XẾP HẠNG: 7 bậc × 10 mốc ----------
  // ===== VƯỢT ẢI: 15 ải × 4 độ khó (nhân máu/sát thương giặc) =====
  const CAMP = [
    [(__EN?'Yellow Turban Uprising':'Khăn Vàng Khởi Loạn'), [(__EN?'Upper Hamlet':'Làng Thượng Thôn'), (__EN?'Luo River Ferry':'Bến Đò Lạc Thuỷ'), (__EN?'Yellow Turban Bamboo Forest':'Rừng Trúc Hoàng Cân'), (__EN?'Yellow Turban Fort':'Đồn Khăn Vàng'), (__EN?'Yellow Turban Warlord':'Hoàng Cân Đại Soái')]],
    [(__EN?'Bianjing Rebellion':'Biện Kinh Phản Loạn'), [(__EN?'Tiger Gate Pass':'Cửa Ải Hổ Lao'), (__EN?'Bianjing Market Street':'Phố Chợ Biện Kinh'), (__EN?'Fall of the North City':'Thành Bắc Thất Thủ'), (__EN?'Rebel Camp':'Doanh Trại Phiến Quân'), (__EN?'Bianjing Rebel General':'Phiến Tướng Biện Kinh')]],
    [(__EN?'Mongol Invasion':'Mông Nguyên Xâm Lăng'), [(__EN?'Frontier Steppe':'Thảo Nguyên Biên Giới'), (__EN?'Iron Cavalry Onslaught':'Thiết Kỵ Tràn Bờ'), (__EN?'Burning Relay Station':'Lửa Đốt Trạm Dịch'), (__EN?'Siege of Luoyang':'Vây Thành Lạc Dương'), (__EN?'Great Khan of the Mongols':'Mông Nguyên Đại Hãn')]]];
  const DIFFS = [[(__EN?'Normal':'Thường'), 1, 1, '#a5d6a7'], [(__EN?'Hard':'Khó'), 1.5, 1.25, '#ffd54f'], [(__EN?'Very Hard':'Cực khó'), 2.3, 1.6, '#ff8a65'], [(__EN?'Hell':'Địa ngục'), 3.5, 2.1, '#ff1744']];
  let camp = null, campSel = { L: 1, d: 0 }, CS = {};
  try { CS = JSON.parse(localStorage.getItem('ttld_camp') || '{}'); } catch (e) {}
  // ===== NGỌC + MỞ PHÁI + QUẢNG CÁO CÓ THƯỞNG =====
  const FREE_SECTS = ['thieulam', 'vodang', 'ngamy', 'caibang', 'duongmon', 'conlon'], SECT_PRICE = 300;
  let JADE = 0, UNL = {}, hadUnl = false;
  try { JADE = +localStorage.getItem('ttld_jade') || 0; const u = localStorage.getItem('ttld_unl'); hadUnl = u !== null; UNL = JSON.parse(u || '{}'); } catch (e) {}
  if (!hadUnl && !FREE_SECTS.includes(mySect)) UNL[mySect] = 1; // người chơi cũ giữ phái đang dùng
  const sectOpen = (k) => FREE_SECTS.includes(k) || !!UNL[k];
  const saveEco = () => { try { localStorage.setItem('ttld_jade', JADE); localStorage.setItem('ttld_unl', JSON.stringify(UNL)); } catch (e) {} };
  saveEco();
  if (!sectOpen(mySect)) mySect = 'thieulam';
  function updJade() { document.querySelectorAll('.jadeN').forEach((e) => { e.textContent = JADE; }); }
  function addJade(n) { JADE += n; saveEco(); updJade(); }
  const adOK = () => !(PLAT.cg && (PLAT.adblock || PLAT.noAds));
  const AD = (PLAT.cg || PLAT.y8) ? '🎬' : '🎁';
  const adTxt = (cg, free) => AD + ' ' + ((PLAT.cg || PLAT.y8) ? cg : free);
  const CD = {}, cdLeft = (k) => Math.max(0, Math.ceil(((CD[k] || 0) - Date.now()) / 1000));
  const noAdNote = () => (__EN?'<small class="noad">Ad blocker is on — use Jade to unlock</small>':'<small class="noad">Trình chặn quảng cáo đang bật — dùng Ngọc để mở</small>');
  function rewarded(key, cdSec, cb) {
    if (cdLeft(key)) return; Sfx.init();
    PLAT.ad('rewarded').then((ok) => { if (ok) { CD[key] = Date.now() + cdSec * 1000; Sfx.play('jackpot', 6); cb(); } else { toast(PLAT.lastErr === 'adblock' ? (__EN?'Ad blocker is on':'Trình chặn quảng cáo đang bật') : (__EN?'No ad available right now — try again later':'Chưa có quảng cáo lúc này — thử lại sau nhé'), true); if (!$('start').hidden) { renderSects(); renderCamp(); } } });
  }
  function unlockSect(k) { UNL[k] = 1; saveEco(); mySect = k; try { localStorage.setItem('ttld_sect', k); } catch (e) {} toast((__EN?'Unlocked ':'Đã mở phái ') + S.SECTS[k].name + '!'); Sfx.play('jackpot', 8); renderSects(); updPick(); }
  let pickS = mySect;
  document.addEventListener('click', (e) => {
    const b = e.target.closest('[data-unl]'); if (!b) return; const k = pickS;
    if (b.dataset.unl === 'ad') rewarded('sect', 60, () => unlockSect(k));
    else if (JADE >= SECT_PRICE) { JADE -= SECT_PRICE; saveEco(); updJade(); unlockSect(k); }
  });
  setInterval(() => { if ($('start').hidden) return; const pg = document.querySelector('#start .pg:not([hidden])'); if (!pg) return; if (pg.dataset.pg === 'pick' && !sectOpen(pickS) && cdLeft('sect')) renderSects(); if (pg.dataset.pg === 'camp' && (cdLeft('wc') || cdLeft('cu'))) renderCamp(); }, 1000);
  let warChest = 0;
  const campKey = (L, d) => L + '_' + d, campStars = (L, d) => CS[campKey(L, d)] || 0;
  const campOpen = (L, d) => (L === 1 || campStars(L - 1, 0) > 0 || !!CS['u' + L]) && (d === 0 || campStars(L, d - 1) > 0);
  const campName = (L) => CAMP[Math.floor((L - 1) / 5)][1][(L - 1) % 5];
  function campCfg(L, d) { return { pve: true, maxWave: Math.min(20, 7 + L), hpM: DIFFS[d][1] * (0.68 + 0.02 * L), dmM: DIFFS[d][2] }; }
  function renderCamp() {
    const box = $('campList'); if (!box) return; let h = '';
    CAMP.forEach((ch, ci) => { h += (__EN?`<div class="chap">Chapter ${ci + 1} · ${ch[0]}</div><div class="lvls">`:`<div class="chap">Chương ${ci + 1} · ${ch[0]}</div><div class="lvls">`);
      ch[1].forEach((nm, li) => { const L = ci * 5 + li + 1, op = campOpen(L, 0), fr = !op && campOpen(L - 1, 0), st = Math.max(...DIFFS.map((_, d) => campStars(L, d)));
        h += `<button class="lv${op ? '' : ' lock'}${fr ? ' fr' : ''}${campSel.L === L ? ' sel' : ''}" data-l="${L}" ${op || fr ? '' : 'disabled'}><b>${op ? L : '🔒'}</b><span>${nm}</span><i>${'★'.repeat(st)}${'☆'.repeat(3 - st)}</i></button>`; });
      h += '</div>'; });
    box.innerHTML = h;
    $('campDiff').innerHTML = DIFFS.map((d, i) => { const op = campOpen(campSel.L, i); return (__EN?`<button class="${campSel.d === i ? 'on' : ''}" data-d="${i}" ${op ? '' : 'disabled'} style="--c:${d[3]}">${op ? '' : '🔒 '}${d[0]}<small>×${d[1]} HP</small></button>`:`<button class="${campSel.d === i ? 'on' : ''}" data-d="${i}" ${op ? '' : 'disabled'} style="--c:${d[3]}">${op ? '' : '🔒 '}${d[0]}<small>×${d[1]} máu</small></button>`); }).join('');
    const c = campCfg(campSel.L, campSel.d);
    const lockL = !campOpen(campSel.L, 0);
    $('campInfo').innerHTML = (__EN?`<b>Stage ${campSel.L}: ${campName(campSel.L)}</b> · ${c.maxWave} waves · difficulty <b style="color:${DIFFS[campSel.d][3]}">${DIFFS[campSel.d][0]}</b> · best stars: ${'★'.repeat(campStars(campSel.L, campSel.d)) || (__EN?'none yet':'chưa có')}`:`<b>Ải ${campSel.L}: ${campName(campSel.L)}</b> · ${c.maxWave} đợt giặc · độ khó <b style="color:${DIFFS[campSel.d][3]}">${DIFFS[campSel.d][0]}</b> · sao tốt nhất: ${'★'.repeat(campStars(campSel.L, campSel.d)) || (__EN?'none yet':'chưa có')}`)
      + (lockL ? (__EN?`<div class="unl"><b>🔒 Clear Stage ${campSel.L - 1} to unlock</b><div class="ur">${adOK() ? (cdLeft('cu') ? `<button class="sbtn" disabled>${AD} ${cdLeft('cu')}s</button>` : `<button class="sbtn gold" data-cu="1">${adTxt((__EN?'Watch ad to unlock now':'Xem quảng cáo để mở ngay'), (__EN?'Unlock now':'Mở ngay'))}</button>`) : noAdNote()}</div></div>`:`<div class="unl"><b>🔒 Phá Ải ${campSel.L - 1} để mở</b><div class="ur">${adOK() ? (cdLeft('cu') ? `<button class="sbtn" disabled>${AD} ${cdLeft('cu')}s</button>` : `<button class="sbtn gold" data-cu="1">${adTxt((__EN?'Watch ad to unlock now':'Xem quảng cáo để mở ngay'), (__EN?'Unlock now':'Mở ngay'))}</button>`) : noAdNote()}</div></div>`)
        : `<div class="wc">${warChest ? (__EN?'✓ War chest: +':'✓ Rương chiến: +') + warChest + (__EN?' starting gold for your next stage':' vàng khởi đầu cho ải kế tiếp') : adOK() ? (cdLeft('wc') ? (__EN?`<span class="cdn">${AD} War chest ready in ${cdLeft('wc')}s</span>`:`<span class="cdn">${AD} Rương chiến sẵn sàng sau ${cdLeft('wc')}s</span>`) : `<button class="sbtn gold" data-wc="1">${adTxt((__EN?'War chest: +150 starting gold':'Rương chiến: +150 vàng khởi đầu'), (__EN?'War chest: +150 starting gold':'Rương chiến: +150 vàng khởi đầu'))}</button>`) : ''}</div>`);
    $('btnCampGo').disabled = lockL;
  }
  document.addEventListener('click', (e) => {
    const l = e.target.closest('#campList [data-l]'); if (l) { campSel.L = +l.dataset.l; if (!campOpen(campSel.L, campSel.d)) campSel.d = 0; Sfx.play('click'); renderCamp(); return; }
    const d = e.target.closest('#campDiff [data-d]'); if (d) { campSel.d = +d.dataset.d; Sfx.play('click'); renderCamp(); }
    if (e.target.closest('[data-cu]')) { const L = campSel.L; rewarded('cu', 120, () => { CS['u' + L] = 1; try { localStorage.setItem('ttld_camp', JSON.stringify(CS)); } catch (x) {} toast((__EN?'Unlocked Stage ':'Đã mở Ải ') + L + '!'); renderCamp(); }); }
    if (e.target.closest('[data-wc]')) rewarded('wc', 180, () => { warChest = 150; renderCamp(); });
  });
  function startCamp(L, d) { camp = { L, d }; Sfx.init(); Sfx.play('gong', true); $('end').hidden = true; $('start').hidden = true; document.body.classList.remove('menu'); V.cam.zoom = 1; nameOk(); newGame(null); }
  $('btnCampGo') && $('btnCampGo').addEventListener('click', () => startCamp(campSel.L, campSel.d));
  const RANK = (() => {
    const TIERS = [[(__EN?'Iron':'Sắt'), '#8d8d8d'], [(__EN?'Bronze':'Đồng'), '#c08457'], [(__EN?'Copper':'Nhôm'), '#b0bec5'], [(__EN?'Silver':'Bạc'), '#dfe6ec'], [(__EN?'Gold':'Vàng'), '#ffd54f'], [(__EN?'Platinum':'Bạch Kim'), '#7fe0d8'], [(__EN?'Emerald':'Lục Bảo'), '#2ee59d'], [(__EN?'Diamond':'Kim Cương'), '#82b1ff'], [(__EN?'Master':'Cao Thủ'), '#e040fb'], [(__EN?'Grandmaster':'Đại Cao Thủ'), '#ff6e40'], [(__EN?'Challenger':'Thách Đấu'), '#ff1744'], [(__EN?'Supreme Sovereign':'Cửu Ngũ Chí Tôn'), '#ffe57f']];
    const HERO = [(__EN?'Recruit':'Tân Binh'), (__EN?'Militia':'Hương Dũng'), (__EN?'Wanderer':'Hiệp Khách'), (__EN?'Young Hero':'Thiếu Hiệp'), (__EN?'Great Hero':'Đại Hiệp'), (__EN?'Famed Hero':'Danh Hiệp'), (__EN?'Elder':'Trưởng Lão'), (__EN?'Sect Master':'Chưởng Môn'), (__EN?'Grand Master':'Tông Sư'), (__EN?'Great Grand Master':'Đại Tông Sư'), (__EN?'Martial Alliance Leader':'Võ Lâm Minh Chủ'), (__EN?'Number One Under Heaven':'Thiên Hạ Đệ Nhất')];
    let pts = 0; try { pts = +localStorage.getItem('ttld_rank') || 0; } catch (e) {}
    const per = 100;   // 100 điểm mỗi mốc, 10 mốc mỗi bậc
    const info = (p) => { const t = Math.min(TIERS.length - 1, Math.floor(p / (per * 10))), m = Math.min(10, Math.floor((p - t * per * 10) / per) + 1); return { t, m, name: TIERS[t][0] + ' ' + m, col: TIERS[t][1], hero: HERO[t], tier: TIERS[t][0] }; };
    return {
      get pts() { return pts; }, info, botPts: 0,
      title: (p) => info(p).name,
      pickBot() { this.botPts = Math.max(0, pts + Math.round((Math.random() - 0.4) * 260)); const t = info(this.botPts).t; return t <= 1 ? 'easy' : t <= 4 ? 'normal' : 'hard'; },
      add(d) { pts = Math.max(0, pts + d); try { localStorage.setItem('ttld_rank', pts); } catch (e) {} },
      set(p) { pts = p; try { localStorage.setItem('ttld_rank', pts); } catch (e) {} }
    };
  })();
  function rankResult(w) {
    if (NET && NET.mode === 'coop') return;
    const before = RANK.info(RANK.pts), d = w === 0 ? 35 + Math.round(Math.max(0, RANK.botPts - RANK.pts) / 20) : w === 1 ? -22 : 0;
    RANK.add(d); const after = RANK.info(RANK.pts); if (window.ACCT && ACCT.user) ACCT.saveResult(RANK.pts, w === 0 ? 1 : w === 1 ? 0 : -1).catch(() => {});
    const up = after.t > before.t ? (__EN?' · Promoted: ':' · Thăng bậc: ') + after.hero + '!' : '';
    const pr0 = (RANK.pts - d) % 100, pr1 = RANK.pts % 100;
    $('endStats').insertAdjacentHTML('afterend', (__EN?`<div class="tag rk">Rank: <b style="color:${after.col}">${after.name}</b> (${d >= 0 ? '+' : ''}${d} pts)${up}<div class="rkbar"><i style="width:${pr0}%;background:${after.col}"></i></div><small>${pr1}/100 pts to next division</small></div>`:`<div class="tag rk">Rank: <b style="color:${after.col}">${after.name}</b> (${d >= 0 ? '+' : ''}${d} điểm)${up}<div class="rkbar"><i style="width:${pr0}%;background:${after.col}"></i></div><small>${pr1}/100 điểm tới mốc kế tiếp</small></div>`));
    setTimeout(() => { const i = document.querySelector('#end .rkbar i'); if (i) i.style.width = (after.t > before.t || after.m !== before.m ? 100 : pr1) + '%'; }, 400);
    showRank(); return d;
  }
  function showRank() { const r = RANK.info(RANK.pts); const h = (__EN?`Rank: <b style="color:${r.col}">${r.name}</b> · Title: <b>${r.hero}</b>`:`Rank: <b style="color:${r.col}">${r.name}</b> · Danh hiệu: <b>${r.hero}</b>`); ['rankBox', 'rankBox2', 'rankBox3'].forEach((id) => { const el = $(id); if (el) el.innerHTML = h; }); }

  // ---------- CỐT TRUYỆN MỞ ĐẦU ----------
  const STORY = [
    ['p0', (__EN?'2 a.m. in an empty 24-hour internet café. Only the hum of fans and the blue glow of gaming PCs remain.':'Hà Nội, 2 giờ sáng. Quán net 24H vắng tanh, chỉ còn tiếng quạt máy và ánh đèn xanh của dàn máy chơi game.')],
    ['p1', (__EN?'A bright red banner on the wall reads: "LUOYANG DEFENSE — whoever holds the castle changes their fate". You sit down and press Play…':'Trên tường dán tấm băng rôn đỏ rực: "THỦ THÀNH LẠC DƯƠNG — Ai giữ được thành sẽ đổi được vận mệnh". Bạn ngồi xuống, bấm Vào trận…')],
    ['p2', (__EN?'The screen flashes. A swirling purple sigil pulls you in. Your ears ring and everything spins…':'Màn hình loé sáng. Một vòng trận pháp tím xoáy kéo bạn vào trong. Tai ù đi, mọi thứ quay cuồng…')],
    ['p3', (__EN?'You wake up on an ancient castle wall. Smoke rises in the distance — Yellow Turbans, Bianjing rebels and Mongol cavalry are marching in. The soldiers turn to you: "Master, your orders!"':'Bạn tỉnh dậy trên tường thành cổ. Khói lửa phía xa — quân Khăn Vàng, phiến quân Biện Kinh và kỵ binh Mông Nguyên đang kéo tới. Các binh sĩ nhìn bạn: "Chưởng môn, xin hạ lệnh!"')]
  ];
  let stI = 0, stDone = null, stTyping = null;
  function storyShow() { const [cls, txt] = STORY[stI]; $('stPic').className = cls; const el = $('stTxt'); el.textContent = ''; let k = 0; clearInterval(stTyping); stTyping = setInterval(() => { el.textContent = txt.slice(0, ++k); if (k >= txt.length) clearInterval(stTyping); }, 22); $('stNext').textContent = stI === STORY.length - 1 ? (__EN?'Hold the castle!':'Giữ thành!') : (__EN?'Next':'Tiếp'); }
  function playStory(cb) { cb(); } // bỏ đoạn mở đầu vào quán net theo yêu cầu
  function storyEnd() { clearInterval(stTyping); $('story').hidden = true; try { localStorage.setItem('ttld_story', '1'); } catch (e) {} const f = stDone; stDone = null; if (f) f(); }
  $('stNext').addEventListener('click', () => { Sfx.init(); Sfx.play('click'); if (++stI >= STORY.length) storyEnd(); else storyShow(); });
  $('stSkip').addEventListener('click', storyEnd);

  // ---------- ONLINE ----------
  let pend = null;
  function nameOk() { let nm = (PNAME || ($('pname').value || '')).trim().replace(/[<>]/g, '').slice(0, 16); if (!nm) { nm = (window.__EN ? 'Hero' : 'hiepkhach') + (1000 + Math.floor(Math.random() * 9000)); } PNAME = nm; try { localStorage.setItem('ttld_name', nm); } catch (e) {} return true; }
  function onlUI(busy, msg, code) { $('waitBox').hidden = !busy && !msg; $('onlStatus').textContent = msg || ''; $('btnCancel').hidden = !busy; document.querySelector('#waitBox .spin').style.display = busy ? '' : 'none';
    if (code !== undefined) { $('roomShow').hidden = !code; $('roomShow').textContent = code || ''; $('btnCopy').hidden = !code; } else if (!busy) { $('roomShow').hidden = true; $('btnCopy').hidden = true; }
    ['btnCoop', 'btnVs', 'btnRoom', 'btnPlay'].forEach((id) => { $(id).disabled = busy; }); if (busy || msg) $('waitBox').scrollIntoView({ block: 'nearest', behavior: 'smooth' }); }
  $('btnCopy').addEventListener('click', () => { const c = $('roomShow').textContent; const il = PLAT.cg && PLAT.invite(c); if (il) { if (navigator.clipboard) navigator.clipboard.writeText(il).then(() => toast((__EN?'Invite link copied':'Đã sao chép link mời'))); return; } const t = (__EN?'Play Luoyang Defense with me! Online › Join room, enter code ':'Vào chơi Thủ Thành Lạc Dương với mình: chungkhoanhuynguyen.com/thuthanhlacduong — Chơi online › Vào phòng, nhập mã ') + c; if (navigator.share) navigator.share({ text: t }).catch(() => {}); else if (navigator.clipboard) navigator.clipboard.writeText(t).then(() => toast((__EN?'Invite copied with code ':'Đã sao chép lời mời kèm mã ') + c)); });
  function startNet(N, st) {
    pend = null; onlUI(false, '');
    const go = (st2) => {
      NET = N; ME = N.role === 'host' ? 0 : 1; OP = 1 - ME;
      G = S.create({ seed: st2.seed, mascots: st2.mascots, sects: st2.sects }); buildCards(); G.maxHp = [G.players[0].hp, G.players[1].hp];
      const names = st2.names; V.setCastleNames([(__EN?'Castle ':'Thành ') + names[0], (__EN?'Castle ':'Thành ') + names[1]]);
      V.initMascots(G.mascots); V.setTitles([[ (__EN?'Wanderer':'Hiệp Khách'), '#9fd3ff', 2], [(__EN?'Wanderer':'Hiệp Khách'), '#9fd3ff', 2]]); view.lane = ME; V.cam.orbit = false; V.cam.zoom = 1; V.setView(ME, true); $('tView').innerHTML = (__EN?'View<br>yours':'Xem<br>bạn');
      $('avaMe').style.backgroundImage = `url(${ICON['f_' + G.mascots[ME]]})`; $('avaOp').style.backgroundImage = `url(${ICON['f_' + G.mascots[OP]]})`;
      $('nmMe').innerHTML = esc(names[ME]) + ' <small>' + (N.mode === 'coop' ? (__EN?'Teammate':'Đồng đội') : 'Online') + '</small>';
      $('nmOp').innerHTML = esc(names[OP]) + ' <small>' + (N.mode === 'coop' ? (__EN?'Teammate · online':'Đồng đội · online') : (__EN?'Opponent · online':'Đối thủ · online')) + '</small>';
      $('btnSend').hidden = N.mode === 'coop';
      $('start').hidden = true; document.body.classList.remove('menu'); $('chat').innerHTML = '';
      streak = 0; selCard = null; selUnitId = null; hidePanels(); running = true; acc = 0; flushEvents(); PLAT.play();
      Sfx.init(); Sfx.play('gong', true);
      announce(N.mode === 'coop' ? (__EN?'Co-op Defense':'Cùng Thủ Thành') : (__EN?'Online Duel':'Đấu Online'), names[0] + ' · ' + names[1]);
      N.onmsg = (m) => { if (m.t === 'chat') chatMsg(names[OP], m.s); };
      N.onclose = () => { toast((N.mode === 'coop' ? (__EN?'Teammate':'Đồng đội') : (__EN?'Opponent':'Đối thủ')) + (__EN?' disconnected — AI takes over':' mất kết nối — máy chơi thay'), true); if (N.role === 'guest') { NET = null; } };
    };
    if (N.role === 'guest') { go(st); return; }
    N.onmsg = (m) => { if (m.t !== 'hello') return; const h = m.h || {}; const st2 = { t: 'start', mode: N.mode, seed: (Math.random() * 1e9) | 0, mascots: [myMascot, R.MASCOTS[h.mascot] ? h.mascot : 'bachy'], sects: [mySect, S.SECTS[h.sect] ? h.sect : rndSect()], names: [PNAME, String(h.name || (__EN?'Wanderer':'Hiệp khách')).slice(0, 16)] }; N.send(st2); go(st2); };
  }
  function esc(x) { return String(x).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c])); }
  function fallbackBot(mode) { onlUI(false, ''); pend = null; toast((__EN?'No players found — an AI joins instead':'Chưa có người chơi — máy vào thay')); $('start').hidden = true; document.body.classList.remove('menu'); V.cam.zoom = 1; newGame(); if (mode === 'coop') $('btnSend').hidden = true; }
  function quickMatch(mode) {
    if (!nameOk()) return; Sfx.init(); Sfx.play('click');
    if (!NETM.ok()) { onlUI(false, (__EN?'Couldn\'t load online mode in this browser':'Trình duyệt chưa tải được phần online')); return; }
    NETM.me = { name: PNAME, mascot: myMascot, sect: mySect }; onlUI(true, (__EN?'Finding a match…':'Đang tìm trận…'));
    pend = NETM.quick(mode, (m) => onlUI(true, m), (N, st) => startNet(N, st), (why) => { if (why === 'cancel') { onlUI(false, (__EN?'Cancelled':'Đã huỷ')); return; } fallbackBot(mode); });
  }
  $('btnCoop').addEventListener('click', () => quickMatch('coop'));
  $('btnVs').addEventListener('click', () => quickMatch('vs'));
  $('btnRoom').addEventListener('click', () => { if (!nameOk()) return; NETM.me = { name: PNAME, mascot: myMascot, sect: mySect }; const code = String(1000 + Math.floor(Math.random() * 9000)); onlUI(true, (__EN?'Creating room…':'Đang tạo phòng…'), code); pend = NETM.host(code, 'coop', (m) => onlUI(true, /Mã phòng|Room code/.test(m) ? (__EN?'Room open! Send this code to your friend and wait:':'Phòng đã mở! Gửi mã này cho bạn và chờ bạn vào:') : m, code), (N) => startNet(N), (why) => onlUI(false, why)); });
  $('btnJoin').addEventListener('click', () => { if (!nameOk()) return; if (pend) { try { pend.cancel(); } catch (x) {} pend = null; } const code = ($('roomCode').value || '').trim(); if (!/^\d{4}$/.test(code)) { onlUI(false, (__EN?'Enter the 4-digit room code':'Nhập mã phòng 4 số')); return; } NETM.me = { name: PNAME, mascot: myMascot, sect: mySect }; onlUI(true, (__EN?'Joining room…':'Đang vào phòng…')); pend = NETM.join(code, (m) => onlUI(true, m), (N, st) => startNet(N, st), (why) => onlUI(false, why)); });
  $('btnCancel').addEventListener('click', () => { if (pend) pend.cancel(); pend = null; onlUI(false, (__EN?'Cancelled':'Đã huỷ')); });
  // Rank công bằng: ra ngoài/tắt máy thì trận vẫn chạy — quay lại sẽ tua mô phỏng bù đúng thời gian đã trôi
  let catchN = 0, catchOver = null;
  function catchUp(sec) {
    if (!G || !running || NET || G.over || !(sec > 0.5)) return;
    catchN += Math.min(Math.floor(Math.min(sec, 1800) / S.DT), 36000);
    if (catchN > 40) toast((__EN?'The match kept running while you were away (':'Trận vẫn tiếp diễn khi bạn rời đi (') + Math.round(catchN * S.DT) + (__EN?' seconds) — syncing…':' giây) — đang đồng bộ…'));
  }
  let hiddenAt = 0;
  document.addEventListener('visibilitychange', () => { last = performance.now(); if (document.hidden) hiddenAt = Date.now(); else if (hiddenAt) { const sec = (Date.now() - hiddenAt) / 1000; hiddenAt = 0; catchUp(sec); } });

  // ===== HƯỚNG DẪN NGƯỜI MỚI: chọn nhân vật → chọn phái → Ải 1 có chỉ dẫn từng bước → phá Ải 3 mới mở Rank =====
  let TUT = 0, tutStep = 0, tutPlaced = 0, tutTO = 0; try { TUT = localStorage.getItem('ttld_tut') ? 0 : 1; } catch (e) {}
  const tutHi = (sel) => { document.querySelectorAll('.tutHi').forEach((x) => x.classList.remove('tutHi')); if (sel) document.querySelectorAll(sel).forEach((x) => x.classList.add('tutHi')); };
  function tutShow(txt, where, hi) { const t = $('tut'); if (!t) return; botH(); tutHi(hi || null); if (!txt) { t.hidden = true; return; } t.hidden = false; t.className = 'tut ' + where; t.innerHTML = txt + (tutStep ? `<i class="tstep">${Math.min(tutStep, 9)}/9</i>` : ''); }
  const tutHold = () => TUT && G && G.pve && camp && camp.L === 1 && [1, 2, 3, 4, 6, 7].includes(tutStep) && !G.players[ME].ready;
  function tutStart() {
    clearTimeout(tutTO); tutHi(null);
    if (!G || !G.pve || !camp) { tutShow(''); return; }
    if (TUT && camp.L === 1) { tutStep = 1; tutPlaced = 0; tutShow((__EN?'👇 These are your sect\'s <b>hero cards</b>. The gold number is the price. <b>Tap a card</b> to pick a hero.':'👇 Đây là <b>thẻ tướng</b> của phái bạn. Số vàng trên thẻ là giá. <b>Chạm một thẻ</b> để chọn tướng.'), 'cards', '#cards'); return; }
    tutStep = 0; tutShow('');
    if (!campStars(camp.L, 0)) {
      const tip = { 2: (__EN?'Tip: field many <b>different heroes</b> of your sect for Synergy: +10/20/30% HP and damage':'Mẹo: đặt nhiều <b>loại tướng khác nhau</b> của phái để có Đồng môn +10/20/30% máu và sát thương'), 3: (__EN?'Clear <b>Stage 3</b> to unlock <b>Ranked</b>! Pricier heroes carry the sect\'s strongest ultimates':'Phá <b>Ải 3</b> để mở <b>Đấu Rank</b>! Tướng giá cao giữ tuyệt kỹ mạnh nhất phái'), 4: (__EN?'Tip: bank gold past the thresholds to earn <b>interest</b> each wave — but don\'t let the castle fall!':'Mẹo: giữ vàng vượt mốc để được <b>lãi</b> mỗi đợt — nhưng đừng để thành vỡ!') }[camp.L];
      if (tip) { tutShow(tip, 'field'); tutTO = setTimeout(() => tutShow(''), 9000); }
    }
  }
  function tutEv(ev) {
    if (!TUT || !tutStep || !G || !G.pve) return;
    if (ev === 'card' && tutStep === 1) { tutStep = 2; tutShow((__EN?'Now <b>tap a glowing tile</b> to preview the spot, then press <b>✓ Place</b> (or tap the same tile again) to place the hero.':'Giờ <b>chạm một ô sáng</b> trên sân để xem trước chỗ đặt, rồi bấm <b>✓ Đặt</b> (hoặc chạm lại ô đó) để đặt tướng.'), 'field'); }
    else if (ev === 'place' && tutStep <= 3) { tutPlaced++; if (tutPlaced < 3) { tutStep = 3; tutShow((__EN?`Great! Place <b>${3 - tutPlaced} more hero(es)</b>. Your gold is shown just above the hero cards.`:`Tốt lắm! Đặt thêm <b>${3 - tutPlaced} tướng</b> nữa. Vàng của bạn hiện ở giữa phía trên thẻ tướng.`), 'cards', '#cards'); } else { tutStep = 4; tutShow((__EN?'Army ready! Press <b>Ready</b> to bring the enemies 👇 (the wave also starts when build time runs out)':'Đủ quân rồi! Bấm <b>Sẵn sàng</b> để giặc kéo tới 👇 (hết giờ xây cũng tự bắt đầu)'), 'ready', '#btnReady'); } }
    else if (ev === 'fight' && tutStep <= 5) { tutStep = 5; tutShow((__EN?'Enemies pour out of the <b>portal</b> and march on your gate. Heroes <b>fight on their own</b> and <b>cast skills</b> when their chi is full.':'Giặc ra từ <b>cổng dịch chuyển</b> và đánh vào cửa thành. Tướng <b>tự đánh</b>, đầy nội lực sẽ <b>tự ra chiêu</b>.'), 'field'); }
    else if (ev === 'build' && tutStep === 5) { tutStep = 6; tutShow((__EN?'Wave 1 done! Now <b>tap one of your heroes</b> on the field to open its panel.':'Hết đợt 1! Giờ <b>chạm vào một tướng</b> của bạn trên sân để mở bảng tướng.'), 'field'); }
    else if (ev === 'unit' && tutStep === 6) { tutStep = 7; tutShow((__EN?'Press <b>Upgrade</b>: an upgraded hero is far stronger than extra cheap heroes (up to level 5).':'Bấm <b>Lên cấp</b>: tướng nâng cấp mạnh hơn rất nhiều so với mua thêm tướng rẻ (tối đa 5 cấp).'), 'field', '[data-up]'); }
    else if (ev === 'upgrade' && tutStep === 7) { tutStep = 8; tutShow((__EN?'Awesome! Field <b>4/6/8 different heroes</b> for <b>Synergy</b> +10/20/30%. Bank gold past thresholds to earn <b>interest</b> each wave (see the line above the cards).':'Tuyệt! Đặt <b>4/6/8 loại tướng khác nhau</b> để có <b>Đồng môn</b> +10/20/30%. Giữ vàng vượt mốc để có <b>lãi</b> mỗi đợt (xem dòng chữ phía trên thẻ).'), 'field');
      tutTO = setTimeout(() => { tutStep = 9; tutShow((__EN?'Enemies that slip through damage your <b>castle</b>. Survive every wave to <b>clear the stage</b>. Good luck!':'Giặc lọt qua sẽ trừ <b>máu thành</b>. Giữ thành qua hết các đợt để <b>phá ải</b>. Chúc may mắn!'), 'field'); tutTO = setTimeout(() => tutEnd(true), 7000); }, 9000); }
  }
  function tutEnd(done) { clearTimeout(tutTO); if (done) { TUT = 0; try { localStorage.setItem('ttld_tut', '1'); } catch (e) {} } tutStep = 0; tutHi(null); const t = $('tut'); if (t) t.hidden = true; }
  // Đấu Rank chỉ mở sau khi phá Ải 3 (người chơi cũ đã có điểm rank thì giữ nguyên)
  try { if (localStorage.getItem('ttld_rank') !== null && !TUT) localStorage.setItem('ttld_rkopen', '1'); } catch (e) {}
  const rankOpen = () => { try { return !!localStorage.getItem('ttld_rkopen') || campStars(3, 0) > 0; } catch (e) { return true; } };
  function updRankBtn() { const b = $('btnPlay'); if (!b) return; const op = rankOpen(); b.classList.toggle('lk', !op); b.textContent = op ? (__EN?'⚔ Ranked Match':'⚔ Đấu Rank') : (__EN?'🔒 Ranked — clear Stage 3 to unlock':'🔒 Đấu Rank — phá Ải 3 để mở'); }
  function onboard() { // người mới: vào thẳng ải 1 có hướng dẫn (CrazyGames yêu cầu vào gameplay ngay)
    showStart(); campSel = { L: 1, d: 0 }; startCamp(1, 0); return;
    goPage('pick'); pickS = mySect; renderSects(); document.querySelector('[data-pg=pick]').classList.add('onb');
    $('pickGuide').hidden = false; $('btnOnbGo').hidden = false;
  }
  $('btnOnbGo').addEventListener('click', () => { Sfx.init(); Sfx.play('click'); document.querySelector('[data-pg=pick]').classList.remove('onb'); $('pickGuide').hidden = true; $('btnOnbGo').hidden = true; campSel = { L: 1, d: 0 }; startCamp(1, 0); });
  if (PLAT.cg) { const ac = $('acctCard'); if (ac) ac.hidden = true; if (PLAT.user && PLAT.user.username) PNAME = String(PLAT.user.username).slice(0, 16); }
  function chatApply() { const off = PLAT.chatOff; $('tChat').hidden = off; $('chat').style.display = off ? 'none' : ''; }
  PLAT.onSettings = chatApply; chatApply();
  { const lb = $('langBtn'); if (lb) { lb.textContent = window.__EN ? '🌐 English · Ti\u1EBFng Vi\u1EC7t' : '🌐 Ti\u1EBFng Vi\u1EC7t · English'; lb.addEventListener('click', () => { try { localStorage.setItem('ttld_lang', window.__EN ? 'vi' : 'en'); } catch (e) {} location.reload(); }); } }
  { const sb = $('btnSnd'); if (sb) { const u = () => { sb.textContent = Sfx.isOn() ? '🔊' : '🔇'; $('tSound').classList.toggle('off', !Sfx.isOn()); }; u(); sb.addEventListener('click', () => { Sfx.init(); Sfx.toggle(); u(); }); $('tSound').addEventListener('click', u); } }
  updJade();
  $('mrow').innerHTML = (__EN?'<div class="tag">Loading characters…</div>':'<div class="tag">Đang tải nhân vật…</div>');
  const setLoad = (f, txt) => { const b = $('lbarI'); if (b) b.style.width = Math.round(5 + f * 90) + '%'; const t = $('ltxt'); if (t) t.textContent = (txt || (__EN?'Loading characters':'Đang tải nhân vật')) + '… ' + Math.round(5 + f * 90) + '%'; };
  const TIPS = [(__EN?'Tip: upgrading strong heroes beats spamming cheap ones':'Mẹo: nâng cấp tướng mạnh quan trọng hơn rải nhiều lính rẻ'), (__EN?'Tip: save gold past the thresholds to earn interest':'Mẹo: để dành vàng qua mốc tích luỹ sẽ được cộng lãi'), (__EN?'Tip: every sect\'s top hero carries its signature ultimate':'Mẹo: mỗi phái có tuyệt kỹ trấn phái ở tướng 70 vàng'), (__EN?'Tip: send troops at your opponent to raise your income':'Mẹo: phái quân gửi giặc sang đối thủ để tăng thu nhập'), (__EN?'Tip: on weaker devices pick "Ultra smooth" graphics':'Mẹo: máy yếu chọn Đồ hoạ "Siêu mượt"')];
  $('ltip').textContent = TIPS[Math.floor(Math.random() * TIPS.length)]; setLoad(0.02);
  // Khởi động trước mọi hiệu ứng/chiêu/giặc khi đang tải: biên dịch shader sẵn để vào trận không bị khựng
  function warmUp() {
    const R0 = window.__R ? __R.render : null; if (R0) __R.render = function () {};
    try {
      const G = S.create({ seed: 3, mascots: [myMascot, R.MASCOT_ORDER.find((k) => k !== myMascot)], sects: ['thieulam', 'vodang'] });
      G.wave = 14; G.players[0].gold = G.players[1].gold = 1e7; const cnt = [0, 0];
      const put = (p, k) => { G.sects[p] = S.UNITS[k].sect; const i = cnt[p]++; S.apply(G, { t: 'place', p, u: k, cx: i % 11, cy: 3 + Math.floor(i / 11) * 3 }); };
      const L = S.SECT_ORDER.map((sk) => S.SECTS[sk].units[7]); ['thieulam', 'vodang', 'ngudoc', 'conlon', 'caibang', 'duongmon', 'ngamy', 'tinhtuc'].forEach((sk, i) => L.push(S.SECTS[sk].units[1 + (i % 6)]));
      L.forEach((k, i) => put(i % 2, k));
      G.units.forEach((u, i) => { if (i % 3 === 0) for (let t = 0; t < 4; t++) S.apply(G, { t: 'upgrade', p: u.owner, id: u.id }); });
      S.apply(G, { t: 'ready', p: 0 }); S.apply(G, { t: 'ready', p: 1 });
      const vw = { lane: 0 };
      for (let i = 0; i < 420 && !G.over; i++) {
        if (i % 15 === 0) G.units.forEach((u) => { u.mp = 999; u.scd = 0; });
        S.step(G); for (const e of G.ev) { try { V.onEvent(e, G); } catch (x) {} } G.ev.length = 0;
        if (i % 30 === 0) { if (i === 60 && G.creeps[0]) { const c0 = G.creeps[0]; Object.keys(S.CREEPS).forEach((k, j) => { const c = Object.assign({}, c0, { id: 90000 + j, type: k, x: 1 + (j % 9), y: 2 + (j % 5) }); G.creeps.push(c); }); }
          V.frame(G, 1, 0.05, vw); V.warm(); }
      }
      const E = S.create({ seed: 4, mascots: G.mascots }); for (let i = 0; i < 40 && V.fxN(); i++) V.frame(E, 1, 0.25, vw);
    } catch (e) { console.warn('warmup', e); }
    if (R0) __R.render = R0; V.clearTxt();
  }
  V.loadModels(() => A3.load(() => { setLoad(1, (__EN?'Building the castle':'Đang dựng thành')); V.spawnNPCs(); makeIcons(); { const t0 = performance.now(); warmUp(); window.__warmMs = Math.round(performance.now() - t0); } showStart(); setTimeout(() => document.body.classList.remove('loading'), 200); const rs = loadMatch(); if (rs) { if (rs.name) PNAME = rs.name; $('start').hidden = true; document.body.classList.remove('menu'); V.cam.zoom = 1; newGame(rs); announce((__EN?'Resuming match':'Tiếp tục trận'), (__EN?'Ranked match in progress — to leave you must surrender':'Trận rank đang dở — muốn thoát phải đầu hàng')); catchUp((Date.now() - rs.t) / 1000); }
    else if (TUT && !PLAT.inviteCode()) onboard();
    PLAT.loaded(); { const ic = PLAT.inviteCode(); if (ic && /^\d{4}$/.test(ic) && !rs) { $('start').hidden = false; goPage('online'); $('roomCode').value = ic; $('btnJoin').click(); } } requestAnimationFrame(loop); }, (f) => setLoad(f * 0.9)));
  window.__game = { dbgSave: () => { const o = {}; for (const k in G) if (k !== 'rng' && k !== 'ev') o[k] = G[k]; return [running, !!NET, G.over, matchBn, JSON.stringify(o).length]; }, get G() { return G; }, newGame, tap, selectUnit, setSpeed: (s) => { speed = s; } };
});
