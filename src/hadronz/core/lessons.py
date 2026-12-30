"""Guided lessons: for every module, the steps the player walks through.

Each step: id, page state ("state"), concepts to offer as chips, and (title, body) per language.
Bodies may link concepts with [[key|label]].
"""

L = {}


def _s(page, sid, state, concepts, tr, en):
    L.setdefault(page, []).append({"id": sid, "state": state, "concepts": concepts, "tr": tr, "en": en})


# ============================================================ 01 Standard Model
P = "sm"
_s(P, "intro", {"group": None, "view": "grid"}, ["standard_model", "ev"],
   ("Evrenin yapı taşları",
    "Etrafınızdaki her şey — yıldızlar, okyanuslar, siz — yalnızca birkaç çeşit parçacıktan yapılmış. "
    "[[standard_model|Standart Model]] bunları 17 temel parçacıkta toplar. Bir karta tıklayın: kütlesini, "
    "yükünü, nasıl bozunduğunu ve kimin, nerede keşfettiğini görürsünüz."),
   ("The building blocks of the universe",
    "Everything around you — stars, oceans, you — is made of just a few kinds of particles. The "
    "[[standard_model|Standard Model]] gathers them into 17 elementary particles. Click a card to see its "
    "mass, charge, how it decays and who discovered it, where."))
_s(P, "quarks", {"group": "quark", "view": "grid"}, ["quark", "color_charge", "confinement"],
   ("Kuarklar: 6 çeşni",
    "İlk iki satır [[quark|kuarklar]]. Elektrik yükleri kesirlidir: yukarı tipte +2/3, aşağı tipte −1/3. "
    "Hepsi [[color_charge|renk yükü]] taşır ve güçlü kuvveti hisseder. Tek başına hiç görülmezler: "
    "[[confinement|hapsolma]] onları hadronların içine kilitler."),
   ("Quarks: six flavours",
    "The first two rows are [[quark|quarks]]. Their electric charges are fractions: +2/3 for the up type, "
    "−1/3 for the down type. All carry [[color_charge|colour charge]] and feel the strong force. They are "
    "never seen alone: [[confinement|confinement]] locks them inside hadrons."))
_s(P, "leptons", {"group": "lepton", "view": "grid"}, ["lepton", "neutrino"],
   ("Leptonlar",
    "Alt iki satır [[lepton|leptonlar]]: elektron, müon, tau ve onların [[neutrino|nötrinoları]]. Güçlü "
    "kuvveti hissetmezler. Müon 1936'da kozmik ışınlarda bulunduğunda I. I. Rabi şaşkınlıkla sordu: "
    "\"Bunu kim sipariş etti?\""),
   ("Leptons",
    "The bottom two rows are [[lepton|leptons]]: the electron, muon, tau and their [[neutrino|neutrinos]]. "
    "They do not feel the strong force. When the muon turned up in cosmic rays in 1936, I. I. Rabi asked in "
    "surprise: \"Who ordered that?\""))
_s(P, "generations", {"group": "generation", "view": "grid"}, ["generation"],
   ("Üç nesil",
    "Sütunlar [[generation|nesillerdir]]. Her nesil bir öncekinin aynı yüklü ama daha ağır kopyasıdır: "
    "elektron 0.511 MeV, müon 105.7 MeV, tau 1777 MeV. Gördüğünüz her atom yalnızca birinci sütundan "
    "yapılmıştır; ağır kopyalar kısa sürede hafif olanlara bozunur."),
   ("Three generations",
    "The columns are [[generation|generations]]. Each is a heavier copy of the one before with the same "
    "charges: electron 0.511 MeV, muon 105.7 MeV, tau 1777 MeV. Every atom you see is made only of the "
    "first column; the heavy copies soon decay into the light ones."))
_s(P, "bosons", {"group": "gauge", "view": "grid"}, ["gauge_boson", "photon", "gluon", "w_boson"],
   ("Kuvvet taşıyıcılar",
    "Sağdaki sütun [[gauge_boson|ayar bozonları]]: [[photon|foton]] elektromanyetizmayı, [[gluon|gluon]] "
    "güçlü kuvveti, [[w_boson|W]] ve [[z_boson|Z]] zayıf kuvveti taşır. Kütleçekimi Standart Model'de "
    "yoktur; varsayımsal taşıyıcısı 'graviton' hiç gözlenmedi."),
   ("Force carriers",
    "The right-hand column holds the [[gauge_boson|gauge bosons]]: the [[photon|photon]] carries "
    "electromagnetism, the [[gluon|gluon]] the strong force, the [[w_boson|W]] and [[z_boson|Z]] the weak "
    "force. Gravity is not in the Standard Model; its hypothetical carrier, the 'graviton', has never been "
    "seen."))
_s(P, "higgs", {"group": "scalar", "view": "grid"}, ["higgs_boson", "higgs_field"],
   ("Higgs: kütlenin kaynağı",
    "[[higgs_boson|Higgs bozonu]] tek başına bir sınıf: spin-0. Arkasındaki [[higgs_field|Higgs alanı]] "
    "W ve Z'ye kütle verir; kuarklar ve leptonlar da kütlelerini bu alanla etkileşimlerinden alır. 1964'te "
    "öngörüldü, 2012'de CERN'de bulundu."),
   ("Higgs: where mass comes from",
    "The [[higgs_boson|Higgs boson]] is in a class of its own: spin 0. The [[higgs_field|Higgs field]] "
    "behind it gives the W and Z their mass; quarks and leptons also get their masses from their "
    "interaction with it. Predicted in 1964, found at CERN in 2012."))
_s(P, "ladder", {"group": None, "view": "ladder"}, ["mass_energy", "ev"],
   ("Kütle merdiveni",
    "Aynı parçacıkları kütlelerine göre logaritmik bir eksene dizelim. Nötrinolar 1 eV'ten hafif, top kuark "
    "172 GeV: aralarında 12 mertebeden fazla fark var — bir kum tanesi ile bir yolcu gemisi kadar. Bu "
    "kütlelerin neden böyle olduğu Standart Model'in en büyük sırlarından biri."),
   ("The mass ladder",
    "Lay the same particles out on a logarithmic mass axis. Neutrinos are lighter than 1 eV, the top quark "
    "is 172 GeV: more than 12 orders of magnitude apart — like a grain of sand and a cruise ship. Why the "
    "masses are what they are is one of the Standard Model's great mysteries."))
_s(P, "anti", {"group": None, "view": "grid", "anti": True}, ["antimatter"],
   ("Karşıt madde",
    "Her madde parçacığının zıt yüklü bir [[antimatter|karşıt parçacığı]] var: pozitron, karşıt kuarklar, "
    "karşıt nötrinolar. Kartlar şimdi karşıt parçacıkları gösteriyor. Foton, Z ve Higgs kendi karşıt "
    "parçacıklarıdır; W⁺'nın karşıtı W⁻'dir."),
   ("Antimatter",
    "Every matter particle has an [[antimatter|antiparticle]] with opposite charge: the positron, "
    "antiquarks, antineutrinos. The cards now show the antiparticles. The photon, Z and Higgs are their own "
    "antiparticles; the W⁺'s is the W⁻."))
_s(P, "missing", {"group": None, "view": "grid"}, ["dark_matter", "neutrino"],
   ("Tabloda olmayanlar",
    "Bu tablo kusursuz değil: kütleçekimi yok, evrendeki maddenin %85'i olan [[dark_matter|karanlık "
    "madde]] yok, nötrinoların neden kütleli olduğu ve evrenin neden karşıt maddeden değil maddeden "
    "oluştuğu bilinmiyor. LHC'nin görevlerinden biri bu soruların izini sürmek."),
   ("What the table leaves out",
    "This table is not complete: there is no gravity, no [[dark_matter|dark matter]] (85% of the matter in "
    "the universe), and nobody knows why neutrinos have mass or why the universe is made of matter and not "
    "antimatter. One of the LHC's jobs is to chase these questions."))

