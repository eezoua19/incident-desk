// CV interactivity. External file on purpose: the app CSP forbids inline scripts.
(function () {
  "use strict";

  // 1. Skill filter chips.
  var chips = document.querySelectorAll(".chip[data-filter]");
  var skills = document.querySelectorAll(".skill[data-category]");
  chips.forEach(function (chip) {
    chip.addEventListener("click", function () {
      var filter = chip.getAttribute("data-filter");
      chips.forEach(function (c) {
        var on = c === chip;
        c.classList.toggle("is-active", on);
        c.setAttribute("aria-pressed", on ? "true" : "false");
      });
      skills.forEach(function (s) {
        s.hidden = !(filter === "all" || s.getAttribute("data-category") === filter);
      });
    });
  });

  // 2. Print / save as PDF.
  var printBtn = document.getElementById("print-cv");
  if (printBtn) printBtn.addEventListener("click", function () { window.print(); });

  // 3. Typing effect for the tagline (skipped for reduced-motion users).
  var typed = document.getElementById("typed");
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (typed && !reduce) {
    var full = typed.getAttribute("data-text") || "";
    var i = 0;
    typed.textContent = "";
    typed.setAttribute("aria-label", full);
    (function tick() {
      typed.textContent = full.slice(0, ++i);
      if (i < full.length) window.setTimeout(tick, 28);
    })();
  }

  // 4. Highlight the current section in the tab bar and animate skill bars in.
  var tabs = document.querySelectorAll(".cv-tabs a");
  var sections = [];
  tabs.forEach(function (a) {
    var el = document.querySelector(a.getAttribute("href"));
    if (el) sections.push({ a: a, el: el });
  });
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        entry.target.classList.add("in-view");
        sections.forEach(function (s) {
          s.a.classList.toggle("is-current", s.el === entry.target);
        });
      });
    }, { rootMargin: "-30% 0px -60% 0px" });
    sections.forEach(function (s) { io.observe(s.el); });
  } else {
    sections.forEach(function (s) { s.el.classList.add("in-view"); });
  }
})();
