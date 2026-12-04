// ==UserScript==
// @name         plentyONE Artikel-UI Helper
// @namespace    amz-aufbau2026
// @version      0.1.0
// @description  Kompaktere Artikel-UI v3, schnelle Navigation (Übersicht/Schließen), Varianten-Navigation (vor/zurück) und Variantenbild.
// @match        https://*.plentymarkets-cloud01.com/*
// @match        https://*.plentyone.com/*
// @run-at       document-idle
// @grant        GM_addStyle
// @grant        GM_registerMenuCommand
// @grant        GM_getValue
// @grant        GM_setValue
// ==/UserScript==

/*
 * WICHTIG: Ungetestet gegen die echte Oberfläche – Selektoren und REST-Pfade
 * stehen bewusst gesammelt in CONFIG und müssen ggf. angepasst werden.
 * Das Script liest nur Daten (GET) und verändert nichts in plentyONE.
 */
(() => {
  'use strict';

  const CONFIG = {
    // URL-Muster: /plenty/terra/item/item/<artikelId>[/<variantenId>]
    urlPattern: /\/plenty\/terra\/item\/item\/(\d+)(?:\/(\d+))?/,
    listUrl: '/plenty/terra/item/item',
    // Wo der Token in plentyONE liegt (localStorage-Key) – ggf. anpassen.
    tokenKeys: ['accessToken', 'plentyAccessToken'],
    // REST-Pfade (relativ zum Host); {i}=Artikel-ID, {v}=Varianten-ID
    variationsPath: '/rest/items/{i}/variations?itemsPerPage=200',
    imagesPaths: [
      '/rest/items/{i}/variations/{v}/variation_images',
      '/rest/items/{i}/images',
    ],
  };

  // ---------- Kompakt-CSS (umschaltbar) ----------
  const COMPACT_CSS = `
    table td, table th { padding-top: 2px !important; padding-bottom: 2px !important; line-height: 1.2 !important; }
    select, input[type=text], input[type=number] { min-height: 24px !important; height: 24px !important; padding-top: 0 !important; padding-bottom: 0 !important; }
    .mat-mdc-tab-header, .mat-tab-header { min-height: 36px !important; }
    .mat-mdc-tab, .mat-tab-label { height: 36px !important; min-width: 80px !important; padding: 0 12px !important; }
    .mat-mdc-card, .card, .portlet { margin-bottom: 6px !important; }
    .mat-mdc-form-field-infix { min-height: 32px !important; padding-top: 4px !important; padding-bottom: 4px !important; }
  `;
  let compactEl = null;
  function setCompact(on) {
    GM_setValue('compact', on);
    if (on && !compactEl) { compactEl = GM_addStyle(COMPACT_CSS); }
    else if (!on && compactEl) { compactEl.remove(); compactEl = null; }
  }
  setCompact(GM_getValue('compact', true));
  GM_registerMenuCommand('Kompaktansicht an/aus', () => setCompact(!GM_getValue('compact', true)));

  // ---------- Hilfsfunktionen ----------
  const ids = () => {
    const m = location.pathname.match(CONFIG.urlPattern);
    return m ? { item: m[1], variation: m[2] || null } : null;
  };
  const token = () => {
    for (const k of CONFIG.tokenKeys) {
      const v = localStorage.getItem(k);
      if (v) return v.replace(/^"|"$/g, '');
    }
    return null;
  };
  async function api(path, params) {
    const t = token();
    if (!t) throw new Error('Kein Token gefunden (CONFIG.tokenKeys anpassen)');
    const url = path.replace('{i}', params.item).replace('{v}', params.variation || '');
    const r = await fetch(url, { headers: { Authorization: `Bearer ${t}` }, credentials: 'include' });
    if (!r.ok) throw new Error(`${r.status} ${url}`);
    return r.json();
  }
  const go = (item, variation) =>
    location.assign(`/plenty/terra/item/item/${item}${variation ? '/' + variation : ''}`);

  // ---------- Toolbar ----------
  const bar = document.createElement('div');
  bar.id = 'pih-bar';
  bar.style.cssText =
    'position:fixed;right:12px;bottom:12px;z-index:99999;display:none;gap:6px;align-items:center;' +
    'background:#fff;border:1px solid #bbb;border-radius:6px;padding:6px 8px;box-shadow:0 2px 8px rgba(0,0,0,.25);font:12px sans-serif';
  document.body.appendChild(bar);

  const btn = (label, title, onClick) => {
    const b = document.createElement('button');
    b.textContent = label; b.title = title;
    b.style.cssText = 'cursor:pointer;padding:2px 8px;border:1px solid #888;border-radius:4px;background:#f4f4f4';
    b.addEventListener('click', onClick);
    return b;
  };

  let variants = []; // [{id, number, name}]
  let currentKey = '';

  async function render() {
    const cur = ids();
    if (!cur) { bar.style.display = 'none'; return; }
    const key = `${cur.item}/${cur.variation}`;
    if (key === currentKey) return;
    currentKey = key;
    bar.style.display = 'flex';
    bar.replaceChildren();

    bar.append(
      btn('⟵ Übersicht', 'Zurück zur Artikelübersicht', () => (history.length > 1 ? history.back() : location.assign(CONFIG.listUrl))),
      btn('✕ Schließen', 'Artikel schließen', () => location.assign(CONFIG.listUrl)),
      btn('Hauptartikel', `Artikel ${cur.item}`, () => go(cur.item)),
    );

    if (!cur.variation) return;
    const label = document.createElement('span');
    label.textContent = `Var. ${cur.variation}`;
    bar.append(label);

    try {
      if (!variants.length || variants.item !== cur.item) {
        const res = await api(CONFIG.variationsPath, cur);
        variants = (res.entries || res || []).map(v => ({ id: String(v.id), number: v.number, name: v.name }));
        variants.item = cur.item;
      }
      const idx = variants.findIndex(v => v.id === cur.variation);
      const prev = variants[idx - 1], next = variants[idx + 1];
      bar.prepend(
        btn('◀', prev ? `Variante ${prev.number || prev.id}` : 'Keine vorherige', () => prev && go(cur.item, prev.id)),
        btn('▶', next ? `Variante ${next.number || next.id}` : 'Keine nächste', () => next && go(cur.item, next.id)),
      );
      label.textContent = `Var. ${variants[idx]?.number || cur.variation} (${idx + 1}/${variants.length})`;
    } catch (e) { console.warn('[PIH] Varianten-Navigation:', e.message); }

    showImage(cur);
  }

  // ---------- Variantenbild ----------
  async function showImage(cur) {
    document.getElementById('pih-img')?.remove();
    for (const p of CONFIG.imagesPaths) {
      try {
        const data = await api(p, cur);
        const list = Array.isArray(data) ? data : data.entries || [];
        const img = list.find(i => i.url || i.urlMiddle || i.urlPreview);
        const src = img && (img.urlPreview || img.urlMiddle || img.url);
        if (!src) continue;
        const el = document.createElement('img');
        el.id = 'pih-img'; el.src = src;
        el.style.cssText = 'position:fixed;right:12px;bottom:56px;z-index:99998;width:96px;height:96px;object-fit:contain;background:#fff;border:1px solid #bbb;border-radius:6px';
        document.body.appendChild(el);
        return;
      } catch (e) { console.warn('[PIH] Bild:', e.message); }
    }
  }

  // SPA: URL-Änderungen beobachten
  setInterval(render, 500);
  render();
})();
