"""Glossary entries added in v0.0.2."""
from .concepts import C, _c

_c("pdf",
   ("Parton dağılım fonksiyonu (PDF)",
    "Protonun içindeki bir partonun (kuark, karşıt kuark ya da gluon) protonun momentumunun x kesrini taşıma "
    "olasılık yoğunluğu. Hesaplanamaz, deneylerden (HERA, LHC, sabit hedef) uydurulur; enerji ölçeği Q ile "
    "nasıl değiştiği ise QCD ile hesaplanır. LHC'deki her tesir kesiti hesabı PDF'lere dayanır.",
    "Protonun içindeki parçaların her birinin protonun hareketinden ne kadar pay aldığını anlatan dağılım."),
   ("Parton distribution function (PDF)",
    "The probability density that a parton inside the proton (quark, antiquark or gluon) carries a fraction x of "
    "the proton's momentum. It cannot be calculated; it is fitted to experiments (HERA, LHC, fixed target), while "
    "how it changes with the energy scale Q is computed with QCD. Every cross-section calculation at the LHC "
    "relies on PDFs.",
    "A distribution saying how much of the proton's motion each of its pieces carries."),
   see=["proton", "parton_luminosity", "gluon"])
_c("parton_luminosity",
   ("Parton ışınlığı",
    "İki protondan gelen iki partonun belli bir çarpışma enerjisinde (√ŝ) buluşma sıklığı: iki PDF'in "
    "katlanması. Proton enerjisi artınca ağır kütlelerde parton ışınlığı hızla büyür; bu yüzden daha yüksek √s "
    "yeni ve ağır parçacıkları çok daha sık üretir.",
    "Proton çarpışmalarında partonların ne sıklıkla belli bir enerjide çarpıştığı."),
   ("Parton luminosity",
    "How often two partons from the two protons meet at a given collision energy (√ŝ): the convolution of two "
    "PDFs. As the proton energy rises the parton luminosity at heavy masses grows quickly, which is why a higher "
    "√s makes new, heavy particles far more often.",
    "How often partons collide at a given energy in proton collisions."),
   see=["pdf", "cross_section"])
_c("alpha_s_running",
   ("Koşan güçlü bağlaşım (αs)",
    "Güçlü kuvvetin gücü ölçek enerjisine bağlıdır: αs(M_Z) ≈ 0.118, ~2 GeV'de ~0.3, 1 GeV altında bire yaklaşır. "
    "Yüksek enerjide zayıflaması asimptotik özgürlüktür; düşük enerjide büyümesi hapsolmaya yol açar. Gluonların "
    "birbiriyle etkileşmesi bu davranışın kaynağıdır.",
    "Güçlü kuvvet yakından bakınca zayıf, uzaktan bakınca çok güçlüdür."),
   ("Running strong coupling (αs)",
    "The strength of the strong force depends on the energy scale: αs(M_Z) ≈ 0.118, ~0.3 at ~2 GeV, and close to "
    "one below 1 GeV. Its weakening at high energy is asymptotic freedom; its growth at low energy leads to "
    "confinement. Gluons interacting with each other cause this behaviour.",
    "The strong force is weak up close and very strong from afar."),
   see=["confinement", "coupling", "gluon"])
_c("sakharov",
   ("Saharov koşulları",
    "Andrei Saharov 1967'de evrenin madde fazlası kazanabilmesi için üç koşul saydı: baryon sayısını ihlal eden "
    "süreçler, C ve CP simetrisinin ihlali, ve termal dengeden sapma. Standart Model'de üçü de var ama CP ihlali "
    "gözlenen fazlalık için çok küçük.",
    "Evrende neden karşıt madde değil de madde kaldığını açıklamak için gereken üç şart."),
   ("Sakharov conditions",
    "In 1967 Andrei Sakharov listed three conditions for the universe to end up with more matter: processes that "
    "violate baryon number, violation of C and CP symmetry, and departure from thermal equilibrium. The Standard "
    "Model has all three, but its CP violation is far too small for the observed excess.",
    "The three requirements for explaining why matter, not antimatter, was left in the universe."),
   see=["cp_violation", "antimatter"])
