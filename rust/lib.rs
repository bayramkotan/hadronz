//! hadronz — Rust port of the physics core: the same mulberry32 random numbers, the same
//! proton–proton events, the same CERN accelerator chain and the same Higgs pseudo-data as the
//! Python app (tests read tests/golden.json).

use std::f64::consts::PI;

pub const VERSION: &str = env!("CARGO_PKG_VERSION");
pub const PARTICLES_JSON: &str = include_str!("../src/hadronz/data/particles.json");

// ------------------------------------------------------------------ rng
#[derive(Clone, Debug)]
pub struct Rng {
    s: u32,
}

impl Rng {
    pub fn new(seed: u64) -> Self {
        Rng { s: (seed & 0xFFFF_FFFF) as u32 }
    }
    pub fn next(&mut self) -> f64 {
        self.s = self.s.wrapping_add(0x6D2B_79F5);
        let mut t = self.s;
        t = (t ^ (t >> 15)).wrapping_mul(t | 1);
        t ^= t.wrapping_add((t ^ (t >> 7)).wrapping_mul(t | 61));
        ((t ^ (t >> 14)) as f64) / 4294967296.0
    }
    pub fn uniform(&mut self, a: f64, b: f64) -> f64 {
        a + (b - a) * self.next()
    }
    pub fn gauss(&mut self, mu: f64, sigma: f64) -> f64 {
        let u1 = self.next();
        let u2 = self.next();
        let r = (-2.0 * (1.0 - u1).ln()).sqrt();
        mu + sigma * r * (2.0 * PI * u2).cos()
    }
    pub fn expo(&mut self, mean: f64) -> f64 {
        -mean * (1.0 - self.next()).ln()
    }
    pub fn breit_wigner(&mut self, m: f64, w: f64, lo: f64, hi: f64) -> f64 {
        if w <= 0.0 {
            return m;
        }
        for _ in 0..1000 {
            let x = m + 0.5 * w * (PI * (self.next() - 0.5)).tan();
            if x >= lo && x <= hi {
                return x;
            }
        }
        m
    }
    pub fn poisson(&mut self, lam: f64) -> i64 {
        if lam <= 0.0 {
            return 0;
        }
        if lam < 30.0 {
            let limit = (-lam).exp();
            let mut k = 0i64;
            let mut p = 1.0;
            loop {
                p *= self.next();
                if p <= limit {
                    return k;
                }
                k += 1;
            }
        }
        let g = self.gauss(lam, lam.sqrt());
        ((g + 0.5).floor() as i64).max(0)
    }
}

// ------------------------------------------------------------------ kinematics
pub type P4 = [f64; 4];

