"""Glossary: every clickable idea in the app, in Turkish and English.

Each entry: language -> (title, explanation, plain-language explanation); "see" lists related
concepts. Bodies may link other concepts with [[key|label]].
"""

C = {}


def _c(key, tr, en, see=()):
    C[key] = {"tr": tr, "en": en, "see": list(see)}


# ---------------------------------------------------------------- the Standard Model
_c("standard_model",
   ("Standart Model",
    "Bilinen tüm maddeyi ve dört temel kuvvetten üçünü (elektromanyetik, zayıf, güçlü) açıklayan kuram. "
    "17 temel parçacık içerir: 6 [[quark|kuark]], 6 [[lepton|lepton]], 4 [[gauge_boson|ayar bozonu]] ve "
    "[[higgs_boson|Higgs bozonu]]. 1970'lerde tamamlandı ve o günden beri yapılan neredeyse her deneyi "
    "olağanüstü bir hassasiyetle tahmin etti. Kütleçekimini, [[dark_matter|karanlık maddeyi]] ve nötrino "
    "kütlelerini ise açıklamıyor.",
    "Evrendeki her şeyin hangi küçük parçalardan yapıldığını ve bu parçaların birbirini nasıl itip "
    "çektiğini anlatan 'tarif kitabı'."),
   ("Standard Model",
    "The theory that describes all known matter and three of the four fundamental forces "
    "(electromagnetic, weak, strong). It contains 17 elementary particles: 6 [[quark|quarks]], "
    "6 [[lepton|leptons]], 4 [[gauge_boson|gauge bosons]] and the [[higgs_boson|Higgs boson]]. Completed in "
    "the 1970s, it has predicted almost every experiment since with extraordinary precision. It does not "
    "explain gravity, [[dark_matter|dark matter]] or neutrino masses.",
    "The 'recipe book' of the universe: which tiny pieces everything is made of and how they push and "
    "pull on each other."),
   see=["quark", "lepton", "gauge_boson", "higgs_boson"])
_c("quark",
   ("Kuark",
    "Proton ve nötronu oluşturan temel parçacıklar. Altı çeşidi (çeşni) var: yukarı, aşağı, tılsım, "
    "acayip, üst, alt. Elektrik yükleri kesirlidir (+2/3 veya −1/3) ve [[color_charge|renk yükü]] "
    "taşırlar. [[confinement|Hapsolma]] yüzünden hiçbir zaman tek başına görülmezler; hep "
    "[[hadron|hadronların]] içinde bulunurlar.",
    "Proton ve nötronun içindeki daha da küçük parçalar. Asla tek başına dolaşmazlar, hep gruplar halinde "
    "yaşarlar."),
   ("Quark",
    "The elementary particles that make up protons and neutrons. There are six kinds (flavours): up, down, "
    "charm, strange, top, bottom. Their electric charges are fractions (+2/3 or −1/3) and they carry "
    "[[color_charge|colour charge]]. Because of [[confinement|confinement]] they are never seen alone, only "
    "inside [[hadron|hadrons]].",
    "Even smaller pieces inside protons and neutrons. They never travel alone; they always live in groups."),
   see=["color_charge", "confinement", "hadron", "generation"])
_c("lepton",
   ("Lepton",
    "Güçlü kuvveti hissetmeyen temel madde parçacıkları: elektron, müon, tau ve üç [[neutrino|nötrino]]. "
    "Elektron atomların dış kabuğunu oluşturur; müon ve tau onun ağır ve kararsız kopyalarıdır.",
    "Elektron ve akrabaları. Atom çekirdeğini bir arada tutan güçlü kuvveti hiç hissetmezler."),
   ("Lepton",
    "Elementary matter particles that do not feel the strong force: the electron, muon, tau and three "
    "[[neutrino|neutrinos]]. The electron forms the outside of atoms; the muon and tau are its heavier, "
    "unstable copies.",
    "The electron and its relatives. They never feel the strong force that holds atomic nuclei together."),
   see=["neutrino", "generation"])
_c("neutrino",
   ("Nötrino",
    "Yüksüz, neredeyse kütlesiz ve maddeyle çok zayıf etkileşen lepton. Her saniye vücudunuzdan Güneş'ten "
    "gelen yaklaşık 60 milyar nötrino/cm² geçer. Dedektörde iz bırakmaz; varlığı [[met|kayıp enine "
    "momentumdan]] anlaşılır. Kütleleri sıfır değil (nötrino salınımları, Nobel 2015) — Standart Model'in "
    "açıklamadığı bir gerçek.",
    "Hayalet gibi bir parçacık: Dünya'nın içinden bile neredeyse hiç çarpmadan geçip gider."),
   ("Neutrino",
    "A neutral, almost massless lepton that barely interacts with matter. Every second about 60 billion "
    "solar neutrinos per cm² pass through your body. It leaves no trace in a detector; it is inferred from "
    "[[met|missing transverse momentum]]. Neutrinos do have mass (neutrino oscillations, Nobel 2015) — "
    "something the Standard Model does not explain.",
    "A ghost particle: it can fly through the whole Earth almost without touching anything."),
   see=["lepton", "met"])
_c("gauge_boson",
   ("Ayar bozonu (kuvvet taşıyıcı)",
    "Kuvvetleri ileten spin-1 parçacıklar: [[photon|foton]] elektromanyetizmayı, [[gluon|gluon]] güçlü "
    "kuvveti, [[w_boson|W]] ve [[z_boson|Z]] zayıf kuvveti taşır. İki parçacık bu bozonları 'alıp vererek' "
    "etkileşir — [[feynman_diagram|Feynman diyagramlarındaki]] dalgalı ve kıvrık çizgiler bunlardır.",
    "Parçacıklar arasında gidip gelen 'haberciler'. İtme ve çekme kuvvetleri bu habercilerle taşınır."),
   ("Gauge boson (force carrier)",
    "Spin-1 particles that carry forces: the [[photon|photon]] carries electromagnetism, the "
    "[[gluon|gluon]] the strong force, [[w_boson|W]] and [[z_boson|Z]] the weak force. Two particles "
    "interact by exchanging them — they are the wavy and curly lines in [[feynman_diagram|Feynman diagrams]].",
    "Messengers that fly between particles. Pushes and pulls are carried by these messengers."),
   see=["photon", "gluon", "w_boson", "z_boson"])
_c("photon",
   ("Foton",
    "Işığın ve tüm elektromanyetik dalgaların parçacığı. Kütlesiz, yüksüz; ışık hızında gider. Yüklü "
    "parçacıklar arasındaki elektrik ve manyetik kuvveti taşır. Dedektörde [[ecal|elektromanyetik "
    "kalorimetrede]] tüm enerjisini bırakır, ama izleyicide iz bırakmaz.",
    "Işığın en küçük parçası. Telefon sinyali, röntgen ve güneş ışığı hep fotondur."),
   ("Photon",
    "The particle of light and of all electromagnetic waves. Massless and neutral; it travels at the speed "
    "of light. It carries the electric and magnetic force between charged particles. In a detector it "
    "leaves all its energy in the [[ecal|electromagnetic calorimeter]] but no track in the tracker.",
    "The smallest piece of light. Phone signals, X-rays and sunlight are all photons."),
   see=["gauge_boson", "ecal"])
_c("gluon",
   ("Gluon",
    "Güçlü kuvvetin taşıyıcısı; kuarkları birbirine 'yapıştırır' (glue). Fotondan farkı, kendisinin de "
    "[[color_charge|renk yükü]] taşımasıdır: gluonlar birbiriyle de etkileşir. Bu yüzden kuarklar "
    "uzaklaştıkça kuvvet azalmaz, artar — [[confinement|hapsolma]]. Protonun kütlesinin çoğu gluon "
    "alanının enerjisinden gelir.",
    "Kuarkları bir arada tutan süper güçlü yapıştırıcı."),
   ("Gluon",
    "The carrier of the strong force; it 'glues' quarks together. Unlike the photon it carries "
    "[[color_charge|colour charge]] itself, so gluons interact with each other. That is why the force does "
    "not weaken as quarks separate but grows — [[confinement|confinement]]. Most of the proton's mass is "
    "the energy of its gluon field.",
    "The super-strong glue that holds quarks together."),
   see=["color_charge", "confinement", "proton"])
_c("w_boson",
   ("W bozonu",
    "Zayıf kuvvetin yüklü taşıyıcısı (W⁺ ve W⁻), 80.37 GeV kütleli. Bir kuarkın ya da leptonun çeşnisini "
    "değiştirebilen tek parçacık: [[beta_decay|beta bozunmasında]] bir aşağı kuark W⁻ yayarak yukarı kuarka "
    "dönüşür. Ağır olduğu için zayıf kuvvetin menzili çok kısadır. 1983'te CERN'deki SPS çarpıştırıcısında "
    "UA1 ve UA2 deneyleri buldu.",
    "Bir parçacığı başka bir parçacığa dönüştürebilen ağır bir haberci. Güneş'in yanabilmesi buna bağlı."),
   ("W boson",
    "The charged carrier of the weak force (W⁺ and W⁻), mass 80.37 GeV. It is the only particle that can "
    "change the flavour of a quark or lepton: in [[beta_decay|beta decay]] a down quark emits a W⁻ and "
    "becomes an up quark. Being heavy, it gives the weak force a very short range. Discovered at CERN's SPS "
    "collider by UA1 and UA2 in 1983.",
    "A heavy messenger that can turn one particle into another. The Sun can only shine because of it."),
   see=["z_boson", "beta_decay", "sps"])
_c("z_boson",
   ("Z bozonu",
    "Zayıf kuvvetin yüksüz taşıyıcısı, 91.19 GeV. CERN'in LEP çarpıştırıcısı (1989–2000) milyonlarca Z "
    "üretip kütlesini ve bozunmalarını ölçtü; bu ölçümler yalnızca üç hafif nötrino ailesi olduğunu "
    "gösterdi. LHC'de iki leptona bozunan Z'ler dedektörü kalibre etmek için 'standart mum' olarak kullanılır.",
    "Zayıf kuvvetin yüksüz habercisi. Fizikçiler dedektörlerini ayarlamak için ona güvenir."),
   ("Z boson",
    "The neutral carrier of the weak force, 91.19 GeV. CERN's LEP collider (1989–2000) made millions of Zs "
    "and measured its mass and decays; those measurements showed there are only three light neutrino "
    "families. At the LHC, Zs decaying to two leptons are a 'standard candle' for calibrating detectors.",
    "The neutral messenger of the weak force. Physicists trust it to calibrate their detectors."),
   see=["w_boson", "invariant_mass"])
