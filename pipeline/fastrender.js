// Frame renderer for pipeline/fastrender.py. Draws only the graphics, on a transparent layer, several browsers at once, and
// re-uses the last picture while nothing moves; ffmpeg lays the layer over the shot's footage clip, which never enters the browser.
// (Exception: glass elements, CSS backdrop-filter, need the footage behind them; those shots are drawn over footage stills.)
// Job file: {html, fps, workers, end, browser, tmp, units: [{out, clip, skip, f0, f1, vis: [[f0,f1]...], edges: [f...]}]}
const { chromium } = require('playwright');
const { spawn, execFileSync } = require('child_process');
const fs = require('fs');
const path = require('path');
const job = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const fps = job.fps;
const SW = 'flags=accurate_rnd+full_chroma_int+bicubic';
const PLAIN = 'setparams=color_primaries=unknown:color_trc=unknown:colorspace=unknown';   // tags in a PNG make Chrome shift its colours
const T709 = 'setparams=colorspace=bt709:color_primaries=bt709:color_trc=bt709:range=tv';

function ff(args, stdin) {
  const p = spawn('ffmpeg', ['-v', 'error', '-y', ...args], { stdio: [stdin ? 'pipe' : 'ignore', 'inherit', 'inherit'] });
  p.done = new Promise((ok, no) => p.on('close', c => c ? no(new Error('ffmpeg failed: ' + args.join(' '))) : ok()));
  p.done.catch(() => 0);
  if (stdin) p.stdin.on('error', () => 0);
  return p;
}

async function openPage() {
  const browser = await chromium.launch({ executablePath: job.browser || undefined, args: ['--allow-file-access-from-files', '--force-color-profile=srgb', '--disable-lcd-text', '--font-render-hinting=none', '--hide-scrollbars'] });
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
  await page.route(/base\.mp4|audio\.wav/, r => r.abort());
  await page.addInitScript(() => { window.__timelines = {}; });
  await page.goto('file://' + job.html, { waitUntil: 'load' });
  await page.evaluate(async end => {
    await document.fonts.load('16px Inter');
    await Promise.all([...document.fonts].map(f => f.load().catch(() => 0)));
    await document.fonts.ready;
    const v = document.getElementById('base'), im = document.createElement('img');
    im.id = 'base'; im.style.display = 'none'; v.replaceWith(im); window.__base = im;
    document.documentElement.style.background = document.body.style.background = 'transparent';
    const vo = document.getElementById('vo'); if (vo) vo.remove();
    window.__clips = [...document.querySelectorAll('.clip')].map(e => [e, +e.dataset.start, +e.dataset.start + +e.dataset.duration]);
    window.__glass = __clips.filter(c => [c[0], ...c[0].querySelectorAll('*')].some(e => { const b = getComputedStyle(e).backdropFilter; return b && b !== 'none'; }));
    // times when something moves: every tween, in absolute time (the filler that sets the length is not one)
    window.__moves = window.__timelines.main.getChildren(true, true, false).filter(x => {
      const t = x.targets()[0]; return t instanceof Element || x.totalDuration() < end - 0.1;
    }).map(x => { let s = x.startTime(), p = x.parent; while (p && p !== window.__timelines.main) { s += p.startTime(); p = p.parent; } return [s, s + x.totalDuration()]; });
  }, job.end);
  const imgs = await page.evaluate(async () => { const bad = []; for (const i of document.images) if (i.id !== 'base') await i.decode().catch(() => bad.push(i.src)); return bad; });
  if (imgs.length) throw new Error('images that do not load: ' + imgs.join(', '));
  const cdp = await page.context().newCDPSession(page);
  await cdp.send('Emulation.setDefaultBackgroundColorOverride', { color: { r: 0, g: 0, b: 0, a: 0 } });
  const w = { browser, page, cdp };
  w.blank = await draw(w, -1e6, null);
  return w;
}

async function draw(w, f, still) {
  await w.page.evaluate(async ([t, still]) => {
    if (still) { __base.src = 'file://' + still; await __base.decode(); }
    __base.style.display = still ? '' : 'none';
    window.__timelines.main.totalTime(Math.max(0, t), false);
    for (const [e, a, b] of __clips) { const v = t >= a - 1e-6 && t < b - 1e-6 ? '' : 'none'; if (e.style.display !== v) e.style.display = v; }
  }, [f / fps, still]);
  const r = await w.cdp.send('Page.captureScreenshot', { format: 'png', optimizeForSpeed: true });
  return Buffer.from(r.data, 'base64');
}

