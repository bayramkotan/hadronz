"""Quiz questions per module: (question, [choices], index of the right answer, concept to read)."""

Q = []


def _q(topic, concept, answer, tr, en):
    Q.append({"topic": topic, "concept": concept, "answer": answer, "tr": tr, "en": en})


_q("sm", "standard_model", 2,
   ("Standart Model'de kaç temel parçacık vardır?", ["6", "12", "17", "24"]),
   ("How many elementary particles are in the Standard Model?", ["6", "12", "17", "24"]))
_q("sm", "quark", 1,
   ("Yukarı (u) kuarkın elektrik yükü nedir?", ["+1", "+2/3", "−1/3", "0"]),
   ("What is the electric charge of the up (u) quark?", ["+1", "+2/3", "−1/3", "0"]))
_q("sm", "generation", 3,
   ("Günlük maddenin tamamı hangi nesildeki parçacıklardan yapılmıştır?",
    ["Üçüncü", "İkinci", "Hepsinden eşit", "Birinci"]),
   ("Everyday matter is made entirely of particles from which generation?",
    ["Third", "Second", "All equally", "First"]))
_q("sm", "gauge_boson", 0,
   ("Güçlü kuvveti hangi parçacık taşır?", ["Gluon", "Foton", "Z bozonu", "Higgs"]),
   ("Which particle carries the strong force?", ["Gluon", "Photon", "Z boson", "Higgs"]))
_q("sm", "standard_model", 2,
   ("Standart Model hangi kuvveti içermez?", ["Elektromanyetik", "Zayıf", "Kütleçekimi", "Güçlü"]),
   ("Which force is not in the Standard Model?", ["Electromagnetic", "Weak", "Gravity", "Strong"]))
_q("hadron", "proton", 1,
   ("Protonun kuark içeriği nedir?", ["udd", "uud", "uds", "u d̄"]),
   ("What is the quark content of the proton?", ["udd", "uud", "uds", "u d̄"]))
_q("hadron", "proton", 3,
   ("Protonun kütlesinin yaklaşık ne kadarı kuarkların kendi kütlelerinden gelir?",
    ["%100", "%50", "%25", "~%1"]),
   ("Roughly how much of the proton's mass comes from the quark masses themselves?",
    ["100%", "50%", "25%", "~1%"]))
_q("hadron", "color_charge", 0,
   ("Hangi birleşim doğada tek başına var olamaz?", ["u d (iki kuark)", "u ū", "u d s", "s s s"]),
   ("Which combination cannot exist on its own?", ["u d (two quarks)", "u ū", "u d s", "s s s"]))
_q("hadron", "eightfold_way", 2,
   ("Varlığı keşfinden önce öngörülen sss baryonu hangisidir?", ["Λ⁰", "Ξ⁻", "Ω⁻", "Δ⁺⁺"]),
   ("Which sss baryon was predicted before it was discovered?", ["Λ⁰", "Ξ⁻", "Ω⁻", "Δ⁺⁺"]))
_q("complex", "linac4", 1,
   ("Zincirin ilk hızlandırıcısı Linac4 hangi parçacığı hızlandırır?",
    ["Çıplak proton", "H⁻ iyonu", "Elektron", "Kurşun iyonu"]),
   ("Which particle does Linac4, the first accelerator in the chain, accelerate?",
    ["Bare protons", "H⁻ ions", "Electrons", "Lead ions"]))
_q("complex", "sps", 2,
   ("W ve Z bozonları 1983'te hangi CERN makinesinde keşfedildi?", ["PS", "LEP", "SPS", "LHC"]),
   ("At which CERN machine were the W and Z bosons discovered in 1983?", ["PS", "LEP", "SPS", "LHC"]))
_q("complex", "cern", 3,
   ("Türkiye CERN ile hangi statüde bağlıdır (2015'ten beri)?",
    ["Üye devlet", "Gözlemci", "İşbirliği anlaşması", "Ortak üye devlet"]),
   ("What is Türkiye's status at CERN (since 2015)?",
    ["Member State", "Observer", "Cooperation agreement", "Associate Member State"]))