pub mod kin {
    use super::P4;
    pub fn add(vs: &[P4]) -> P4 {
        let mut o = [0.0; 4];
        for v in vs {
            for i in 0..4 {
                o[i] += v[i];
            }
        }
        o
    }
    pub fn mass(v: &P4) -> f64 {
        let m2 = v[0] * v[0] - v[1] * v[1] - v[2] * v[2] - v[3] * v[3];
        if m2 > 0.0 { m2.sqrt() } else { 0.0 }
    }
    pub fn pt(v: &P4) -> f64 {
        v[1].hypot(v[2])
    }
    pub fn pmag(v: &P4) -> f64 {
        (v[1] * v[1] + v[2] * v[2] + v[3] * v[3]).sqrt()
    }
    pub fn phi(v: &P4) -> f64 {
        v[2].atan2(v[1])
    }
    pub fn eta(v: &P4) -> f64 {
        let p = pmag(v);
        if p == v[3].abs() {
            return if v[3] != 0.0 { 10.0f64.copysign(v[3]) } else { 0.0 };
        }
        0.5 * ((p + v[3]) / (p - v[3])).ln()
    }
    pub fn from_pt_y_phi_m(pt: f64, y: f64, ph: f64, m: f64) -> P4 {
        let mt = (m * m + pt * pt).sqrt();
        [mt * y.cosh(), pt * ph.cos(), pt * ph.sin(), mt * y.sinh()]
    }
    pub fn from_pt_eta_phi_m(pt: f64, et: f64, ph: f64, m: f64) -> P4 {
        let px = pt * ph.cos();
        let py = pt * ph.sin();
        let pz = pt * et.sinh();
        [(px * px + py * py + pz * pz + m * m).sqrt(), px, py, pz]
    }
    pub fn boost(v: &P4, bx: f64, by: f64, bz: f64) -> P4 {
        let mut b2 = bx * bx + by * by + bz * bz;
        if b2 <= 0.0 {
            return *v;
        }
        if b2 >= 1.0 {
            b2 = 1.0 - 1e-15;
        }
        let g = 1.0 / (1.0 - b2).sqrt();
        let bp = bx * v[1] + by * v[2] + bz * v[3];
        let g2 = (g - 1.0) / b2;
        let e = g * (v[0] + bp);
        let k = g2 * bp + g * v[0];
        [e, v[1] + k * bx, v[2] + k * by, v[3] + k * bz]
    }
    pub fn two_body_p(big_m: f64, m1: f64, m2: f64) -> f64 {
        let a = big_m * big_m - (m1 + m2).powi(2);
        let b = big_m * big_m - (m1 - m2).powi(2);
        if a <= 0.0 {
            return 0.0;
        }
        (a * b).sqrt() / (2.0 * big_m)
    }
    pub fn decay2(parent: &P4, m1: f64, m2: f64, cos_t: f64, ph: f64) -> (P4, P4) {
        let big_m = mass(parent);
        let p = two_body_p(big_m, m1, m2);
        let s = (1.0 - cos_t * cos_t).max(0.0).sqrt();
        let (px, py, pz) = (p * s * ph.cos(), p * s * ph.sin(), p * cos_t);
        let d1 = [(p * p + m1 * m1).sqrt(), px, py, pz];
        let d2 = [(p * p + m2 * m2).sqrt(), -px, -py, -pz];
        let (bx, by, bz) = (parent[1] / parent[0], parent[2] / parent[0], parent[3] / parent[0]);
        (boost(&d1, bx, by, bz), boost(&d2, bx, by, bz))
    }
}

// ------------------------------------------------------------------ accelerator chain
pub mod accel {
    pub const M_P: f64 = 0.93827208816;
    pub const C: f64 = 299_792_458.0;
    pub const MOON: f64 = 384_400_000.0;
    pub struct Stage {
        pub key: &'static str,
        pub size: f64,
        pub ek: f64,
        pub rho: f64,
        pub ring: bool,
    }
    pub fn chain() -> Vec<Stage> {
        vec![
            Stage { key: "source", size: 0.0, ek: 45e-6, rho: 0.0, ring: false },
            Stage { key: "linac4", size: 86.0, ek: 0.160, rho: 0.0, ring: false },
            Stage { key: "psb", size: 157.08, ek: 2.0, rho: 8.239, ring: true },
            Stage { key: "ps", size: 628.32, ek: 26.0 - M_P, rho: 70.079, ring: true },
            Stage { key: "sps", size: 6911.5, ek: 450.0 - M_P, rho: 741.26, ring: true },
            Stage { key: "lhc", size: 26658.883, ek: 6800.0 - M_P, rho: 2803.95, ring: true },
        ]
    }
    pub fn gamma(ek: f64) -> f64 {
        1.0 + ek / M_P
    }
    pub fn beta(ek: f64) -> f64 {
        let g = gamma(ek);
        (1.0 - 1.0 / (g * g)).max(0.0).sqrt()
    }
    pub fn momentum(ek: f64) -> f64 {
        let e = ek + M_P;
        (e * e - M_P * M_P).max(0.0).sqrt()
    }
    pub fn speed_deficit(ek: f64) -> f64 {
        let g = gamma(ek);
        C / (g * g * (1.0 + beta(ek)))
    }
    pub fn moon_lag(ek: f64) -> f64 {
        let b = beta(ek);
        if b < 0.999 { MOON * (1.0 - b) } else { MOON / (gamma(ek).powi(2) * (1.0 + b)) }
    }
    pub fn rev_frequency(circ: f64, ek: f64) -> f64 {
        beta(ek) * C / circ
    }
    pub fn dipole_field(p: f64, rho: f64) -> f64 {
        if rho > 0.0 { p / (0.299792458 * rho) } else { 0.0 }
    }
    /// (key, ek, gamma, beta, p, c - v, moon lag, f_rev, field)
    pub fn table() -> Vec<(&'static str, [f64; 8])> {
        chain()
            .iter()
            .map(|s| {
                let p = momentum(s.ek);
                (
                    s.key,
                    [
                        s.ek,
                        gamma(s.ek),
                        beta(s.ek),
                        p,
                        speed_deficit(s.ek),
                        moon_lag(s.ek),
                        if s.ring { rev_frequency(s.size, s.ek) } else { 0.0 },
                        if s.rho > 0.0 { dipole_field(p, s.rho) } else { 0.0 },
                    ],
                )
            })
            .collect()
    }
}

