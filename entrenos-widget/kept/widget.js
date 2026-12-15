const GOAL = 4, ES = "es-ES";
const P = (light, dark) => ({ light, dark });
const ACCENT = P("#D23C10", "#FF6B3D"), TRACK = P("#1A1A1A26", "#EFEFEF2E");

const FULL = { maxWidth: "infinity", maxHeight: "infinity" };
const system = ({ ground = { light: "#FFFFFF", dark: "#1F1F1F" }, well = { light: "#F4F4F4", dark: "#2C2C2C" }, ink = { light: "#1A1A1A", dark: "#EFEFEF" }, gray = { light: "#1A1A1AB3", dark: "#EFEFEFB3" }, accent = ink, muted = { light: "#1A1A1A9E", dark: "#EFEFEF8C" } } = {}) => {
  const t = (s, font, weight, o = {}) => Text(String(s), { font, weight, color: ink, lineLimit: 1, ...o }), pill = (label, color, { icon, font = 15, ...o }) => HStack({ spacing: 6, clip: "capsule", ...o }, icon ? Icon(icon, { font: 17, weight: "semibold", color }) : null, t(label, font, "semibold", { color, padding: { trailing: icon ? 4 : 0 } }));
  return { ground, well, ink, gray, accent, muted, t, second: (s, font = 15, o = {}) => t(s, font, "regular", { color: gray, ...o }),
    main: (label, action, args, o = {}) => Button({ action, args }, pill(label, ground, { height: 40, padding: { horizontal: 16 }, background: ink, ...o })),
    quiet: (label, action, args, o = {}) => Button({ action, args }, pill(label, ink, { height: 32, padding: { horizontal: 12 }, border: { color: { color: ink, opacity: 0.2 }, width: 1 }, ...o })),
    round: (icon, label, action, args, o = {}) => Button({ action, args }, Icon(icon, { label, font: 17, color: gray, width: 32, height: 32, ...o })),
    tile: (name, o = {}) => Icon(name, { font: 20, color: accent, width: 36, height: 36, background: well, cornerRadius: 12, ...o }),
    hero: (label, value, font = 34, o = {}) => VStack({ align: "leading", spacing: 2 }, t(label, 15, "regular", { color: gray }), t(value, font, "bold", { contentTransition: "numericText", accentable: true, ...o })),
    pair: (title, line, font = 15, o = {}) => VStack({ align: "leading", spacing: font > 13 ? 6 : 4, maxWidth: "infinity", frameAlign: "leading" }, t(title, font, "semibold", o), line ? t(line, font, "regular", { color: gray, ...o }) : null),
    chip: (value, font = 15, o = {}) => t(value, font, "bold", { color: ground, background: accent, cornerRadius: 10, height: 36, padding: { horizontal: 8 }, ...o }),
    box: (o, ...kids) => VStack({ align: "leading", spacing: 6, padding: 12, background: well, cornerRadius: 16, ...o }, kids),
    root: { containerBackground: { linear: [ground, ground] }, tint: accent, color: ink, lineGap: 3, padding: 4, ...FULL } }; };

const DAY = 86400000;
const dayAt = (year, month, day) => Date.UTC(year, month - 1, day) / DAY;
const FORMATS = new Map(), formatOf = (locale, options) => { const key = locale + JSON.stringify(options); if (!FORMATS.has(key)) FORMATS.set(key, new Intl.DateTimeFormat(locale, options)); return FORMATS.get(key); };
const dayOf = (when, zone) => {
  if (typeof when === "string" && /^\d{4}-\d{2}-\d{2}([T ][\d:.]+)?$/.test(when)) return dayAt(+when.slice(0, 4), +when.slice(5, 7), +when.slice(8, 10));
  if (typeof when === "number" && Math.abs(when) < 1e7) return when;
  const date = new Date(typeof when === "number" && when >= 1e9 && when < 4e9 ? when * 1000 : when ?? NaN), p = {};
  if (isNaN(date)) return NaN;
  for (const { type, value } of formatOf("en-US", { timeZone: zone, year: "numeric", month: "numeric", day: "numeric" }).formatToParts(date)) p[type] = +value;
  return dayAt(p.year, p.month, p.day);
};
const partsOf = day => { const d = new Date(day * DAY); return { year: d.getUTCFullYear(), month: d.getUTCMonth() + 1, n: d.getUTCDate(), weekday: d.getUTCDay() }; };
const sayDay = (day, locale, options = { weekday: "short", month: "short", day: "numeric" }) => formatOf(locale, { ...options, timeZone: "UTC" }).format(new Date(day * DAY));
const daysFrom = (first, n) => Array.from({ length: n }, (_, i) => first + i);
const midnights = (now, n = 3) => Array.from({ length: n }, (_, i) => { const d = new Date(now); return { at: new Date(d.getFullYear(), d.getMonth(), d.getDate() + i + 1).getTime() + 1000, state: {} }; });
const weekOf = (day, firstWeekday = 0) => daysFrom(day - (partsOf(day).weekday - firstWeekday + 7) % 7, 7);
const weekdayLabels = (locale, firstWeekday = 0, width = "narrow") => daysFrom(3 + firstWeekday, 7).map(day => sayDay(day, locale, { weekday: width }));

