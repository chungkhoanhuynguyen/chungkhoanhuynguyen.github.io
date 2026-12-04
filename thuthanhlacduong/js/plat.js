// ===== NỀN TẢNG: CrazyGames SDK v3 (quảng cáo, lưu tiến độ, sự kiện) — chạy bình thường khi không có SDK =====
window.PLAT = (function () {
  var P = { cg: false, env: 'none', adblock: false, chatOff: false, muted: false, user: null, onSettings: null };
  var sdk = null, KEEP = /^ttld_(?!match)/;
  function mirror() {
    // tiến độ đi theo tài khoản CrazyGames: lấy từ SDK vào localStorage, rồi mọi lần ghi sẽ đẩy ngược lên SDK
    try {
      var keys = ['ttld_camp', 'ttld_rank', 'ttld_sect', 'ttld_mascot', 'ttld_name', 'ttld_jade', 'ttld_unl', 'ttld_lang', 'ttld_q', 'ttld_tut', 'ttld_sound', 'ttld_music'];
      keys.forEach(function (k) { var v = sdk.data.getItem(k); if (v !== null && v !== undefined) localStorage.setItem(k, String(v)); else { var l = localStorage.getItem(k); if (l !== null) sdk.data.setItem(k, l); } });
      var si = Storage.prototype.setItem, ri = Storage.prototype.removeItem;
      Storage.prototype.setItem = function (k, v) { si.call(this, k, v); if (this === window.localStorage && KEEP.test(k)) try { sdk.data.setItem(k, String(v)); } catch (e) {} };
      Storage.prototype.removeItem = function (k) { ri.call(this, k); if (this === window.localStorage && KEEP.test(k)) try { sdk.data.removeItem(k); } catch (e) {} };
    } catch (e) {}
  }
  function applySettings(s) { if (!s) return; P.muted = !!s.muteAudio; P.chatOff = !!s.disableChat; if (window.Sfx && Sfx.extMute) Sfx.extMute(P.muted); if (P.onSettings) P.onSettings(s); }
  P.ready = new Promise(function (res) {
    var done = false, fin = function () { if (!done) { done = true; res(P); } };
    setTimeout(fin, 6000); // SDK treo/bị chặn thì vẫn vào game
    var Y = window.Y8CFG;
    if (Y && Y.force && Y.appId) { // Y8: SDK quảng cáo của Y8
      P.y8 = true; var to = setTimeout(fin, 4000);
      window.addEventListener('y8sdk.ready', function () { try { window.y8Sdk = y8.sdk(); y8Sdk.init({ appId: Y.appId, autoLogin: false }, { gameId: Y.gameId, preloadAdBreaks: 'on', sound: 'on', onReady: function () {} }); } catch (e) {} clearTimeout(to); fin(); }, { once: true });
      var sc = document.createElement('script'); sc.src = 'https://cdn.y8.com/minimal-sdk/2-0/y8.min.js';
      sc.onload = function () { try { if (window.y8 && y8.emitReadyEvent) y8.emitReadyEvent(); } catch (e) {} };
      sc.onerror = function () { P.y8 = false; fin(); }; document.head.appendChild(sc); return; }
    if (!window.__CG) { fin(); return; }
    var go = function () {
      sdk = window.CrazyGames && window.CrazyGames.SDK; if (!sdk) { fin(); return; }
      Promise.resolve(sdk.init()).then(function () {
        P.env = sdk.environment; P.cg = P.env === 'crazygames' || P.env === 'local';
        if (!P.cg) return;
        mirror();
        try { applySettings(sdk.game.settings); sdk.game.addSettingsChangeListener(applySettings); } catch (e) {}
        try { sdk.game.loadingStart(); } catch (e) {}
        var ab = Promise.resolve(sdk.ad.hasAdblock()).then(function (a) { P.adblock = !!a; }).catch(function () {});
        var us = Promise.resolve(sdk.user.getUser()).then(function (u) { P.user = u || null; }).catch(function () {});
        return Promise.all([ab, us]);
      }).catch(function () {}).then(fin);
    };
    if (window.CrazyGames && window.CrazyGames.SDK) go();
    else { var s = document.getElementById('cgsdk'); if (s) { s.addEventListener('load', go); s.addEventListener('error', fin); } else fin(); }
  });
  var call = function (f) { if (!P.cg) return; try { f(); } catch (e) {} };
  P.loaded = function () { call(function () { sdk.game.loadingStop(); }); };
  var playing = false;
  P.play = function () { if (playing) return; playing = true; call(function () { sdk.game.gameplayStart(); }); };
  P.stop = function () { if (!playing) return; playing = false; call(function () { sdk.game.gameplayStop(); }); };
  P.happy = function () { call(function () { sdk.game.happytime(); }); };
  P.invite = function (code) { var l = null; call(function () { l = sdk.game.inviteLink({ roomName: code }); }); return l; };
  P.inviteCode = function () { var c = null; call(function () { c = sdk.game.getInviteParam('roomName'); }); return c; };
  // quảng cáo: trả về true khi xem xong (rewarded được thưởng). Ngoài CrazyGames: rewarded tặng luôn, midgame bỏ qua
  var adBusy = false;
  P.ad = function (type) {
    return new Promise(function (res) {
      if (P.y8 && window.y8Sdk && !adBusy) { // Y8: reward / next
        adBusy = true; var gv = false, ov8 = document.getElementById('adov'), fin8 = function () { adBusy = false; if (ov8) ov8.hidden = true; if (window.Sfx && Sfx.adMute) Sfx.adMute(false); res(type === 'rewarded' ? gv : true); };
        try { if (window.Sfx && Sfx.adMute) Sfx.adMute(true);
          if (type === 'rewarded') y8Sdk.showAd({ type: 'reward', name: 'reward', beforeAd: function () { if (ov8) ov8.hidden = false; }, beforeReward: function (f) { f(); }, adViewed: function () { gv = true; }, adDismissed: function () {}, adBreakDone: fin8 });
          else y8Sdk.showAd({ type: 'next', name: 'next', beforeAd: function () { if (ov8) ov8.hidden = false; }, adBreakDone: fin8 });
        } catch (e) { fin8(); }
        return; }
      if (!P.cg) { res(type === 'rewarded'); return; }
      if (adBusy) { res(false); return; }
      adBusy = true; var ov = document.getElementById('adov'), wasPlay = playing, ended = false;
      if (ov) ov.hidden = false;
      var end = function (ok, code) {
        if (ended) return; ended = true; adBusy = false; if (ov) ov.hidden = true;
        if (window.Sfx && Sfx.adMute) Sfx.adMute(false);
        if (code === 'adblock') P.adblock = true; if (code === 'adsDisabled') P.noAds = true; P.lastErr = code || '';
        if (wasPlay) { playing = false; P.play(); }
        res(ok);
      };
      try {
        if (playing) { P.stop(); }
        sdk.ad.requestAd(type, {
          adStarted: function () { if (window.Sfx && Sfx.adMute) Sfx.adMute(true); },
          adFinished: function () { end(true); },
          adError: function (e) { end(false, e && e.code); }
        });
      } catch (e) { end(false, 'other'); }
    });
  };
  return P;
})();
