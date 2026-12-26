'use strict';
// hadronz — Node port of the physics core (same random numbers, same events, same Higgs data
// as the Python app; tests/golden.json checks it). No dependencies.

const PARTICLES = require('../src/hadronz/data/particles.json');

// ---------------------------------------------------------------- rng (mulberry32)
class Rng {
  constructor(seed = 1) { this.s = (seed >>> 0); }
  next() {
    this.s = (this.s + 0x6D2B79F5) >>> 0;
    let t = this.s;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  }
  uniform(a, b) { return a + (b - a) * this.next(); }
  gauss(mu = 0, sigma = 1) {
    const u1 = this.next();
    const u2 = this.next();
    const r = Math.sqrt(-2 * Math.log(1 - u1));
    return mu + sigma * r * Math.cos(2 * Math.PI * u2);
  }
  expo(mean) { return -mean * Math.log(1 - this.next()); }
  breitWigner(m, w, lo, hi) {
    if (w <= 0) return m;
    for (let i = 0; i < 1000; i++) {
      const x = m + 0.5 * w * Math.tan(Math.PI * (this.next() - 0.5));
      if (x >= lo && x <= hi) return x;
    }
    return m;
  }
  poisson(lam) {
    if (lam <= 0) return 0;
    if (lam < 30) {
      const limit = Math.exp(-lam);
      let k = 0;
      let p = 1;
      for (;;) {
        p *= this.next();
        if (p <= limit) return k;
        k += 1;
      }
    }
    return Math.max(0, Math.floor(this.gauss(lam, Math.sqrt(lam)) + 0.5));
  }
}

// ---------------------------------------------------------------- kinematics
const kin = {
  add(...vs) { const o = [0, 0, 0, 0]; for (const v of vs) for (let i = 0; i < 4; i++) o[i] += v[i]; return o; },
  mass(v) { const m2 = v[0] * v[0] - v[1] * v[1] - v[2] * v[2] - v[3] * v[3]; return m2 > 0 ? Math.sqrt(m2) : 0; },
  pt(v) { return Math.hypot(v[1], v[2]); },
  pmag(v) { return Math.sqrt(v[1] * v[1] + v[2] * v[2] + v[3] * v[3]); },
  phi(v) { return Math.atan2(v[2], v[1]); },
  eta(v) {
    const p = kin.pmag(v);
    if (p === Math.abs(v[3])) return v[3] !== 0 ? Math.sign(v[3]) * 10 : 0;
    return 0.5 * Math.log((p + v[3]) / (p - v[3]));
  },
  fromPtYPhiM(pt, y, ph, m) {
    const mt = Math.sqrt(m * m + pt * pt);
    return [mt * Math.cosh(y), pt * Math.cos(ph), pt * Math.sin(ph), mt * Math.sinh(y)];
  },
  fromPtEtaPhiM(pt, et, ph, m) {
    const px = pt * Math.cos(ph);
    const py = pt * Math.sin(ph);
    const pz = pt * Math.sinh(et);
    return [Math.sqrt(px * px + py * py + pz * pz + m * m), px, py, pz];
  },
  boost(v, bx, by, bz) {
    let b2 = bx * bx + by * by + bz * bz;
    if (b2 <= 0) return v;
    if (b2 >= 1) b2 = 1 - 1e-15;
    const g = 1 / Math.sqrt(1 - b2);
    const bp = bx * v[1] + by * v[2] + bz * v[3];
    const g2 = (g - 1) / b2;
    const E = g * (v[0] + bp);
    const k = g2 * bp + g * v[0];
    return [E, v[1] + k * bx, v[2] + k * by, v[3] + k * bz];
  },
  twoBodyP(M, m1, m2) {
    const a = M * M - (m1 + m2) ** 2;
    const b = M * M - (m1 - m2) ** 2;
    if (a <= 0) return 0;
    return Math.sqrt(a * b) / (2 * M);
  },
  decay2(parent, m1, m2, cosT, ph) {
    const M = kin.mass(parent);
    const p = kin.twoBodyP(M, m1, m2);
    const s = Math.sqrt(Math.max(0, 1 - cosT * cosT));
    const px = p * s * Math.cos(ph), py = p * s * Math.sin(ph), pz = p * cosT;
    const d1 = [Math.sqrt(p * p + m1 * m1), px, py, pz];
    const d2 = [Math.sqrt(p * p + m2 * m2), -px, -py, -pz];
    const bx = parent[1] / parent[0], by = parent[2] / parent[0], bz = parent[3] / parent[0];
    return [kin.boost(d1, bx, by, bz), kin.boost(d2, bx, by, bz)];
  },
};

