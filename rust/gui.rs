//! hadronz-gui: a native window on the Rust core — event display, Higgs spectrum and the CERN chain.
//! Build with `cargo install hadronz --features gui` (binary `hadronz-gui`).

use eframe::egui::{self, Color32, Pos2, Stroke, Vec2};
use hadronz::{accel, generate, higgs, kin, prompt_mass, Event, PROCESSES};
use std::collections::HashMap;
use std::f64::consts::PI;

const BG: Color32 = Color32::from_rgb(11, 15, 23);
const PANEL: Color32 = Color32::from_rgb(17, 24, 38);
const LINE: Color32 = Color32::from_rgb(30, 42, 61);
const TEXT: Color32 = Color32::from_rgb(231, 236, 245);
const MUTED: Color32 = Color32::from_rgb(138, 150, 173);
const ACCENT: Color32 = Color32::from_rgb(245, 165, 36);
const CYAN: Color32 = Color32::from_rgb(63, 193, 230);
const PINK: Color32 = Color32::from_rgb(255, 92, 138);
const GREEN: Color32 = Color32::from_rgb(61, 220, 151);
const YELLOW: Color32 = Color32::from_rgb(255, 215, 94);
const HADRON: Color32 = Color32::from_rgb(159, 180, 214);
const PU: Color32 = Color32::from_rgb(74, 86, 112);
const VIOLET: Color32 = Color32::from_rgb(167, 139, 250);
const B_FIELD: f64 = 3.8;

#[derive(PartialEq, Clone, Copy)]
enum View {
    Event,
    Higgs,
    Chain,
}

struct App {
    view: View,
    tr: bool,
    process: usize,
    seed: u64,
    pileup: u32,
    event: Event,
    anim: f32,
    channel: usize,
    lumi: f64,
    hist: HashMap<String, Vec<Vec<i64>>>,
}

impl App {
    fn new(cc: &eframe::CreationContext<'_>) -> Self {
        let mut style = (*cc.egui_ctx.style()).clone();
        style.visuals = egui::Visuals::dark();
        style.visuals.panel_fill = BG;
        style.visuals.window_fill = PANEL;
        style.visuals.extreme_bg_color = Color32::from_rgb(14, 20, 32);
        style.visuals.widgets.noninteractive.bg_stroke = Stroke::new(1.0_f32, LINE);
        style.visuals.selection.bg_fill = ACCENT.linear_multiply(0.35);
        style.spacing.item_spacing = Vec2::new(10.0, 8.0);
        cc.egui_ctx.set_style(style);
        let mut fonts = egui::FontDefinitions::default();
        fonts.font_data.insert("inter".into(), std::sync::Arc::new(egui::FontData::from_static(include_bytes!("../src/hadronz/data/fonts/Inter.ttf"))));
        fonts.font_data.insert("jbmono".into(), std::sync::Arc::new(egui::FontData::from_static(include_bytes!("../src/hadronz/data/fonts/JetBrainsMono.ttf"))));
        fonts.families.entry(egui::FontFamily::Proportional).or_default().insert(0, "inter".into());
        fonts.families.entry(egui::FontFamily::Monospace).or_default().insert(0, "jbmono".into());
        cc.egui_ctx.set_fonts(fonts);
        let tr = std::env::var("LANG").map(|l| l.starts_with("tr")).unwrap_or(false);
        App {
            view: View::Event,
            tr,
            process: 0,
            seed: 1,
            pileup: 10,
            event: generate(PROCESSES[0], 1, 10, true),
            anim: 0.0,
            channel: 0,
            lumi: 10.1,
            hist: HashMap::new(),
        }
    }

    fn t<'a>(&self, tr: &'a str, en: &'a str) -> &'a str {
        if self.tr { tr } else { en }
    }

    fn regenerate(&mut self) {
        self.event = generate(PROCESSES[self.process], self.seed, self.pileup, true);
        self.anim = 0.0;
    }

    fn hist(&mut self, ch: &str) -> &Vec<Vec<i64>> {
        self.hist.entry(ch.to_string()).or_insert_with(|| higgs::history(ch))
    }
}