// ------------------------------------------------------------------ event generator
#[derive(Clone, Debug)]
pub struct Particle {
    pub key: String,
    pub q: i32,
    pub p4: P4,
    pub vtx: [f64; 3],
    pub parent: i64,
    pub final_: bool,
    pub prompt: bool,
    pub tag: &'static str,
}

#[derive(Clone, Debug)]
pub struct Event {
    pub process: String,
    pub seed: u64,
    pub particles: Vec<Particle>,
}

pub const PROCESSES: [&str; 10] =
    ["h_gg", "h_4l", "z_mumu", "z_ee", "w_munu", "w_enu", "ttbar", "jpsi", "dijet", "minbias"];

const M_E: f64 = 0.00051099895;
const M_MU: f64 = 0.1056583755;
const M_PI: f64 = 0.13957039;
const M_Z: f64 = 91.1880;
const W_Z: f64 = 2.4955;
const M_W: f64 = 80.3692;
const W_W: f64 = 2.085;
const M_H: f64 = 125.20;
const W_H: f64 = 0.0037;
const M_T: f64 = 172.57;
const W_T: f64 = 1.42;
const M_JPSI: f64 = 3.0969;
const M_B_HADRON: f64 = 5.28;
const CTAU_B: f64 = 455e-6;
const SIGMA_Z_VTX: f64 = 0.045;

fn lepton_mass(fl: &str) -> f64 {
    if fl == "e" { M_E } else { M_MU }
}
fn lepton_key(fl: &str, q: i32) -> &'static str {
    match (fl, q < 0) {
        ("e", true) => "e-",
        ("e", false) => "e+",
        (_, true) => "mu-",
        _ => "mu+",
    }
}
fn neutrino_key(fl: &str, anti: bool) -> &'static str {
    match (fl, anti) {
        ("e", false) => "nu_e",
        ("e", true) => "anti_nu_e",
        (_, false) => "nu_mu",
        _ => "anti_nu_mu",
    }
}

struct Gen {
    rng: Rng,
    ev: Event,
}

impl Gen {
    #[allow(clippy::too_many_arguments)]
    fn add(&mut self, key: &str, q: i32, v: P4, vtx: [f64; 3], parent: i64, final_: bool, prompt: bool,
           tag: &'static str) -> i64 {
        self.ev.particles.push(Particle { key: key.to_string(), q, p4: v, vtx, parent, final_, prompt, tag });
        self.ev.particles.len() as i64 - 1
    }
    fn resonance(&mut self, m: f64, w: f64, lo: f64, hi: f64, mean_pt: f64, sig_y: f64) -> P4 {
        let mm = self.rng.breit_wigner(m, w, lo, hi);
        let pt = self.rng.expo(mean_pt);
        let y = self.rng.gauss(0.0, sig_y);
        let ph = self.rng.uniform(-PI, PI);
        kin::from_pt_y_phi_m(pt, y, ph, mm)
    }
    fn decay(&mut self, parent: &P4, m1: f64, m2: f64) -> (P4, P4) {
        let c = self.rng.uniform(-1.0, 1.0);
        let ph = self.rng.uniform(-PI, PI);
        kin::decay2(parent, m1, m2, c, ph)
    }
    fn flavor(&mut self) -> &'static str {
        if self.rng.next() < 0.5 { "e" } else { "mu" }
    }
    fn fragment(&mut self, key: &str, v: P4, vtx: [f64; 3], parent: i64) {
        let pt = kin::pt(&v);
        if pt < 1e-6 {
            return;
        }
        let e0 = kin::eta(&v);
        let p0 = kin::phi(&v);
        let mut n = 3 + self.rng.poisson(2.0 + pt / 12.0);
        if n > 40 {
            n = 40;
        }
        let mut rest = pt;
        let mut shares = Vec::new();
        for _ in 0..(n - 1) {
            let z = 0.15 + 0.5 * self.rng.next();
            shares.push(rest * z);
            rest -= rest * z;
        }
        shares.push(rest);
        let mut origin = vtx;
        if key == "b" {
            let bg = (kin::pmag(&v) / M_B_HADRON).max(0.1);
            let l = self.rng.expo(bg * CTAU_B);
            let pm = kin::pmag(&v);
            origin = [vtx[0] + l * v[1] / pm, vtx[1] + l * v[2] / pm, vtx[2] + l * v[3] / pm];
        }
        for s in shares {
            let et = e0 + self.rng.gauss(0.0, 0.07);
            let ph = p0 + self.rng.gauss(0.0, 0.07);
            let kind = self.rng.next();
            if kind < 0.34 {
                self.add("gamma", 0, kin::from_pt_eta_phi_m(s, et, ph, 0.0), origin, parent, true, false, "jet");
            } else {
                let q = if self.rng.next() < 0.5 { 1 } else { -1 };
                let k = if q > 0 { "pi+" } else { "pi-" };
                self.add(k, q, kin::from_pt_eta_phi_m(s, et, ph, M_PI), origin, parent, true, false, "jet");
            }
        }
    }
    fn soft(&mut self, n: i64, vtx: [f64; 3], tag: &'static str) {
        for _ in 0..n {
            let pt = 0.25 + self.rng.expo(0.55);
            let et = self.rng.uniform(-2.6, 2.6);
            let ph = self.rng.uniform(-PI, PI);
            let q = if self.rng.next() < 0.5 { 1 } else { -1 };
            let k = if q > 0 { "pi+" } else { "pi-" };
            self.add(k, q, kin::from_pt_eta_phi_m(pt, et, ph, M_PI), vtx, -1, true, false, tag);
        }
    }
}

