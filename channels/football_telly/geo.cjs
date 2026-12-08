// Map outlines for the `map` page: node geo.cjs '<json>' -> {paths:[{name,d}], pins:[[x,y]]}
// json: {focus: ["United Kingdom"], show: ["France", ...], center: [lon, lat], scale: 4200, pins: [[lon, lat]]}
const path = require("path");
const root = path.resolve(__dirname, "../..");
const d3 = require(path.join(root, "node_modules/d3-geo"));
const topo = require(path.join(root, "node_modules/topojson-client"));
const world = require(path.join(root, "node_modules/world-atlas/countries-50m.json"));
const a = JSON.parse(process.argv[2]);
const feats = topo.feature(world, world.objects.countries).features;
const proj = d3.geoMercator().center(a.center).scale(a.scale).translate([960, 540]);
const gp = d3.geoPath(proj);
const want = new Set([...(a.focus || []), ...(a.show || [])]);
const paths = feats.filter(f => want.has(f.properties.name))
  .map(f => ({ name: f.properties.name, focus: (a.focus || []).includes(f.properties.name), d: gp(f) }));
const pins = (a.pins || []).map(p => proj(p).map(v => Math.round(v * 10) / 10));
process.stdout.write(JSON.stringify({ paths, pins }));