_c("higgs_boson",
   ("Higgs bozonu",
    "[[higgs_field|Higgs alanının]] titreşimi; spin-0 olan tek temel parçacık. 4 Temmuz 2012'de CERN'de "
    "ATLAS ve CMS keşfini duyurdu; kütlesi 125.20 GeV. Ömrü yaklaşık 1.6 × 10⁻²² s: dedektöre ulaşmadan "
    "bozunur, ancak bozunma ürünlerinin [[invariant_mass|değişmez kütlesinde]] bir tümsek olarak görülür.",
    "Her yere yayılmış görünmez bir 'alanın' dalgalanması. Bu alan sayesinde parçacıklar kütle kazanır."),
   ("Higgs boson",
    "A ripple of the [[higgs_field|Higgs field]]; the only elementary particle with spin 0. ATLAS and CMS "
    "announced its discovery at CERN on 4 July 2012; its mass is 125.20 GeV. It lives about "
    "1.6 × 10⁻²² s: it decays before reaching the detector and is seen as a bump in the "
    "[[invariant_mass|invariant mass]] of its decay products.",
    "A ripple in an invisible field that fills everything. Thanks to this field, particles get their mass."),
   see=["higgs_field", "significance", "invariant_mass"])
_c("higgs_field",
   ("Higgs alanı",
    "Tüm evreni dolduran ve boşlukta bile sıfır olmayan bir değeri olan alan (Brout–Englert–Higgs "
    "mekanizması, 1964). W ve Z bozonları bu alanla etkileşerek kütle kazanır, foton kazanmaz. Kuarklar ve "
    "leptonlar da alanla 'Yukawa' etkileşimi kurar: alanla ne kadar güçlü etkileşirlerse o kadar ağırdırlar.",
    "Kalabalık bir odada yürümeye benzer: herkes sizi durdurup selam verirse yavaşlarsınız (ağırsınız); "
    "kimse tanımıyorsa hızla geçersiniz (hafifsiniz)."),
   ("Higgs field",
    "A field that fills the whole universe and has a non-zero value even in empty space (the "
    "Brout–Englert–Higgs mechanism, 1964). The W and Z get their mass by interacting with it, the photon "
    "does not. Quarks and leptons couple to it through 'Yukawa' interactions: the stronger the coupling, "
    "the heavier the particle.",
    "Like walking through a crowded room: if everyone stops you to say hello you move slowly (heavy); "
    "if nobody knows you, you slip through (light)."),
   see=["higgs_boson", "mass_energy"])
_c("generation",
   ("Nesil (aile)",
    "Madde parçacıkları üç kopya halinde gelir. Her nesil öncekinin aynı yüklere sahip ama daha ağır "
    "versiyonudur: (u, d, e, νₑ), (c, s, μ, ν_μ), (t, b, τ, ν_τ). Günlük maddenin tamamı birinci nesilden "
    "yapılmıştır; ağır nesiller hızla bozunur. Neden tam üç nesil olduğu bilinmiyor.",
    "Aynı oyuncakların küçük, orta ve büyük boyları gibi. Etrafımızdaki her şey en küçük boydan yapılmış."),
   ("Generation (family)",
    "Matter particles come in three copies. Each generation is a heavier version of the one before, with "
    "the same charges: (u, d, e, νₑ), (c, s, μ, ν_μ), (t, b, τ, ν_τ). Everyday matter is made of the first "
    "generation only; the heavier ones decay quickly. Nobody knows why there are exactly three.",
    "Like small, medium and large sizes of the same toys. Everything around us is made of the small size."),
   see=["quark", "lepton"])
_c("antimatter",
   ("Karşıt madde",
    "Her madde parçacığının aynı kütleli, zıt yüklü bir karşıt parçacığı vardır (elektron ↔ pozitron). "
    "Karşılaştıklarında yok olup enerjiye dönüşürler. Pozitron 1932'de Anderson tarafından bulundu. Büyük "
    "Patlama'da eşit miktarda üretilmeleri gerekirken bugün evrende neredeyse yalnızca madde var — bu "
    "asimetri hâlâ çözülemedi. CERN'in [[antimatter_factory|Karşıt Madde Fabrikası]] antihidrojen atomları "
    "üretiyor.",
    "Her parçacığın bir 'ayna ikizi' var. İkisi karşılaşırsa ikisi de ışığa dönüşüp yok olur."),
   ("Antimatter",
    "Every matter particle has an antiparticle with the same mass and opposite charge (electron ↔ "
    "positron). When they meet they annihilate into energy. The positron was found by Anderson in 1932. "
    "The Big Bang should have made equal amounts, yet today the universe is almost only matter — this "
    "asymmetry is still unexplained. CERN's [[antimatter_factory|Antimatter Factory]] makes antihydrogen "
    "atoms.",
    "Every particle has a 'mirror twin'. If the two meet, both turn into light and disappear."),
   see=["antimatter_factory", "mass_energy"])
_c("color_charge",
   ("Renk yükü",
    "Güçlü kuvvetin 'yükü'. Elektrik yükünün tek türü (+/−) varken renk yükünün üç türü vardır: kırmızı, "
    "yeşil, mavi (ve karşıtları). Gerçek renkle ilgisi yok; sadece bir isim. Doğada yalnızca 'beyaz' "
    "(renksiz) birleşimler bulunur: üç farklı renk (baryon) veya renk + karşıt renk (mezon).",
    "Kuarkların taşıdığı üç çeşit 'etiket'. Sadece etiketler birbirini dengeleyip 'beyaz' olduğunda kuarklar "
    "bir araya gelebiliyor."),
   ("Colour charge",
    "The 'charge' of the strong force. Electric charge has one kind (+/−); colour charge has three: red, "
    "green, blue (and their anticolours). It has nothing to do with real colour; it is just a name. Only "
    "'white' (colourless) combinations exist in nature: three different colours (baryon) or a colour and "
    "its anticolour (meson).",
    "Three kinds of 'labels' that quarks carry. Quarks can only team up when their labels balance to "
    "'white'."),
   see=["confinement", "baryon", "meson", "gluon"])
_c("confinement",
   ("Hapsolma (renk hapsi)",
    "Kuarkları ayırmaya çalıştıkça aralarındaki gluon alanı bir lastik bant gibi gerilir ve enerji artar. "
    "Enerji yeterince büyüyünce bant kopar ama kopan uçlarda yeni kuark–karşıt kuark çiftleri oluşur. Bu "
    "yüzden çarpışmalarda serbest kuark değil, aynı yöne giden hadron demetleri ([[jet|jetler]]) görülür.",
    "Kuarklar bir lastikle bağlı gibi: çekersen lastik kopar ama koptuğu yerde yeni kuarklar oluşur. Asla "
    "tek bir kuarkı yakalayamazsın."),
   ("Confinement",
    "As you try to pull quarks apart, the gluon field between them stretches like a rubber band and the "
    "energy grows. When it is large enough the band snaps, but new quark–antiquark pairs appear at the "
    "broken ends. That is why collisions show not free quarks but sprays of hadrons flying the same way "
    "([[jet|jets]]).",
    "Quarks are tied with a rubber band: pull and it snaps, but new quarks appear where it broke. You can "
    "never catch a single quark."),
   see=["jet", "gluon", "color_charge"])
_c("hadron",
   ("Hadron",
    "Kuarklardan oluşan ve güçlü kuvveti hisseden parçacıklar. İki ana türü vardır: [[baryon|baryonlar]] "
    "(üç kuark, ör. proton) ve [[meson|mezonlar]] (kuark + karşıt kuark, ör. pion). LHC'nin adındaki "
    "'Hadron' buradan gelir: proton çarpıştırır. LHCb 2015'ten beri dört ve beş kuarklı egzotik hadronlar "
    "da keşfetti.",
    "Kuarklardan yapılmış her şey. Proton da bir hadron; LHC'nin adı buradan geliyor."),
   ("Hadron",
    "Particles made of quarks that feel the strong force. Two main kinds: [[baryon|baryons]] (three quarks, "
    "e.g. the proton) and [[meson|mesons]] (quark + antiquark, e.g. the pion). This is the 'Hadron' in the "
    "LHC's name: it collides protons. Since 2015 LHCb has also discovered exotic four- and five-quark "
    "hadrons.",
    "Anything made of quarks. The proton is a hadron — that is where the LHC's name comes from."),
   see=["baryon", "meson", "quark"])
_c("baryon",
   ("Baryon",
    "Üç kuarktan oluşan hadron; üç kuarkın renkleri kırmızı+yeşil+mavi olup beyazı verir. Proton (uud) ve "
    "nötron (udd) en bilinenleridir. Baryon sayısı (kuark başına +1/3) korunur — bu yüzden proton "
    "bozunamaz; ömrü 10³⁴ yıldan uzun.",
    "Üç kuarklık takım. Proton ve nötron bu takımın en ünlü üyeleri."),
   ("Baryon",
    "A hadron made of three quarks whose colours red+green+blue add up to white. The proton (uud) and "
    "neutron (udd) are the best known. Baryon number (+1/3 per quark) is conserved — which is why the "
    "proton cannot decay; its lifetime is longer than 10³⁴ years.",
    "A three-quark team. The proton and neutron are its most famous members."),
   see=["hadron", "proton", "neutron", "conservation"])
_c("meson",
   ("Mezon",
    "Bir kuark ve bir karşıt kuarktan oluşan hadron (ör. π⁺ = u d̄). Hepsi kararsızdır. Yukawa 1935'te "
    "çekirdeği bir arada tutan kuvvetin taşıyıcısı olarak bir mezon öngördü; pion 1947'de kozmik ışınlarda "
    "bulundu.",
    "Bir kuark ile onun ayna ikizinden oluşan kısa ömürlü çift."),
   ("Meson",
    "A hadron made of a quark and an antiquark (e.g. π⁺ = u d̄). All are unstable. Yukawa predicted a "
    "meson in 1935 as the carrier of the force holding nuclei together; the pion was found in cosmic rays "
    "in 1947.",
    "A short-lived pair: one quark and one mirror-twin antiquark."),
   see=["hadron", "quark"])
_c("proton",
   ("Proton",
    "uud kuarklarından oluşan, +1 yüklü, 938.27 MeV kütleli kararlı baryon. Üç kuarkın kendi kütleleri "
    "toplamı ~9 MeV; kalan %99 kuarkların hareketi ve gluon alanının enerjisidir (E = mc²). LHC "
    "protonları hidrojen gazından alır ve 6.8 TeV'e, yani durgun enerjisinin ~7250 katına hızlandırır.",
    "Atom çekirdeğinin pozitif yüklü parçası. Kütlesinin neredeyse tamamı içindeki hareketin enerjisinden "
    "geliyor."),
   ("Proton",
    "A stable baryon made of uud, charge +1, mass 938.27 MeV. The three quark masses add up to only "
    "~9 MeV; the other 99% is the energy of quark motion and of the gluon field (E = mc²). The LHC takes "
    "protons from hydrogen gas and accelerates them to 6.8 TeV, about 7250 times their rest energy.",
    "The positive piece of an atomic nucleus. Almost all of its mass comes from the energy of what moves "
    "inside it."),
   see=["baryon", "mass_energy", "lhc"])