// ---------------------------------------------------------------- particles
const BY_KEY = Object.fromEntries(PARTICLES.particles.map((p) => [p.key, p]));
function particle(key) {
  if (BY_KEY[key]) return BY_KEY[key];
  const base = PARTICLES.anti[key];
  if (base && BY_KEY[base]) return { ...BY_KEY[base], q3: -BY_KEY[base].q3, key, anti_of: base };
  throw new Error(`unknown particle ${key}`);
}

// ---------------------------------------------------------------- accelerator chain
const M_P = 0.93827208816;
const C = 299792458;
const MOON = 384400000;
const CHAIN = [
  { key: 'source', year: 2020, size: 0, ek: 45e-6, rho: 0, shape: 'point' },
  { key: 'linac4', year: 2020, size: 86, ek: 0.160, rho: 0, shape: 'line' },
  { key: 'psb', year: 1972, size: 157.08, ek: 2.0, rho: 8.239, shape: 'ring' },
  { key: 'ps', year: 1959, size: 628.32, ek: 26.0 - M_P, rho: 70.079, shape: 'ring' },
  { key: 'sps', year: 1976, size: 6911.5, ek: 450.0 - M_P, rho: 741.26, shape: 'ring' },
  { key: 'lhc', year: 2008, size: 26658.883, ek: 6800.0 - M_P, rho: 2803.95, shape: 'ring' },
];
const accel = {
  gamma: (ek, m = M_P) => 1 + ek / m,
  beta(ek, m = M_P) { const g = accel.gamma(ek, m); return Math.sqrt(Math.max(0, 1 - 1 / (g * g))); },
  momentum(ek, m = M_P) { const e = ek + m; return Math.sqrt(Math.max(0, e * e - m * m)); },
  speedDeficit(ek, m = M_P) { const g = accel.gamma(ek, m); return C / (g * g * (1 + accel.beta(ek, m))); },
  moonLag(ek, m = M_P) {
    const b = accel.beta(ek, m);
    return b < 0.999 ? MOON * (1 - b) : MOON / (accel.gamma(ek, m) ** 2 * (1 + b));
  },
  revFrequency: (circ, ek, m = M_P) => accel.beta(ek, m) * C / circ,
  dipoleField: (p, rho) => (rho > 0 ? p / (0.299792458 * rho) : 0),
  chainTable() {
    return CHAIN.map((st) => {
      const p = accel.momentum(st.ek);
      return {
        key: st.key, ek: st.ek, gamma: accel.gamma(st.ek), beta: accel.beta(st.ek), p,
        deficit: accel.speedDeficit(st.ek), moon_lag: accel.moonLag(st.ek),
        frev: st.shape === 'ring' ? accel.revFrequency(st.size, st.ek) : 0,
        field: st.rho > 0 ? accel.dipoleField(p, st.rho) : 0,
      };
    });
  },
};

// ---------------------------------------------------------------- event generator
const M_E = 0.00051099895, M_MU = 0.1056583755, M_PI = 0.13957039;
const M_Z = 91.1880, W_Z = 2.4955, M_W = 80.3692, W_W = 2.085, M_H = 125.20, W_H = 0.0037;
const M_T = 172.57, W_T = 1.42, M_JPSI = 3.0969, M_B_HADRON = 5.28, CTAU_B = 455e-6, SIGMA_Z_VTX = 0.045;
const LEPTON_MASS = { e: M_E, mu: M_MU };
const PROCESSES = ['h_gg', 'h_4l', 'z_mumu', 'z_ee', 'w_munu', 'w_enu', 'ttbar', 'jpsi', 'dijet', 'minbias'];

function leptonKey(fl, q) { return fl === 'e' ? (q < 0 ? 'e-' : 'e+') : (q < 0 ? 'mu-' : 'mu+'); }
function neutrinoKey(fl, anti) { const b = fl === 'e' ? 'nu_e' : 'nu_mu'; return anti ? 'anti_' + b : b; }