# ============================================================ 02 Hadron workshop
P = "hadron"
_s(P, "intro", {"quarks": []}, ["hadron", "color_charge"],
   ("Kuarklardan hadronlara",
    "Kuarklar yalnızca 'renksiz' gruplar halinde var olabilir: üç farklı renk ([[baryon|baryon]]) ya da renk "
    "ve karşıt renk ([[meson|mezon]]). Aşağıdaki düğmelerle kuark ve karşıt kuark ekleyin; atölye yükü, "
    "baryon sayısını, acayipliği hesaplar ve bilinen bir hadronla eşleştirir."),
   ("From quarks to hadrons",
    "Quarks can only exist in 'colourless' groups: three different colours ([[baryon|baryon]]) or a colour "
    "and its anticolour ([[meson|meson]]). Add quarks and antiquarks with the buttons below; the workshop "
    "works out charge, baryon number and strangeness and matches a known hadron."))
_s(P, "proton", {"quarks": ["u", "u", "d"]}, ["proton", "mass_energy", "gluon"],
   ("Proton: uud",
    "İki yukarı + bir aşağı: +2/3 + 2/3 − 1/3 = +1. Kuarkların kütleleri toplamı yalnızca ~9 MeV, ama "
    "[[proton|proton]] 938 MeV. Kalan %99, kuarkların hareketi ve aralarındaki [[gluon|gluon]] alanının "
    "enerjisidir: kütlemizin neredeyse tamamı [[mass_energy|E = mc²]] ile 'enerjiden' gelir."),
   ("Proton: uud",
    "Two up + one down: +2/3 + 2/3 − 1/3 = +1. The quark masses add up to only ~9 MeV, yet the "
    "[[proton|proton]] is 938 MeV. The other 99% is the energy of the quarks' motion and of the "
    "[[gluon|gluon]] field between them: almost all of our mass comes from energy through "
    "[[mass_energy|E = mc²]]."))
_s(P, "neutron", {"quarks": ["u", "d", "d"]}, ["neutron", "beta_decay"],
   ("Nötron: udd",
    "Bir yukarı + iki aşağı: toplam yük 0. Serbest bir [[neutron|nötron]] yaklaşık 15 dakikada protona "
    "dönüşür: bir d kuark W⁻ yayıp u kuarka döner ([[beta_decay|beta bozunması]]). Çekirdekte ise kararlıdır "
    "— yoksa atomlar var olamazdı."),
   ("Neutron: udd",
    "One up + two down: total charge 0. A free [[neutron|neutron]] turns into a proton in about 15 minutes: "
    "a d quark emits a W⁻ and becomes a u quark ([[beta_decay|beta decay]]). Inside a nucleus it is stable "
    "— otherwise atoms could not exist."))
_s(P, "pion", {"quarks": ["u", "anti_d"]}, ["meson"],
   ("Pion: u d̄",
    "Kuark + karşıt kuark: bir [[meson|mezon]]. π⁺'nın yükü +2/3 + 1/3 = +1, baryon sayısı 1/3 − 1/3 = 0. "
    "Pionlar LHC çarpışmalarında en bol üretilen parçacıklardır: her olaydaki izlerin çoğu pion izidir. "
    "Yüklü pion 26 ns sonra bir müon ve nötrinoya bozunur."),
   ("Pion: u d̄",
    "Quark + antiquark: a [[meson|meson]]. The π⁺ has charge +2/3 + 1/3 = +1 and baryon number "
    "1/3 − 1/3 = 0. Pions are the most abundant particles in LHC collisions: most tracks in any event are "
    "pions. A charged pion decays to a muon and a neutrino after 26 ns."))
_s(P, "kaon", {"quarks": ["u", "anti_s"]}, ["strangeness"],
   ("Kaon ve acayiplik",
    "u s̄: K⁺. İçinde acayip kuark (karşıt) olduğu için 'acayipliği' +1. Güçlü etkileşimde acayiplik "
    "korunduğundan, kaon ancak zayıf kuvvetle bozunabilir; bu yüzden beklenenden çok uzun (12 ns) yaşar. "
    "[[strangeness|Acayiplik]] kavramı tam da bu bilmeceden doğdu."),
   ("Kaon and strangeness",
    "u s̄: the K⁺. With a (anti)strange quark inside, its 'strangeness' is +1. Since strangeness is "
    "conserved by the strong interaction, the kaon can only decay weakly; that is why it lives far longer "
    "than expected (12 ns). The idea of [[strangeness|strangeness]] was born from exactly this puzzle."))
_s(P, "omega", {"quarks": ["s", "s", "s"]}, ["eightfold_way", "spin"],
   ("Ω⁻: öngörülen parçacık",
    "sss: üç acayip kuark, yük −1, [[spin|spin]] 3/2. 1962'de Gell-Mann, [[eightfold_way|sekiz katlı yol]] "
    "desenindeki boşluğa bakarak bu parçacığın ~1680 MeV kütleyle var olması gerektiğini söyledi. 1964'te "
    "Brookhaven'daki kabarcık odasında 1672 MeV'de bulundu — kuark modelinin zaferi."),
   ("Ω⁻: the predicted particle",
    "sss: three strange quarks, charge −1, [[spin|spin]] 3/2. In 1962 Gell-Mann looked at the gap in the "
    "[[eightfold_way|Eightfold Way]] pattern and said this particle must exist at ~1680 MeV. In 1964 it "
    "was found in a bubble chamber at Brookhaven at 1672 MeV — a triumph of the quark model."))
_s(P, "jpsi", {"quarks": ["c", "anti_c"]}, ["quark"],
   ("J/ψ: Kasım Devrimi",
    "c c̄. Kasım 1974'te iki grup aynı anda yeni, çok dar bir rezonans buldu: SLAC'ta Richter 'ψ', "
    "Brookhaven'da Ting 'J' dedi. Bu, dördüncü kuarkın (tılsım) kanıtıydı ve kuark modelini kesinleştirdi. "
    "İkisi 1976 Nobel ödülünü paylaştı."),
   ("J/ψ: the November Revolution",
    "c c̄. In November 1974 two groups found a new, very narrow resonance at the same time: Richter at SLAC "
    "called it 'ψ', Ting at Brookhaven 'J'. It was proof of a fourth quark (charm) and settled the quark "
    "model. The two shared the 1976 Nobel Prize."))
_s(P, "exotic", {"quarks": ["u", "u", "d", "c", "anti_c"]}, ["lhcb", "hadron"],
   ("Egzotik hadronlar",
    "Kurallar dört ya da beş kuarka da izin veriyor, yeter ki toplam renksiz olsun. 2015'te CERN'deki "
    "[[lhcb|LHCb]] Λ_b bozunmalarında u u d c c̄ pentakuarklarını buldu; o günden beri onlarca tetrakuark "
    "ve pentakuark keşfedildi."),
   ("Exotic hadrons",
    "The rules also allow four or five quarks, as long as the total is colourless. In 2015 "
    "[[lhcb|LHCb]] at CERN found u u d c c̄ pentaquarks in Λ_b decays; dozens of tetraquarks and "
    "pentaquarks have been discovered since."))