/// One proton–proton bunch crossing: hard collision, underlying event and pile-up.
pub fn generate(process: &str, seed: u64, pileup: u32, underlying: bool) -> Event {
    let mut g = Gen { rng: Rng::new(seed), ev: Event { process: process.to_string(), seed, particles: vec![] } };
    let vz = g.rng.gauss(0.0, SIGMA_Z_VTX);
    let pv = [0.0, 0.0, vz];
    match process {
        "z_mumu" | "z_ee" => {
            let fl = if process == "z_mumu" { "mu" } else { "e" };
            let z = g.resonance(M_Z, W_Z, 60.0, 120.0, 8.0, 1.6);
            let iz = g.add("Z", 0, z, pv, -1, false, false, "");
            let m = lepton_mass(fl);
            let (a, b) = g.decay(&z, m, m);
            g.add(lepton_key(fl, -1), -1, a, pv, iz, true, true, "");
            g.add(lepton_key(fl, 1), 1, b, pv, iz, true, true, "");
        }
        "w_enu" | "w_munu" => {
            let fl = if process == "w_enu" { "e" } else { "mu" };
            let w = g.resonance(M_W, W_W, 50.0, 110.0, 7.0, 1.6);
            let q = if g.rng.next() < 0.58 { 1 } else { -1 };
            let iw = g.add(if q > 0 { "W+" } else { "W-" }, q, w, pv, -1, false, false, "");
            let (a, b) = g.decay(&w, lepton_mass(fl), 0.0);
            g.add(lepton_key(fl, q), q, a, pv, iw, true, true, "");
            g.add(neutrino_key(fl, q < 0), 0, b, pv, iw, true, true, "");
        }
        "h_gg" => {
            let h = g.resonance(M_H, W_H, 120.0, 130.0, 25.0, 1.4);
            let ih = g.add("H", 0, h, pv, -1, false, false, "");
            let (a, b) = g.decay(&h, 0.0, 0.0);
            g.add("gamma", 0, a, pv, ih, true, true, "");
            g.add("gamma", 0, b, pv, ih, true, true, "");
        }
        "h_4l" => {
            let h = g.resonance(M_H, W_H, 120.0, 130.0, 25.0, 1.4);
            let ih = g.add("H", 0, h, pv, -1, false, false, "");
            let m1 = g.rng.breit_wigner(M_Z, W_Z, 40.0, M_H - 14.0);
            let m2 = g.rng.uniform(12.0, kin::mass(&h) - m1 - 0.5);
            let (z1, z2) = g.decay(&h, m1, m2);
            for zz in [z1, z2] {
                let iz = g.add("Z", 0, zz, pv, ih, false, false, "");
                let fl = g.flavor();
                let m = lepton_mass(fl);
                let (a, b) = g.decay(&zz, m, m);
                g.add(lepton_key(fl, -1), -1, a, pv, iz, true, true, "");
                g.add(lepton_key(fl, 1), 1, b, pv, iz, true, true, "");
            }
        }
        "ttbar" => {
            let ph1 = g.rng.uniform(-PI, PI);
            for k in 0..2 {
                let mt = g.rng.breit_wigner(M_T, W_T, 160.0, 185.0);
                let pt = 15.0 + g.rng.expo(85.0);
                let y = g.rng.gauss(0.0, 1.1);
                let ph = if k == 0 { ph1 } else { ph1 + PI + g.rng.gauss(0.0, 0.35) };
                let t = kin::from_pt_y_phi_m(pt, y, ph, mt);
                let q = if k == 0 { 1 } else { -1 };
                let it = g.add(if q > 0 { "t" } else { "anti_t" }, q, t, pv, -1, false, false, "");
                let mw = g.rng.breit_wigner(M_W, W_W, 60.0, 100.0);
                let (w, bq) = g.decay(&t, mw, 4.18);
                let iw = g.add(if q > 0 { "W+" } else { "W-" }, q, w, pv, it, false, false, "");
                let ib = g.add(if q > 0 { "b" } else { "anti_b" }, 0, bq, pv, it, false, false, "");
                g.fragment("b", bq, pv, ib);
                if k == 0 {
                    let fl = g.flavor();
                    let (a, b) = g.decay(&w, lepton_mass(fl), 0.0);
                    g.add(lepton_key(fl, q), q, a, pv, iw, true, true, "");
                    g.add(neutrino_key(fl, q < 0), 0, b, pv, iw, true, true, "");
                } else {
                    let (a, b) = g.decay(&w, 0.0, 0.0);
                    let ia = g.add("q", 0, a, pv, iw, false, false, "");
                    let ib2 = g.add("q", 0, b, pv, iw, false, false, "");
                    g.fragment("q", a, pv, ia);
                    g.fragment("q", b, pv, ib2);
                }
            }
        }
        "jpsi" => {
            let j = g.resonance(M_JPSI, 0.0, 3.0, 3.2, 6.0, 1.8);
            let ij = g.add("Jpsi", 0, j, pv, -1, false, false, "");
            let (a, b) = g.decay(&j, M_MU, M_MU);
            g.add("mu-", -1, a, pv, ij, true, true, "");
            g.add("mu+", 1, b, pv, ij, true, true, "");
        }
        "dijet" => {
            let pt = 25.0 + g.rng.expo(30.0);
            let y1 = g.rng.gauss(0.0, 1.3);
            let y2 = g.rng.gauss(0.0, 1.3);
            let ph = g.rng.uniform(-PI, PI);
            for (y, pp) in [(y1, ph), (y2, ph + PI)] {
                let key = if g.rng.next() < 0.6 { "g" } else { "q" };
                let v = kin::from_pt_y_phi_m(pt * (1.0 + g.rng.gauss(0.0, 0.05)), y, pp, 0.0);
                let i = g.add(key, 0, v, pv, -1, false, false, "");
                g.fragment(key, v, pv, i);
            }
        }
        _ => {}
    }
    if underlying {
        let n = g.rng.poisson(if process != "minbias" { 9.0 } else { 14.0 });
        g.soft(n, pv, "ue");
    }
    for _ in 0..pileup {
        let vtx = [0.0, 0.0, g.rng.gauss(0.0, SIGMA_Z_VTX)];
        let n = g.rng.poisson(5.0);
        g.soft(n, vtx, "pu");
    }
    g.ev
}