fn kind(key: &str, tag: &str) -> &'static str {
    if tag == "pu" {
        return "pu";
    }
    match key {
        "e-" | "e+" => "e",
        "mu-" | "mu+" => "mu",
        "gamma" => "g",
        k if k.starts_with("nu") || k.starts_with("anti_nu") => "nu",
        _ => "h",
    }
}

fn colour(k: &str) -> Color32 {
    match k {
        "e" => GREEN,
        "mu" => PINK,
        "g" => YELLOW,
        "pu" => PU,
        _ => HADRON,
    }
}

fn process_name(p: &str) -> &'static str {
    match p {
        "h_gg" => "H → γγ",
        "h_4l" => "H → ZZ* → 4ℓ",
        "z_mumu" => "Z → μμ",
        "z_ee" => "Z → ee",
        "w_munu" => "W → μν",
        "w_enu" => "W → eν",
        "ttbar" => "t t̄",
        "jpsi" => "J/ψ → μμ",
        "dijet" => "QCD dijet",
        _ => "minimum bias",
    }
}

fn channel_name(c: &str) -> &'static str {
    match c {
        "gg" => "H → γγ",
        "4l" => "H → ZZ* → 4ℓ",
        "ww" => "H → WW* → ℓνℓν",
        "tautau" => "H → ττ",
        _ => "VH, H → bb̄",
    }
}

impl eframe::App for App {
    fn update(&mut self, ctx: &egui::Context, _frame: &mut eframe::Frame) {
        let dt = ctx.input(|i| i.stable_dt).min(0.1);
        if self.anim < 1.0 {
            self.anim = (self.anim + dt / 1.4).min(1.0);
            ctx.request_repaint();
        }
        if ctx.input(|i| i.key_pressed(egui::Key::N)) && self.view == View::Event {
            self.seed += 1;
            self.regenerate();
        }
        egui::TopBottomPanel::top("top").frame(egui::Frame::default().fill(PANEL).inner_margin(12.0)).show(ctx, |ui| {
            ui.horizontal(|ui| {
                ui.label(egui::RichText::new("hadronz").size(22.0).strong().color(TEXT));
                ui.label(egui::RichText::new(format!("v{}", env!("CARGO_PKG_VERSION"))).color(MUTED).monospace());
                ui.add_space(24.0);
                let tabs = [
                    (View::Event, self.t("Olay görüntüsü", "Event display")),
                    (View::Higgs, self.t("Higgs keşfi", "Higgs discovery")),
                    (View::Chain, self.t("CERN zinciri", "CERN chain")),
                ];
                for (v, name) in tabs {
                    let txt = egui::RichText::new(name).size(15.0).color(if self.view == v { ACCENT } else { MUTED });
                    if ui.selectable_label(self.view == v, txt).clicked() {
                        self.view = v;
                    }
                }
                ui.with_layout(egui::Layout::right_to_left(egui::Align::Center), |ui| {
                    if ui.button(if self.tr { "EN" } else { "TR" }).clicked() {
                        self.tr = !self.tr;
                    }
                });
            });
        });
        match self.view {
            View::Event => self.event_view(ctx),
            View::Higgs => self.higgs_view(ctx),
            View::Chain => self.chain_view(ctx),
        }
    }
}

fn kv(ui: &mut egui::Ui, k: &str, v: String, accent: bool) {
    ui.horizontal(|ui| {
        ui.label(egui::RichText::new(k).color(MUTED));
        ui.with_layout(egui::Layout::right_to_left(egui::Align::Center), |ui| {
            ui.label(egui::RichText::new(v).monospace().color(if accent { ACCENT } else { TEXT }));
        });
    });
}

impl App {
    fn side(&self) -> egui::SidePanel {
        egui::SidePanel::right("side")
            .exact_width(300.0)
            .frame(egui::Frame::default().fill(PANEL).inner_margin(16.0))
    }

