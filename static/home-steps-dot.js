document.addEventListener('DOMContentLoaded', function() {
  const card    = document.getElementById('home-expand-card');
  const greeting = document.getElementById('home-step-greeting');
  const quote    = document.getElementById('home-step-quote');
  const button   = document.getElementById('home-step-button');

  if (!card || !greeting || !quote || !button) return;

  card.addEventListener('click', function() {
    card.classList.add('expanded');

    const baseDelay = 200;
    const stepGap   = 400;

    setTimeout(() => greeting.classList.add('show'), baseDelay);
    setTimeout(() => quote.classList.add('show'),    baseDelay + stepGap);
    setTimeout(() => button.classList.add('show'),   baseDelay + stepGap * 2);
  }, { once: true });
});