_s(P, "free", {"quarks": ["u", "d", "s"]}, ["baryon", "conservation"],
   ("Sıra sizde",
    "Şimdi kendi hadronunuzu kurun. İpuçları: u d s → Λ⁰; d s s → Ξ⁻; u u u → Δ⁺⁺; c ū → D⁰; d b̄ → B⁰. "
    "Renk yükü dengelenmezse (ör. iki kuark) atölye neden olmadığını söyler."),
   ("Your turn",
    "Now build your own hadron. Hints: u d s → Λ⁰; d s s → Ξ⁻; u u u → Δ⁺⁺; c ū → D⁰; d b̄ → B⁰. If the "
    "colour charge does not balance (e.g. two quarks), the workshop tells you why not."))

# ============================================================ 03 CERN complex
P = "complex"
_s(P, "intro", {"focus": None, "pos": 0.0}, ["cern", "www"],
   ("CERN: bir hızlandırıcılar zinciri",
    "[[cern|CERN]] 1954'te 12 ülkeyle kuruldu; bugün 25 üye devleti var ve Türkiye 2015'ten beri ortak üye. "
    "LHC tek başına çalışamaz: protonlar beş makineden oluşan bir zincirde adım adım hızlanır. ▶ ile bir "
    "protonun yolculuğunu izleyin; her makineye tıklayıp ayrıntılarını açın."),
   ("CERN: a chain of accelerators",
    "[[cern|CERN]] was founded by 12 countries in 1954; today it has 25 Member States, and Türkiye has been "
    "an Associate Member since 2015. The LHC cannot work alone: protons are accelerated step by step in a "
    "chain of five machines. Press ▶ to follow one proton's journey; click any machine for details."))
_s(P, "source", {"focus": "source", "pos": 0.02}, ["proton"],
   ("Bir şişe hidrojen",
    "Her şey basit bir hidrojen gazı şişesiyle başlar. İyon kaynağında hidrojen atomlarına bir elektron "
    "daha eklenir: H⁻ iyonu (bir proton + iki elektron). Tek bir şişe LHC'yi aylarca besler; bir demet için "
    "gereken hidrojen birkaç nanogram kadardır."),
   ("A bottle of hydrogen",
    "It all starts with a simple bottle of hydrogen gas. In the ion source an extra electron is added to "
    "hydrogen atoms: the H⁻ ion (one proton + two electrons). One bottle feeds the LHC for months; a beam "
    "needs only a few nanograms of hydrogen."))
_s(P, "linac4", {"focus": "linac4", "pos": 0.12}, ["linac4", "rf_cavity"],
   ("Linac4 → 160 MeV",
    "[[linac4|Linac4]] 86 m'lik düz bir hızlandırıcı. [[rf_cavity|Radyo frekansı boşlukları]] iyonları "
    "160 MeV'e, ışık hızının %52'sine çıkarır. Sağdaki göstergeler hız, γ ve 'Ay'a yarış' gecikmesini "
    "gösteriyor: ışıkla Ay'a yarışsa, iyon yarı yolda kalırdı."),
   ("Linac4 → 160 MeV",
    "[[linac4|Linac4]] is an 86 m straight accelerator. [[rf_cavity|Radio-frequency cavities]] bring the "
    "ions to 160 MeV, 52% of the speed of light. The gauges on the right show speed, γ and the 'race to the "
    "Moon' lag: racing a light pulse to the Moon, the ion would be left halfway."))
_s(P, "psb", {"focus": "psb", "pos": 0.28}, ["psb"],
   ("Booster → 2 GeV",
    "[[psb|PS Booster]]'a girerken iyonlar ince bir karbon folyodan geçer ve iki elektronunu bırakır: artık "
    "saf protonlar. Üst üste dört küçük halkada 2 GeV'e hızlanırlar — ışık hızının %95'i."),
   ("Booster → 2 GeV",
    "Entering the [[psb|PS Booster]], the ions pass through a thin carbon foil and leave both electrons "
    "behind: bare protons now. In four stacked small rings they reach 2 GeV — 95% of the speed of light."))
_s(P, "ps", {"focus": "ps", "pos": 0.44}, ["ps", "bunch"],
   ("PS → 26 GeV",
    "1959'dan beri çalışan [[ps|Proton Synchrotron]], 628 m'lik halkasında protonları 26 GeV/c'ye çıkarır. "
    "Burada demet, LHC için 25 ns arayla dizilmiş [[bunch|paketlere]] bölünür. Hız artık ışık hızının "
    "%99.93'ü: buradan sonra enerji artışı hızı neredeyse hiç değiştirmez, γ'yı büyütür."),
   ("PS → 26 GeV",
    "The [[ps|Proton Synchrotron]], running since 1959, takes protons to 26 GeV/c in its 628 m ring. Here "
    "the beam is split into the [[bunch|bunches]] spaced 25 ns apart that the LHC needs. The speed is now "
    "99.93% of light: from here on, more energy hardly changes the speed — it grows γ."))
_s(P, "sps", {"focus": "sps", "pos": 0.62}, ["sps", "w_boson"],
   ("SPS → 450 GeV",
    "6.9 km'lik [[sps|SPS]] protonları 450 GeV'e çıkarır. 1983'te bu makine proton–karşıt proton "
    "çarpıştırıcısı olarak çalışırken [[w_boson|W]] ve Z bozonlarını keşfetti. Dolum sırasında SPS, LHC'ye "
    "her demet için onlarca kez 'tren' gönderir."),
   ("SPS → 450 GeV",
    "The 6.9 km [[sps|SPS]] takes protons to 450 GeV. In 1983, running as a proton–antiproton collider, "
    "this machine discovered the [[w_boson|W]] and Z bosons. During filling the SPS sends 'trains' into the "
    "LHC dozens of times for each beam."))
_s(P, "inject", {"focus": "lhc", "pos": 0.78}, ["lhc", "dipole"],
   ("LHC'ye enjeksiyon",
    "Protonlar iki transfer hattıyla LHC'ye girer: biri saat yönünde, diğeri tersine dolaşan iki demet. "
    "[[dipole|Dipol mıknatıslar]] 450 GeV'de yalnızca ~0.54 T alan üretir. Tam doldurma, demet başına "
    "binlerce paket demektir."),
   ("Injection into the LHC",
    "Protons enter the LHC through two transfer lines: two beams, one circulating clockwise and the other "
    "anticlockwise. At 450 GeV the [[dipole|dipole magnets]] run at only ~0.54 T. A full fill means "
    "thousands of bunches per beam."))
_s(P, "ramp", {"focus": "lhc", "pos": 0.9, "ramp": True}, ["superconductivity", "lorentz_factor"],
   ("Rampa: 450 GeV → 6.8 TeV",
    "Yaklaşık 20 dakikada mıknatıs akımı ve alan yükselir; enerji 15 katına çıkar. 6.8 TeV'de "
    "[[lorentz_factor|γ ≈ 7250]]: protonun hızı ışıktan saniyede yalnızca ~3 m yavaş. Proton saniyede "
    "11 245 tur atar."),
   ("The ramp: 450 GeV → 6.8 TeV",
    "Over about 20 minutes the magnet current and field rise; the energy grows fifteen-fold. At 6.8 TeV "
    "[[lorentz_factor|γ ≈ 7250]]: the proton is only ~3 m/s slower than light. It goes round 11 245 times "
    "a second."))
_s(P, "collide", {"focus": "lhc", "pos": 1.0, "collide": True}, ["atlas", "cms", "alice", "lhcb"],
   ("Dört çarpışma noktası",
    "Demetler dört noktada kesişir: [[atlas|ATLAS]] (Point 1), [[alice|ALICE]] (2), [[cms|CMS]] (5) ve "
    "[[lhcb|LHCb]] (8). 'Kararlı demet' ilan edilince saatlerce çarpışma kaydedilir. Bu noktalara tıklayın; "
    "her deneyin neyi aradığını görün."),
   ("Four collision points",
    "The beams cross at four points: [[atlas|ATLAS]] (Point 1), [[alice|ALICE]] (2), [[cms|CMS]] (5) and "
    "[[lhcb|LHCb]] (8). Once 'stable beams' is declared, collisions are recorded for hours. Click these "
    "points to see what each experiment looks for."))