_c("neutron",
   ("Nötron",
    "udd kuarklarından oluşan yüksüz baryon, protondan %0.14 ağır. Çekirdek içinde kararlıdır ama serbest "
    "nötron ~14.6 dakikada (ortalama ömür 878 s) [[beta_decay|beta bozunması]] ile protona dönüşür. 1932'de "
    "Chadwick buldu.",
    "Çekirdekteki yüksüz parça. Tek başına kalırsa yaklaşık 15 dakikada protona dönüşür."),
   ("Neutron",
    "A neutral baryon made of udd, 0.14% heavier than the proton. It is stable inside nuclei but a free "
    "neutron turns into a proton by [[beta_decay|beta decay]] in about 14.6 minutes (mean life 878 s). "
    "Discovered by Chadwick in 1932.",
    "The neutral piece of a nucleus. Left on its own, it turns into a proton in about 15 minutes."),
   see=["beta_decay", "baryon"])
_c("strangeness",
   ("Acayiplik",
    "1947'de kozmik ışınlarda bulunan bazı parçacıklar (kaonlar, Λ) güçlü kuvvetle bol üretiliyor ama "
    "beklenenden trilyon kat yavaş bozunuyordu: 'acayip' parçacıklar. Açıklama: içlerinde acayip (s) kuark "
    "var; güçlü kuvvet çeşniyi değiştiremez, s kuark ancak zayıf kuvvetle bozunabilir.",
    "Bazı parçacıklar beklenenden çok uzun yaşadığı için 'acayip' dendi. Sırrı içlerindeki s kuark."),
   ("Strangeness",
    "Some particles found in cosmic rays in 1947 (kaons, Λ) were produced copiously by the strong force but "
    "decayed a trillion times more slowly than expected: 'strange' particles. Explanation: they contain a "
    "strange (s) quark; the strong force cannot change flavour, so the s quark can only decay weakly.",
    "Some particles lived far longer than expected, so they were called 'strange'. Their secret is the "
    "s quark inside."),
   see=["quark", "w_boson"])
_c("eightfold_way",
   ("Sekiz katlı yol",
    "Murray Gell-Mann'ın (ve bağımsız olarak Yuval Ne'eman'ın) 1961'de hadronları yük ve acayipliklerine "
    "göre geometrik desenlere dizdiği sınıflandırma. Desendeki boşluk, 1962'de Ω⁻'nin kütlesi ve "
    "özellikleriyle öngörülmesini sağladı; 1964'te Brookhaven'da bulundu. Bu düzen 1964'te kuark modeline "
    "(Gell-Mann, Zweig) yol açtı.",
    "Hadronları kurallı bir tabloya dizince bir yerin boş kaldığı görüldü — o boşluk yeni bir parçacığı "
    "önceden haber verdi."),
   ("Eightfold Way",
    "The classification in which Murray Gell-Mann (and independently Yuval Ne'eman) arranged hadrons in "
    "geometric patterns by charge and strangeness in 1961. A gap in the pattern let the Ω⁻ be predicted in "
    "1962 with its mass and properties; it was found at Brookhaven in 1964. The pattern led to the quark "
    "model (Gell-Mann, Zweig) in 1964.",
    "When hadrons were laid out in an orderly table, one spot was empty — and that gap announced a new "
    "particle in advance."),
   see=["quark", "hadron"])
_c("spin",
   ("Spin",
    "Parçacığın içsel açısal momentumu, ħ biriminde. Madde parçacıkları (fermiyonlar) spin-1/2'dir ve "
    "Pauli dışarlama ilkesine uyar — atomların kimyası bu yüzden var. Kuvvet taşıyıcılar spin-1, Higgs "
    "spin-0'dır. Δ⁺⁺ ve Ω⁻ gibi bazı baryonlar spin-3/2'dir.",
    "Parçacıkların sanki kendi etrafında dönüyormuş gibi taşıdığı bir özellik. Madde ile kuvvet "
    "taşıyıcıları bu özellikle ayrılır."),
   ("Spin",
    "A particle's intrinsic angular momentum, in units of ħ. Matter particles (fermions) have spin 1/2 and "
    "obey the Pauli exclusion principle — which is why chemistry exists. Force carriers have spin 1, the "
    "Higgs spin 0. Some baryons such as Δ⁺⁺ and Ω⁻ have spin 3/2.",
    "A property particles carry as if they were spinning. It is what separates matter from force "
    "carriers."),
   see=["standard_model"])
_c("ev",
   ("Elektronvolt (eV)",
    "Parçacık fiziğinin enerji birimi: bir elektronun 1 voltluk gerilimde kazandığı enerji, "
    "1.602 × 10⁻¹⁹ J. 1 GeV = 10⁹ eV, 1 TeV = 10¹² eV. E = mc² ile kütleler de eV/c² ile verilir: proton "
    "0.938 GeV, Higgs 125 GeV. 1 TeV kabaca uçan bir sivrisineğin hareket enerjisidir — LHC'de bu enerji "
    "bir sivrisinekten trilyon kat küçük tek bir protonda toplanır.",
    "Çok küçük şeylerin enerjisini ölçmek için kullanılan minik bir birim."),
   ("Electronvolt (eV)",
    "The energy unit of particle physics: the energy an electron gains across 1 volt, 1.602 × 10⁻¹⁹ J. "
    "1 GeV = 10⁹ eV, 1 TeV = 10¹² eV. With E = mc², masses are also given in eV/c²: proton 0.938 GeV, "
    "Higgs 125 GeV. 1 TeV is roughly the kinetic energy of a flying mosquito — the LHC packs that into a "
    "single proton, a trillion times smaller than a mosquito.",
    "A tiny unit for measuring the energy of very small things."),
   see=["mass_energy"])
_c("mass_energy",
   ("E = mc²",
    "Kütle ve enerji aynı şeyin iki yüzüdür. Çarpışmada protonların hareket enerjisi yeni ve ağır "
    "parçacıklara dönüşebilir: iki proton (her biri 0.94 GeV) çarpışınca 125 GeV'lik bir Higgs ya da "
    "173 GeV'lik top kuarklar oluşabilir. Tersine, karşıt maddeyle buluşan madde tamamen enerjiye dönüşür.",
    "Enerji kütleye, kütle enerjiye dönüşebilir. LHC hızdan yeni parçacıklar 'üretir'."),
   ("E = mc²",
    "Mass and energy are two faces of the same thing. In a collision the kinetic energy of the protons can "
    "turn into new, heavy particles: two protons (0.94 GeV each) can produce a 125 GeV Higgs or 173 GeV "
    "top quarks. Conversely, matter meeting antimatter turns entirely into energy.",
    "Energy can become mass and mass energy. The LHC 'makes' new particles out of speed."),
   see=["ev", "invariant_mass"])
_c("lorentz_factor",
   ("Lorentz faktörü γ",
    "γ = E / mc² = 1 / √(1 − v²/c²). Hıza bağlı olarak zamanın yavaşlama ve boyun kısalma oranı. 6.8 TeV'lik "
    "bir protonda γ ≈ 7250: protonun saati bizimkinden 7250 kat yavaş işler. Hız ışık hızına yaklaştıkça "
    "artan enerji neredeyse tamamen γ'ya gider; hız ancak c'ye sonsuz yaklaşır.",
    "Çok hızlı giden bir şeyin saatinin ne kadar yavaşladığını söyleyen sayı."),
   ("Lorentz factor γ",
    "γ = E / mc² = 1 / √(1 − v²/c²). The factor by which time slows down and lengths shrink at a given "
    "speed. For a 6.8 TeV proton γ ≈ 7250: its clock runs 7250 times slower than ours. Near the speed of "
    "light, extra energy goes almost entirely into γ; the speed only creeps closer to c.",
    "The number that tells how much the clock of something very fast slows down."),
   see=["time_dilation", "lhc"])
# ---------------------------------------------------------------- CERN and its machines
_c("cern",
   ("CERN",
    "Avrupa Nükleer Araştırma Örgütü; 29 Eylül 1954'te 12 ülkeyle kuruldu, Cenevre yakınında Fransa–İsviçre "
    "sınırında. Bugün 25 üye devleti var (en yenisi Slovenya, 2025). Türkiye 2015'ten beri ortak üye devlet. "
    "Dünyanın her yerinden 12 000'den fazla bilim insanı CERN'in tesislerini kullanır. Web (WWW) 1989'da "
    "burada Tim Berners-Lee tarafından icat edildi.",
    "Dünyanın en büyük parçacık fiziği laboratuvarı. İnternetteki 'www' de burada doğdu."),
   ("CERN",
    "The European Organization for Nuclear Research; founded by 12 countries on 29 September 1954, on the "
    "French–Swiss border near Geneva. Today it has 25 Member States (the newest, Slovenia, joined in 2025). "
    "Türkiye has been an Associate Member State since 2015. More than 12 000 scientists from all over the "
    "world use CERN's facilities. The World Wide Web was invented here by Tim Berners-Lee in 1989.",
    "The world's largest particle physics laboratory. The 'www' of the internet was born here too."),
   see=["lhc", "www"])
_c("www",
   ("World Wide Web",
    "1989'da CERN'de Tim Berners-Lee, dünyaya dağılmış fizikçilerin belgelerini paylaşması için 'bilgi "
    "yönetimi' önerisini yazdı; 1990'da ilk web sunucusu ve tarayıcısı çalıştı. CERN 1993'te web'i herkesin "
    "ücretsiz kullanması için kamuya açtı.",
    "İnternette gezinmeyi sağlayan web, CERN'de fizikçiler belge paylaşabilsin diye icat edildi."),
   ("World Wide Web",
    "In 1989 Tim Berners-Lee wrote an 'information management' proposal at CERN so that physicists spread "
    "around the world could share documents; the first web server and browser ran in 1990. In 1993 CERN "
    "put the web in the public domain, free for everyone.",
    "The web you browse was invented at CERN so physicists could share documents."),
   see=["cern", "grid"])
_c("linac4",
   ("Linac4",
    "Zincirin ilk hızlandırıcısı: 86 m uzunluğunda doğrusal hızlandırıcı. 2020'den beri çalışıyor ve "
    "Linac2'nin yerini aldı. Proton yerine H⁻ iyonu (bir proton + iki elektron) hızlandırır ve 160 MeV'e "
    "çıkarır — ışık hızının %52'si. Hızlandırma, radyo frekanslı boşluklarda zamanlanmış elektrik "
    "alanlarıyla yapılır.",
    "86 metrelik düz bir pist. Parçacıklar burada ışık hızının yarısına kadar hızlanır."),
   ("Linac4",
    "The first accelerator of the chain: an 86 m linear accelerator, running since 2020 as the replacement "
    "of Linac2. It accelerates H⁻ ions (a proton plus two electrons) instead of bare protons, up to "
    "160 MeV — 52% of the speed of light. Acceleration is done by timed electric fields in radio-frequency "
    "cavities.",
    "An 86-metre straight track. Particles reach half the speed of light here."),
   see=["psb", "rf_cavity"])