const { t, second, main, hero, root, ground, gray, ink } = system({ accent: ACCENT });

// The week of today, from Monday, and its count
const info = ctx => {
  const log = ctx.state.log || {}, today = dayOf(ctx.now, ctx.timeZone), days = weekOf(today, 1);
  const of = d => log[d] ?? 0, sum = ds => ds.reduce((a, d) => a + of(d), 0);
  const n = sum(days), weeks = k => Array.from({ length: k }, (_, i) => { const first = days[0] - 7 * (k - 1 - i); return { first, n: sum(daysFrom(first, 7)) }; });
  const canUndo = ctx.state.last != null && days.includes(ctx.state.last) && of(ctx.state.last) > 0;
  return { log, today, days, of, n, weeks, canUndo, left: 6 - days.indexOf(today) };
};
const verdict = n => (n >= GOAL ? "¡Meta cumplida!" : GOAL - n === 1 ? "Falta 1" : "Faltan " + (GOAL - n));
const streakOf = w => { let s = 0; for (let i = w.length - 1; i >= 0; i--) { if (w[i].n >= GOAL) s++; else if (i !== w.length - 1) break; } return s; };

widget = {
  layout: 2,
  initialState: { log: {}, last: null },
  refreshMinutes: 720,
  timeline(ctx) { return midnights(ctx.now); },
  actions: {
    add(ctx) {
      const s = ctx.state, d = dayOf(ctx.now, ctx.timeZone), log = {};
      for (const [k, v] of Object.entries(s.log || {})) if (+k > d - 120) log[k] = v;
      log[d] = (log[d] ?? 0) + 1; s.log = log; s.last = d;
    },
    undo(ctx) {
      const s = ctx.state, i = info(ctx);
      if (!i.canUndo) return;
      const log = { ...s.log }; log[s.last] -= 1; if (log[s.last] <= 0) delete log[s.last];
      s.log = log; s.last = null;
    },
  },
  render(ctx) {
    const W = ctx.width, H = ctx.height, f = ctx.family, i = info(ctx), n = i.n, done = n >= GOAL;
    const letters = weekdayLabels(ES, 1), names = weekdayLabels(ES, 1, "long");
    const ring = (d, w, big) => {
      const gap = w / (Math.PI * (d - w)) / 2 + 0.02;
      return ZStack({ width: d, height: d, label: n + " de " + GOAL + " entrenos" },
        [0, 1, 2, 3].map(k => Circle({ trim: [k / 4 + gap, (k + 1) / 4 - gap], stroke: k < n ? ACCENT : TRACK, lineWidth: w, lineCap: "round", rotation: -90, width: d - w, height: d - w, accentable: k < n })),
        VStack({ spacing: 0 }, t(n, big ? 48 : 34, "bold", { contentTransition: "numericText", accentable: true, minScale: 0.7 }), second("de " + GOAL, 15)));
    };
    const plus = (h, label = "+1 entreno") => main(label, "add", {}, { height: h, padding: 0, maxWidth: "infinity" });
    const undo = side => Button({ action: "undo", hidden: !i.canUndo }, Icon("arrow-bend-up-left", { label: "Deshacer", font: 17, weight: "semibold", color: ink, width: side, height: side, border: { color: TRACK, width: 1 }, clip: "circle" }));
    const row = (h, label) => HStack({ spacing: 8, maxWidth: "infinity", margin: { horizontal: -4, bottom: -4 } }, plus(h, label), undo(h));
    const gap = Spacer({ minLength: 8 }), card = { ...root, spacing: 0, align: "leading" };
    const week = d => HStack({ spacing: 0, maxWidth: "infinity" }, i.days.map((day, k) => {
      const c = i.of(day), isToday = day === i.today;
      return VStack({ spacing: 4, maxWidth: "infinity" },
        (isToday ? t : second)(letters[k], 13, isToday ? "semibold" : "regular", { fixedSize: true }),
        ZStack({ width: d, height: d, label: names[k] + ", " + (c ? c + (c === 1 ? " entreno" : " entrenos") : "sin entreno") },
          Circle({ fill: c ? ACCENT : TRACK }),
          isToday && !c ? Circle({ stroke: ink, lineWidth: 2, width: d - 2, height: d - 2 }) : null,
          d >= 24 && c ? t(c, 13, "bold", { color: ground }) : null));
    }));
    const segs = HStack({ spacing: 4, maxWidth: "infinity" }, [0, 1, 2, 3].map(k => Capsule({ fill: k < n ? ACCENT : TRACK, height: 8, maxWidth: "infinity" })));

    if (f === "small") return VStack(card,
      HStack({ spacing: 4 }, second("Semana", 15, { maxWidth: "infinity", frameAlign: "leading" }), Icon("barbell", { font: 17, color: ACCENT, label: "Deporte" })),
      t(n + " de " + GOAL, 34, "bold", { contentTransition: "numericText", accentable: true, minScale: 0.6, padding: { top: 2 } }),
      Spacer({ minLength: 6 }), segs, gap, row(36, "+1"));

    if (f === "medium") return HStack({ ...card, spacing: 20, align: "center" },
      ring(H - 40, 12),
      VStack({ align: "leading", spacing: 0, ...FULL },
        second("Deporte semanal"), t(verdict(n), 15, "semibold", { padding: { top: 6 } }),
        gap, week(12), gap, row(36)));

    const big = f === "extraLarge", w = i.weeks(big ? 12 : 8), hist = w.slice(0, -1).some(x => x.n > 0);
    const say = VStack({ align: "leading", spacing: 6, maxWidth: "infinity", frameAlign: "leading" },
      second("Deporte esta semana", 15, { minScale: 0.8 }), t(verdict(n), 17, "bold", { minScale: 0.8 }),
      second(i.left === 0 ? "Hoy cierra la semana" : (i.left === 1 ? "Queda 1 día" : "Quedan " + i.left + " días")));
    const chart = Chart({ type: "bar", data: w.map(x => ({ x: sayDay(x.first, ES, { day: "numeric", month: "numeric" }), y: x.n })), color: ACCENT, goal: GOAL, highlight: -1, barRadius: 4, yAxis: false, axisColor: gray, height: big ? 90 : 64, maxWidth: "infinity" });
    const ringD = Math.round(Math.min(W * (big ? 0.42 : 0.36), H * (hist ? 0.32 : 0.4)));
    const top = big ? VStack({ spacing: 16, maxWidth: "infinity" }, ring(ringD, 18, true), say) : HStack({ spacing: 20 }, ring(ringD, 14, ringD > 140), say);
    const met = w.filter(x => x.n >= GOAL).length, st = streakOf(w);
    return VStack(card, top, gap, week(28), gap,
      hist ? VStack({ align: "leading", spacing: 6, maxWidth: "infinity" }, second("Últimas " + w.length + " semanas", 13), chart) : null,
      hist && big ? HStack({ spacing: 16, padding: { top: 12 }, maxWidth: "infinity" },
        VStack({ align: "leading", spacing: 2, maxWidth: "infinity", frameAlign: "leading" }, second("Racha", 13), t(st + (st === 1 ? " semana" : " semanas"), 17, "semibold")),
        VStack({ align: "leading", spacing: 2, maxWidth: "infinity", frameAlign: "leading" }, second("Metas cumplidas", 13), t(met + " de " + w.length, 17, "semibold"))) : null,
      hist ? gap : null, row(40));
  },
  lockScreen: {
    circular: ctx => Gauge({ value: Math.min(info(ctx).n, GOAL), min: 0, max: GOAL, valueLabel: String(info(ctx).n), label: "Deporte", style: "circularCapacity" }),
    rectangular: ctx => VStack({ align: "leading", spacing: 0, maxWidth: "infinity", frameAlign: "leading" },
      Text("Deporte semanal", { font: 15, weight: "semibold", lineLimit: 1 }),
      Text(info(ctx).n + " de " + GOAL + " entrenos", { font: 15, lineLimit: 1, minScale: 0.6 }),
      Progress({ value: Math.min(info(ctx).n, GOAL), total: GOAL })),
    inline: ctx => Text("Deporte: " + info(ctx).n + " de " + GOAL, { lineLimit: 1, minScale: 0.6 }),
  },
  control: ctx => ({ title: "Sumar entreno", value: info(ctx).n + " de " + GOAL, icon: "barbell", action: "add" }),
};