function generate(processName = 'h_gg', seed = 1, pileup = 0, underlying = true) {
  const rng = new Rng(seed);
  const ev = { process: processName, seed, particles: [], vertex: [0, 0, 0] };
  const add = (key, q, v, vtx, parent = -1, final = true, prompt = false, tag = '') => {
    ev.particles.push({ key, q, p4: v, vtx, parent, final, prompt, tag });
    return ev.particles.length - 1;
  };
  const resonance = (m, w, lo, hi, meanPt, sigY) => {
    const mm = rng.breitWigner(m, w, lo, hi);
    const pt = rng.expo(meanPt);
    const y = rng.gauss(0, sigY);
    const ph = rng.uniform(-Math.PI, Math.PI);
    return kin.fromPtYPhiM(pt, y, ph, mm);
  };
  const decay = (parent, m1, m2) => {
    const c = rng.uniform(-1, 1);
    const ph = rng.uniform(-Math.PI, Math.PI);
    return kin.decay2(parent, m1, m2, c, ph);
  };
  const flavor = () => (rng.next() < 0.5 ? 'e' : 'mu');
  const fragment = (key, v, vtx, parent) => {
    const pt = kin.pt(v);
    if (pt < 1e-6) return;
    const e0 = kin.eta(v), p0 = kin.phi(v);
    let n = 3 + rng.poisson(2.0 + pt / 12.0);
    if (n > 40) n = 40;
    let rest = pt;
    const shares = [];
    for (let i = 0; i < n - 1; i++) { const z = 0.15 + 0.5 * rng.next(); shares.push(rest * z); rest -= rest * z; }
    shares.push(rest);
    let origin = vtx;
    if (key === 'b') {
      const bg = Math.max(kin.pmag(v) / M_B_HADRON, 0.1);
      const L = rng.expo(bg * CTAU_B);
      const pm = kin.pmag(v);
      origin = [vtx[0] + L * v[1] / pm, vtx[1] + L * v[2] / pm, vtx[2] + L * v[3] / pm];
    }
    for (const s of shares) {
      const et = e0 + rng.gauss(0, 0.07);
      const ph = p0 + rng.gauss(0, 0.07);
      const kind = rng.next();
      if (kind < 0.34) add('gamma', 0, kin.fromPtEtaPhiM(s, et, ph, 0), origin, parent, true, false, 'jet');
      else {
        const q = rng.next() < 0.5 ? 1 : -1;
        add(q > 0 ? 'pi+' : 'pi-', q, kin.fromPtEtaPhiM(s, et, ph, M_PI), origin, parent, true, false, 'jet');
      }
    }
  };
  const soft = (n, vtx, tag) => {
    for (let i = 0; i < n; i++) {
      const pt = 0.25 + rng.expo(0.55);
      const et = rng.uniform(-2.6, 2.6);
      const ph = rng.uniform(-Math.PI, Math.PI);
      const q = rng.next() < 0.5 ? 1 : -1;
      add(q > 0 ? 'pi+' : 'pi-', q, kin.fromPtEtaPhiM(pt, et, ph, M_PI), vtx, -1, true, false, tag);
    }
  };

  const vz = rng.gauss(0, SIGMA_Z_VTX);
  const pv = [0, 0, vz];
  ev.vertex = pv;
  const p = processName;
  if (p === 'z_mumu' || p === 'z_ee') {
    const fl = p === 'z_mumu' ? 'mu' : 'e';
    const Z = resonance(M_Z, W_Z, 60, 120, 8, 1.6);
    const iz = add('Z', 0, Z, pv, -1, false);
    const m = LEPTON_MASS[fl];
    const [a, b] = decay(Z, m, m);
    add(leptonKey(fl, -1), -1, a, pv, iz, true, true);
    add(leptonKey(fl, 1), 1, b, pv, iz, true, true);
  } else if (p === 'w_enu' || p === 'w_munu') {
    const fl = p === 'w_enu' ? 'e' : 'mu';
    const W = resonance(M_W, W_W, 50, 110, 7, 1.6);
    const q = rng.next() < 0.58 ? 1 : -1;
    const iw = add(q > 0 ? 'W+' : 'W-', q, W, pv, -1, false);
    const [a, b] = decay(W, LEPTON_MASS[fl], 0);
    add(leptonKey(fl, q), q, a, pv, iw, true, true);
    add(neutrinoKey(fl, q < 0), 0, b, pv, iw, true, true);
  } else if (p === 'h_gg') {
    const Hh = resonance(M_H, W_H, 120, 130, 25, 1.4);
    const ih = add('H', 0, Hh, pv, -1, false);
    const [a, b] = decay(Hh, 0, 0);
    add('gamma', 0, a, pv, ih, true, true);
    add('gamma', 0, b, pv, ih, true, true);
  } else if (p === 'h_4l') {
    const Hh = resonance(M_H, W_H, 120, 130, 25, 1.4);
    const ih = add('H', 0, Hh, pv, -1, false);
    const m1 = rng.breitWigner(M_Z, W_Z, 40, M_H - 14);
    const m2 = rng.uniform(12, kin.mass(Hh) - m1 - 0.5);
    const [z1, z2] = decay(Hh, m1, m2);
    for (const zz of [z1, z2]) {
      const iz = add('Z', 0, zz, pv, ih, false);
      const fl = flavor();
      const m = LEPTON_MASS[fl];
      const [a, b] = decay(zz, m, m);
      add(leptonKey(fl, -1), -1, a, pv, iz, true, true);
      add(leptonKey(fl, 1), 1, b, pv, iz, true, true);
    }
  } else if (p === 'ttbar') {
    const ph1 = rng.uniform(-Math.PI, Math.PI);
    for (let k = 0; k < 2; k++) {
      const mt = rng.breitWigner(M_T, W_T, 160, 185);
      const pt = 15 + rng.expo(85);
      const y = rng.gauss(0, 1.1);
      const ph = k === 0 ? ph1 : ph1 + Math.PI + rng.gauss(0, 0.35);
      const T = kin.fromPtYPhiM(pt, y, ph, mt);
      const q = k === 0 ? 1 : -1;
      const it = add(q > 0 ? 't' : 'anti_t', q, T, pv, -1, false);
      const mw = rng.breitWigner(M_W, W_W, 60, 100);
      const [W, bq] = decay(T, mw, 4.18);
      const iw = add(q > 0 ? 'W+' : 'W-', q, W, pv, it, false);
      const ib = add(q > 0 ? 'b' : 'anti_b', 0, bq, pv, it, false);
      fragment('b', bq, pv, ib);
      if (k === 0) {
        const fl = flavor();
        const [a, b] = decay(W, LEPTON_MASS[fl], 0);
        add(leptonKey(fl, q), q, a, pv, iw, true, true);
        add(neutrinoKey(fl, q < 0), 0, b, pv, iw, true, true);
      } else {
        const [a, b] = decay(W, 0, 0);
        const ia = add('q', 0, a, pv, iw, false);
        const ib2 = add('q', 0, b, pv, iw, false);
        fragment('q', a, pv, ia);
        fragment('q', b, pv, ib2);
      }
    }
  } else if (p === 'jpsi') {
    const J = resonance(M_JPSI, 0, 3.0, 3.2, 6, 1.8);
    const ij = add('Jpsi', 0, J, pv, -1, false);
    const [a, b] = decay(J, M_MU, M_MU);
    add('mu-', -1, a, pv, ij, true, true);
    add('mu+', 1, b, pv, ij, true, true);
  } else if (p === 'dijet') {
    const pt = 25 + rng.expo(30);
    const y1 = rng.gauss(0, 1.3);
    const y2 = rng.gauss(0, 1.3);
    const ph = rng.uniform(-Math.PI, Math.PI);
    for (const [y, pp] of [[y1, ph], [y2, ph + Math.PI]]) {
      const key = rng.next() < 0.6 ? 'g' : 'q';
      const v = kin.fromPtYPhiM(pt * (1 + rng.gauss(0, 0.05)), y, pp, 0);
      const i = add(key, 0, v, pv, -1, false);
      fragment(key, v, pv, i);
    }
  }
  if (underlying) soft(rng.poisson(p !== 'minbias' ? 9.0 : 14.0), pv, 'ue');
  for (let i = 0; i < pileup; i++) {
    const vtx = [0, 0, rng.gauss(0, SIGMA_Z_VTX)];
    soft(rng.poisson(5.0), vtx, 'pu');
  }
  return ev;
}

