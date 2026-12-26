"""Lesson steps added in v0.0.2: four new modules and extra steps in existing ones."""
from .lessons import L, _s

# ============================================================ extra steps in existing modules
_s("complex", "ions", {"focus": None, "pos": 1.0, "ions": True}, ["linac3", "leir", "quark_gluon_plasma"],
   ("Kurşun iyonları: Linac3 → LEIR",
    "LHC her yıl birkaç hafta proton yerine kurşun çekirdekleri çarpıştırır. İyonlar ayrı bir yoldan gelir: "
    "[[linac3|Linac3]] onları nükleon başına 4.2 MeV'e, [[leir|LEIR]] halkası 72 MeV'e çıkarır ve yoğun paketlere "
    "sıkıştırır; sonra aynı PS, SPS ve LHC zincirine girerler. Elektronları adım adım sıyrılır: Pb²⁹⁺ → Pb⁵⁴⁺ → "
    "Pb⁸²⁺. LHC'de her çekirdek 557 TeV taşır ve [[quark_gluon_plasma|kuark–gluon plazması]] oluşur."),
   ("Lead ions: Linac3 → LEIR",
    "For a few weeks each year the LHC collides lead nuclei instead of protons. The ions come by their own path: "
    "[[linac3|Linac3]] brings them to 4.2 MeV per nucleon, the [[leir|LEIR]] ring to 72 MeV and squeezes them into "
    "dense bunches; then they enter the same PS, SPS and LHC chain. Their electrons are stripped step by step: "
    "Pb²⁹⁺ → Pb⁵⁴⁺ → Pb⁸²⁺. In the LHC each nucleus carries 557 TeV and a "
    "[[quark_gluon_plasma|quark–gluon plasma]] forms."))
_s("complex", "facilities", {"focus": "others", "pos": 1.0}, ["isolde", "n_tof", "north_area", "awake"],
   ("Zincirin öbür müşterileri",
    "PSB'den gelen protonlar [[isolde|ISOLDE]]'de 1000'den fazla kararsız izotop üretir. PS demeti kurşun bir "
    "hedefe çarpıp [[n_tof|n_TOF]]'ta enerjisi uçuş süresinden ölçülen nötronlar yaratır. SPS'ten çıkan demetler "
    "[[north_area|Kuzey Alan]]'daki sabit hedef deneylerine gider; [[awake|AWAKE]] ise plazma dalgasıyla, "
    "geleneksel boşluklardan yüzlerce kat güçlü alanlarla elektron hızlandırmayı dener."),
   ("The chain's other customers",
    "Protons from the PSB make more than 1000 unstable isotopes at [[isolde|ISOLDE]]. The PS beam hits a lead "
    "target to make neutrons whose energy [[n_tof|n_TOF]] measures from their time of flight. Beams from the SPS "
    "go to the fixed-target experiments of the [[north_area|North Area]]; [[awake|AWAKE]] tries accelerating "
    "electrons with a plasma wave, with fields hundreds of times stronger than in ordinary cavities."))
_s("detector", "others", {"stage": 8, "geo": "alice"}, ["tpc", "lhcb", "alice"],
   ("ALICE, LHCb ve 3D görünüm",
    "Bu adımda ALICE benzeri dedektör seçili (LHCb için üst çubuğu kullanın): ALICE'in dev [[tpc|TPC]]'si her izden yüzlerce nokta alır ve 0.5 T'lık "
    "zayıf alanda düşük momentumlu izler bile ölçülür. [[lhcb|LHCb]] ileri yönlü bir spektrometredir: z–x "
    "görünümünde izler 4 Tm'lik dipolde bükülür. '3D' düğmesiyle olayı sürükleyerek döndürün; bir jetin "
    "etiketine tıklayınca içindeki parçacıklar listelenir, sol alttaki büyüteç tepe noktalarını gösterir."),
   ("ALICE, LHCb and the 3D view",
    "This step selects the ALICE-like detector (use the top bar for LHCb): ALICE's huge [[tpc|TPC]] takes hundreds of points per track, and in its "
    "weak 0.5 T field even low-momentum tracks are measured. [[lhcb|LHCb]] is a forward spectrometer: in the z–x "
    "view the tracks bend in its 4 Tm dipole. Press '3D' and drag to turn the event; click a jet's label to list "
    "its particles; the magnifier at the bottom left shows the vertices."))
