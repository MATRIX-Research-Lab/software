// Install box: language tabs and copy button. The language choice is shared with the tutorial
// tabs through the storage key that Quarto uses for them.
(function () {
  var KEY = "quarto-persistent-tabsets-data", GROUP = "platform";
  function stored() { try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { return {}; } }
  document.querySelectorAll(".install").forEach(function (box) {
    var tabs = [].slice.call(box.querySelectorAll("[role=tab]")), copy = box.querySelector(".copy");
    function select(tab, save) {
      tabs.forEach(function (t) {
        var on = t === tab, panel = document.getElementById(t.getAttribute("aria-controls"));
        t.setAttribute("aria-selected", on); t.tabIndex = on ? 0 : -1; panel.hidden = !on;
        if (on) copy.hidden = !panel.querySelector("code");
      });
      if (save) try { var d = stored(); d[GROUP] = tab.textContent; localStorage.setItem(KEY, JSON.stringify(d)); } catch (e) {}
    }
    box.querySelector("[role=tablist]").hidden = false;
    tabs.forEach(function (t, i) {
      t.addEventListener("click", function () { select(t, true); });
      t.addEventListener("keydown", function (e) {
        var step = { ArrowRight: 1, ArrowLeft: -1 }[e.key];
        if (step) { var next = tabs[(i + step + tabs.length) % tabs.length]; next.focus(); select(next, true); }
      });
    });
    copy.addEventListener("click", function () {
      var code = box.querySelector("[role=tabpanel]:not([hidden]) code");
      function say(t) { copy.textContent = t; setTimeout(function () { copy.textContent = "Copy"; }, 2000); }
      // Without clipboard access, select the command so that the reader can copy it.
      function choose() { getSelection().selectAllChildren(code); say("Selected"); }
      if (!navigator.clipboard) return choose();
      navigator.clipboard.writeText(code.textContent).then(function () { say("Copied"); }, choose);
    });
    select(tabs.filter(function (t) { return t.textContent === stored()[GROUP]; })[0] || tabs[0]);
  });
  // Column names, shown beside each value when a comparison table is stacked on a phone.
  document.querySelectorAll(".wide-table table").forEach(function (t) {
    var names = [].map.call(t.querySelectorAll("thead th"), function (h) { return h.textContent.trim(); });
    t.querySelectorAll("tbody tr").forEach(function (r) { [].forEach.call(r.cells, function (c, i) { c.dataset.label = names[i]; }); });
  });
  // Keep "Open-Source" on one line in the site name.
  document.querySelectorAll(".navbar-title").forEach(function (t) { t.innerHTML = "<span>" + t.innerHTML.replace("Open-Source", '<span style="white-space:nowrap">Open-Source</span>') + "</span>"; });
  // Group names in the side navigation are labels, not controls.
  document.querySelectorAll("#quarto-sidebar .sidebar-item-toggle").forEach(function (b) { b.removeAttribute("data-bs-toggle"); b.tabIndex = -1; });
  // Mark the section of the current page in the header.
  document.querySelectorAll(".navbar .nav-link[href]").forEach(function (a) {
    var u = new URL(a.href), dir = u.pathname.replace(/index\.html$/, "");
    if (u.origin === location.origin && /\/(tools|tutorials)\/$/.test(dir) && location.pathname.indexOf(dir) === 0) a.setAttribute("aria-current", "true");
  });
})();