_q("complex", "lhc", 1,
   ("LHC'nin Run 3 demet enerjisi (demet başına) nedir?", ["450 GeV", "6.8 TeV", "13.6 TeV", "100 TeV"]),
   ("What was the LHC's Run 3 beam energy (per beam)?", ["450 GeV", "6.8 TeV", "13.6 TeV", "100 TeV"]))
_q("ring", "dipole", 2,
   ("7 TeV'de LHC dipol mıknatıslarının alanı yaklaşık kaçtır?", ["0.5 T", "2 T", "8.33 T", "45 T"]),
   ("Roughly what field do the LHC dipoles reach at 7 TeV?", ["0.5 T", "2 T", "8.33 T", "45 T"]))
_q("ring", "superconductivity", 0,
   ("LHC mıknatısları hangi sıcaklıkta çalışır?", ["1.9 K", "77 K", "4 °C", "300 K"]),
   ("At what temperature do the LHC magnets operate?", ["1.9 K", "77 K", "4 °C", "300 K"]))
_q("ring", "synchrotron_radiation", 1,
   ("LHC neden elektron değil proton hızlandırır?",
    ["Protonlar daha ucuz", "Elektronlar çok daha fazla senkrotron ışınımı kaybeder", "Elektronlar kararsız",
     "Protonlar daha hafif"]),
   ("Why does the LHC accelerate protons rather than electrons?",
    ["Protons are cheaper", "Electrons lose far more synchrotron radiation", "Electrons are unstable",
     "Protons are lighter"]))
_q("ring", "pileup", 2,
   ("Run 3'te bir paket geçişinde ortalama kaç proton çarpışması olur?", ["1", "5", "50–60", "10 000"]),
   ("On average, how many proton collisions happen per bunch crossing in Run 3?", ["1", "5", "50–60", "10 000"]))
_q("detector", "ecal", 1,
   ("İzleyicide iz bırakmayan ama ECAL'de tüm enerjisini bırakan parçacık nedir?",
    ["Elektron", "Foton", "Müon", "Nötrino"]),
   ("Which particle leaves no track but deposits all its energy in the ECAL?",
    ["Electron", "Photon", "Muon", "Neutrino"]))
_q("detector", "met", 3,
   ("Nötrinolar dedektörde nasıl fark edilir?",
    ["Müon odacıklarında", "HCAL'de", "Piksel dedektöründe", "Kayıp enine momentum olarak"]),
   ("How are neutrinos noticed in a detector?",
    ["In the muon chambers", "In the HCAL", "In the pixel detector", "As missing transverse momentum"]))
_q("detector", "tracker", 0,
   ("Manyetik alanda daha kıvrık bir iz ne anlama gelir?",
    ["Daha düşük momentum", "Daha yüksek momentum", "Daha büyük kütle", "Yüksüz parçacık"]),
   ("What does a more curved track in a magnetic field mean?",
    ["Lower momentum", "Higher momentum", "Larger mass", "Neutral particle"]))
_q("detector", "trigger", 2,
   ("Saniyede 40 milyon paket geçişinden yaklaşık kaçı kaydedilir?", ["Tümü", "1 milyon", "Birkaç bin", "1"]),
   ("Of 40 million bunch crossings per second, roughly how many are recorded?",
    ["All", "1 million", "A few thousand", "1"]))
_q("higgs", "significance", 1,
   ("Parçacık fiziğinde 'keşif' için gereken anlamlılık nedir?", ["3σ", "5σ", "1σ", "%95"]),
   ("What significance is needed for a 'discovery' in particle physics?", ["3σ", "5σ", "1σ", "95%"]))
_q("higgs", "branching_ratio", 0,
   ("Higgs en sık hangi parçacık çiftine bozunur?", ["b b̄", "γ γ", "μ μ", "Z Z"]),
   ("Which pair does the Higgs decay to most often?", ["b b̄", "γ γ", "μ μ", "Z Z"]))
_q("higgs", "higgs_boson", 3,
   ("Higgs bozonunun keşfi hangi tarihte duyuruldu?",
    ["10 Eylül 2008", "13 Aralık 2011", "8 Ekim 2013", "4 Temmuz 2012"]),
   ("When was the discovery of the Higgs boson announced?",
    ["10 September 2008", "13 December 2011", "8 October 2013", "4 July 2012"]))
