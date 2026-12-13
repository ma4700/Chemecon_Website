// The moving logo strip: show its pause button (moving content needs one, WCAG 2.2.2) only when
// it actually moves, i.e. when the visitor hasn't asked for reduced motion.
if (!window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
  document.querySelectorAll('[data-marquee]').forEach((strip) => {
    const button = strip.querySelector('.marquee__toggle');
    if (!button) return;
    button.hidden = false;
    button.addEventListener('click', () => {
      const paused = strip.classList.toggle('is-paused');
      button.setAttribute('aria-pressed', String(paused));
    });
  });
}
