#!/usr/bin/env node
'use strict';
// hadronz command line (Node). The full desktop app is the Python package: pip install hadronz
const H = require('./hadronz');

const USAGE = `hadronz ${H.VERSION} — particle physics, CERN and the LHC

usage (hdz is the short name of hadronz):
  hadronz particle <key|list>      particle data (PDG 2024)
  hadronz chain                    CERN accelerator chain: energy, gamma, speed, field
  hadronz event [process] [seed] [pileup]
                                   generate one collision (${H.PROCESSES.join(', ')})
  hadronz higgs [lumi]             significance of the Higgs pseudo-data (fb^-1)
  hadronz --version

The desktop app with lessons, event display and the Higgs discovery: pip install hadronz`;

function massText(m) {
  if (m <= 0) return '0';
  if (m >= 1) return `${m.toFixed(2)} GeV`;
  if (m >= 1e-3) return `${(m * 1e3).toFixed(2)} MeV`;
  return `${(m * 1e6).toFixed(1)} keV`;
}

function main(argv) {
  const [cmd, ...rest] = argv;
  if (!cmd || cmd === '-h' || cmd === '--help') { console.log(USAGE); return 0; }
  if (cmd === '--version' || cmd === '-V') { console.log(`hadronz ${H.VERSION}`); return 0; }
  if (cmd === 'particle') {
    const key = rest[0] || 'list';
    if (key === 'list') {
      for (const p of H.PARTICLES.particles) console.log(`${p.key.padEnd(10)} ${p.sym.padEnd(6)} ${massText(p.mass).padStart(14)}  ${p.name.en}`);
      return 0;
    }
    const p = H.particle(key);
    console.log(`${p.sym}  ${p.name.en} / ${p.name.tr}  (PDG ${p.pdg})`);
    console.log(`  mass   ${massText(p.mass)}\n  charge ${p.q3 / 3} e   spin ${p.spin}`);
    for (const [br, prods] of p.decays || []) console.log(`  -> ${prods.join(' ').padEnd(28)} ${(br * 100).toPrecision(4)} %`);
    if (p.disc) console.log(`  discovered ${p.disc.year} · ${p.disc.where} · ${p.disc.who}`);
    return 0;
  }
  if (cmd === 'chain') {
    console.log('stage         E_kin (GeV)        gamma            beta     c - v (m/s)   f_rev (Hz)   B (T)');
    for (const r of H.accel.chainTable()) {
      console.log(`${r.key.padEnd(8)} ${r.ek.toPrecision(6).padStart(16)} ${r.gamma.toPrecision(5).padStart(12)} ` +
        `${r.beta.toFixed(10).padStart(15)} ${r.deficit.toPrecision(4).padStart(15)} ${r.frev.toFixed(0).padStart(12)} ${r.field.toFixed(3).padStart(7)}`);
    }
    return 0;
  }
  if (cmd === 'event') {
    const proc = rest[0] || 'h_gg';
    const seed = parseInt(rest[1] || '1', 10);
    const pu = parseInt(rest[2] || '0', 10);
    const ev = H.generate(proc, seed, pu);
    const s = H.summary(ev);
    console.log(`${proc}  seed ${seed}  pile-up ${pu}`);
    console.log(`  final particles ${s.n_final}  charged ${s.n_charged}`);
    if (s.prompt_mass > 0) console.log(`  mass of the prompt decay products = ${s.prompt_mass.toFixed(2)} GeV`);
    return 0;
  }
  if (cmd === 'higgs') {
    const L = parseFloat(rest[0] || '10.1');
    const z = {};
    for (const ch of H.HIGGS.ORDER) z[ch] = H.higgs.significance(ch, H.higgs.countsAt(H.higgs.history(ch), ch, L), L);
    console.log(`L = ${L} fb^-1   ` + H.HIGGS.ORDER.map((ch) => `${ch} ${z[ch].toFixed(2)}`).join('   ') +
      `   (sigma)   gamma-gamma + 4l ${H.higgs.combined(z.gg, z['4l']).toFixed(2)}   all ${H.higgs.combined(...Object.values(z)).toFixed(2)}`);
    return 0;
  }
  console.error(USAGE);
  return 2;
}

process.exitCode = main(process.argv.slice(2));