_s(P, "others", {"focus": "others", "pos": 1.0}, ["isolde", "antimatter_factory"],
   ("LHC'den fazlası",
    "Zincir başka deneyleri de besler: [[isolde|ISOLDE]] nadir izotoplar üretir, [[antimatter_factory|AD ve "
    "ELENA]] antihidrojen yapar, n_TOF nötronlarla çalışır, Kuzey Alan SPS demetleriyle sabit hedef "
    "deneyleri yürütür. CERN'deki fizikçilerin çoğu LHC dışında çalışır."),
   ("More than the LHC",
    "The chain also feeds other experiments: [[isolde|ISOLDE]] makes rare isotopes, "
    "[[antimatter_factory|AD and ELENA]] make antihydrogen, n_TOF works with neutrons, the North Area runs "
    "fixed-target experiments with SPS beams. Many physicists at CERN work outside the LHC."))
_s(P, "timeline", {"focus": None, "pos": 1.0, "timeline": True}, ["hl_lhc", "fcc", "grid"],
   ("Zaman çizelgesi ve gelecek",
    "LHC: ilk demet 2008, 7 TeV çarpışmalar 2010, Higgs 2012, 13 TeV 2015, 13.6 TeV 2022. Run 3, 27 Haziran "
    "2026'da bitti ve LHC başlangıcından beri ~550 fb⁻¹ teslim etti. Şimdi Uzun Kapanma 3 sürüyor: "
    "[[hl_lhc|HL-LHC]] 2030'da başlayacak. Daha uzak gelecekte ~91 km'lik [[fcc|FCC]] tartışılıyor."),
   ("Timeline and future",
    "LHC: first beam 2008, 7 TeV collisions 2010, Higgs 2012, 13 TeV 2015, 13.6 TeV 2022. Run 3 ended on "
    "27 June 2026, with ~550 fb⁻¹ delivered since the LHC began. Long Shutdown 3 is now under way: the "
    "[[hl_lhc|HL-LHC]] is due to start in 2030. Further ahead, the ~91 km [[fcc|FCC]] is being discussed."))

# ============================================================ 04 LHC ring
P = "ring"
_s(P, "ring", {"view": "ring"}, ["lhc", "vacuum"],
   ("27 km'lik halka",
    "[[lhc|LHC]] 26 659 m çevreli, ortalama 100 m derinlikte bir tünelde. Tam bir çember değildir: sekiz "
    "eğri 'ark' ve sekiz düz bölümden oluşur. Düz bölümlerde deneyler, hızlandırıcı boşluklar, demet "
    "temizleme ve boşaltma sistemleri bulunur. İki demet ayrı borularda, [[vacuum|ultra yüksek vakumda]] "
    "dolaşır."),
   ("A 27 km ring",
    "The [[lhc|LHC]] lies in a tunnel 26 659 m around, on average 100 m deep. It is not a perfect circle: "
    "eight curved 'arcs' and eight straight sections. The straight sections hold the experiments, the "
    "accelerating cavities, beam cleaning and the beam dump. The two beams circulate in separate pipes, "
    "in [[vacuum|ultra-high vacuum]]."))
_s(P, "dipole", {"view": "dipole"}, ["dipole", "superconductivity"],
   ("Süperiletken dipoller",
    "Arklarda 1232 [[dipole|dipol mıknatıs]] var. Kesitte iki demet borusu yan yana; alanları zıt yönde, "
    "bu yüzden zıt yönde dönen iki demet aynı tarafa bükülür. Bobinler 1.9 K'deki süperakışkan helyumla "
    "[[superconductivity|süperiletken]] tutulur."),
   ("Superconducting dipoles",
    "The arcs hold 1232 [[dipole|dipole magnets]]. In cross-section the two beam pipes sit side by side "
    "with opposite fields, so two beams running in opposite directions both bend the same way. The coils "
    "are kept [[superconductivity|superconducting]] by superfluid helium at 1.9 K."))
_s(P, "field", {"view": "dipole", "energy": 6800.0}, ["dipole", "pt"],
   ("Enerji ↔ manyetik alan",
    "Bir parçacığı ρ yarıçaplı çemberde tutmak için p = 0.3·B·ρ gerekir. LHC'de ρ = 2804 m. Kaydırıcıyla "
    "enerjiyi değiştirin: 450 GeV'de 0.54 T, 6.8 TeV'de 8.1 T, tasarım değeri 7 TeV'de 8.33 T. Daha büyük "
    "bir enerji ya daha güçlü mıknatıs ya da daha büyük bir halka ister — FCC'nin mantığı bu."),
   ("Energy ↔ magnetic field",
    "Keeping a particle on a circle of radius ρ needs p = 0.3·B·ρ. In the LHC ρ = 2804 m. Move the slider "
    "to change the energy: 0.54 T at 450 GeV, 8.1 T at 6.8 TeV, 8.33 T at the design 7 TeV. Higher energy "
    "needs either stronger magnets or a bigger ring — the logic of the FCC."))
_s(P, "rf", {"view": "ring", "show_bunches": True}, ["rf_cavity", "bunch"],
   ("Paketler ve RF",
    "400.79 MHz'deki [[rf_cavity|RF boşlukları]] çevre boyunca 35 640 'kova' oluşturur; bunların her "
    "onuncusuna kadar bir [[bunch|paket]] yerleşir, 25 ns arayla. Paketlerin arasındaki 3 μs'lik boşluk, "
    "acil durumda demeti boşaltan mıknatısların açılabilmesi için bırakılır."),
   ("Bunches and RF",
    "The 400.79 MHz [[rf_cavity|RF cavities]] create 35 640 'buckets' around the ring; up to every tenth "
    "is filled with a [[bunch|bunch]], 25 ns apart. A 3 μs gap is left in the train so that the dump "
    "kicker magnets can switch on in an emergency."))
_s(P, "stored", {"view": "ring", "show_bunches": True}, ["beam_dump"],
   ("Depolanan enerji",
    "Tasarım değerlerinde demet başına 2808 × 1.15 × 10¹¹ proton × 7 TeV ≈ 362 MJ: 150 km/sa hızla giden "
    "400 tonluk bir trenin enerjisi. Bu enerjiyi güvenle durdurmak için [[beam_dump|demet boşaltma]] sistemi "
    "demeti bir turda grafit bloğa gönderir."),
   ("Stored energy",
    "At design values each beam holds 2808 × 1.15 × 10¹¹ protons × 7 TeV ≈ 362 MJ: the energy of a "
    "400-tonne train at 150 km/h. To stop that energy safely, the [[beam_dump|beam dump]] system sends the "
    "beam into a graphite block within one turn."))
_s(P, "lumi", {"view": "lumi"}, ["luminosity", "pileup", "cross_section"],
   ("Işınlık ve üst üste binme",
    "Çarpışma sayısı [[luminosity|ışınlıkla]] belirlenir. Panelde paket başına proton sayısını, paket "
    "sayısını, β*'ı (çarpışma noktasındaki odaklanma) ve yayınımı değiştirin. Sonuçlar: anlık ışınlık, "
    "paket geçişi başına çarpışma sayısı ([[pileup|pile-up]]) ve saniyede kaç Higgs, Z ya da top çifti "
    "üretildiği."),
   ("Luminosity and pile-up",
    "The collision rate is set by the [[luminosity|luminosity]]. In the panel change the protons per "
    "bunch, the number of bunches, β* (the focusing at the collision point) and the emittance. Results: "
    "instantaneous luminosity, collisions per crossing ([[pileup|pile-up]]) and how many Higgs, Z or top "
    "pairs are made each second."))