_s("higgs", "channels", {"lumi": 30.0, "channel": "ww"}, ["branching_ratio", "w_boson"],
   ("Diğer kanallar ve kütle ölçümü",
    "Kanal listesinden H → WW (iki lepton + iki nötrino: tümsek yerine geniş bir fazlalık), H → ττ ve H → bb̄ "
    "(VH üretimi) kanallarını açın: çok daha bol ama arka planları zor. Sağdaki kütle kutusu γγ ve 4ℓ "
    "spektrumlarına sinyal şeklini her kütle değerinde uydurur; χ²'nin en küçük olduğu değer m_H, 1 birim "
    "yükseldiği aralık belirsizliktir. 30 fb⁻¹'de ≈ 0.3 GeV'lik hassasiyete inilir."),
   ("Other channels and the mass",
    "From the channel list open H → WW (two leptons + two neutrinos: a broad excess instead of a bump), H → ττ "
    "and H → bb̄ (VH production): far more plentiful but with hard backgrounds. The mass box on the right fits "
    "the signal shape to the γγ and 4ℓ spectra at every mass; where χ² is smallest is m_H, and where it rises by "
    "1 is the uncertainty. At 30 fb⁻¹ the precision reaches ≈ 0.3 GeV."))

# ============================================================ 09 QCD and the proton
P = "qcd"
_s(P, "inside", {"mode": "proton"}, ["proton", "gluon", "pdf"],
   ("Protonun içi kalabalık",
    "Proton yalnızca üç kuark değildir. Üç 'değerlik' kuarkının (u u d) yanında sürekli doğup kaybolan gluonlar ve "
    "kuark–karşıt kuark çiftlerinden ('deniz') oluşan bir kalabalık vardır. Kaydırıcıyla daha ince bakın "
    "(daha yüksek Q): ne kadar yakından bakarsanız o kadar çok gluon ve deniz kuarkı görürsünüz."),
   ("The inside of a proton is crowded",
    "A proton is not just three quarks. Next to the three 'valence' quarks (u u d) there is a crowd of gluons and "
    "quark–antiquark pairs (the 'sea') that keep appearing and disappearing. Look more finely with the slider "
    "(higher Q): the closer you look, the more gluons and sea quarks you see."))
_s(P, "pdf", {"mode": "pdf"}, ["pdf"],
   ("Parton dağılım fonksiyonları",
    "[[pdf|PDF]]'ler bir partonun protonun momentumunun x kesrini taşıma olasılığını verir. Değerlik kuarkları "
    "x ≈ 0.1–0.3 civarında toplanır; gluonlar küçük x'te çok bol. Protonun momentumunun yaklaşık yarısını "
    "gluonlar taşır — bu, 1970'lerde derin esnek olmayan saçılma deneylerinin büyük sürprizi oldu."),
   ("Parton distribution functions",
    "[[pdf|PDFs]] give the probability that a parton carries a fraction x of the proton's momentum. Valence "
    "quarks gather around x ≈ 0.1–0.3; gluons are plentiful at small x. Gluons carry about half of the proton's "
    "momentum — the big surprise of the deep inelastic scattering experiments of the 1970s."))
_s(P, "shat", {"mode": "shat", "sqrt_s": 13600}, ["parton_luminosity"],
   ("13.6 TeV aslında 13.6 TeV değil",
    "Çarpışan iki parton yalnızca x₁ ve x₂ kesirlerini taşır; gerçek çarpışma enerjisi √ŝ = √(x₁x₂)·√s'dir. "
    "Histogram gluon–gluon çarpışmalarının √ŝ dağılımı: çoğu yalnızca birkaç ila birkaç on GeV. Higgs'i (125 GeV) yapacak enerjiye "
    "ulaşanlar azınlıktadır; 1 TeV üstü çok nadirdir."),
   ("13.6 TeV is not really 13.6 TeV",
    "Two colliding partons carry only fractions x₁ and x₂; the real collision energy is √ŝ = √(x₁x₂)·√s. The "
    "histogram shows √ŝ of gluon–gluon collisions: most are at only a few to a few tens of GeV. Those that reach the energy to "
    "make a Higgs (125 GeV) are a minority; above 1 TeV is very rare."))