/// Invariant mass of the visible prompt decay products.
pub fn prompt_mass(ev: &Event) -> f64 {
    let vs: Vec<P4> = ev
        .particles
        .iter()
        .filter(|p| p.final_ && p.prompt && !p.key.starts_with("nu") && !p.key.starts_with("anti_nu"))
        .map(|p| p.p4)
        .collect();
    if vs.len() >= 2 { kin::mass(&kin::add(&vs)) } else { 0.0 }
}

// ------------------------------------------------------------------ Higgs pseudo-data
pub const HIGGS_JSON: &str = include_str!("../src/hadronz/data/higgs_channels.json");

pub mod higgs {
    use super::Rng;
    use serde_json::Value;
    pub const M_H: f64 = 125.20;
    pub const LMAX: f64 = 30.0;
    pub const NSTEP: usize = 300;

    fn spec() -> Value {
        serde_json::from_str(super::HIGGS_JSON).expect("higgs_channels.json")
    }
    pub fn order() -> Vec<String> {
        spec()["order"].as_array().unwrap().iter().map(|v| v.as_str().unwrap().to_string()).collect()
    }
    fn ch_spec(ch: &str) -> Value {
        spec()["channels"][ch].clone()
    }
    fn f(c: &Value, k: &str) -> f64 {
        c[k].as_f64().unwrap()
    }
    pub fn seed(ch: &str) -> u64 {
        ch_spec(ch)["seed"].as_u64().unwrap()
    }
    pub fn peak(ch: &str) -> f64 {
        ch_spec(ch)["mu"].as_f64().unwrap_or(M_H)
    }
    fn gpdf(x: f64, mu: f64, s: f64) -> f64 {
        (-0.5 * ((x - mu) / s).powi(2)).exp() / (s * (2.0 * std::f64::consts::PI).sqrt())
    }
    pub fn centers(ch: &str) -> Vec<f64> {
        let c = ch_spec(ch);
        let (lo, hi, w) = (f(&c, "lo"), f(&c, "hi"), f(&c, "width"));
        let n = ((hi - lo) / w).round() as usize;
        (0..n).map(|i| lo + (i as f64 + 0.5) * w).collect()
    }
    fn bg_one(c: &Value, m: f64) -> f64 {
        let (lo, w) = (f(c, "lo"), f(c, "width"));
        let mut total = 0.0;
        for comp in c["bg"].as_array().unwrap() {
            let a = comp.as_array().unwrap();
            let p = |i: usize| a[i].as_f64().unwrap();
            match a[0].as_str().unwrap() {
                "exp" => total += p(1) * (-(m - lo) / p(2)).exp() * w,
                "gauss" => total += p(1) * gpdf(m, p(2), p(3)) * w,
                "sigmoid" => total += p(1) / (1.0 + (-(m - p(2)) / p(3)).exp()) * w,
                _ => total += p(1) * w,
            }
        }
        total
    }
    pub fn expected_bg(ch: &str, m: f64) -> f64 {
        bg_one(&ch_spec(ch), m)
    }
    pub fn expected_sig(ch: &str, m: f64) -> f64 {
        let c = ch_spec(ch);
        f(&c, "sig") * gpdf(m, peak(ch), f(&c, "res")) * f(&c, "width")
    }
    pub fn history(ch: &str) -> Vec<Vec<i64>> {
        let c = ch_spec(ch);
        let mut rng = Rng::new(seed(ch));
        let xs = centers(ch);
        let (sig, res, w, mu) = (f(&c, "sig"), f(&c, "res"), f(&c, "width"), peak(ch));
        let mut counts = vec![0i64; xs.len()];
        let mut out = Vec::with_capacity(NSTEP);
        let mut prev = 0.0;
        for i in 0..NSTEP {
            let l = LMAX * (i as f64 + 1.0) / NSTEP as f64;
            let dl = l - prev;
            prev = l;
            for (j, m) in xs.iter().enumerate() {
                let lam = bg_one(&c, *m) * dl + sig * gpdf(*m, mu, res) * w * dl;
                counts[j] += rng.poisson(lam);
            }
            out.push(counts.clone());
        }
        out
    }
    pub fn counts_at(hist: &[Vec<i64>], ch: &str, lumi: f64) -> Vec<i64> {
        let i = (lumi / LMAX * NSTEP as f64).round() as i64 - 1;
        if i < 0 {
            return vec![0; centers(ch).len()];
        }
        hist[(i as usize).min(NSTEP - 1)].clone()
    }
    pub fn background(ch: &str, counts: &[i64], lumi: f64) -> Vec<f64> {
        let c = ch_spec(ch);
        let xs = centers(ch);
        if c["fit"].as_str() != Some("sideband") {
            return xs.iter().map(|m| bg_one(&c, *m) * lumi).collect();
        }
        let lo = f(&c, "lo");
        let mask = c["mask"].as_f64().unwrap_or(6.0);
        let (mut sw, mut swx, mut swy, mut swxx, mut swxy) = (0.0, 0.0, 0.0, 0.0, 0.0);
        for (m, n) in xs.iter().zip(counts) {
            if (m - M_H).abs() < mask || *n <= 0 {
                continue;
            }
            let x = m - lo;
            let y = (*n as f64).ln();
            let w = *n as f64;
            sw += w;
            swx += w * x;
            swy += w * y;
            swxx += w * x * x;
            swxy += w * x * y;
        }
        let d = sw * swxx - swx * swx;
        let (a, k) = if sw <= 0.0 || d.abs() < 1e-12 {
            (0.0, 0.0)
        } else {
            let slope = (sw * swxy - swx * swy) / d;
            let inter = (swy - slope * swx) / sw;
            (inter.exp(), -slope)
        };
        xs.iter().map(|m| a * (-k * (m - lo)).exp()).collect()
    }
    pub fn asimov_z(s: f64, b: f64) -> f64 {
        if s <= 0.0 || b <= 0.0 {
            return 0.0;
        }
        (2.0 * ((s + b) * (1.0 + s / b).ln() - s)).max(0.0).sqrt()
    }
    pub fn significance(ch: &str, counts: &[i64], lumi: f64) -> f64 {
        let c = ch_spec(ch);
        let (w, res, win) = (f(&c, "width"), f(&c, "res"), f(&c, "window"));
        let mh = peak(ch);
        let bg = background(ch, counts, lumi);
        let half = win * res;
        let (mut n, mut b) = (0.0, 0.0);
        for ((m, k), bb) in centers(ch).iter().zip(counts).zip(bg.iter()) {
            if (m - mh).abs() <= half + 0.5 * w {
                n += *k as f64;
                b += bb;
            }
        }
        let s = n - b;
        if s > 0.0 { asimov_z(s, b) } else { 0.0 }
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use serde_json::Value;

    fn golden() -> Value {
        let txt = std::fs::read_to_string(concat!(env!("CARGO_MANIFEST_DIR"), "/tests/golden.json"))
            .expect("tests/golden.json");
        serde_json::from_str(&txt).unwrap()
    }
    fn close(a: f64, b: f64, tol: f64) -> bool {
        (a - b).abs() <= tol * 1f64.max(a.abs()).max(b.abs())
    }

    #[test]
    fn rng_matches() {
        let g = golden();
        let mut r = Rng::new(42);
        for v in g["rng42"].as_array().unwrap() {
            assert!(close(r.next(), v.as_f64().unwrap(), 1e-15));
        }
    }

    #[test]
    fn events_match() {
        let g = golden();
        for proc in PROCESSES {
            let reference = &g["events_seed5_pu3"][proc]["particles"];
            let ev = generate(proc, 5, 3, true);
            let rows = reference.as_array().unwrap();
            assert_eq!(ev.particles.len(), rows.len(), "{proc}");
            for (p, r) in ev.particles.iter().zip(rows) {
                assert_eq!(p.key, r[0].as_str().unwrap());
                assert_eq!(p.q as i64, r[1].as_i64().unwrap());
                for k in 0..4 {
                    assert!(close(p.p4[k], r[2 + k].as_f64().unwrap(), 1e-7), "{proc} p4");
                }
            }
        }
    }

    #[test]
    fn chain_matches() {
        let g = golden();
        let names = ["ek", "gamma", "beta", "p", "deficit", "moon_lag", "frev", "field"];
        for (i, (_key, vals)) in accel::table().iter().enumerate() {
            for (j, n) in names.iter().enumerate() {
                assert!(close(vals[j], g["chain"][i][n].as_f64().unwrap(), 1e-9), "{n}");
            }
        }
    }

    #[test]
    fn higgs_matches() {
        let g = golden();
        for ch in higgs::order() {
            let ch = ch.as_str();
            let hist = higgs::history(ch);
            let c = higgs::counts_at(&hist, ch, 10.1);
            let want: Vec<i64> =
                g["higgs"][ch]["counts_10_1"].as_array().unwrap().iter().map(|v| v.as_i64().unwrap()).collect();
            assert_eq!(c, want);
            let z = higgs::significance(ch, &c, 10.1);
            assert!(close(z, g["higgs"][ch]["z_10_1"].as_f64().unwrap(), 1e-9));
        }
    }

    #[test]
    fn particles_parse() {
        let v: Value = serde_json::from_str(PARTICLES_JSON).unwrap();
        assert!(v["particles"].as_array().unwrap().len() > 30);
    }
}