_s(P, "sync", {"view": "sync"}, ["synchrotron_radiation"],
   ("Neden proton?",
    "Çembersel yolda yüklü parçacıklar [[synchrotron_radiation|senkrotron ışınımı]] yayar; kayıp γ⁴ ile "
    "büyür. Aynı tünelde LEP'in 104.5 GeV'lik elektronları her turda ~3 GeV kaybediyordu; LHC'nin 6.8 TeV "
    "protonları ~6 keV kaybeder. Grafik, enerjiye göre tur başına kaybı iki parçacık için karşılaştırıyor."),
   ("Why protons?",
    "Charged particles on a circular path emit [[synchrotron_radiation|synchrotron radiation]]; the loss "
    "grows as γ⁴. In the same tunnel, LEP's 104.5 GeV electrons lost ~3 GeV per turn; the LHC's 6.8 TeV "
    "protons lose ~6 keV. The chart compares the loss per turn versus energy for both particles."))

# ============================================================ 05 Collision & detector
P = "detector"
_s(P, "crossing", {"stage": 0}, ["bunch", "pileup"],
   ("Paketler kesişiyor",
    "Her 25 ns'de bir, iki [[bunch|paket]] çarpışma noktasında kesişir. 10¹¹ protondan yalnızca birkaç düzinesi "
    "gerçekten çarpışır ([[pileup|pile-up]]). Gri izler bu sıradan çarpışmalar; asıl ilginç olay genellikle "
    "tek bir tanesidir. Yukarıdan bir süreç seçin ve 'Yeni olay'a basın."),
   ("Bunches cross",
    "Every 25 ns two [[bunch|bunches]] cross at the collision point. Of 10¹¹ protons only a few dozen "
    "actually collide ([[pileup|pile-up]]). The grey tracks are these ordinary collisions; the interesting "
    "event is usually just one of them. Pick a process above and press 'New event'."))
_s(P, "hard", {"stage": 1}, ["cross_section", "mass_energy"],
   ("Sert çarpışma",
    "Aslında protonlar değil, içlerindeki kuarklar ve gluonlar çarpışır. Enerjileri yeni parçacıklara "
    "dönüşür: Higgs, Z, W, top çiftleri... Bunlar 10⁻²² saniye içinde bozunur; dedektör yalnızca kararlı "
    "ya da uzun ömürlü ürünlerini görür. Seçilen sürecin [[cross_section|tesir kesiti]] ne kadar nadir "
    "olduğunu söyler."),
   ("The hard collision",
    "It is not the protons that collide but the quarks and gluons inside them. Their energy turns into new "
    "particles: Higgs, Z, W, top pairs... These decay within 10⁻²² seconds; the detector only sees their "
    "stable or long-lived products. The [[cross_section|cross section]] of the chosen process says how rare "
    "it is."))
_s(P, "tracker", {"stage": 2}, ["tracker", "pixel", "pt", "solenoid"],
   ("İzleyici: kıvrılan yollar",
    "Yüklü parçacıklar silikon katmanlarda noktalar bırakır. [[solenoid|Solenoidin]] alanı onları büker: "
    "R = pT / (0.3·B). Düşük momentumlu parçacıklar kıvrılıp döner ('curler'), yüksek momentumlular "
    "neredeyse düz gider. Bir ize tıklayın: kimliğini ve [[pt|pT]]'sini görün."),
   ("Tracker: curving paths",
    "Charged particles leave points in the silicon layers. The [[solenoid|solenoid]] field bends them: "
    "R = pT / (0.3·B). Low-momentum particles curl round ('curlers'), high-momentum ones go almost "
    "straight. Click a track to see its identity and [[pt|pT]]."))
_s(P, "ecal", {"stage": 3}, ["ecal", "photon"],
   ("ECAL: elektronlar ve fotonlar",
    "Elektronlar ve fotonlar [[ecal|elektromanyetik kalorimetrede]] sağanak başlatıp durur. Yeşil "
    "çubuklar bırakılan enerjiyi gösterir. İzi olmayan ama ECAL'de enerji bırakan parçacık bir "
    "[[photon|foton]]dur; izi olan ise elektron."),
   ("ECAL: electrons and photons",
    "Electrons and photons start a shower and stop in the [[ecal|electromagnetic calorimeter]]. The green "
    "bars show the energy deposited. A particle with no track but energy in the ECAL is a "
    "[[photon|photon]]; one with a track is an electron."))
_s(P, "hcal", {"stage": 4}, ["hcal", "jet"],
   ("HCAL: hadronlar ve jetler",
    "Pionlar, protonlar, nötronlar ECAL'i geçip [[hcal|hadronik kalorimetrede]] durur. Kuark ve gluonlardan "
    "doğan hadron demetleri, [[jet|jetler]], burada geniş enerji kümeleri olarak görünür. Top kuark "
    "olaylarında jetlerden biri ikincil tepe noktasından başlar: b-jet."),
   ("HCAL: hadrons and jets",
    "Pions, protons and neutrons pass the ECAL and stop in the [[hcal|hadronic calorimeter]]. Sprays of "
    "hadrons from quarks and gluons, [[jet|jets]], show up here as wide clusters of energy. In top quark "
    "events one of the jets starts from a secondary vertex: a b jet."))
_s(P, "muon", {"stage": 5}, ["muon_chamber", "toroid"],
   ("Müonlar her şeyi geçer",
    "Müonlar kalorimetrelerde neredeyse hiç enerji bırakmaz ve mıknatısı geçip [[muon_chamber|müon "
    "odacıklarına]] ulaşır. CMS'te demir boyunduruktaki ters alan müonu bu kez öbür yöne büker; ATLAS'ta "
    "toroidler onu r–z düzleminde büker."),
   ("Muons punch through",
    "Muons leave almost no energy in the calorimeters and cross the magnet to reach the "
    "[[muon_chamber|muon chambers]]. In CMS the reversed field in the iron yoke bends the muon the other "
    "way; in ATLAS the toroids bend it in the r–z plane."))
_s(P, "met", {"stage": 6}, ["met", "neutrino"],
   ("Görünmeyenler: MET",
    "Nötrinolar hiç iz bırakmadan kaçar. Ama enine düzlemde momentum dengede olmalıdır; dengesizlik "
    "[[met|kayıp enine momentum]] okuyla gösterilir. W → ℓν olaylarında bu ok, nötrinonun nereye gittiğini "
    "gösterir."),
   ("The invisible: MET",
    "Neutrinos escape without a trace. But momentum in the transverse plane must balance; the imbalance is "
    "shown by the [[met|missing transverse momentum]] arrow. In W → ℓν events this arrow shows where the "
    "neutrino went."))
_s(P, "trigger", {"stage": 7}, ["trigger", "grid"],
   ("Tetikleyici: saniyede 40 milyon karar",
    "Her olayı saklamak imkânsız. [[trigger|Tetikleyici]] mikrosaniyeler içinde yüksek enerjili lepton, "
    "foton, jet ya da büyük MET arar; saniyede 40 milyon geçişten ~1000–5000'i kaydedilir ve dünyaya "
    "yayılmış [[grid|hesaplama ağına]] gönderilir."),
   ("Trigger: 40 million decisions a second",
    "Keeping every event is impossible. The [[trigger|trigger]] looks within microseconds for energetic "
    "leptons, photons, jets or large MET; of 40 million crossings per second ~1000–5000 are recorded and "
    "sent to the worldwide [[grid|computing grid]]."))