    fn event_view(&mut self, ctx: &egui::Context) {
        let mut regen = false;
        let (l_proc, l_seed, l_pu, l_new) = (
            self.t("Süreç", "Process").to_string(),
            self.t("Tohum", "Seed").to_string(),
            self.t("Pile-up", "Pile-up").to_string(),
            self.t("Yeni olay (N)", "New event (N)").to_string(),
        );
        let fin: Vec<_> = self.event.particles.iter().filter(|p| p.final_).collect();
        let n_final = fin.len();
        let n_ch = fin.iter().filter(|p| p.q != 0).count();
        let (mut mx, mut my) = (0.0, 0.0);
        for p in &fin {
            if kind(&p.key, p.tag) == "nu" {
                mx += p.p4[1];
                my += p.p4[2];
            }
        }
        let met = (mx * mx + my * my).sqrt();
        let pm = prompt_mass(&self.event);
        let labels = (
            self.t("son durum parçacığı", "final-state particles").to_string(),
            self.t("yüklü", "charged").to_string(),
            self.t("İstemli kütle", "Prompt mass").to_string(),
            self.t("Kayıp enine enerji", "Missing ET").to_string(),
        );
        self.side().show(ctx, |ui| {
            ui.label(egui::RichText::new(&l_proc).color(MUTED));
            egui::ComboBox::from_id_salt("proc").width(260.0).selected_text(process_name(PROCESSES[self.process])).show_ui(ui, |ui| {
                for (i, p) in PROCESSES.iter().enumerate() {
                    if ui.selectable_value(&mut self.process, i, process_name(p)).clicked() {
                        regen = true;
                    }
                }
            });
            ui.add_space(6.0);
            ui.horizontal(|ui| {
                ui.label(egui::RichText::new(&l_seed).color(MUTED));
                if ui.add(egui::DragValue::new(&mut self.seed).range(1..=100000)).changed() {
                    regen = true;
                }
            });
            ui.label(egui::RichText::new(&l_pu).color(MUTED));
            if ui.add(egui::Slider::new(&mut self.pileup, 0..=60)).changed() {
                regen = true;
            }
            ui.add_space(8.0);
            let b = egui::Button::new(egui::RichText::new(&l_new).strong().color(Color32::from_rgb(26, 18, 0))).fill(ACCENT);
            if ui.add_sized([268.0, 34.0], b).clicked() {
                self.seed += 1;
                regen = true;
            }
            ui.add_space(14.0);
            ui.separator();
            kv(ui, &labels.0, n_final.to_string(), false);
            kv(ui, &labels.1, n_ch.to_string(), false);
            kv(ui, &labels.2, if pm > 0.0 { format!("{:.1} GeV", pm) } else { "—".into() }, true);
            kv(ui, &labels.3, format!("{:.1} GeV", met), false);
        });
        if regen {
            self.regenerate();
        }
        let prog = self.anim as f64;
        egui::CentralPanel::default().frame(egui::Frame::default().fill(BG)).show(ctx, |ui| {
            let rect = ui.available_rect_before_wrap();
            let painter = ui.painter_at(rect);
            let c = rect.center();
            let big_r = rect.width().min(rect.height()) as f64 * 0.47;
            let f = |r: f64| (big_r * (r * 2.2).ln_1p() / (7.4f64 * 2.2).ln_1p()) as f32;
            let layers = [
                (0.04, 0.16, Color32::from_rgb(36, 52, 79)),
                (0.2, 1.1, Color32::from_rgb(27, 40, 64)),
                (1.29, 1.77, Color32::from_rgb(18, 58, 74)),
                (1.8, 2.95, Color32::from_rgb(61, 46, 18)),
                (2.95, 3.8, Color32::from_rgb(43, 47, 58)),
                (4.0, 7.4, Color32::from_rgb(58, 23, 38)),
            ];
            for (r0, r1, col) in layers.iter().rev() {
                let w = f(*r1) - f(*r0);
                painter.circle_stroke(c, f(*r0) + w / 2.0, Stroke::new(w, *col));
            }
            painter.circle_stroke(c, f(0.03), Stroke::new(1.5_f32, Color32::from_rgb(58, 70, 96)));
            let at = |r: f64, a: f64| Pos2::new(c.x + f(r) * a.cos() as f32, c.y - f(r) * a.sin() as f32);
            for p in self.event.particles.iter().filter(|p| p.final_) {
                let k = kind(&p.key, p.tag);
                if k == "nu" {
                    continue;
                }
                let pt = kin::pt(&p.p4);
                let eta = kin::eta(&p.p4);
                if pt < 0.4 || eta.abs() > 2.6 {
                    continue;
                }
                let phi = kin::phi(&p.p4);
                let col = colour(k);
                let alpha = if k == "pu" { 0.4 } else { 1.0 };
                if p.q == 0 {
                    let rend = if k == "g" { 1.29 } else { 1.8 } * prog;
                    painter.add(egui::Shape::dashed_line(&[c, at(rend, phi)], Stroke::new(if k == "g" { 2.0_f32 } else { 1.0 }, col.linear_multiply(alpha)), 6.0, 4.0));
                } else {
                    let rho = pt / (0.299792458 * B_FIELD);
                    let s = -(p.q as f64).signum();
                    let rmax = if k == "mu" { 7.4 } else if k == "e" { 1.29 } else { 1.8 } * prog;
                    let mut pts = vec![c];
                    for i in 1..=240 {
                        let a = i as f64 / 240.0 * PI;
                        let r = 2.0 * rho * (a / 2.0).sin();
                        if r > rmax || a > PI * 0.98 || (k == "mu" && r > 2.95) {
                            break;
                        }
                        pts.push(at(r, phi + s * a / 2.0));
                    }
                    if k == "mu" && prog > 0.5 {
                        if let Some(last) = pts.last().copied() {
                            let a = ((c.y - last.y) as f64).atan2((last.x - c.x) as f64);
                            pts.push(at(7.4 * prog, a));
                        }
                    }
                    let w: f32 = if k == "pu" { 0.8 } else if pt > 10.0 { 2.2 } else { 1.3 };
                    painter.add(egui::Shape::line(pts, Stroke::new(w, col.linear_multiply(alpha))));
                }
                if prog > 0.7 && k != "mu" {
                    let in_e = k == "g" || k == "e";
                    let r0 = if in_e { 1.29 } else { 1.8 };
                    let rr1 = if in_e { 1.77 } else { 2.95 };
                    let len = ((f(rr1) - f(r0)) as f64).min(6.0 + 9.0 * p.p4[0].ln_1p());
                    let a0 = at(r0, phi);
                    let a1 = Pos2::new(a0.x + len as f32 * phi.cos() as f32, a0.y - len as f32 * phi.sin() as f32);
                    let cc = if in_e { CYAN } else { ACCENT };
                    painter.line_segment([a0, a1], Stroke::new(if p.p4[0] > 20.0 { 5.0_f32 } else { 3.0 }, cc.linear_multiply(alpha)));
                }
            }
            if met > 15.0 && prog > 0.9 {
                let a = my.atan2(mx);
                let len = (big_r * 0.95).min(f(1.8) as f64 + met * 1.2) as f32;
                let end = Pos2::new(c.x + len * a.cos() as f32, c.y - len * a.sin() as f32);
                painter.add(egui::Shape::dashed_line(&[c, end], Stroke::new(3.0_f32, VIOLET), 10.0, 6.0));
                painter.text(end, egui::Align2::CENTER_BOTTOM, format!("MET {:.0} GeV", met), egui::FontId::monospace(12.0), VIOLET);
            }
            painter.text(rect.left_top() + Vec2::new(16.0, 16.0), egui::Align2::LEFT_TOP,
                format!("B = {} T · {} · seed {}", B_FIELD, process_name(PROCESSES[self.process]), self.seed),
                egui::FontId::monospace(12.0), MUTED);
        });
    }