_c("psb",
   ("Proton Synchrotron Booster (PSB)",
    "1972'den beri çalışan, 157 m çevreli, üst üste dört halkadan oluşan senkrotron. Linac4'ten gelen H⁻ "
    "iyonları girişte ince bir folyodan geçerek elektronlarını bırakır ('yük değişimi enjeksiyonu') ve "
    "proton olur. Booster onları 2 GeV'e hızlandırır (2021'deki LIU yükseltmesinden önce 1.4 GeV'di).",
    "Dört katlı küçük bir halka. Parçacıklar burada elektronlarını bırakıp saf protona dönüşür."),
   ("Proton Synchrotron Booster (PSB)",
    "A synchrotron of four stacked rings with a 157 m circumference, running since 1972. The H⁻ ions from "
    "Linac4 pass through a thin foil at injection, lose their electrons ('charge-exchange injection') and "
    "become protons. The Booster accelerates them to 2 GeV (1.4 GeV before the 2021 LIU upgrade).",
    "A small four-storey ring. Particles drop their electrons here and become bare protons."),
   see=["ps", "linac4"])
_c("ps",
   ("Proton Synchrotron (PS)",
    "24 Kasım 1959'da çalışmaya başlayan, CERN'in hâlâ çalışan en eski büyük hızlandırıcısı; 628 m çevre. "
    "Protonları 26 GeV/c momentuma çıkarır ve LHC için 25 nanosaniye aralıklı demet dizilerini burada "
    "'keser'. Döneminin dünyadaki en yüksek enerjili hızlandırıcısıydı.",
    "1959'dan beri çalışan emektar halka. LHC'ye gidecek parçacık paketlerini burada hazırlar."),
   ("Proton Synchrotron (PS)",
    "Started on 24 November 1959, CERN's oldest large accelerator still running; 628 m circumference. It "
    "brings protons to a momentum of 26 GeV/c and slices them into the bunch trains spaced 25 nanoseconds "
    "apart that the LHC needs. In its day it was the highest-energy accelerator in the world.",
    "A veteran ring running since 1959. It prepares the particle packets that go on to the LHC."),
   see=["sps", "bunch"])
_c("sps",
   ("Super Proton Synchrotron (SPS)",
    "6.9 km çevreli, 1976'dan beri çalışan halka; protonları 450 GeV'e çıkarıp LHC'ye verir. 1981–1984 "
    "arasında proton–karşıt proton çarpıştırıcısı olarak çalıştı ve 1983'te W ve Z bozonları keşfedildi "
    "(Nobel 1984: Rubbia, van der Meer). Ayrıca Kuzey Alan'daki sabit hedef deneylerini besler.",
    "LHC'ye girmeden önceki son durak. W ve Z parçacıkları da burada bulundu."),
   ("Super Proton Synchrotron (SPS)",
    "A 6.9 km ring running since 1976; it brings protons to 450 GeV and hands them to the LHC. From 1981 to "
    "1984 it ran as a proton–antiproton collider, and the W and Z bosons were discovered there in 1983 "
    "(Nobel Prize 1984: Rubbia, van der Meer). It also feeds the fixed-target experiments of the North "
    "Area.",
    "The last stop before the LHC. The W and Z particles were discovered here too."),
   see=["lhc", "w_boson", "z_boson"])
_c("lhc",
   ("Büyük Hadron Çarpıştırıcısı (LHC)",
    "Dünyanın en büyük ve en yüksek enerjili hızlandırıcısı: 26.7 km çevre, yerin ortalama 100 m altında, "
    "eski LEP tünelinde. İki proton demeti zıt yönlerde dolaşır ve dört noktada çarpışır. İlk demet 10 "
    "Eylül 2008; 13.6 TeV çarpışmalarla Run 3, 27 Haziran 2026'da bitti. Şu an Uzun Kapanma 3'te "
    "[[hl_lhc|Yüksek Işınlıklı LHC'ye]] dönüştürülüyor.",
    "Yer altında 27 km'lik dev bir halka. İçinde protonlar neredeyse ışık hızında dönüp çarpışıyor."),
   ("Large Hadron Collider (LHC)",
    "The world's largest and highest-energy accelerator: 26.7 km around, on average 100 m underground, in "
    "the former LEP tunnel. Two proton beams circulate in opposite directions and collide at four points. "
    "First beam 10 September 2008; Run 3, with 13.6 TeV collisions, ended on 27 June 2026. It is now being "
    "transformed into the [[hl_lhc|High-Luminosity LHC]] during Long Shutdown 3.",
    "A giant 27 km ring underground. Protons race around it at almost the speed of light and collide."),
   see=["dipole", "luminosity", "hl_lhc"])
_c("atlas",
   ("ATLAS",
    "LHC'nin en büyük genel amaçlı dedektörü: 46 m uzunluk, 25 m çap, 7000 ton. Adını dev "
    "[[toroid|toroid mıknatıslarından]] alır. İçte 2 T'lık solenoid, piksel ve şerit silikon, geçiş "
    "radyasyonu izleyicisi (TRT); dışta sıvı argon ve demir-sintilatör kalorimetreler, en dışta devasa "
    "müon spektrometresi. Point 1'de, CERN ana yerleşkesinin karşısında.",
    "Bir katedral büyüklüğünde, katmanlı dev bir kamera. Higgs'i CMS ile birlikte buldu."),
   ("ATLAS",
    "The LHC's largest general-purpose detector: 46 m long, 25 m across, 7000 tonnes. It is named after "
    "its huge [[toroid|toroid magnets]]. Inside: a 2 T solenoid, pixel and strip silicon and a transition "
    "radiation tracker (TRT); then liquid-argon and iron-scintillator calorimeters; outermost, an enormous "
    "muon spectrometer. At Point 1, across from CERN's main site.",
    "A layered giant camera the size of a cathedral. It found the Higgs together with CMS."),
   see=["cms", "tracker", "ecal", "hcal", "muon_chamber"])
_c("cms",
   ("CMS",
    "Compact Muon Solenoid: 21 m uzunluk, 15 m çap, 14 000 ton — ATLAS'tan küçük ama iki kat ağır. Kalbinde "
    "3.8 T'lık süperiletken solenoid var; izleyici ve kalorimetreler bobinin içinde. ECAL'i 75 000 kurşun "
    "tungstat (PbWO₄) kristalinden yapılmıştır. Mıknatısın demir dönüş boyunduruğu müonları ters yönde "
    "büker. Point 5'te, Cessy (Fransa).",
    "Çok güçlü bir mıknatısın etrafına kurulmuş, Eyfel Kulesi'nden ağır bir dedektör."),
   ("CMS",
    "Compact Muon Solenoid: 21 m long, 15 m across, 14 000 tonnes — smaller than ATLAS but twice as "
    "heavy. At its heart is a 3.8 T superconducting solenoid with the tracker and calorimeters inside the "
    "coil. Its ECAL is made of 75 000 lead-tungstate (PbWO₄) crystals. The iron return yoke of the magnet "
    "bends muons the other way. At Point 5, Cessy (France).",
    "A detector built around a very strong magnet, heavier than the Eiffel Tower."),
   see=["atlas", "solenoid", "ecal"])
_c("alice",
   ("ALICE",
    "Ağır iyon (kurşun–kurşun) çarpışmalarında oluşan kuark–gluon plazmasını inceler: Büyük Patlama'dan "
    "birkaç mikrosaniye sonraki, kuarkların henüz hadronlara hapsolmadığı maddenin hâli. Sıcaklık güneşin "
    "merkezinden 100 000 kat yüksektir. Point 2'de.",
    "Kurşun çekirdeklerini çarpıştırıp evrenin ilk anlarındaki 'kuark çorbasını' yeniden yaratır."),
   ("ALICE",
    "Studies the quark–gluon plasma made in heavy-ion (lead–lead) collisions: the state of matter a few "
    "microseconds after the Big Bang, before quarks were confined in hadrons. It is 100 000 times hotter "
    "than the centre of the Sun. At Point 2.",
    "Smashes lead nuclei to recreate the 'quark soup' of the first moments of the universe."),
   see=["confinement"])
_c("lhcb",
   ("LHCb",
    "b kuark içeren parçacıkların bozunmalarını hassasça ölçerek madde ile karşıt madde arasındaki farkı "
    "(CP ihlali) araştırır. Tek kollu, ileri yönlü bir dedektördür; çünkü b kuark çiftleri çoğunlukla demet "
    "yönüne yakın uçar. 2015'te pentakuarkları, sonra birçok tetrakuarkı keşfetti. Point 8'de.",
    "Madde ile karşıt madde arasındaki küçük farkları arayan dedektör."),
   ("LHCb",
    "Searches for the difference between matter and antimatter (CP violation) by precisely measuring "
    "decays of particles containing b quarks. It is a single-arm forward detector, because b-quark pairs "
    "mostly fly close to the beam direction. It discovered pentaquarks in 2015 and many tetraquarks since. "
    "At Point 8.",
    "The detector that hunts for tiny differences between matter and antimatter."),
   see=["antimatter", "btag"])
_c("isolde",
   ("ISOLDE",
    "Booster'dan gelen 1.4 GeV'lik protonları hedeflere çarptırıp 1000'den fazla farklı kararsız izotop "
    "üreten tesis (1967'den beri). Nükleer fizik, astrofizik ve tıp araştırmalarında kullanılır.",
    "Atom çekirdeklerinin nadir, kısa ömürlü türlerini üreten fabrika."),
   ("ISOLDE",
    "A facility that sends 1.4 GeV protons from the Booster onto targets to make more than 1000 different "
    "radioactive isotopes (since 1967). Used for nuclear physics, astrophysics and medical research.",
    "A factory for rare, short-lived kinds of atomic nuclei."),
   see=["psb"])
_c("antimatter_factory",
   ("Karşıt Madde Fabrikası (AD/ELENA)",
    "PS'ten gelen protonlar bir hedefe çarpar, ortaya çıkan karşıt protonlar Antiproton Yavaşlatıcı (AD) "
    "ve ELENA halkasında yavaşlatılır. ALPHA, AEgIS, GBAR gibi deneyler bunları pozitronlarla birleştirip "
    "antihidrojen yapar ve karşıt maddenin yerçekiminde nasıl düştüğünü ölçer (ALPHA, 2023: aşağı düşüyor).",
    "Karşıt maddeden atom yapılan yer. Karşıt madde de aşağı düşüyor!"),
   ("Antimatter Factory (AD/ELENA)",
    "Protons from the PS hit a target; the antiprotons that come out are slowed down in the Antiproton "
    "Decelerator (AD) and the ELENA ring. Experiments such as ALPHA, AEgIS and GBAR combine them with "
    "positrons into antihydrogen and measure how antimatter falls in gravity (ALPHA, 2023: it falls down).",
    "Where atoms are made of antimatter. Antimatter falls down too!"),
   see=["antimatter", "ps"])
