/* YKL Mac Fix - rotating headline word
 *
 * The blue words in the homepage H1 cycle through four phrases.
 * Elementor has no widget for this, so paste this into
 * Elementor > Site Settings > Custom Code, Location "Body - End".
 *
 * The H1 must be built as:
 *   Mac Repair Backed by<br>
 *   <span class="grad-text rotator"><span class="word"
 *     data-rotate='["Real Expertise.","Same-Day Speed.","3-Year Warranty.","Board-Level Skill."]'
 *   >Real Expertise.</span></span>
 *
 * If someone turns on "reduce motion" in their system settings the word
 * stays on the first phrase, which is correct - do not remove that check.
 */
(function () {
  var motionOK = !window.matchMedia ||
                 !window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (!motionOK) return;

  Array.prototype.forEach.call(
    document.querySelectorAll('.word[data-rotate]'),
    function (el) {
      var phrases;
      try { phrases = JSON.parse(el.getAttribute('data-rotate')); } catch (e) { return; }
      if (!phrases || phrases.length < 2) return;

      var i = 0;
      setInterval(function () {
        if (document.hidden) return;
        el.classList.add('word-out');
        setTimeout(function () {
          i = (i + 1) % phrases.length;
          el.textContent = phrases[i];
          el.classList.remove('word-out');
          el.classList.add('word-in');
          setTimeout(function () { el.classList.remove('word-in'); }, 520);
        }, 380);
      }, 3000);
    }
  );
})();
