const { generateSignal } = require("generate-fractal-signal");
const DFA = require("dfa-variability");
const out = [];
let seed = 1;
for (const a of [0.5, 0.75, 1.0, 1.25]) {
  for (let i = 0; i < 200; i++) {
    const r = generateSignal({ signalLength: 150, targetAlpha: a, alphaType: "global", generator: "fourier",
      numTrials: 1, tolerance: 0, signalRange: [600, 1000], generateIntegers: false, seed: seed++ });
    const d = new DFA(r.timeSeries).compute();
    out.push({ target: a, series: r.timeSeries, js_alpha1: d.alpha1 });
  }
}
require("fs").writeFileSync("synthetic.json", JSON.stringify(out));
console.log("wrote", out.length);