_c("hl_lhc",
   ("Yüksek Işınlıklı LHC (HL-LHC)",
    "LHC'nin büyük yükseltmesi: çarpışma sayısını tasarım değerinin 5–7.5 katına çıkaracak. Yeni 11–12 T'lık "
    "niyobyum-kalay (Nb₃Sn) odaklama mıknatısları ve 'yengeç' boşlukları kuruluyor. Uzun Kapanma 3, Temmuz "
    "2026'da başladı; HL-LHC'nin 2030'da çalışması planlanıyor. Hedeflerden biri Higgs'in kendisiyle "
    "etkileşimini ölçmek.",
    "LHC'nin daha çok çarpışma yapacak süper sürümü. 2030'da açılması planlanıyor."),
   ("High-Luminosity LHC (HL-LHC)",
    "The LHC's major upgrade: it will raise the collision rate to 5–7.5 times the design value. New "
    "11–12 T niobium-tin (Nb₃Sn) focusing magnets and 'crab' cavities are being installed. Long Shutdown 3 "
    "began in July 2026; the HL-LHC is planned to start in 2030. One goal is to measure how the Higgs "
    "interacts with itself.",
    "A super version of the LHC that will make many more collisions. Planned to start in 2030."),
   see=["lhc", "luminosity"])
_c("fcc",
   ("Gelecekteki Dairesel Çarpıştırıcı (FCC)",
    "CERN'in LHC'den sonrası için incelediği ~91 km'lik yeni halka. İlk aşamada (FCC-ee) elektron–pozitron "
    "çarpıştırarak bir 'Higgs fabrikası' olacak, sonra aynı tünelde ~85 TeV'lik proton çarpıştırıcısı "
    "(FCC-hh) düşünülüyor. Fizibilite çalışması 2025'te tamamlandı; karar Avrupa Strateji güncellemesine "
    "bağlı.",
    "LHC'den üç kat büyük, gelecekte yapılması düşünülen dev halka."),
   ("Future Circular Collider (FCC)",
    "A ~91 km ring that CERN is studying for after the LHC. Its first stage (FCC-ee) would collide "
    "electrons and positrons as a 'Higgs factory'; later a ~85 TeV proton collider (FCC-hh) in the same "
    "tunnel is envisaged. The feasibility study was completed in 2025; the decision depends on the update "
    "of the European Strategy.",
    "A giant ring three times larger than the LHC that may be built in the future."),
   see=["lhc", "synchrotron_radiation"])
_c("grid",
   ("Dünya Çapında LHC Hesaplama Ağı (WLCG)",
    "LHC verisini işleyen, 40'tan fazla ülkede 170'i aşkın veri merkezinden oluşan küresel bilgisayar ağı. "
    "Her yıl onlarca petabayt veri kaydedilir; analizler dünyanın dört bir yanındaki işlemcilerde aynı "
    "anda çalışır.",
    "Dünyanın her yerindeki bilgisayarları birleştirip LHC verisini birlikte işleyen dev ağ."),
   ("Worldwide LHC Computing Grid (WLCG)",
    "The global computing network that processes LHC data: more than 170 data centres in over 40 "
    "countries. Tens of petabytes are recorded every year; analyses run simultaneously on processors all "
    "over the world.",
    "A giant network joining computers all over the world to process LHC data together."),
   see=["trigger", "www"])
# ---------------------------------------------------------------- beam physics
_c("dipole",
   ("Dipol mıknatıs",
    "Demeti çembersel yolda tutan bükücü mıknatıs. LHC'de 1232 adet, her biri 15 m uzunluk ve ~35 ton. "
    "İki demet aynı soğuk kütle içinde iki ayrı borudan zıt yönlerde geçer ('ikiz açıklık'); alanlar da zıt "
    "yöndedir. Gereken alan p = 0.3·B·ρ bağıntısından gelir: 7 TeV'de 8.33 T, yani Dünya'nın manyetik "
    "alanının ~200 000 katı.",
    "Parçacıkları halkanın etrafında döndüren dev mıknatıslar. Daha hızlı parçacık, daha güçlü mıknatıs "
    "ister."),
   ("Dipole magnet",
    "The bending magnet that keeps the beam on its circular path. The LHC has 1232 of them, each 15 m long "
    "and ~35 tonnes. Both beams travel in opposite directions through two separate pipes in the same cold "
    "mass ('twin aperture'), with opposite fields. The field needed follows from p = 0.3·B·ρ: 8.33 T at "
    "7 TeV, about 200 000 times Earth's magnetic field.",
    "Giant magnets that steer particles around the ring. Faster particles need stronger magnets."),
   see=["superconductivity", "lhc"])
_c("superconductivity",
   ("Süperiletkenlik",
    "Bazı malzemeler çok soğutulunca elektrik direnci tamamen kaybolur. LHC mıknatıslarının niyobyum-"
    "titanyum kabloları 1.9 K'de (−271.3 °C, uzaydan soğuk) süperakışkan helyumla soğutulur ve 11 850 amper "
    "akımı ısınmadan taşır. 2008'deki olayda bir ek yerindeki direnç mıknatısların hasar görmesine yol "
    "açmıştı; LHC 2009'da yeniden çalıştı.",
    "Çok soğuyunca elektriğin hiç kaybolmadan aktığı sihirli durum. LHC uzaydan daha soğuk."),
   ("Superconductivity",
    "Some materials lose all electrical resistance when cooled enough. The niobium-titanium cables of the "
    "LHC magnets are cooled by superfluid helium to 1.9 K (−271.3 °C, colder than outer space) and carry "
    "11 850 amperes without heating. In 2008 a faulty splice with resistance led to magnet damage; the "
    "LHC restarted in 2009.",
    "The magic state in which electricity flows without any loss when very cold. The LHC is colder than "
    "space."),
   see=["dipole"])
_c("rf_cavity",
   ("Radyo frekansı (RF) boşluğu",
    "Parçacıkları hızlandıran metal odacıklar. İçlerinde 400.79 MHz'de salınan elektrik alanı, parçacık "
    "geçtiği anda hep 'ileri' iter — dalgaya binen sörfçü gibi. Zamanlama, parçacıkları 'kova' adı verilen "
    "paketlerde toplar. LHC'de her demet için 8 süperiletken boşluk vardır; her turda 16 MeV verilebilir.",
    "Parçacığa doğru anda itiş veren elektrik dalgası. Salıncağı doğru anda itmek gibi."),
   ("Radio-frequency (RF) cavity",
    "The metal chambers that accelerate particles. An electric field oscillating at 400.79 MHz inside them "
    "always pushes 'forward' at the moment a particle passes — like a surfer riding a wave. The timing "
    "gathers particles into packets called 'buckets'. The LHC has 8 superconducting cavities per beam, "
    "giving up to 16 MeV per turn.",
    "An electric wave that pushes the particle at just the right moment, like pushing a swing."),
   see=["bunch"])
_c("bunch",
   ("Demet paketi (bunch)",
    "Demet sürekli bir akış değil, paketlerden oluşur. LHC'de her pakette ~1.1–1.8 × 10¹¹ proton bulunur, "
    "paketler 25 ns (7.5 m) arayla dizilir; tam doluluk 2808 paket. Çarpışma noktasında paket birkaç cm "
    "uzunluğunda ve bir saç telinden ince olacak şekilde sıkıştırılır.",
    "Protonlar tek tek değil, milyarlarca protonluk küçük paketler halinde gönderilir."),
   ("Bunch",
    "A beam is not a continuous flow but a train of packets. In the LHC each bunch holds "
    "~1.1–1.8 × 10¹¹ protons, spaced 25 ns (7.5 m) apart; a full machine has 2808 bunches. At a collision "
    "point a bunch is squeezed to a few cm long and thinner than a human hair.",
    "Protons are not sent one by one but in little packets of a hundred billion."),
   see=["luminosity", "pileup", "rf_cavity"])
_c("luminosity",
   ("Işınlık (lüminozite)",
    "Bir çarpıştırıcının ne kadar sıklıkla çarpışma ürettiğinin ölçüsü. Anlık ışınlık "
    "L = N²·n_b·f·γ·F / (4π·ε_n·β*): paket başına proton sayısının karesiyle artar, demet küçüldükçe büyür. "
    "Olay sayısı = [[cross_section|tesir kesiti]] × entegre ışınlık. Run 3'te LHC ~2 × 10³⁴ cm⁻²s⁻¹ "
    "ışınlıkta çalıştı.",
    "Saniyede kaç çarpışma yapılabildiğini anlatan sayı. Ne kadar büyükse nadir olayları o kadar çabuk "
    "görürüz."),
   ("Luminosity",
    "A measure of how often a collider produces collisions. Instantaneous luminosity "
    "L = N²·n_b·f·γ·F / (4π·ε_n·β*): it grows with the square of the protons per bunch and as the beams get "
    "smaller. Number of events = [[cross_section|cross section]] × integrated luminosity. In Run 3 the LHC "
    "ran at ~2 × 10³⁴ cm⁻²s⁻¹.",
    "The number that says how many collisions per second you can get. The bigger it is, the faster you "
    "see rare events."),
   see=["cross_section", "barn", "pileup"])
_c("pileup",
   ("Üst üste binme (pile-up)",
    "Her paket geçişinde tek bir değil, onlarca proton çifti aynı anda çarpışır (Run 3'te ortalama 50–60). "
    "İlginç çarpışma bu 'gürültünün' içinden, izlerin hangi tepe noktasından (vertex) çıktığına bakılarak "
    "ayıklanır. Tepe noktaları demet ekseni boyunca birkaç cm'ye yayılır.",
    "Aynı anda onlarca çarpışma olur; fizikçiler önemli olanı kalabalığın içinden seçer."),
   ("Pile-up",
    "At every bunch crossing not one but dozens of proton pairs collide at once (on average 50–60 in "
    "Run 3). The interesting collision is picked out of this 'noise' by finding which vertex its tracks "
    "come from. The vertices are spread over a few cm along the beam axis.",
    "Dozens of collisions happen at once; physicists pick the important one out of the crowd."),
   see=["bunch", "tracker"])