async function unit(w, u, st) {
  const n = u.f1 - u.f0, tmp = u.out + '.part.mp4', dir = path.join(job.tmp, path.basename(u.out, '.mp4'));
  const [glass, moves] = await w.page.evaluate(([a, b]) => [window.__glass.some(c => c[1] < b && c[2] > a),
    window.__moves.filter(m => m[1] >= a - 1 && m[0] <= b + 1)], [u.f0 / fps, u.f1 / fps]);
  const cut = `trim=start_frame=${u.skip}:end_frame=${u.skip + n},setpts=PTS-STARTPTS`;
  if (glass) {
    fs.mkdirSync(dir, { recursive: true });
    await ff(['-threads', '2', '-i', u.clip, '-vf', `${cut},scale=in_color_matrix=bt709:in_range=tv:${SW},format=rgb24,${PLAIN}`, '-fps_mode', 'passthrough',
      '-compression_level', '1', path.join(dir, '%05d.png')]).done;
  }
  const toYuv = `${PLAIN},scale=in_range=pc:out_range=tv:out_color_matrix=bt709:${SW}`;
  // Chrome writes opaque pictures as RGB and see-through ones as RGBA; a change mid-shot would restart the overlay graph and
  // drop frames, so a first ffmpeg turns every picture into the same raw RGBA.
  const raw = spawn('ffmpeg', ['-v', 'error', '-f', 'image2pipe', '-c:v', 'png', '-framerate', String(fps), '-i', '-', '-vf', 'format=rgba', '-f', 'rawvideo', '-'],
    { stdio: ['pipe', 'pipe', 'inherit'] });
  raw.stdin.on('error', () => 0);
  const enc = ff(['-i', u.clip, '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', '1920x1080', '-framerate', String(fps), '-i', '-', '-filter_complex',
    `[0:v]${cut}[b];[1:v]${toYuv},format=yuva420p[g];[b][g]overlay=format=yuv420:shortest=1,${T709}`,
    '-frames:v', String(n), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-threads', '3', '-pix_fmt', 'yuv420p', '-r', String(fps), tmp], true);
  raw.stdout.pipe(enc.stdin);
  let gone = false;
  const wake = []; enc.on('close', () => { gone = true; wake.splice(0).forEach(r => r()); });
  raw.stdin.on('drain', () => wake.splice(0).forEach(r => r()));
  const moving = f => moves.some(m => m[1] >= (f - 1) / fps - 0.002 && m[0] <= f / fps + 0.002);
  const edges = new Set(u.edges);
  let last = null;
  for (let f = u.f0; f < u.f1; f++) {
    let png;
    if (!u.vis.some(v => f >= v[0] && f < v[1])) { png = w.blank; last = null; }
    else if (!glass && last && !moving(f) && !edges.has(f)) { png = last; st.held++; }
    else { png = last = await draw(w, f, glass ? path.join(dir, String(f - u.f0 + 1).padStart(5, '0') + '.png') : null); st.drawn++; }
    if (gone) break;
    if (!raw.stdin.write(png)) await new Promise(r => wake.push(r));
  }
  raw.stdin.end();
  await enc.done;
  const got = +execFileSync('ffprobe', ['-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=nb_frames', '-of', 'csv=p=0', tmp]).toString().trim();
  if (got !== n) throw new Error(`${u.out}: ${got} frames, wanted ${n}`);
  fs.rmSync(dir, { recursive: true, force: true });
  fs.renameSync(tmp, u.out);
}

(async () => {
  const st = { drawn: 0, held: 0 }, queue = job.units.slice(), total = queue.length;
  let left = total;
  await Promise.all([...Array(Math.min(job.workers, total))].map(async () => {
    const w = await openPage();
    for (let u; (u = queue.shift());) {
      const t = Date.now();
      await unit(w, u, st);
      console.log(`${total - --left}/${total} ${path.basename(u.out)} ${u.f1 - u.f0}f ${((Date.now() - t) / 1000).toFixed(1)}s`);
    }
    await w.browser.close();
  }));
  console.log(`drawn ${st.drawn}, held ${st.held}`);
})().catch(e => { console.error(e); process.exit(1); });