_s(P, "lumi", {"mode": "lumi", "sqrt_s": 100000}, ["parton_luminosity", "fcc"],
   ("Daha büyük √s neden önemli?",
    "[[parton_luminosity|Parton ışınlığı]], belli bir kütlede ne kadar parton çarpışması olduğunu söyler. Grafik "
    "100 TeV'i 13.6 TeV ile karşılaştırıyor: Higgs ~15 kat, 1 TeV'lik bir parçacık ~40 kat daha sık "
    "üretilir. FCC-hh'nin amacı bu: ağır, bilinmeyen parçacıkların kapısını açmak."),
   ("Why a bigger √s matters",
    "The [[parton_luminosity|parton luminosity]] says how many parton collisions happen at a given mass. The "
    "chart compares 100 TeV with 13.6 TeV: a Higgs is made ~15 times, a 1 TeV particle ~40 times more "
    "often. That is the point of the FCC-hh: opening the door to heavy, unknown particles."))
_s(P, "alphas", {"mode": "alphas"}, ["alpha_s_running", "confinement"],
   ("Koşan bağlaşım ve asimptotik özgürlük",
    "Güçlü kuvvetin gücü [[alpha_s_running|enerjiyle değişir]]: yüksek enerjide (kısa mesafede) zayıflar — "
    "asimptotik özgürlük (Gross, Wilczek, Politzer, Nobel 2004) — düşük enerjide ~1 GeV civarında büyür ve "
    "kuarkları hapseder. Bu yüzden LHC'deki sert çarpışmalar hesaplanabilir, ama proton hâlâ zor bir problemdir."),
   ("The running coupling and asymptotic freedom",
    "The strength of the strong force [[alpha_s_running|changes with energy]]: at high energy (short distance) "
    "it weakens — asymptotic freedom (Gross, Wilczek, Politzer, Nobel 2004) — and near ~1 GeV it grows and "
    "confines quarks. That is why hard collisions at the LHC can be calculated, while the proton itself remains "
    "a hard problem."))

# ============================================================ 10 Matter and antimatter
P = "cp"
_s(P, "puzzle", {"mode": "universe"}, ["antimatter", "sakharov"],
   ("Karşıt madde nereye gitti?",
    "Büyük Patlama madde ve karşıt maddeyi eşit üretmeliydi; karşılaşınca yok olurlardı. Bugün ise evren "
    "maddeden ibaret: her milyar kuark–karşıt kuark çiftine bir fazla kuark düştüğü anlaşılıyor. Saharov 1967'de "
    "bunun için [[sakharov|üç koşul]] saydı; biri CP simetrisinin ihlali."),
   ("Where did the antimatter go?",
    "The Big Bang should have made matter and antimatter equally; meeting, they would annihilate. Today the "
    "universe is made of matter: it seems there was one extra quark for every billion quark–antiquark pairs. In "
    "1967 Sakharov listed [[sakharov|three conditions]] for this; one is the violation of CP symmetry."))
_s(P, "cp", {"mode": "asym"}, ["cp_violation", "ckm"],
   ("CP ihlali",
    "C (yük eşleniği) parçacığı karşıt parçacığa, P (parite) dünyayı aynadaki görüntüsüne çevirir. Zayıf kuvvet "
    "CP'yi biraz ihlal eder: 1964'te nötr kaonlarda (Cronin, Fitch), 2001'de B mezonlarında (BaBar, Belle) "
    "görüldü. B⁰ ve B̄⁰'ın J/ψ K⁰ₛ'ye bozunma hızları zamanla farklılaşır; genlik sin 2β = 0.709."),
   ("CP violation",
    "C (charge conjugation) turns a particle into its antiparticle, P (parity) turns the world into its mirror "
    "image. The weak force violates CP slightly: seen in neutral kaons in 1964 (Cronin, Fitch) and in B mesons in "
    "2001 (BaBar, Belle). The decay rates of B⁰ and B̄⁰ to J/ψ K⁰ₛ differ over time; the amplitude is "
    "sin 2β = 0.709."))
