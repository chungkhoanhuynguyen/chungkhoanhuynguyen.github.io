// ===== TÀI KHOẢN: ID + mật khẩu (Firebase Auth), lưu rank trên mạng (Firestore ttld_players) =====
var ACCT = (function () {
  var cfg = { apiKey: 'AIzaSyDuPm6aG0nltOIrTbtKMKMWgzGtQk5k7n8', authDomain: 'thuthanhlacduong.firebaseapp.com', projectId: 'thuthanhlacduong', storageBucket: 'thuthanhlacduong.firebasestorage.app', messagingSenderId: '827806903370', appId: '1:827806903370:web:b7d01cf63f504d000e8ab3' };
  var app = null, auth = null, db = null, user = null, prof = null, listeners = [];
  function ok() { return typeof firebase !== 'undefined'; }
  function init() {
    if (!ok() || app) return;
    app = firebase.initializeApp(cfg, 'ttld'); auth = app.auth(); db = app.firestore();
    auth.onAuthStateChanged(function (u) { user = u; if (!u) { prof = null; emit(); return; }
      db.collection('ttld_players').doc(u.uid).get().then(function (s) { prof = s.exists ? s.data() : null; emit(); }).catch(function () { emit(); }); });
  }
  function emit() { listeners.forEach(function (f) { try { f(user, prof); } catch (e) {} }); }
  function mail(id) { return id.toLowerCase().replace(/[^a-z0-9_.]/g, '') + '@ttld.game'; }
  function viErr(e) { var c = (e && e.code) || ''; return { 'auth/email-already-in-use': (__EN?'This ID is already taken':'ID này đã có người dùng'), 'auth/weak-password': (__EN?'Password needs at least 6 characters':'Mật khẩu cần ít nhất 6 ký tự'), 'auth/invalid-credential': (__EN?'Wrong ID or password':'Sai ID hoặc mật khẩu'), 'auth/wrong-password': (__EN?'Wrong password':'Sai mật khẩu'), 'auth/user-not-found': (__EN?'No account with this ID':'Chưa có tài khoản này'), 'auth/too-many-requests': (__EN?'Try again in a few minutes':'Thử lại sau ít phút'), 'auth/network-request-failed': (__EN?'No connection':'Mất mạng'), 'permission-denied': (__EN?'Server hasn\'t allowed saving game data yet':'Máy chủ chưa mở quyền lưu dữ liệu game') }[c] || ((__EN?'Error: ':'Lỗi: ') + (e && e.message || c)); }
  function register(id, pw, mascot) {
    init(); if (!/^[a-zA-Z0-9_.]{3,16}$/.test(id)) return Promise.reject({ message: (__EN?'ID must be 3–16 characters: letters, numbers, _ or .':'ID 3–16 ký tự, chỉ chữ không dấu, số, _ hoặc .') });
    return auth.createUserWithEmailAndPassword(mail(id), pw).then(function (r) {
      prof = { name: id, pts: 0, win: 0, lose: 0, mascot: mascot || 'honglien', updated: Date.now() };
      return db.collection('ttld_players').doc(r.user.uid).set(prof).then(function () { emit(); return prof; });
    });
  }
  function login(id, pw) { init(); return auth.signInWithEmailAndPassword(mail(id), pw); }
  function logout() { if (auth) auth.signOut(); }
  function saveResult(pts, won) {
    if (!user || !prof) return Promise.resolve();
    var np = Math.max(0, Math.round(pts)); var d = np - prof.pts; if (Math.abs(d) > 80) np = prof.pts + (d > 0 ? 80 : -80);
    var upd = { name: prof.name, pts: np, win: (prof.win || 0) + (won === 1 ? 1 : 0), lose: (prof.lose || 0) + (won === 0 ? 1 : 0), mascot: prof.mascot || 'honglien', updated: Date.now() };
    return db.collection('ttld_players').doc(user.uid).set(upd).then(function () { prof = upd; });
  }
  function top(n) { init(); return db.collection('ttld_players').orderBy('pts', 'desc').limit(n || 20).get().then(function (q) { return q.docs.map(function (d) { return d.data(); }); }); }
  return { init: init, ok: ok, register: register, login: login, logout: logout, saveResult: saveResult, top: top, viErr: viErr, on: function (f) { listeners.push(f); }, get user() { return user; }, get prof() { return prof; } };
})();