_c("cp_violation",
   ("CP ihlali",
    "Fizik yasalarının parçacıkları karşıt parçacıklarla değiştirip (C) aynı anda aynadaki görüntüyü almak (P) "
    "altında tam aynı kalmaması. Zayıf kuvvette kaonlarda (1964), B mezonlarında (2001) ve D mezonlarında (LHCb, "
    "2019) gözlendi. Kaynağı CKM matrisindeki karmaşık faz.",
    "Madde ve karşıt maddenin doğada birebir aynı davranmaması."),
   ("CP violation",
    "The laws of physics not staying exactly the same when particles are swapped for antiparticles (C) and the "
    "world is mirrored (P) at the same time. Seen in the weak force in kaons (1964), B mesons (2001) and D mesons "
    "(LHCb, 2019). Its source is the complex phase in the CKM matrix.",
    "Matter and antimatter not behaving exactly the same in nature."),
   see=["ckm", "b_mixing", "lhcb"])
_c("b_mixing",
   ("B mezonu karışımı",
    "Nötr B⁰ ve B⁰ₛ mezonları, zayıf kuvvetin kutu diyagramları sayesinde kendi karşıt parçacıklarına dönüşüp geri "
    "gelir. Salınım frekansı Δm: B⁰ için 0.507 ps⁻¹, B⁰ₛ için 17.77 ps⁻¹. Bu salınımı CP ölçümleri için zamanlayıcı "
    "olarak kullanır fizikçiler.",
    "Bazı parçacıkların madde ile karşıt madde arasında gidip gelmesi."),
   ("B-meson mixing",
    "Neutral B⁰ and B⁰ₛ mesons turn into their own antiparticles and back through weak-force box diagrams. The "
    "oscillation frequency Δm is 0.507 ps⁻¹ for the B⁰ and 17.77 ps⁻¹ for the B⁰ₛ. Physicists use this "
    "oscillation as a clock for CP measurements.",
    "Some particles switching back and forth between matter and antimatter."),
   see=["cp_violation", "lifetime"])
_c("ckm",
   ("CKM matrisi",
    "Cabibbo–Kobayashi–Maskawa matrisi: zayıf kuvvetin bir kuark çeşnisini diğerine dönüştürme olasılıklarını "
    "veren 3×3 karmaşık matris. Üç kuark ailesi olduğu için bir karmaşık faz içerir ve bu faz CP ihlalini "
    "doğurur. Birimlik koşulu 'birim üçgen'i verir; açıları (α, β, γ) ayrı ayrı ölçülür.",
    "Kuarkların zayıf kuvvetle birbirine ne sıklıkla dönüştüğünü veren tablo."),
   ("CKM matrix",
    "The Cabibbo–Kobayashi–Maskawa matrix: the 3×3 complex matrix giving how likely the weak force turns one quark "
    "flavour into another. With three quark families it contains one complex phase, and this phase produces CP "
    "violation. Unitarity gives the 'unitarity triangle', whose angles (α, β, γ) are measured separately.",
    "The table of how often quarks turn into each other through the weak force."),
   see=["cp_violation", "w_boson"])
_c("neutrino_oscillation",
   ("Nötrino salınımı",
    "Bir türde (νₑ, ν_μ, ν_τ) doğan nötrinonun yolda başka bir türe dönüşmesi. Tür durumları kütle durumlarının "
    "karışımıdır; kütleler farklı olduğu için fazlar farklı hızda ilerler. Olasılık sin²2θ · sin²(1.27 Δm² L/E) "
    "biçimindedir (L km, E GeV, Δm² eV²). Nötrinoların kütleli olduğunu kanıtladı.",
    "Nötrinolar yolculuk ederken kimlik değiştirir — bir türde doğup başka türde yakalanırlar."),
   ("Neutrino oscillation",
    "A neutrino born as one kind (νₑ, ν_μ, ν_τ) turning into another along the way. Flavour states are mixtures "
    "of mass states; because the masses differ the phases advance at different rates. The probability goes as "
    "sin²2θ · sin²(1.27 Δm² L/E) (L in km, E in GeV, Δm² in eV²). It proved that neutrinos have mass.",
    "Neutrinos change identity as they travel — born as one kind, caught as another."),
   see=["neutrino", "pmns", "mass_ordering"])