_s(P, "reco", {"stage": 8}, ["invariant_mass", "eta"],
   ("Yeniden yapılandırma ve değişmez kütle",
    "Yazılım izleri ve enerji kümelerini parçacıklara dönüştürür: elektron, müon, foton, jet, MET. Sonra "
    "bozunma ürünlerinden [[invariant_mass|değişmez kütle]] hesaplanır. H → γγ olayında iki fotonun "
    "kütlesi 125 GeV'e, Z → μμ olayında 91 GeV'e yakın çıkar. Sağdaki tabloya bakın."),
   ("Reconstruction and invariant mass",
    "Software turns tracks and energy clusters into particles: electrons, muons, photons, jets, MET. Then "
    "the [[invariant_mass|invariant mass]] of the decay products is computed. In an H → γγ event the two "
    "photons give about 125 GeV, in Z → μμ about 91 GeV. See the table on the right."))

# ============================================================ 06 Higgs discovery
P = "higgs"
_s(P, "question", {"lumi": 0.0}, ["higgs_field", "higgs_boson"],
   ("Soru: kütle nereden geliyor?",
    "1964'te Brout ve Englert, Higgs, Guralnik–Hagen–Kibble, kuvvet taşıyıcıların nasıl kütle "
    "kazanabileceğini gösterdi: evreni dolduran bir [[higgs_field|alan]]. Kuramın tek doğrudan kanıtı yeni "
    "bir parçacık olacaktı. Kütlesi öngörülemiyordu; 48 yıl sürecek bir arama başladı."),
   ("The question: where does mass come from?",
    "In 1964 Brout and Englert, Higgs, and Guralnik–Hagen–Kibble showed how force carriers could gain mass: "
    "a [[higgs_field|field]] filling the universe. The only direct proof of the theory would be a new "
    "particle. Its mass could not be predicted; a search that would take 48 years began."))
_s(P, "decays", {"lumi": 0.0, "show": "br"}, ["branching_ratio", "cross_section"],
   ("Nasıl üretilir, nasıl bozunur?",
    "LHC'de Higgs çoğunlukla gluon füzyonuyla, bir top kuark döngüsü üzerinden üretilir (~1.3 milyar "
    "çarpışmada bir). En sık b b̄'ye bozunur ama bu kanal jet arka planında boğulur. Keşif iki nadir ama "
    "temiz kanalda yapıldı: γγ (%0.23) ve ZZ* → 4ℓ."),
   ("How is it made, how does it decay?",
    "At the LHC the Higgs is mostly made by gluon fusion, through a top-quark loop (about one in 1.3 "
    "billion collisions). It decays most often to b b̄, but that channel drowns in the jet background. "
    "The discovery was made in two rare but clean channels: γγ (0.23%) and ZZ* → 4ℓ."))
_s(P, "background", {"lumi": 1.0, "channel": "gg"}, ["background", "invariant_mass"],
   ("Arka planın denizi",
    "İki fotonlu her olayın [[invariant_mass|değişmez kütlesini]] hesaplayıp histograma koyalım. İlk "
    "veride gördüğünüz, düzgün azalan bir [[background|arka plan]]: Higgs olmadan da iki foton üreten "
    "sıradan süreçler. Higgs, bu eğrinin üstünde 125 GeV civarında küçük bir tümsek olmalı."),
   ("A sea of background",
    "Compute the [[invariant_mass|invariant mass]] of every two-photon event and fill a histogram. In the "
    "first data you see a smoothly falling [[background|background]]: ordinary processes that make two "
    "photons without any Higgs. The Higgs should be a small bump on this curve near 125 GeV."))
_s(P, "2011", {"lumi": 4.8, "channel": "gg"}, ["significance"],
   ("2011: ilk ipuçları",
    "2011 sonunda her deney ~5 fb⁻¹ 7 TeV verisi topladı. 13 Aralık 2011'de ATLAS ve CMS 125 GeV civarında "
    "~2–3σ'luk fazlalıklar gösterdi: heyecan verici ama keşif değil. Böyle tümsekler şansla da çıkabilir."),
   ("2011: first hints",
    "By the end of 2011 each experiment had ~5 fb⁻¹ of 7 TeV data. On 13 December 2011 ATLAS and CMS showed "
    "excesses of ~2–3σ near 125 GeV: exciting, but not a discovery. Bumps like that can appear by chance."))
_s(P, "2012", {"lumi": 10.1, "channel": "gg"}, ["significance", "higgs_boson"],
   ("4 Temmuz 2012: \"Sanırım bulduk\"",
    "2012'nin ilk yarısında 8 TeV'de ~5 fb⁻¹ daha eklendi. 4 Temmuz 2012'de CERN'deki seminerde iki deney "
    "de γγ ve 4ℓ kanallarını birleştirerek ~5σ'luk yeni bir bozon gösterdi. Genel Direktör Rolf Heuer: "
    "\"Bir meslekten olmayan olarak söylüyorum: sanırım bulduk.\""),
   ("4 July 2012: \"I think we have it\"",
    "In the first half of 2012 ~5 fb⁻¹ more were added at 8 TeV. At the CERN seminar on 4 July 2012 both "
    "experiments, combining the γγ and 4ℓ channels, showed a new boson at ~5σ. Director-General Rolf Heuer: "
    "\"As a layman I would now say: I think we have it.\""))
_s(P, "sigma", {"lumi": 10.1, "channel": "gg", "show": "p0"}, ["significance"],
   ("5σ ne demek?",
    "Sağdaki p₀ eğrisi, her kütle değerinde 'yalnızca arka plan' varsayımının ne kadar olası olduğunu "
    "gösterir. 125 GeV'de çukur derinleşir. 5σ, arka plan dalgalanmasının bu kadar büyük bir fazlalık "
    "üretme olasılığının 3.5 milyonda bir olduğu anlamına gelir. Yüzde 99.99994 emin olmak gibi."),
   ("What does 5σ mean?",
    "The p₀ curve on the right shows, at each mass, how likely the 'background only' hypothesis is. At "
    "125 GeV the dip deepens. 5σ means the chance that a background fluctuation would make an excess this "
    "big is one in 3.5 million. Like being 99.99994% sure."))
_s(P, "golden", {"lumi": 10.1, "channel": "4l"}, ["muon_chamber", "z_boson"],
   ("Altın kanal: 4 lepton",
    "H → ZZ* → 4ℓ çok nadir: 10 fb⁻¹'de yalnızca birkaç olay. Ama arka plan neredeyse yok ve her lepton "
    "çok iyi ölçülür. Histogramda 91 GeV'de Z → 4ℓ zirvesini, 180 GeV üstünde ZZ sürekliliğini ve 125'te "
    "birkaç olaylık Higgs kümesini görüyorsunuz."),
   ("The golden channel: 4 leptons",
    "H → ZZ* → 4ℓ is very rare: only a handful of events in 10 fb⁻¹. But there is almost no background and "
    "every lepton is measured very well. In the histogram you see the Z → 4ℓ peak at 91 GeV, the ZZ "
    "continuum above 180 GeV and a cluster of a few Higgs events at 125."))
