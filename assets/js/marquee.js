// The logo strip moves only when its logos are wider than the screen (a few logos just sit in a
// row) and the visitor hasn't asked for reduced motion. Then it shows its pause button too:
// moving content needs one (WCAG 2.2.2).
if (!window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
  document.querySelectorAll('[data-marquee]').forEach((strip) => {
    const track = strip.querySelector('.marquee__track');
    const button = strip.querySelector('.marquee__toggle');
    const logos = [...track.children].filter((li) => !li.classList.contains('marquee__copy'));
    const width = logos.reduce((sum, li) => sum + li.getBoundingClientRect().width, 0);
    if (width <= strip.clientWidth) return;
    strip.classList.add('is-moving');
    if (!button) return;
    button.hidden = false;
    button.addEventListener('click', () => {
      const paused = strip.classList.toggle('is-paused');
      button.setAttribute('aria-pressed', String(paused));
    });
  });
}
