// CV interactivity. External file on purpose: the app CSP forbids inline scripts.
(function () {
  "use strict";

  // 1. Skill filter chips.
  var chips = document.querySelectorAll(".chip[data-filter]");
  var skills = document.querySelectorAll(".skill[data-category]");
  var filterStatus = document.getElementById("skill-filter-status");
  if (filterStatus) filterStatus.textContent = "Toutes les compétences sont affichées (" + skills.length + ").";
  chips.forEach(function (chip) {
    chip.addEventListener("click", function () {
      var filter = chip.getAttribute("data-filter");
      var visibleCount = 0;
      chips.forEach(function (c) {
        var on = c === chip;
        c.classList.toggle("is-active", on);
        c.setAttribute("aria-pressed", on ? "true" : "false");
      });
      skills.forEach(function (s) {
        var visible = filter === "all" || s.getAttribute("data-category") === filter;
        s.hidden = !visible;
        if (visible) visibleCount += 1;
      });
      if (filterStatus) {
        filterStatus.textContent = filter === "all"
          ? "Toutes les compétences sont affichées (" + visibleCount + ")."
          : visibleCount + (visibleCount === 1 ? " compétence affichée." : " compétences affichées.");
      }
    });
  });

  // 2. Highlight the current section and reveal section cards.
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
          var isCurrent = s.el === entry.target;
          s.a.classList.toggle("is-current", isCurrent);
          if (isCurrent) s.a.setAttribute("aria-current", "location");
          else s.a.removeAttribute("aria-current");
        });
      });
    }, { rootMargin: "-30% 0px -60% 0px" });
    sections.forEach(function (s) { io.observe(s.el); });
  } else {
    sections.forEach(function (s) { s.el.classList.add("in-view"); });
  }

  // 3. Keep the reading progress indicator in sync without updating on every scroll event.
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