_c("synchrotron_radiation",
   ("Senkrotron ışınımı",
    "Çembersel yolda bükülen yüklü parçacık ışık yayar ve enerji kaybeder. Kayıp γ⁴/ρ ile artar: aynı "
    "enerjide elektron, protondan (1836)⁴ ≈ 10¹³ kat fazla kaybeder. LEP'te 104.5 GeV'lik elektronlar her "
    "turda ~3 GeV kaybediyordu; LHC'deki 6.8 TeV'lik protonlar sadece ~6 keV kaybeder. Bu yüzden en yüksek "
    "enerjiye proton çarpıştırıcılarıyla ulaşılır.",
    "Virajda giden yüklü parçacık ışık saçıp yavaşlar. Hafif elektronlar bunu çok daha fazla yapar."),
   ("Synchrotron radiation",
    "A charged particle bent on a circle emits light and loses energy. The loss grows as γ⁴/ρ: at the same "
    "energy an electron loses (1836)⁴ ≈ 10¹³ times more than a proton. At LEP, 104.5 GeV electrons lost "
    "~3 GeV per turn; the LHC's 6.8 TeV protons lose only ~6 keV. That is why the highest energies are "
    "reached with proton colliders.",
    "A charged particle going round a bend sheds light and slows down. Light electrons do this far more."),
   see=["lorentz_factor", "fcc"])
_c("vacuum",
   ("Ultra yüksek vakum",
    "Protonların gaz molekülerine çarpmaması için demet boruları ~10⁻¹⁰–10⁻¹¹ mbar'a boşaltılır — atmosfer "
    "basıncının on trilyonda biri kadar. LHC'nin vakum sistemi dünyanın en büyük vakum sistemlerinden biridir.",
    "Boruların içi uzaydaki kadar boş; yoksa protonlar hava moleküllerine çarpardı."),
   ("Ultra-high vacuum",
    "So that protons do not hit gas molecules, the beam pipes are pumped down to ~10⁻¹⁰–10⁻¹¹ mbar — about one "
    "ten-trillionth of atmospheric pressure. The LHC's vacuum system is one of the largest in the "
    "world.",
    "The pipes are as empty as space; otherwise protons would bump into air molecules."),
   see=["lhc"])
_c("beam_dump",
   ("Demet boşaltma",
    "Tam dolu bir LHC demeti ~360 MJ enerji taşır: 400 tonluk bir hızlı trenin 150 km/sa hızdaki enerjisi kadar. "
    "Demeti durdurmak gerektiğinde 'kicker' mıknatıslar onu tek bir turda (~89 mikrosaniye) yana saptırır, "
    "demet 8 m uzunluğundaki grafit bloğa yayılarak gömülür.",
    "Demetin enerjisi bir trenin enerjisi kadar. Durdurmak için özel bir grafit 'yastığa' gönderilir."),
   ("Beam dump",
    "A full LHC beam stores ~360 MJ: the energy of a 400-tonne high-speed train at 150 km/h. When the beam must be "
    "stopped, 'kicker' magnets deflect it within a single turn (~89 microseconds) and it is spread out and "
    "buried in an 8 m long graphite block.",
    "A beam carries as much energy as a train. To stop it, it is sent into a special graphite 'pillow'."),
   see=["bunch"])
# ---------------------------------------------------------------- detector
_c("tracker",
   ("İz dedektörü (izleyici)",
    "Dedektörün en iç kısmı: milyonlarca silikon algılayıcıdan oluşur, yüklü parçacıkların geçtiği "
    "noktaları mikron hassasiyetle kaydeder. Manyetik alan izleri büker; eğrilik yarıçapı "
    "R = pT / (0.3·q·B). Düz iz yüksek momentum, kıvrık iz düşük momentum demektir; eğilme yönü yükün "
    "işaretini verir.",
    "Parçacıkların ayak izlerini kaydeden kamera. İzin ne kadar kıvrıldığı parçacığın hızını söyler."),
   ("Tracker",
    "The innermost part of the detector: millions of silicon sensors that record the points where charged "
    "particles pass, to a precision of microns. The magnetic field bends the tracks; the radius of "
    "curvature is R = pT / (0.3·q·B). A straight track means high momentum, a curly one low momentum; the "
    "bending direction gives the sign of the charge.",
    "A camera that records particles' footprints. How much a track curls tells how fast the particle is."),
   see=["pixel", "pt", "solenoid"])
_c("pixel",
   ("Piksel dedektörü",
    "Demet borusuna birkaç cm uzaklıktaki en iç katmanlar; CMS'te ~124 milyon, ATLAS'ta ~92 milyon piksel. "
    "Tepe noktalarını ve [[btag|b jetlerinin]] birkaç mm ötedeki ikincil tepe noktalarını ayırt edecek "
    "kadar hassastır. Radyasyonun en şiddetli olduğu yer burasıdır.",
    "Çarpışma noktasına en yakın, en ince detayları gören katman."),
   ("Pixel detector",
    "The innermost layers, a few cm from the beam pipe; ~124 million pixels in CMS, ~92 million in ATLAS. "
    "Precise enough to separate collision vertices and the secondary vertices of [[btag|b jets]] a few mm "
    "away. Radiation is harshest here.",
    "The layer closest to the collision, seeing the finest details."),
   see=["tracker", "btag"])
_c("trt",
   ("Geçiş radyasyonu izleyicisi (TRT)",
    "ATLAS'ın izleyicisinin dış kısmı: gazla dolu ~300 000 ince tüp ('saman'). Parçacık başına ~36 nokta "
    "verir; ayrıca elektronlar malzeme sınırlarından geçerken X-ışını (geçiş radyasyonu) yaydığı için "
    "elektronları pionlardan ayırmaya yardım eder.",
    "Binlerce ince tüpten oluşan, elektronları tanımaya yardım eden katman."),
   ("Transition Radiation Tracker (TRT)",
    "The outer part of the ATLAS tracker: ~300 000 thin gas-filled tubes ('straws'). It gives ~36 points "
    "per particle and, because electrons emit X-rays (transition radiation) when crossing material "
    "boundaries, it helps tell electrons from pions.",
    "A layer of thousands of thin tubes that helps recognise electrons."),
   see=["tracker", "atlas"])
_c("ecal",
   ("Elektromanyetik kalorimetre (ECAL)",
    "Elektron ve fotonların enerjisini ölçer: parçacık yoğun malzemede bir 'sağanak' başlatır ve tüm "
    "enerjisini bırakır. CMS'te kurşun tungstat kristalleri, ATLAS'ta kurşun–sıvı argon. Higgs → γγ "
    "keşfinin anahtarı, %1 düzeyindeki enerji çözünürlüğüdür: σ/E ≈ 2.8%/√E ⊕ 0.3%.",
    "Elektron ve ışık parçacıklarını durdurup enerjilerini tartan katman."),
   ("Electromagnetic calorimeter (ECAL)",
    "Measures the energy of electrons and photons: the particle starts a 'shower' in dense material and "
    "deposits all its energy. Lead-tungstate crystals in CMS, lead–liquid argon in ATLAS. Its ~1% energy "
    "resolution, σ/E ≈ 2.8%/√E ⊕ 0.3%, was key to the H → γγ discovery.",
    "The layer that stops electrons and light particles and weighs their energy."),
   see=["hcal", "photon", "higgs_boson"])
_c("hcal",
   ("Hadronik kalorimetre (HCAL)",
    "Proton, pion, nötron gibi hadronların enerjisini ölçer. Hadronlar çekirdeklerle güçlü etkileşerek daha "
    "uzun, daha düzensiz sağanaklar oluşturur; bu yüzden HCAL kalın ve ağırdır (pirinç, demir + sintilatör). "
    "Çözünürlüğü ECAL'den kötüdür: σ/E ≈ 100%/√E ⊕ 5%.",
    "Ağır parçacıkları (hadronları) durdurup enerjilerini ölçen kalın katman."),
   ("Hadronic calorimeter (HCAL)",
    "Measures the energy of hadrons such as protons, pions and neutrons. Hadrons interact strongly with "
    "nuclei and make longer, messier showers, so the HCAL is thick and heavy (brass or iron + "
    "scintillator). Its resolution is worse than the ECAL's: σ/E ≈ 100%/√E ⊕ 5%.",
    "The thick layer that stops heavy particles (hadrons) and measures their energy."),
   see=["ecal", "jet"])
_c("solenoid",
   ("Solenoid mıknatıs",
    "Dedektörün iç kısmında demet yönünde düzgün bir manyetik alan üreten silindirik bobin. CMS'inki "
    "3.8 T ile şimdiye dek yapılmış en büyük süperiletken solenoidlerden; ~2.5 GJ enerji depolar. Alan "
    "izleri enine düzlemde büker; dışarıda demir boyunduruk alanı geri döndürür ve müonları ters yönde "
    "büker.",
    "İzleri bükerek parçacıkların hızını ölçmeyi sağlayan dev bobin."),
   ("Solenoid magnet",
    "A cylindrical coil producing a uniform magnetic field along the beam inside the detector. CMS's, at "
    "3.8 T, is one of the largest superconducting solenoids ever built; it stores ~2.5 GJ. The field bends "
    "tracks in the transverse plane; outside, the iron yoke returns the field and bends muons the "
    "other way.",
    "A giant coil that bends tracks so particle momenta can be measured."),
   see=["tracker", "cms"])
_c("toroid",
   ("Toroid mıknatıs",
    "ATLAS'ın dış kısmındaki sekiz dev hava çekirdekli süperiletken bobin. Alanları demet ekseni etrafında "
    "dairesel olduğu için müonları enine düzlemde değil, r–z düzleminde büker. Varil toroidi 25 m "
    "uzunluğundadır.",
    "ATLAS'a adını veren sekiz dev halka mıknatıs."),
   ("Toroid magnet",
    "Eight huge air-core superconducting coils on the outside of ATLAS. Their field circles the beam axis, "
    "so they bend muons not in the transverse plane but in the r–z plane. The barrel toroid is 25 m long.",
    "The eight giant ring magnets that give ATLAS its name."),
   see=["atlas", "muon_chamber"])
_c("muon_chamber",
   ("Müon odacıkları",
    "Dedektörün en dışındaki gazlı odacıklar. Kalorimetreleri geçebilen tek yüklü parçacık müondur; bu "
    "yüzden en dış katmanda iz bırakan parçacık neredeyse kesinlikle müondur. Müonlar Z → μμ, H → 4ℓ gibi "
    "temiz imzalar verir.",
    "Her şeyi delip geçen müonları yakalayan en dış katman."),
   ("Muon chambers",
    "Gas chambers on the outside of the detector. The muon is the only charged particle that can cross "
    "the calorimeters, so a particle leaving hits in the outermost layer is almost certainly a muon. "
    "Muons give clean signatures such as Z → μμ and H → 4ℓ.",
    "The outermost layer, catching the muons that punch through everything."),
   see=["lepton", "invariant_mass"])