_c("pmns",
   ("PMNS matrisi",
    "Pontecorvo–Maki–Nakagawa–Sakata matrisi: nötrino tür durumlarını kütle durumlarına bağlayan karışım matrisi. "
    "Üç açı (θ₁₂ ≈ 34°, θ₂₃ ≈ 49°, θ₁₃ ≈ 8.5°) ve bir CP fazı δ içerir. Kuarklardaki CKM'nin aksine açıları büyüktür.",
    "Nötrinoların üç türünün üç kütle durumuyla nasıl karıştığını veren tablo."),
   ("PMNS matrix",
    "The Pontecorvo–Maki–Nakagawa–Sakata matrix: the mixing matrix linking neutrino flavour states to mass states. "
    "It has three angles (θ₁₂ ≈ 34°, θ₂₃ ≈ 49°, θ₁₃ ≈ 8.5°) and a CP phase δ. Unlike the quarks' CKM, its angles "
    "are large.",
    "The table of how the three neutrino kinds mix with the three mass states."),
   see=["neutrino_oscillation", "ckm"])
_c("mass_ordering",
   ("Nötrino kütle sıralaması",
    "Salınımlar Δm²'leri ölçer: |Δm²₃₁| ≈ 2.5 × 10⁻³ eV², Δm²₂₁ ≈ 7.4 × 10⁻⁵ eV². ν₃'ün en ağır (normal) ya da en "
    "hafif (ters) olduğu henüz bilinmiyor. Mutlak kütle ölçeği ise KATRIN gibi deneylerle (< 0.45 eV) ve "
    "kozmolojiyle sınırlanıyor.",
    "Üç nötrinonun hangisinin en ağır olduğu sorusu."),
   ("Neutrino mass ordering",
    "Oscillations measure the Δm²: |Δm²₃₁| ≈ 2.5 × 10⁻³ eV², Δm²₂₁ ≈ 7.4 × 10⁻⁵ eV². Whether ν₃ is the heaviest "
    "(normal) or the lightest (inverted) is not yet known. The absolute mass scale is limited by experiments such "
    "as KATRIN (< 0.45 eV) and by cosmology.",
    "The question of which of the three neutrinos is heaviest."),
   see=["neutrino_oscillation", "pmns"])
_c("dune",
   ("DUNE",
    "Deep Underground Neutrino Experiment: Fermilab'dan 1300 km uzaktaki Güney Dakota'ya gönderilen yoğun nötrino "
    "demeti ve 1.5 km derinlikte on binlerce ton sıvı argonlu dedektörler. Kütle sıralamasını ve nötrinolardaki CP "
    "ihlalini ölçmeyi hedefler. Prototipleri (ProtoDUNE) CERN Nötrino Platformu'nda test edildi.",
    "Nötrinoları 1300 km yolculuğa çıkarıp yeraltında yakalayacak dev deney."),
   ("DUNE",
    "The Deep Underground Neutrino Experiment: an intense neutrino beam from Fermilab to South Dakota, 1300 km "
    "away, and liquid-argon detectors of tens of thousands of tonnes 1.5 km underground. It aims to measure the "
    "mass ordering and CP violation in neutrinos. Its prototypes (ProtoDUNE) were tested at the CERN Neutrino "
    "Platform.",
    "A giant experiment that will send neutrinos on a 1300 km journey and catch them underground."),
   see=["neutrino_oscillation", "mass_ordering"])