_s(P, "mixing", {"mode": "mixing", "meson": "B0"}, ["b_mixing"],
   ("Madde ↔ karşıt madde salınımı",
    "Nötr B mezonu bozunmadan önce kendi karşıt parçacığına dönüşüp geri gelebilir: [[b_mixing|B karışımı]]. B⁰ "
    "için periyot ~12 ps, ömrü 1.5 ps: bozunmadan önce bir salınımın ancak bir kısmını tamamlar. Mavi çizgi "
    "'hâlâ B', pembe çizgi 'artık B̄' olasılığı."),
   ("Matter ↔ antimatter oscillation",
    "A neutral B meson can turn into its own antiparticle and back before it decays: [[b_mixing|B mixing]]. For "
    "the B⁰ the period is ~12 ps and the lifetime 1.5 ps: it completes only part of an oscillation before "
    "decaying. The blue line is the probability of 'still B', the pink one 'now B̄'."))
_s(P, "bs", {"mode": "mixing", "meson": "Bs"}, ["b_mixing", "lhcb"],
   ("B⁰ₛ: saniyede 3 trilyon kez",
    "Acayip kuarklı B⁰ₛ çok daha hızlı salınır: Δmₛ = 17.77 ps⁻¹, yani saniyede yaklaşık 3 trilyon kez. Bu "
    "salınımı çözmek için bozunma noktasını 50 μm'den iyi ölçmek gerekir; CDF ilk kez 2006'da gördü, LHCb 2013'te en hassas biçimde ölçtü."),
   ("B⁰ₛ: three trillion times a second",
    "The B⁰ₛ, with a strange quark, oscillates much faster: Δmₛ = 17.77 ps⁻¹, about three trillion times a "
    "second. Resolving it needs the decay point measured better than 50 μm; CDF first saw it in 2006, LHCb measured it most precisely in 2013."))
_s(P, "ckm", {"mode": "ckm"}, ["ckm"],
   ("CKM üçgeni ve eksik parça",
    "Kuark çeşnilerinin karışımı [[ckm|CKM matrisi]] ile verilir; tek bir karmaşık faz CP ihlalini doğurur "
    "(Kobayashi, Maskawa, Nobel 2008). Bu üçgenin açıları farklı deneylerle ölçülür ve tutarlıdır. Ama bu CP "
    "ihlali evrendeki madde fazlasını açıklamak için milyarlarca kat küçük — yeni fizik aranıyor."),
   ("The CKM triangle and the missing piece",
    "Quark flavour mixing is described by the [[ckm|CKM matrix]]; a single complex phase produces CP violation "
    "(Kobayashi, Maskawa, Nobel 2008). The angles of this triangle are measured in different experiments and "
    "agree. But this CP violation is billions of times too small to explain the matter in the universe — new "
    "physics is being sought."))

# ============================================================ 11 Neutrino oscillations
P = "neutrino"
_s(P, "solar", {"mode": "solar"}, ["neutrino", "neutrino_oscillation"],
   ("Güneş nötrinosu problemi",
    "1968'den itibaren Homestake deneyi Güneş'ten gelmesi gereken elektron nötrinolarının yalnızca üçte birini "
    "gördü. 2001–2002'de SNO, üç nötrino türünü birlikte sayarak toplamın tam beklendiği kadar olduğunu gösterdi: "
    "nötrinolar kaybolmuyor, yolda tür değiştiriyordu."),
   ("The solar neutrino problem",
    "From 1968 the Homestake experiment saw only a third of the electron neutrinos expected from the Sun. In 2001–2002 "
    "SNO, counting all three neutrino kinds together, showed the total was exactly as expected: neutrinos were "
    "not disappearing, they were changing kind on the way."))
_s(P, "osc", {"mode": "osc", "energy": 1.0}, ["neutrino_oscillation", "pmns"],
   ("Salınım: yol ve enerji",
    "Nötrinolar üç kütle durumunun karışımıdır ([[pmns|PMNS matrisi]]); kütleler farklı olduğundan yolda "
    "aralarındaki faz kayar ve tür değişir. Olasılık L/E'ye bağlıdır. Enerjiyi değiştirin; T2K (295 km), NOvA "
    "(810 km), DUNE (1300 km) gibi deneylerin uzunluklarının neden öyle seçildiğini görün. Bir deneyin adına "
    "tıklayınca o deneyin koşulları kurulur."),
   ("Oscillation: distance and energy",
    "Neutrinos are mixtures of three mass states (the [[pmns|PMNS matrix]]); because the masses differ, the "
    "phase between them slips along the way and the kind changes. The probability depends on L/E. Change the "
    "energy and see why experiments such as T2K (295 km), NOvA (810 km) and DUNE (1300 km) chose their "
    "baselines. Clicking an experiment's name sets up its conditions."))