function summary(ev) {
  const fin = ev.particles.filter((p) => p.final);
  const prompt = fin.filter((p) => p.prompt && !p.key.startsWith('nu') && !p.key.startsWith('anti_nu'));
  const m = prompt.length >= 2 ? kin.mass(kin.add(...prompt.map((p) => p.p4))) : 0;
  return { process: ev.process, seed: ev.seed, n_final: fin.length, n_charged: fin.filter((p) => p.q !== 0).length,
    prompt_mass: m };
}

// ---------------------------------------------------------------- Higgs pseudo-data
const HSPEC = require('../src/hadronz/data/higgs_channels.json');
const HIGGS = {
  M_H: 125.20, LMAX: 30, NSTEP: 300, CH: HSPEC.channels, ORDER: HSPEC.order,
  SEED: Object.fromEntries(Object.entries(HSPEC.channels).map(([k, v]) => [k, v.seed])),
};
const gpdf = (x, mu, s) => Math.exp(-0.5 * ((x - mu) / s) ** 2) / (s * Math.sqrt(2 * Math.PI));
const higgs = {
  centers(ch) {
    const c = HIGGS.CH[ch];
    const n = Math.round((c.hi - c.lo) / c.width);
    return Array.from({ length: n }, (_, i) => c.lo + (i + 0.5) * c.width);
  },
  peak: (ch) => (HIGGS.CH[ch].mu !== undefined ? HIGGS.CH[ch].mu : HIGGS.M_H),
  expectedBg(ch, m) {
    const c = HIGGS.CH[ch];
    const w = c.width;
    let total = 0;
    for (const comp of c.bg) {
      if (comp[0] === 'exp') total += comp[1] * Math.exp(-(m - c.lo) / comp[2]) * w;
      else if (comp[0] === 'gauss') total += comp[1] * gpdf(m, comp[2], comp[3]) * w;
      else if (comp[0] === 'sigmoid') total += comp[1] / (1 + Math.exp(-(m - comp[2]) / comp[3])) * w;
      else total += comp[1] * w;
    }
    return total;
  },
  expectedSig(ch, m) { const c = HIGGS.CH[ch]; return c.sig * gpdf(m, higgs.peak(ch), c.res) * c.width; },
  accumulate(ch, steps, seed = 2012, withSignal = true) {
    const rng = new Rng(seed);
    const xs = higgs.centers(ch);
    const counts = new Array(xs.length).fill(0);
    const out = [];
    let prev = 0;
    for (const L of steps) {
      const dl = L - prev;
      prev = L;
      xs.forEach((m, i) => {
        let lam = higgs.expectedBg(ch, m) * dl;
        if (withSignal) lam += higgs.expectedSig(ch, m) * dl;
        counts[i] += rng.poisson(lam);
      });
      out.push([L, counts.slice()]);
    }
    return out;
  },
  history(ch, seed) {
    const steps = Array.from({ length: HIGGS.NSTEP }, (_, i) => HIGGS.LMAX * (i + 1) / HIGGS.NSTEP);
    return higgs.accumulate(ch, steps, seed === undefined ? HIGGS.SEED[ch] : seed);
  },
  countsAt(hist, ch, lumi) {
    const i = Math.round(lumi / HIGGS.LMAX * HIGGS.NSTEP) - 1;
    if (i < 0) return new Array(higgs.centers(ch).length).fill(0);
    return hist[Math.min(i, HIGGS.NSTEP - 1)][1];
  },
  fitBackground(ch, counts, maskCenter = HIGGS.M_H) {
    const c = HIGGS.CH[ch];
    const maskHalf = c.mask !== undefined ? c.mask : 6;
    const xs = higgs.centers(ch);
    let sw = 0, swx = 0, swy = 0, swxx = 0, swxy = 0;
    xs.forEach((m, i) => {
      const n = counts[i];
      if (Math.abs(m - maskCenter) < maskHalf || n <= 0) return;
      const x = m - c.lo, y = Math.log(n), w = n;
      sw += w; swx += w * x; swy += w * y; swxx += w * x * x; swxy += w * x * y;
    });
    const d = sw * swxx - swx * swx;
    if (sw <= 0 || Math.abs(d) < 1e-12) return [0, 0];
    const slope = (sw * swxy - swx * swy) / d;
    const inter = (swy - slope * swx) / sw;
    return [Math.exp(inter), -slope];
  },
  backgroundCurve(ch, counts, lumi) {
    const xs = higgs.centers(ch);
    if (HIGGS.CH[ch].fit === 'sideband') {
      const [A, k] = higgs.fitBackground(ch, counts);
      const lo = HIGGS.CH[ch].lo;
      return xs.map((m) => A * Math.exp(-k * (m - lo)));
    }
    return xs.map((m) => higgs.expectedBg(ch, m) * lumi);
  },
  asimovZ(s, b) {
    if (s <= 0 || b <= 0) return 0;
    return Math.sqrt(Math.max(0, 2 * ((s + b) * Math.log(1 + s / b) - s)));
  },
  significance(ch, counts, lumi) {
    const c = HIGGS.CH[ch];
    const mh = higgs.peak(ch);
    const bg = higgs.backgroundCurve(ch, counts, lumi);
    const half = c.window * c.res;
    let n = 0, b = 0;
    higgs.centers(ch).forEach((m, i) => {
      if (Math.abs(m - mh) <= half + 0.5 * c.width) { n += counts[i]; b += bg[i]; }
    });
    const s = n - b;
    return s > 0 ? higgs.asimovZ(s, b) : 0;
  },
  combined: (...zs) => Math.sqrt(zs.reduce((a, z) => a + z * z, 0)),
};

const VERSION = require('../package.json').version;

module.exports = { VERSION, Rng, kin, particle, PARTICLES, accel, PROCESSES, generate, summary, higgs, HIGGS };