    fn higgs_view(&mut self, ctx: &egui::Context) {
        let order = higgs::order();
        let ch = order[self.channel].clone();
        let lumi = self.lumi;
        let mut zs = Vec::new();
        for k in &order {
            let h = self.hist(k).clone();
            let counts = higgs::counts_at(&h, k, lumi);
            zs.push(higgs::significance(k, &counts, lumi));
        }
        let zc = zs.iter().map(|z| z * z).sum::<f64>().sqrt();
        let (l_ch, l_lumi, l_loc, l_comb) = (
            self.t("Kanal", "Channel").to_string(),
            self.t("Toplam ışınlık (fb⁻¹)", "Integrated luminosity (fb⁻¹)").to_string(),
            self.t("Yerel anlamlılık", "Local significance").to_string(),
            self.t("Birleşik", "Combined").to_string(),
        );
        let badge = if zc >= 5.0 { Some((self.t("KEŞİF", "DISCOVERY").to_string(), GREEN)) } else if zc >= 3.0 { Some((self.t("KANIT", "EVIDENCE").to_string(), ACCENT)) } else { None };
        self.side().show(ctx, |ui| {
            ui.label(egui::RichText::new(&l_ch).color(MUTED));
            egui::ComboBox::from_id_salt("ch").width(260.0).selected_text(channel_name(&ch)).show_ui(ui, |ui| {
                for (i, k) in order.iter().enumerate() {
                    ui.selectable_value(&mut self.channel, i, channel_name(k));
                }
            });
            ui.add_space(6.0);
            ui.label(egui::RichText::new(&l_lumi).color(MUTED));
            ui.add(egui::Slider::new(&mut self.lumi, 0.5..=30.0).fixed_decimals(1));
            ui.add_space(12.0);
            ui.separator();
            kv(ui, &l_loc, format!("{:.1} σ", zs[self.channel]), false);
            for (i, k) in order.iter().enumerate() {
                kv(ui, channel_name(k), format!("{:.1} σ", zs[i]), false);
            }
            kv(ui, &l_comb, format!("{:.1} σ", zc), true);
            if let Some((t, col)) = &badge {
                ui.add_space(8.0);
                ui.label(egui::RichText::new(t).strong().monospace().size(15.0).color(*col));
            }
        });
        let h = self.hist(&ch).clone();
        egui::CentralPanel::default().frame(egui::Frame::default().fill(BG).inner_margin(20.0)).show(ctx, |ui| {
            let rect = ui.available_rect_before_wrap();
            let painter = ui.painter_at(rect);
            let xs = higgs::centers(&ch);
            let counts = higgs::counts_at(&h, &ch, lumi);
            let bg = higgs::background(&ch, &counts, lumi);
            let sig: Vec<f64> = xs.iter().map(|m| higgs::expected_sig(&ch, *m) * lumi).collect();
            let (lo, hi) = (xs[0] - (xs[1] - xs[0]) / 2.0, xs[xs.len() - 1] + (xs[1] - xs[0]) / 2.0);
            let mut ymax: f64 = 1.0;
            for i in 0..xs.len() {
                let n = counts[i] as f64;
                ymax = ymax.max(n + n.sqrt() + 1.0).max(bg[i] + sig[i]);
            }
            ymax *= 1.12;
            let (l, r, t, b) = (rect.left() + 60.0, rect.right() - 10.0, rect.top() + 20.0, rect.bottom() - 40.0);
            let x = |m: f64| l + ((m - lo) / (hi - lo)) as f32 * (r - l);
            let y = |v: f64| b - (v / ymax) as f32 * (b - t);
            for k in 0..=4 {
                let v = ymax * k as f64 / 4.0;
                painter.line_segment([Pos2::new(l, y(v)), Pos2::new(r, y(v))], Stroke::new(1.0_f32, LINE));
                painter.text(Pos2::new(l - 8.0, y(v)), egui::Align2::RIGHT_CENTER, format!("{:.0}", v), egui::FontId::monospace(11.0), MUTED);
            }
            let step = if hi - lo > 100.0 { 25.0 } else { 10.0 };
            let mut m = (lo / step).ceil() * step;
            while m <= hi {
                painter.text(Pos2::new(x(m), b + 14.0), egui::Align2::CENTER_CENTER, format!("{:.0}", m), egui::FontId::monospace(11.0), MUTED);
                m += step;
            }
            painter.text(Pos2::new(r, b + 30.0), egui::Align2::RIGHT_CENTER, "m (GeV)", egui::FontId::proportional(12.0), MUTED);
            let bgl: Vec<Pos2> = xs.iter().zip(&bg).map(|(m, v)| Pos2::new(x(*m), y(*v))).collect();
            painter.add(egui::Shape::dashed_line(&bgl, Stroke::new(2.0_f32, CYAN), 6.0, 4.0));
            let sb: Vec<Pos2> = xs.iter().enumerate().map(|(i, m)| Pos2::new(x(*m), y(bg[i] + sig[i]))).collect();
            painter.add(egui::Shape::line(sb, Stroke::new(2.0_f32, PINK)));
            for (i, m) in xs.iter().enumerate() {
                let n = counts[i] as f64;
                if n <= 0.0 {
                    continue;
                }
                let e = n.sqrt();
                painter.line_segment([Pos2::new(x(*m), y(n + e)), Pos2::new(x(*m), y((n - e).max(0.0)))], Stroke::new(1.0_f32, TEXT));
                painter.circle_filled(Pos2::new(x(*m), y(n)), 2.6, TEXT);
            }
            painter.text(Pos2::new(l + 12.0, t + 6.0), egui::Align2::LEFT_TOP, format!("∫L dt = {:.1} fb⁻¹", lumi), egui::FontId::monospace(15.0), ACCENT);
            painter.text(Pos2::new(l + 12.0, t + 28.0), egui::Align2::LEFT_TOP, channel_name(&ch), egui::FontId::proportional(14.0), TEXT);
        });
    }