_s(P, "reactor", {"mode": "osc", "energy": 0.004, "source": "e", "anti": True}, ["neutrino_oscillation"],
   ("Reaktör nötrinoları",
    "Nükleer reaktörler bol miktarda düşük enerjili (~4 MeV) elektron karşıt nötrinosu yayar. KamLAND (180 km) "
    "yavaş 'güneş' salınımını, JUNO (52.5 km) ise iki salınımın üst üste binmesinden kütle sıralamasını ölçmeyi "
    "hedefler. Kaynak νₑ, karşıt nötrino düğmesi açık."),
   ("Reactor neutrinos",
    "Nuclear reactors emit huge numbers of low-energy (~4 MeV) electron antineutrinos. KamLAND (180 km) measured "
    "the slow 'solar' oscillation, while JUNO (52.5 km) aims to measure the mass ordering from how the two "
    "oscillations overlap: the source is set to νₑ and antineutrino is on."))
_s(P, "order", {"mode": "order"}, ["mass_ordering", "pmns"],
   ("Kütle sıralaması",
    "Salınımlar kütle farklarını ölçer, kütlelerin kendisini değil. ν₃ en ağır mı (normal sıra) yoksa en hafif mi "
    "(ters sıra)? Çubuklar her kütle durumunun hangi oranda νₑ, ν_μ, ν_τ olduğunu gösteriyor. Cevap; JUNO, DUNE "
    "ve atmosferik nötrino deneylerinden bekleniyor."),
   ("Mass ordering",
    "Oscillations measure mass differences, not the masses themselves. Is ν₃ the heaviest (normal ordering) or "
    "the lightest (inverted)? The bars show what fraction of each mass state is νₑ, ν_μ and ν_τ. The answer is "
    "expected from JUNO, DUNE and atmospheric neutrino experiments."))
_s(P, "nobel", {"mode": "osc", "energy": 5.0}, ["neutrino", "dune"],
   ("Nobel 2015 ve CERN'in rolü",
    "Super-Kamiokande (atmosferik nötrinolar, 1998) ve SNO (2001–2002) salınımı kanıtladı; Kajita ve McDonald 2015 "
    "Nobel ödülünü aldı. Nötrinoların kütleli olması Standart Model'in ötesine işaret ediyor. CERN Nötrino "
    "Platformu, ABD'deki [[dune|DUNE]] deneyinin dedektör prototiplerini kurup test etti."),
   ("Nobel 2015 and CERN's part",
    "Super-Kamiokande (atmospheric neutrinos, 1998) and SNO (2001–2002) proved oscillation; Kajita and McDonald won "
    "the 2015 Nobel Prize. Neutrinos having mass points beyond the Standard Model. The CERN Neutrino Platform "
    "built and tested detector prototypes for the [[dune|DUNE]] experiment in the US."))

# ============================================================ 12 HL-LHC and FCC
P = "future"
_s(P, "hllhc", {"mode": "compare"}, ["hl_lhc", "crab_cavity"],
   ("HL-LHC: aynı tünel, on kat veri",
    "[[hl_lhc|HL-LHC]] aynı halkada ışınlığı artırarak, şimdiye kadarki tüm veriden kat kat fazla (~3000 fb⁻¹) "
    "toplayacak. Paket başına daha çok proton, çarpışma noktasında daha sıkı odak ve [[crab_cavity|yengeç "
    "boşlukları]] gerekiyor. Bedeli: paket geçişi başına 140–200 çarpışma — dedektörler de yenileniyor."),
   ("HL-LHC: same tunnel, ten times the data",
    "The [[hl_lhc|HL-LHC]] will raise the luminosity in the same ring to collect many times all the data so far "
    "(~3000 fb⁻¹). It needs more protons per bunch, a tighter focus at the collision points and "
    "[[crab_cavity|crab cavities]]. The price: 140–200 collisions per crossing — the detectors are being "
    "upgraded too."))
