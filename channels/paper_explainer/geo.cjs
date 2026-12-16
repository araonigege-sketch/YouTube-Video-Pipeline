// node geo.cjs '<json spec>' → JSON {paths:{name:d}, points:{name:[x,y]}, lines:{name:d}, samples:{name:[[x,y],...]}}
// spec: {projection, rotate, fit:{countries:[...], pad} | scale/translate, size:[w,h], countries:[names] | "all",
//        points:{name:[lon,lat]}, arcs:{name:[[lon,lat],[lon,lat]]}, graticule:bool}
const path = require('path');
const ROOT = path.resolve(__dirname, '../..');
const d3 = require(path.join(ROOT, 'node_modules/d3-geo'));
const topo = require(path.join(ROOT, 'node_modules/topojson-client'));
const world = require(path.join(ROOT, 'node_modules/world-atlas/countries-50m.json'));
const spec = JSON.parse(process.argv[2]);
const feats = topo.feature(world, world.objects.countries).features;
const land = topo.feature(world, world.objects.land);
const byName = n => feats.find(f => f.properties.name === n) || (() => { throw new Error('no country ' + n); })();
const proj = ({ mercator: d3.geoMercator, naturalEarth: d3.geoNaturalEarth1, orthographic: d3.geoOrthographic,
  equirect: d3.geoEquirectangular, albers: d3.geoAlbers, albersUsa: d3.geoAlbersUsa })[spec.projection || 'mercator']();
if (spec.rotate && proj.rotate) proj.rotate(spec.rotate);
if (spec.parallels && proj.parallels) proj.parallels(spec.parallels);
const [W, H] = spec.size || [1920, 1080];
if (spec.fit) {
  const pad = spec.fit.pad || 80;
  const fc = { type: 'FeatureCollection', features: spec.fit.countries ? spec.fit.countries.map(byName) :
    [{ type: 'Feature', geometry: { type: 'MultiPoint', coordinates: spec.fit.points } }] };
  proj.fitExtent([[pad + (spec.fit.dx || 0), pad + (spec.fit.dy || 0)], [W - pad + (spec.fit.dx || 0), H - pad + (spec.fit.dy || 0)]], fc);
} else {
  if (spec.scale) proj.scale(spec.scale);
  if (spec.translate) proj.translate(spec.translate);
}
if (spec.clipAngle) proj.clipAngle(spec.clipAngle);
const gp = d3.geoPath(proj).digits(1);
const out = { paths: {}, points: {}, lines: {}, samples: {}, km: {} };
const names = spec.countries === 'all' ? feats.map(f => f.properties.name) : (spec.countries || []);
for (const n of names) { const d = gp(byName(n)); if (d) out.paths[n] = d; }
if (spec.land) out.paths.__land = gp(land);
if (spec.sphere) out.paths.__sphere = gp({ type: 'Sphere' });
if (spec.graticule) out.paths.__grat = gp(d3.geoGraticule10());
for (const [k, p] of Object.entries(spec.points || {})) out.points[k] = proj(p).map(v => +v.toFixed(1));
for (const [k, [a, b]] of Object.entries(spec.arcs || {})) {
  const it = d3.geoInterpolate(a, b);
  const pts = []; for (let i = 0; i <= 60; i++) pts.push(it(i / 60));
  out.lines[k] = gp({ type: 'LineString', coordinates: pts });
  out.samples[k] = pts.map(p => proj(p).map(v => +v.toFixed(1)));
  out.km[k] = Math.round(d3.geoDistance(a, b) * 6371);
}
process.stdout.write(JSON.stringify(out));
