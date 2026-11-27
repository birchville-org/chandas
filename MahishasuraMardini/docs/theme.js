(function () {
  var KEY = 'bv-theme';
  var mq = window.matchMedia('(prefers-color-scheme: dark)');
  var meta = document.querySelector('meta[name="color-scheme"]');
  var root = document.documentElement;
  var btn = document.getElementById('theme-toggle');

  function readStored() {
    try {
      var v = localStorage.getItem(KEY);
      return v === 'light' || v === 'dark' ? v : null;
    } catch (e) {
      return null;
    }
  }

  function applyTheme(mode) {
    var dark = mode ? mode === 'dark' : mq.matches;
    if (meta) meta.content = mode || 'light dark';
    root.classList.toggle('dark', dark);
    if (mode) {
      root.dataset.theme = mode;
    } else {
      delete root.dataset.theme;
    }
    if (btn) btn.setAttribute('aria-pressed', String(dark));
  }

  applyTheme(readStored());

  if (btn) {
    btn.addEventListener('click', function () {
      var cur = readStored();
      var rendered = cur || (mq.matches ? 'dark' : 'light');
      var target = rendered === 'dark' ? 'light' : 'dark';
      var sys = mq.matches ? 'dark' : 'light';
      var next = target === sys ? null : target;
      try {
        if (next) localStorage.setItem(KEY, next);
        else localStorage.removeItem(KEY);
      } catch (e) {}
      applyTheme(next);
    });
  }

  mq.addEventListener('change', function () {
    if (!readStored()) applyTheme(null);
  });

  window.addEventListener('storage', function (e) {
    if (e.key === KEY || e.key === null) applyTheme(readStored());
  });
})();
