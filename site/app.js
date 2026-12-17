// SPDX-License-Identifier: Apache-2.0 — Copyright 2026 Johnny Lemarquis (JOHLEM) — see NOTICE
// Reads data/grc-knowledge.json (built by scripts/grc.py build) and renders it. No dependencies.
(function () {
  "use strict";
  const $ = (id) => document.getElementById(id);

  function esc(text) {
    return String(text == null ? "" : text)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  }
  // Minimal Markdown used in the data: **bold** and `code`, after escaping.
  function md(text) {
    return esc(text).replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>").replace(/`([^`]+)`/g, "<code>$1</code>");
  }

  function tabs() {
    document.querySelectorAll(".tab").forEach((btn) => {
      btn.addEventListener("click", () => {
        document.querySelectorAll(".tab").forEach((b) => b.classList.toggle("active", b === btn));
        document.querySelectorAll(".panel").forEach((p) => { p.hidden = p.id !== btn.dataset.tab; });
      });
    });
  }

  function claims(data) {
    const sections = Object.fromEntries(data.sections.map((s) => [s.section_id, s.title]));
    data.sections.slice().sort((a, b) => a.order - b.order).forEach((s) => {
      $("section").insertAdjacentHTML("beforeend", `<option value="${esc(s.section_id)}">${esc(s.title)}</option>`);
    });
    Object.entries(data.statuses).forEach(([code, label]) => {
      $("status").insertAdjacentHTML("beforeend", `<option value="${esc(code)}">${esc(label)} ${esc(code)}</option>`);
    });
    const render = () => {
      const q = $("q").value.trim().toLowerCase();
      const sec = $("section").value;
      const st = $("status").value;
      const rows = data.claims.filter((c) =>
        (!sec || c.section_id === sec) && (!st || c.status === st) &&
        (!q || [c.id, c.claim, c.evidence, c.used_in, sections[c.section_id]].join(" ").toLowerCase().includes(q)));
      $("rows").innerHTML = rows.map((c) => `<tr>
        <td class="id">${esc(c.id)}</td><td>${md(c.claim)}</td><td class="status">${esc(c.status_label)}</td>
        <td class="evidence">${md(c.evidence)}</td><td class="id">${esc(c.checked || "—")}</td></tr>`).join("");
      $("count").textContent = `${rows.length} of ${data.claims.length} claims`;
    };
    ["q", "section", "status"].forEach((id) => $(id).addEventListener("input", render));
    render();
  }

  function timeline(data) {
    const today = new Date().toISOString().slice(0, 10);
    $("dates").innerHTML = (data.deadlines || []).map((d) => `<li class="${d.date < today ? "past" : ""}">
      <time datetime="${esc(d.date)}">${esc(d.date)}</time>
      <div>${esc(d.event)}<small>${esc(d.instrument)} · ${esc(d.kind)} · claims ${esc(d.claims.join(", "))}</small></div></li>`).join("");
  }

  function links(data) {
    $("linkrows").innerHTML = data.links.map((l) => `<tr><td class="id">${esc(l.from)}</td><td>${esc(l.relation)}</td>
      <td class="id">${esc(l.to)}</td><td>${esc(l.note)}</td><td class="id">${esc(l.claims.join(", "))}</td></tr>`).join("");
    $("openrows").innerHTML = data.open_items.slice().sort((a, b) => a.priority - b.priority)
      .map((o) => `<tr><td class="id">${esc(o.priority)}</td><td>${md(o.action)}</td><td>${esc(o.unlocks)}</td></tr>`).join("");
  }

  tabs();
  fetch("data/grc-knowledge.json")
    .then((r) => { if (!r.ok) throw new Error(r.status); return r.json(); })
    .then((data) => {
      const s = data.summary;
      const verified = ["verified", "verified-draft", "verified-bill"].reduce((n, k) => n + (s.by_status[k] || 0), 0);
      $("summary").textContent = `${s.claims} claims · ${verified} checked against stored official texts · ${s.corrected} corrected · ${s.links} cross-links`;
      claims(data); timeline(data); links(data);
    })
    .catch(() => { $("summary").textContent = "Could not load data/grc-knowledge.json."; });
})();