_c("tpc",
   ("Zaman izdüşümlü oda (TPC)",
    "Gazla dolu büyük bir silindir: yüklü parçacık gazı iyonlaştırır, elektronlar elektrik alanında uç plakalara "
    "sürüklenir; varış noktası ve zamanı izin 3B yolunu verir. ALICE'in TPC'si ~5 m çaplı ve 5 m uzunluktadır, iz "
    "başına 159 noktaya kadar ölçer ve kurşun çarpışmalarındaki binlerce izi ayırır.",
    "İzlerin üç boyutlu fotoğrafını çeken gazla dolu dev bir silindir."),
   ("Time projection chamber (TPC)",
    "A large gas-filled cylinder: a charged particle ionises the gas and the electrons drift in an electric field "
    "to the end plates; where and when they arrive gives the track's 3D path. ALICE's TPC is ~5 m across and 5 m "
    "long, measures up to 159 points per track and separates the thousands of tracks of lead collisions.",
    "A giant gas-filled cylinder that takes a 3D picture of tracks."),
   see=["alice", "tracker"])
_c("tof",
   ("Uçuş süresi (TOF)",
    "Parçacığın çarpışma noktasından dedektöre varış süresini ~50 ps hassasiyetle ölçerek hızını bulur; momentumla "
    "birlikte kütlesi, yani kimliği (pion, kaon, proton) belirlenir. ALICE'te 3.7 m yarıçapta bir katman.",
    "Parçacığın ne kadar sürede vardığına bakarak kim olduğunu anlamak."),
   ("Time of flight (TOF)",
    "Measures how long a particle takes from the collision point to the detector, to ~50 ps, giving its speed; "
    "together with the momentum this gives its mass and so its identity (pion, kaon, proton). In ALICE it is a "
    "layer at 3.7 m radius.",
    "Working out who a particle is from how long it takes to arrive."),
   see=["alice", "tpc"])
_c("linac3",
   ("Linac3",
    "Ağır iyonlar için doğrusal hızlandırıcı (1994'ten beri). Bir elektron siklotron rezonans kaynağından gelen "
    "kurşun iyonlarını nükleon başına 4.2 MeV'e hızlandırır; çıkışta bir folyodan geçen iyonlar Pb²⁹⁺ olur.",
    "Kurşun çekirdeklerinin yolculuğunun ilk hızlandırıcısı."),
   ("Linac3",
    "The linear accelerator for heavy ions (since 1994). It accelerates lead ions from an electron cyclotron "
    "resonance source to 4.2 MeV per nucleon; after a stripping foil they leave as Pb²⁹⁺.",
    "The first accelerator on the lead nuclei's journey."),
   see=["leir", "alice"])
_c("leir",
   ("LEIR (Düşük Enerjili İyon Halkası)",
    "78 m çevreli halka: Linac3'ten gelen uzun iyon atımlarını biriktirir, elektron soğutmasıyla sıkıştırır ve "
    "nükleon başına 72 MeV'e hızlandırıp yoğun paketler halinde PS'e verir. Bu sıkıştırma olmadan LHC'de kurşun "
    "çarpışmaları için yeterli ışınlık elde edilemezdi.",
    "Kurşun iyonlarını toplayıp sıkıştıran küçük halka."),
   ("LEIR (Low Energy Ion Ring)",
    "A 78 m ring: it accumulates long ion pulses from Linac3, compresses them with electron cooling and "
    "accelerates them to 72 MeV per nucleon, handing dense bunches to the PS. Without this compression the LHC "
    "could not reach enough luminosity for lead collisions.",
    "The small ring that gathers and squeezes the lead ions."),
   see=["linac3", "ps"])
_c("n_tof",
   ("n_TOF",
    "PS'ten gelen 20 GeV/c'lik protonlar kurşun bir hedefe çarpıp çok geniş enerji aralığında nötronlar üretir; "
    "nötronlar 185 m ve 20 m'lik uçuş yollarından geçer ve enerjileri uçuş sürelerinden ölçülür. Nükleer "
    "astrofizik ve reaktör verileri için çekirdeklerin nötron tesir kesitleri ölçülür.",
    "Nötronları uzun bir tünelde yarıştırıp çekirdekleri inceleyen tesis."),
   ("n_TOF",
    "20 GeV/c protons from the PS hit a lead target and make neutrons over a huge energy range; the neutrons fly "
    "down 185 m and 20 m paths and their energy is measured from their flight time. Neutron cross sections of "
    "nuclei are measured for nuclear astrophysics and reactor data.",
    "A facility that races neutrons down a long tunnel to study nuclei."),
   see=["ps"])
