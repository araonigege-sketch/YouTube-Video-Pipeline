// node qa.cjs <build_dir> <out_dir> <samples.json>
// For each sample {k, t, clip}: seek the timeline, show only that clip, and report the on-screen boxes of
// characters, items, labels, photos, cards and pencil writing (getBoundingClientRect, after every transform).
// Saves two screenshots per sample: the frame as seen (f_k.png) and the frame with all text hidden (bg_k.png),
// so the background behind each line of text can be measured for contrast.
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
(async () => {
  const [build, outDir, samplesFile] = process.argv.slice(2);
  const samples = JSON.parse(fs.readFileSync(samplesFile, 'utf8'));
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  await pg.addInitScript(() => { window.__timelines = window.__timelines || {}; });
  await pg.goto('file://' + path.resolve(build, 'index.html'));
  for (let i = 0; i < 100 && !(await pg.evaluate(() => !!(window.__timelines && window.__timelines.main))); i++) await pg.waitForTimeout(200);
  await pg.evaluate(() => document.fonts.ready);
  const report = [];
  for (const s of samples) {
    const found = await pg.evaluate(({ t, clip }) => {
      window.__timelines.main.seek(t, false);
      document.querySelectorAll('.clip[data-start]').forEach(el => {
        const a = +el.dataset.start, d = +el.dataset.duration;
        el.style.visibility = (t >= a && t < a + d) ? 'visible' : 'hidden';
      });
      const root = document.getElementById(clip);
      if (!root) return [];
      const shown = el => {                       // effectively visible (no fully transparent ancestor inside the clip)
        for (let e = el; e && e !== root; e = e.parentElement) {
          const cs = getComputedStyle(e);
          if (cs.display === 'none' || +cs.opacity < 0.05 || (e.getAttribute && e.getAttribute('opacity') === '0')) return false;
        }
        return true;
      };
      const out = [];
      const add = (kind, el, extra) => {
        if (!shown(el)) return;
        const r = el.getBoundingClientRect();
        if (r.width < 4 || r.height < 4) return;
        out.push(Object.assign({ kind, id: el.id || '', x0: r.left, y0: r.top, x1: r.right, y1: r.bottom }, extra || {}));
      };
      root.querySelectorAll('g[id$="-pos"]').forEach(e => add('character', e));
      root.querySelectorAll('g[id]').forEach(e => { if (/^i\d+$/.test(e.id)) add('item', e, { bleed: e.getAttribute('data-bleed') === '1' }); });
      root.querySelectorAll('.txi').forEach(e => {
        const cs = getComputedStyle(e);
        add('label', e, { color: cs.color, plain: cs.backgroundColor === 'rgba(0, 0, 0, 0)', text: e.textContent.slice(0, 40) });
      });
      root.querySelectorAll('.polaroid').forEach(e => add('photo', e));
      root.querySelectorAll('.newscard').forEach(e => add('card', e));
      root.querySelectorAll('text[id^="hw"]').forEach(e => {
        const r = document.getElementById(e.id + 'r');
        const written = r ? +r.getAttribute('width') : 1;
        if (written > 2) add('writing', e, { color: e.getAttribute('fill'), text: e.textContent.slice(0, 40) });
      });
      // owner 2026-12-24: cards must never cover a character's face. Look at a grid of points over each face and find
      // what is painted on top there: anything that is not part of a character, and shows, covers it.
      const hitAll = document.getElementById('qa-hit') || document.head.appendChild(Object.assign(document.createElement('style'), { id: 'qa-hit' }));
      hitAll.textContent = '#' + clip + ' * { pointer-events: auto !important; }';
      root.querySelectorAll('g[id$="-head"]').forEach(h => {
        if (!shown(h)) return;
        const r = h.getBoundingClientRect();
        if (r.width < 20) return;
        const by = {};
        let n = 0;
        for (let i = 0; i < 7; i++) for (let j = 0; j < 7; j++) {
          const x = r.left + r.width * (0.2 + 0.1 * i), y = r.top + r.height * (0.3 + 0.09 * j);
          if (x < 0 || y < 0 || x > 1919 || y > 1079) continue;
          n++;
          for (const el of document.elementsFromPoint(x, y)) {
            if (!root.contains(el) || el === root || el.tagName === 'svg' || !shown(el)) continue;
            if (el.closest('g[id$="-pos"]')) break;                         // the character itself (or another one)
            if (el.closest('g[id^="pc"]')) continue;                        // the pencil passing by
            const box = el.closest('.txi, .polaroid, .newscard, g[id^="hw"], text[id^="hw"], g[id^="i"]');
            if (!box) continue;                                             // the set
            const q = getComputedStyle(el);
            if (el instanceof SVGElement && q.fill === 'none' && q.stroke === 'none') continue;
            const key = box.id || box.className;
            by[key] = by[key] || { n: 0, text: (box.textContent || '').trim().slice(0, 40), kind: box.matches('g[id^="i"]') ? 'item' : 'card' };
            by[key].n++;
            break;
          }
        }
        for (const [k, v] of Object.entries(by)) if (n) out.push({ kind: 'cover', id: k, by: v.kind, text: v.text, frac: v.n / n, x0: r.left, y0: r.top, x1: r.right, y1: r.bottom });
      });
      hitAll.textContent = '';
      return out;
    }, s);
    await pg.screenshot({ path: path.join(outDir, `f_${s.k}.png`) });
    await pg.evaluate(() => { document.querySelectorAll('text[id^="hw"], .txi').forEach(e => { e.dataset.qv = e.style.visibility; e.style.visibility = 'hidden'; }); });
    await pg.screenshot({ path: path.join(outDir, `bg_${s.k}.png`) });
    await pg.evaluate(() => { document.querySelectorAll('text[id^="hw"], .txi').forEach(e => { e.style.visibility = e.dataset.qv || ''; }); });
    report.push({ k: s.k, t: s.t, clip: s.clip, found });
  }
  fs.writeFileSync(path.join(outDir, 'boxes.json'), JSON.stringify(report));
  await b.close();
})();