_c("met",
   ("Kayıp enine momentum (MET)",
    "Protonlar demet boyunca çarpıştığı için enine düzlemde toplam momentum sıfır olmalıdır. Görünen "
    "parçacıkların enine momentumlarının toplamı sıfır değilse, eksik kısım görünmeyen parçacıklara "
    "(nötrinolar ya da belki [[dark_matter|karanlık madde]]) aittir: p⃗T^miss = −Σ p⃗T.",
    "Görünen parçacıklar dengeyi tutturmuyorsa, görünmeyen bir şey kaçmış demektir."),
   ("Missing transverse momentum (MET)",
    "Because the protons collide head-on along the beam, the total momentum in the transverse plane must "
    "be zero. If the transverse momenta of the visible particles do not add up to zero, the rest belongs "
    "to invisible particles (neutrinos or perhaps [[dark_matter|dark matter]]): p⃗T^miss = −Σ p⃗T.",
    "If the visible particles don't balance, something invisible must have escaped."),
   see=["neutrino", "pt"])
_c("pt",
   ("Enine momentum (pT)",
    "Momentumun demet eksenine dik bileşeni. Çarpışmadan önce enine momentum sıfır olduğu için yüksek pT "
    "sert, ilginç bir çarpışmanın işaretidir. İzleyicide pT[GeV] = 0.3 · B[T] · R[m].",
    "Parçacığın demetten yana doğru ne kadar güçlü fırladığı."),
   ("Transverse momentum (pT)",
    "The component of momentum perpendicular to the beam axis. Since there is no transverse momentum before "
    "the collision, high pT signals a hard, interesting collision. In the tracker pT[GeV] = 0.3 · B[T] · "
    "R[m].",
    "How hard a particle is thrown sideways, away from the beam."),
   see=["tracker", "met"])
_c("eta",
   ("Psödorapidite (η)",
    "Demet eksenine göre açıyı ölçmenin fizikçe yolu: η = −ln tan(θ/2). η = 0 demete diktir, büyük |η| "
    "demete yakındır. Avantajı: parçacık üretimi η'ye göre yaklaşık düzgün dağılır. İzleyiciler |η| < 2.5, "
    "kalorimetreler |η| < 4.9'a kadar kapsar.",
    "Bir parçacığın demete göre ne kadar 'eğik' gittiğini söyleyen sayı."),
   ("Pseudorapidity (η)",
    "The physicist's way of measuring the angle to the beam axis: η = −ln tan(θ/2). η = 0 is perpendicular "
    "to the beam, large |η| is close to it. Advantage: particle production is roughly flat in η. Trackers "
    "cover |η| < 2.5, calorimeters up to |η| < 4.9.",
    "A number saying how steeply a particle goes relative to the beam."),
   see=["pt"])
_c("invariant_mass",
   ("Değişmez kütle",
    "Bozunma ürünlerinin toplam enerji ve momentumundan hesaplanan kütle: m² = (ΣE)² − |Σp⃗|². Ürünler "
    "nereye uçarsa uçsun, ana parçacığın kütlesini verir. Birçok olayda hesaplanınca, gerçek bir parçacık "
    "aynı değerde bir tümsek (rezonans) olarak ortaya çıkar: Z için 91 GeV, Higgs için 125 GeV.",
    "Parçaları toplayıp onları doğuran parçacığın kütlesini geri bulmak — kırık bir vazoyu parçalarından "
    "tartmak gibi."),
   ("Invariant mass",
    "The mass computed from the total energy and momentum of decay products: m² = (ΣE)² − |Σp⃗|². Wherever "
    "the products fly, it gives the mass of the parent. Computed over many events, a real particle shows "
    "up as a bump (resonance) at the same value: 91 GeV for the Z, 125 GeV for the Higgs.",
    "Adding up the pieces to recover the mass of the particle that made them — like weighing a broken "
    "vase from its shards."),
   see=["mass_energy", "higgs_boson", "z_boson"])
_c("jet",
   ("Jet",
    "Çarpışmadan fırlayan bir kuark ya da gluon, [[confinement|hapsolma]] yüzünden aynı yönde giden "
    "onlarca hadrona dönüşür: jet. Jetler koni algoritmalarıyla (LHC'de anti-kT, R = 0.4) toplanır; "
    "enerjileri kalorimetrelerden ölçülür.",
    "Kuark ya da gluondan doğan, aynı yöne fışkıran parçacık sağanağı."),
   ("Jet",
    "A quark or gluon flying out of a collision turns, because of [[confinement|confinement]], into dozens "
    "of hadrons travelling the same way: a jet. Jets are collected with cone algorithms (anti-kT with "
    "R = 0.4 at the LHC); their energy is measured in the calorimeters.",
    "A spray of particles shooting the same way, born from a quark or gluon."),
   see=["confinement", "hcal", "btag"])
_c("btag",
   ("b-etiketleme",
    "b kuarktan doğan jette bir B hadronu bulunur; ömrü ~1.5 ps olduğu için bozunmadan önce birkaç mm yol "
    "alır. Piksel dedektörü bu yer değiştirmiş 'ikincil tepe noktasını' görür ve jeti b jeti olarak "
    "etiketler. Top kuark ve Higgs → bb̄ analizleri buna dayanır.",
    "Ana çarpışma noktasından birkaç mm ötede başlayan izler, jetin b kuarktan geldiğini ele verir."),
   ("b-tagging",
    "A jet from a b quark contains a B hadron; with a lifetime of ~1.5 ps it flies a few mm before "
    "decaying. The pixel detector sees this displaced 'secondary vertex' and tags the jet as a b jet. Top "
    "quark and Higgs → bb̄ analyses rely on it.",
    "Tracks that start a few mm away from the main collision give away a jet from a b quark."),
   see=["pixel", "jet", "lifetime"])
_c("trigger",
   ("Tetikleyici (trigger)",
    "LHC'de saniyede 40 milyon paket geçişi olur; hepsini kaydetmek imkânsız. Donanım tetikleyicisi "
    "(Level-1) mikrosaniyeler içinde ~100 000 olay/s seçer, yazılım tetikleyicisi (HLT) binlerce işlemciyle "
    "bunu saniyede birkaç bine indirir. Kaydedilmeyen olay sonsuza dek kaybolur.",
    "Saniyede milyonlarca çarpışmadan sadece ilginç görünenleri hızla seçip kaydeden sistem."),
   ("Trigger",
    "The LHC has 40 million bunch crossings per second; recording them all is impossible. The hardware "
    "trigger (Level-1) selects ~100 000 events/s within microseconds; the software trigger (HLT), running "
    "on thousands of processors, brings that down to a few thousand per second. An event not recorded is "
    "lost forever.",
    "The system that quickly picks out the interesting-looking collisions out of millions per second."),
   see=["grid", "pileup"])
_c("cross_section",
   ("Tesir kesiti",
    "Bir sürecin ne kadar olası olduğunun ölçüsü, alan biriminde ([[barn|barn]]). Toplam inelastik pp "
    "tesir kesiti ~80 mb iken Higgs üretimi ~60 pb'dir: yaklaşık 1.3 milyar çarpışmada bir Higgs. "
    "H → γγ ise bunun yalnızca %0.23'ü.",
    "Bir şeyin ne kadar sık olduğunu anlatan 'hedef büyüklüğü'. Küçükse olay nadirdir."),
   ("Cross section",
    "A measure of how likely a process is, in units of area ([[barn|barns]]). The total inelastic pp cross "
    "section is ~80 mb while Higgs production is ~60 pb: about one Higgs in 1.3 billion collisions. "
    "H → γγ is only 0.23% of that.",
    "The 'target size' that tells how often something happens. Small means rare."),
   see=["barn", "luminosity"])
_c("barn",
   ("Barn ve fb⁻¹",
    "1 barn = 10⁻²⁸ m² (kabaca bir uranyum çekirdeğinin kesiti — 'ahırın kapısı kadar büyük'). "
    "1 pb = 10⁻¹² b, 1 fb = 10⁻¹⁵ b. Entegre ışınlık ters barnla ölçülür: 1 fb⁻¹ veri, tesir kesiti 1 fb olan "
    "bir süreçten ortalama 1 olay demektir. LHC başlangıcından Run 3 sonuna kadar ~550 fb⁻¹ teslim etti.",
    "Toplanan verinin miktarını ölçen birim. Ne kadar çok fb⁻¹, o kadar çok nadir olay."),
   ("Barn and fb⁻¹",
    "1 barn = 10⁻²⁸ m² (roughly the size of a uranium nucleus — 'as big as a barn door'). 1 pb = 10⁻¹² b, "
    "1 fb = 10⁻¹⁵ b. Integrated luminosity is measured in inverse barns: 1 fb⁻¹ of data means on average "
    "1 event of a process with a 1 fb cross section. From its start to the end of Run 3 the LHC delivered "
    "about 550 fb⁻¹.",
    "The unit for the amount of data collected. More fb⁻¹, more rare events."),
   see=["cross_section", "luminosity"])
_c("significance",
   ("İstatistiksel anlamlılık (σ)",
    "Bir fazlalığın yalnızca arka plan dalgalanması olma olasılığı. 3σ 'kanıt' (p ≈ 1/740), 5σ 'keşif' "
    "(p ≈ 2.9 × 10⁻⁷, yani 3.5 milyonda bir) sayılır. Pek çok kütle değerinde arama yapıldığında rastlantı "
    "olasılığı artar ('başka yere bakma etkisi'); bu yüzden çıta yüksek tutulur.",
    "Gördüğümüz tümseğin şans eseri olmadığından ne kadar emin olduğumuz. 5σ = 3.5 milyonda bir yanılma."),
   ("Statistical significance (σ)",
    "The probability that an excess is just a fluctuation of the background. 3σ counts as 'evidence' "
    "(p ≈ 1/740), 5σ as 'discovery' (p ≈ 2.9 × 10⁻⁷, one in 3.5 million). Searching at many mass values "
    "raises the chance of a fluke (the 'look-elsewhere effect'), which is why the bar is high.",
    "How sure we are that the bump isn't luck. 5σ = one chance in 3.5 million of being fooled."),
   see=["background", "higgs_boson"])
_c("background",
   ("Arka plan",
    "Aradığımız sinyale benzeyen ama başka süreçlerden gelen olaylar. H → γγ için arka plan, iki fotonu "
    "doğrudan üreten sıradan süreçlerdir; kütle dağılımı düzgün ve azalan bir eğridir. Sinyal bu eğri "
    "üzerindeki küçük bir tümsektir; arka plan şekli kenar bölgelerden (sidebands) uydurulur.",
    "Aradığımız şeye benzeyen ama ilginç olmayan 'gürültü'."),
   ("Background",
    "Events that look like the signal we want but come from other processes. For H → γγ the background is "
    "ordinary processes making two photons directly; its mass distribution is a smooth falling curve. "
    "The signal is a small bump on it; the background shape is fitted from the sidebands.",
    "The 'noise' that looks like what we're looking for but isn't interesting."),
   see=["significance", "invariant_mass"])