_s(P, "after", {"lumi": 30.0, "channel": "gg"}, ["hl_lhc", "coupling"],
   ("Sonrası: Nobel ve hassas ölçümler",
    "2013 Nobel Fizik Ödülü François Englert ve Peter Higgs'e verildi. Bugün Higgs'in kütlesi 125.20 GeV "
    "olarak ölçülüyor; bağlaşımlarının kütleyle orantılı olduğu doğrulandı. Sıradaki büyük hedef, "
    "Higgs'in kendisiyle etkileşimi — [[hl_lhc|HL-LHC]]'nin görevlerinden biri. ▶ ile verinin büyümesini "
    "izleyin."),
   ("Afterwards: the Nobel and precision",
    "The 2013 Nobel Prize in Physics went to François Englert and Peter Higgs. Today the Higgs mass is "
    "measured as 125.20 GeV and its couplings have been confirmed to scale with mass. The next big target "
    "is how the Higgs interacts with itself — one of the jobs of the [[hl_lhc|HL-LHC]]. Press ▶ to watch "
    "the data grow."))

# ============================================================ 07 Feynman diagrams
P = "feynman"
_s(P, "rules", {"diagram": "ee_mumu"}, ["feynman_diagram", "vertex", "virtual_particle"],
   ("Kurallar",
    "Zaman soldan sağa akar. Düz çizgi ve ok: madde parçacığı; ok geriye bakıyorsa karşıt parçacık. Dalgalı "
    "çizgi foton, kıvrık yay gluon, dalgalı kalın çizgi W/Z, kesikli çizgi Higgs. Çizgilerin buluştuğu "
    "her [[vertex|köşede]] yük korunur. İç çizgiler [[virtual_particle|sanal]] parçacıklardır."),
   ("The rules",
    "Time flows left to right. A straight line with an arrow is a matter particle; an arrow pointing "
    "backwards is an antiparticle. A wavy line is a photon, a curly spring a gluon, a thick wavy line a "
    "W/Z, a dashed line the Higgs. Charge is conserved at every [[vertex|vertex]] where lines meet. "
    "Internal lines are [[virtual_particle|virtual]] particles."))
_s(P, "ee_mumu", {"diagram": "ee_mumu"}, ["photon", "coupling"],
   ("e⁻ e⁺ → μ⁻ μ⁺",
    "Bir elektron ve pozitron yok olur, sanal bir foton oluşur, foton bir müon çiftine dönüşür. İki köşe, "
    "her biri α ≈ 1/137'lik bir [[coupling|bağlaşım]] getirir. Daha yüksek enerjide aynı diyagramda foton "
    "yerine Z de olabilir — LEP bu süreci milyonlarca kez ölçtü."),
   ("e⁻ e⁺ → μ⁻ μ⁺",
    "An electron and a positron annihilate into a virtual photon, which turns into a muon pair. Two "
    "vertices, each bringing a [[coupling|coupling]] of α ≈ 1/137. At higher energy the same diagram can "
    "have a Z instead of the photon — LEP measured this process millions of times."))
_s(P, "compton", {"diagram": "compton"}, ["photon"],
   ("Compton saçılması",
    "Bir foton bir elektrona çarpıp saçılır. 1923'te Compton'ın X-ışını deneyi, ışığın parçacık gibi "
    "momentum taşıdığını gösterdi ve fotonun gerçekliğini kanıtladı."),
   ("Compton scattering",
    "A photon hits an electron and scatters. In 1923 Compton's X-ray experiment showed that light carries "
    "momentum like a particle, proving the photon real."))
_s(P, "beta", {"diagram": "beta"}, ["beta_decay", "w_boson"],
   ("Beta bozunması",
    "Nötrondaki bir d kuark sanal bir W⁻ yayarak u kuarka dönüşür; nötron protona olur. W⁻ hemen bir "
    "elektron ve elektron karşıt nötrinosuna bozunur. Diğer iki kuark 'seyirci'dir. Güneş'teki füzyonun "
    "ilk adımı da zayıf kuvvetle olur."),
   ("Beta decay",
    "A d quark in the neutron emits a virtual W⁻ and becomes a u quark; the neutron becomes a proton. The "
    "W⁻ immediately decays into an electron and an electron antineutrino. The other two quarks are "
    "'spectators'. The first step of fusion in the Sun is also weak."))
_s(P, "muon_decay", {"diagram": "muon_decay"}, ["lifetime"],
   ("Müon bozunması",
    "μ⁻ bir ν_μ'ya dönüşür ve sanal bir W⁻ yayar; W⁻ → e⁻ ν̄ₑ. En temiz zayıf süreçtir: ölçülen 2.197 μs "
    "ömür, zayıf kuvvetin gücünü (Fermi sabiti) en hassas veren ölçümdür."),
   ("Muon decay",
    "The μ⁻ turns into a ν_μ and emits a virtual W⁻; W⁻ → e⁻ ν̄ₑ. It is the cleanest weak process: the "
    "measured 2.197 μs lifetime gives the strength of the weak force (the Fermi constant) most precisely."))
_s(P, "drell_yan", {"diagram": "drell_yan"}, ["z_boson"],
   ("Drell–Yan: q q̄ → Z → ℓℓ",
    "Protonun içindeki bir kuark ile diğer protondaki bir karşıt kuark yok olup bir Z oluşturur; Z iki "
    "leptona bozunur. LHC'de en temiz süreçlerden biridir ve dedektörleri kalibre etmek için kullanılır."),
   ("Drell–Yan: q q̄ → Z → ℓℓ",
    "A quark in one proton and an antiquark in the other annihilate into a Z, which decays to two leptons. "
    "One of the cleanest processes at the LHC, used to calibrate the detectors."))
_s(P, "w_prod", {"diagram": "w_prod"}, ["w_boson", "met"],
   ("W üretimi",
    "u ve d̄ birleşip bir W⁺ yapar; W⁺ bir pozitron ve nötrinoya bozunur. Nötrino görünmez, sadece "
    "[[met|kayıp enine momentum]] olarak fark edilir. Protonda iki u kuark olduğu için LHC W⁺'yı W⁻'den daha "
    "çok üretir."),
   ("W production",
    "u and d̄ merge into a W⁺, which decays into a positron and a neutrino. The neutrino is invisible, "
    "noticed only as [[met|missing transverse momentum]]. Because the proton has two u quarks, the LHC "
    "makes more W⁺ than W⁻."))
_s(P, "qq_gluon", {"diagram": "qq_gluon"}, ["gluon", "jet"],
   ("Gluon değiş tokuşu",
    "İki kuark bir [[gluon|gluon]] değiş tokuş ederek saçılır. LHC'deki en sık sert süreç budur; sonuç iki "
    "güçlü [[jet|jettir]]. Güçlü bağlaşım αs ≈ 0.12 olduğu için bu süreçler elektromanyetik olanlardan çok "
    "daha olasıdır."),
   ("Gluon exchange",
    "Two quarks scatter by exchanging a [[gluon|gluon]]. This is the most frequent hard process at the "
    "LHC; the result is two energetic [[jet|jets]]. With αs ≈ 0.12, these processes are far more likely than "
    "electromagnetic ones."))
_s(P, "gg_tt", {"diagram": "gg_tt"}, ["quark"],
   ("Top kuark çifti",
    "İki gluon birleşip bir top–karşıt top çifti yapar. Top kuark en ağır temel parçacıktır (172.6 GeV, "
    "bir altın atomu kadar) ve hadron oluşturamadan, 5 × 10⁻²⁵ s'de bir W ve b kuarka bozunur."),
   ("A top-quark pair",
    "Two gluons merge into a top–antitop pair. The top quark is the heaviest elementary particle "
    "(172.6 GeV, about a gold atom) and decays to a W and a b quark within 5 × 10⁻²⁵ s, before it can form "
    "a hadron."))
