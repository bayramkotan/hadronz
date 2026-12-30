// hadronz command line (Rust). The desktop app with lessons is the Python package: pip install hadronz
use hadronz::{accel, generate, higgs, kin, prompt_mass, PARTICLES_JSON, PROCESSES, VERSION};

fn usage() {
    println!(
        "hadronz {VERSION} — particle physics, CERN and the LHC\n\n\
usage (hdz is the short name of hadronz):\n  hadronz particle <key|list>     particle data (PDG 2024)\n  \
hadronz chain                   CERN accelerator chain\n  \
hadronz event [process] [seed] [pileup]\n                                  one collision ({})\n  \
hadronz higgs [lumi]            significance of the Higgs pseudo-data\n  hadronz --version",
        PROCESSES.join(", ")
    );
}

fn main() {
    let args: Vec<String> = std::env::args().skip(1).collect();
    let cmd = args.first().map(String::as_str).unwrap_or("");
    match cmd {
        "--version" | "-V" => println!("hadronz {VERSION}"),
        "particle" => {
            let v: serde_json::Value = serde_json::from_str(PARTICLES_JSON).expect("particle table");
            let key = args.get(1).map(String::as_str).unwrap_or("list");
            for p in v["particles"].as_array().unwrap() {
                if key == "list" || p["key"] == key {
                    println!(
                        "{:10} {:6} {:>14.6} GeV  {}",
                        p["key"].as_str().unwrap(),
                        p["sym"].as_str().unwrap(),
                        p["mass"].as_f64().unwrap(),
                        p["name"]["en"].as_str().unwrap()
                    );
                }
            }
        }
        "chain" => {
            println!("stage      E_kin (GeV)      gamma           beta    c - v (m/s)   f_rev (Hz)   B (T)");
            for (key, v) in accel::table() {
                println!(
                    "{:8} {:>13.6e} {:>10.5} {:>14.10} {:>14.4e} {:>12.0} {:>7.3}",
                    key, v[0], v[1], v[2], v[4], v[6], v[7]
                );
            }
        }
        "event" => {
            let proc = args.get(1).map(String::as_str).unwrap_or("h_gg");
            let seed: u64 = args.get(2).and_then(|s| s.parse().ok()).unwrap_or(1);
            let pu: u32 = args.get(3).and_then(|s| s.parse().ok()).unwrap_or(0);
            let ev = generate(proc, seed, pu, true);
            let fin: Vec<_> = ev.particles.iter().filter(|p| p.final_).collect();
            println!("{proc}  seed {seed}  pile-up {pu}");
            println!("  final particles {}  charged {}", fin.len(), fin.iter().filter(|p| p.q != 0).count());
            let m = prompt_mass(&ev);
            if m > 0.0 {
                println!("  mass of the prompt decay products = {m:.2} GeV");
            }
            let lead = fin.iter().map(|p| kin::pt(&p.p4)).fold(0.0, f64::max);
            println!("  leading pT {lead:.2} GeV");
        }
        "higgs" => {
            let l: f64 = args.get(1).and_then(|s| s.parse().ok()).unwrap_or(10.1);
            let mut line = format!("L = {l} fb^-1  ");
            let mut sum2 = 0.0;
            let mut z2 = 0.0;
            for ch in higgs::order() {
                let hist = higgs::history(&ch);
                let z = higgs::significance(&ch, &higgs::counts_at(&hist, &ch, l), l);
                line += &format!(" {ch} {z:.2}");
                sum2 += z * z;
                if ch == "gg" || ch == "4l" {
                    z2 += z * z;
                }
            }
            println!("{line}  (sigma)  gamma-gamma + 4l {:.2}  all {:.2}", z2.sqrt(), sum2.sqrt());
        }
        _ => usage(),
    }
}
