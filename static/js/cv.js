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

  // 3. Count skill levels when the skills section first enters view.
  var skillLevels = document.querySelectorAll(".skill-level[data-count]");
  var reducedMotion = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  function animateSkillLevels() {
    if (reducedMotion) return;
    skillLevels.forEach(function (level) {
      var target = Number(level.getAttribute("data-count"));
      var start = window.performance.now();
      function update(now) {
        var progress = Math.min((now - start) / 650, 1);
        level.textContent = Math.round(target * progress) + "/5";
        if (progress < 1) window.requestAnimationFrame(update);
      }
      window.requestAnimationFrame(update);
    });
  }

  // 4. Highlight the current section and animate skill bars in.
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
        var firstEntry = !entry.target.classList.contains("in-view");
        entry.target.classList.add("in-view");
        if (firstEntry && entry.target.id === "skills") animateSkillLevels();
        sections.forEach(function (s) {
          s.a.classList.toggle("is-current", s.el === entry.target);
        });
      });
    }, { rootMargin: "-30% 0px -60% 0px" });
    sections.forEach(function (s) { io.observe(s.el); });
  } else {
    sections.forEach(function (s) { s.el.classList.add("in-view"); });
    animateSkillLevels();
  }

  // 5. Keep the reading progress indicator in sync without updating on every scroll event.
  var readingProgress = document.getElementById("cv-reading-progress");
  if (readingProgress) {
    var progressScheduled = false;
    function updateReadingProgress() {
      var scrollableHeight = document.documentElement.scrollHeight - window.innerHeight;
      var progress = scrollableHeight > 0 ? (window.scrollY / scrollableHeight) * 100 : 0;
      readingProgress.value = Math.max(0, Math.min(100, progress));
      progressScheduled = false;
    }
    function scheduleProgressUpdate() {
      if (progressScheduled) return;
      progressScheduled = true;
      window.requestAnimationFrame(updateReadingProgress);
    }
    window.addEventListener("scroll", scheduleProgressUpdate, { passive: true });
    window.addEventListener("resize", scheduleProgressUpdate);
    window.addEventListener("load", scheduleProgressUpdate);
    scheduleProgressUpdate();
  }
})();
