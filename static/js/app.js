(() => {
  const prefersDark = window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches;
  const saved = localStorage.getItem('brgy_theme');
  const initial = saved || (prefersDark ? 'dark' : 'light');
  document.documentElement.setAttribute('data-theme', initial);

  function setTheme(mode) {
    document.documentElement.setAttribute('data-theme', mode);
    localStorage.setItem('brgy_theme', mode);
    if (window.feather && window.feather.icons) {
      const desktopBtn = document.getElementById('themeToggle');
      const mobileBtn = document.getElementById('mobileThemeToggle');
      const iconName = mode === 'dark' ? 'sun' : 'moon';
      const desktopSvg = window.feather.icons[iconName]?.toSvg({ class: 'w-5 h-5' });
      const mobileSvg = window.feather.icons[iconName]?.toSvg({ class: 'w-4 h-4' });
      if (desktopBtn && desktopSvg) desktopBtn.innerHTML = desktopSvg;
      if (mobileBtn && mobileSvg) mobileBtn.innerHTML = mobileSvg + '<span class="sr-only"></span>';
    }
  }
  // expose for mobile menu
  window.setTheme = setTheme;
  window.toggleTheme = function(){
    const current = document.documentElement.getAttribute('data-theme') || 'light';
    setTheme(current === 'light' ? 'dark' : 'light');
  }

  window.addEventListener('DOMContentLoaded', () => {
    const toggle = document.getElementById('themeToggle');
    const mobileToggle = document.getElementById('mobileThemeToggle');
    if (toggle) toggle.addEventListener('click', () => window.toggleTheme());
    if (mobileToggle) mobileToggle.addEventListener('click', (e) => { e.preventDefault(); window.toggleTheme(); });
    // Initialize icon state
    const current = document.documentElement.getAttribute('data-theme') || 'light';
    setTheme(current);

    const netDot = document.querySelector('.net-dot');
    function updateNet() {
      if (!netDot) return;
      if (navigator.onLine) {
        netDot.classList.remove('offline');
        netDot.title = 'Online';
      } else {
        netDot.classList.add('offline');
        netDot.title = 'Offline';
      }
    }
    updateNet();
    window.addEventListener('online', updateNet);
    window.addEventListener('offline', updateNet);
  });
})();