_s(P, "magnets", {"mode": "magnets"}, ["nb3sn", "dipole"],
   ("Daha güçlü mıknatıslar",
    "Enerjiyi artırmanın iki yolu var: daha güçlü mıknatıs ya da daha büyük halka. NbTi ~8–9 T'da sınırına "
    "dayanır; HL-LHC'nin odaklama mıknatısları ve FCC-hh için [[nb3sn|Nb₃Sn]] (~11–14 T) kullanılır, yüksek "
    "sıcaklık süperiletkenleri (~20 T) araştırılıyor. Grafik, iki halka için gereken alanı gösteriyor."),
   ("Stronger magnets",
    "There are two ways to more energy: stronger magnets or a bigger ring. NbTi reaches its limit around 8–9 T; "
    "the HL-LHC focusing magnets and the FCC-hh use [[nb3sn|Nb₃Sn]] (~11–14 T), and high-temperature "
    "superconductors (~20 T) are being studied. The chart shows the field each ring needs."))
_s(P, "rings", {"mode": "rings"}, ["fcc"],
   ("FCC: 90.7 km'lik halka",
    "[[fcc|FCC]], Cenevre çevresinde ~90.7 km'lik bir tünel öneriyor. CERN Konseyi 22 Mayıs 2026'da Avrupa "
    "Stratejisi'ni güncelledi ve FCC-ee'yi CERN'in bir sonraki büyük çarpıştırıcısı için tercih edilen seçenek "
    "olarak belirledi; nihai kararın 2028'de verilmesi hedefleniyor."),
   ("FCC: a 90.7 km ring",
    "The [[fcc|FCC]] proposes a ~90.7 km tunnel around Geneva. On 22 May 2026 the CERN Council updated the "
    "European Strategy and named the FCC-ee as the preferred choice for CERN's next flagship collider; a final "
    "decision is targeted for 2028."))
_s(P, "fccee", {"mode": "fccee"}, ["fcc_ee", "synchrotron_radiation"],
   ("FCC-ee: Higgs fabrikası",
    "[[fcc_ee|FCC-ee]] elektron–pozitron çarpıştırır: Z kutbu (91 GeV), WW eşiği (160), ZH (240) ve top çifti "
    "(365 GeV) aşamaları. Arka planı temiz olduğu için Higgs bağlaşımlarını LHC'den çok daha hassas ölçer. Sınır "
    "senkrotron ışınımı: 182.5 GeV'lik demet her turda ~9 GeV kaybeder — kaydırıcıyla deneyin."),
   ("FCC-ee: a Higgs factory",
    "The [[fcc_ee|FCC-ee]] collides electrons and positrons: stages at the Z pole (91 GeV), the WW threshold "
    "(160), ZH (240) and top pairs (365 GeV). With its clean background it measures Higgs couplings far more "
    "precisely than the LHC. The limit is synchrotron radiation: a 182.5 GeV beam loses ~9 GeV per turn — try "
    "the slider."))
_s(P, "fcchh", {"mode": "compare"}, ["fcc", "parton_luminosity"],
   ("FCC-hh: ~85 TeV",
    "Aynı tünelde, sonraki aşamada ~14 T'lık mıknatıslarla ~85 TeV'lik bir proton çarpıştırıcısı (FCC-hh) "
    "düşünülüyor. Yılda yüz milyonlarca Higgs ve Higgs'in kendisiyle etkileşiminin hassas ölçümü hedefleniyor. "
    "Karşılaştırma grafiği dört makineyi enerji, ışınlık, Higgs sayısı, pile-up ve mıknatıs alanıyla yan yana koyuyor."),
   ("FCC-hh: ~85 TeV",
    "In the same tunnel, a later stage could host a ~85 TeV proton collider (FCC-hh) with ~14 T magnets. It aims "
    "at hundreds of millions of Higgs bosons a year and a precise measurement of the Higgs self-interaction. The "
    "comparison chart puts the four machines side by side in energy, luminosity, Higgs count, pile-up and "
    "magnetic field."))

# keep the new detector step after "reco" and the Higgs step before "after", ions/facilities after "others"
def _move(page, sid, after):
    st = L[page]
    item = next(s for s in st if s["id"] == sid)
    st.remove(item)
    i = next(k for k, s in enumerate(st) if s["id"] == after)
    st.insert(i + 1, item)


_move("complex", "ions", "others")
_move("complex", "facilities", "ions")
_move("higgs", "channels", "golden")