_q("feynman", "feynman_diagram", 1,
   ("Feynman diyagramında geriye bakan oklu fermiyon çizgisi neyi gösterir?",
    ["Sanal foton", "Karşıt parçacık", "Gluon", "Zamanda yolculuk"]),
   ("In a Feynman diagram, what does a fermion line with a backwards arrow show?",
    ["A virtual photon", "An antiparticle", "A gluon", "Time travel"]))
_q("feynman", "ggf", 0,
   ("LHC'de Higgs çoğunlukla nasıl üretilir?",
    ["Gluon füzyonu (top döngüsü)", "e⁺e⁻ yok oluşu", "Beta bozunması", "Compton saçılması"]),
   ("How is the Higgs mostly produced at the LHC?",
    ["Gluon fusion (top loop)", "e⁺e⁻ annihilation", "Beta decay", "Compton scattering"]))
_q("decay", "time_dilation", 2,
   ("Kozmik müonlar neden yere ulaşabilir?",
    ["Kararlı oldukları için", "Atmosfer onları hızlandırdığı için", "Zaman genişlemesi sayesinde",
     "Işıktan hızlı gittikleri için"]),
   ("Why can cosmic muons reach the ground?",
    ["They are stable", "The atmosphere speeds them up", "Thanks to time dilation", "They move faster than light"]))
_q("decay", "btag", 1,
   ("b jetleri nasıl tanınır?",
    ["Müon odacıklarıyla", "Birkaç mm ötedeki ikincil tepe noktasıyla", "Çok büyük MET ile", "HCAL rengiyle"]),
   ("How are b jets recognised?",
    ["With the muon chambers", "By a secondary vertex a few mm away", "By very large MET", "By the HCAL colour"]))

# ---------------------------------------------------------------- v0.0.2 modules
_q("qcd", "pdf", 1,
   ("Protonun içinde momentumun yaklaşık ne kadarını gluonlar taşır?", ["%5", "~%45", "%90", "Hiç"]),
   ("Roughly how much of the proton's momentum do gluons carry?", ["5%", "~45%", "90%", "None"]))
_q("qcd", "parton_luminosity", 2,
   ("13.6 TeV'lik bir çarpışmada gerçekten çarpışan enerji neden çoğu zaman çok daha küçüktür?",
    ["Protonlar yavaşlar", "Mıknatıslar zayıflar", "Partonlar momentumun yalnızca bir kesrini taşır",
     "Detektör enerjiyi kaybeder"]),
   ("Why is the energy that really collides in a 13.6 TeV collision usually much smaller?",
    ["The protons slow down", "The magnets weaken", "Partons carry only a fraction of the momentum",
     "The detector loses energy"]))
_q("qcd", "alpha_s_running", 0,
   ("Güçlü bağlaşım αs yüksek enerjide ne olur?", ["Küçülür (asimptotik özgürlük)", "Büyür", "Sabit kalır",
                                                    "Sıfır olur"]),
   ("What happens to the strong coupling αs at high energy?", ["It shrinks (asymptotic freedom)", "It grows",
                                                                "It stays constant", "It becomes zero"]))
_q("cp", "sakharov", 3,
   ("Evrende madde fazlalığı için Sakharov'un koşullarından biri hangisidir?",
    ["Işık hızının değişmesi", "Kütleçekiminin yokluğu", "Nötrinoların kütlesizliği", "CP ihlali"]),
   ("Which of these is one of Sakharov's conditions for a matter excess in the universe?",
    ["A changing speed of light", "No gravity", "Massless neutrinos", "CP violation"]))
_q("cp", "b_mixing", 1,
   ("Hangi mezon saniyede trilyonlarca kez karşıt parçacığına dönüşür?", ["π⁰", "B⁰ₛ", "K⁺", "J/ψ"]),
   ("Which meson turns into its antiparticle trillions of times a second?", ["π⁰", "B⁰ₛ", "K⁺", "J/ψ"]))
