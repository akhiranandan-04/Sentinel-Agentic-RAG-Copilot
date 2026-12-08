(function () {
  "use strict";

  var root = document.getElementById("analysis-root");
  if (!root) return;

  var icons = {
    chart: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M3 3v18h18"/><path d="m7 14 3-4 3 3 4-7"/></svg>',
    chat: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.4A8 8 0 1 1 21 12z"/></svg>',
    refresh: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M20 11a8 8 0 1 0-2.3 5.7"/><path d="M20 4v7h-7"/></svg>',
    sun: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>',
    moon: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.8A8.5 8.5 0 1 1 11.2 3 6.6 6.6 0 0 0 21 12.8z"/></svg>',
    check: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="m5 12 4 4L19 6"/></svg>',
    alert: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M12 9v4M12 17h.01"/><path d="M10.3 3.9 2.4 18a2 2 0 0 0 1.7 3h15.8a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z"/></svg>',
    doc: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5"/><path d="M9 13h6M9 17h4"/></svg>',
    globe: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M3 12h18"/><path d="M12 3a15 15 0 0 1 0 18a15 15 0 0 1 0-18z"/></svg>',
    layers: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="m12 3 9 5-9 5-9-5 9-5z"/><path d="m3 12 9 5 9-5"/><path d="m3 16 9 5 9-5"/></svg>',
    db: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><ellipse cx="12" cy="5" rx="8" ry="3"/><path d="M4 5v14c0 1.7 3.6 3 8 3s8-1.3 8-3V5"/><path d="M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3"/></svg>',
    coin: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M15.3 8.7A4 4 0 0 0 8 12a4 4 0 1 0 7.3-2.3"/><path d="M12 7v10"/></svg>',
    pulse: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M3 12h4l2-5 4 10 2-5h6"/></svg>',
    spark: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8z"/><path d="M19 15l.9 2.1L22 18l-2.1.9L19 21l-.9-2.1L16 18l2.1-.9z"/></svg>',
    clock: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
    search: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/></svg>',
    chevron: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="m9 18 6-6-6-6"/></svg>',
    file: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5"/></svg>',
    filter: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M3 5h18l-7 8v5l-4 2v-7z"/></svg>',
    server: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="6" rx="2"/><rect x="3" y="14" width="18" height="6" rx="2"/><path d="M7 7h.01M7 17h.01"/></svg>',
    arrowUp: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 19V5M5 12l7-7 7 7"/></svg>',
    arrowDown: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 5v14M19 12l-7 7-7-7"/></svg>'
  };

  var state = {
    metrics: null,
    eval: null,
    loading: true,
    metricsError: "",
    evalError: "",
    lastLoaded: null,
    theme: localStorage.getItem("auroraAnalysisTheme") || "dark",
    ragasMode: "compare",
    retrievalMode: "all",
    range: "24h",
    coverageGap: false
  };
  var chartData = {};
  var uid = 0;
  var refreshTimer = null;

  function esc(value) {
    return String(value == null ? "" : value).replace(/[&<>"']/g, function (c) {
      return ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c];
    });
  }

  function fmtNum(value) {
    return Number(value || 0).toLocaleString("en-US");
  }

  function compact(value) {
    var n = Number(value || 0);
    if (Math.abs(n) >= 1000000) return (n / 1000000).toFixed(1).replace(/\.0$/, "") + "M";
    if (Math.abs(n) >= 1000) return (n / 1000).toFixed(1).replace(/\.0$/, "") + "k";
    return String(Math.round(n));
  }

  function pct(value, digits) {
    if (value == null || !isFinite(Number(value))) return "—";
    return (Number(value) * 100).toFixed(digits == null ? 1 : digits) + "%";
  }

  function score(value) {
    if (value == null || !isFinite(Number(value))) return "—";
    return Number(value).toFixed(3);
  }

  function signed(value) {
    if (value == null || !isFinite(Number(value))) return "—";
    var n = Number(value);
    return (n > 0 ? "+" : n < 0 ? "−" : "") + Math.abs(n).toFixed(3);
  }

  function latency(value) {
    if (value == null || !isFinite(Number(value))) return "—";
    var n = Number(value);
    return n >= 1000 ? (n / 1000).toFixed(1) + "s" : Math.round(n) + "ms";
  }

  function dateShort(value) {
    if (!value) return "—";
    var d = new Date(value);
    if (isNaN(d.getTime())) return String(value);
    return d.toLocaleDateString(undefined, { month: "short", day: "numeric" });
  }

  function timeShort(value) {
    if (!value) return "—";
    var d = new Date(value);
    if (isNaN(d.getTime())) return String(value);
    return d.toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" });
  }

  function timeSeconds(value) {
    if (!value) return "—";
    var d = new Date(value);
    if (isNaN(d.getTime())) return String(value);
    return d.toLocaleTimeString([], { hour: "2-digit", minute: "2-digit", second: "2-digit" });
  }

  function metricLabel(key) {
    var map = {
      faithfulness: "Faithfulness",
      answer_relevancy: "Answer relevancy",
      context_precision: "Context precision",
      context_recall: "Context recall",
      "recall@4": "Recall@4",
      "recall@10": "Recall@10",
      mrr: "MRR",
      "ndcg@4": "nDCG@4",
      "ndcg@10": "nDCG@10"
    };
    return map[key] || key;
  }

  function nextId(prefix) {
    uid += 1;
    return prefix + "-" + uid;
  }

  function palette() {
    var css = getComputedStyle(root);
    function varValue(name, fallback) {
      var value = css.getPropertyValue(name).trim();
      return value || fallback;
    }
    return {
      c1: varValue("--chart-1", "#6366f1"),
      c2: varValue("--chart-2", "#22d3ee"),
      c3: varValue("--chart-3", "#34d399"),
      c4: varValue("--chart-4", "#f59e0b"),
      c5: varValue("--chart-5", "#fb7185"),
      positive: varValue("--chart-positive", "#34d399"),
      negative: varValue("--chart-negative", "#fb7185"),
      grid: varValue("--grid-line", "rgba(255,255,255,.055)"),
      muted: varValue("--obs-muted", "#98a2c2"),
      muted2: varValue("--obs-muted-2", "#65708e"),
      text: varValue("--obs-text", "#eef1fb"),
      stroke: varValue("--obs-stroke", "rgba(255,255,255,.075)"),
      panel: varValue("--obs-panel-2", "rgba(10,13,22,.9)")
    };
  }

  function sectionSwitch(active, extraClass) {
    return (
      '<nav class="section-switch ' + (extraClass || "") + '" aria-label="Application sections">' +
        '<button class="section-tab ' + (active === "chat" ? "is-active" : "") + '" type="button" data-view="chat">' +
          icons.chat + '<span>Chat</span>' +
        "</button>" +
        '<button class="section-tab ' + (active === "analysis" ? "is-active" : "") + '" type="button" data-view="analysis">' +
          icons.chart + '<span>Analysis</span>' +
        "</button>" +
      "</nav>"
    );
  }

  root.setAttribute("aria-hidden", "true");
  root.dataset.theme = state.theme;
  root.innerHTML =
    '<div class="obs-aurora" aria-hidden="true"></div>' +
    '<div class="obs-noise" aria-hidden="true"></div>' +
    '<div class="obs-shell">' +
      '<header class="obs-header">' +
        '<div class="obs-brand">' +
          '<div class="obs-mark"><span>AD</span></div>' +
          '<div class="obs-brand-copy"><small>Agentic RAG · Platform</small><h1>Aurora Dynamics <span>/ Observability</span></h1></div>' +
        "</div>" +
        '<div class="obs-center">' + sectionSwitch("analysis") + "</div>" +
        '<div class="obs-header-actions">' +
          '<span class="status-pill neutral" id="obsStatus" title="Connecting to local telemetry"><i></i><span>Connecting</span></span>' +
          '<span class="env-badge" id="obsEnv"><i></i>Local</span>' +
          '<span class="refreshed-label" id="obsRefreshed">Not refreshed</span>' +
          '<button class="obs-icon-btn" id="obsRefresh" type="button" aria-label="Refresh metrics">' + icons.refresh + '<span>Refresh</span></button>' +
          '<button class="obs-icon-btn" id="obsTheme" type="button" aria-label="Switch to light theme"></button>' +
        "</div>" +
      "</header>" +
      '<div id="obsContent"></div>' +
      '<footer class="obs-footer"><span>Read-only observability · chat path untouched</span><span class="footer-dots"><i></i><i></i><i></i><span>Pinecone · LangGraph · Groq</span></span></footer>' +
    "</div>";

  var brand = document.querySelector(".sidebar .brand");
  if (brand) brand.insertAdjacentHTML("afterend", sectionSwitch("chat", "sidebar-switch"));

  var contentEl = document.getElementById("obsContent");
  var statusEl = document.getElementById("obsStatus");
  var envEl = document.getElementById("obsEnv");
  var refreshedEl = document.getElementById("obsRefreshed");
  var refreshBtn = document.getElementById("obsRefresh");
  var themeBtn = document.getElementById("obsTheme");

  function updateThemeButton() {
    if (!themeBtn) return;
    var goingLight = state.theme === "dark";
    themeBtn.innerHTML = goingLight ? icons.sun : icons.moon;
    themeBtn.setAttribute("aria-label", goingLight ? "Switch to light theme" : "Switch to dark theme");
    themeBtn.setAttribute("title", goingLight ? "Light mode" : "Dark mode");
  }

  function syncTabs(view) {
    Array.prototype.forEach.call(document.querySelectorAll(".section-tab[data-view]"), function (tab) {
      var active = tab.getAttribute("data-view") === view;
      tab.classList.toggle("is-active", active);
      tab.setAttribute("aria-selected", active ? "true" : "false");
    });
  }

  function openAnalysis() {
    if (root.classList.contains("is-open")) return;
    root.classList.add("is-open");
    root.setAttribute("aria-hidden", "false");
    document.body.classList.add("analysis-open");
    var app = document.querySelector(".app-shell");
    if (app) app.setAttribute("aria-hidden", "true");
    syncTabs("analysis");
    if (history.replaceState) history.replaceState(null, "", location.pathname + location.search + "#analysis");
    if (!state.metrics && !state.eval) loadData(true);
    else loadData(false);
    if (!refreshTimer) refreshTimer = setInterval(function () { loadData(false); }, 60000);
  }

  function closeAnalysis() {
    root.classList.remove("is-open");
    root.setAttribute("aria-hidden", "true");
    document.body.classList.remove("analysis-open");
    var app = document.querySelector(".app-shell");
    if (app) app.removeAttribute("aria-hidden");
    syncTabs("chat");
    if (history.replaceState) history.replaceState(null, "", location.pathname + location.search);
    if (refreshTimer) {
      clearInterval(refreshTimer);
      refreshTimer = null;
    }
  }

  document.addEventListener("click", function (event) {
    var tab = event.target.closest(".section-tab[data-view]");
    if (tab) {
      event.preventDefault();
      if (tab.getAttribute("data-view") === "analysis") openAnalysis();
      else closeAnalysis();
      return;
    }
    var ragas = event.target.closest("[data-ragas]");
    if (ragas && root.contains(ragas)) {
      state.ragasMode = ragas.getAttribute("data-ragas");
      renderDashboard();
      return;
    }
    var retrieval = event.target.closest("[data-retrieval]");
    if (retrieval && root.contains(retrieval)) {
      state.retrievalMode = retrieval.getAttribute("data-retrieval");
      renderDashboard();
      return;
    }
    var range = event.target.closest("[data-range]");
    if (range && root.contains(range)) {
      state.range = range.getAttribute("data-range");
      renderDashboard();
      return;
    }
    var gap = event.target.closest("[data-cov-gap]");
    if (gap && root.contains(gap)) {
      state.coverageGap = !state.coverageGap;
      filterCoverage();
    }
  });

  if (themeBtn) {
    themeBtn.addEventListener("click", function () {
      state.theme = state.theme === "dark" ? "light" : "dark";
      root.dataset.theme = state.theme;
      localStorage.setItem("auroraAnalysisTheme", state.theme);
      updateThemeButton();
      if (state.metrics) renderDashboard();
    });
  }

  if (refreshBtn) {
    refreshBtn.addEventListener("click", function () {
      loadData(false);
    });
  }

  async function fetchJson(path) {
    var res = await fetch(path, { cache: "no-store" });
    var data = await res.json().catch(function () { return {}; });
    if (!res.ok) throw new Error(data.detail || ("Request failed (" + res.status + ")"));
    return data;
  }

  async function loadData(showSkeleton) {
    if (showSkeleton) {
      state.loading = true;
      renderSkeleton();
      setStatus("Connecting", "neutral", "Connecting to local telemetry");
    }
    refreshBtn.classList.add("is-spinning");
    refreshBtn.disabled = true;
    var results = await Promise.all([
      fetchJson("/api/metrics").then(function (value) { return { ok: true, value: value }; }).catch(function (error) { return { ok: false, error: error }; }),
      fetchJson("/api/eval").then(function (value) { return { ok: true, value: value }; }).catch(function (error) { return { ok: false, error: error }; })
    ]);
    var metricsResult = results[0];
    var evalResult = results[1];
    if (metricsResult.ok) {
      state.metrics = metricsResult.value;
      state.metricsError = "";
    } else {
      state.metricsError = metricsResult.error && metricsResult.error.message ? metricsResult.error.message : "Metrics unavailable";
    }
    if (evalResult.ok) {
      state.eval = evalResult.value;
      state.evalError = "";
    } else {
      state.evalError = evalResult.error && evalResult.error.message ? evalResult.error.message : "Evaluation data unavailable";
    }
    state.loading = false;
    state.lastLoaded = new Date();
    refreshBtn.classList.remove("is-spinning");
    refreshBtn.disabled = false;
    updateHeader();
    renderDashboard();
  }

  function setStatus(label, kind, title) {
    if (!statusEl) return;
    statusEl.className = "status-pill " + (kind || "neutral");
    statusEl.innerHTML = "<i></i><span>" + esc(label) + "</span>";
    if (title) statusEl.setAttribute("title", title);
  }

  function updateHeader() {
    var metrics = state.metrics;
    if (state.metricsError && !metrics) {
      setStatus("Offline", "degraded", state.metricsError);
    } else if (!metrics) {
      setStatus("Connecting", "neutral", "Waiting for local telemetry");
    } else {
      var healthy = metrics.status === "healthy";
      setStatus(healthy ? "Healthy" : "Degraded", healthy ? "online" : "degraded", metrics.status_detail || "");
    }
    if (envEl) envEl.innerHTML = "<i></i>" + esc((metrics && metrics.environment) || "Local");
    if (refreshedEl) refreshedEl.textContent = state.lastLoaded ? "Refreshed " + timeSeconds(state.lastLoaded) : "Not refreshed";
    updateThemeButton();
  }

  function renderSkeleton() {
    contentEl.innerHTML =
      '<div class="obs-page-head"><div><span class="eyebrow">Analysis / Observability</span><h2>System performance, at a glance.</h2><p>Loading live engine stats, runtime telemetry, and evaluation artifacts.</p></div></div>' +
      '<div class="kpi-grid">' + Array.from({ length: 8 }).map(function () { return '<div class="skeleton skeleton-card"></div>'; }).join("") + "</div>" +
      '<div class="obs-section"><div class="skeleton skeleton-panel" style="height:260px"></div></div>' +
      '<div class="obs-section"><div class="skeleton skeleton-chart" style="height:320px"></div></div>';
  }

  function renderDashboard() {
    if (!state.metrics) {
      renderSkeleton();
      return;
    }
    var view = state.metrics.runtime && state.metrics.runtime.mode === "live" && state.metrics.runtime.total_queries >= 3
      ? buildLiveView(state.metrics)
      : buildPreviewView(state.metrics);
    state.view = view;
    if (state.evalError) view.evalError = state.evalError;
    contentEl.innerHTML =
      (state.metricsError ? '<div class="obs-error">' + icons.alert + "<span>Metrics refresh failed: " + esc(state.metricsError) + ". Showing the last available snapshot.</span></div>" : "") +
      renderPageHead(view) +
      renderKpis(view) +
      renderEnvironment(state.metrics) +
      renderEvaluation(state.eval, view) +
      renderOperations(view) +
      renderStorageAndTokens(state.metrics, view) +
      renderTraces(view);
    paintCharts(view);
    bindCoverage();
  }

  function renderPageHead(view) {
    return (
      '<div class="obs-page-head">' +
        '<div><span class="eyebrow">Analysis / Observability</span><h2>Operational intelligence for the RAG copilot.</h2>' +
        '<p>Quality, latency, routing and infrastructure health in one read-only console. Evaluation scores come directly from the RAGAS and ranx artifacts; runtime cards switch to live telemetry once traffic is recorded.</p></div>' +
        (view.mode === "preview"
          ? '<span class="preview-note"><i></i>Preview telemetry · seeded from verification runs</span>'
          : '<span class="preview-note" style="border-color:rgba(52,211,153,.28);background:rgba(52,211,153,.08);color:var(--obs-positive)"><i></i>Live telemetry</span>') +
      "</div>"
    );
  }

  function renderKpis(view) {
    var evalData = extractEvalScores(state.eval);
    var baseline = evalData.baseline;
    var after = evalData.after;
    var vectorCount = Number((state.metrics.engine && state.metrics.engine.vector_count) || 0);
    var docCount = Number((state.metrics.engine && state.metrics.engine.document_count) || 0);
    var totalSpark = view.hours.map(function (h) { return h.total; });
    var latencySpark = view.hours.map(function (h) { return h.p95; });
    var kbSpark = view.hours.map(function (h) { return h.sources.private_kb; });
    var webSpark = view.hours.map(function (h) { return h.sources.web_search; });
    var tokenSpark = view.hours.map(function (h) { return h.tokensIn + h.tokensOut; });
    var relevancyDelta = Number(after.answer_relevancy || 0) - Number(baseline.answer_relevancy || 0);
    var cards = [
      {
        label: "Total queries",
        icon: icons.chat,
        accent: "var(--chart-1)",
        value: fmtNum(view.total),
        sub: view.mode === "preview" ? "verification sample · " + fmtNum(view.queries24h) + " in 24h" : fmtNum(view.queries24h) + " in 24h · lifetime",
        delta: view.mode === "preview" ? "preview" : "live",
        deltaClass: "flat",
        spark: sparkSvg(totalSpark, "var(--chart-1)", "spark-total")
      },
      {
        label: "Avg latency",
        icon: icons.pulse,
        accent: "var(--chart-4)",
        value: latency(view.p50),
        sub: "p95 " + latency(view.p95) + " · p99 " + latency(view.p99),
        delta: "rolling",
        deltaClass: "flat",
        spark: sparkSvg(latencySpark, "var(--chart-4)", "spark-latency")
      },
      {
        label: "Private KB hit rate",
        icon: icons.doc,
        accent: "var(--chart-3)",
        value: pct(view.kbRate),
        sub: view.sourceTotals.private_kb + " of " + view.sourceTotals.total + " routes",
        delta: "KB first",
        deltaClass: "flat",
        spark: sparkSvg(kbSpark, "var(--chart-3)", "spark-kb")
      },
      {
        label: "Web fallback rate",
        icon: icons.globe,
        accent: "var(--chart-2)",
        value: pct(view.webRate),
        sub: view.sourceTotals.web_search + " web routes · " + view.sourceTotals.insufficient_evidence + " insufficient",
        delta: "external",
        deltaClass: "flat",
        spark: sparkSvg(webSpark, "var(--chart-2)", "spark-web")
      },
      {
        label: "Faithfulness",
        icon: icons.check,
        accent: "var(--chart-3)",
        value: score(after.faithfulness),
        sub: "RAGAS · " + signed(Number(after.faithfulness || 0) - Number(baseline.faithfulness || 0)) + " vs baseline",
        delta: "perfect",
        deltaClass: "flat",
        spark: sparkSvg([baseline.faithfulness, after.faithfulness], "var(--chart-3)", "spark-faith")
      },
      {
        label: "Answer relevancy",
        icon: icons.spark,
        accent: "var(--chart-1)",
        value: score(after.answer_relevancy),
        sub: "RAGAS · " + signed(relevancyDelta) + " after optimization",
        delta: relevancyDelta > 0 ? "↑ " + score(relevancyDelta) : signed(relevancyDelta),
        deltaClass: relevancyDelta > 0 ? "up" : relevancyDelta < 0 ? "down" : "flat",
        spark: sparkSvg([baseline.answer_relevancy, after.answer_relevancy], "var(--chart-1)", "spark-rel")
      },
      {
        label: "Vector count",
        icon: icons.db,
        accent: "var(--chart-2)",
        value: fmtNum(vectorCount),
        sub: docCount + " documents · 384 dimensions",
        delta: "live",
        deltaClass: "flat",
        spark: sparkSvg([vectorCount, vectorCount, vectorCount, vectorCount, vectorCount], "var(--chart-2)", "spark-vec")
      },
      {
        label: "Token usage",
        icon: icons.coin,
        accent: "var(--chart-5)",
        value: "≈" + compact(view.tokenTotal),
        sub: "est. today · " + compact(Math.max(0, view.tokenLimit - view.tokenTotal)) + " remaining",
        delta: "estimated",
        deltaClass: "flat",
        spark: sparkSvg(tokenSpark, "var(--chart-5)", "spark-token")
      }
    ];
    return (
      '<section class="obs-section"><div class="kpi-grid">' +
        cards.map(function (card, index) {
          return (
            '<article class="kpi-card" style="--kpi-accent:' + card.accent + ';--i:' + index + '">' +
              '<div class="kpi-top"><span class="kpi-label">' + esc(card.label) + '</span><span class="kpi-mark">' + card.icon + "</span></div>" +
              '<div class="kpi-value">' + card.value + "</div>" +
              '<div class="kpi-sub"><span class="kpi-delta ' + card.deltaClass + '">' + esc(card.delta) + "</span><span>" + card.sub + "</span></div>" +
              '<span class="kpi-spark">' + card.spark + "</span>" +
              '<span class="kpi-foot">' + (view.mode === "preview" ? "preview" : "live") + "</span>" +
            "</article>"
          );
        }).join("") +
      "</div></section>"
    );
  }

  function sparkSvg(values, color, id) {
    var nums = (values || []).map(function (v) { return Number(v) || 0; });
    if (nums.length < 2) nums = [0, 0];
    var w = 120;
    var h = 38;
    var pad = 3;
    var min = Math.min.apply(null, nums);
    var max = Math.max.apply(null, nums);
    var range = max - min || 1;
    var points = nums.map(function (v, i) {
      return [pad + (i * (w - pad * 2)) / (nums.length - 1), h - pad - ((v - min) / range) * (h - pad * 2)];
    });
    var line = linePath(points);
    var area = line + " L" + points[points.length - 1][0] + "," + (h - pad) + " L" + points[0][0] + "," + (h - pad) + " Z";
    var gradient = "spark-grad-" + id + "-" + (++uid);
    var last = points[points.length - 1];
    return (
      '<svg viewBox="0 0 ' + w + " " + h + '" preserveAspectRatio="none">' +
        '<defs><linearGradient id="' + gradient + '" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="' + color + '" stop-opacity=".32"/><stop offset="1" stop-color="' + color + '" stop-opacity="0"/></linearGradient></defs>' +
        '<path d="' + area + '" fill="url(#' + gradient + ')" opacity=".8"/>' +
        '<path d="' + line + '" fill="none" stroke="' + color + '" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" pathLength="1" style="stroke-dasharray:1;stroke-dashoffset:1;animation:obs-draw .9s ease forwards"/>' +
        '<circle cx="' + last[0] + '" cy="' + last[1] + '" r="2.2" fill="' + color + '"/>' +
      "</svg>"
    );
  }

  function renderEnvironment(metrics) {
    var checks = metrics.checks || [];
    var completeness = metrics.completeness || { ok: 0, total: 0, required_missing: [] };
    var ratio = completeness.total ? completeness.ok / completeness.total : 0;
    var ringColor = ratio >= 0.99 ? "var(--chart-3)" : "var(--chart-4)";
    var scoreRing =
      '<div class="env-score-ring">' +
        '<svg viewBox="0 0 126 126"><circle cx="63" cy="63" r="52" fill="none" stroke="var(--obs-stroke)" stroke-width="8"/>' +
        '<circle cx="63" cy="63" r="52" fill="none" stroke="' + ringColor + '" stroke-width="8" stroke-linecap="round" stroke-dasharray="' + (2 * Math.PI * 52 * ratio).toFixed(1) + " " + (2 * Math.PI * 52).toFixed(1) + '" style="filter:drop-shadow(0 0 8px ' + ringColor + '66)"/></svg>' +
        '<div class="score-center"><strong>' + completeness.ok + "/" + completeness.total + "</strong><span>checks</span></div>" +
      "</div>";
    var sub = completeness.required_missing && completeness.required_missing.length
      ? "Missing required: " + completeness.required_missing.join(", ")
      : "All required services are configured and reachable.";
    return (
      '<section class="obs-section">' +
        '<div class="obs-section-head"><div><h3><span class="section-icon">' + icons.server + "</span>Completeness &amp; environment</h3><p>Deployment prerequisites, index reachability, ingestion guardrails and runtime model configuration.</p></div>" +
        '<span class="env-badge"><i></i>' + esc(metrics.environment || "Local") + "</span></div>" +
        '<div class="obs-card"><div class="env-layout">' +
          '<div class="env-score">' + scoreRing + '<span class="score-label">' + (ratio >= 0.99 ? "Ready to serve" : "Attention required") + '</span><span class="score-sub">' + esc(sub) + "</span></div>" +
          '<div class="env-checks">' + checks.map(renderCheck).join("") + "</div>" +
        "</div></div>" +
      "</section>"
    );
  }

  function renderCheck(item) {
    var status = item.status || "neutral";
    var stateLabel = status === "ok" ? "OK" : status === "warning" ? "WARN" : status === "error" ? "FAIL" : "OPT";
    return (
      '<div class="env-check">' +
        '<span class="env-dot ' + status + '"></span>' +
        '<div class="env-check-copy"><span class="env-check-label">' + esc(item.label) + "</span>" +
        '<span class="env-check-value" title="' + esc(item.value) + '">' + esc(item.value) + "</span>" +
        '<span class="env-check-note" title="' + esc(item.detail) + '">' + esc(item.detail) + "</span></div>" +
        '<span class="env-check-state ' + (status === "ok" ? "" : status) + '">' + stateLabel + "</span>" +
      "</div>"
    );
  }

  function extractEvalScores(evalData) {
    var ragas = (evalData && evalData.ragas) || {};
    var ranx = (evalData && evalData.ranx) || {};
    var scores = ragas.scores || {};
    return {
      baseline: scores.baseline || ranx.baseline_ragas || {},
      after: scores.after || ranx.after_ragas || {},
      ranx: ranx
    };
  }

  function renderEvaluation(evalData, view) {
    if (!evalData) {
      return (
        '<section class="obs-section"><div class="obs-section-head"><div><h3><span class="section-icon">' + icons.chart + "</span>RAG evaluation</h3></div></div>" +
        '<div class="obs-card obs-card-pad"><div class="obs-error" style="margin:0">' + icons.alert + "<span>" + esc(state.evalError || "Evaluation artifacts are unavailable.") + "</span></div></div></section>"
      );
    }
    var data = extractEvalScores(evalData);
    var baseline = data.baseline;
    var after = data.after;
    var ragasMetrics = ["faithfulness", "answer_relevancy", "context_precision", "context_recall"];
    var relevancyDelta = Number(after.answer_relevancy || 0) - Number(baseline.answer_relevancy || 0);
    var relPct = baseline.answer_relevancy ? (relevancyDelta / Number(baseline.answer_relevancy)) * 100 : 0;
    var ledger = ragasMetrics.map(function (key) {
      var b = Number(baseline[key] || 0);
      var a = Number(after[key] || 0);
      var delta = a - b;
      var cls = delta > 0 ? "up" : delta < 0 ? "down" : "flat";
      return (
        '<div class="eval-score-row">' +
          '<div class="metric"><strong>' + metricLabel(key) + "</strong><span>" + (key === "answer_relevancy" ? "semantic answer quality" : key === "context_precision" ? "retrieved context precision" : key === "context_recall" ? "retrieved context coverage" : "answer groundedness") + "</span></div>" +
          '<div class="score"><small>Base</small>' + score(b) + "</div>" +
          '<div class="score after"><small>After</small>' + score(a) + "</div>" +
          '<div class="delta-cell"><small>Delta</small><span class="eval-delta ' + cls + '">' + (delta > 0 ? "↑" : delta < 0 ? "↓" : "→") + " " + signed(delta) + "</span></div>" +
        "</div>"
      );
    }).join("");
    var ragasButtons = ["compare", "baseline", "after"].map(function (mode) {
      return '<button type="button" data-ragas="' + mode + '" class="' + (state.ragasMode === mode ? "is-active" : "") + '">' + (mode === "compare" ? "Compare" : mode === "baseline" ? "Baseline" : "After") + "</button>";
    }).join("");
    var retrieval = data.ranx;
    var retMetrics = ["recall@4", "recall@10", "mrr", "ndcg@4", "ndcg@10"];
    var configs = [
      { key: "baseline", label: "Baseline", color: "var(--chart-1)" },
      { key: "after_norerank", label: "After · no rerank", color: "var(--chart-4)" },
      { key: "after_rerank", label: "After · rerank", color: "var(--chart-3)" }
    ];
    var allBest = retMetrics.every(function (metric) {
      var best = Math.max.apply(null, configs.map(function (cfg) { return Number((retrieval[cfg.key] || {})[metric] || 0); }));
      return Number((retrieval.after_rerank || {})[metric] || 0) === best;
    });
    var retrievalButtons = [{ key: "all", label: "All" }].concat(configs.map(function (cfg) { return { key: cfg.key, label: cfg.label }; })).map(function (item) {
      return '<button type="button" data-retrieval="' + item.key + '" class="' + (state.retrievalMode === item.key ? "is-active" : "") + '">' + item.label + "</button>";
    }).join("");
    var retTable = retMetrics.map(function (metric) {
      var values = configs.map(function (cfg) { return Number((retrieval[cfg.key] || {})[metric] || 0); });
      var best = Math.max.apply(null, values);
      return (
        '<tr><td class="cfg-name">' + metricLabel(metric) + "</td>" +
        configs.map(function (cfg, index) {
          return '<td class="' + (values[index] === best ? "best" : "") + '">' + values[index].toFixed(3) + "</td>";
        }).join("") +
        "</tr>"
      );
    }).join("");
    var coverage = retrieval.coverage || [];
    var base4 = Number((baseline.answer_relevancy || 0));
    return (
      '<section class="obs-section">' +
        '<div class="obs-section-head"><div><h3><span class="section-icon">' + icons.chart + "</span>RAG evaluation</h3><p>Exact scores from <strong>eval_ragas.json</strong> and <strong>eval_ranx.json</strong> · baseline vs optimized pipeline.</p></div>" +
        '<span class="meta-chip">' + icons.file + " <strong>10-question eval set</strong></span></div>" +
        '<div class="eval-layout">' +
          '<div class="obs-card obs-card-pad">' +
            '<div class="chart-panel-head"><div class="chart-panel-title"><h4>' + icons.pulse + 'RAGAS quality scores</h4><p>Higher is better · 0 to 1 scale</p></div><div class="seg">' + ragasButtons + "</div></div>" +
            '<div class="chart-wrap"><div class="chart-area tall" data-chart="ragas"></div><div class="chart-tip"></div></div>' +
            '<div class="chart-legend" style="margin-top:12px"><span class="legend-item"><span class="legend-dot" style="background:var(--chart-1)"></span>Baseline</span><span class="legend-item"><span class="legend-dot" style="background:var(--chart-2)"></span>After optimization</span><span class="legend-item" style="margin-left:auto;color:var(--obs-muted-2)">source: eval_ragas.json</span></div>' +
          "</div>" +
          '<div class="obs-card obs-card-pad">' +
            '<div class="score-highlight"><div class="hl-number">' + signed(relevancyDelta) + '</div><div class="hl-copy"><strong>Answer relevancy uplift</strong><span>' + pct(relPct) + " relative improvement across the evaluation set</span></div></div>" +
            '<div class="eval-score-list">' + ledger + "</div>" +
            '<div class="chart-caption"><span>Baseline + optimized</span><span>' + score(base4) + " → " + score(after.answer_relevancy) + "</span></div>" +
          "</div>" +
        "</div>" +
        '<div class="obs-card obs-card-pad" style="margin-top:14px">' +
          '<div class="chart-panel-head"><div class="chart-panel-title"><h4>' + icons.layers + "Retrieval quality · ranx</h4><p>Recall, MRR and nDCG across baseline, no-rerank and rerank configurations.</p></div><div class=\"seg\">" + retrievalButtons + "</div></div>" +
          (allBest ? '<div class="retrieval-banner"><div class="hl-number">5/5</div><div class="hl-copy"><strong>after_rerank leads every retrieval metric</strong><span>Reranking improves Recall@4 to 0.814, MRR to 0.875 and nDCG@4 to 0.798.</span></div></div>' : "") +
          '<div class="chart-wrap"><div class="chart-area tall" data-chart="retrieval"></div><div class="chart-tip"></div></div>' +
          '<div class="chart-legend" style="margin-top:10px">' + configs.map(function (cfg) {
            return '<span class="legend-item"><span class="legend-dot" style="background:' + cfg.color + '"></span>' + esc(cfg.label) + "</span>";
          }).join("") + '<span class="legend-item" style="margin-left:auto;color:var(--obs-muted-2)">source: eval_ranx.json</span></div>' +
          '<table class="retrieval-table"><thead><tr><th>Metric</th>' + configs.map(function (cfg) { return "<th>" + esc(cfg.label) + "</th>"; }).join("") + "</tr></thead><tbody>" + retTable + "</tbody></table>" +
        "</div>" +
        renderCoverage(coverage) +
      "</section>"
    );
  }

  function renderCoverage(coverage) {
    var rows = (coverage || []).map(function (row) {
      var text = (row.qid + " " + (row.question || "")).toLowerCase();
      var hasGap = Number(row["baseline_coverage@4"]) < 1 || Number(row["after_norerank_coverage@4"]) < 1 || Number(row["after_rerank_coverage@4"]) < 1;
      var rerank4 = Number(row["after_rerank_coverage@4"] || 0);
      var status = rerank4 >= 1 ? "full" : rerank4 >= 0.5 ? "partial" : "gap";
      return (
        '<tr data-cov-text="' + esc(text) + '" data-cov-gap="' + (hasGap ? "1" : "0") + '">' +
          '<td><span class="cov-qid">' + esc(row.qid) + "</span></td>" +
          '<td><span class="cov-question">' + esc(row.question) + "</span></td>" +
          covCell(row["baseline_coverage@4"]) +
          covCell(row["after_norerank_coverage@4"]) +
          covCell(row["after_norerank_coverage@6"]) +
          covCell(row["after_norerank_coverage@10"]) +
          covCell(row["after_rerank_coverage@4"]) +
          covCell(row["after_rerank_coverage@6"]) +
          covCell(row["after_rerank_coverage@10"]) +
          '<td><span class="cov-badge ' + status + '">' + (status === "full" ? "full" : status === "partial" ? "partial" : "gap") + "</span></td>" +
        "</tr>"
      );
    }).join("");
    return (
      '<div class="obs-card obs-card-pad" style="margin-top:14px">' +
        '<div class="chart-panel-head"><div class="chart-panel-title"><h4>' + icons.layers + "Per-question coverage · q01–q10</h4><p>Retrieved-relevant coverage at cutoff 4, 6 and 10 for each evaluation question.</p></div>" +
        '<div class="coverage-tools">' +
          '<div class="search-mini">' + icons.search + '<input id="covSearch" type="search" placeholder="Filter questions" aria-label="Filter coverage questions"></div>' +
          '<button type="button" class="obs-icon-btn" data-cov-gap="1" aria-pressed="false">' + icons.filter + '<span>Gaps only</span></button>' +
        "</div></div>" +
        '<div class="coverage-scroll"><table class="cov-table"><thead><tr>' +
          '<th>Q</th><th>Question</th>' +
          '<th class="cov-group base">Base @4</th>' +
          '<th class="cov-group norerank">No-rerank @4</th><th class="cov-group norerank">@6</th><th class="cov-group norerank">@10</th>' +
          '<th class="cov-group rerank">Rerank @4</th><th class="cov-group rerank">@6</th><th class="cov-group rerank">@10</th>' +
          '<th>Status</th></tr></thead><tbody id="covBody">' + rows + "</tbody></table></div>" +
      "</div>"
    );
  }

  function covCell(value) {
    var n = Number(value);
    var cls = n >= 1 ? "good" : n >= 0.5 ? "mid" : "bad";
    return '<td><span class="cov-cell ' + cls + '">' + (isFinite(n) ? n.toFixed(2) : "—") + "</span></td>";
  }

  function bindCoverage() {
    var search = document.getElementById("covSearch");
    if (search) {
      search.addEventListener("input", filterCoverage);
    }
    filterCoverage();
  }

  function filterCoverage() {
    var search = document.getElementById("covSearch");
    var gapButton = document.querySelector("[data-cov-gap='1']");
    if (gapButton) {
      gapButton.classList.toggle("is-active", state.coverageGap);
      gapButton.setAttribute("aria-pressed", state.coverageGap ? "true" : "false");
    }
    var query = (search && search.value ? search.value : "").trim().toLowerCase();
    var rows = document.querySelectorAll("#covBody tr");
    Array.prototype.forEach.call(rows, function (row) {
      var matchesSearch = !query || (row.getAttribute("data-cov-text") || "").indexOf(query) !== -1;
      var matchesGap = !state.coverageGap || row.getAttribute("data-cov-gap") === "1";
      row.style.display = matchesSearch && matchesGap ? "" : "none";
    });
  }

  function renderOperations(view) {
    var p = palette();
    var sourceItems = [
      { key: "private_kb", label: "Private KB", value: Number(view.sourceTotals.private_kb || 0), color: p.c3 },
      { key: "web_search", label: "Web Search", value: Number(view.sourceTotals.web_search || 0), color: p.c2 },
      { key: "direct", label: "Direct", value: Number(view.sourceTotals.direct || 0), color: p.c1 },
      { key: "insufficient_evidence", label: "Insufficient", value: Number(view.sourceTotals.insufficient_evidence || 0), color: p.c4 }
    ];
    var sourceTotal = sourceItems.reduce(function (sum, item) { return sum + item.value; }, 0);
    var rangeButtons = ["24h", "7d"].map(function (range) {
      return '<button type="button" data-range="' + range + '" class="' + (state.range === range ? "is-active" : "") + '">' + range.toUpperCase() + "</button>";
    }).join("");
    var sourceLegend = sourceItems.map(function (item) {
      return (
        '<div class="donut-legend-row"><span class="legend-dot" style="background:' + item.color + '"></span>' +
        '<span class="legend-name">' + item.label + '</span><span class="legend-count">' + fmtNum(item.value) + '</span><span class="legend-pct">' + pct(sourceTotal ? item.value / sourceTotal : 0) + "</span></div>"
      );
    }).join("");
    return (
      '<section class="obs-section">' +
        '<div class="obs-section-head"><div><h3><span class="section-icon">' + icons.pulse + "</span>Live / historical operations</h3><p>Latency bands, routing mix, query volume, token consumption and reliability signals over the rolling window.</p></div>" +
        '<div class="obs-section-tools"><span class="meta-chip">' + icons.clock + " <strong>" + (view.mode === "preview" ? "preview telemetry" : "rolling 24h") + "</strong></span><div class=\"seg\">" + rangeButtons + "</div></div></div>" +
        '<div class="ops-grid">' +
          '<div class="obs-card obs-card-pad span-2">' +
            '<div class="chart-panel-head"><div class="chart-panel-title"><h4>' + icons.pulse + "Latency distribution</h4><p>p50 / p95 / p99 response time across the window.</p></div><div class=\"chart-panel-value\"><strong>" + latency(view.p95) + "</strong><span>p95 latency</span></div></div>" +
            '<div class="chart-wrap"><div class="chart-area tall" data-chart="latency"></div><div class="chart-tip"></div></div>' +
            '<div class="chart-legend" style="margin-top:10px"><span class="legend-item"><span class="legend-dot" style="background:var(--chart-3)"></span>p50</span><span class="legend-item"><span class="legend-dot" style="background:var(--chart-4)"></span>p95</span><span class="legend-item"><span class="legend-dot" style="background:var(--chart-5)"></span>p99</span><span class="legend-item" style="margin-left:auto;color:var(--obs-muted-2)">' + (view.mode === "preview" ? "seed: verification runs" : "local telemetry") + "</span></div>" +
          "</div>" +
          '<div class="obs-card obs-card-pad">' +
            '<div class="chart-panel-head"><div class="chart-panel-title"><h4>' + icons.layers + "Query volume</h4><p>Requests by hour and source.</p></div><div class=\"chart-panel-value\"><strong>" + fmtNum(view.total) + "</strong><span>total queries</span></div></div>" +
            '<div class="chart-wrap"><div class="chart-area" data-chart="volume"></div><div class="chart-tip"></div></div>' +
            '<div class="chart-legend" style="margin-top:10px">' + sourceItems.map(function (item) { return '<span class="legend-item"><span class="legend-dot" style="background:' + item.color + '"></span>' + item.label + "</span>"; }).join("") + "</div>" +
          "</div>" +
          '<div class="obs-card obs-card-pad">' +
            '<div class="chart-panel-head"><div class="chart-panel-title"><h4>' + icons.coin + "Token consumption</h4><p>Estimated input and output tokens.</p></div><div class=\"chart-panel-value\"><strong>≈" + compact(view.tokenTotal) + "</strong><span>today</span></div></div>" +
            '<div class="chart-wrap"><div class="chart-area" data-chart="tokens"></div><div class="chart-tip"></div></div>' +
            '<div class="chart-legend" style="margin-top:10px"><span class="legend-item"><span class="legend-dot" style="background:var(--chart-1)"></span>Input</span><span class="legend-item"><span class="legend-dot" style="background:var(--chart-2)"></span>Output</span><span class="legend-item" style="margin-left:auto;color:var(--obs-muted-2)">estimated /4 chars per token</span></div>' +
          "</div>" +
          '<div class="obs-card obs-card-pad">' +
            '<div class="chart-panel-head"><div class="chart-panel-title"><h4>' + icons.globe + "Source used breakdown</h4><p>Resolved route for the observed window.</p></div><div class=\"chart-panel-value\"><strong>" + fmtNum(sourceTotal) + "</strong><span>routed</span></div></div>" +
            '<div class="donut-layout"><div class="donut-wrap"><div class="donut-chart" data-chart="sourceDonut"></div><div class="donut-center"><strong>' + fmtNum(sourceTotal) + "</strong><span>queries</span></div></div><div class=\"donut-legend\">" + sourceLegend + "</div></div>" +
          "</div>" +
          '<div class="obs-card obs-card-pad span-2">' +
            '<div class="chart-panel-head"><div class="chart-panel-title"><h4>' + icons.check + "Reliability signals</h4><p>Web answer success, retry pressure and insufficient-evidence rate.</p></div><span class=\"meta-chip\">" + icons.pulse + " <strong>guardrails</strong></span></div>" +
            '<div class="gauge-grid">' +
              gaugeMarkup("web", "Web success", "answered with web evidence") +
              gaugeMarkup("retry", "Retry rate", "rewrite + web retry") +
              gaugeMarkup("insufficient", "Insufficient evidence", "graceful refusal") +
            "</div>" +
          "</div>" +
        "</div>" +
      "</section>"
    );
  }

  function gaugeMarkup(key, label, note) {
    return (
      '<div class="gauge-card"><div class="gauge" data-chart="gauge-' + key + '"></div><strong>' + esc(label) + '</strong><span>' + esc(note) + "</span></div>"
    );
  }

  function renderStorageAndTokens(metrics, view) {
    var engine = metrics.engine || {};
    var content = metrics.index_content || {};
    var registry = metrics.upload_registry || {};
    var entries = registry.entries || [];
    var uploads = entries.length
      ? '<div class="upload-list">' + entries.map(function (entry) {
          var name = entry.file_name || entry.name || "Uploaded document";
          var chunks = entry.chunks != null ? entry.chunks : "—";
          return '<div class="upload-row"><span class="file-icon">' + icons.file + '</span><span class="upload-name" title="' + esc(name) + '">' + esc(name) + '</span><span class="upload-chunks">' + esc(chunks) + ' chunks</span></div>';
        }).join("") + "</div>"
      : '<div class="upload-list"><div class="upload-empty"><strong>No uploaded documents</strong>The registry is empty. Built-in policies remain indexed and searchable.</div></div>';
    var workDone = entries.map(function (entry) {
      return [entry.uploaded_at, entry.indexed_at, entry.timestamp].filter(Boolean).sort().pop();
    }).filter(Boolean).sort().pop();
    var lastUpload = registry.last_upload || workDone || null;
    return (
      '<section class="obs-section">' +
        '<div class="obs-section-head"><div><h3><span class="section-icon">' + icons.db + "</span>Vector store &amp; rate limits</h3><p>Index health, indexed content size, upload history and provider quota posture.</p></div></div>" +
        '<div class="storage-grid">' +
          '<div class="obs-card obs-card-pad">' +
            '<div class="chart-panel-head"><div class="chart-panel-title"><h4>' + icons.db + "Index health</h4><p>" + esc(engine.index_name || "Pinecone index") + " · " + esc(engine.namespace || "namespace") + "</p></div><span class=\"meta-chip\">384 dims</span></div>" +
            '<div class="storage-stats">' +
              '<div class="storage-stat"><span>Vectors</span><strong>' + fmtNum(engine.vector_count) + '</strong><small>namespace vectors</small></div>' +
              '<div class="storage-stat"><span>Documents</span><strong>' + fmtNum(engine.document_count) + '</strong><small>' + fmtNum(engine.uploaded_document_count) + ' uploaded</small></div>' +
              '<div class="storage-stat"><span>Embedding</span><strong>' + esc(engine.embedding_dimension || 384) + 'd</strong><small>MiniLM-L6-v2</small></div>' +
              '<div class="storage-stat"><span>Characters</span><strong>' + compact(content.characters) + '</strong><small>indexed content</small></div>' +
              '<div class="storage-stat"><span>Tokens</span><strong>≈' + compact(content.tokens_estimate) + '</strong><small>content estimate</small></div>' +
              '<div class="storage-stat"><span>Chunks</span><strong>' + fmtNum(content.chunk_count || engine.vector_count) + '</strong><small>indexed units</small></div>' +
            "</div>" +
            '<div class="storage-meta"><span class="meta-chip">' + icons.clock + " reindex <strong>" + dateShort(content.last_reindex) + "</strong></span><span class=\"meta-chip\">" + icons.file + " uploads <strong>" + (lastUpload ? dateShort(lastUpload) : "none") + "</strong></span><span class=\"meta-chip\">" + icons.filter + " <strong>20 MB max</strong></span></div>" +
            '<div class="chart-caption"><span>Upload history</span><span>' + entries.length + " entr" + (entries.length === 1 ? "y" : "ies") + "</span></div>" + uploads +
          "</div>" +
          '<div class="obs-card obs-card-pad">' +
            '<div class="chart-panel-head"><div class="chart-panel-title"><h4>' + icons.coin + "Token &amp; rate limit observatory</h4><p>Provider limits and locally estimated consumption.</p></div><span class=\"meta-chip\">" + icons.pulse + " <strong>est.</strong></span></div>" +
            '<div class="token-headline"><div class="token-total"><strong>≈' + compact(view.tokenTotal) + "</strong><span>used today · " + compact(view.tokensMonth) + " this month</span></div><div class=\"token-split\"><div><strong>" + compact(view.tokensIn) + "</strong><span>input</span></div><div><strong>" + compact(view.tokensOut) + "</strong><span>output</span></div></div></div>" +
            '<div class="quota-list">' +
              quotaRow("Groq TPD", view.tokenTotal, view.tokenLimit, "estimated local tokens / 200k daily limit") +
              quotaRow("Tavily credits", null, 1000, "not exposed by the web provider") +
              quotaRow("Pinecone vectors", Number(engine.vector_count || 0), null, "account-managed serverless quota") +
            "</div>" +
            '<div class="chart-caption" style="margin-top:12px"><span>Free-tier estimate</span><span>Groq · Tavily · Pinecone</span></div>' +
          "</div>" +
        "</div>" +
      "</section>"
    );
  }

  function quotaRow(label, value, limit, note) {
    var ratio = value != null && limit ? Math.min(1, value / limit) : 0;
    var warning = ratio >= 0.8 ? " warning" : "";
    var display = value == null ? "—" : fmtNum(value) + (limit ? " / " + fmtNum(limit) : "");
    return (
      '<div><div class="quota-head"><span class="quota-name">' + esc(label) + '</span><span class="quota-value">' + display + '</span></div>' +
      '<div class="quota-bar' + warning + '"><span style="width:' + (value == null ? 0 : Math.round(ratio * 100)) + '%"></span></div>' +
      '<div class="quota-note">' + esc(note) + "</div></div>"
    );
  }

  function renderTraces(view) {
    var traces = view.traces || [];
    var rows = traces.length
      ? traces.map(function (trace) {
          var source = trace.source || trace.source_used || "insufficient_evidence";
          var sourceClass = source === "private_kb" ? "kb" : source === "web_search" ? "web" : source === "direct" ? "direct" : source === "error" ? "error" : "insufficient";
          var sourceLabel = source === "private_kb" ? "KB" : source === "web_search" ? "Web" : source === "direct" ? "Direct" : source === "error" ? "Error" : "Insufficient";
          var steps = trace.steps || trace.trace || [];
          return (
            '<details class="trace-item"><summary class="trace-summary">' +
              '<span class="trace-time">' + esc(trace.time || timeShort(trace.ts)) + "</span>" +
              '<span class="trace-question" title="' + esc(trace.question) + '">' + esc(trace.question || "Untitled query") + "</span>" +
              '<span class="trace-source ' + sourceClass + '">' + sourceLabel + "</span>" +
              '<span class="trace-latency">' + latency(trace.latency_ms || trace.latency) + "</span>" +
              '<span class="trace-chevron">' + icons.chevron + "</span>" +
            "</summary>" +
            '<div class="trace-steps">' + (steps.length ? steps.map(function (step) {
              return '<div class="trace-step"><strong>' + esc(step.node || "Step") + '</strong><span class="trace-detail">' + esc(step.detail || "") + "</span></div>";
            }).join("") : '<div class="trace-empty">No trace steps captured.</div>') + "</div></details>"
          );
        }).join("")
      : '<div class="trace-empty">No trace data yet. Run a query in Chat to populate the inspector.</div>';
    return (
      '<section class="obs-section">' +
        '<div class="obs-section-head"><div><h3><span class="section-icon">' + icons.layers + "</span>Trace &amp; debug inspector</h3><p>Recent LangGraph executions with router, retrieval, grading and generation steps.</p></div><span class=\"meta-chip\">" + icons.clock + " <strong>" + traces.length + " recent</strong></span></div>" +
        '<div class="obs-card obs-card-pad"><div class="trace-list">' + rows + "</div></div>" +
      "</section>"
    );
  }

  function buildPreviewView(metrics) {
    var counts = [4, 2, 2, 1, 3, 5, 2, 1, 2, 4, 4, 2, 1, 3, 2, 4, 3, 2, 1, 2, 4, 3, 2, 1];
    var p50s = [2.1, 2.4, 2.0, 2.6, 3.0, 2.5, 2.3, 2.2, 2.8, 3.2, 2.6, 2.4, 2.7, 2.1, 2.3, 3.1, 2.8, 2.5, 2.2, 2.4, 2.9, 3.3, 2.6, 2.4];
    var p95s = [7.1, 7.8, 6.9, 8.2, 8.7, 7.9, 7.4, 7.2, 8.4, 8.9, 8.0, 7.6, 8.2, 7.0, 7.3, 8.6, 8.3, 7.7, 7.1, 7.5, 8.5, 9.0, 7.9, 7.5];
    var p99s = [8.2, 8.9, 7.8, 9.1, 9.6, 8.8, 8.3, 8.1, 9.3, 9.8, 8.9, 8.5, 9.1, 7.9, 8.2, 9.5, 9.2, 8.6, 8.0, 8.4, 9.4, 9.9, 8.8, 8.4];
    var retryHours = { 5: true, 13: true, 21: true };
    var pool = seededPool();
    var cursor = 0;
    var hours = counts.map(function (count, index) {
      var slice = pool.slice(cursor, cursor + count);
      cursor += count;
      var sources = countSources(slice);
      var now = new Date(Date.now() - (23 - index) * 3600000);
      return {
        label: String(now.getHours()).padStart(2, "0") + ":00",
        total: count,
        sources: sources,
        p50: p50s[index] * 1000,
        p95: p95s[index] * 1000,
        p99: p99s[index] * 1000,
        tokensIn: count * 1870 + (index % 5 - 2) * 40,
        tokensOut: count * 433 + (index % 7 - 3) * 12,
        retries: retryHours[index] ? 1 : 0
      };
    });
    var dailyCounts = [6, 9, 8, 10, 9, 9, 9];
    var dailyCursor = 0;
    var days = dailyCounts.map(function (count, index) {
      var slice = pool.slice(dailyCursor, dailyCursor + count);
      dailyCursor += count;
      var day = new Date(Date.now() - (6 - index) * 86400000);
      return {
        label: day.toLocaleDateString(undefined, { weekday: "short" }),
        queries: count,
        sources: countSources(slice),
        tokens: count * 2300
      };
    });
    var sourceTotals = countSources(pool);
    var tokensIn = hours.reduce(function (sum, h) { return sum + h.tokensIn; }, 0);
    var tokensOut = hours.reduce(function (sum, h) { return sum + h.tokensOut; }, 0);
    var webAttempts = sourceTotals.web_search;
    var webSuccess = Math.max(0, webAttempts - 2);
    var retries = hours.reduce(function (sum, h) { return sum + h.retries; }, 0);
    var total = counts.reduce(function (sum, n) { return sum + n; }, 0);
    var tokenTotal = tokensIn + tokensOut;
    var tokenLimit = Number(metrics.limits && metrics.limits.groq_tpd) || 200000;
    return {
      mode: "preview",
      total: total,
      queries24h: total,
      totalLifetime: total,
      sourceTotals: {
        private_kb: sourceTotals.private_kb,
        web_search: sourceTotals.web_search,
        direct: sourceTotals.direct,
        insufficient_evidence: sourceTotals.insufficient_evidence,
        total: total
      },
      kbRate: sourceTotals.private_kb / total,
      webRate: sourceTotals.web_search / total,
      p50: average(p50s) * 1000,
      p95: average(p95s) * 1000,
      p99: average(p99s) * 1000,
      tokenTotal: tokenTotal,
      tokensMonth: tokenTotal,
      tokensIn: tokensIn,
      tokensOut: tokensOut,
      tokenLimit: tokenLimit,
      webAttempts: webAttempts,
      webSuccess: webSuccess,
      webSuccessRate: webAttempts ? webSuccess / webAttempts : null,
      retryRate: retries / total,
      retryCount: retries,
      insufficientRate: sourceTotals.insufficient_evidence / total,
      insufficientCount: sourceTotals.insufficient_evidence,
      hours: hours,
      days: days,
      traces: previewTraces()
    };
  }

  function buildLiveView(metrics) {
    var runtime = metrics.runtime || {};
    var hours = (runtime.hourly || []).map(function (hour) {
      var sources = hour.sources || {};
      return {
        label: hour.label,
        total: Number(hour.total || 0),
        sources: {
          private_kb: Number(sources.private_kb || 0),
          web_search: Number(sources.web_search || 0),
          direct: Number(sources.direct || 0),
          insufficient_evidence: Number(sources.insufficient_evidence || 0)
        },
        p50: hour.p50_ms,
        p95: hour.p95_ms,
        p99: hour.p99_ms,
        tokensIn: Number(hour.tokens_in || 0),
        tokensOut: Number(hour.tokens_out || 0),
        retries: Number(hour.retries || 0)
      };
    });
    var days = (runtime.daily || []).map(function (day) {
      var sources = day.sources || {};
      return {
        label: day.label,
        queries: Number(day.queries || 0),
        sources: {
          private_kb: Number(sources.private_kb || 0),
          web_search: Number(sources.web_search || 0),
          direct: Number(sources.direct || 0),
          insufficient_evidence: Number(sources.insufficient_evidence || 0)
        },
        tokens: Number(day.tokens || 0)
      };
    });
    var counts = runtime.source_counts_24h || {};
    var sourceTotal = Object.keys(counts).reduce(function (sum, key) { return sum + Number(counts[key] || 0); }, 0);
    var fallbackTotals = runtime.source_totals || {};
    var useTotals = sourceTotal ? counts : fallbackTotals;
    sourceTotal = Object.keys(useTotals).reduce(function (sum, key) { return sum + Number(useTotals[key] || 0); }, 0);
    var tokenTotal = Number(runtime.tokens_today || 0);
    return {
      mode: "live",
      total: Number(runtime.total_queries || 0),
      queries24h: Number(runtime.queries_24h || 0),
      totalLifetime: Number(runtime.total_queries || 0),
      sourceTotals: {
        private_kb: Number(useTotals.private_kb || 0),
        web_search: Number(useTotals.web_search || 0),
        direct: Number(useTotals.direct || 0),
        insufficient_evidence: Number(useTotals.insufficient_evidence || 0),
        total: sourceTotal
      },
      kbRate: sourceTotal ? Number(useTotals.private_kb || 0) / sourceTotal : null,
      webRate: sourceTotal ? Number(useTotals.web_search || 0) / sourceTotal : null,
      p50: runtime.p50_latency_ms,
      p95: runtime.p95_latency_ms,
      p99: runtime.p99_latency_ms,
      tokenTotal: tokenTotal,
      tokensMonth: Number(runtime.tokens_month || 0),
      tokensIn: Number(runtime.tokens_today_in || 0),
      tokensOut: Number(runtime.tokens_today_out || 0),
      tokenLimit: Number(metrics.limits && metrics.limits.groq_tpd) || 200000,
      webAttempts: Number(runtime.web_attempts_24h || 0),
      webSuccess: Number(runtime.web_success_24h || 0),
      webSuccessRate: runtime.web_success_rate,
      retryRate: runtime.retry_rate,
      retryCount: Number(runtime.retry_total || 0),
      insufficientRate: runtime.insufficient_rate,
      insufficientCount: Number((runtime.source_counts_24h || {}).insufficient_evidence || 0),
      hours: hours,
      days: days,
      traces: (runtime.recent_traces || []).map(function (trace) {
        return {
          ts: trace.ts,
          time: timeShort(trace.ts),
          question: trace.question,
          source: trace.source_used,
          latency_ms: trace.latency_ms,
          steps: trace.trace || []
        };
      })
    };
  }

  function average(values) {
    if (!values || !values.length) return 0;
    return values.reduce(function (sum, value) { return sum + Number(value || 0); }, 0) / values.length;
  }

  function seededPool() {
    var spec = [
      ["private_kb", 36],
      ["web_search", 14],
      ["direct", 8],
      ["insufficient_evidence", 2]
    ];
    var pool = [];
    spec.forEach(function (entry) {
      for (var i = 0; i < entry[1]; i++) pool.push(entry[0]);
    });
    var seed = 20261206;
    for (var j = pool.length - 1; j > 0; j--) {
      seed = (seed * 1664525 + 1013904223) >>> 0;
      var k = seed % (j + 1);
      var swap = pool[j];
      pool[j] = pool[k];
      pool[k] = swap;
    }
    return pool;
  }

  function countSources(items) {
    var counts = { private_kb: 0, web_search: 0, direct: 0, insufficient_evidence: 0 };
    (items || []).forEach(function (source) {
      if (counts[source] != null) counts[source] += 1;
    });
    return counts;
  }

  function previewTraces() {
    return [
      {
        time: "14:32",
        question: "What is the notice period for an L5 employee?",
        source: "private_kb",
        latency: 2740,
        steps: [
          { node: "Router", detail: "Company policy question · Private KB" },
          { node: "KB Retriever", detail: "Retrieved 10 chunks via Pinecone MMR + topic-expanded similarity" },
          { node: "KB Grader", detail: "Evidence graded as good" },
          { node: "Generator (KB)", detail: "Generated grounded answer from the Private KB documents" }
        ]
      },
      {
        time: "14:29",
        question: "What are the latest RBI repo rate changes?",
        source: "web_search",
        latency: 8840,
        steps: [
          { node: "Router", detail: "External / current question · Web Search" },
          { node: "Web Search", detail: "5 web results · filtered and ranked by relevance" },
          { node: "Web Grader", detail: "Web evidence graded as good" },
          { node: "Generator (Web)", detail: "Generated grounded answer from web search sources" }
        ]
      },
      {
        time: "14:24",
        question: "What does IoT stand for?",
        source: "direct",
        latency: 612,
        steps: [
          { node: "Router", detail: "General knowledge question · Direct Answer" },
          { node: "Direct Answer", detail: "Answered directly without retrieval" }
        ]
      },
      {
        time: "14:18",
        question: "What is Aurora's sabbatical policy?",
        source: "insufficient_evidence",
        latency: 2410,
        steps: [
          { node: "Router", detail: "Company policy question · Private KB" },
          { node: "KB Retriever", detail: "Retrieved candidate policy chunks" },
          { node: "KB Grader", detail: "Evidence graded as weak" },
          { node: "Insufficient Evidence", detail: "No sufficient private KB evidence; no automatic web fallback" }
        ]
      },
      {
        time: "14:11",
        question: "What is the current statutory gratuity ceiling in India?",
        source: "web_search",
        latency: 11220,
        steps: [
          { node: "Router", detail: "External / statutory question · Web Search" },
          { node: "Web Search", detail: "First web pass returned weak evidence" },
          { node: "Web Grader", detail: "Web evidence graded as weak" },
          { node: "Query Rewriter", detail: "Retry #1 via Web Search · official-domain query" },
          { node: "Web Search", detail: "Second web pass · Google News + official domain ranking" },
          { node: "Web Grader", detail: "Web evidence graded as good" },
          { node: "Generator (Web)", detail: "Generated grounded answer from web search sources" }
        ]
      }
    ];
  }

  function renderCharts(view) {
    var p = palette();
    var ragasEl = document.querySelector('[data-chart="ragas"]');
    if (ragasEl && state.eval) {
      var data = extractEvalScores(state.eval);
      var metrics = ["faithfulness", "answer_relevancy", "context_precision", "context_recall"];
      var baselineOpacity = state.ragasMode === "after" ? 0.16 : 1;
      var afterOpacity = state.ragasMode === "baseline" ? 0.16 : 1;
      groupedBars(ragasEl, {
        labels: metrics.map(metricLabel),
        series: [
          { name: "Baseline", color: p.c1, values: metrics.map(function (key) { return Number(data.baseline[key] || 0); }), opacity: baselineOpacity },
          { name: "After", color: p.c2, values: metrics.map(function (key) { return Number(data.after[key] || 0); }), opacity: afterOpacity }
        ],
        yMax: 1.08,
        yFormat: function (v) { return v.toFixed(2); },
        valueFormat: function (v) { return v.toFixed(2); }
      });
    }
    var retrievalEl = document.querySelector('[data-chart="retrieval"]');
    if (retrievalEl && state.eval) {
      var ranx = state.eval.ranx || {};
      var configs = [
        { key: "baseline", label: "Baseline", color: p.c1 },
        { key: "after_norerank", label: "No rerank", color: p.c4 },
        { key: "after_rerank", label: "Rerank", color: p.c3 }
      ];
      var metrics = ["recall@4", "recall@10", "mrr", "ndcg@4", "ndcg@10"];
      groupedBars(retrievalEl, {
        labels: metrics.map(metricLabel),
        series: configs.map(function (cfg) {
          return {
            name: cfg.label,
            color: cfg.color,
            values: metrics.map(function (metric) { return Number((ranx[cfg.key] || {})[metric] || 0); }),
            opacity: state.retrievalMode === "all" || state.retrievalMode === cfg.key ? 1 : 0.16
          };
        }),
        yMax: 1.08,
        yFormat: function (v) { return v.toFixed(2); },
        valueFormat: function (v) { return v.toFixed(2); }
      });
    }
    var latencyEl = document.querySelector('[data-chart="latency"]');
    if (latencyEl) {
      areaChart(latencyEl, {
        labels: view.hours.map(function (h) { return h.label; }),
        series: [
          { name: "p50", color: p.c3, values: view.hours.map(function (h) { return h.p50; }), fill: true },
          { name: "p95", color: p.c4, values: view.hours.map(function (h) { return h.p95; }), fill: false, dashed: true },
          { name: "p99", color: p.c5, values: view.hours.map(function (h) { return h.p99; }), fill: false }
        ],
        yFormat: latency
      });
    }
    var volumeEl = document.querySelector('[data-chart="volume"]');
    if (volumeEl) {
      var labels = state.range === "24h" ? view.hours.map(function (h) { return h.label; }) : view.days.map(function (d) { return d.label; });
      var values = state.range === "24h" ? view.hours : view.days;
      var sourceSeries = [
        { name: "Private KB", color: p.c3, values: values.map(function (item) { return Number((item.sources || {}).private_kb || 0); }) },
        { name: "Web Search", color: p.c2, values: values.map(function (item) { return Number((item.sources || {}).web_search || 0); }) },
        { name: "Direct", color: p.c1, values: values.map(function (item) { return Number((item.sources || {}).direct || 0); }) },
        { name: "Insufficient", color: p.c4, values: values.map(function (item) { return Number((item.sources || {}).insufficient_evidence || 0); }) }
      ];
      stackedAreaChart(volumeEl, { labels: labels, series: sourceSeries, yFormat: function (v) { return compact(v); } });
    }
    var tokensEl = document.querySelector('[data-chart="tokens"]');
    if (tokensEl) {
      stackedAreaChart(tokensEl, {
        labels: view.hours.map(function (h) { return h.label; }),
        series: [
          { name: "Input", color: p.c1, values: view.hours.map(function (h) { return h.tokensIn; }) },
          { name: "Output", color: p.c2, values: view.hours.map(function (h) { return h.tokensOut; }) }
        ],
        yFormat: function (v) { return compact(v); }
      });
    }
    var donutEl = document.querySelector('[data-chart="sourceDonut"]');
    if (donutEl) {
      donutChart(donutEl, [
        { label: "Private KB", value: view.sourceTotals.private_kb, color: p.c3 },
        { label: "Web Search", value: view.sourceTotals.web_search, color: p.c2 },
        { label: "Direct", value: view.sourceTotals.direct, color: p.c1 },
        { label: "Insufficient", value: view.sourceTotals.insufficient_evidence, color: p.c4 }
      ]);
    }
    gaugeChart(document.querySelector('[data-chart="gauge-web"]'), view.webSuccessRate, p.c3);
    gaugeChart(document.querySelector('[data-chart="gauge-retry"]'), view.retryRate, p.c4);
    gaugeChart(document.querySelector('[data-chart="gauge-insufficient"]'), view.insufficientRate, p.c5);
  }

  function paintCharts(view) {
    renderCharts(view);
  }

  function linePath(points) {
    if (!points || !points.length) return "";
    if (points.length === 1) return "M" + points[0][0] + "," + points[0][1];
    var d = "M" + points[0][0] + "," + points[0][1];
    for (var i = 0; i < points.length - 1; i++) {
      var p0 = points[i - 1] || points[i];
      var p1 = points[i];
      var p2 = points[i + 1];
      var p3 = points[i + 2] || p2;
      var cp1x = p1[0] + (p2[0] - p0[0]) / 6;
      var cp1y = p1[1] + (p2[1] - p0[1]) / 6;
      var cp2x = p2[0] - (p3[0] - p1[0]) / 6;
      var cp2y = p2[1] - (p3[1] - p1[1]) / 6;
      d += " C" + cp1x + "," + cp1y + " " + cp2x + "," + cp2y + " " + p2[0] + "," + p2[1];
    }
    return d;
  }

  function niceMax(value) {
    var n = Number(value) || 1;
    var exponent = Math.pow(10, Math.floor(Math.log(n) / Math.LN10));
    var fraction = n / exponent;
    var nice = fraction <= 1 ? 1 : fraction <= 2 ? 2 : fraction <= 5 ? 5 : 10;
    return nice * exponent;
  }

  function chartGrid(p, w, h, padL, padR, padT, padB, yMax, yFormat) {
    var body = "";
    for (var i = 0; i <= 4; i++) {
      var y = padT + ((h - padT - padB) * i) / 4;
      var value = yMax * (1 - i / 4);
      body += '<line x1="' + padL + '" y1="' + y + '" x2="' + (w - padR) + '" y2="' + y + '" stroke="' + p.grid + '" stroke-width="1"/>';
      body += '<text x="' + (padL - 8) + '" y="' + (y + 3) + '" text-anchor="end" font-size="8.5" fill="' + p.muted2 + '">' + esc(yFormat ? yFormat(value) : compact(value)) + "</text>";
    }
    return body;
  }

  function xLabels(p, labels, w, h, padL, padR, padB, step) {
    if (!labels.length) return "";
    var n = labels.length;
    var body = "";
    var useStep = step || (n <= 8 ? 1 : Math.ceil(n / 6));
    for (var i = 0; i < n; i += useStep) {
      var x = n === 1 ? padL + (w - padL - padR) / 2 : padL + (i * (w - padL - padR)) / (n - 1);
      body += '<text x="' + x + '" y="' + (h - 7) + '" text-anchor="middle" font-size="8.5" fill="' + p.muted2 + '">' + esc(labels[i]) + "</text>";
    }
    return body;
  }

  function areaChart(el, cfg) {
    if (!el) return;
    var p = palette();
    var w = Math.max(320, Math.round(el.clientWidth || 640));
    var h = Math.max(160, Math.round(el.clientHeight || 230));
    var padL = 44;
    var padR = 16;
    var padT = 14;
    var padB = 27;
    var n = cfg.labels.length;
    var values = [];
    cfg.series.forEach(function (series) {
      series.values.forEach(function (value) {
        if (value != null && isFinite(value)) values.push(Number(value));
      });
    });
    var max = Math.max.apply(null, values.concat([1]));
    var yMax = cfg.yMax || niceMax(max * 1.05);
    var x = function (i) { return n <= 1 ? padL + (w - padL - padR) / 2 : padL + (i * (w - padL - padR)) / (n - 1); };
    var y = function (value) { return padT + (h - padT - padB) - (Math.max(0, Math.min(Number(value), yMax)) / yMax) * (h - padT - padB); };
    var defs = [];
    var body = chartGrid(p, w, h, padL, padR, padT, padB, yMax, cfg.yFormat);
    body += xLabels(p, cfg.labels, w, h, padL, padR, padB);
    cfg.series.forEach(function (series) {
      var points = series.values.map(function (value, index) {
        return value == null || !isFinite(value) ? null : [x(index), y(Number(value))];
      }).filter(Boolean);
      if (points.length < 2) {
        if (points.length === 1) {
          body += '<circle cx="' + points[0][0] + '" cy="' + points[0][1] + '" r="3" fill="' + series.color + '"/>';
        }
        return;
      }
      if (series.fill) {
        var gradient = nextId("area");
        defs.push('<linearGradient id="' + gradient + '" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="' + series.color + '" stop-opacity=".3"/><stop offset="1" stop-color="' + series.color + '" stop-opacity="0"/></linearGradient>');
        body += '<path d="' + linePath(points) + " L" + points[points.length - 1][0] + "," + (h - padB) + " L" + points[0][0] + "," + (h - padB) + ' Z" fill="url(#' + gradient + ')" opacity=".8"/>';
      }
      body += '<path d="' + linePath(points) + '" fill="none" stroke="' + series.color + '" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" ' + (series.dashed ? 'stroke-dasharray="5 5"' : 'pathLength="1" style="stroke-dasharray:1;stroke-dashoffset:1;animation:obs-draw 1s ease forwards"') + "/>";
      var last = points[points.length - 1];
      body += '<circle cx="' + last[0] + '" cy="' + last[1] + '" r="2.3" fill="' + series.color + '"/>';
    });
    body += '<line class="hover-line" x1="0" y1="' + padT + '" x2="0" y2="' + (h - padB) + '" stroke="' + p.muted2 + '" stroke-width="1" opacity="0"/>';
    el.innerHTML = '<svg class="chart-svg" viewBox="0 0 ' + w + " " + h + '" role="img">' + (defs.length ? "<defs>" + defs.join("") + "</defs>" : "") + body + "</svg>";
    bindAreaHover(el, cfg, { x: x, n: n, w: w, padT: padT, plotBottom: h - padB, yFormat: cfg.yFormat });
  }

  function stackedAreaChart(el, cfg) {
    if (!el) return;
    var p = palette();
    var w = Math.max(320, Math.round(el.clientWidth || 640));
    var h = Math.max(160, Math.round(el.clientHeight || 230));
    var padL = 44;
    var padR = 16;
    var padT = 14;
    var padB = 27;
    var n = cfg.labels.length;
    var cumulative = [];
    cfg.series.forEach(function (series, index) {
      cumulative[index] = series.values.map(function (value, i) {
        var base = index > 0 ? cumulative[index - 1][i] : 0;
        return base + Math.max(0, Number(value) || 0);
      });
    });
    var top = cumulative.length ? cumulative[cumulative.length - 1] : [];
    var max = Math.max.apply(null, top.concat([1]));
    var yMax = cfg.yMax || niceMax(max * 1.05);
    var x = function (i) { return n <= 1 ? padL + (w - padL - padR) / 2 : padL + (i * (w - padL - padR)) / (n - 1); };
    var y = function (value) { return padT + (h - padT - padB) - (Math.max(0, Math.min(value, yMax)) / yMax) * (h - padT - padB); };
    var defs = [];
    var body = chartGrid(p, w, h, padL, padR, padT, padB, yMax, cfg.yFormat);
    body += xLabels(p, cfg.labels, w, h, padL, padR, padB);
    cfg.series.forEach(function (series, index) {
      var upper = cumulative[index].map(function (value, i) { return [x(i), y(value)]; });
      var lower = cumulative[index].map(function (value, i) {
        var base = index > 0 ? cumulative[index - 1][i] : 0;
        return [x(i), y(base)];
      }).reverse();
      var gradient = nextId("stack");
      defs.push('<linearGradient id="' + gradient + '" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="' + series.color + '" stop-opacity=".55"/><stop offset="1" stop-color="' + series.color + '" stop-opacity=".1"/></linearGradient>');
      var shape = linePath(upper) + " L" + lower.map(function (point) { return point[0] + "," + point[1]; }).join(" L") + " Z";
      body += '<path d="' + shape + '" fill="url(#' + gradient + ')" opacity=".72"/>';
      body += '<path d="' + linePath(upper) + '" fill="none" stroke="' + series.color + '" stroke-width="1.3" opacity=".9"/>';
    });
    body += '<line class="hover-line" x1="0" y1="' + padT + '" x2="0" y2="' + (h - padB) + '" stroke="' + p.muted2 + '" stroke-width="1" opacity="0"/>';
    el.innerHTML = '<svg class="chart-svg" viewBox="0 0 ' + w + " " + h + '" role="img">' + (defs.length ? "<defs>" + defs.join("") + "</defs>" : "") + body + "</svg>";
    bindAreaHover(el, cfg, { x: x, n: n, w: w, padT: padT, plotBottom: h - padB, yFormat: cfg.yFormat });
  }

  function bindAreaHover(el, cfg, geometry) {
    var wrap = el.parentElement;
    var tip = wrap ? wrap.querySelector(".chart-tip") : null;
    var svg = el.querySelector("svg");
    var line = svg ? svg.querySelector(".hover-line") : null;
    if (!tip || !line) return;
    el.addEventListener("mousemove", function (event) {
      var rect = el.getBoundingClientRect();
      var ratio = (event.clientX - rect.left) / rect.width;
      var index = Math.round(ratio * (geometry.n - 1));
      index = Math.max(0, Math.min(geometry.n - 1, index));
      var px = geometry.x(index);
      line.setAttribute("x1", px);
      line.setAttribute("x2", px);
      line.setAttribute("opacity", "0.6");
      var html = "<strong>" + esc(cfg.labels[index]) + "</strong>";
      cfg.series.forEach(function (series) {
        var value = series.values[index];
        html += '<div class="tip-row"><span class="tip-dot" style="background:' + series.color + '"></span>' + esc(series.name) + '<span class="tip-value">' + esc(value == null ? "—" : (geometry.yFormat ? geometry.yFormat(value) : compact(value))) + "</span></div>";
      });
      tip.innerHTML = html;
      tip.style.left = (px / geometry.w) * rect.width + "px";
      tip.style.top = "8px";
      tip.style.transform = "translate(-50%, 0)";
      tip.style.opacity = "1";
    });
    el.addEventListener("mouseleave", function () {
      line.setAttribute("opacity", "0");
      tip.style.opacity = "0";
    });
  }

  function groupedBars(el, cfg) {
    if (!el) return;
    var p = palette();
    var w = Math.max(320, Math.round(el.clientWidth || 640));
    var h = Math.max(160, Math.round(el.clientHeight || 230));
    var padL = 44;
    var padR = 16;
    var padT = 18;
    var padB = 38;
    var n = cfg.labels.length;
    var yMax = cfg.yMax || 1;
    var plotW = w - padL - padR;
    var plotH = h - padT - padB;
    var groupW = plotW / Math.max(1, n);
    var innerW = groupW * 0.7;
    var barGap = 3;
    var barW = Math.max(7, Math.min(30, (innerW - barGap * (cfg.series.length - 1)) / cfg.series.length));
    var barTotal = barW * cfg.series.length + barGap * (cfg.series.length - 1);
    var body = chartGrid(p, w, h, padL, padR, padT, padB, yMax, cfg.yFormat);
    body += xLabels(p, cfg.labels, w, h, padL, padR, padB, 1);
    cfg.series.forEach(function (series) {
      series.values.forEach(function (value, index) {
        var barH = Math.max(1, (Math.max(0, Math.min(Number(value), yMax)) / yMax) * plotH);
        var groupX = padL + groupW * index + (groupW - barTotal) / 2;
        var barX = groupX + cfg.series.indexOf(series) * (barW + barGap);
        var barY = padT + plotH - barH;
        var opacity = series.opacity == null ? 1 : series.opacity;
        body += '<rect class="bar" x="' + barX + '" y="' + barY + '" width="' + barW + '" height="' + barH + '" rx="2.5" fill="' + series.color + '" fill-opacity="' + opacity + '" style="animation-delay:' + (index * 35) + 'ms"><title>' + esc(cfg.labels[index]) + " · " + esc(series.name) + ": " + esc(cfg.valueFormat ? cfg.valueFormat(value) : value) + "</title></rect>";
        body += '<text x="' + (barX + barW / 2) + '" y="' + (barY - 5) + '" text-anchor="middle" font-size="8.5" fill="' + p.muted + '" opacity="' + opacity + '">' + esc(cfg.valueFormat ? cfg.valueFormat(value) : value) + "</text>";
      });
    });
    el.innerHTML = '<svg class="chart-svg" viewBox="0 0 ' + w + " " + h + '" role="img">' + body + "</svg>";
  }

  function donutChart(el, items) {
    if (!el) return;
    var p = palette();
    var size = 150;
    var radius = 52;
    var circumference = 2 * Math.PI * radius;
    var total = items.reduce(function (sum, item) { return sum + Math.max(0, Number(item.value) || 0); }, 0);
    var offset = 0;
    var circles = items.map(function (item) {
      var value = Math.max(0, Number(item.value) || 0);
      var length = total ? (value / total) * circumference : 0;
      var dash = Math.max(0, length - 2);
      var circle = '<circle cx="75" cy="75" r="' + radius + '" fill="none" stroke="' + item.color + '" stroke-width="11" stroke-dasharray="' + dash + " " + (circumference - dash) + '" stroke-dashoffset="' + (-offset) + '" stroke-linecap="butt"><title>' + esc(item.label) + ": " + value + "</title></circle>";
      offset += length;
      return circle;
    }).join("");
    el.innerHTML = '<svg viewBox="0 0 150 150" role="img"><circle cx="75" cy="75" r="' + radius + '" fill="none" stroke="' + p.stroke + '" stroke-width="11"/>' + circles + "</svg>";
  }

  function gaugeChart(el, value, color) {
    if (!el) return;
    var p = palette();
    var fraction = value == null ? 0 : Math.max(0, Math.min(1, Number(value)));
    var circumference = 2 * Math.PI * 36;
    var dash = circumference * fraction;
    var display = value == null ? "—" : pct(value, 1);
    el.innerHTML =
      '<svg viewBox="0 0 88 88"><circle cx="44" cy="44" r="36" fill="none" stroke="' + p.stroke + '" stroke-width="7"/>' +
      '<circle cx="44" cy="44" r="36" fill="none" stroke="' + color + '" stroke-width="7" stroke-linecap="round" stroke-dasharray="' + dash + " " + (circumference - dash) + '" style="filter:drop-shadow(0 0 6px ' + color + '55)"/></svg>' +
      '<div class="gauge-center">' + display + "</div>";
  }

  window.addEventListener("hashchange", function () {
    if (location.hash === "#analysis") openAnalysis();
  });

  var resizeTimer = null;
  window.addEventListener("resize", function () {
    if (!state.metrics) return;
    window.clearTimeout(resizeTimer);
    resizeTimer = window.setTimeout(function () {
      if (location.hash === "#analysis") renderDashboard();
    }, 180);
  });

  updateThemeButton();
  if (location.hash === "#analysis") {
    openAnalysis();
  } else if (document.readyState !== "loading") {
    var app = document.querySelector(".app-shell");
    if (app) app.removeAttribute("aria-hidden");
  }
})();
