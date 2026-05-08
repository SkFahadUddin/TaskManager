document.addEventListener('DOMContentLoaded', function() {
  const switchEl = document.getElementById('darkModeSwitch');
  const html = document.documentElement;

  console.log('darkModeSwitch:', switchEl);       // should NOT be null

  if (!switchEl) return;

  switchEl.addEventListener('change', function() {
    const current = html.getAttribute('data-bs-theme') || 'light';
    const next = current === 'light' ? 'dark' : 'light';
    console.log('Toggle theme:', current, '->', next);
    html.setAttribute('data-bs-theme', next);
  });
});
document.addEventListener('DOMContentLoaded', function() {
  const switchEl = document.getElementById('darkModeSwitch');
  const html = document.documentElement;

  if (!switchEl) return;

  // 1) Read saved theme (if any)
  const savedTheme = localStorage.getItem('theme') || 'light';
  html.setAttribute('data-bs-theme', savedTheme);
  switchEl.checked = (savedTheme === 'dark');

  // 2) Toggle + save on change
  switchEl.addEventListener('change', function() {
    const next = this.checked ? 'dark' : 'light';
    html.setAttribute('data-bs-theme', next);
    localStorage.setItem('theme', next);
  });
});
