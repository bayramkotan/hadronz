use hadronz::{accel, generate, higgs, kin, prompt_mass};

fn main() {
    let ev = generate("h_4l", 7, 20, true);
    println!("{} particles, m(4ℓ) = {:.1} GeV", ev.particles.len(), prompt_mass(&ev));
    for (stage, v) in accel::table() {
        println!("{stage:8} {:>12.3} GeV  γ = {:.1}", v[0], v[1]);
    }
    for ch in higgs::order() {
        let counts = higgs::counts_at(&higgs::history(&ch), &ch, 10.1);
        println!("{ch:7} {:.2} σ", higgs::significance(&ch, &counts, 10.1));
    }
    let mu = kin::from_pt_eta_phi_m(45.0, 0.8, 1.2, 0.1057);
    println!("η = {:.2}", kin::eta(&mu));
}
