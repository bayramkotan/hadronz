'use strict';
// node js/test.js — the Node port must reproduce tests/golden.json made by the Python core.
const assert = require('assert');
const H = require('./hadronz');
const G = require('../tests/golden.json');

let pass = 0, fail = 0;
function check(name, fn) {
  try { fn(); pass++; } catch (e) { fail++; console.log(`not ok - ${name}\n  ${e.message}`); }
}
const close = (a, b, tol = 1e-9) => Math.abs(a - b) <= tol * Math.max(1, Math.abs(a), Math.abs(b));

check('rng mulberry32', () => {
  const r = new H.Rng(42);
  G.rng42.forEach((v, i) => assert.ok(close(r.next(), v, 0), `#${i}`));
});
check('samplers', () => {
  const r = new H.Rng(7);
  const s = G.samplers7;
  s.gauss.forEach((v) => assert.ok(close(r.gauss(1, 2), v)));
  s.expo.forEach((v) => assert.ok(close(r.expo(3), v)));
  s.poisson_small.forEach((v) => assert.strictEqual(r.poisson(4.5), v));
  s.poisson_big.forEach((v) => assert.strictEqual(r.poisson(120), v));
  s.bw.forEach((v) => assert.ok(close(r.breitWigner(91.188, 2.4955, 60, 120), v)));
});
for (const [proc, ref] of Object.entries(G.events_seed5_pu3)) {
  check(`event ${proc}`, () => {
    const ev = H.generate(proc, 5, 3);
    assert.strictEqual(ev.particles.length, ref.particles.length, 'particle count');
    ev.particles.forEach((p, i) => {
      const r = ref.particles[i];
      assert.strictEqual(p.key, r[0], `key #${i}`);
      assert.strictEqual(p.q, r[1], `charge #${i}`);
      for (let k = 0; k < 4; k++) assert.ok(close(p.p4[k], r[2 + k], 1e-7), `p4 #${i}.${k}: ${p.p4[k]} vs ${r[2 + k]}`);
      for (let k = 0; k < 3; k++) assert.ok(close(p.vtx[k], r[6 + k], 1e-7), `vtx #${i}.${k}`);
    });
    const s = H.summary(ev);
    assert.ok(close(s.prompt_mass, ref.summary.prompt_mass, 1e-7));
  });
}
check('accelerator chain', () => {
  H.accel.chainTable().forEach((row, i) => {
    for (const k of ['ek', 'gamma', 'beta', 'p', 'deficit', 'moon_lag', 'frev', 'field']) {
      assert.ok(close(row[k], G.chain[i][k], 1e-9), `${row.key}.${k}`);
    }
  });
});
for (const ch of H.HIGGS.ORDER) {
  check(`higgs ${ch}`, () => {
    const hist = H.higgs.history(ch);
    const c = H.higgs.countsAt(hist, ch, 10.1);
    assert.deepStrictEqual(c, G.higgs[ch].counts_10_1);
    assert.deepStrictEqual(H.higgs.countsAt(hist, ch, 30), G.higgs[ch].counts_30);
    assert.ok(close(H.higgs.significance(ch, c, 10.1), G.higgs[ch].z_10_1, 1e-9));
  });
}
console.log(`# pass ${pass}\n# fail ${fail}`);
process.exitCode = fail ? 1 : 0;