    fn chain_view(&mut self, ctx: &egui::Context) {
        let names = [("source", "H⁻"), ("linac4", "Linac4"), ("psb", "PS Booster"), ("ps", "PS"), ("sps", "SPS"), ("lhc", "LHC")];
        let labels = [
            self.t("Kinetik enerji", "Kinetic energy"),
            self.t("Hız (c'nin %)", "Speed (% of c)"),
            "γ",
            self.t("Işıktan geri", "Behind light"),
            self.t("Tur frekansı", "Revolution frequency"),
            self.t("Dipol alanı", "Dipole field"),
        ];
        egui::CentralPanel::default().frame(egui::Frame::default().fill(BG).inner_margin(24.0)).show(ctx, |ui| {
            egui::ScrollArea::vertical().show(ui, |ui| {
                ui.horizontal_wrapped(|ui| {
                    for (key, v) in accel::table() {
                        let name = names.iter().find(|n| n.0 == key).map(|n| n.1).unwrap_or(key);
                        egui::Frame::default().fill(PANEL).stroke(Stroke::new(1.0_f32, LINE)).corner_radius(12.0).inner_margin(16.0).show(ui, |ui| {
                            ui.set_width(250.0);
                            ui.label(egui::RichText::new(name).size(20.0).strong().color(TEXT));
                            let ek = v[0];
                            let ek_s = if ek >= 1000.0 { format!("{:.2} TeV", ek / 1000.0) } else if ek >= 1.0 { format!("{:.1} GeV", ek) } else if ek >= 1e-3 { format!("{:.0} MeV", ek * 1000.0) } else { format!("{:.0} keV", ek * 1e6) };
                            kv(ui, labels[0], ek_s, true);
                            let bp = v[2] * 100.0;
                            kv(ui, labels[1], if bp > 99.9 { format!("{:.7}", bp) } else { format!("{:.2}", bp) }, false);
                            kv(ui, labels[2], if v[1] < 100.0 { format!("{:.3}", v[1]) } else { format!("{:.0}", v[1]) }, false);
                            kv(ui, labels[3], if v[4] >= 1e4 { format!("{:.0} km/s", v[4] / 1000.0) } else { format!("{:.1} m/s", v[4]) }, false);
                            kv(ui, labels[4], if v[6] > 0.0 { format!("{:.0} Hz", v[6]) } else { "—".into() }, false);
                            kv(ui, labels[5], if v[7] > 0.0 { format!("{:.3} T", v[7]) } else { "—".into() }, false);
                        });
                    }
                });
            });
        });
    }
}

fn main() -> eframe::Result<()> {
    let opts = eframe::NativeOptions {
        viewport: egui::ViewportBuilder::default().with_inner_size([1360.0, 860.0]).with_min_inner_size([960.0, 640.0]).with_title("hadronz"),
        ..Default::default()
    };
    eframe::run_native("hadronz", opts, Box::new(|cc| Ok(Box::new(App::new(cc)))))
}
