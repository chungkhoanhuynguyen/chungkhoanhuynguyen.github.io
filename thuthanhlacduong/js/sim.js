// ===== THỦ THÀNH LẠC DƯƠNG — mô phỏng tất định (deterministic) =====
// Chạy theo tick cố định + RNG có seed + lệnh (command) => sẵn sàng cho đấu online lockstep.
var Sim = (function () {
  'use strict';
  var DT = 0.05;            // 20 tick / giây
  var LANE_W = 11;           // số ô ngang
  var BUILD_Y0 = 2, BUILD_Y1 = 13; // hàng được xây
  var LEAK_Y = 15.2, GATE_Y = 17.4;
  var MAX_WAVE = 20;
  var SAVE = [[50, 0.04], [120, 0.06], [250, 0.08], [500, 0.10], [900, 0.12]];   // [mốc vàng, lãi]
  // ĐƯỜNG VÒNG: giặc đi zíc-zắc qua cả sân rồi mới tới cổng thành
  var PATH = [[5.5, -0.4], [1.3, 1.2], [9.7, 3.6], [1.3, 6.2], [9.7, 8.8], [1.3, 11.4], [9.7, 13.6], [5.5, 15.4]];

  // ---- Nguyên mẫu chiến đấu (dùng để sinh tướng cho từng hệ phái) ----
  var ARCH = {
    thienvuong: { name: (__EN?'Heavenly King':'Thiên Vương'), role: (__EN?'Melee cleave':'Cận chiến chém lan'), cost: 15, hp: 170, dmg: 13, cd: 1.0, range: 0.95, spd: 2.3, melee: true, dt: 'phys',
      col: '#d4a017', col2: '#7a4a12', weapon: 'hammer',
      skill: { name: (__EN?'Heavenly King\'s Wrath':'Thiên Vương Chiến'), cd: 6, type: 'whirl', r: 1.5, mult: 1.6 },
      up: { name: (__EN?'Heavenly King Titan':'Thiên Vương Bá Thể'), cost: 30, hp: 420, dmg: 31 } },
    thieulam: { name: (__EN?'Shaolin':'Thiếu Lâm'), role: (__EN?'Tank, stun':'Đỡ đòn, choáng'), cost: 20, hp: 330, dmg: 9, cd: 1.1, range: 0.95, spd: 2.0, melee: true, dt: 'phys', armor: 0.2,
      col: '#e8a33d', col2: '#8b3a0e', weapon: 'staff',
      skill: { name: (__EN?'Diamond Palm':'Kim Cương Chưởng'), cd: 7, type: 'shock', r: 1.9, mult: 1.4, stun: 1.2 },
      up: { name: (__EN?'Golden Arhat Body':'La Hán Kim Thân'), cost: 40, hp: 780, dmg: 21 } },
    duongmon: { name: (__EN?'Tang Clan':'Đường Môn'), role: (__EN?'Long-range darts':'Ám khí tầm xa'), cost: 25, hp: 95, dmg: 15, cd: 0.85, range: 4.6, spd: 2.2, dt: 'phys', proj: 'dart',
      col: '#2e7d5b', col2: '#123d2c', weapon: 'dart',
      skill: { name: (__EN?'Storm of Pear Blossoms':'Bạo Vũ Lê Hoa'), cd: 6, type: 'fan', n: 9, mult: 0.9 },
      up: { name: (__EN?'Tang Divine Needle':'Đường Môn Thần Châm'), cost: 45, hp: 210, dmg: 34, range: 5.0 } },
    ngudoc: { name: (__EN?'Five Venoms':'Ngũ Độc'), role: (__EN?'Poison over time':'Độc sát thương theo thời gian'), cost: 30, hp: 110, dmg: 7, cd: 1.2, range: 4.2, spd: 2.1, dt: 'magic', proj: 'poison', dot: 7,
      col: '#6a3d9a', col2: '#2a1240', weapon: 'claw',
      skill: { name: (__EN?'Myriad Venom Mist':'Vạn Độc Vụ'), cd: 8, type: 'cloud', r: 1.7, dps: 16, dur: 4 },
      up: { name: (__EN?'Five Venoms Patriarch':'Ngũ Độc Giáo Chủ'), cost: 55, hp: 240, dmg: 16, dot: 16 } },
    ngamy: { name: 'Nga My', role: (__EN?'Heals allies':'Hồi máu đồng đội'), cost: 35, hp: 125, dmg: 7, cd: 1.2, range: 3.8, spd: 2.1, dt: 'magic', proj: 'petal', heal: 17,
      col: '#f06292', col2: '#7b1f45', weapon: 'fan',
      skill: { name: (__EN?'Salvation of All Beings':'Phổ Độ Chúng Sinh'), cd: 9, type: 'massheal', r: 3.2, amt: 60 },
      up: { name: (__EN?'Emei Celestial Maiden':'Nga My Tiên Tử'), cost: 60, hp: 270, dmg: 15, heal: 20, amt: 140 } },
    vodang: { name: (__EN?'Wudang':'Võ Đang'), role: (__EN?'Splash sword qi':'Kiếm khí đánh lan'), cost: 40, hp: 115, dmg: 24, cd: 1.5, range: 4.3, spd: 2.1, dt: 'magic', proj: 'sword', splash: 1.1,
      col: '#4a90d9', col2: '#1b3a66', weapon: 'sword',
      skill: { name: (__EN?'Ten Thousand Swords Return':'Vạn Kiếm Quy Tông'), cd: 8, type: 'swordrain', r: 1.7, n: 9, mult: 0.85 },
      up: { name: (__EN?'Tai Chi Sword Saint':'Thái Cực Kiếm Thánh'), cost: 70, hp: 250, dmg: 52 } },
    conlon: { name: (__EN?'Kunlun':'Côn Lôn'), role: (__EN?'Chain lightning':'Sét lan nhiều mục tiêu'), cost: 45, hp: 115, dmg: 25, cd: 1.6, range: 4.3, spd: 2.1, dt: 'magic', proj: 'chain', chain: 3,
      col: '#00bcd4', col2: '#0d4a57', weapon: 'talisman',
      skill: { name: (__EN?'Nine Heavens Thunder':'Lôi Động Cửu Thiên'), cd: 9, type: 'thunder', r: 1.6, mult: 3.0 },
      up: { name: (__EN?'Kunlun Thunder God':'Côn Lôn Lôi Thần'), cost: 75, hp: 255, dmg: 54, chain: 4 } },
    caibang: { name: (__EN?'Beggars\' Sect':'Cái Bang'), role: (__EN?'Huge dragon palm damage':'Chưởng rồng sát thương lớn'), cost: 55, hp: 440, dmg: 36, cd: 1.2, range: 1.0, spd: 2.6, melee: true, dt: 'phys',
      col: '#a1887f', col2: '#4e342e', weapon: 'stick',
      skill: { name: (__EN?'Eighteen Dragon-Subduing Palms':'Giáng Long Thập Bát Chưởng'), cd: 7, type: 'dragon', len: 4.5, w: 0.9, mult: 2.4 },
      up: { name: (__EN?'Beggar King':'Bang Chủ Cái Bang'), cost: 95, hp: 1000, dmg: 82 } }
  };
  ARCH.summonR = { cost: 35, hp: 130, dmg: 12, cd: 1.2, range: 4.0, spd: 2.1, dt: 'magic', proj: 'petal', skill: { type: 'summon', n: 3, life: 16, smul: 0.6, cd: 99 } };
  ARCH.summonM = { cost: 40, hp: 340, dmg: 18, cd: 1.1, range: 0.95, spd: 2.2, melee: true, dt: 'phys', armor: 0.1, skill: { type: 'summon', n: 2, life: 16, smul: 0.55, cd: 99, tank: 1 } };
  var ROLE = { thienvuong: (__EN?'Melee cleave':'Cận chiến chém lan'), thieulam: (__EN?'Tank, stuns':'Đỡ đòn, làm choáng'), duongmon: (__EN?'Long-range darts':'Ám khí tầm xa'), ngudoc: (__EN?'Poison over time':'Độc sát thương theo thời gian'), ngamy: (__EN?'Heals allies':'Hồi máu đồng môn'), vodang: (__EN?'Splash sword qi':'Kiếm khí đánh lan'), conlon: (__EN?'Chain lightning':'Sét lan nhiều mục tiêu'), caibang: (__EN?'Piercing palm, huge damage':'Chưởng xuyên hàng sát thương lớn'), summonR: (__EN?'Ranged · summons melee disciples with chi':'Tầm xa · dùng nội lực triệu hồi đệ tử cận chiến'), summonM: (__EN?'Melee · summons guardian disciples with chi':'Cận chiến · dùng nội lực triệu hồi đệ tử đỡ đòn') };
  // Tướng càng đắt càng "lời" sức mạnh trên mỗi lượng vàng => phải dùng tướng mạnh + nâng cấp mới qua được đợt cuối
  function eff(c) { return Math.pow(c / 15, 0.3); }
  var UNITS = {}, SECTS = {}, SECT_ORDER = [];
  var COST = [15, 20, 25, 30, 35, 45, 55, 70];
  var SKN = { thienvuong: (__EN?'Whirlwind Slash':'Toàn Phong Trảm'), thieulam: (__EN?'Earth-Shaking Palm':'Trấn Địa Chưởng'), duongmon: (__EN?'Scattering Needles':'Phi Châm Tán Hoa'), ngudoc: (__EN?'Bewitching Venom Mist':'Độc Vụ Mê Hồn'), ngamy: (__EN?'Spring Revival':'Hồi Xuân Thuật'), vodang: (__EN?'Flying Sword Dance':'Kiếm Vũ Phi Tiên'), conlon: (__EN?'Five Thunders Rite':'Ngũ Lôi Chính Pháp'), caibang: (__EN?'Proud Dragon Repents':'Kháng Long Hữu Hối'), summonR: (__EN?'Summon Disciples':'Triệu Đệ Tử'), summonM: (__EN?'Summon Guards':'Triệu Hộ Vệ') };
  var AW = { thieulam: 'staff', duongmon: 'dart', ngudoc: 'claw', ngamy: 'fan', vodang: 'sword', conlon: 'talisman', summonR: 'talisman' };
  function shadeHex(h, k) { var n = parseInt(h.slice(1), 16), r = n >> 16, g = n >> 8 & 255, b = n & 255; function f(v) { return Math.max(0, Math.min(255, Math.round(k > 0 ? v + (255 - v) * k : v * (1 + k)))); } return '#' + ((1 << 24) + (f(r) << 16) + (f(g) << 8) + f(b)).toString(16).slice(1); }
  // S: { k, name, ch, col, col2, pw (độ mạnh), motto, look:{skin,hair,hat,trim,female?,alt:[hat nữ]}, wp (vũ khí sở trường), fem:[slot nữ], u:[[tên, nguyên mẫu, (tuyệt chiêu), (ghi đè)] x8], ult:{...tuyệt kỹ chưởng môn} }
  function sect(S) {
    var keys = [];
    // chỉ vài phái có thuật triệu hồi (Ngũ Độc, Bạch Đà Sơn, Toàn Chân); phái khác đổi sang lối đánh của phái
    if (SUMMON_OK.indexOf(S.k) < 0) S.u = S.u.map(function (a) { if (a[1] !== 'summonR' && a[1] !== 'summonM') return a;
      var na = a[1] === 'summonR' ? (S.wp === 'dart' || S.wp === 'fan' ? 'duongmon' : S.wp === 'talisman' || S.wp === 'staff' ? 'conlon' : 'vodang') : 'caibang';
      var o = a[3] ? Object.assign({}, a[3]) : null; if (o) { delete o.proj; delete o.dt; delete o.dot; }
      return [a[0], na, /Triệu|Trận|Hiệu|Summon|Rally|Formation|Call/.test(a[2] || '') ? null : a[2], o]; });
    S.u.forEach(function (a, i) {
      var k = S.k + '_' + i, b = ARCH[a[1]], cost = COST[i], m = (cost / b.cost) * eff(cost) / eff(b.cost) * S.pw, u = {};
      for (var f in b) u[f] = b[f];
      u.skill = {}; for (var f2 in b.skill) u.skill[f2] = b.skill[f2];
      u.name = a[0]; u.arch = a[1]; u.cost = cost; u.sect = S.k; u.slot = i; u.role = ROLE[a[1]];
      u.hp = Math.round(b.hp * m); u.dmg = Math.round(b.dmg * m * 10) / 10;
      if (b.heal) u.heal = Math.round(b.heal * m); if (b.dot) u.dot = Math.round(b.dot * m);
      if (b.skill.amt) u.skill.amt = Math.round(b.skill.amt * m); if (b.skill.dps) u.skill.dps = Math.round(b.skill.dps * m);
      u.skill.name = a[2] || SKN[a[1]]; u.up = { name: a[0] + (__EN?' · Ascended':' · Đại Thành') };
      var fem = S.fem.indexOf(i) >= 0, L0 = S.look, C = COSTUME[S.k] || {};
      // TRANG PHỤC CHUẨN THEO PHÁI: mũ/tóc, màu áo, phụ kiện (cà sa, chuỗi hạt, hồ lô...), vũ khí sở trường
      var pal = C.robes || [S.col, shadeHex(S.col, -0.15), shadeHex(S.col, 0.12)], robe = pal[i % pal.length];
      var hat = fem ? (C.fhat || L0.fhat || 'longhair') : (C.hat || L0.hat);
      if (C.hat7 && i === 7 && !fem) hat = C.hat7; if (C.fhat7 && i === 7 && fem) hat = C.fhat7;
      var skins = ['#f0c8a2', '#e8b890', '#f3d0b0', '#d9a77c', '#efc39e', '#e3b48c', '#f6d5bd', '#eec5a0'];
      u.look = { skin: fem ? '#f6d5bd' : skins[i], hair: i >= 6 && !fem ? '#d8d2c8' : (C.hair || L0.hair), hat: hat, robe: robe, robe2: C.robe2 || S.col2, trim: i >= 6 ? (C.trim7 || '#ffd54f') : (C.trim || L0.trim), female: fem,
        sash: C.sash || L0.sash, mask: !fem && (C.mask || L0.mask), armor: !fem && (C.armor === true || (C.armor === 'tank' && (a[1] === 'thieulam' || a[1] === 'summonM'))), patches: C.patches || L0.patches,
        kasaya: C.kasaya && !(fem && !C.fkasaya) ? C.kasaya : null, beads: C.beads && (i >= 2 || C.beadsAll) ? C.beads : null, gourd: C.gourd || null, collar: C.collar || null };
      if (fem && /Ni Cô|Nữ Ni|Sư Thái|Nun|Abbess/.test(a[0])) { u.look.hat = 'hood'; u.look.beads = '#6d4c41'; }
      // MỖI TƯỚNG MỘT DÁNG: vóc người, chiều cao, sắc áo, râu, giáp vai, đồ đeo lưng khác nhau theo vị trí và lối đánh
      var L = u.look, ar = a[1];
      L.robe = shadeHex(robe, [0, -0.1, 0.08, -0.16, 0.14, -0.24, 0.04, 0][i]);
      if (ar === 'ngamy') L.robe = shadeHex(robe, 0.3);
      if (i === 3 || i === 5) L.robe2 = shadeHex(L.robe2 || S.col2, 0.22);
      if (i === 2 && ar !== 'ngamy') L.robe = shadeHex(S.col2, 0.35); if (i === 5) L.robe = shadeHex(robe, -0.38);
      if (!fem && i === 2 && ['hood', 'headdress', 'ironhelm', 'helmet'].indexOf(L.hat) < 0) { L.hat = 'nonla'; }
      if (!fem && i === 5 && ['topknot', 'taoist', 'ponytail'].indexOf(L.hat) >= 0) L.hat = 'messy';
      L.build = ar === 'thieulam' || ar === 'caibang' ? 'heavy' : ar === 'duongmon' || ar === 'ngamy' ? 'slim' : null;
      L.h = [0.95, 1.03, 0.97, 1.0, 0.98, 1.01, 1.06, 1.12][i];
      if (i === 1 || i >= 6) L.pads = true;
      if (!fem && i === 1 && ['topknot', 'taoist', 'messy', 'bandana', 'ponytail', 'yellowband'].indexOf(L.hat) >= 0) L.hat = 'helmet';
      if (!fem && i === 6) L.beard = '#8d8d8d'; if (!fem && i === 7) L.beard = '#eeeeee';
      L.back = ar === 'duongmon' ? 'quiver' : ar === 'ngamy' ? 'scroll' : ar === 'conlon' ? 'banner' : i === 3 ? 'sword' : (i === 5 && L.kasaya ? 'gong' : null);
      if (hat === 'bald') u.look.hair = null;
      u.cape = i >= 6 && C.cape !== false ? (C.cape || shadeHex(S.col, -0.3)) : null;
      var cw = C.wp || {};
      u.weapon = (a[3] && a[3].weapon) || (i === 7 && C.wp7) || cw[a[1]] || C.w || (a[1] === 'thieulam' ? (S.wp === 'staff' || S.wp === 'stick' ? S.wp : 'shield') : AW[a[1]]) || S.wp;
      u.col = S.col; u.col2 = S.col2; u.ch = S.ch; u.fxc = S.fxc || S.col;
      var alt = ALT[a[1]];
      if (i < 7 && alt && (SECT_ORDER.length + i) % 2 === 1) { var nm0 = u.skill.name; u.skill = {}; for (var f5 in alt) u.skill[f5] = alt[f5]; u.skill.name = nm0;
        if (alt.amt) u.skill.amt = Math.round(alt.amt * m); if (alt.dps) u.skill.dps = Math.round(alt.dps * m); }
      if (i === 7 && S.ult) { for (var f4 in S.ult) u.skill[f4] = S.ult[f4]; u.ult = true; u.wglow = S.fxc || S.col; u.up = { name: S.ult.title || a[0] }; }
      if (a[3]) for (var f3 in a[3]) if (f3 !== 'weapon') u[f3] = a[3][f3];
      UNITS[k] = u; keys.push(k);
    });
    S.u.forEach(function (a, i) { var u = UNITS[keys[i]]; if (u.skill.type === 'summon') u.skill.unit = u.skill.tank ? keys[1] : keys[0]; });
    SECTS[S.k] = { name: S.name, motto: S.motto, col: S.col, ch: S.ch, pw: S.pw, units: keys, ult: S.ult && S.ult.name }; SECT_ORDER.push(S.k);
  }
  // Trang phục theo phái (tham khảo hình tượng kiếm hiệp quen thuộc)
  var SUMMON_OK = ['ngudoc', 'bachda', 'toanchan'];
  // CHIÊU THAY THẾ: nửa số tướng mỗi phái dùng chiêu khác lối đánh gốc → đa dạng (xung phong, khiên, mưa tên, xoáy hút, kiếm vệ thân, thiên thạch, băng chấn)
  var ALT = {
    thienvuong: { type: 'dash', cd: 6, len: 3.4, w: 0.75, mult: 2.2 },
    thieulam: { type: 'shock', cd: 7, r: 2.1, mult: 1.2, stun: 1.7, ice: 1 },
    duongmon: { type: 'swordrain', cd: 7, r: 1.8, n: 11, mult: 0.8, arrow: 1 },
    ngudoc: { type: 'vortex', cd: 9, r: 1.9, dps: 14, dur: 3.5, pull: 1.6 },
    ngamy: { type: 'shield', cd: 9, r: 3.0, amt: 75, dur: 5 },
    vodang: { type: 'orbit', cd: 8, r: 1.35, dps: 30, dur: 4.5 },
    conlon: { type: 'meteor', cd: 8, r: 1.7, mult: 3.3 },
    caibang: { type: 'dash', cd: 7, len: 4.2, w: 1.0, mult: 2.8, palm: 1 }
  };
  var COSTUME = {
    thieulam: { hat: 'bald', robes: ['#e3a046', '#d68a2e', '#e9b05a'], robe2: '#7a3a10', trim: '#ffd54f', sash: '#b71c1c', kasaya: '#b71c1c', beads: '#4e342e', beadsAll: true, w: 'staff', wp: { thienvuong: 'stick', summonR: 'ringstaff', ngamy: 'ringstaff' }, wp7: 'ringstaff', cape: false, trim7: '#ffd54f' },
    thienvuong: { hat: 'ironhelm', hat7: 'helmet', robes: ['#b8860b', '#8d6e1a', '#c9a23a'], robe2: '#4a3410', trim: '#ffe08a', armor: true, w: 'hammer', wp: { thienvuong: 'axe', duongmon: 'bow', caibang: 'spear', thieulam: 'shield' } },
    duongmon: { hat: 'hood', fhat: 'ponytail', robes: ['#2e7d5b', '#1f5a40', '#3d8f6a'], robe2: '#0f3324', trim: '#c9e6b0', mask: true, w: 'dart', wp: { thienvuong: 'saber', thieulam: 'shield' }, cape: '#0f3324' },
    ngudoc: { hat: 'headdress', fhat: 'headdress', robes: ['#5e2f8e', '#3d1b5e', '#7b4bb0'], robe2: '#1a0a2a', trim: '#c0c0c0', beads: '#c0c0c0', w: 'claw', collar: '#c0c0c0' },
    ngamy: { hat: 'bald', fhat: 'longhair', fhat7: 'longhair', robes: ['#f8bbd0', '#f06292', '#fff0f5'], robe2: '#ad1457', trim: '#ffd1e3', w: 'sword', wp: { ngamy: 'fan', thieulam: 'staff' }, wp7: 'sword' },
    thuyyen: { fhat: 'ponytail', robes: ['#4db6ac', '#26a69a', '#b2dfdb'], robe2: '#004d40', trim: '#e0f2f1', w: 'twin', wp: { duongmon: 'fan', ngamy: 'fan', summonR: 'fan' } },
    caibang: { hat: 'messy', fhat: 'ponytail', robes: ['#8d6e63', '#6d4c41', '#a1887f'], robe2: '#3e2723', trim: '#7cb342', patches: true, gourd: '#c89b3c', w: 'stick', wp: { duongmon: 'dart' }, cape: false },
    thiennhan: { hat: 'hood', fhat: 'hood', robes: ['#b71c1c', '#7f0000', '#212121'], robe2: '#0a0000', trim: '#ff8a65', mask: true, armor: 'tank', w: 'spear', wp: { ngudoc: 'talisman', conlon: 'talisman' } },
    vodang: { hat: 'taoist', fhat: 'ponytail', robes: ['#3f7fc6', '#e3eef9', '#2d5f99'], robe2: '#e9f2ff', trim: '#ffffff', collar: '#ffffff', w: 'sword', wp: { conlon: 'talisman' } },
    conlon: { hat: 'taoist', fhat: 'longhair', robes: ['#0097a7', '#006978', '#4dd0e1'], robe2: '#08333b', trim: '#ffeb3b', collar: '#ffeb3b', w: 'sword', wp: { conlon: 'talisman', summonR: 'talisman' } },
    tinhtuc: { hat: 'messy', fhat: 'longhair', robes: ['#673ab7', '#4527a0', '#311b92'], robe2: '#12052a', trim: '#e1bee7', w: 'claw', wp: { vodang: 'sword', conlon: 'fan' } },
    hoason: { hat: 'topknot', fhat: 'ponytail', robes: ['#eceff1', '#90a4ae', '#cfd8dc'], robe2: '#37474f', trim: '#546e7a', w: 'sword' },
    minhgiao: { hat: 'hood', fhat: 'hood', robes: ['#e65100', '#bf360c', '#ff8f00'], robe2: '#3e1200', trim: '#ffd54f', w: 'saber', wp: { conlon: 'talisman', duongmon: 'bow' }, cape: '#bf360c' },
    tieudao: { hat: 'topknot', fhat: 'longhair', robes: ['#e8f5e9', '#81c784', '#c8e6c9'], robe2: '#2e7d32', trim: '#fff59d', w: 'fan' },
    doanthi: { hat: 'topknot', hat7: 'crown', fhat: 'crown', robes: ['#fbc02d', '#f9a825', '#fff176'], robe2: '#6d4c41', trim: '#ffffff', w: 'sword', cape: '#c62828' },
    comoo: { hat: 'topknot', fhat: 'longhair', robes: ['#fafafa', '#eceff1', '#f5f5f5'], robe2: '#90a4ae', trim: '#b0bec5', w: 'sword' },
    nhatnguyet: { hat: 'hood', fhat: 'ponytail', robes: ['#880e4f', '#4a0026', '#ad1457'], robe2: '#1a0010', trim: '#ffd54f', w: 'saber', wp: { duongmon: 'dart' } },
    toanchan: { hat: 'taoist', fhat: 'ponytail', robes: ['#5c6bc0', '#e8eaf6', '#3949ab'], robe2: '#1a237e', trim: '#ffffff', collar: '#ffffff', w: 'sword', wp: { conlon: 'talisman' } },
    bachda: { hat: 'messy', fhat: 'longhair', robes: ['#f5f5f5', '#d7ccc8', '#efebe9'], robe2: '#5d4037', trim: '#aeea00', w: 'stick', wp: { ngudoc: 'claw' } },
    daohoa: { hat: 'topknot', fhat: 'longhair', robes: ['#f48fb1', '#a5d6a7', '#fce4ec'], robe2: '#2e7d32', trim: '#ffffff', w: 'sword', wp: { duongmon: 'dart', ngamy: 'fan', conlon: 'fan' } },
    modung: { hat: 'topknot', fhat: 'longhair', robes: ['#3949ab', '#283593', '#5c6bc0'], robe2: '#0d1240', trim: '#c5cae9', w: 'sword' },
    khongdong: { hat: 'topknot', fhat: 'ponytail', robes: ['#a1673a', '#7b4a24', '#c08050'], robe2: '#3b2210', trim: '#ffcc80', sash: '#5d4037', w: 'saber', wp: { duongmon: 'dart', vodang: 'sword' } },
    thanhthanh: { hat: 'taoist', fhat: 'ponytail', robes: ['#43a047', '#2e7d32', '#81c784'], robe2: '#1b3d1e', trim: '#e8f5e9', collar: '#e8f5e9', w: 'sword', wp: { conlon: 'talisman' } },
    thaison: { hat: 'topknot', fhat: 'longhair', robes: ['#8d6e63', '#6d4c41', '#bcaaa4'], robe2: '#2b1d16', trim: '#ffe0b2', armor: 'tank', w: 'sword' },
    hangson: { hat: 'bald', fhat: 'hood', robes: ['#d1c4e9', '#b39ddb', '#ede7f6'], robe2: '#311b92', trim: '#ffffff', beads: '#4e342e', w: 'sword', wp: { thieulam: 'staff' } },
    hanhson: { hat: 'topknot', fhat: 'ponytail', robes: ['#7cb342', '#558b2f', '#aed581'], robe2: '#22370f', trim: '#f1f8e9', w: 'sword', wp: { conlon: 'fan', ngamy: 'fan' } },
    tungson: { hat: 'topknot', robes: ['#4f6b7a', '#37474f', '#78909c'], robe2: '#102027', trim: '#b3e5fc', cape: '#263238', w: 'sword' },
    thietchuong: { hat: 'bandana', fhat: 'ponytail', robes: ['#9e9d24', '#827717', '#c0ca33'], robe2: '#2a2a06', trim: '#e6ee9c', armor: 'tank', w: 'axe', wp: { duongmon: 'dart', ngudoc: 'claw' } },
    huyetdao: { hat: 'bald', robes: ['#c62828', '#8e0000', '#e53935'], robe2: '#3e0000', trim: '#ffcdd2', kasaya: '#4a0000', beads: '#212121', w: 'saber', wp: { conlon: 'ringstaff', ngudoc: 'claw' } },
    linhthuu: { hat: 'topknot', fhat: 'longhair', robes: ['#4fc3f7', '#29b6f6', '#b3e5fc'], robe2: '#01579b', trim: '#ffffff', w: 'sword', wp: { conlon: 'talisman' } },
    thanlong: { hat: 'headdress', fhat: 'headdress', robes: ['#2e7d32', '#1b5e20', '#43a047'], robe2: '#0b2e0f', trim: '#ffd54f', collar: '#ffd54f', w: 'claw', wp: { vodang: 'sword', caibang: 'saber' } },
    camyve: { hat: 'plume', hat7: 'helmet', robes: ['#e53935', '#c62828', '#ef5350'], robe2: '#1a237e', trim: '#ffd54f', armor: 'tank', cape: '#1a237e', w: 'saber', wp: { duongmon: 'bow', conlon: 'spear', thieulam: 'shield' } },
    phichlich: { hat: 'bandana', fhat: 'ponytail', robes: ['#ff6f00', '#e65100', '#ffa040'], robe2: '#3e2723', trim: '#ffe0b2', mask: true, w: 'dart', wp: { thienvuong: 'hammer', caibang: 'hammer', conlon: 'talisman' } },
    duocvuong: { hat: 'topknot', fhat: 'longhair', robes: ['#9ccc65', '#7cb342', '#dcedc8'], robe2: '#33691e', trim: '#ffffff', gourd: '#8d6e63', w: 'fan', wp: { thienvuong: 'stick', ngudoc: 'claw' } },
    dihoa: { fhat: 'longhair', robes: ['#ce93d8', '#ab47bc', '#f3e5f5'], robe2: '#4a148c', trim: '#ffffff', w: 'sword', wp: { duongmon: 'fan', ngamy: 'fan', conlon: 'fan' } },
    bachlien: { hat: 'hood', fhat: 'longhair', robes: ['#f5f5f5', '#e0e0e0', '#ffffff'], robe2: '#bf360c', trim: '#ff7043', sash: '#bf360c', w: 'talisman', wp: { thienvuong: 'saber', thieulam: 'staff', duongmon: 'fan' } }
  };
  var LK = function (skin, hair, hat, trim, x) { var o = { skin: skin, hair: hair, hat: hat, trim: trim }; for (var k in x) o[k] = x[k]; return o; };
  sect({ k: 'thieulam', name: (__EN?'Shaolin':'Thiếu Lâm'), ch: '少', col: '#e8a33d', col2: '#8b3a0e', pw: 1.02, wp: 'staff', fem: [], motto: (__EN?'Orthodox Buddhist school · sturdy tanks, sweeping palm strikes':'Phật môn chính tông · đỡ đòn cứng, chưởng lực bao trùm'),
    look: LK('#f0c49a', null, 'bald', '#c0392b', { sash: '#c0392b' }), fxc: '#ffca28',
    u: [[(__EN?'Novice Monk':'Tiểu Sa Di'), 'thienvuong', (__EN?'Arhat Fist':'La Hán Quyền'), { weapon: 'stick' }], [(__EN?'Arhat Hall Monk':'La Hán Đường'), 'thieulam', (__EN?'Diamond Palm':'Kim Cương Chưởng')], [(__EN?'Temple Warrior Monk':'Hộ Tự Võ Tăng'), 'summonM', (__EN?'Summon the Arhats':'Triệu Tập La Hán')], [(__EN?'Saber Monk':'Giới Đao Tăng'), 'thienvuong', (__EN?'Burning Wood Saber':'Nhiên Mộc Đao Pháp'), { weapon: 'saber' }],
        [(__EN?'Bodhidharma Elder':'Đạt Ma Viện Thủ Toạ'), 'summonR', (__EN?'Hundred Monks Formation':'Bách Tăng Trận'), { proj: 'dart', dt: 'phys' }], [(__EN?'Sinew-Changing Monk':'Dịch Cân Kinh Tăng'), 'ngamy', (__EN?'Sinew-Changing Renewal':'Dịch Cân Hồi Xuân')], [(__EN?'Diamond Guardian':'Kim Cương Hộ Pháp'), 'thieulam', (__EN?'Lion\'s Roar':'Sư Tử Hống'), { weapon: 'hammer', armor: 0.3 }], [(__EN?'Grand Abbot':'Phương Trượng'), 'thieulam']],
    ult: { name: (__EN?'Eighteen Dragon-Subduing Palms':'Giáng Long Thập Bát Chưởng'), type: 'shock', r: 3.4, mult: 3.2, stun: 1.6, cd: 8, big: 1, title: (__EN?'Ten Thousand Buddhas Ascend':'Vạn Phật Triều Tông') } });
  sect({ k: 'thienvuong', name: (__EN?'Heavenly King':'Thiên Vương'), ch: '天', col: '#d4a017', col2: '#6b3f10', pw: 1.0, wp: 'hammer', fem: [4], motto: (__EN?'Water-fortress brotherhood · brutal melee, cleaving blows':'Bang hội thuỷ trại · cận chiến bạo lực, chém lan'),
    look: LK('#e8b890', '#2a1a10', 'helmet', '#ffe08a', { armor: true }), fxc: '#ffd740',
    u: [[(__EN?'Marine':'Thuỷ Binh'), 'thienvuong', (__EN?'Wave-Breaker Slash':'Phá Lãng Trảm'), { weapon: 'saber' }], [(__EN?'Iron Shield Guard':'Thiết Thuẫn Vệ'), 'thieulam', (__EN?'Golden Bell Shield':'Kim Chung Tráo'), { weapon: 'shield' }], [(__EN?'Spear Rider':'Thương Kỵ'), 'thienvuong', (__EN?'Soul-Taker Spear':'Đoạt Hồn Thương'), { weapon: 'spear' }], [(__EN?'Star-Chaser Archer':'Truy Tinh Cung Thủ'), 'duongmon', (__EN?'Star-Chaser Arrow':'Truy Tinh Tiễn'), { weapon: 'bow' }],
        [(__EN?'Fortress Captain':'Thuỷ Trại Đầu Lĩnh'), 'summonM', (__EN?'Rally the Marines':'Hiệu Triệu Thuỷ Binh')], [(__EN?'Heaven-Splitter Hammer':'Phá Thiên Chuỳ'), 'thienvuong', (__EN?'Heaven-Splitter Smash':'Phá Thiên Trảm')], [(__EN?'Overlord Spearman':'Bá Vương Thương'), 'caibang', (__EN?'Overlord Spear Art':'Bá Vương Thương Pháp'), { weapon: 'spear' }], [(__EN?'Heavenly King Chief':'Thiên Vương Bang Chủ'), 'thienvuong']],
    ult: { name: (__EN?'Heavenly King\'s Fury':'Thiên Vương Chiến Ý'), type: 'whirl', r: 3.0, mult: 3.4, cd: 6, big: 1, title: (__EN?'Overlord of the Heavenly Kings':'Bá Chủ Thiên Vương') } });
  sect({ k: 'duongmon', name: (__EN?'Tang Clan':'Đường Môn'), ch: '唐', col: '#2e7d5b', col2: '#0f3324', pw: 1.04, wp: 'dart', fem: [2, 5], motto: (__EN?'Sichuan noble clan · long-range darts, relentless damage':'Thế gia Tứ Xuyên · ám khí tầm xa sát thương dồn dập'),
    look: LK('#eac39d', '#151515', 'hood', '#c9e6b0', { mask: true }), fxc: '#b2ff59',
    u: [[(__EN?'Tang House Retainer':'Gia Đinh Đường Gia'), 'thienvuong', (__EN?'Flying Knife Frenzy':'Phi Đao Loạn Trảm'), { weapon: 'saber' }], [(__EN?'Iron-Clad Warden':'Thiết Giáp Thủ Vệ'), 'thieulam', (__EN?'Trap Barrier':'Cơ Quan Trấn')], [(__EN?'Flying Knife Heroine':'Phi Đao Nữ Hiệp'), 'duongmon', (__EN?'Willow-Leaf Knives':'Liễu Diệp Phi Đao')], [(__EN?'Mechanist':'Cơ Quan Sư'), 'conlon', (__EN?'Thunderbolt Bomb':'Tích Lịch Đạn')],
        [(__EN?'Needle Assassin':'Độc Châm Thích Khách'), 'duongmon', (__EN?'Soul-Chaser Needle':'Truy Hồn Châm')], [(__EN?'Tang Clan Young Lady':'Đường Gia Tiểu Thư'), 'summonR', (__EN?'Rally the Retainers':'Triệu Gia Đinh'), { proj: 'dart', dt: 'phys' }], [(__EN?'Hidden Weapon Master':'Ám Khí Đại Sư'), 'duongmon', (__EN?'Inescapable Net':'Thiên La Địa Võng')], [(__EN?'Tang Clan Grandmaster':'Đường Môn Môn Chủ'), 'duongmon']],
    ult: { name: (__EN?'Pear Blossom Needle Storm':'Bạo Vũ Lê Hoa Châm'), type: 'fan', n: 21, sp: 0.075, mult: 1.4, cd: 5, big: 1, title: (__EN?'Grandmaster of Hidden Weapons':'Ám Khí Tông Sư') } });
  sect({ k: 'ngudoc', name: (__EN?'Five Venoms':'Ngũ Độc'), ch: '毒', col: '#6a3d9a', col2: '#24103a', pw: 1.08, wp: 'claw', fem: [1, 4, 7], motto: (__EN?'Southern tribal cult · deadly poison, summons venom disciples':'Giáo phái Miêu Cương · kịch độc, triệu hồi đệ tử trùng độc'),
    look: LK('#e7c0a0', '#1a0f20', 'headdress', '#b3ff6a', { fhat: 'headdress' }), fxc: '#76ff03',
    u: [[(__EN?'Venom Thrall':'Độc Nhân'), 'thienvuong', (__EN?'Venom Claw':'Độc Trảo')], [(__EN?'Venom Priestess':'Độc Nữ Hộ Giáo'), 'thieulam', (__EN?'Corpse Poison Quake':'Thi Độc Chấn Địa')], [(__EN?'Serpent Maiden':'Xà Cơ'), 'summonR', (__EN?'Summon Ten Thousand Snakes':'Vạn Xà Triệu Hồi'), { proj: 'poison', dot: 5 }], [(__EN?'Venom Master':'Ngũ Độc Độc Sư'), 'ngudoc', (__EN?'Myriad Venom Mist':'Vạn Độc Vụ')],
        [(__EN?'Gu Witch':'Cổ Nữ'), 'summonR', (__EN?'Summon Gu Swarm':'Thiên Cổ Triệu Đồ'), { proj: 'poison', dot: 7 }], [(__EN?'Iron Corpse King':'Thiết Thi Vương'), 'summonM', (__EN?'Corpse King\'s Call':'Thi Vương Hiệu Triệu')], [(__EN?'Venom Lord Guardian':'Độc Vương Hộ Pháp'), 'ngudoc', (__EN?'Bone-Rot Mist':'Hủ Cốt Độc Vụ')], [(__EN?'Five Venoms Patriarch':'Ngũ Độc Giáo Chủ'), 'summonR', null, { proj: 'poison', dot: 10 }]],
    ult: { name: (__EN?'Summon Venom Disciples':'Vạn Độc Triệu Đệ Tử'), type: 'summon', n: 5, life: 22, smul: 0.85, cd: 99, title: (__EN?'Supreme Venom Sovereign':'Độc Tôn Thiên Hạ') } });
  sect({ k: 'ngamy', name: 'Nga My', ch: '峨', col: '#f06292', col2: '#7b1f45', pw: 0.97, wp: 'sword', fem: [0, 1, 2, 3, 4, 5, 6, 7], motto: (__EN?'Buddhist heroines · healing, lotus blossoms, graceful swords':'Nữ hiệp Phật môn · hồi máu, bông sen, kiếm pháp nhu hoà'),
    look: LK('#f6d5bd', '#120c0c', 'longhair', '#ffd1e3'), fxc: '#ff80ab',
    u: [[(__EN?'Little Nun':'Tiểu Ni Cô'), 'thienvuong', (__EN?'Horsetail Whisk Sweep':'Phất Trần Quét')], [(__EN?'Guardian Nun':'Hộ Pháp Nữ Ni'), 'thieulam', (__EN?'Golden Summit Radiance':'Kim Đỉnh Phật Quang'), { weapon: 'staff' }], [(__EN?'Emei Swordswoman':'Nga My Kiếm Nữ'), 'vodang', (__EN?'Snow-Drifting Cloud Piercer':'Phiêu Tuyết Xuyên Vân')], [(__EN?'Emei Healer':'Nga My Y Nữ'), 'ngamy', (__EN?'Salvation of All Beings':'Phổ Độ Chúng Sinh')],
        [(__EN?'Zither Fairy':'Cầm Tiên'), 'summonR', (__EN?'Heavenly Melody Summon':'Thiên Âm Triệu Đồ'), { weapon: 'fan' }], [(__EN?'Petal Rain Fairy':'Hoa Vũ Tiên Tử'), 'duongmon', (__EN?'Sky Full of Petals':'Hoa Vũ Mãn Thiên'), { proj: 'petal', dt: 'magic', weapon: 'fan' }], [(__EN?'Abbess of Wisdom':'Tuệ Tâm Sư Thái'), 'ngamy', (__EN?'Great Compassion':'Đại Bi Quán Âm')], [(__EN?'Emei Sect Leader':'Chưởng Môn Nga My'), 'ngamy']],
    ult: { name: (__EN?'Lotus Salvation':'Liên Hoa Phổ Độ'), type: 'massheal', r: 4.2, amt: 260, cd: 8, dmgmult: 2.6, big: 1, title: (__EN?'Emei Holy Maiden':'Nga My Thánh Nữ') } });
  sect({ k: 'thuyyen', name: (__EN?'Jade Mist':'Thuý Yên'), ch: '翠', col: '#26a69a', col2: '#004d40', pw: 1.0, wp: 'sword', fem: [0, 1, 2, 3, 4, 5, 6, 7], motto: (__EN?'Dali fairy maidens · ice that slows, graceful twin blades':'Tiên nữ Đại Lý · băng tuyết làm chậm, song đao uyển chuyển'),
    look: LK('#f6d5bd', '#0c1210', 'longhair', '#e0f2f1'), fxc: '#80deea',
    u: [[(__EN?'Jade Mist Disciple':'Thuý Yên Môn Đồ'), 'thienvuong', (__EN?'Twin Blade Whirl':'Song Đao Hồi Phong'), { weapon: 'twin' }], [(__EN?'Ice Heart Guard':'Băng Tâm Hộ Vệ'), 'thieulam', (__EN?'Frost Seal':'Băng Phong Trấn')], [(__EN?'Flying Petal Heroine':'Phi Hoa Nữ Hiệp'), 'duongmon', (__EN?'Petal Farewell':'Phi Hoa Tống Ngọc'), { proj: 'petal', dt: 'magic', weapon: 'fan' }], [(__EN?'Snow Lotus Healer':'Tuyết Liên Y Nữ'), 'ngamy', (__EN?'Snow Lotus Renewal':'Tuyết Liên Hồi Xuân')],
        [(__EN?'Ice Sword Fairy':'Băng Kiếm Tiên Tử'), 'vodang', (__EN?'Ice Heart Sword Dance':'Băng Tâm Kiếm Vũ')], [(__EN?'Songstress Fairy':'Cầm Ca Tiên Nữ'), 'summonR', (__EN?'Summon the Sisters':'Lăng Ba Triệu Muội'), { weapon: 'fan' }], [(__EN?'Frost Twin Blades':'Hàn Băng Song Đao'), 'caibang', (__EN?'Wind, Flower, Snow, Moon':'Phong Hoa Tuyết Nguyệt'), { weapon: 'twin' }], [(__EN?'Jade Mist Mistress':'Thuý Yên Chưởng Môn'), 'vodang']],
    ult: { name: (__EN?'Snow Shadow Petals':'Tuyết Ảnh Phi Hoa'), type: 'swordrain', r: 3.0, n: 18, mult: 1.0, cd: 7, slow: 1, big: 1, title: (__EN?'Ice Heart Fairy':'Băng Tâm Tiên Tử') } });
  sect({ k: 'caibang', name: (__EN?'Beggars\' Sect':'Cái Bang'), ch: '丐', col: '#a1887f', col2: '#4e342e', pw: 1.03, wp: 'stick', fem: [3], motto: (__EN?'The greatest sect under heaven · piercing dragon palms, tough as an ox':'Thiên hạ đệ nhất bang · chưởng rồng xuyên hàng, máu trâu'),
    look: LK('#d9a77c', '#3a2612', 'messy', '#7cb342', { patches: true }), fxc: '#ffd740',
    u: [[(__EN?'Little Beggar':'Tiểu Khất Cái'), 'thienvuong', (__EN?'Dog-Beating Staff':'Đả Cẩu Bổng')], [(__EN?'Black-Robed Disciple':'Ô Y Đệ Tử'), 'thieulam', (__EN?'Staff Ward':'Bổng Trấn')], [(__EN?'Sack-Bearing Elder':'Bố Đại Trưởng Lão'), 'summonM', (__EN?'Rally the Beggars':'Hiệu Triệu Khất Cái')], [(__EN?'Beggar Heroine':'Nữ Khất Hiệp'), 'duongmon', (__EN?'Chain Stone Throw':'Liên Hoàn Phi Thạch')],
        [(__EN?'Enforcer Elder':'Chấp Pháp Trưởng Lão'), 'caibang', (__EN?'Dragon in the Field':'Kiến Long Tại Điền')], [(__EN?'Drunken Beggar':'Tửu Cái'), 'thienvuong', (__EN?'Eight Drunken Immortals':'Tuý Bát Tiên')], [(__EN?'Ninth-Pouch Elder':'Cửu Đại Trưởng Lão'), 'caibang', (__EN?'Flying Dragon in the Sky':'Phi Long Tại Thiên')], [(__EN?'Beggar Chief':'Cái Bang Bang Chủ'), 'caibang']],
    ult: { name: (__EN?'Nine Dragons Rise from the Sea':'Cửu Long Xuất Hải'), type: 'dragon', n: 9, spread: 1.25, len: 11, w: 1.0, mult: 2.8, cd: 9, big: 1, title: (__EN?'Greatest Beggar Chief Under Heaven':'Thiên Hạ Đệ Nhất Bang Chủ') } });
  sect({ k: 'thiennhan', name: (__EN?'Sky Blade':'Thiên Nhẫn'), ch: '忍', col: '#c62828', col2: '#1a0000', pw: 1.02, wp: 'spear', fem: [2, 5], motto: (__EN?'Northern Jin cult · fire attacks that scorch wide areas':'Thần giáo Kim quốc · hoả công thiêu đốt diện rộng'),
    look: LK('#e0b48c', '#111', 'hood', '#ff8a65', { mask: true }), fxc: '#ff6d00',
    u: [[(__EN?'Sky Blade Cultist':'Thiên Nhẫn Giáo Đồ'), 'thienvuong', (__EN?'Blazing Fire Spear':'Liệt Hoả Thương'), { weapon: 'spear' }], [(__EN?'Black Armor Guardian':'Hắc Giáp Hộ Giáo'), 'thieulam', (__EN?'Black Flame Ward':'Hắc Viêm Trấn')], [(__EN?'Fire Dancer':'Hoả Vũ Nữ'), 'ngudoc', (__EN?'Burning Fire Cloud':'Hoả Vân Thiêu'), { proj: 'poison' }], [(__EN?'Demon Flame Mage':'Ma Diễm Pháp Sư'), 'conlon', (__EN?'Demon Flame Chain':'Ma Diễm Liên Hoàn')],
        [(__EN?'Blood Shadow Assassin':'Huyết Ảnh Sát Thủ'), 'thienvuong', (__EN?'Blood Shadow Slash':'Huyết Ảnh Trảm'), { weapon: 'saber' }], [(__EN?'Fire Priest':'Hoả Tế Ti'), 'summonR', (__EN?'Rally the Cultists':'Triệu Giáo Đồ')], [(__EN?'Heavenfire Elder':'Thiên Hoả Trưởng Lão'), 'ngudoc', (__EN?'Inferno Sky Burn':'Liệt Diễm Phần Thiên')], [(__EN?'Sky Blade Patriarch':'Thiên Nhẫn Giáo Chủ'), 'ngudoc']],
    ult: { name: (__EN?'Prairie Wildfire':'Thiên Hoả Liệu Nguyên'), type: 'cloud', r: 3.2, dps: 70, dur: 5, cd: 8, fire: 1, big: 1, title: (__EN?'Fire God of Sky Blade':'Hoả Thần Thiên Nhẫn') } });
  sect({ k: 'vodang', name: (__EN?'Wudang':'Võ Đang'), ch: '武', col: '#4a90d9', col2: '#1b3a66', pw: 1.03, wp: 'sword', fem: [2], motto: (__EN?'Orthodox Taoist school · white-blue sword qi, splash damage':'Đạo gia chính tông · kiếm khí gió trắng xanh, đánh lan'),
    look: LK('#efc8a2', '#161616', 'topknot', '#ffffff'), fxc: '#4fc3f7',
    u: [[(__EN?'Taoist Acolyte':'Đạo Đồng'), 'thienvuong', (__EN?'Tai Chi Fist':'Thái Cực Quyền')], [(__EN?'True Martial Guard':'Chân Vũ Thủ Vệ'), 'thieulam', (__EN?'True Martial Bastion':'Chân Vũ Trấn Thế')], [(__EN?'Sword Page':'Kiếm Đồng'), 'vodang', (__EN?'Sword Qi Torrent':'Kiếm Khí Tung Hoành')], [(__EN?'Talisman Priest':'Phù Lục Đạo Sĩ'), 'conlon', (__EN?'Five Thunders Talisman':'Ngũ Lôi Phù')],
        [(__EN?'Seven Stars Formation Master':'Thất Tiệt Trận Chủ'), 'summonR', (__EN?'True Martial Seven Stars Formation':'Chân Vũ Thất Tiệt Trận'), { proj: 'sword', weapon: 'sword' }], [(__EN?'Wudang Swordsman':'Võ Đang Kiếm Khách'), 'vodang', (__EN?'Tai Chi Sword Intent':'Thái Cực Kiếm Ý')], [(__EN?'Tai Chi Elder':'Thái Cực Đạo Trưởng'), 'caibang', (__EN?'Yin-Yang Tai Chi':'Thái Cực Âm Dương'), { weapon: 'sword' }], [(__EN?'Wudang Grandmaster':'Võ Đang Chưởng Môn'), 'vodang']],
    ult: { name: (__EN?'Ten Thousand Swords Return':'Vạn Kiếm Quy Tông'), type: 'swordrain', r: 3.2, n: 22, mult: 1.05, cd: 7, wind: 1, big: 1, title: (__EN?'Patriarch of Wudang':'Đạo Tổ Tam Phong') } });
  sect({ k: 'conlon', name: (__EN?'Kunlun':'Côn Lôn'), ch: '崑', col: '#00acc1', col2: '#08333b', pw: 1.02, wp: 'talisman', fem: [5], motto: (__EN?'Western-frontier Taoists · thunder magic, chain lightning':'Đạo phái Tây Vực · lôi pháp, sét lan nhiều mục tiêu'),
    look: LK('#eec5a0', '#202020', 'taoist', '#ffeb3b'), fxc: '#40c4ff',
    u: [[(__EN?'Kunlun Disciple':'Côn Lôn Đệ Tử'), 'thienvuong', (__EN?'Thunder Fist':'Lôi Quyền'), { weapon: 'sword' }], [(__EN?'Iron Talisman Guardian':'Thiết Phù Hộ Pháp'), 'thieulam', (__EN?'Mountain-Sealing Talisman':'Trấn Sơn Phù')], [(__EN?'Wind-Thunder Acolyte':'Phong Lôi Đạo Đồng'), 'conlon', (__EN?'Palm Thunder':'Chưởng Tâm Lôi')], [(__EN?'Wind-Riding Swordsman':'Ngự Phong Kiếm Khách'), 'vodang', (__EN?'Wind-Riding Sword':'Ngự Phong Kiếm')],
        [(__EN?'Thunder Talisman Elder':'Lôi Phù Đạo Trưởng'), 'conlon', (__EN?'Five Thunders Strike':'Ngũ Lôi Oanh Đỉnh')], [(__EN?'Crane Priestess':'Tiên Hạc Đạo Cô'), 'summonR', (__EN?'Summon Taoist Soldiers':'Triệu Đạo Binh')], [(__EN?'Thunder Sage':'Lôi Đình Chân Nhân'), 'conlon', (__EN?'Nine Heavens Thunderclap':'Cửu Thiên Lôi Động')], [(__EN?'Kunlun Grandmaster':'Côn Lôn Chưởng Môn'), 'conlon']],
    ult: { name: (__EN?'Nine Heavens Thunder':'Lôi Động Cửu Thiên'), type: 'thunder', r: 2.0, n: 7, mult: 3.4, cd: 7, big: 1, title: (__EN?'Thunder God of Nine Heavens':'Cửu Thiên Lôi Thần') } });
  sect({ k: 'tinhtuc', name: (__EN?'Star Lodge':'Tinh Túc'), ch: '星', col: '#7e57c2', col2: '#1a0f3a', pw: 0.96, wp: 'sword', fem: [3, 6], motto: (__EN?'Western Xia dark sect · star swords from the sky, poison palms':'Tà phái Tây Hạ · tinh kiếm từ trời, độc chưởng'),
    look: LK('#e3c0a8', '#0c0814', 'messy', '#e1bee7'), fxc: '#b388ff',
    u: [[(__EN?'Star Lodge Disciple':'Tinh Túc Đệ Tử'), 'thienvuong', (__EN?'Chi-Dissolving Palm':'Hoá Công Chưởng')], [(__EN?'Mighty Guardian':'Đại Lực Hộ Pháp'), 'thieulam', (__EN?'Star-Absorbing Ward':'Hấp Tinh Trấn')], [(__EN?'Star Sword Acolyte':'Tinh Kiếm Đồ'), 'vodang', (__EN?'Starlight Sword':'Tinh Quang Kiếm')], [(__EN?'Poison Palm Maiden':'Độc Chưởng Nữ'), 'ngudoc', (__EN?'Corpse Rot Poison':'Hủ Thi Độc')],
        [(__EN?'Mesmerist':'Mê Hồn Sư'), 'summonR', (__EN?'Summon Star Acolytes':'Triệu Tinh Đồ')], [(__EN?'Star Net Swordsman':'Tinh La Kiếm Khách'), 'vodang', (__EN?'Star Net Sword Formation':'Tinh La Kiếm Trận')], [(__EN?'Star Lodge Holy Maiden':'Tinh Túc Thánh Nữ'), 'conlon', (__EN?'Star Spirit Thunder':'Tinh Thần Lôi')], [(__EN?'Star Lodge Old Immortal':'Tinh Túc Lão Tiên'), 'vodang']],
    ult: { name: (__EN?'Star Lodge Sword Rain':'Tinh Túc Kiếm Vũ'), type: 'swordrain', r: 3.4, n: 26, mult: 1.0, cd: 7, big: 1, title: (__EN?'Old Freak of Star Lodge':'Tinh Túc Lão Quái') } });
  sect({ k: 'hoason', name: (__EN?'Mount Hua':'Hoa Sơn'), ch: '華', col: '#90a4ae', col2: '#263238', pw: 1.0, wp: 'sword', fem: [3], motto: (__EN?'Five Peaks sword school · precise close-range swordplay':'Ngũ Nhạc kiếm phái · kiếm pháp cận chiến tinh xảo'),
    look: LK('#efc8a2', '#141414', 'topknot', '#eceff1'), fxc: '#80d8ff',
    u: [[(__EN?'Mount Hua Sword Pupil':'Hoa Sơn Kiếm Đồ'), 'thienvuong', (__EN?'Phoenix Arrives':'Hữu Phượng Lai Nghi')], [(__EN?'Sword School Warden':'Kiếm Tông Thủ Vệ'), 'thieulam', (__EN?'Sword Array Guard':'Kiếm Trận Thủ')], [(__EN?'Qi School Disciple':'Khí Tông Đệ Tử'), 'vodang', (__EN?'Purple Mist Sword Qi':'Tử Hà Kiếm Khí')], [(__EN?'Jade Maiden Sword':'Ngọc Nữ Kiếm'), 'duongmon', (__EN?'Jade Maiden Pure Heart':'Ngọc Nữ Tố Tâm'), { proj: 'sword', dt: 'magic' }],
        [(__EN?'Mount Hua Senior Brother':'Hoa Sơn Sư Huynh'), 'summonM', (__EN?'Rally the Juniors':'Hiệu Triệu Sư Đệ')], [(__EN?'Gale Sword':'Cuồng Phong Kiếm'), 'thienvuong', (__EN?'Gale Lightning Blade':'Cuồng Phong Khoái Kiếm')], [(__EN?'Purple Mist Swordsman':'Tử Hà Kiếm Khách'), 'caibang', (__EN?'Purple Mist Divine Art':'Tử Hà Thần Công'), { weapon: 'sword' }], [(__EN?'Hermit Swordmaster':'Phong Thanh Dương'), 'thienvuong']],
    ult: { name: (__EN?'Nine Swords of Dugu':'Độc Cô Cửu Kiếm'), type: 'whirl', r: 3.2, mult: 4.4, cd: 5, sword: 1, big: 1, title: (__EN?'Sword Saint of Mount Hua':'Kiếm Thánh Hoa Sơn') } });
  sect({ k: 'minhgiao', name: (__EN?'Ming Cult':'Minh Giáo'), ch: '明', col: '#ef6c00', col2: '#3e1200', pw: 1.04, wp: 'saber', fem: [5], motto: (__EN?'Holy-fire cult · sacred flames, pillars of fire from above':'Thánh hoả giáo phái · lửa thiêng, cột lửa nện xuống'),
    look: LK('#d9a77c', '#1a0a00', 'nonla', '#ffd54f'), fxc: '#ff9100',
    u: [[(__EN?'Ming Cult Believer':'Minh Giáo Giáo Đồ'), 'thienvuong', (__EN?'Holy Fire Saber':'Thánh Hoả Đao')], [(__EN?'Dharma King Guardian':'Hộ Giáo Pháp Vương'), 'thieulam', (__EN?'Flame Shield':'Hoả Diễm Thuẫn')], [(__EN?'Five Elements Banner Envoy':'Ngũ Hành Kỳ Sứ'), 'conlon', (__EN?'Five Elements Fire Talisman':'Ngũ Hành Hoả Phù')], [(__EN?'Holy Fire Archer':'Thánh Hoả Cung Thủ'), 'duongmon', (__EN?'Fire Arrow':'Hoả Tiễn'), { weapon: 'bow' }],
        [(__EN?'Wandering Sage':'Tán Nhân'), 'summonM', (__EN?'Rally the Believers':'Hiệu Triệu Giáo Đồ')], [(__EN?'Persian Holy Maiden':'Ba Tư Thánh Nữ'), 'ngudoc', (__EN?'Holy Fire Wildfire':'Thánh Hoả Liệu Nguyên'), { proj: 'poison' }], [(__EN?'Envoy of Light':'Quang Minh Hữu Sứ'), 'caibang', (__EN?'Heaven-Earth Great Shift':'Càn Khôn Đại Na Di'), { weapon: 'saber' }], [(__EN?'Ming Cult Leader':'Minh Giáo Giáo Chủ'), 'conlon']],
    ult: { name: (__EN?'Holy Fire Decree':'Thánh Hoả Lệnh'), type: 'thunder', r: 2.2, n: 6, mult: 3.6, cd: 7, fire: 1, big: 1, title: (__EN?'Lord of Light':'Quang Minh Giáo Chủ') } });
  sect({ k: 'tieudao', name: (__EN?'Carefree':'Tiêu Dao'), ch: '逍', col: '#66bb6a', col2: '#1b3d1e', pw: 1.03, wp: 'fan', fem: [1, 4, 6], motto: (__EN?'Hidden mystic school · spreading palm qi, control, summons':'Ẩn môn thần bí · chưởng khí lan, khống chế, triệu hồi'),
    look: LK('#f0cba8', '#ececec', 'topknot', '#fff59d'), fxc: '#b2ff59',
    u: [[(__EN?'Carefree Page':'Tiêu Dao Đồng Tử'), 'thienvuong', (__EN?'Plum-Plucking Hand':'Thiên Sơn Chiết Mai Thủ')], [(__EN?'Wave-Treading Maid':'Lăng Ba Thị Nữ'), 'thieulam', (__EN?'Wave-Treading Steps':'Lăng Ba Vi Bộ')], [(__EN?'Northern Abyss Disciple':'Bắc Minh Đệ Tử'), 'conlon', (__EN?'Northern Abyss Art':'Bắc Minh Thần Công')], [(__EN?'Zither-and-Chess Scholar':'Cầm Kỳ Thư Sĩ'), 'summonR', (__EN?'Summon the Pages':'Triệu Đồng Tử')],
        [(__EN?'Mountain Matriarch':'Thiên Sơn Đồng Lão'), 'ngudoc', (__EN?'Life-and-Death Talisman':'Sinh Tử Phù'), { proj: 'petal' }], [(__EN?'Painting Fairy':'Họa Tiên'), 'duongmon', (__EN?'Divine Brush Strike':'Thần Bút Điểm Huyệt'), { proj: 'petal', dt: 'magic' }], [(__EN?'Jade Lake Lady':'Lý Thu Thuỷ'), 'conlon', (__EN?'White Rainbow Palm':'Bạch Hồng Chưởng')], [(__EN?'Carefree Master':'Tiêu Dao Tử'), 'conlon']],
    ult: { name: (__EN?'Six Yang Palms of Tianshan':'Thiên Sơn Lục Dương Chưởng'), type: 'thunder', r: 2.4, n: 6, mult: 2.6, stun: 1.4, cd: 7, jade: 1, big: 1, title: (__EN?'Carefree Immortal':'Tiêu Dao Thần Tiên') } });
  sect({ k: 'doanthi', name: (__EN?'Duan Clan':'Đoàn Thị'), ch: '段', col: '#fbc02d', col2: '#5d4037', pw: 1.01, wp: 'sword', fem: [4], motto: (__EN?'Dali royal family · piercing finger-sword qi':'Hoàng tộc Đại Lý · chỉ lực kiếm khí bắn xuyên'),
    look: LK('#f0c8a0', '#141010', 'topknot', '#ffffff'), fxc: '#ffd740',
    u: [[(__EN?'Dali Royal Guard':'Đại Lý Thị Vệ'), 'thienvuong', (__EN?'Imperial Saber':'Ngự Tiền Đao'), { weapon: 'saber' }], [(__EN?'Heavenly Dragon Monk':'Thiên Long Tự Tăng'), 'thieulam', (__EN?'Heavenly Dragon Ward':'Thiên Long Trấn'), { weapon: 'staff' }], [(__EN?'One Yang Finger Disciple':'Nhất Dương Chỉ Đệ Tử'), 'duongmon', (__EN?'One Yang Finger':'Nhất Dương Chỉ'), { proj: 'sword', dt: 'magic' }], [(__EN?'Royal Physician':'Hoàng Gia Ngự Y'), 'ngamy', (__EN?'Royal Elixir':'Hoàng Gia Linh Dược')],
        [(__EN?'Dali Princess':'Quận Chúa Đại Lý'), 'summonR', (__EN?'Summon the Guards':'Triệu Thị Vệ')], [(__EN?'Heavenly Dragon Swordsman':'Thiên Long Kiếm Khách'), 'vodang', (__EN?'Heavenly Dragon Sword':'Thiên Long Kiếm')], [(__EN?'Royal Monk Master':'Nhất Đăng Đại Sư'), 'conlon', (__EN?'Innate Qi Art':'Tiên Thiên Công')], [(__EN?'Dali Prince':'Đoàn Dự'), 'duongmon', null, { proj: 'sword', dt: 'magic' }]],
    ult: { name: (__EN?'Six Meridians Divine Sword':'Lục Mạch Thần Kiếm'), type: 'fan', n: 6, sp: 0.16, mult: 4.0, cd: 4, sword: 1, big: 1, title: (__EN?'Heavenly Dragon Emperor':'Thiên Long Hoàng Đế') } });
  // ---- Các phái nhỏ (kiếm hiệp Kim Dung) ----
  sect({ k: 'comoo', name: (__EN?'Ancient Tomb':'Cổ Mộ'), ch: '墓', col: '#eceff1', col2: '#37474f', pw: 0.97, wp: 'sword', fem: [0, 2, 4, 5, 7], motto: (__EN?'Tomb of Zhongnan · Jade Maiden Scripture, venom-needle jade bees':'Mộ cổ Chung Nam · Ngọc Nữ Tâm Kinh, ong ngọc độc châm'),
    look: LK('#f0d0b8', '#0a0a0a', 'longhair', '#b0bec5'), fxc: '#ffe57f',
    u: [[(__EN?'Tomb Maid':'Cổ Mộ Thị Nữ'), 'thienvuong', (__EN?'Heaven-and-Earth Net Hand':'Thiên La Địa Võng Thủ')], [(__EN?'Tomb Keeper':'Thủ Mộ Nhân'), 'thieulam', (__EN?'Dark Iron Ward':'Huyền Thiết Trấn'), { weapon: 'sword' }], [(__EN?'Jade Bee Maiden':'Ngọc Phong Nữ'), 'summonR', (__EN?'Summon the Maids':'Triệu Thị Nữ'), { proj: 'petal' }], [(__EN?'Dark Iron Swordsman':'Huyền Thiết Kiếm Khách'), 'caibang', (__EN?'Dark Iron Greatsword':'Huyền Thiết Trọng Kiếm'), { weapon: 'sword' }],
        [(__EN?'Jade Maiden Sword Fairy':'Ngọc Nữ Kiếm Tiên'), 'vodang', (__EN?'Jade Maiden Pure Heart Sword':'Ngọc Nữ Tố Tâm Kiếm')], [(__EN?'Ice Soul Silver Needle':'Băng Phách Ngân Châm'), 'duongmon', (__EN?'Ice Soul Silver Needle':'Băng Phách Ngân Châm'), { proj: 'dart' }], [(__EN?'One-Armed Swordsman':'Thần Điêu Hiệp'), 'thienvuong', (__EN?'Soul-Shattering Palm':'Ảm Nhiên Tiêu Hồn Chưởng')], [(__EN?'Tomb Maiden':'Tiểu Long Nữ'), 'duongmon', null, { proj: 'petal', dt: 'magic' }]],
    ult: { name: (__EN?'Ten Thousand Jade Bee Stings':'Ngọc Phong Vạn Châm'), type: 'fan', n: 24, sp: 0.07, mult: 1.3, cd: 5, bee: 1, big: 1, title: (__EN?'Ancient Tomb Fairy':'Cổ Mộ Tiên Tử') } });
  sect({ k: 'nhatnguyet', name: (__EN?'Sun Moon Cult':'Nhật Nguyệt Thần Giáo'), ch: '月', col: '#ad1457', col2: '#1a0010', pw: 1.05, wp: 'saber', fem: [4], motto: (__EN?'Blackwood Cliff demon cult · Star-Absorbing Art drains enemies':'Ma giáo Hắc Mộc Nhai · Hấp Tinh Đại Pháp hút máu địch'),
    look: LK('#e0b090', '#0a0005', 'hood', '#ffd54f'), fxc: '#ff4081',
    u: [[(__EN?'Sun Moon Cultist':'Ma Giáo Giáo Đồ'), 'thienvuong', (__EN?'Blackwood Saber':'Hắc Mộc Đao')], [(__EN?'Blackwood Guard':'Hắc Mộc Hộ Vệ'), 'thieulam', (__EN?'Blackwood Ward':'Hắc Mộc Trấn')], [(__EN?'Cult Elder':'Thần Giáo Trưởng Lão'), 'summonM', (__EN?'Rally the Believers':'Hiệu Triệu Giáo Đồ')], [(__EN?'Three-Worm Pill Envoy':'Tam Thi Não Thần Đan Sứ'), 'ngudoc', (__EN?'Three-Worm Poison':'Tam Thi Độc')],
        [(__EN?'Holy Aunt':'Thánh Cô'), 'summonR', (__EN?'Summon Cult Soldiers':'Triệu Thần Giáo Binh'), { weapon: 'fan' }], [(__EN?'Sunflower Assassin':'Quỳ Hoa Sát Thủ'), 'duongmon', (__EN?'Sunflower Needle':'Quỳ Hoa Châm'), { proj: 'dart' }], [(__EN?'Right-Hand Envoy':'Hướng Hữu Sứ'), 'caibang', (__EN?'Sky-Breaking Palm':'Phá Thiên Chưởng'), { weapon: 'saber' }], [(__EN?'Cult Overlord':'Nhậm Ngã Hành'), 'thienvuong']],
    ult: { name: (__EN?'Star-Absorbing Art':'Hấp Tinh Đại Pháp'), type: 'drain', r: 3.2, mult: 2.6, heal: 0.6, cd: 6, big: 1, title: (__EN?'Sun Moon Cult Leader':'Nhật Nguyệt Giáo Chủ') } });
  sect({ k: 'toanchan', name: (__EN?'Quanzhen':'Toàn Chân'), ch: '全', col: '#5c6bc0', col2: '#1a237e', pw: 1.08, wp: 'sword', fem: [5], motto: (__EN?'Taoists of Zhongnan · Big Dipper array, summons Taoists':'Đạo môn Chung Nam · Thiên Cương Bắc Đẩu trận, triệu hồi đạo sĩ'),
    look: LK('#efc8a2', '#1a1a1a', 'taoist', '#ffffff'), fxc: '#8c9eff',
    u: [[(__EN?'Quanzhen Acolyte':'Toàn Chân Đạo Đồng'), 'thienvuong', (__EN?'Quanzhen Swordplay':'Toàn Chân Kiếm Pháp')], [(__EN?'Big Dipper Warden':'Bắc Đẩu Thủ Vệ'), 'thieulam', (__EN?'Big Dipper Ward':'Bắc Đẩu Trấn')], [(__EN?'Big Dipper Array Master':'Thiên Cương Trận Chủ'), 'summonR', (__EN?'Big Dipper Formation':'Thiên Cương Bắc Đẩu Trận'), { proj: 'sword' }], [(__EN?'Youthful Qi Taoist':'Đồng Tử Công Đạo Sĩ'), 'conlon', (__EN?'Youthful Qi Art':'Đồng Tử Công')],
        [(__EN?'Seven Masters Elder':'Thất Tử Đạo Trưởng'), 'summonM', (__EN?'Call of the Seven Masters':'Thất Tử Hiệu Triệu')], [(__EN?'Jade Purity Priestess':'Ngọc Thanh Đạo Cô'), 'ngamy', (__EN?'Jade Purity Pill':'Ngọc Thanh Đan')], [(__EN?'Golden Goose Swordsman':'Kim Nhạn Kiếm Khách'), 'vodang', (__EN?'Golden Goose Art':'Kim Nhạn Công')], [(__EN?'Quanzhen Founder':'Vương Trùng Dương'), 'conlon']],
    ult: { name: (__EN?'Innate Qi Art':'Tiên Thiên Công'), type: 'thunder', r: 2.3, n: 7, mult: 3.0, cd: 7, jade: 1, big: 1, title: (__EN?'Central Divinity':'Trung Thần Thông') } });
  sect({ k: 'bachda', name: (__EN?'White Camel Mountain':'Bạch Đà Sơn'), ch: '駝', col: '#8d6e63', col2: '#1f1410', pw: 0.98, wp: 'stick', fem: [3], motto: (__EN?'Western Venom Ouyang · Toad Stance quakes, venomous snakes':'Tây Độc Âu Dương · Cáp Mô Công chấn địa, rắn độc'),
    look: LK('#d7a77c', '#0a0a0a', 'nonla', '#a5d6a7'), fxc: '#aeea00',
    u: [[(__EN?'White Camel Disciple':'Bạch Đà Đệ Tử'), 'thienvuong', (__EN?'Spirit Snake Fist':'Linh Xà Quyền')], [(__EN?'Snake Pit Guard':'Xà Trận Hộ Vệ'), 'thieulam', (__EN?'Snake Pit Ward':'Xà Trận Trấn')], [(__EN?'Snake Charmer':'Xà Phu'), 'summonR', (__EN?'Summon Snake Pupils':'Triệu Xà Đồ'), { proj: 'poison', dot: 6 }], [(__EN?'Viper Maiden':'Độc Xà Nữ'), 'ngudoc', (__EN?'Snake Venom Mist':'Xà Độc Vụ')],
        [(__EN?'Snake Staff Wielder':'Linh Xà Trượng Khách'), 'thienvuong', (__EN?'Snake Staff Art':'Linh Xà Trượng Pháp')], [(__EN?'White Camel Young Master':'Bạch Đà Thiếu Chủ'), 'summonM', (__EN?'Call the Snake Thralls':'Hiệu Triệu Xà Nô')], [(__EN?'White Camel Elder':'Âu Dương Trưởng Lão'), 'ngudoc', (__EN?'Long-Arm Venom':'Thông Tý Độc')], [(__EN?'Venom Lord of the West':'Âu Dương Phong'), 'thieulam']],
    ult: { name: (__EN?'Toad Stance':'Cáp Mô Công'), type: 'shock', r: 3.6, mult: 3.4, stun: 1.2, cd: 7, toad: 1, big: 1, title: (__EN?'Western Poison King':'Tây Độc') } });
  sect({ k: 'daohoa', name: (__EN?'Peach Blossom Isle':'Đào Hoa Đảo'), ch: '桃', col: '#ec407a', col2: '#3a0a1e', pw: 1.01, wp: 'fan', fem: [1, 4, 6], motto: (__EN?'Eastern Heretic Huang Yaoshi · Falling Petal Sword, Flicking Finger':'Đông Tà Hoàng Dược Sư · Lạc Anh Thần Kiếm, Đạn Chỉ Thần Thông'),
    look: LK('#f0c8a8', '#0c0808', 'topknot', '#ffd1e3'), fxc: '#ff80ab',
    u: [[(__EN?'Peach Blossom Page':'Đào Hoa Đồng Tử'), 'thienvuong', (__EN?'Falling Petal Palm':'Lạc Anh Chưởng')], [(__EN?'Mute Servant':'Á Bộc'), 'thieulam', (__EN?'Peach Blossom Formation':'Đào Hoa Trận')], [(__EN?'Jade Flute Maid':'Ngọc Tiêu Thị Nữ'), 'summonR', (__EN?'Summon the Pages':'Triệu Đồng Tử'), { weapon: 'fan' }], [(__EN?'Flicking Finger Disciple':'Đạn Chỉ Đệ Tử'), 'duongmon', (__EN?'Divine Flicking Finger':'Đạn Chỉ Thần Thông'), { proj: 'dart' }],
        [(__EN?'Sea-Blue Zither Maiden':'Bích Hải Cầm Nữ'), 'conlon', (__EN?'Tide-Rising Melody':'Bích Hải Triều Sinh Khúc')], [(__EN?'Falling Petal Swordsman':'Lạc Anh Kiếm Khách'), 'vodang', (__EN?'Falling Petal Divine Sword':'Lạc Anh Thần Kiếm')], [(__EN?'Island Heiress':'Hoàng Dung'), 'ngamy', (__EN?'Nine-Flower Jade Dew Pill':'Cửu Hoa Ngọc Lộ Hoàn')], [(__EN?'Lord of Peach Blossom Isle':'Hoàng Dược Sư'), 'vodang']],
    ult: { name: (__EN?'Falling Petal Sword Dance':'Lạc Anh Thần Kiếm Vũ'), type: 'swordrain', r: 3.4, n: 24, mult: 1.05, cd: 7, petal: 1, big: 1, title: (__EN?'Eastern Hermit':'Đông Tà') } });
  sect({ k: 'modung', name: (__EN?'Swallow Dock':'Mộ Dung'), ch: '慕', col: '#3949ab', col2: '#0d1240', pw: 1.03, wp: 'sword', fem: [2, 5], motto: (__EN?'Gusu noble clan · Star Shift, turning foes\' moves against them':'Cô Tô thế gia · Đấu Chuyển Tinh Di, lấy đạo người trả lại người'),
    look: LK('#efc8a2', '#101010', 'topknot', '#c5cae9'), fxc: '#82b1ff',
    u: [[(__EN?'Swallow Dock Servant':'Yến Tử Ổ Gia Nhân'), 'thienvuong', (__EN?'Gusu Fist':'Cô Tô Quyền')], [(__EN?'Four Great Retainers':'Tứ Đại Gia Tướng'), 'thieulam', (__EN?'Retainer Formation':'Gia Tướng Trận'), { weapon: 'spear' }], [(__EN?'Lady of the Manor':'Vương Cô Nương'), 'summonR', (__EN?'Summon the Servants':'Triệu Gia Nhân')], [(__EN?'Contrary Retainer':'Bao Bất Đồng'), 'thienvuong', (__EN?'Flying Pigeon Slash':'Phi Cáp Trảm')],
        [(__EN?'Brawler Retainer':'Phong Ba Ác'), 'caibang', (__EN?'Storm Saber':'Phong Ba Đao'), { weapon: 'saber' }], [(__EN?'Disguise Maid':'A Châu'), 'ngamy', (__EN?'Disguise Recovery':'Dịch Dung Hồi Phục')], [(__EN?'Clan Patriarch':'Mộ Dung Bác'), 'conlon', (__EN?'Merging Finger':'Tham Hợp Chỉ')], [(__EN?'Clan Heir':'Mộ Dung Phục'), 'vodang']],
    ult: { name: (__EN?'Star Shift':'Đấu Chuyển Tinh Di'), type: 'drain', r: 3.0, mult: 2.8, heal: 0.4, reflect: 1, cd: 6, big: 1, title: (__EN?'Lord of Swallow Dock':'Cô Tô Mộ Dung') } });
  // ===== 15 PHÁI MỚI (12/2026) =====
  sect({ k: 'khongdong', name: (__EN?'Kongtong':'Không Động'), ch: '崆', col: '#a1673a', col2: '#3b2210', pw: 1.02, wp: 'saber', fem: [4], motto: (__EN?'Northwest school · Seven Injuries Fist, heavy area blows':'Phái Tây Bắc · Thất Thương Quyền đánh lan, thương địch trọng thương'),
    look: LK('#e8b890', '#1a1410', 'topknot', '#ffcc80'), fxc: '#ffb74d',
    u: [[(__EN?'Kongtong Disciple':'Không Động Đệ Tử'), 'thienvuong', (__EN?'Seven Injuries Fist':'Thất Thương Quyền')], [(__EN?'Seven Injuries Guardian':'Thất Thương Hộ Pháp'), 'thieulam', (__EN?'Seven Injuries Ward':'Thất Thương Trấn')], [(__EN?'Stone-Flinging Page':'Phi Thạch Đồng Tử'), 'duongmon', (__EN?'Stone Volley':'Phi Thạch Thuật'), { proj: 'dart' }], [(__EN?'Five Elders Swordsman':'Ngũ Lão Kiếm Khách'), 'vodang', (__EN?'Five Elders Sword':'Ngũ Lão Kiếm')], [(__EN?'Kongtong Heroine':'Không Động Nữ Hiệp'), 'ngamy', (__EN?'Spirit Pill Recovery':'Linh Đan Hồi Phục')], [(__EN?'Heartbreak Boxer':'Thương Tâm Quyền Sư'), 'caibang', (__EN?'Heartbreak Palm':'Thương Tâm Liệt Chưởng')], [(__EN?'Kongtong Elder':'Tông Duy Hiệp'), 'thienvuong', (__EN?'Seven Injuries Chain':'Thất Thương Liên Hoàn')], [(__EN?'Kongtong Grandmaster':'Không Động Chưởng Môn'), 'caibang', null]],
    ult: { name: (__EN?'Seven Injuries Sky Breaker':'Thất Thương Phá Thiên'), type: 'shock', r: 3.4, mult: 3.5, stun: 1.0, cd: 7, big: 1, title: (__EN?'Kongtong Grand Master':'Không Động Tông Sư') } });
  sect({ k: 'thanhthanh', name: (__EN?'Qingcheng':'Thanh Thành'), ch: '青', col: '#43a047', col2: '#1b3d1e', pw: 1.01, wp: 'sword', fem: [3], motto: (__EN?'Sichuan Taoists · Heart-Crushing Palm, swords swift as wind':'Đạo phái Tứ Xuyên · Tồi Tâm Chưởng, kiếm nhanh như gió'),
    look: LK('#efc8a2', '#101010', 'taoist', '#c8e6c9'), fxc: '#69f0ae',
    u: [[(__EN?'Qingcheng Disciple':'Thanh Thành Đệ Tử'), 'thienvuong', (__EN?'Pine Wind Sword':'Tùng Phong Kiếm'), { weapon: 'sword' }], [(__EN?'Four Heroes Guard':'Tứ Tú Hộ Vệ'), 'thieulam', (__EN?'Qingcheng Ward':'Thanh Thành Trấn')], [(__EN?'Heart-Crusher':'Tồi Tâm Chưởng Đồ'), 'conlon', (__EN?'Heart-Crushing Palm':'Tồi Tâm Chưởng')], [(__EN?'Qingcheng Swordswoman':'Thanh Thành Nữ Kiếm'), 'vodang', (__EN?'Pine Wave Sword':'Tùng Đào Kiếm')], [(__EN?'Flying Sword Taoist':'Phi Kiếm Đạo Sĩ'), 'duongmon', (__EN?'Flying Swords':'Phi Kiếm Thuật'), { proj: 'sword', dt: 'magic', weapon: 'sword' }], [(__EN?'Alchemist Taoist':'Đan Dược Đạo Sĩ'), 'ngamy', (__EN?'Qingcheng Elixir':'Thanh Thành Linh Đan')], [(__EN?'Qingcheng Elder':'Hồng Nhân Hùng'), 'caibang', (__EN?'Heart-Crushing Strike':'Tồi Tâm Liệt Chưởng')], [(__EN?'Qingcheng Master':'Dư Thương Hải'), 'vodang', null]],
    ult: { name: (__EN?'Pine Wind Sword Storm':'Tùng Phong Vạn Kiếm'), type: 'swordrain', r: 3.2, n: 20, mult: 1.05, cd: 7, wind: 1, big: 1, title: (__EN?'Qingcheng Sect Leader':'Thanh Thành Chưởng Môn') } });
  sect({ k: 'thaison', name: (__EN?'Mount Tai':'Thái Sơn'), ch: '泰', col: '#8d6e63', col2: '#2b1d16', pw: 1.03, wp: 'sword', fem: [4], motto: (__EN?'Five Peaks sword school · swords heavy as mountains, stunning quakes':'Ngũ Nhạc kiếm phái · kiếm thế nặng như núi, chấn đất làm choáng'),
    look: LK('#e3b48c', '#1a1a1a', 'topknot', '#ffe0b2'), fxc: '#ffcc80',
    u: [[(__EN?'Mount Tai Sword Pupil':'Thái Sơn Kiếm Đồ'), 'thienvuong', (__EN?'Taishan Eighteen Coils':'Thái Sơn Thập Bát Bàn'), { weapon: 'sword' }], [(__EN?'Jade Emperor Peak Guard':'Ngọc Hoàng Đỉnh Thủ Vệ'), 'thieulam', (__EN?'Boulder Ward':'Bàn Thạch Trấn')], [(__EN?'Mount Tai Archer':'Thái Sơn Cung Thủ'), 'duongmon', (__EN?'Rockfall Arrow':'Lạc Thạch Tiễn'), { proj: 'dart', weapon: 'bow' }], [(__EN?'Eastern Peak Swordsman':'Đông Nhạc Kiếm Khách'), 'vodang', (__EN?'Great Wind Sword':'Đại Phong Kiếm')], [(__EN?'Mount Tai Healer':'Thái Sơn Nữ Y'), 'ngamy', (__EN?'Pine Spirit Renewal':'Tùng Linh Hồi Xuân')], [(__EN?'Heaven Gate Taoist':'Thiên Môn Đạo Nhân'), 'conlon', (__EN?'Heaven Gate Thunder':'Thiên Môn Lôi'), { weapon: 'talisman' }], [(__EN?'Mount Tai Elder':'Ngọc Cơ Tử'), 'caibang', (__EN?'Mountain Crush':'Thái Sơn Áp Đỉnh'), { weapon: 'sword' }], [(__EN?'True Master Tianmen':'Thiên Môn Chân Nhân'), 'thieulam', null]],
    ult: { name: (__EN?'Peerless of the Five Peaks':'Ngũ Nhạc Độc Tôn'), type: 'shock', r: 3.6, mult: 3.6, stun: 1.4, cd: 7, big: 1, title: (__EN?'Emperor of the Eastern Peak':'Đông Nhạc Đại Đế') } });
  sect({ k: 'hangson', name: (__EN?'Mount Heng':'Hằng Sơn'), ch: '恆', col: '#b39ddb', col2: '#311b92', pw: 0.98, wp: 'sword', fem: [0,  1,  2,  3,  4,  5,  6,  7], motto: (__EN?'Nuns of the Northern Peak · defensive sword arrays, healing allies':'Ni cô Bắc Nhạc · kiếm trận phòng thủ, hồi máu đồng môn'),
    look: LK('#f3d0b0', '#101010', 'bald', '#ede7f6'), fxc: '#e1bee7',
    u: [[(__EN?'Mount Heng Little Nun':'Tiểu Ni Cô Hằng Sơn'), 'thienvuong', (__EN?'Mount Heng Swordplay':'Hằng Sơn Kiếm Pháp'), { weapon: 'sword' }], [(__EN?'Mount Heng Guardian Nun':'Hộ Pháp Nữ Ni Hằng Sơn'), 'thieulam', (__EN?'Mercy Ward':'Từ Bi Trấn')], [(__EN?'Gentle Nun':'Nghi Lâm'), 'ngamy', (__EN?'Heavenly Fragrance Balm':'Thiên Hương Đoạn Tục Cao')], [(__EN?'Mount Heng Swordswoman':'Hằng Sơn Kiếm Nữ'), 'vodang', (__EN?'Myriad Flower Sword':'Vạn Hoa Kiếm')], [(__EN?'Pure Heart Nun':'Tịnh Tâm Ni Cô'), 'ngamy', (__EN?'White Cloud Pill':'Bạch Vân Hùng Đởm Hoàn')], [(__EN?'Whisk Nun':'Phất Trần Ni Cô'), 'duongmon', (__EN?'Whisk Needles':'Phất Trần Phi Châm'), { proj: 'petal', dt: 'magic' }], [(__EN?'Fierce Abbess':'Định Dật Sư Thái'), 'caibang', (__EN?'Dingyi Sword':'Định Dật Kiếm'), { weapon: 'sword' }], [(__EN?'Serene Abbess':'Định Nhàn Sư Thái'), 'ngamy', null]],
    ult: { name: (__EN?'Mount Heng Mercy Ferry':'Hằng Sơn Từ Hàng'), type: 'massheal', r: 4.4, amt: 280, cd: 8, dmgmult: 2.4, big: 1, title: (__EN?'Mount Heng Head of Sect':'Hằng Sơn Chưởng Môn') } });
  sect({ k: 'hanhson', name: (__EN?'Southern Peak':'Hành Sơn'), ch: '衡', col: '#7cb342', col2: '#22370f', pw: 1.02, wp: 'fan', fem: [3], motto: (__EN?'Five Peaks sword school · swords to the music, piercing hidden blades':'Ngũ Nhạc kiếm phái · kiếm theo tiếng đàn, ám kiếm xuyên hàng'),
    look: LK('#efc39e', '#151515', 'topknot', '#dcedc8'), fxc: '#ccff90',
    u: [[(__EN?'Southern Peak Sword Pupil':'Hành Sơn Kiếm Đồ'), 'thienvuong', (__EN?'Returning Wind Geese':'Hồi Phong Lạc Nhạn'), { weapon: 'sword' }], [(__EN?'Wild Goose Guard':'Hồi Nhạn Thủ Vệ'), 'thieulam', (__EN?'Goose Return Ward':'Nhạn Hồi Trấn')], [(__EN?'Fiddle Swordsman':'Hồ Cầm Kiếm Sĩ'), 'conlon', (__EN?'Night Rain on the Xiao':'Tiêu Tương Dạ Vũ')], [(__EN?'Southern Peak Heroine':'Hành Sơn Nữ Hiệp'), 'duongmon', (__EN?'Hidden Shooting Stars':'Ám Kiếm Phi Tinh'), { proj: 'sword', dt: 'magic', weapon: 'sword' }], [(__EN?'Retired Sword Master':'Lưu Chính Phong'), 'ngamy', (__EN?'Song of the Proud Wanderer':'Tiếu Ngạo Giang Hồ Khúc')], [(__EN?'Cult Zither Elder':'Khúc Dương'), 'vodang', (__EN?'Seven-String Sword':'Thất Huyền Kiếm')], [(__EN?'Southern Peak Swordsman':'Hành Sơn Kiếm Khách'), 'caibang', (__EN?'Shifting Sword':'Bách Biến Kiếm'), { weapon: 'sword' }], [(__EN?'Fiddle Master':'Mạc Đại Tiên Sinh'), 'duongmon', null, { proj: 'sword', dt: 'magic' }]],
    ult: { name: (__EN?'Hundred Phantom Swords':'Bách Biến Thiên Huyễn Kiếm'), type: 'fan', n: 16, sp: 0.09, mult: 1.5, cd: 5, sword: 1, big: 1, title: (__EN?'Southern Peak Sect Leader':'Hành Sơn Chưởng Môn') } });
  sect({ k: 'tungson', name: (__EN?'Mount Song':'Tung Sơn'), ch: '嵩', col: '#4f6b7a', col2: '#102027', pw: 1.04, wp: 'sword', fem: [], motto: (__EN?'Leader of the Five Peaks · Frozen Qi that slows and chills foes':'Minh chủ Ngũ Nhạc · Hàn Băng Chân Khí làm chậm và đóng băng địch'),
    look: LK('#e3b48c', '#0a0a0a', 'topknot', '#b3e5fc'), fxc: '#80d8ff',
    u: [[(__EN?'Mount Song Sword Pupil':'Tung Sơn Kiếm Đồ'), 'thienvuong', (__EN?'Songyang Sword':'Tung Dương Kiếm'), { weapon: 'sword' }], [(__EN?'Thirteen Guardians':'Thập Tam Thái Bảo'), 'thieulam', (__EN?'Frost Ward':'Hàn Băng Trấn')], [(__EN?'Great Songyang Disciple':'Đại Tung Dương Đệ Tử'), 'conlon', (__EN?'Great Songyang Palm':'Đại Tung Dương Chưởng')], [(__EN?'Ice Blade Warden':'Băng Kiếm Thủ'), 'vodang', (__EN?'Frost Sword Qi':'Hàn Băng Kiếm Khí')], [(__EN?'Flying Sword Guardian':'Phi Kiếm Thái Bảo'), 'duongmon', (__EN?'Frost Star Blades':'Hàn Tinh Phi Kiếm'), { proj: 'sword', dt: 'magic', weapon: 'sword' }], [(__EN?'Mount Song Physician':'Tung Sơn Y Sư'), 'ngamy', (__EN?'Shaoshi Remedy':'Thiếu Thất Linh Dược')], [(__EN?'Song Peak Elder':'Đinh Miễn'), 'caibang', (__EN?'Pagoda Lift Palm':'Thác Tháp Thủ')], [(__EN?'Alliance Overlord':'Tả Lãnh Thiền'), 'vodang', null]],
    ult: { name: (__EN?'Frozen True Qi':'Hàn Băng Chân Khí'), type: 'swordrain', r: 3.4, n: 22, mult: 1.05, cd: 7, slow: 1, big: 1, title: (__EN?'Five Peaks Alliance Leader':'Ngũ Nhạc Minh Chủ') } });
  sect({ k: 'thietchuong', name: (__EN?'Iron Palm Gang':'Thiết Chưởng Bang'), ch: '鐵', col: '#9e9d24', col2: '#2a2a06', pw: 1.03, wp: 'axe', fem: [4], motto: (__EN?'Hunan gang · crushing iron palms, iron dragons piercing the ranks':'Bang hội Hồ Nam · thiết chưởng nặng nề, rồng sắt xuyên hàng'),
    look: LK('#d9a77c', '#1a1410', 'bandana', '#e6ee9c'), fxc: '#ffd740',
    u: [[(__EN?'Iron Palm Thug':'Thiết Chưởng Bang Chúng'), 'thienvuong', (__EN?'Iron Sand Palm':'Thiết Sa Chưởng')], [(__EN?'Iron Back Guard':'Thiết Bối Hộ Vệ'), 'thieulam', (__EN?'Iron Shirt':'Thiết Bố Sam'), { weapon: 'shield' }], [(__EN?'Iron Palm Boss':'Thiết Chưởng Đầu Mục'), 'caibang', (__EN?'Mountain-Splitting Palm':'Thiết Chưởng Khai Sơn')], [(__EN?'Knife Thrower':'Phi Đao Bang Chúng'), 'duongmon', (__EN?'Iron Dart Throw':'Thiết Tiêu Phi Đao'), { proj: 'dart' }], [(__EN?'Iron Palm Heroine':'Thiết Chưởng Nữ Hiệp'), 'ngamy', (__EN?'Wound Salve':'Kim Sang Dược')], [(__EN?'Powder Master':'Hỏa Dược Sư'), 'ngudoc', (__EN?'Black Powder Smoke':'Hắc Hỏa Vụ')], [(__EN?'Iron Palm Elder':'Cừu Thiên Xích'), 'caibang', (__EN?'Iron Palm Barrage':'Thiết Chưởng Liên Hoàn')], [(__EN?'Iron Palm Grandmaster':'Cừu Thiên Nhận'), 'caibang', null]],
    ult: { name: (__EN?'Iron Palm Over Water':'Thiết Chưởng Thủy Thượng Phiêu'), type: 'dragon', n: 5, spread: 1.0, len: 10, w: 1.1, mult: 3.0, cd: 8, big: 1, title: (__EN?'Iron Palm Chief':'Thiết Chưởng Bang Chủ') } });
  sect({ k: 'huyetdao', name: (__EN?'Blood Saber Sect':'Huyết Đao Môn'), ch: '血', col: '#d32f2f', col2: '#3e0000', pw: 1.04, wp: 'saber', fem: [], motto: (__EN?'Tibetan dark sect · whirling blood sabers, massive damage':'Tà phái Tây Tạng · huyết đao chém xoáy, sát thương cực lớn'),
    look: LK('#d9a77c', null, 'bald', '#ff8a80'), fxc: '#ff1744',
    u: [[(__EN?'Blood Saber Monk':'Huyết Đao Tăng'), 'thienvuong', (__EN?'Blood Saber Slash':'Huyết Đao Trảm')], [(__EN?'Blood Armor Guardian':'Huyết Giáp Hộ Pháp'), 'thieulam', (__EN?'Blood Ward':'Huyết Sát Trấn')], [(__EN?'Blood Shadow Blade':'Huyết Ảnh Đao Khách'), 'caibang', (__EN?'Blood Shadow Cleave':'Huyết Ảnh Liệt Đao'), { weapon: 'saber' }], [(__EN?'Knife Lama':'Phi Đao Lạt Ma'), 'duongmon', (__EN?'Blood Knives':'Huyết Phi Đao'), { proj: 'dart' }], [(__EN?'Poison Lama':'Huyết Độc Lạt Ma'), 'ngudoc', (__EN?'Blood Poison Mist':'Huyết Độc Vụ')], [(__EN?'Divine Monk Guardian':'Thần Tăng Hộ Pháp'), 'conlon', (__EN?'Dragon-Elephant Thunder':'Long Tượng Lôi')], [(__EN?'Blood Saber Disciple':'Thiện Dũng'), 'thienvuong', (__EN?'Blood Saber Combo':'Huyết Đao Liên Trảm')], [(__EN?'Blood Saber Patriarch':'Huyết Đao Lão Tổ'), 'thienvuong', null]],
    ult: { name: (__EN?'Great Blood Saber Art':'Huyết Đao Đại Pháp'), type: 'whirl', r: 3.3, mult: 4.2, cd: 5, big: 1, title: (__EN?'Blood Saber Demon Lord':'Huyết Đao Ma Tôn') } });
  sect({ k: 'linhthuu', name: (__EN?'Lingjiu Palace':'Linh Thứu Cung'), ch: '鷲', col: '#4fc3f7', col2: '#01579b', pw: 1.0, wp: 'sword', fem: [0,  1,  2,  3,  4,  5,  6], motto: (__EN?'Palace of Mount Tian · icy talismans that stun, four sword maidens':'Cung điện Thiên Sơn · băng phù khống chế, tứ kiếm nữ'),
    look: LK('#f6d5bd', '#0a0a0a', 'longhair', '#e1f5fe'), fxc: '#80d8ff',
    u: [[(__EN?'Nine Heavens Swordmaid':'Cửu Thiên Kiếm Nữ'), 'thienvuong', (__EN?'Tianshan Swordplay':'Thiên Sơn Kiếm Pháp'), { weapon: 'sword' }], [(__EN?'Plum Sword':'Mai Kiếm'), 'thieulam', (__EN?'Plum Blossom Ward':'Mai Hoa Trấn'), { weapon: 'sword' }], [(__EN?'Orchid Sword':'Lan Kiếm'), 'duongmon', (__EN?'Ice Soul Needles':'Băng Phách Phi Châm'), { proj: 'dart', dt: 'magic' }], [(__EN?'Bamboo Sword':'Trúc Kiếm'), 'vodang', (__EN?'Bamboo Leaf Sword':'Trúc Diệp Kiếm')], [(__EN?'Chrysanthemum Sword':'Cúc Kiếm'), 'ngamy', (__EN?'Snow Lotus Elixir':'Tuyết Liên Linh Dược')], [(__EN?'Talisman Maiden':'Phù Mẫn Nghi'), 'conlon', (__EN?'Frost Talisman':'Hàn Băng Phù')], [(__EN?'Palace Matron':'Dư Bà Bà'), 'caibang', (__EN?'Plum-Plucking Strike':'Thiên Sơn Chiết Mai'), { weapon: 'sword' }], [(__EN?'Monk Heir of Lingjiu':'Hư Trúc'), 'conlon', null]],
    ult: { name: (__EN?'Tianshan Ice Talismans':'Thiên Sơn Băng Phù'), type: 'thunder', r: 2.2, n: 7, mult: 3.0, stun: 1.2, cd: 7, jade: 1, big: 1, title: (__EN?'Lord of Lingjiu Palace':'Linh Thứu Cung Chủ') } });
  sect({ k: 'thanlong', name: (__EN?'Divine Dragon Cult':'Thần Long Giáo'), ch: '龍', col: '#2e7d32', col2: '#0b2e0f', pw: 1.03, wp: 'claw', fem: [4], motto: (__EN?'Dragon Island cult · venom snakes, five dragon palms through the ranks':'Đảo Thần Long · rắn độc, ngũ long chưởng xuyên hàng'),
    look: LK('#d9a77c', '#0a0a0a', 'headdress', '#b9f6ca'), fxc: '#76ff03',
    u: [[(__EN?'Dragon Cultist':'Thần Long Giáo Đồ'), 'thienvuong', (__EN?'Snake Fist':'Xà Quyền')], [(__EN?'Red Dragon Guard':'Xích Long Môn Vệ'), 'thieulam', (__EN?'Dragon Scale Ward':'Long Lân Trấn')], [(__EN?'Black Dragon Envoy':'Hắc Long Sứ'), 'ngudoc', (__EN?'Black Dragon Venom':'Hắc Long Độc Vụ')], [(__EN?'Green Dragon Swordsman':'Thanh Long Kiếm Sĩ'), 'vodang', (__EN?'Green Dragon Sword':'Thanh Long Kiếm')], [(__EN?'Dragon Maiden':'Long Nữ'), 'ngamy', (__EN?'Realgar Antidote':'Hùng Hoàng Giải Độc')], [(__EN?'White Dragon Envoy':'Bạch Long Sứ'), 'duongmon', (__EN?'White Dragon Needles':'Bạch Long Phi Châm'), { proj: 'poison', dt: 'magic', dot: 6 }], [(__EN?'Dragon Cult Strategist':'Lục Cao Hiên'), 'caibang', (__EN?'Dragon Claw Hand':'Long Trảo Thủ')], [(__EN?'Dragon Cult Master':'Hồng An Thông'), 'caibang', null]],
    ult: { name: (__EN?'Five Dragons Emerge':'Ngũ Long Xuất Động'), type: 'dragon', n: 5, spread: 1.2, len: 10, w: 1.0, mult: 2.6, cd: 8, big: 1, title: (__EN?'Divine Dragon Cult Leader':'Thần Long Giáo Chủ') } });
  sect({ k: 'camyve', name: (__EN?'Embroidered Guard':'Cẩm Y Vệ'), ch: '錦', col: '#e53935', col2: '#1a237e', pw: 1.02, wp: 'saber', fem: [], motto: (__EN?'Imperial secret police · spring sabers, repeating crossbows':'Cấm quân triều đình · tú xuân đao, nỏ liên châu bắn như mưa'),
    look: LK('#e3b48c', '#0a0a0a', 'plume', '#ffd54f'), fxc: '#ffd740',
    u: [[(__EN?'Embroidered Lieutenant':'Cẩm Y Phó Úy'), 'thienvuong', (__EN?'Spring Blade':'Tú Xuân Đao')], [(__EN?'Armored Imperial Guard':'Thiết Giáp Cấm Quân'), 'thieulam', (__EN?'Imperial Shield':'Ngự Tiền Thuẫn')], [(__EN?'Repeating Crossbowman':'Liên Nỏ Thủ'), 'duongmon', (__EN?'Repeating Crossbow':'Liên Châu Nỏ'), { proj: 'dart' }], [(__EN?'Embroidered Centurion':'Cẩm Y Bách Hộ'), 'caibang', (__EN?'Flying Fish Slash':'Phi Ngư Trảm')], [(__EN?'Imperial Physician':'Ngự Y'), 'ngamy', (__EN?'Palace Remedy':'Cung Đình Linh Dược')], [(__EN?'Firearms Corps':'Hỏa Khí Doanh'), 'conlon', (__EN?'Fire Lance':'Hỏa Mai Thương')], [(__EN?'Embroidered Commander':'Cẩm Y Thiên Hộ'), 'thienvuong', (__EN?'Spring Blade Combo':'Tú Xuân Liên Trảm')], [(__EN?'Embroidered Guard Commander':'Cẩm Y Chỉ Huy Sứ'), 'duongmon', null]],
    ult: { name: (__EN?'Volley of Ten Thousand Bolts':'Vạn Tiễn Tề Phát'), type: 'fan', n: 22, sp: 0.075, mult: 1.35, cd: 5, big: 1, title: (__EN?'Grand Commander':'Đại Đô Đốc') } });
  sect({ k: 'phichlich', name: (__EN?'Thunderbolt Hall':'Phích Lịch Đường'), ch: '霹', col: '#ff6f00', col2: '#3e2723', pw: 1.03, wp: 'dart', fem: [3], motto: (__EN?'Jiangnan clan · exploding powder, pillars of fire from the sky':'Thế gia Giang Nam · hỏa dược nổ tung, cột lửa giáng xuống'),
    look: LK('#e3b48c', '#1a1410', 'bandana', '#ffcc80'), fxc: '#ffab40',
    u: [[(__EN?'Thunderbolt Disciple':'Phích Lịch Đệ Tử'), 'thienvuong', (__EN?'Thunderbolt Fist':'Phích Lịch Quyền')], [(__EN?'Fire Armor Guard':'Hỏa Giáp Hộ Vệ'), 'thieulam', (__EN?'Fire Shield Ward':'Hỏa Thuẫn Trấn'), { weapon: 'shield' }], [(__EN?'Bomb Thrower':'Phích Lịch Đạn Thủ'), 'ngudoc', (__EN?'Thunderbolt Bombs':'Phích Lịch Đạn')], [(__EN?'Thunderfire Maiden':'Lôi Hỏa Nữ'), 'conlon', (__EN?'Thunderfire Shot':'Lôi Hỏa Đạn')], [(__EN?'Powder Elder':'Hỏa Dược Lão Sư'), 'duongmon', (__EN?'Flaming Darts':'Phi Hỏa Tiêu'), { proj: 'dart' }], [(__EN?'Thunderbolt Medic':'Phích Lịch Y Giả'), 'ngamy', (__EN?'Fire Spirit Pill':'Hỏa Linh Đan')], [(__EN?'Thunder Elder':'Lôi Chấn Thiên'), 'caibang', (__EN?'Thunderbolt Palm':'Phích Lịch Chưởng')], [(__EN?'Thunderbolt Hall Master':'Phích Lịch Đường Chủ'), 'conlon', null]],
    ult: { name: (__EN?'Heavenly Firestorm':'Thiên Lôi Hỏa Vũ'), type: 'thunder', r: 2.4, n: 8, mult: 3.2, cd: 7, fire: 1, big: 1, title: (__EN?'Fire-Thunder Grandmaster':'Hỏa Lôi Tông Sư') } });
  sect({ k: 'duocvuong', name: (__EN?'Medicine King Valley':'Dược Vương Cốc'), ch: '藥', col: '#9ccc65', col2: '#33691e', pw: 0.99, wp: 'fan', fem: [2,  4,  6], motto: (__EN?'Valley of divine healers · heals friends, poisons foes':'Thung lũng thần y · vừa cứu đồng môn vừa hạ độc địch'),
    look: LK('#efc39e', '#151515', 'topknot', '#f1f8e9'), fxc: '#ccff90',
    u: [[(__EN?'Herb Boy':'Dược Đồng'), 'thienvuong', (__EN?'Herb Hoe Sweep':'Dược Sừ Quét'), { weapon: 'stick' }], [(__EN?'Valley Keeper':'Thủ Cốc Nhân'), 'thieulam', (__EN?'Hundred Herbs Ward':'Bách Thảo Trấn')], [(__EN?'Herb Gatherer':'Hái Thuốc Nữ'), 'ngamy', (__EN?'Hundred Herbs Renewal':'Bách Thảo Hồi Xuân')], [(__EN?'Poison Hand Apothecary':'Độc Thủ Dược Sư'), 'ngudoc', (__EN?'Seven-Heart Begonia':'Thất Tâm Hải Đường')], [(__EN?'Divine Physician':'Thần Y Nữ'), 'ngamy', (__EN?'Golden Needle Therapy':'Kim Châm Độ Huyệt')], [(__EN?'Acupuncturist':'Châm Cứu Sư'), 'duongmon', (__EN?'Silver Needle Strike':'Ngân Châm Điểm Huyệt'), { proj: 'dart', dt: 'magic' }], [(__EN?'Poison Herbalist':'Trình Linh Tố'), 'ngudoc', (__EN?'Jade Blood Poison':'Bích Huyết Độc')], [(__EN?'Medicine King':'Dược Vương'), 'ngamy', null]],
    ult: { name: (__EN?'Return from Death':'Cải Tử Hoàn Sinh'), type: 'massheal', r: 4.6, amt: 320, cd: 8, dmgmult: 2.2, big: 1, title: (__EN?'Divine Healer Under Heaven':'Thần Y Thiên Hạ') } });
  sect({ k: 'dihoa', name: 'Di Hoa Cung', ch: '移', col: '#ce93d8', col2: '#4a148c', pw: 1.02, wp: 'fan', fem: [0,  1,  2,  3,  4,  5,  6,  7], motto: (__EN?'Palace of flowers · Bright Jade Art, petal swords that slow foes':'Cung điện hoa · Minh Ngọc Công, mưa hoa kiếm khí làm chậm địch'),
    look: LK('#f6d5bd', '#0a0a0a', 'longhair', '#f3e5f5'), fxc: '#ea80fc',
    u: [[(__EN?'Yihua Maid':'Di Hoa Cung Nữ'), 'thienvuong', (__EN?'Flower Rain Palm':'Hoa Vũ Chưởng'), { weapon: 'sword' }], [(__EN?'Palace Guardswoman':'Hộ Cung Nữ Vệ'), 'thieulam', (__EN?'Flower Shield Ward':'Hoa Thuẫn Trấn')], [(__EN?'Flower Needle Maiden':'Hoa Nữ Phi Châm'), 'duongmon', (__EN?'Flower Needles':'Hoa Châm'), { proj: 'petal', dt: 'magic' }], [(__EN?'Bright Jade Swordswoman':'Minh Ngọc Kiếm Nữ'), 'vodang', (__EN?'Bright Jade Sword':'Minh Ngọc Kiếm')], [(__EN?'Flower Healer':'Hoa Y Nữ'), 'ngamy', (__EN?'Hundred Flowers Renewal':'Bách Hoa Hồi Xuân')], [(__EN?'Ice Flower Fairy':'Băng Hoa Tiên'), 'conlon', (__EN?'Ice Flower Thunder':'Băng Hoa Lôi')], [(__EN?'Palace Younger Mistress':'Liên Tinh'), 'vodang', (__EN?'Flower-Shifting Jade':'Di Hoa Tiếp Ngọc')], [(__EN?'Palace Elder Mistress':'Yêu Nguyệt'), 'vodang', null]],
    ult: { name: (__EN?'Bright Jade Art':'Minh Ngọc Công'), type: 'swordrain', r: 3.4, n: 24, mult: 1.0, cd: 7, petal: 1, slow: 1, big: 1, title: (__EN?'Lady of Yihua Palace':'Di Hoa Cung Chủ') } });
  sect({ k: 'bachlien', name: (__EN?'White Lotus Cult':'Bạch Liên Giáo'), ch: '蓮', col: '#eeeeee', col2: '#bf360c', pw: 1.03, wp: 'talisman', fem: [2,  5,  7], motto: (__EN?'Folk cult · fiery lotus sorcery, burning clouds over wide areas':'Giáo phái dân gian · phép sen lửa, mây lửa thiêu đốt diện rộng'),
    look: LK('#e3b48c', '#0a0a0a', 'hood', '#ff8a65'), fxc: '#ff6e40',
    u: [[(__EN?'White Lotus Believer':'Bạch Liên Tín Đồ'), 'thienvuong', (__EN?'Lotus Saber':'Liên Hoa Đao'), { weapon: 'saber' }], [(__EN?'Yellow Scarf Strongman':'Hoàng Cân Lực Sĩ'), 'thieulam', (__EN?'Diamond Lotus Ward':'Kim Cương Liên Trấn')], [(__EN?'Red Lantern Girl':'Hồng Đăng Chiếu'), 'ngudoc', (__EN?'Red Lantern Fire':'Hồng Đăng Hỏa')], [(__EN?'Talisman Sorcerer':'Phù Thủy Đạo Nhân'), 'conlon', (__EN?'Lotus Fire Talisman':'Liên Hoa Hỏa Phù')], [(__EN?'Lotus Envoy':'Liên Hoa Sứ'), 'ngamy', (__EN?'White Lotus Renewal':'Bạch Liên Hồi Xuân')], [(__EN?'Holy Mother\'s Disciple':'Thánh Mẫu Nữ Đồ'), 'duongmon', (__EN?'Lotus Leaf Needles':'Liên Diệp Phi Châm'), { proj: 'petal', dt: 'magic' }], [(__EN?'White Lotus Archmage':'Bạch Liên Đại Pháp Sư'), 'conlon', (__EN?'Five Fires Talisman':'Ngũ Hỏa Thần Phù')], [(__EN?'Holy Mother of White Lotus':'Bạch Liên Thánh Mẫu'), 'ngudoc', null]],
    ult: { name: (__EN?'Red Lotus Karmic Fire':'Hồng Liên Nghiệp Hỏa'), type: 'cloud', r: 3.3, dps: 75, dur: 5, cd: 8, fire: 1, big: 1, title: (__EN?'Eternal Mother':'Vô Sinh Lão Mẫu') } });
  // ---- NHÂN VẬT CHÍNH: linh vật ra trận, mạnh dần theo đợt, nâng được 5 cấp ----
  var HEROES = {
    bachy: { name: (__EN?'White-Robed Fairy':'Bạch Y Tiên Nữ'), arch: 'ngamy', hp: 360, dmg: 15, cd: 1.0, range: 4.2, spd: 2.6, dt: 'magic', proj: 'petal', heal: 38, fxc: '#9fd3ff',
      skill: { name: (__EN?'Ice Lotus Salvation':'Băng Liên Phổ Độ'), type: 'massheal', r: 4.0, amt: 90, cd: 7, dmgmult: 2, big: 1 } },
    honglien: { name: (__EN?'Red Lotus Sword Maiden':'Hồng Liên Kiếm Cơ'), arch: 'thienvuong', hp: 620, dmg: 21, cd: 0.8, range: 1.0, spd: 3.0, melee: true, dt: 'phys', fxc: '#ff5252',
      skill: { name: (__EN?'Red Lotus Twin Sword Dance':'Hồng Liên Song Kiếm Vũ'), type: 'whirl', r: 2.6, mult: 3.0, cd: 5, sword: 1, big: 1 } },
    thanhlong: { name: (__EN?'Azure Dragon Swordsman':'Thanh Long Kiếm Khách'), arch: 'vodang', hp: 400, dmg: 24, cd: 1.2, range: 4.4, spd: 2.6, dt: 'magic', proj: 'sword', splash: 1.0, fxc: '#64ffda',
      skill: { name: (__EN?'Azure Dragon Sword Formation':'Thanh Long Kiếm Trận'), type: 'swordrain', r: 3.0, n: 16, mult: 1.1, cd: 6, wind: 1, big: 1 } },
    kimgiap: { name: (__EN?'Golden-Armored General':'Kim Giáp Thiên Tướng'), arch: 'thieulam', hp: 820, dmg: 18, cd: 1.0, range: 1.1, spd: 2.4, melee: true, dt: 'phys', armor: 0.25, fxc: '#ffd740',
      skill: { name: (__EN?'Celestial General\'s Rout':'Thiên Tướng Phá Quân'), type: 'shock', r: 3.0, mult: 2.8, stun: 1.4, cd: 6, big: 1 } }
  };
  for (var hk in HEROES) { var H = HEROES[hk]; H.cost = 60; H.hero = true; H.sect = 'hero'; H.col = H.fxc; H.col2 = '#2a1a10'; H.ch = '主'; H.role = (__EN?'Hero · grows stronger every wave':'Nhân vật chính · mạnh dần mỗi đợt'); H.up = { name: H.name + (__EN?' · Peerless':' · Tuyệt Thế') }; H.ult = true; UNITS['hero_' + hk] = H; }
  var UNIT_ORDER = Object.keys(UNITS).filter(function (k) { return !UNITS[k].hero; });

  // ---- Giặc (quái theo đợt) ----
  var CREEPS = {
    sontac:  { name: (__EN?'Yellow Turban Rebel':'Giặc Khăn Vàng'), hp: 70, dmg: 7, cd: 1.0, range: 0.9, spd: 1.4, bounty: 2, leak: 1, col: '#8d6e63', size: 1 },
    soi:     { name: (__EN?'Mongol War Hound':'Chiến Khuyển Mông Nguyên'), hp: 45, dmg: 5, cd: 0.8, range: 0.8, spd: 2.5, bounty: 1, leak: 1, col: '#9e9e9e', size: 0.9, beast: true },
    cungtac: { name: (__EN?'Yellow Turban Archer':'Cung Thủ Khăn Vàng'), hp: 52, dmg: 8, cd: 1.3, range: 3.4, spd: 1.3, bounty: 2, leak: 1, col: '#6d4c41', size: 1, ranged: true },
    thietgiap:{ name: (__EN?'Mongol Iron Cavalry':'Thiết Kỵ Mông Nguyên'), hp: 135, dmg: 9, cd: 1.2, range: 0.9, spd: 1.0, bounty: 3, leak: 2, col: '#607d8b', size: 1.15, armor: 0.45 },
    yeuho:   { name: (__EN?'Demon Fox':'Yêu Hồ'), hp: 85, dmg: 10, cd: 0.9, range: 0.9, spd: 1.9, bounty: 3, leak: 1, col: '#ff7043', size: 0.95, mres: 0.45, beast: true },
    hovuong: { name: (__EN?'Tiger King':'Hổ Vương'), hp: 1300, dmg: 38, cd: 1.4, range: 1.2, spd: 1.1, bounty: 30, leak: 5, col: '#ff9800', size: 2.0, boss: true, beast: true },
    trai_chu:{ name: (__EN?'Yellow Turban Warlord':'Hoàng Cân Đại Soái'), hp: 1500, dmg: 42, cd: 1.3, range: 1.2, spd: 1.0, bounty: 40, leak: 6, col: '#37474f', size: 2.0, boss: true, armor: 0.3 },
    huyetma: { name: (__EN?'Bianjing Rebel General':'Phiến Tướng Biện Kinh'), hp: 1600, dmg: 46, cd: 1.2, range: 1.2, spd: 1.2, bounty: 50, leak: 7, col: '#c62828', size: 2.1, boss: true, mres: 0.3 },
    mavuong: { name: (__EN?'Great Khan of the Mongols':'Mông Nguyên Đại Hãn'), hp: 2000, dmg: 55, cd: 1.2, range: 1.3, spd: 1.0, bounty: 80, leak: 10, col: '#4a148c', size: 2.4, boss: true, armor: 0.25, mres: 0.25 },
    // quân phái đi (sends)
    hacy:    { name: (__EN?'Bianjing Assassin':'Thích Khách Biện Kinh'), hp: 150, dmg: 14, cd: 0.8, range: 0.9, spd: 2.2, bounty: 0, leak: 2, col: '#212121', size: 1, send: true },
    langvuong:{ name: (__EN?'Wolf King':'Lang Vương'), hp: 360, dmg: 22, cd: 0.9, range: 1.0, spd: 2.3, bounty: 0, leak: 3, col: '#cfd8dc', size: 1.4, send: true, beast: true },
    matang:  { name: (__EN?'Western Demon Monk':'Ma Tăng Tây Vực'), hp: 800, dmg: 34, cd: 1.3, range: 1.1, spd: 1.2, bounty: 0, leak: 5, col: '#880e4f', size: 1.7, send: true, armor: 0.2 }
  };
  var SENDS = {
    hacy: { cost: 20, inc: 2 },
    langvuong: { cost: 45, inc: 5 },
    matang: { cost: 90, inc: 10 }
  };
  var SEND_ORDER = ['hacy', 'langvuong', 'matang'];

  var WAVE_PATTERNS = [
    [['sontac', 8]],
    [['soi', 11]],
    [['sontac', 6], ['cungtac', 4]],
    [['thietgiap', 6]],
    [['hovuong', 1], ['soi', 6]],
    [['yeuho', 8]],
    [['sontac', 6], ['cungtac', 6]],
    [['thietgiap', 7], ['cungtac', 3]],
    [['soi', 12], ['yeuho', 4]],
    [['trai_chu', 1], ['sontac', 6]],
    [['yeuho', 7], ['thietgiap', 4]],
    [['sontac', 8], ['cungtac', 6]],
    [['soi', 16]],
    [['thietgiap', 10]],
    [['huyetma', 1], ['yeuho', 6]],
    [['cungtac', 8], ['thietgiap', 5]],
    [['yeuho', 12]],
    [['sontac', 10], ['soi', 8]],
    [['thietgiap', 8], ['yeuho', 6], ['cungtac', 4]],
    [['mavuong', 1], ['huyetma', 1], ['thietgiap', 6]]
  ];

  function hpScale(w) { var k = w - 1; return 1 + 0.2 * k + 0.021 * k * k; }
  function dmgScale(w) { var k = w - 1; return 1 + 0.16 * k + 0.012 * k * k; }

  // Toán tất định (giống hệt nhau trên mọi trình duyệt) cho đấu online lockstep
  var PI = 3.141592653589793, TAU = 6.283185307179586;
  function dsin(x) { x = x % TAU; if (x > PI) x -= TAU; else if (x < -PI) x += TAU; var x2 = x * x; return x * (1 - x2 / 6 * (1 - x2 / 20 * (1 - x2 / 42 * (1 - x2 / 72 * (1 - x2 / 110))))); }
  function dcos(x) { return dsin(x + PI / 2); }
  function datan(z) { var a = z < 0 ? -z : z, inv = a > 1; if (inv) a = 1 / a; var r = 0, t = a, z2 = a * a; // chuỗi với giảm góc
    var red = a > 0.2679491924311227; if (red) a = (a * 1.7320508075688772 - 1) / (a + 1.7320508075688772); z2 = a * a;
    r = a * (1 - z2 * (0.3333333333 - z2 * (0.2 - z2 * (0.1428571429 - z2 * (0.1111111111 - z2 * 0.0909090909)))));
    if (red) r += PI / 6; if (inv) r = PI / 2 - r; return z < 0 ? -r : r; }
  function datan2(y, x) { if (x > 0) return datan(y / x); if (x < 0) return y >= 0 ? datan(y / x) + PI : datan(y / x) - PI; return y > 0 ? PI / 2 : y < 0 ? -PI / 2 : 0; }
  function mulberry32(a) {
    return function () {
      a |= 0; a = a + 0x6D2B79F5 | 0;
      var t = Math.imul(a ^ a >>> 15, 1 | a);
      t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t;
      return ((t ^ t >>> 14) >>> 0) / 4294967296;
    };
  }

  function create(opts) {
    opts = opts || {};
    var G = {
      tick: 0, time: 0, seed: opts.seed || 12345,
      phase: 'build', phaseT: 40, wave: 1,
      players: [mkPlayer(), mkPlayer()],
      units: [], creeps: [], projs: [], zones: [], strikes: [],
      nextId: 1, ev: [], spawnQ: [[], []], laneDone: [false, false],
      winner: -1, over: false, waveLeaks: [0, 0], firstBlood: false
    };
    G.rs = G.seed | 0;
    G.rng = function () { G.rs = G.rs + 0x6D2B79F5 | 0; var t = Math.imul(G.rs ^ G.rs >>> 15, 1 | G.rs); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
    G.mascots = opts.mascots || ['bachy', 'thanhlong'];
    // Vượt Ải (đánh máy): hệ số độ khó nhân máu/sát thương giặc, số đợt theo ải
    G.pve = !!opts.pve; G.hpM = opts.hpM || 1; G.dmM = opts.dmM || 1; G.maxWave = opts.maxWave || MAX_WAVE;
    G.sects = (opts.sects || ['thieulam', 'vodang']).map(function (k, i) { return SECTS[k] ? k : SECT_ORDER[i % SECT_ORDER.length]; });
    for (var i = 0; i < 2; i++) {
      var m = G.mascots[i], P = G.players[i];
      var hu = { id: G.nextId++, owner: i, type: 'hero_' + (HEROES[m] ? m : 'bachy'), tier: 0, cx: 5, cy: 4, x: 5.5, y: 4.5, hero: true, hp: 0, active: true, dead: false, cd: 0, scd: 3, tgt: 0, retarget: 0, fresh: false, spent: 0, face: 1, atkAnim: 0 };
      // linh vật không ra trận (theo yêu cầu) — chỉ đứng ở cổng triệu hồi tướng
      if (m === 'bachy') P.gold += 25; else if (m === 'honglien') P.hp += 8; else if (m === 'thanhlong') P.income += 2; else if (m === 'kimgiap') P.hpMul = 1.1;
    }
    G.units.forEach(function (u) { if (u.hero) { u.hpMul = G.players[u.owner].hpMul || 1; u.hp = stat(u, 'hp'); } });
    return G;
  }
  function mkPlayer() { return { gold: 100, income: 14, hp: 30, value: 0, sendQ: [], ready: false, sentThisWave: 0, kills: 0, leaked: 0 }; }

  var MAX_TIER = 4, TIER_MUL = [1, 2.3, 3.9, 6.1, 9.2], TIER_COST = [1.2, 1.7, 2.4, 3.3];
  // Mua trùng tướng đắt dần (+20%/con) — khuyến khích đội hình đa dạng & nâng cấp thay vì rải 1 loại
  function placeCost(G, p, k) { var n = 0; for (var i = 0; i < G.units.length; i++) { var x = G.units[i]; if (x.owner === p && x.type === k && !x.summon) n++; } return Math.round(UNITS[k].cost * (1 + 0.2 * n)); }
  // Đồng môn hợp sức: càng nhiều loại tướng khác nhau càng mạnh
  var SYN = [[8, 0.3], [6, 0.2], [4, 0.1]];
  function synOf(G, p) { var seen = {}, n = 0; for (var i = 0; i < G.units.length; i++) { var x = G.units[i]; if (x.owner === p && !x.summon && !seen[x.type]) { seen[x.type] = 1; n++; } } for (var j = 0; j < SYN.length; j++) if (n >= SYN[j][0]) return { n: n, b: SYN[j][1] }; return { n: n, b: 0 }; }
  function applySyn(G, p) { var sb = synOf(G, p).b; for (var i = 0; i < G.units.length; i++) if (G.units[i].owner === p) G.units[i].syn = sb; }
  function upCost(u) { return u.tier >= MAX_TIER ? 0 : Math.round(UNITS[u.type].cost * TIER_COST[u.tier]); }
  function popCap(G) { return Math.min(22, 9 + G.wave); }
  function popOf(G, p) { var n = 0; for (var i = 0; i < G.units.length; i++) if (G.units[i].owner === p && !G.units[i].summon && !G.units[i].hero) n++; return n; }
  function stat(u, k) { var d = UNITS[u.type], v = d[k];
    if (u.smul && (k === 'hp' || k === 'dmg')) v = v * u.smul;
    if (u.syn && (k === 'hp' || k === 'dmg' || k === 'heal' || k === 'amt' || k === 'dps')) v = v * (1 + u.syn);
    if (u.hero && u.lv && (k === 'hp' || k === 'dmg' || k === 'heal' || k === 'amt')) v = v * (1 + 0.06 * u.lv);
    if (k === 'amt' && v === undefined) v = d.skill.amt;
    if (u.tier > 0) { if (k === 'hp' || k === 'dmg' || k === 'heal' || k === 'dot' || k === 'amt') v = v * TIER_MUL[u.tier]; else if (k === 'range' && !d.melee) v = v + 0.15 * u.tier; else if (k === 'chain') v = d.chain + (u.tier >= 3 ? 1 : 0); } if (k === 'hp' && u.hpMul) v = Math.round(v * u.hpMul); return v; }

  function cellFree(G, p, cx, cy) {
    for (var i = 0; i < G.units.length; i++) { var u = G.units[i]; if (u.owner === p && !u.summon && u.cx === cx && u.cy === cy) return false; }
    return true;
  }

  // ---- LỆNH (command) — đường duy nhất để người chơi/AI/đối thủ online thay đổi trạng thái ----
  function apply(G, c) {
    if (G.over) return false;
    var P = G.players[c.p];
    if (c.t === 'place') {
      var d = UNITS[c.u]; if (!d) return false;
      if (d.sect !== G.sects[c.p]) return false;
      if (popOf(G, c.p) >= popCap(G)) return false;
      if (c.cx < 0 || c.cx >= LANE_W || c.cy < BUILD_Y0 || c.cy > BUILD_Y1) return false;
      var pc = placeCost(G, c.p, c.u);
      if (!cellFree(G, c.p, c.cx, c.cy) || P.gold < pc) return false;
      P.gold -= pc; P.value += pc;
      var u = { id: G.nextId++, owner: c.p, type: c.u, tier: 0, cx: c.cx, cy: c.cy, x: c.cx + 0.5, y: c.cy + 0.5,
        hp: Math.round(d.hp * (P.hpMul || 1)), hpMul: P.hpMul || 1, active: G.phase === 'build', dead: false, cd: 0, scd: d.skill.cd * 0.5, tgt: 0, retarget: 0, fresh: G.phase === 'build', spent: pc, face: 1, atkAnim: 0 };
      G.units.push(u); applySyn(G, c.p);
      G.ev.push({ e: 'place', p: c.p, id: u.id });
      return true;
    }
    if (c.t === 'upgrade') {
      var u2 = findUnit(G, c.id); if (!u2 || u2.owner !== c.p || u2.summon || u2.tier >= MAX_TIER) return false;
      if (G.phase !== 'build' && u2.active) return false;
      var uc = upCost(u2); if (P.gold < uc) return false;
      P.gold -= uc; P.value += uc; u2.spent += uc; u2.tier++; u2.hp = stat(u2, 'hp');
      G.ev.push({ e: 'upgrade', p: c.p, id: u2.id });
      return true;
    }
    if (c.t === 'sell') {
      var u3 = findUnit(G, c.id); if (!u3 || u3.owner !== c.p || u3.summon || u3.hero) return false;
      if (G.phase !== 'build' && u3.active) return false;
      var refund = u3.fresh ? u3.spent : Math.floor(u3.spent * 0.6);
      P.gold += refund; P.value -= u3.spent;
      G.units.splice(G.units.indexOf(u3), 1); applySyn(G, c.p);
      G.ev.push({ e: 'sell', p: c.p, x: u3.x, y: u3.y, g: refund });
      return true;
    }
    if (c.t === 'send') { if (G.pve) return false;
      var s = SENDS[c.k]; if (!s || P.gold < s.cost) return false;
      if (P.sentThisWave >= 6 + G.wave) return false;
      P.gold -= s.cost; P.income += s.inc; P.sentThisWave++;
      P.sendQ.push(c.k);
      G.ev.push({ e: 'send', p: c.p, k: c.k });
      return true;
    }
    if (c.t === 'ready') { P.ready = true; return true; }
    return false;
  }

  function findUnit(G, id) { for (var i = 0; i < G.units.length; i++) if (G.units[i].id === id) return G.units[i]; return null; }
  function findCreep(G, id) { for (var i = 0; i < G.creeps.length; i++) if (G.creeps[i].id === id) return G.creeps[i]; return null; }

  function startFight(G) {
    G.phase = 'fight'; G.phaseT = 120; G.fightT = 0;
    G.waveLeaks = [0, 0];
    var pat = WAVE_PATTERNS[G.wave - 1];
    for (var lane = 0; lane < 2; lane++) {
      var q = [], t = 0.3;
      for (var i = 0; i < pat.length; i++) { var cnt = CREEPS[pat[i][0]].boss ? pat[i][1] : Math.round(pat[i][1] * 1.8); for (var n = 0; n < cnt; n++) { q.push({ k: pat[i][0], t: t }); t += CREEPS[pat[i][0]].boss ? 0.9 : 0.6; } }
      var opp = G.players[1 - lane];
      t += 0.8;
      for (var j = 0; j < opp.sendQ.length; j++) { q.push({ k: opp.sendQ[j], t: t, from: 1 - lane }); t += 0.45; }
      opp.sendQ = [];
      G.spawnQ[lane] = q; G.laneDone[lane] = false;
    }
    for (var k = 0; k < G.units.length; k++) {
      var u = G.units[k]; u.mp = 0; u.active = true; if (u.hero) u.lv = G.wave - 1; u.fresh = false; u.dead = false; u.hp = stat(u, 'hp');
      u.x = u.cx + 0.5; u.y = u.cy + 0.5; u.cd = 0.2 + G.rng() * 0.4; u.scd = UNITS[u.type].skill.cd * (0.4 + G.rng() * 0.3); u.tgt = 0;
    }
    G.players[0].ready = G.players[1].ready = false;
    G.players[0].sentThisWave = G.players[1].sentThisWave = 0;
    G.ev.push({ e: 'waveStart', w: G.wave, boss: pat.some(function (x) { return CREEPS[x[0]].boss; }) });
  }

  function spawnCreep(G, lane, k, from) {
    var d = CREEPS[k], w = G.wave;
    var hm = hpScale(w), dm = dmgScale(w);
    if (d.send) { hm = 1 + 0.13 * (w - 1); dm = 1 + 0.08 * (w - 1); }
    var hp = Math.round(d.hp * hm * (d.boss || d.send ? 1 : 0.8) * (G.hpM || 1)); dm *= (G.dmM || 1);
    var c = { id: G.nextId++, lane: lane, type: k, x: 1.2 + G.rng() * (LANE_W - 2.4), y: -0.6 - G.rng() * 0.8, hp: hp, max: hp,
      dmg: d.dmg * dm, cd: G.rng() * 0.5, tgt: 0, stun: 0, poison: 0, poisonT: 0, leaked: false, slow: 0, from: from, face: 1, atkAnim: 0, wob: G.rng() * 6 };
    G.creeps.push(c);
  }

  function endFight(G) {
    G.creeps = []; G.projs = []; G.zones = []; G.strikes = [];
    G.units = G.units.filter(function (u) { return !u.summon; });
    for (var p = 0; p < 2; p++) {
      var P = G.players[p], tr = 0;
      for (var si = 0; si < SAVE.length; si++) if (P.gold >= SAVE[si][0]) tr = si + 1;
      var intr = tr ? Math.min(160, Math.floor(P.gold * SAVE[tr - 1][1])) : 0;
      P.gold += P.income + intr; P.income += 3;
      G.ev.push({ e: 'income', p: p, g: P.income, interest: intr, tier: tr, perfect: G.waveLeaks[p] === 0 });
    }
    for (var k = 0; k < G.units.length; k++) { var u = G.units[k]; u.dead = false; u.hp = stat(u, 'hp'); u.x = u.cx + 0.5; u.y = u.cy + 0.5; u.tgt = 0; }
    G.ev.push({ e: 'waveEnd', w: G.wave, leaks: G.waveLeaks.slice() });
    var a = G.players[0].hp, b = G.players[1].hp;
    if (G.pve ? (a <= 0 || G.wave >= G.maxWave) : (a <= 0 || b <= 0 || G.wave >= MAX_WAVE)) {
      G.over = true; G.phase = 'over';
      G.winner = G.pve ? (a > 0 ? 0 : 1) : a > b ? 0 : b > a ? 1 : -1;
      G.ev.push({ e: 'over', winner: G.winner });
      return;
    }
    G.wave++;
    G.phase = 'build'; G.phaseT = 25;
  }

  function dist2(a, b) { var dx = a.x - b.x, dy = a.y - b.y; return dx * dx + dy * dy; }

  function damageCreep(G, c, amt, dt, srcOwner, fx) {
    if (c.hp <= 0) return;
    var d = CREEPS[c.type];
    if (dt === 'phys' && d.armor) amt *= 1 - d.armor;
    if (dt === 'magic' && d.mres) amt *= 1 - d.mres;
    c.hp -= amt;
    if (c.hp <= 0) {
      c.hp = 0;
      var P = G.players[c.lane];
      P.gold += d.bounty; P.kills++;
      var fb = !G.firstBlood; G.firstBlood = true;
      G.ev.push({ e: 'kill', lane: c.lane, x: c.x, y: c.y, type: c.type, g: d.bounty, boss: !!d.boss, fb: fb, fx: fx || dt });
    }
  }
  function damageUnit(G, u, amt) {
    if (u.dead) return;
    var a = stat(u, 'armor'); if (a) amt *= 1 - a;
    if (u.shield > 0) { var ab = Math.min(u.shield, amt); u.shield -= ab; amt -= ab; }
    u.hp -= amt;
    if (u.hp <= 0) { u.hp = 0; u.dead = true; G.ev.push({ e: 'unitDie', p: u.owner, x: u.x, y: u.y, type: u.type }); }
  }

  function creepsInLane(G, lane) { var r = []; for (var i = 0; i < G.creeps.length; i++) { var c = G.creeps[i]; if (c.lane === lane && c.hp > 0 && !c.leaked && c.y > -1.6) r.push(c); } return r; }
  function nearestCreep(G, lane, x, y, maxR, exclude) {
    var best = null, bd = maxR * maxR;
    for (var i = 0; i < G.creeps.length; i++) {
      var c = G.creeps[i];
      if (c.lane !== lane || c.hp <= 0 || c.leaked || c.y < -1.6) continue; // đánh được cả giặc vừa ra khỏi trận pháp (tránh kẹt)
      if (exclude && exclude.indexOf(c.id) >= 0) continue;
      var dx = c.x - x, dy = c.y - y, dd = dx * dx + dy * dy;
      if (dd < bd) { bd = dd; best = c; }
    }
    return best;
  }

  function aoeCreeps(G, lane, x, y, r, amt, dt, owner, stun, fx) {
    var n = 0;
    for (var i = 0; i < G.creeps.length; i++) {
      var c = G.creeps[i];
      if (c.lane !== lane || c.hp <= 0 || c.leaked) continue;
      var dx = c.x - x, dy = c.y - y;
      if (dx * dx + dy * dy <= r * r) { damageCreep(G, c, amt, dt, owner, fx); if (stun) c.stun = Math.max(c.stun, stun); n++; }
    }
    return n;
  }

  function castSkill(G, u, tgt) {
    var d = UNITS[u.type], s = d.skill, dmg = stat(u, 'dmg');
    var lane = u.owner, col = d.fxc || d.col, big = !!s.big;
    switch (s.type) {
      case 'whirl':
        aoeCreeps(G, lane, u.x, u.y, s.r, dmg * s.mult, 'phys', u.owner, 0, 'whirl');
        G.ev.push({ e: 'skill', k: 'whirl', lane: lane, x: u.x, y: u.y, r: s.r, id: u.id, c: col, big: big, sw: !!s.sword });
        break;
      case 'shock':
        aoeCreeps(G, lane, u.x, u.y, s.r, dmg * s.mult, s.ice ? 'magic' : 'phys', u.owner, s.stun, 'shock');
        G.ev.push({ e: 'skill', k: 'shock', lane: lane, x: u.x, y: u.y, r: s.r, id: u.id, c: s.ice ? '#80d8ff' : col, big: big, toad: !!s.toad, ice: !!s.ice });
        break;
      case 'dash': // xung phong / chưởng thẳng: chém mọi giặc trên một đường
        var da = datan2(tgt.y - u.y, tgt.x - u.x), ddx = dcos(da), ddy = dsin(da);
        for (var di = 0; di < G.creeps.length; di++) { var dc = G.creeps[di]; if (dc.lane !== lane || dc.hp <= 0 || dc.leaked) continue;
          var rx = dc.x - u.x, ry = dc.y - u.y, tt2 = rx * ddx + ry * ddy, pd = Math.abs(rx * ddy - ry * ddx);
          if (tt2 >= -0.3 && tt2 <= s.len && pd <= s.w) { damageCreep(G, dc, dmg * s.mult, 'phys', u.owner, 'slash'); dc.stun = Math.max(dc.stun, 0.3); } }
        G.ev.push({ e: 'skill', k: 'dash', lane: lane, x: u.x, y: u.y, a: da, len: s.len, w: s.w, id: u.id, c: col, big: big, palm: !!s.palm });
        break;
      case 'shield': // khiên hộ thể cho đồng đội
        var sa = stat(u, 'amt') || s.amt, ids = [];
        for (var si = 0; si < G.units.length; si++) { var sw2 = G.units[si]; if (sw2.owner !== u.owner || sw2.dead || !sw2.active) continue;
          if (dist2(sw2, u) <= s.r * s.r) { sw2.shield = Math.max(sw2.shield || 0, sa); sw2.shieldT = s.dur; ids.push(sw2.id); } }
        G.ev.push({ e: 'skill', k: 'shield', lane: lane, x: u.x, y: u.y, r: s.r, id: u.id, ids: ids, c: col, big: big });
        break;
      case 'vortex': // xoáy hút giặc vào giữa, độc ăn mòn
        G.zones.push({ lane: lane, x: tgt.x, y: tgt.y, r: s.r, dps: TIER_MUL[u.tier] * s.dps, t: s.dur, dur: s.dur, owner: u.owner, col: null, pull: s.pull, kind: 'vortex' });
        G.ev.push({ e: 'skill', k: 'vortex', lane: lane, x: tgt.x, y: tgt.y, r: s.r, id: u.id, c: col, big: big });
        break;
      case 'orbit': // kiếm vệ thân xoay quanh người
        G.zones.push({ lane: lane, x: u.x, y: u.y, r: s.r, dps: TIER_MUL[u.tier] * s.dps, t: s.dur, dur: s.dur, owner: u.owner, col: null, follow: u.id, kind: 'orbit', c: col });
        G.ev.push({ e: 'skill', k: 'orbit', lane: lane, x: u.x, y: u.y, r: s.r, id: u.id, c: col, big: big });
        break;
      case 'meteor': // thiên thạch rơi
        G.strikes.push({ lane: lane, x: tgt.x, y: tgt.y, t: 0.85, r: s.r, dmg: dmg * s.mult, dt: 'magic', owner: u.owner, fx: 'meteor', stun: 0.6, col: '#ff6d00', big: big });
        G.ev.push({ e: 'skill', k: 'meteor', lane: lane, x: tgt.x, y: tgt.y, r: s.r, id: u.id, c: col, big: big });
        break;
      case 'drain':
        var hitN = aoeCreeps(G, lane, u.x, u.y, s.r, dmg * s.mult, 'magic', u.owner, 0.5, 'drain');
        var pool = hitN * dmg * s.mult * s.heal, al = [];
        for (var q = 0; q < G.units.length; q++) { var w = G.units[q]; if (w.owner === u.owner && !w.dead && w.active && dist2(w, u) <= 16) al.push(w); }
        al.forEach(function (w) { var h = Math.round(pool / al.length), h0 = w.hp; w.hp = Math.min(stat(w, 'hp'), w.hp + h); if (w.hp - h0 >= 1) G.ev.push({ e: 'healed', lane: lane, x: w.x, y: w.y, v: w.hp - h0 }); });
        G.ev.push({ e: 'skill', k: 'drain', lane: lane, x: u.x, y: u.y, r: s.r, id: u.id, c: col, big: big, galaxy: !!s.reflect });
        break;
      case 'fan':
        var ang = datan2(tgt.y - u.y, tgt.x - u.x), sp = s.sp || 0.13, vis = s.sword ? 'sword' : s.bee ? 'bee' : null;
        for (var i = 0; i < s.n; i++) {
          var a = ang + (i - (s.n - 1) / 2) * sp;
          G.projs.push({ k: 'fandart', lane: lane, side: 0, x: u.x, y: u.y, vx: dcos(a) * 11, vy: dsin(a) * 11, life: (stat(u, 'range') + (big ? 4 : 1.5)) / 11, dmg: dmg * s.mult, dt: s.sword ? 'magic' : 'phys', owner: u.owner, hit: [], col: col, vis: vis, pierce: big });
        }
        G.ev.push({ e: 'skill', k: 'fan', lane: lane, x: u.x, y: u.y, id: u.id, c: col, big: big });
        break;
      case 'cloud':
        G.zones.push({ lane: lane, x: tgt.x, y: tgt.y, r: s.r, dps: TIER_MUL[u.tier] * s.dps, t: s.dur, dur: s.dur, owner: u.owner, col: s.fire ? '#ff6d00' : null });
        G.projs.push({ k: 'poisonbomb', lane: lane, side: 0, x: u.x, y: u.y, sx: u.x, sy: u.y, tx: tgt.x, ty: tgt.y, t: 0, dur: 0.5, owner: u.owner, col: s.fire ? '#ff6d00' : null });
        G.ev.push({ e: 'skill', k: 'cloud', lane: lane, x: tgt.x, y: tgt.y, id: u.id, c: col, big: big, fire: !!s.fire, r: s.r });
        break;
      case 'massheal':
        var amt = stat(u, 'amt') || s.amt;
        for (var j = 0; j < G.units.length; j++) {
          var a2 = G.units[j];
          if (a2.owner !== u.owner || a2.dead || !a2.active) continue;
          if (dist2(a2, u) <= s.r * s.r) { var h0 = a2.hp; a2.hp = Math.min(stat(a2, 'hp'), a2.hp + amt); if (a2.hp - h0 >= 1) G.ev.push({ e: 'healed', lane: lane, x: a2.x, y: a2.y, v: a2.hp - h0 }); }
        }
        if (s.dmgmult) { var lt = tgt && tgt.lane !== undefined ? tgt : nearestCreep(G, lane, u.x, u.y, 8) || u; aoeCreeps(G, lane, lt.x, lt.y, s.r * 0.8, amt * 0.5, 'magic', u.owner, 0.8, 'lotus'); G.ev.push({ e: 'skill', k: 'lotus', lane: lane, x: lt.x, y: lt.y, r: s.r * 0.8, id: u.id, c: col, big: true }); }
        G.ev.push({ e: 'skill', k: 'massheal', lane: lane, x: u.x, y: u.y, r: s.r, id: u.id, c: col, big: big });
        break;
      case 'swordrain':
        var scol = s.wind ? '#e0f7fa' : s.petal ? '#ff80ab' : col, sty = s.arrow ? 'arrow' : s.wind ? 'wind' : s.petal ? 'petal' : s.slow ? 'ice' : d.sect === 'tinhtuc' ? 'star' : '';
        for (var m = 0; m < s.n; m++) {
          var rr = Math.sqrt(G.rng()) * s.r, aa = G.rng() * 6.283;
          G.strikes.push({ lane: lane, x: tgt.x + dcos(aa) * rr, y: tgt.y + dsin(aa) * rr, t: 0.25 + m * (big ? 0.045 : 0.07), r: 0.75, dmg: dmg * s.mult, dt: 'magic', owner: u.owner, fx: 'sword', col: scol, sty: sty, big: big, stun: s.slow ? 0.35 : 0 });
        }
        G.ev.push({ e: 'skill', k: 'swordrain', lane: lane, x: tgt.x, y: tgt.y, r: s.r, id: u.id, n: s.n, c: scol, big: big, wind: !!s.wind, arrow: !!s.arrow });
        break;
      case 'thunder':
        var tcol = s.fire ? '#ff6d00' : s.jade ? '#b9f6ca' : col, nb = s.n || 1, used = [];
        for (var b = 0; b < nb; b++) {
          var tc = b === 0 ? tgt : nearestCreep(G, lane, tgt.x + (G.rng() - 0.5) * 5, tgt.y + (G.rng() - 0.5) * 5, 6, used);
          var tx = tc ? tc.x : tgt.x + (G.rng() - 0.5) * 3, ty = tc ? tc.y : tgt.y + (G.rng() - 0.5) * 3; if (tc) used.push(tc.id);
          G.strikes.push({ lane: lane, x: tx, y: ty, t: 0.45 + b * 0.12, r: s.r, dmg: dmg * s.mult, dt: 'magic', owner: u.owner, fx: s.fire ? 'fire' : s.jade ? 'palm' : 'thunder', stun: s.stun || 0.6, col: tcol, big: big });
        }
        G.ev.push({ e: 'skill', k: 'thunder', lane: lane, x: tgt.x, y: tgt.y, r: s.r, id: u.id, c: tcol, big: big, fx: s.fire ? 'fire' : s.jade ? 'palm' : 'thunder' });
        break;
      case 'summon':
        var mine = 0; for (var q2 = 0; q2 < G.units.length; q2++) if (G.units[q2].from === u.id && !G.units[q2].dead) mine++;
        var nmax = s.n * 2 + (u.tier >= 3 ? 1 : 0), sd = UNITS[s.unit];
        for (var z = 0; z < s.n + (u.tier >= 2 ? 1 : 0) && mine < nmax; z++, mine++) {
          var ox = (z - s.n / 2) * 0.55, sx = Math.max(0.4, Math.min(LANE_W - 0.4, u.x + ox)), sy = u.y - 0.7 - (z % 2) * 0.3;
          var su = { id: G.nextId++, owner: u.owner, type: s.unit, tier: u.tier, cx: -1, cy: -1, x: sx, y: sy, smul: s.smul, summon: true, from: u.id, life: s.life,
            hpMul: u.hpMul, active: true, dead: false, cd: 0.3, scd: sd.skill.cd * 0.6, tgt: 0, retarget: 0, fresh: false, spent: 0, face: 1, atkAnim: 0 };
          su.hp = stat(su, 'hp'); G.units.push(su);
        }
        G.ev.push({ e: 'skill', k: 'summon', lane: lane, x: u.x, y: u.y - 0.7, r: 1.2, id: u.id, unit: s.unit, c: col, big: big });
        break;
      case 'dragon':
        var ang2 = datan2(tgt.y - u.y, tgt.x - u.x), nd = s.n || 1, spr = s.spread || 0;
        for (var dd = 0; dd < nd; dd++) {
          var a3 = nd > 1 ? ang2 - spr + 2 * spr * dd / (nd - 1) : ang2;
          G.projs.push({ k: 'dragon', lane: lane, side: 0, x: u.x, y: u.y, sx: u.x, sy: u.y, vx: dcos(a3) * 7, vy: dsin(a3) * 7, life: s.len / 7, dmg: dmg * s.mult, dt: 'phys', w: s.w, owner: u.owner, hit: [], col: col, big: big });
        }
        G.ev.push({ e: 'skill', k: 'dragon', lane: lane, x: u.x, y: u.y, id: u.id, a: ang2, c: col, big: big, n: nd });
        break;
    }
  }

  function unitAttack(G, u, c) {
    var d = UNITS[u.type], dmg = stat(u, 'dmg'), lane = u.owner;
    u.atkAnim = 0.25; u.face = c.x >= u.x ? 1 : -1; if (d.skill.type === 'summon') u.mp = (u.mp || 0) + 6;
    if (d.melee) {
      damageCreep(G, c, dmg, d.dt, u.owner, 'slash');
      G.ev.push({ e: 'hit', lane: lane, x: c.x, y: c.y, k: 'slash', id: u.id });
      return;
    }
    if (d.proj === 'chain') {
      var pts = [{ x: u.x, y: u.y }], hit = [], cur = c, amt = dmg, n = stat(u, 'chain');
      for (var i = 0; i < n && cur; i++) {
        pts.push({ x: cur.x, y: cur.y }); hit.push(cur.id);
        damageCreep(G, cur, amt, 'magic', u.owner, 'bolt');
        amt *= 0.75;
        cur = nearestCreep(G, lane, cur.x, cur.y, 2.3, hit);
      }
      G.ev.push({ e: 'chain', lane: lane, pts: pts, id: u.id });
      return;
    }
    G.projs.push({ k: d.proj, lane: lane, side: 0, x: u.x, y: u.y - 0.1, sx: u.x, sy: u.y, tid: c.id, tx: c.x, ty: c.y, spd: d.proj === 'sword' ? 9 : d.proj === 'dart' ? 13 : 8,
      dmg: dmg, dt: d.dt, splash: d.splash || 0, dot: stat(u, 'dot') || 0, owner: u.owner });
    G.ev.push({ e: 'shoot', lane: lane, k: d.proj, id: u.id });
  }

  function stepUnits(G) {
    for (var i = 0; i < G.units.length; i++) {
      var u = G.units[i];
      if (!u.active || u.dead) continue;
      if (u.atkAnim > 0) u.atkAnim -= DT;
      if (u.shieldT > 0) { u.shieldT -= DT; if (u.shieldT <= 0) u.shield = 0; }
      var d = UNITS[u.type], lane = u.owner;
      u.cd -= DT; u.scd -= DT;
      if (u.summon) { u.life -= DT; if (u.life <= 0) { u.dead = true; u.gone = true; G.ev.push({ e: 'unsummon', p: u.owner, x: u.x, y: u.y }); continue; } }
      if (d.skill.type === 'summon') { u.mp = Math.min(100, (u.mp || 0) + 10 * DT); u.scd = 99;
        if (u.mp >= 100 && nearestCreep(G, lane, u.x, u.y, 9)) { u.mp = 0; castSkill(G, u, null); u.atkAnim = 0.5; } }
      // Nga My: hồi máu
      if (d.heal) {
        if (u.cd <= 0) {
          var best = null, br = 0.92;
          for (var j = 0; j < G.units.length; j++) {
            var a = G.units[j];
            if (a.owner !== u.owner || a.dead || !a.active || a === u && false) continue;
            var ratio = a.hp / stat(a, 'hp');
            if (ratio < br && dist2(a, u) <= (stat(u, 'range') + 0.5) * (stat(u, 'range') + 0.5)) { br = ratio; best = a; }
          }
          if (best) {
            u.cd = d.cd; u.atkAnim = 0.25;
            G.projs.push({ k: 'healorb', lane: lane, side: 0, x: u.x, y: u.y - 0.1, tid: best.id, heal: stat(u, 'heal'), spd: 7, owner: u.owner, ally: true });
            if (u.scd <= 0) { u.scd = d.skill.cd; castSkill(G, u, best); }
            continue;
          }
        }
      }
      var t = u.tgt ? findCreep(G, u.tgt) : null;
      if (t && (t.hp <= 0 || t.leaked)) t = null;
      u.retarget -= DT;
      if (!t || u.retarget <= 0) {
        var nt = nearestCreep(G, lane, u.x, u.y, 30);
        if (nt && (!t || dist2(nt, u) < dist2(t, u) * 0.7)) t = nt;
        u.retarget = 0.5;
      }
      if (!t) {
        // trở về vị trí
        if (u.summon) { u.moving = false; u.tgt = 0; continue; }
        var hx = u.cx + 0.5, hy = u.cy + 0.5, dx = hx - u.x, dy = hy - u.y, dd = Math.sqrt(dx * dx + dy * dy);
        if (dd > 0.05) { var st = Math.min(dd, d.spd * DT); u.x += dx / dd * st; u.y += dy / dd * st; u.moving = true; } else u.moving = false;
        u.tgt = 0; continue;
      }
      u.tgt = t.id;
      var rng = stat(u, 'range') + (CREEPS[t.type].size - 1) * 0.3;
      var ddx = t.x - u.x, ddy = t.y - u.y, dist = Math.sqrt(ddx * ddx + ddy * ddy);
      u.face = ddx >= 0 ? 1 : -1;
      if (dist > rng) {
        var step = Math.min(dist - rng + 0.05, d.spd * DT);
        u.x += ddx / dist * step; u.y += ddy / dist * step; u.moving = true;
      } else {
        u.moving = false;
        if (u.scd <= 0) { u.scd = d.skill.cd; castSkill(G, u, t); u.cd = Math.max(u.cd, 0.35); u.atkAnim = 0.4; }
        else if (u.cd <= 0) { u.cd = d.cd; unitAttack(G, u, t); }
      }
    }
  }

  function nearestUnit(G, lane, x, y, maxR) {
    var best = null, bd = maxR * maxR;
    for (var i = 0; i < G.units.length; i++) {
      var u = G.units[i];
      if (u.owner !== lane || u.dead || !u.active) continue;
      var dx = u.x - x, dy = u.y - y, dd = dx * dx + dy * dy;
      if (dd < bd) { bd = dd; best = u; }
    }
    return best;
  }

  function stepCreeps(G) {
    var rush = G.fightT > 110;
    for (var i = G.creeps.length - 1; i >= 0; i--) {
      var c = G.creeps[i], d = CREEPS[c.type];
      if (c.hp <= 0) { G.creeps.splice(i, 1); continue; }
      if (c.atkAnim > 0) c.atkAnim -= DT;
      if (c.poisonT > 0) { c.poisonT -= DT; damageCreep(G, c, c.poison * DT, 'magic', c.lane, 'poison'); if (c.hp <= 0) continue; }
      if (c.stun > 0) { c.stun -= DT; continue; }
      var spd = d.spd * (rush ? 1.8 : 1);
      if (c.leaked) {
        var gx = LANE_W / 2, gy = GATE_Y, dx0 = gx - c.x, dy0 = gy - c.y, dd0 = Math.sqrt(dx0 * dx0 + dy0 * dy0);
        if (dd0 < 0.3) {
          var P = G.players[c.lane]; P.hp = Math.max(0, P.hp - d.leak); P.leaked += d.leak; G.waveLeaks[c.lane] += d.leak;
          G.ev.push({ e: 'gateHit', lane: c.lane, v: d.leak, x: c.x, y: c.y });
          G.creeps.splice(i, 1); continue;
        }
        c.x += dx0 / dd0 * spd * DT; c.y += dy0 / dd0 * spd * DT; c.moving = true; continue;
      }
      c.cd -= DT;
      var t = (!rush && c.tgt) ? findUnit(G, c.tgt) : null;
      if (t && (t.dead || !t.active || dist2(t, c) > 9)) t = null;
      if (!t && !rush) t = nearestUnit(G, c.lane, c.x, c.y, d.ranged ? 3.4 : 2.0);
      if (t) {
        c.tgt = t.id;
        var dx = t.x - c.x, dy = t.y - c.y, dist = Math.sqrt(dx * dx + dy * dy) || 0.01;
        c.face = dx >= 0 ? 1 : -1;
        var rg = d.range + (d.size - 1) * 0.3;
        if (dist > rg) { var st = Math.min(dist - rg + 0.05, spd * DT); c.x += dx / dist * st; c.y += dy / dist * st; c.moving = true; }
        else {
          c.moving = false;
          if (c.cd <= 0) {
            c.cd = d.cd; c.atkAnim = 0.25;
            if (d.ranged) G.projs.push({ k: 'arrow', lane: c.lane, side: 1, x: c.x, y: c.y, sx: c.x, sy: c.y, tid: t.id, tx: t.x, ty: t.y, spd: 10, dmg: c.dmg });
            else { damageUnit(G, t, c.dmg); G.ev.push({ e: 'chit', lane: c.lane, x: t.x, y: t.y, boss: !!d.boss }); }
          }
        }
      } else {
        c.tgt = 0;
        var tx = Math.max(1, Math.min(LANE_W - 1, c.x + dsin(c.wob + G.time * 0.7) * 0.4));
        c.x += (tx - c.x) * 0.02;
        c.y += spd * DT; c.moving = true; c.face = 1;
        if (c.y >= LEAK_Y) { c.leaked = true; G.ev.push({ e: 'leak', lane: c.lane, x: c.x, y: c.y }); }
      }
    }
  }

  function separate(G) {
    // đẩy nhẹ cho không chồng lên nhau
    var all = [];
    for (var i = 0; i < G.units.length; i++) { var u = G.units[i]; if (u.active && !u.dead) all.push(u); }
    for (var j = 0; j < G.creeps.length; j++) { var c = G.creeps[j]; if (c.hp > 0 && !c.leaked && c.y > -1.6) all.push(c); }
    for (var a = 0; a < all.length; a++) {
      var A = all[a], la = A.owner !== undefined ? A.owner : A.lane, ra = A.owner !== undefined ? 0.3 : 0.28 * CREEPS[A.type].size;
      for (var b = a + 1; b < all.length; b++) {
        var B = all[b], lb = B.owner !== undefined ? B.owner : B.lane; if (la !== lb) continue;
        var rb = B.owner !== undefined ? 0.3 : 0.28 * CREEPS[B.type].size;
        var dx = B.x - A.x, dy = B.y - A.y, dd = dx * dx + dy * dy, R = ra + rb;
        if (dd < R * R && dd > 1e-6) {
          var dist = Math.sqrt(dd), push = (R - dist) * 0.25;
          dx /= dist; dy /= dist;
          A.x -= dx * push; A.y -= dy * push; B.x += dx * push; B.y += dy * push;
        }
      }
      if (A.x < 0.2) A.x = 0.2; if (A.x > LANE_W - 0.2) A.x = LANE_W - 0.2;
      if (A.y < -1.5) A.y = -1.5; // không bị đẩy lùi vào trận pháp (tránh kẹt không đánh được)
    }
  }

  function stepProjs(G) {
    for (var i = G.projs.length - 1; i >= 0; i--) {
      var p = G.projs[i];
      if (p.k === 'fandart' || p.k === 'dragon') {
        p.x += p.vx * DT; p.y += p.vy * DT; p.life -= DT;
        var hr = p.k === 'dragon' ? p.w : 0.38;
        for (var j = 0; j < G.creeps.length; j++) {
          var c = G.creeps[j];
          if (c.lane !== p.lane || c.hp <= 0 || c.leaked || p.hit.indexOf(c.id) >= 0) continue;
          var r = hr + 0.2 * CREEPS[c.type].size;
          if (dist2(c, p) < r * r) {
            p.hit.push(c.id); damageCreep(G, c, p.dmg, p.dt, p.owner, p.k);
            G.ev.push({ e: 'hit', lane: p.lane, x: c.x, y: c.y, k: p.k });
            if (p.k === 'fandart' && !p.pierce) { p.life = 0; break; }
          }
        }
        if (p.life <= 0) G.projs.splice(i, 1);
        continue;
      }
      if (p.k === 'poisonbomb') { p.t += DT; if (p.t >= p.dur) G.projs.splice(i, 1); continue; }
      var tgt = p.ally ? findUnit(G, p.tid) : p.side === 1 ? findUnit(G, p.tid) : findCreep(G, p.tid);
      if (tgt && !p.ally && p.side === 0 && (tgt.hp <= 0 || tgt.leaked)) tgt = null;
      if (tgt && (p.ally || p.side === 1) && tgt.dead) tgt = null;
      if (tgt) { p.tx = tgt.x; p.ty = tgt.y; }
      var dx = p.tx - p.x, dy = p.ty - p.y, dist = Math.sqrt(dx * dx + dy * dy), st = p.spd * DT;
      if (dist <= st + 0.05) {
        G.projs.splice(i, 1);
        if (p.ally) { if (tgt) { var hh0 = tgt.hp; tgt.hp = Math.min(stat(tgt, 'hp'), tgt.hp + p.heal); if (tgt.hp - hh0 >= 1) G.ev.push({ e: 'healed', lane: p.lane, x: tgt.x, y: tgt.y, v: tgt.hp - hh0 }); } continue; }
        if (p.side === 1) { if (tgt) damageUnit(G, tgt, p.dmg); G.ev.push({ e: 'chit', lane: p.lane, x: p.tx, y: p.ty, arrow: true }); continue; }
        if (p.splash) { aoeCreeps(G, p.lane, p.tx, p.ty, p.splash, p.dmg, p.dt, p.owner, 0, p.k); }
        else if (tgt) { damageCreep(G, tgt, p.dmg, p.dt, p.owner, p.k); if (p.dot && tgt.hp > 0) { tgt.poison = Math.max(tgt.poison, p.dot); tgt.poisonT = 3; } }
        G.ev.push({ e: 'hit', lane: p.lane, x: p.tx, y: p.ty, k: p.k });
      } else { p.x += dx / dist * st; p.y += dy / dist * st; p.ang = datan2(dy, dx); }
    }
    for (var z = G.zones.length - 1; z >= 0; z--) {
      var Z = G.zones[z]; Z.t -= DT;
      if (Z.follow) { var fu = null; for (var fz = 0; fz < G.units.length; fz++) if (G.units[fz].id === Z.follow) { fu = G.units[fz]; break; } if (!fu || fu.dead) { G.zones.splice(z, 1); continue; } Z.x = fu.x; Z.y = fu.y; }
      if (Z.pull) for (var pz = 0; pz < G.creeps.length; pz++) { var pc = G.creeps[pz]; if (pc.lane !== Z.lane || pc.hp <= 0 || pc.leaked || CREEPS[pc.type].boss) continue;
        var px = Z.x - pc.x, py = Z.y - pc.y, pd2 = px * px + py * py; if (pd2 > 0.04 && pd2 < Z.r * Z.r * 2.6) { var pdd = Math.sqrt(pd2), pm = Math.min(pdd, Z.pull * DT); pc.x += px / pdd * pm; pc.y += py / pdd * pm; } }
      aoeCreeps(G, Z.lane, Z.x, Z.y, Z.r, Z.dps * DT, 'magic', Z.owner, 0, Z.kind === 'orbit' ? 'slash' : 'poison');
      if (Z.t <= 0) G.zones.splice(z, 1);
    }
    for (var s = G.strikes.length - 1; s >= 0; s--) {
      var S = G.strikes[s]; S.t -= DT;
      if (S.t <= 0) {
        aoeCreeps(G, S.lane, S.x, S.y, S.r, S.dmg, S.dt, S.owner, S.stun || 0, S.fx);
        G.ev.push({ e: 'strike', lane: S.lane, x: S.x, y: S.y, r: S.r, fx: S.fx, c: S.col, big: S.big, sty: S.sty });
        G.strikes.splice(s, 1);
      }
    }
  }

  function step(G) {
    if (G.over) return;
    G.tick++; G.time += DT;
    if (G.phase === 'build') {
      G.phaseT -= DT;
      if (G.players[0].ready && G.players[1].ready && G.phaseT > 1.2) G.phaseT = 1.2;
      if (G.phaseT <= 0) startFight(G);
      return;
    }
    if (G.phase !== 'fight') return;
    G.fightT += DT;
    for (var lane = 0; lane < 2; lane++) {
      var q = G.spawnQ[lane];
      for (var i = 0; i < q.length; i++) { q[i].t -= DT; }
      while (q.length && q[0].t <= 0) { var s = q.shift(); spawnCreep(G, lane, s.k, s.from); }
    }
    stepUnits(G); if (G.units.some(function (u) { return u.gone || (u.summon && u.dead); })) G.units = G.units.filter(function (u) { return !(u.gone || (u.summon && u.dead)); });
    stepCreeps(G); stepProjs(G); separate(G);
    for (var l = 0; l < 2; l++) {
      if (!G.laneDone[l] && !G.spawnQ[l].length) {
        var any = false;
        for (var k = 0; k < G.creeps.length; k++) if (G.creeps[k].lane === l) { any = true; break; }
        if (!any) { G.laneDone[l] = true; G.ev.push({ e: 'laneClear', lane: l, perfect: G.waveLeaks[l] === 0 }); }
      }
    }
    if (G.laneDone[0] && G.laneDone[1]) endFight(G);
  }

  // ---- AI đối thủ ----
  function aiThink(G, p, diff) {
    var P = G.players[p];
    if (G.phase !== 'build' || P.ready) return;
    var since = (G.wave === 1 ? 40 : 25) - G.phaseT;
    if (since < (diff === 'easy' ? 4 : 2) && !G.players[1 - p].ready) return; // người chơi đã sẵn sàng thì bot xây nhanh rồi sẵn sàng luôn
    var rng = G.rng;
    var mine = G.units.filter(function (u) { return u.owner === p; });
    var nextPat = WAVE_PATTERNS[G.wave - 1];
    var armored = nextPat.some(function (x) { return CREEPS[x[0]].armor; });
    var mres = nextPat.some(function (x) { return CREEPS[x[0]].mres; });
    var spendFrac = diff === 'easy' ? 0.7 : 1;
    // phái quân
    var sendEvery = diff === 'hard' ? 2 : diff === 'normal' ? 3 : 99;
    if (G.wave >= 3 && G.wave % sendEvery === 0 && G.wave < 19) {
      var budget = Math.floor(P.gold * (diff === 'hard' ? 0.4 : 0.3));
      for (var s = SEND_ORDER.length - 1; s >= 0; s--) {
        var sk = SEND_ORDER[s];
        while (SENDS[sk].cost <= budget && apply(G, { t: 'send', p: p, k: sk })) budget -= SENDS[sk].cost;
      }
    }
    var reserve = P.gold * (1 - spendFrac);
    var SU = SECTS[G.sects[p]].units, guard = 0, cap = popCap(G);
    function role(k) { var d = UNITS[k]; return d.melee ? 'f' : (d.heal || d.dot) ? 's' : 'b'; }
    while (guard++ < 40) {
      var front = 0, back = 0, sup = 0;
      mine = G.units.filter(function (u) { return u.owner === p && !u.summon; });
      mine.forEach(function (u) { var r = role(u.type); if (r === 'f') front += u.spent; else if (r === 's') sup += u.spent; else back += u.spent; });
      var avail = P.gold - reserve, full = mine.length >= cap;
      var upCand = mine.filter(function (u) { return u.tier < MAX_TIER && upCost(u) <= avail; });
      if (upCand.length && (full || mine.length >= 6 && rng() < 0.55 || rng() < 0.2)) {
        upCand.sort(function (a, b) { return UNITS[b.type].cost - UNITS[a.type].cost || a.tier - b.tier; });
        if (apply(G, { t: 'upgrade', p: p, id: upCand[0].id })) continue;
      }
      if (full) break;
      var tot = front + back + sup + 1, want = front / tot < 0.42 ? 'f' : (sup / tot < 0.14 && G.wave >= 3) ? 's' : 'b';
      var opts = SU.filter(function (k) { return placeCost(G, p, k) <= avail; });
      if (!opts.length) break;
      // bot giỏi: để dành mua tướng đắt khi đã có đội hình cơ bản
      if (mine.length >= 5 && diff !== 'easy' && G.wave >= 4) { var best = opts[opts.length - 1]; if (UNITS[best].cost < UNITS[SU[Math.min(7, 3 + (G.wave >> 2))]].cost) break; }
      var byRole = opts.filter(function (k) { return role(k) === want; }); if (!byRole.length) byRole = opts;
      var pick = byRole[byRole.length - 1 - (rng() < 0.3 && byRole.length > 1 ? 1 : 0)];
      var d = UNITS[pick];
      var rows = d.melee ? [6, 5, 7, 4] : d.heal ? [9, 10, 8] : [8, 9, 10, 11];
      var placed = false;
      for (var ri = 0; ri < rows.length && !placed; ri++) {
        var xs = [5, 4, 6, 3, 7, 2, 8, 1, 9, 0, 10];
        for (var xi = 0; xi < xs.length; xi++) { if (apply(G, { t: 'place', p: p, u: pick, cx: xs[xi], cy: rows[ri] })) { placed = true; break; } }
      }
      if (!placed) break;
    }
    apply(G, { t: 'ready', p: p });
  }

  // khôi phục trận đã lưu (JSON) — gắn lại hàm ngẫu nhiên có seed
  function revive(G) { G.rng = function () { G.rs = G.rs + 0x6D2B79F5 | 0; var t = Math.imul(G.rs ^ G.rs >>> 15, 1 | G.rs); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; G.ev = []; return G; }
  function checksum(G) {
    var h = G.tick * 31 + G.rs;
    G.units.forEach(function (u) { h = (h * 31 + Math.round(u.x * 100) * 7 + Math.round(u.y * 100) * 13 + Math.round(u.hp)) | 0; });
    G.creeps.forEach(function (c) { h = (h * 31 + Math.round(c.x * 100) * 7 + Math.round(c.y * 100) * 13 + Math.round(c.hp)) | 0; });
    G.players.forEach(function (P) { h = (h * 31 + P.gold * 3 + P.hp * 5 + P.income) | 0; });
    return h;
  }
  var api = { SAVE: SAVE, PATH: PATH, DT: DT, LANE_W: LANE_W, BUILD_Y0: BUILD_Y0, BUILD_Y1: BUILD_Y1, LEAK_Y: LEAK_Y, GATE_Y: GATE_Y, MAX_WAVE: MAX_WAVE,
    UNITS: UNITS, UNIT_ORDER: UNIT_ORDER, SECTS: SECTS, SECT_ORDER: SECT_ORDER, popCap: popCap, popOf: popOf, CREEPS: CREEPS, SENDS: SENDS, SEND_ORDER: SEND_ORDER, WAVE_PATTERNS: WAVE_PATTERNS,
    revive: revive, placeCost: placeCost, synOf: synOf, upCost: upCost, MAX_TIER: MAX_TIER, checksum: checksum, dsin: dsin, datan2: datan2, create: create, apply: apply, step: step, aiThink: aiThink, stat: stat, findUnit: findUnit, findCreep: findCreep, hpScale: hpScale };
  if (typeof module !== 'undefined') module.exports = api;
  return api;
})();