_s(P, "ggf", {"diagram": "ggf"}, ["higgs_boson", "coupling"],
   ("Gluon füzyonu: g g → H",
    "Gluonlar Higgs'e doğrudan bağlanmaz (kütlesizler), ama bir top kuark döngüsü üzerinden bağlanabilir. "
    "Top çok ağır olduğu için Higgs'le en güçlü bağlaşan parçacıktır; LHC'deki Higgs'lerin ~%87'si bu "
    "yolla üretilir."),
   ("Gluon fusion: g g → H",
    "Gluons do not couple to the Higgs directly (they are massless), but they can through a top-quark "
    "loop. Being so heavy, the top couples most strongly to the Higgs; ~87% of the LHC's Higgs bosons are "
    "made this way."))
_s(P, "vbf", {"diagram": "vbf"}, ["w_boson"],
   ("Vektör bozon füzyonu",
    "İki kuark birer W (ya da Z) yayar; bunlar birleşip bir Higgs yapar. Kuarklar hafifçe saparak demet "
    "yönüne yakın iki 'ileri jet' oluşturur — bu süreci tanımanın imzası."),
   ("Vector boson fusion",
    "Two quarks each emit a W (or Z), and these merge into a Higgs. The quarks are slightly deflected and "
    "form two 'forward jets' close to the beam — the signature of this process."))
_s(P, "h_gg", {"diagram": "h_gg"}, ["photon", "virtual_particle"],
   ("H → γγ",
    "Foton kütlesizdir, Higgs'e doğrudan bağlanmaz. Bozunma bir W (ya da top) döngüsüyle olur. Döngülere "
    "yeni, bilinmeyen ağır parçacıklar da girebilir; bu yüzden H → γγ oranının hassas ölçümü yeni fizik "
    "için bir pencere."),
   ("H → γγ",
    "The photon is massless and does not couple to the Higgs directly. The decay goes through a W (or top) "
    "loop. New, unknown heavy particles could enter such loops too, so a precise measurement of H → γγ is a "
    "window on new physics."))
_s(P, "h_4l", {"diagram": "h_4l"}, ["z_boson", "invariant_mass"],
   ("H → ZZ* → 4ℓ",
    "Higgs bir gerçek Z ve bir 'kütlesi kabuk dışı' (sanal) Z*'ye bozunur, çünkü 125 GeV iki gerçek Z için "
    "yetmez (2 × 91 = 182). Her Z iki leptona bozunur. Dört leptonun [[invariant_mass|değişmez kütlesi]] "
    "Higgs kütlesini verir."),
   ("H → ZZ* → 4ℓ",
    "The Higgs decays to a real Z and an 'off-shell' (virtual) Z*, because 125 GeV is not enough for two "
    "real Zs (2 × 91 = 182). Each Z decays to two leptons. The [[invariant_mass|invariant mass]] of the four "
    "leptons gives the Higgs mass."))

# ============================================================ 08 Decay & time
P = "decay"
_s(P, "law", {"particle": "mu-", "mode": "curve"}, ["lifetime"],
   ("Rastgele ama öngörülebilir",
    "Tek bir müonun ne zaman bozunacağını kimse bilemez. Ama binlercesi birlikte N(t) = N₀·e^(−t/τ) "
    "eğrisini izler. Soldaki noktalar canlı bir Monte Carlo: her biri her an aynı olasılıkla bozunur. "
    "Eğri, [[lifetime|ömür]] τ ile çizilen beklentidir."),
   ("Random but predictable",
    "Nobody can say when a single muon will decay. But thousands together follow N(t) = N₀·e^(−t/τ). The "
    "dots on the left are a live Monte Carlo: each one has the same chance to decay at every instant. The "
    "curve is the expectation drawn with the [[lifetime|lifetime]] τ."))
_s(P, "cosmic", {"particle": "mu-", "mode": "cosmic"}, ["time_dilation", "lorentz_factor"],
   ("Kozmik müonlar ve Einstein",
    "Kozmik ışınlar ~15 km yükseklikte müonlar üretir. τ = 2.2 μs ile ışık hızında bile ~660 m'de yarıdan "
    "çoğu bozunmalı ve yere neredeyse hiç ulaşmamalıydı. Ama [[time_dilation|zaman genişlemesi]] sayesinde "
    "saatleri γ kat yavaş işler: her dakika her m²'ye ~10 000 müon ulaşır. Enerjiyi değiştirin."),
   ("Cosmic muons and Einstein",
    "Cosmic rays make muons at ~15 km altitude. With τ = 2.2 μs, even at the speed of light more than half "
    "should decay within ~660 m and almost none should reach the ground. But thanks to "
    "[[time_dilation|time dilation]] their clocks run γ times slower: ~10 000 muons reach each m² every "
    "minute. Change the energy."))
_s(P, "lengths", {"particle": "B0", "mode": "length"}, ["decay_length", "btag"],
   ("LHC'de bozunma uzunlukları",
    "[[decay_length|Bozunma uzunluğu]] L = γβcτ. 50 GeV'lik bir B mezonu ~4.3 mm gider: piksel dedektörü bunu "
    "görür (b-etiketleme). Yüklü pion yüzlerce metre, nötr pion bir mikrondan kısa yol alır. Parçacığı ve "
    "momentumu değiştirip dedektöre göre ölçeği görün."),
   ("Decay lengths at the LHC",
    "[[decay_length|Decay length]] L = γβcτ. A 50 GeV B meson travels ~4.3 mm: the pixel detector sees "
    "that (b-tagging). A charged pion goes hundreds of metres, a neutral pion less than a micron. Change "
    "the particle and momentum and see the scale against the detector."))
_s(P, "ladder", {"particle": "n", "mode": "ladder"}, ["lifetime"],
   ("Ömür merdiveni",
    "Ömürler Z bozonunun 3 × 10⁻²⁵ s'sinden serbest nötronun 878 s'sine kadar 27 mertebe yayılır. Hadronlar arasında "
    "güçlü kuvvetle bozunanlar (ρ, Δ) en kısa, elektromanyetik (π⁰) orta, zayıf (π±, μ, n) en uzun yaşar. Proton "
    "ise bildiğimiz kadarıyla hiç bozunmaz (> 10³⁴ yıl)."),
   ("The lifetime ladder",
    "Lifetimes span 27 orders of magnitude, from the Z boson's 3 × 10⁻²⁵ s to the free neutron's 878 s. "
    "Among hadrons, those decaying via the strong force (ρ, Δ) live shortest, electromagnetic (π⁰) in between, weak "
    "(π±, μ, n) longest. The proton, as far as we know, never decays (> 10³⁴ years)."))
_s(P, "chain", {"particle": "B0", "mode": "chain"}, ["branching_ratio", "conservation"],
   ("Bozunma zinciri",
    "B⁰ → J/ψ K⁰ₛ, J/ψ → μ⁺μ⁻, K⁰ₛ → π⁺π⁻: LHCb'nin madde–karşıt madde farkını ölçtüğü ünlü zincir. Her "
    "adımda yük, enerji ve baryon sayısı korunur; [[branching_ratio|dallanma oranları]] çarpılarak zincirin "
    "toplam olasılığı bulunur."),
   ("A decay chain",
    "B⁰ → J/ψ K⁰ₛ, J/ψ → μ⁺μ⁻, K⁰ₛ → π⁺π⁻: the famous chain in which LHCb measures the matter–antimatter "
    "difference. At each step charge, energy and baryon number are conserved; the "
    "[[branching_ratio|branching ratios]] multiply to give the chain's total probability."))


def steps(page):
    return L.get(page, [])


def text(step, lang):
    t = step.get(lang) or step["en"]
    return t[0], t[1]


from . import lessons_more  # noqa: E402,F401  (steps and modules added in v0.0.2)
from . import lessons_lab  # noqa: E402,F401  (Statistics Lab, v0.0.3)
