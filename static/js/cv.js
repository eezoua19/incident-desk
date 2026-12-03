// CV interactivity. External file on purpose: the app CSP forbids inline scripts.
(function () {
  "use strict";

  document.documentElement.classList.add("cv-document");
  var printButton = document.getElementById("cv-print-button");
  if (printButton) {
    printButton.addEventListener("click", function () {
      window.print();
    });
  }
  initializeTechScene();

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

  var backToTop = document.getElementById("cv-back-to-top");
  if (backToTop) {
    backToTop.addEventListener("click", function () {
      document.getElementById("top").scrollIntoView({ block: "start" });
    });
  }

  // 3. Keep the reading progress indicator in sync without updating on every scroll event.
  var readingProgress = document.getElementById("cv-reading-progress");
  if (readingProgress) {
    var progressScheduled = false;
    function updateReadingProgress() {
      var scrollableHeight = document.documentElement.scrollHeight - window.innerHeight;
      var progress = scrollableHeight > 0 ? (window.scrollY / scrollableHeight) * 100 : 0;
      readingProgress.value = Math.max(0, Math.min(100, progress));
      if (backToTop) {
        var showBackToTop = window.scrollY > window.innerHeight * 0.8;
        if (showBackToTop && backToTop.hidden) {
          backToTop.hidden = false;
          window.requestAnimationFrame(function () {
            if (!backToTop.hidden) backToTop.classList.add("is-visible");
          });
        } else if (!showBackToTop) {
          backToTop.classList.remove("is-visible");
          backToTop.hidden = true;
        }
      }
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

  function initializeTechScene() {
    var scene = document.getElementById("cv-tech-visual");
    var canvas = document.getElementById("cv-tech-canvas");
    if (!scene || !canvas) return;

    var context = canvas.getContext("2d", { alpha: true });
    if (!context) return;

    var motionQuery = window.matchMedia
      ? window.matchMedia("(prefers-reduced-motion: reduce)")
      : null;
    var finePointer = window.matchMedia
      ? window.matchMedia("(hover: hover) and (pointer: fine)").matches
      : false;
    var compactScene = window.matchMedia
      ? window.matchMedia("(max-width: 720px)").matches
      : false;
    var ringCount = compactScene ? 5 : 7;
    var segmentCount = compactScene ? 18 : 26;
    var points = [];
    var edges = [];
    var width = 0;
    var height = 0;
    var pixelRatio = 1;
    var rotation = 0;
    var pointerX = 0;
    var pointerY = 0;
    var targetPointerX = 0;
    var targetPointerY = 0;
    var frameId = 0;
    var lastFrameTime = 0;
    var isVisible = true;
    var isPageVisible = document.visibilityState !== "hidden";
    var resizeObserver = null;
    var sceneObserver = null;

    for (var ring = 0; ring <= ringCount; ring += 1) {
      var latitude = -Math.PI / 2 + Math.PI * ring / ringCount;
      var latitudeRadius = Math.cos(latitude);
      for (var segment = 0; segment < segmentCount; segment += 1) {
        var longitude = 2 * Math.PI * segment / segmentCount;
        var index = points.length;
        points.push({
          x: latitudeRadius * Math.cos(longitude),
          y: Math.sin(latitude),
          z: latitudeRadius * Math.sin(longitude)
        });
        edges.push([index, ring * segmentCount + (segment + 1) % segmentCount]);
        if (ring < ringCount) edges.push([index, index + segmentCount]);
      }
    }

    function project(point, centerX, centerY, radius, yaw, pitch) {
      var cosYaw = Math.cos(yaw);
      var sinYaw = Math.sin(yaw);
      var rotatedX = point.x * cosYaw + point.z * sinYaw;
      var rotatedZ = -point.x * sinYaw + point.z * cosYaw;
      var cosPitch = Math.cos(pitch);
      var sinPitch = Math.sin(pitch);
      var rotatedY = point.y * cosPitch - rotatedZ * sinPitch;
      var depth = point.y * sinPitch + rotatedZ * cosPitch;
      var perspective = 2.8 / (2.8 - depth * 0.42);
      return {
        x: centerX + rotatedX * radius * perspective,
        y: centerY + rotatedY * radius * perspective,
        depth: (depth + 1) / 2,
        z: depth
      };
    }

    function drawEdge(from, to, opacity) {
      context.globalAlpha = opacity;
      context.beginPath();
      context.moveTo(from.x, from.y);
      context.lineTo(to.x, to.y);
      context.stroke();
    }

    function drawScene() {
      if (!width || !height) return;

      context.clearRect(0, 0, width, height);
      var centerX = width / 2;
      var centerY = height * 0.48;
      var radius = Math.min(height * 0.36, width * 0.24);
      var yaw = rotation + pointerX * 0.22;
      var pitch = -0.16 + pointerY * 0.16;
      var projected = points.map(function (point) {
        return project(point, centerX, centerY, radius, yaw, pitch);
      });

      var glow = context.createRadialGradient(centerX, centerY, 0, centerX, centerY, radius * 1.24);
      glow.addColorStop(0, "rgba(204,230,138,.13)");
      glow.addColorStop(0.58, "rgba(204,230,138,.045)");
      glow.addColorStop(1, "rgba(204,230,138,0)");
      context.globalAlpha = 1;
      context.fillStyle = glow;
      context.beginPath();
      context.arc(centerX, centerY, radius * 1.24, 0, Math.PI * 2);
      context.fill();

      context.lineWidth = compactScene ? 0.7 : 0.85;
      edges.forEach(function (edge) {
        var from = projected[edge[0]];
        var to = projected[edge[1]];
        var depth = (from.depth + to.depth) / 2;
        context.strokeStyle = depth > 0.72
          ? "rgba(217,239,161,.75)"
          : "rgba(157,193,129,.42)";
        drawEdge(from, to, 0.08 + depth * 0.34);
      });

      projected.forEach(function (point, index) {
        if (index % (compactScene ? 7 : 5) !== 0) return;
        context.globalAlpha = 0.16 + point.depth * 0.68;
        context.fillStyle = point.depth > 0.72 ? "#e2f5b2" : "#b8d78e";
        context.beginPath();
        context.arc(point.x, point.y, point.depth > 0.72 ? 1.7 : 1, 0, Math.PI * 2);
        context.fill();
      });

      var orbitPoints = [];
      var orbitSegments = compactScene ? 32 : 44;
      for (var i = 0; i < orbitSegments; i += 1) {
        var orbitAngle = 2 * Math.PI * i / orbitSegments;
        orbitPoints.push(project({
          x: Math.cos(orbitAngle) * 1.18,
          y: Math.sin(orbitAngle) * 0.18,
          z: Math.sin(orbitAngle) * 0.62
        }, centerX, centerY, radius, yaw, pitch));
      }
      context.lineWidth = 0.7;
      context.strokeStyle = "rgba(204,230,138,.58)";
      orbitPoints.forEach(function (point, index) {
        var next = orbitPoints[(index + 1) % orbitPoints.length];
        drawEdge(point, next, 0.12 + ((point.depth + next.depth) / 2) * 0.36);
      });

      var particleCount = compactScene ? 6 : 10;
      for (var particle = 0; particle < particleCount; particle += 1) {
        var phase = rotation * 1.4 + particle * Math.PI * 2 / particleCount;
        var mote = project({
          x: Math.cos(phase) * 1.22,
          y: Math.sin(phase * 1.3) * 0.88,
          z: Math.sin(phase) * 0.74
        }, centerX, centerY, radius, yaw, pitch);
        context.globalAlpha = 0.25 + mote.depth * 0.65;
        context.fillStyle = "#d9efa1";
        context.beginPath();
        context.arc(mote.x, mote.y, mote.depth > 0.72 ? 1.8 : 1.15, 0, Math.PI * 2);
        context.fill();
      }
      context.globalAlpha = 1;
    }

    function canAnimate() {
      return !(motionQuery && motionQuery.matches) && isVisible && isPageVisible && width > 0;
    }

    function stopAnimation() {
      if (!frameId) return;
      window.cancelAnimationFrame(frameId);
      frameId = 0;
      lastFrameTime = 0;
    }

    function animate(time) {
      frameId = 0;
      if (!canAnimate()) return;
      if (time - lastFrameTime >= 33) {
        var elapsed = lastFrameTime ? Math.min(time - lastFrameTime, 70) : 33;
        rotation += elapsed * 0.0001;
        pointerX += (targetPointerX - pointerX) * 0.06;
        pointerY += (targetPointerY - pointerY) * 0.06;
        drawScene();
        lastFrameTime = time;
      }
      frameId = window.requestAnimationFrame(animate);
    }

    function startAnimation() {
      drawScene();
      if (canAnimate() && !frameId) frameId = window.requestAnimationFrame(animate);
    }

    function resize() {
      var bounds = scene.getBoundingClientRect();
      if (!bounds.width || !bounds.height) return;
      width = bounds.width;
      height = bounds.height;
      pixelRatio = Math.min(window.devicePixelRatio || 1, compactScene ? 1.25 : 1.75);
      canvas.width = Math.max(1, Math.round(width * pixelRatio));
      canvas.height = Math.max(1, Math.round(height * pixelRatio));
      context.setTransform(pixelRatio, 0, 0, pixelRatio, 0, 0);
      startAnimation();
    }

    function updatePointer(event) {
      var bounds = scene.getBoundingClientRect();
      targetPointerX = Math.max(-1, Math.min(1, ((event.clientX - bounds.left) / bounds.width - 0.5) * 2));
      targetPointerY = Math.max(-1, Math.min(1, ((event.clientY - bounds.top) / bounds.height - 0.5) * 2));
    }

    function resetPointer() {
      targetPointerX = 0;
      targetPointerY = 0;
    }

    function updateMotionPreference() {
      if (motionQuery && motionQuery.matches) {
        stopAnimation();
        resetPointer();
        pointerX = 0;
        pointerY = 0;
      }
      startAnimation();
    }

    function updatePageVisibility() {
      isPageVisible = document.visibilityState !== "hidden";
      if (isPageVisible) startAnimation();
      else stopAnimation();
    }

    function cleanup() {
      stopAnimation();
      if (sceneObserver) sceneObserver.disconnect();
      if (resizeObserver) resizeObserver.disconnect();
      scene.removeEventListener("pointermove", updatePointer);
      scene.removeEventListener("pointerleave", resetPointer);
      if (!resizeObserver) window.removeEventListener("resize", resize);
      document.removeEventListener("visibilitychange", updatePageVisibility);
      if (motionQuery && motionQuery.removeEventListener) {
        motionQuery.removeEventListener("change", updateMotionPreference);
      } else if (motionQuery && motionQuery.removeListener) {
        motionQuery.removeListener(updateMotionPreference);
      }
      canvas.width = 0;
      canvas.height = 0;
    }

    scene.classList.add("has-canvas");
    if (finePointer) {
      scene.addEventListener("pointermove", updatePointer, { passive: true });
      scene.addEventListener("pointerleave", resetPointer, { passive: true });
    }
    document.addEventListener("visibilitychange", updatePageVisibility);
    if (motionQuery && motionQuery.addEventListener) {
      motionQuery.addEventListener("change", updateMotionPreference);
    } else if (motionQuery && motionQuery.addListener) {
      motionQuery.addListener(updateMotionPreference);
    }
    if ("ResizeObserver" in window) {
      resizeObserver = new ResizeObserver(resize);
      resizeObserver.observe(scene);
    } else {
      window.addEventListener("resize", resize);
    }
    if ("IntersectionObserver" in window) {
      isVisible = false;
      sceneObserver = new IntersectionObserver(function (entries) {
        isVisible = entries.some(function (entry) { return entry.isIntersecting; });
        if (isVisible) startAnimation();
        else stopAnimation();
      }, { threshold: 0.05 });
      sceneObserver.observe(scene);
    }
    window.addEventListener("pagehide", cleanup, { once: true });
    resize();
  }
})();