_q("cp", "ckm", 2,
   ("Kuark türleri arasındaki karışımı hangi matris tanımlar?", ["PMNS", "Pauli", "CKM", "Dirac"]),
   ("Which matrix describes the mixing between quark flavours?", ["PMNS", "Pauli", "CKM", "Dirac"]))
_q("neutrino", "neutrino_oscillation", 0,
   ("Nötrino salınımı neyi kanıtlar?", ["Nötrinoların kütlesi vardır", "Nötrinolar ışıktan hızlıdır",
                                       "Nötrinolar elektrik yüklüdür", "Güneş sönmektedir"]),
   ("What does neutrino oscillation prove?", ["Neutrinos have mass", "Neutrinos are faster than light",
                                               "Neutrinos are electrically charged", "The Sun is going out"]))
_q("neutrino", "neutrino_oscillation", 2,
   ("Bir salınım deneyinde hangi oran belirleyicidir?", ["E × L", "E²", "L / E", "L²"]),
   ("Which ratio matters in an oscillation experiment?", ["E × L", "E²", "L / E", "L²"]))
_q("neutrino", "pmns", 1,
   ("Nötrino türleri ile kütle durumları arasındaki karışımı hangi matris tanımlar?",
    ["CKM", "PMNS", "Lorentz", "Higgs"]),
   ("Which matrix describes the mixing between neutrino flavours and mass states?",
    ["CKM", "PMNS", "Lorentz", "Higgs"]))
_q("future", "hl_lhc", 3,
   ("HL-LHC, LHC'nin şimdiye kadar topladığı verinin yaklaşık kaç katını hedefler?",
    ["Yarısı", "Aynısı", "2 katı", "~5–6 katı (3000 fb⁻¹)"]),
   ("Roughly how many times the LHC's data so far does the HL-LHC aim for?",
    ["Half", "The same", "Twice", "~5–6 times (3000 fb⁻¹)"]))
_q("future", "fcc_ee", 0,
   ("FCC-ee'de elektronlar neden dev bir halkaya ihtiyaç duyar?",
    ["Sinkrotron ışınımı kaybı yarıçapla azalır", "Daha çok dedektör sığar", "Göl suyu soğutur",
     "Elektronlar ağırdır"]),
   ("Why do electrons need a huge ring in FCC-ee?",
    ["Synchrotron loss falls with the radius", "More detectors fit", "The lake water cools it",
     "Electrons are heavy"]))
_q("future", "nb3sn", 2,
   ("FCC-hh'nin ~14 T mıknatısları için hangi süperiletken öne çıkıyor?", ["Bakır", "NbTi", "Nb₃Sn", "Alüminyum"]),
   ("Which superconductor is the leading choice for FCC-hh's ~14 T magnets?",
    ["Copper", "NbTi", "Nb₃Sn", "Aluminium"]))

_q("lab", "cls", 1,
   ("CLs yöntemi p(s+b)'yi neye böler?", ["p(b)'ye", "1 − p(b)'ye", "√b'ye", "Işınlığa"]),
   ("What does the CLs method divide p(s+b) by?", ["p(b)", "1 − p(b)", "√b", "The luminosity"]))
_q("lab", "profile_likelihood", 2,
   ("Profil olabilirlik taramasında %68 aralığı −2 Δ ln L'nin hangi değeriyle okunur?", ["0.5", "2", "1", "3.84"]),
   ("In a profile likelihood scan, which value of −2 Δ ln L gives the 68 % interval?", ["0.5", "2", "1", "3.84"]))
_q("lab", "asimov", 0,
   ("Beklenen anlamlılık hangi veriyle tek hesapta bulunur?", ["Asimov verisi", "Gerçek veri", "Kontrol bölgesi",
                                                              "Kozmik ışın verisi"]),
   ("Which data give the expected significance in a single calculation?", ["Asimov data", "The real data",
                                                                          "A control region", "Cosmic-ray data"]))

# a couple of concept keys above are diagram keys; map them to glossary entries
for q in Q:
    if q["concept"] == "ggf":
        q["concept"] = "higgs_boson"


def topics():
    seen = []
    for q in Q:
        if q["topic"] not in seen:
            seen.append(q["topic"])
    return seen
