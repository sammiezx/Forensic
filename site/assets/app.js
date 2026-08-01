/* ---------------------------------------------------------------------------
   Study-site behaviour: theme, mobile nav, search, checkbox progress, scrollspy.
   No dependencies, no build step.
   --------------------------------------------------------------------------- */

(function () {
  "use strict";

  var body = document.body;
  var ROOT = body.dataset.root || "";
  var PAGE = body.dataset.page || "index.html";

  /* ------------------------------------------------------------- theme --- */

  document.getElementById("theme-btn").addEventListener("click", function () {
    var el = document.documentElement;
    var current = el.getAttribute("data-theme");
    if (current === "auto") {
      var prefersDark = window.matchMedia("(prefers-color-scheme: dark)").matches;
      current = prefersDark ? "dark" : "light";
    }
    var next = current === "dark" ? "light" : "dark";
    el.setAttribute("data-theme", next);
    localStorage.setItem("fs-theme", next);
  });

  /* -------------------------------------------------------- mobile nav --- */

  var menuBtn = document.getElementById("menu-btn");
  var scrim = document.getElementById("scrim");

  function closeNav() {
    body.classList.remove("nav-open");
    menuBtn.setAttribute("aria-expanded", "false");
  }

  menuBtn.addEventListener("click", function () {
    var open = body.classList.toggle("nav-open");
    menuBtn.setAttribute("aria-expanded", String(open));
  });
  scrim.addEventListener("click", closeNav);

  /* ------------------------------------------------ shared search index --- */

  var index = null;
  var pending = null;

  function fetchIndex() {
    if (index) return Promise.resolve(index);
    if (!pending) {
      pending = fetch(ROOT + "assets/search.json")
        .then(function (r) { return r.json(); })
        .then(function (data) { index = data; return data; })
        .catch(function () { return []; });
    }
    return pending;
  }

  /* ------------------------------------------------- checkbox progress --- */

  var storeKey = "fs-progress:" + PAGE;

  function readState() {
    try {
      return JSON.parse(localStorage.getItem(storeKey)) || [];
    } catch (e) {
      return [];
    }
  }

  var boxes = Array.prototype.slice.call(document.querySelectorAll("input.task"));
  var meterWrap = document.querySelector(".page-progress");
  var meterFill = meterWrap && meterWrap.querySelector(".meter-fill");
  var doneOut = document.getElementById("pp-done");

  function paintMeter() {
    if (!meterWrap) return;
    var done = boxes.filter(function (b) { return b.checked; }).length;
    var pct = boxes.length ? Math.round((done / boxes.length) * 100) : 0;
    meterFill.style.width = pct + "%";
    doneOut.textContent = String(done);
  }

  if (boxes.length) {
    var saved = readState();
    boxes.forEach(function (box, i) {
      if (saved.indexOf(i) !== -1) box.checked = true;
      box.addEventListener("change", function () {
        var checked = [];
        boxes.forEach(function (b, j) { if (b.checked) checked.push(j); });
        localStorage.setItem(storeKey, JSON.stringify(checked));
        paintMeter();
      });
    });
    paintMeter();
  }

  /* ---------------------------------------------- overall progress (home) */

  var overall = document.getElementById("overall");
  if (overall) {
    fetchIndex().then(function (pages) {
      var total = 0;
      var done = 0;
      pages.forEach(function (p) {
        total += p.n || 0;
        try {
          var state = JSON.parse(localStorage.getItem("fs-progress:" + p.u));
          if (state && state.length) done += state.length;
        } catch (e) { /* ignore */ }
      });
      if (!total) return;
      overall.hidden = false;
      document.getElementById("ov-total").textContent = String(total);
      document.getElementById("ov-done").textContent = String(done);
      document.getElementById("ov-fill").style.width =
        Math.round((done / total) * 100) + "%";
    });
  }

  /* ------------------------------------------------------------ search --- */

  var input = document.getElementById("search");
  var results = document.getElementById("results");
  var selected = -1;

  input.addEventListener("focus", fetchIndex, { once: true });

  function escapeHtml(s) {
    return s.replace(/[&<>"]/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c];
    });
  }

  function snippet(text, query) {
    var at = text.toLowerCase().indexOf(query);
    if (at === -1) return "";
    var start = Math.max(0, at - 45);
    var chunk = text.slice(start, at + query.length + 85);
    return (start ? "…" : "") + escapeHtml(chunk).replace(
      new RegExp("(" + query.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + ")", "ig"),
      "<mark>$1</mark>"
    ) + "…";
  }

  function search(query) {
    var q = query.toLowerCase().trim();
    if (!index || q.length < 2) return [];
    var hits = [];
    index.forEach(function (p) {
      var title = (p.t + " " + p.l + " " + p.g).toLowerCase();
      var score = 0;
      if (title.indexOf(q) !== -1) score += 100 - title.indexOf(q);
      var at = p.x.toLowerCase().indexOf(q);
      if (at !== -1) score += 20;
      if (score) hits.push({ p: p, score: score, snip: at !== -1 ? snippet(p.x, q) : "" });
    });
    hits.sort(function (a, b) { return b.score - a.score; });
    return hits.slice(0, 12);
  }

  function render(hits, query) {
    if (!query || query.length < 2) {
      results.hidden = true;
      return;
    }
    selected = -1;
    if (!hits.length) {
      results.innerHTML = '<p class="empty">No matches for “' + escapeHtml(query) + "”</p>";
      results.hidden = false;
      return;
    }
    results.innerHTML = hits
      .map(function (h) {
        return (
          '<a href="' + ROOT + h.p.u + '">' +
          '<span class="r-title">' + escapeHtml(h.p.l || h.p.t) + "</span>" +
          '<span class="r-crumb">' + escapeHtml(h.p.g) + "</span>" +
          (h.snip ? '<span class="r-snip">' + h.snip + "</span>" : "") +
          "</a>"
        );
      })
      .join("");
    results.hidden = false;
  }

  input.addEventListener("input", function () {
    fetchIndex().then(function () {
      render(search(input.value), input.value.trim());
    });
  });

  input.addEventListener("keydown", function (e) {
    var links = results.querySelectorAll("a");
    if (e.key === "Escape") {
      input.value = "";
      results.hidden = true;
      input.blur();
    } else if (e.key === "ArrowDown" && links.length) {
      e.preventDefault();
      selected = (selected + 1) % links.length;
    } else if (e.key === "ArrowUp" && links.length) {
      e.preventDefault();
      selected = (selected - 1 + links.length) % links.length;
    } else if (e.key === "Enter" && selected >= 0 && links[selected]) {
      e.preventDefault();
      window.location.href = links[selected].getAttribute("href");
      return;
    } else {
      return;
    }
    links.forEach(function (a, i) { a.classList.toggle("sel", i === selected); });
    if (links[selected]) links[selected].scrollIntoView({ block: "nearest" });
  });

  document.addEventListener("click", function (e) {
    if (!e.target.closest(".search-wrap")) results.hidden = true;
  });

  document.addEventListener("keydown", function (e) {
    if (e.key === "/" && document.activeElement !== input) {
      e.preventDefault();
      input.focus();
      input.select();
    }
  });

  /* --------------------------------------------------------- scrollspy --- */

  var tocLinks = Array.prototype.slice.call(document.querySelectorAll(".toc a"));
  if (tocLinks.length && "IntersectionObserver" in window) {
    var map = {};
    tocLinks.forEach(function (a) { map[a.getAttribute("href").slice(1)] = a; });
    var visible = new Set();
    var observer = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) visible.add(entry.target.id);
          else visible.delete(entry.target.id);
        });
        var first = tocLinks
          .map(function (a) { return a.getAttribute("href").slice(1); })
          .find(function (id) { return visible.has(id); });
        tocLinks.forEach(function (a) {
          a.classList.toggle("active", a.getAttribute("href").slice(1) === first);
        });
      },
      { rootMargin: "-70px 0px -65% 0px" }
    );
    Object.keys(map).forEach(function (id) {
      var el = document.getElementById(id);
      if (el) observer.observe(el);
    });
  }

  /* ------------------------------------------- keep sidebar scrolled to -- */

  var active = document.querySelector(".nav a.active");
  if (active) {
    var sidebar = document.getElementById("sidebar");
    var top = active.offsetTop - sidebar.clientHeight / 2;
    if (top > 0) sidebar.scrollTop = top;
  }
})();