_c("north_area",
   ("Kuzey Alan",
    "SPS demetlerinin hedeflere çarptırıldığı ve oluşan ikincil demetlerin (pion, kaon, müon, elektron) "
    "deneylere dağıtıldığı CERN'in en büyük deney salonu kompleksi. NA62 (çok nadir kaon bozunmaları), "
    "COMPASS/AMBER gibi deneyler ve dedektör test demetleri buradadır.",
    "SPS demetlerinin sabit hedef deneylerine dağıtıldığı alan."),
   ("North Area",
    "CERN's largest experimental hall complex, where SPS beams hit targets and the secondary beams produced (pions, "
    "kaons, muons, electrons) are shared out to experiments. NA62 (very rare kaon decays), COMPASS/AMBER and "
    "detector test beams are here.",
    "Where SPS beams are shared out to fixed-target experiments."),
   see=["sps"])
_c("awake",
   ("AWAKE",
    "SPS'in 400 GeV'lik proton paketlerini 10 m'lik bir plazma hücresinden geçirip arkasında bir 'wakefield' "
    "dalgası oluşturan ve bu dalgaya bindirilen elektronları birkaç GeV'e hızlandıran deney (2018). Plazma "
    "hızlandırıcıları gelecekte çok daha kısa hızlandırıcılar vaat ediyor.",
    "Protonların plazmada açtığı dalgayla elektronları hızlandıran deney."),
   ("AWAKE",
    "An experiment that sends 400 GeV SPS proton bunches through a 10 m plasma cell, creating a 'wakefield' wave "
    "behind them, and accelerates electrons riding that wave to a few GeV (2018). Plasma accelerators promise "
    "much shorter accelerators in the future.",
    "An experiment that accelerates electrons on the wave protons make in a plasma."),
   see=["sps", "rf_cavity"])
_c("quark_gluon_plasma",
   ("Kuark–gluon plazması",
    "Çok yüksek sıcaklık ve yoğunlukta kuarkların ve gluonların hadronların içine hapsolmadan serbestçe hareket "
    "ettiği madde hâli; Büyük Patlama'dan birkaç mikrosaniye sonra evren böyleydi. LHC'nin kurşun çarpışmalarında "
    "kısa süreliğine oluşur ve neredeyse sürtünmesiz bir sıvı gibi davrandığı bulundu.",
    "Kuarkların serbestçe dolaştığı, evrenin ilk anlarındaki süper sıcak 'çorba'."),
   ("Quark–gluon plasma",
    "The state of matter at extreme temperature and density in which quarks and gluons move freely instead of "
    "being confined in hadrons; the universe was like this a few microseconds after the Big Bang. It forms "
    "briefly in the LHC's lead collisions and was found to behave like an almost frictionless liquid.",
    "The super-hot 'soup' of the first moments of the universe where quarks roam freely."),
   see=["alice", "confinement"])
_c("crab_cavity",
   ("Yengeç boşlukları",
    "Kesişme açısıyla çarpışan paketleri çarpışma noktasından hemen önce yana yatıran RF boşlukları; paketler "
    "kafa kafaya örtüşür ve ışınlık kaybı geri kazanılır. HL-LHC için ilk kez bir hadron çarpıştırıcısında "
    "kullanılacak; prototipleri SPS'te protonlarla test edildi.",
    "Paketleri çarpışmadan önce eğip tam karşı karşıya getiren özel boşluklar."),
   ("Crab cavities",
    "RF cavities that tilt bunches colliding at a crossing angle just before the collision point, so they overlap "
    "head-on and the lost luminosity is recovered. The HL-LHC will be the first hadron collider to use them; "
    "prototypes were tested with protons in the SPS.",
    "Special cavities that tilt bunches so they meet exactly head-on."),
   see=["hl_lhc", "luminosity"])
