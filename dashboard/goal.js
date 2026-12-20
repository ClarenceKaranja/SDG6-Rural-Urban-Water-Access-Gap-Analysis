/* SDG 6 dashboard. Every figure shown comes from data.js, which src/build.py writes. */
(function () {
  "use strict";
  const { lineChart, scatter, bars, countryList, placeList, at, guess, SHAPES, dates } = window.SDGKit;
  const D = window.SDG_DATA, H = D.head;
  const $ = (id) => document.getElementById(id);
  const pct = (v) => `${v.toFixed(1)}%`, points = (v) => `${Math.abs(v).toFixed(1)} points`;
  const TOWN = "var(--c3)", VILLAGE = "var(--c2)";

  guess({ shape: SHAPES.person[0], size: SHAPES.person[1], columns: 20, truth: H.kenya_rural, near: 4,
    reveal: [`It is ${H.kenya_rural} of every 100.`, `That leaves ${100 - H.kenya_rural} of every 100 rural Kenyans without even basic water.`] });

  /* Village and town over time */
  const place = $("place");
  placeList(place, D, (id, c) => (c.s.rural || []).length && (c.s.urban || []).length);
  let chart;
  function draw() {
    const p = D.regions[place.value] || D.countries[place.value], last = p.s.rural[p.s.rural.length - 1], town = at(p.s.urban, last[0]);
    $("says").textContent = `${p.name} in ${last[0]}: ${pct(last[1])} of people in villages and ${town === null ? "no figure" : pct(town)} in towns have basic drinking water.`;
    const view = { series: [{ name: "Towns", colour: TOWN, values: p.s.urban }, { name: "Villages", colour: VILLAGE, values: p.s.rural }], format: pct, tick: (t) => `${t}%`,
      from: H.first, to: H.last, max: 100, height: 320, label: `${p.name}: share of people with basic drinking water in towns and villages since ${H.first}.` };
    if (chart) chart.update(view); else chart = lineChart($("lines"), view);
  }
  place.value = "SSF"; place.addEventListener("change", draw); draw();

  /* Gap then and now */
  const dots = Object.entries(D.gaps).map(([id, [x, y]]) => ({ id, name: D.countries[id].name, x, y, colour: y < x ? TOWN : y > x ? "var(--c4)" : "var(--c1)" }));
  const country = $("country"), names = Object.fromEntries(Object.entries(D.regions).map(([k, r]) => [k, r.name]));
  countryList(country, D.countries, names, (id) => id in D.gaps);
  const all = dots.flatMap((d) => [d.x, d.y]), low = Math.floor(Math.min(...all) / 5) * 5, high = Math.ceil(Math.max(...all) / 5) * 5;
  const side = (v) => (v < 0 ? `${points(v)} in favour of villages` : points(v));
  const ticks = [0, 20, 40, 60].filter((t) => t <= high);
  const plot = scatter($("scatter"), { points: dots, chosen: "KEN", x: [low, high], y: [low, high], xTicks: ticks, yTicks: ticks, line: [[low, low], [high, high]], xName: `Gap in ${H.first}, points (up: gap in ${H.last})`,
    key: [["Gap narrowed", TOWN], ["Gap widened", "var(--c4)"]], describe: (p) => `a gap of ${side(p.x)} in ${H.first} and ${side(p.y)} in ${H.last}.`,
    columns: [["Country", (p) => p.name], [`Gap in ${H.first}`, (p) => p.x.toFixed(1)], [`Gap in ${H.last}`, (p) => p.y.toFixed(1)]],
    label: `The gap between towns and villages in ${H.first} and ${H.last}, by country.`, onPick: (id) => { country.value = id; plot.update({ chosen: id }); } });
  country.value = "KEN"; country.addEventListener("change", () => plot.update({ chosen: country.value }));

  bars($("widest"), { max: 100, rows: Object.entries(D.gaps).sort((a, b) => b[1][1] - a[1][1]).slice(0, 10).map(([id]) => { const c = D.countries[id], t = at(c.s.urban, H.last), v = at(c.s.rural, H.last);
    return { name: c.name, values: [{ value: t, text: `${Math.round(t)} in towns`, colour: TOWN }, { value: v, text: `${Math.round(v)} in villages`, colour: VILLAGE }] }; }) });

  $("dates").textContent = dates(D.sources);
})();