# ---------------------------------------------------------------- diagrams & decays
_c("feynman_diagram",
   ("Feynman diyagramı",
    "Richard Feynman'ın 1948'de geliştirdiği, parçacık etkileşimlerinin resimli hesap dili. Her çizgi bir "
    "parçacık, her kesişim bir [[vertex|etkileşim noktasıdır]]; her diyagram olasılık genliğine bir terim "
    "ekler. Burada zaman soldan sağa akar. Karşıt parçacıklar zamanda geriye giden okla çizilir.",
    "Parçacıkların ne yaptığını anlatan çizgi roman — ama aslında kesin bir matematik hesabı."),
   ("Feynman diagram",
    "The pictorial calculation language for particle interactions that Richard Feynman developed in 1948. "
    "Each line is a particle, each junction a [[vertex|vertex]]; each diagram adds a term to the "
    "probability amplitude. Here time flows from left to right. Antiparticles are drawn with arrows "
    "pointing backwards in time.",
    "A comic strip of what particles do — but really an exact mathematical calculation."),
   see=["vertex", "virtual_particle", "coupling"])
_c("vertex",
   ("Köşe (vertex)",
    "Diyagramda üç (bazen dört) çizginin buluştuğu nokta: bir etkileşim. Her köşede yük, renk, baryon ve "
    "lepton sayısı korunur ve diyagrama bir [[coupling|bağlaşım sabiti]] çarpanı gelir. Daha çok köşe, "
    "daha küçük olasılık demektir.",
    "Parçacıkların buluşup değiştiği nokta."),
   ("Vertex",
    "A point where three (sometimes four) lines meet in a diagram: an interaction. At every vertex charge, "
    "colour, baryon and lepton number are conserved, and the diagram picks up a factor of the "
    "[[coupling|coupling constant]]. More vertices mean a smaller probability.",
    "The point where particles meet and change."),
   see=["coupling", "conservation"])
_c("virtual_particle",
   ("Sanal parçacık",
    "Diyagramın iç çizgileri: iki köşe arasında değiş tokuş edilen, doğrudan gözlenmeyen parçacık. E = mc² "
    "bağıntısını kısa süreliğine 'ihlal edebilir' — örneğin beta bozunmasındaki W, 80 GeV'lik kütlesini "
    "taşıyamayacak kadar az enerjiyle ortaya çıkar. Bu yüzden zayıf kuvvet zayıftır.",
    "Göremediğimiz ama etkileşimi taşıyan 'ara' parçacık."),
   ("Virtual particle",
    "The internal lines of a diagram: a particle exchanged between two vertices that is never directly "
    "observed. It can 'borrow' energy and be off its mass — the W in beta decay appears with far too "
    "little energy to carry its 80 GeV mass. That is why the weak force is weak.",
    "An in-between particle we never see but which carries the interaction."),
   see=["feynman_diagram", "w_boson"])
_c("coupling",
   ("Bağlaşım sabiti",
    "Bir kuvvetin gücü. Elektromanyetik: α ≈ 1/137; güçlü: αs ≈ 0.12 (Z kütlesinde) ve düşük enerjide "
    "çok daha büyük; zayıf kuvvetin özünde gücü EM'ye yakındır ama W/Z'nin kütlesi onu düşük enerjide "
    "bastırır. Higgs'in her parçacıkla bağlaşımı kütlesiyle orantılıdır.",
    "Bir kuvvetin 'ne kadar sıkı' bağladığını anlatan sayı."),
   ("Coupling constant",
    "The strength of a force. Electromagnetic: α ≈ 1/137; strong: αs ≈ 0.12 (at the Z mass) and much "
    "larger at low energy; the weak force is intrinsically about as strong as EM but the W/Z masses "
    "suppress it at low energy. The Higgs couples to each particle in proportion to its mass.",
    "The number that tells how tightly a force binds."),
   see=["vertex", "higgs_field"])
_c("beta_decay",
   ("Beta bozunması",
    "Bir nötronun proton, elektron ve elektron karşıt nötrinosuna dönüşmesi: n → p e⁻ ν̄ₑ. Kuark düzeyinde "
    "bir d kuark sanal bir W⁻ yayarak u kuarka dönüşür, W⁻ de e⁻ ν̄ₑ'ye bozunur. Pauli 1930'da enerji "
    "korunumunu kurtarmak için nötrinoyu önerdi.",
    "Bir nötronun protona dönüşürken bir elektron ve hayalet bir nötrino fırlatması."),
   ("Beta decay",
    "A neutron turning into a proton, an electron and an electron antineutrino: n → p e⁻ ν̄ₑ. At quark "
    "level a d quark emits a virtual W⁻ and becomes a u quark; the W⁻ decays to e⁻ ν̄ₑ. Pauli proposed the "
    "neutrino in 1930 to save energy conservation.",
    "A neutron becoming a proton while spitting out an electron and a ghostly neutrino."),
   see=["w_boson", "neutron", "neutrino"])
_c("lifetime",
   ("Ömür ve yarı ömür",
    "Kararsız parçacıklar rastgele bozunur; tek bir parçacığın ne zaman bozunacağı bilinemez ama çok "
    "sayıda parçacık N(t) = N₀·e^(−t/τ) yasasına uyar. τ ortalama ömürdür, yarı ömür τ·ln 2'dir. Ömürler "
    "Z için 3 × 10⁻²⁵ s'den serbest nötron için 878 s'ye kadar 27 mertebe yayılır.",
    "Bir parçacığın ortalama ne kadar 'yaşadığı'. Her biri rastgele bozunur ama ortalama hep aynıdır."),
   ("Lifetime and half-life",
    "Unstable particles decay at random; nobody can say when a single one will decay, but many follow "
    "N(t) = N₀·e^(−t/τ). τ is the mean lifetime; the half-life is τ·ln 2. Lifetimes span 27 orders of "
    "magnitude, from 3 × 10⁻²⁵ s for the Z to 878 s for the free neutron.",
    "How long a particle 'lives' on average. Each one decays at random, but the average never changes."),
   see=["time_dilation", "decay_length"])
_c("time_dilation",
   ("Zaman genişlemesi",
    "Hızlı giden bir saat yavaş işler: laboratuvarda ölçülen ömür γ·τ olur. Atmosferin üst katlarında "
    "(~15 km) oluşan kozmik müonların ömrü 2.2 μs'dir; ışık hızında bile ancak ~660 m gidebilirlerdi. "
    "Ama γ ≈ 20 ile ~13 km giderler ve yere ulaşırlar — Einstein'ın görelilik kuramının günlük kanıtı.",
    "Çok hızlı giden parçacıkların saati yavaşlar; bu yüzden beklenenden çok daha uzağa ulaşırlar."),
   ("Time dilation",
    "A fast-moving clock runs slow: the lifetime measured in the lab becomes γ·τ. Cosmic muons made high in "
    "the atmosphere (~15 km) live 2.2 μs; even at the speed of light they could only go ~660 m. But with "
    "γ ≈ 20 they travel ~13 km and reach the ground — everyday proof of Einstein's relativity.",
    "Very fast particles' clocks slow down, so they get much further than expected."),
   see=["lorentz_factor", "lifetime"])
_c("decay_length",
   ("Bozunma uzunluğu",
    "Laboratuvarda bir parçacığın bozunmadan önce ortalama gittiği yol: L = γβcτ = (p/m)·cτ. B mezonları "
    "için birkaç mm (b-etiketleme), yüklü pionlar için metreler, müonlar için kilometreler, Higgs için "
    "atom çekirdeğinden kısa.",
    "Bir parçacığın bozunmadan önce ne kadar yol aldığı."),
   ("Decay length",
    "The average distance a particle travels in the lab before decaying: L = γβcτ = (p/m)·cτ. A few mm for "
    "B mesons (b-tagging), metres for charged pions, kilometres for muons, less than an atomic nucleus for "
    "the Higgs.",
    "How far a particle gets before it decays."),
   see=["lifetime", "btag"])
_c("branching_ratio",
   ("Dallanma oranı",
    "Bir parçacığın belirli bir yoldan bozunma olasılığı. Higgs'in %58'i b b̄'ye, yalnızca %0.23'ü iki "
    "fotona bozunur; ama γγ kanalının arka planı daha temiz ve kütle çözünürlüğü çok iyi olduğu için keşif "
    "bu nadir kanallarda yapıldı.",
    "Bir parçacığın hangi parçalara hangi sıklıkla ayrıldığı."),
   ("Branching ratio",
    "The probability that a particle decays in a particular way. 58% of Higgs bosons decay to b b̄, only "
    "0.23% to two photons; but the γγ channel has cleaner background and excellent mass resolution, so "
    "the discovery was made in these rare channels.",
    "How often a particle breaks up into each set of pieces."),
   see=["lifetime", "higgs_boson"])
_c("conservation",
   ("Korunum yasaları",
    "Her etkileşimde enerji, momentum, elektrik yükü, baryon sayısı ve lepton sayısı (her aile için ayrı "
    "ayrı, nötrino salınımları hariç) korunur. Güçlü ve elektromanyetik kuvvet çeşniyi de korur; yalnızca "
    "zayıf kuvvet kuark ve lepton çeşnisini değiştirebilir.",
    "Bir etkileşimden önce ve sonra bazı 'hesaplar' her zaman tutmalı; doğanın muhasebe kuralları."),
   ("Conservation laws",
    "In every interaction energy, momentum, electric charge, baryon number and lepton number (for each "
    "family separately, apart from neutrino oscillations) are conserved. The strong and electromagnetic "
    "forces also conserve flavour; only the weak force can change quark and lepton flavour.",
    "Certain 'accounts' must always balance before and after an interaction — nature's bookkeeping rules."),
   see=["vertex", "baryon"])
_c("dark_matter",
   ("Karanlık madde",
    "Galaksilerin dönüş hızları, kütleçekimsel mercekleme ve kozmik mikrodalga arka planı, evrendeki "
    "maddenin ~%85'inin ışıkla etkileşmeyen görünmez bir madde olduğunu gösteriyor. Standart Model'de "
    "buna uyan parçacık yok. LHC'de üretilirse dedektörden iz bırakmadan kaçar ve büyük bir "
    "[[met|kayıp enine momentum]] olarak görünür.",
    "Evrendeki maddenin çoğu görünmüyor. Ne olduğunu hâlâ bilmiyoruz."),
   ("Dark matter",
    "Galaxy rotation speeds, gravitational lensing and the cosmic microwave background show that ~85% of "
    "the matter in the universe is invisible matter that does not interact with light. No Standard Model "
    "particle fits. If the LHC made it, it would escape the detector leaving a large "
    "[[met|missing transverse momentum]].",
    "Most of the matter in the universe is invisible. We still don't know what it is."),
   see=["met", "standard_model"])


def get(key, lang="tr"):
    d = C.get(key)
    if not d:
        return None
    t = d.get(lang) or d["en"]
    return {"key": key, "title": t[0], "body": t[1], "simple": t[2], "see": d["see"]}


def keys():
    return list(C.keys())


from . import concepts_more  # noqa: E402,F401  (entries added in v0.0.2)
from . import lessons_lab  # noqa: E402,F401  (Statistics Lab entries, v0.0.3)