_c("nb3sn",
   ("Nb₃Sn süperiletkeni",
    "Niyobyum-kalay: NbTi'den daha yüksek alanlara (~11–16 T) çıkabilen ama kırılgan ve işlenmesi zor süperiletken. "
    "Bobin sarıldıktan sonra ~650 °C'de ısıl işlemle oluşturulur. HL-LHC'nin odaklama kuadrupolleri onunla yapılan "
    "ilk hızlandırıcı mıknatıslarıdır; FCC-hh için ~14 T'lık dipollerin malzemesi.",
    "Daha güçlü mıknatıslar için kullanılan, kırılgan ama üstün bir süperiletken."),
   ("Nb₃Sn superconductor",
    "Niobium-tin: a superconductor that reaches higher fields (~11–16 T) than NbTi but is brittle and hard to "
    "handle. It is formed by heat treatment at ~650 °C after the coil is wound. The HL-LHC focusing quadrupoles are "
    "the first accelerator magnets made of it; it is the material for the FCC-hh's ~14 T dipoles.",
    "A brittle but superior superconductor for stronger magnets."),
   see=["superconductivity", "hl_lhc"])
_c("fcc_ee",
   ("FCC-ee",
    "FCC'nin ilk aşaması: 90.7 km'lik tünelde elektron–pozitron çarpıştırıcısı. Z kutbunda trilyonlarca Z, WW "
    "eşiğinde W çiftleri, 240 GeV'de ZH ve 365 GeV'de top çiftleri üretmesi planlanıyor. Temiz olaylar sayesinde "
    "Higgs ve elektrozayıf ölçümlerde LHC'den kat kat hassas olacak.",
    "Elektron ve pozitron çarpıştıracak, Higgs'i çok hassas ölçecek dev halka."),
   ("FCC-ee",
    "The first stage of the FCC: an electron–positron collider in the 90.7 km tunnel. It is planned to make "
    "trillions of Zs at the Z pole, W pairs at the WW threshold, ZH at 240 GeV and top pairs at 365 GeV. Thanks to "
    "clean events it would be many times more precise than the LHC for Higgs and electroweak measurements.",
    "A giant ring that would collide electrons and positrons and measure the Higgs very precisely."),
   see=["fcc", "synchrotron_radiation"])

# the FCC entry, updated with the 2026 European Strategy
C["fcc"]["tr"] = (
    "Gelecekteki Dairesel Çarpıştırıcı (FCC)",
    "CERN'in LHC'den sonrası için incelediği ~90.7 km'lik yeni halka. İlk aşama [[fcc_ee|FCC-ee]] elektron–pozitron "
    "çarpıştıran bir 'Higgs fabrikası', sonraki aşama aynı tünelde ~85 TeV'lik proton çarpıştırıcısı (FCC-hh). "
    "Fizibilite çalışması 2025'te tamamlandı; CERN Konseyi 22 Mayıs 2026'da Avrupa Stratejisi'ni güncelleyerek "
    "FCC-ee'yi tercih edilen bir sonraki büyük proje olarak belirledi, nihai kararın 2028'de verilmesi hedefleniyor.",
    "LHC'den üç kat büyük, gelecekte yapılması düşünülen dev halka.")
C["fcc"]["en"] = (
    "Future Circular Collider (FCC)",
    "A ~90.7 km ring that CERN is studying for after the LHC. The first stage, [[fcc_ee|FCC-ee]], is an "
    "electron–positron 'Higgs factory'; a later stage would be a ~85 TeV proton collider (FCC-hh) in the same "
    "tunnel. The feasibility study was completed in 2025; on 22 May 2026 the CERN Council updated the European "
    "Strategy and named the FCC-ee as the preferred next flagship project, with a final decision targeted for 2028.",
    "A giant ring three times larger than the LHC that may be built in the future.")
C["fcc"]["see"] = ["fcc_ee", "lhc", "synchrotron_radiation", "nb3sn"]
