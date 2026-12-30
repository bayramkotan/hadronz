"""Lesson steps and glossary entries for the Statistics Lab (v0.0.3)."""
from .concepts import _c
from .lessons import _s

P = "lab"
_s(P, "model", {"mode": "model"}, ["likelihood", "histfactory", "background"],
   ("Bir analizin kalbi: olabilirlik",
    "Her LHC sonucu bir [[likelihood|olabilirlik fonksiyonundan]] çıkar: her bölmede gözlenen olay sayısı, "
    "beklenen sinyal + arka plan ile Poisson dağılımına uyar. Sinyalin büyüklüğü μ ile (sinyal gücü) çarpılır; "
    "μ = 0 yalnız arka plan, μ = 1 Standart Model tahminidir. ATLAS ve CMS bu modeli [[histfactory|HistFactory]] "
    "biçiminde yazar. Lab, aynı biçimi pyhf ile çalıştırır: solda kanalların yığılmış şablonları ve veri."),
   ("The heart of an analysis: the likelihood",
    "Every LHC result comes from a [[likelihood|likelihood function]]: the number of events seen in each bin "
    "follows a Poisson distribution around the expected signal + background. The signal is scaled by μ (the "
    "signal strength); μ = 0 is background only, μ = 1 the Standard Model prediction. ATLAS and CMS write this "
    "model in the [[histfactory|HistFactory]] form. The Lab runs the same form with pyhf: on the left, the "
    "channels' stacked templates and the data."))
_s(P, "fit", {"mode": "pulls"}, ["nuisance_parameter", "pull"],
   ("Uydurma ve rahatsız edici parametreler",
    "Işınlık, enerji ölçeği, arka plan normalizasyonu… her belirsizlik modele bir [[nuisance_parameter|rahatsız "
    "edici parametre]] olarak girer ve bir Gauss kısıtı taşır. MINUIT olabilirliği μ ve bütün bu parametreler "
    "üzerinden en büyük yapar. [[pull|Çekiş]] grafiği her parametrenin ön tahminden kaç σ uzaklaştığını ve "
    "verinin onu ne kadar daralttığını gösterir; sağda parametrelerin korelasyonları."),
   ("The fit and nuisance parameters",
    "Luminosity, energy scale, background normalisation… every uncertainty enters the model as a "
    "[[nuisance_parameter|nuisance parameter]] with a Gaussian constraint. MINUIT maximises the likelihood over μ "
    "and all of these parameters. The [[pull|pull]] plot shows how many σ each parameter moved from its prior "
    "and how much the data narrowed it; on the right, the correlations between parameters."))
_s(P, "discovery", {"mode": "scan"}, ["profile_likelihood", "significance", "asimov"],
   ("Keşif: q₀ ve 5σ",
    "[[profile_likelihood|Profil olabilirlik oranı]] λ(μ), μ sabitken en iyi uyumu serbest en iyi uyuma oranlar. "
    "−2 ln λ eğrisinin 1 ve 3.84 seviyelerini kestiği yerler %68 ve %95 aralıklarıdır. μ = 0'daki değer q₀'dır: "
    "Wilks teoremine göre Z ≈ √q₀ ve 5σ (p₀ < 2.9 × 10⁻⁷) [[significance|keşif]] eşiğidir. Beklenen anlamlılık "
    "tek bir yapay veri kümesiyle, [[asimov|Asimov]] verisiyle hesaplanır."),
   ("Discovery: q₀ and 5σ",
    "The [[profile_likelihood|profile likelihood ratio]] λ(μ) compares the best fit at fixed μ with the best fit "
    "overall. Where the −2 ln λ curve crosses 1 and 3.84 gives the 68 % and 95 % intervals. Its value at μ = 0 "
    "is q₀: by Wilks' theorem Z ≈ √q₀, and 5σ (p₀ < 2.9 × 10⁻⁷) is the [[significance|discovery]] threshold. "
    "The expected significance is computed with a single artificial data set, the [[asimov|Asimov]] data."))
_s(P, "limit", {"mode": "limit"}, ["cls", "asimov"],
   ("Bir şey bulunamazsa: CLs üst limiti",
    "Sinyal yoksa soru tersine döner: hangi μ değerleri dışlanabilir? [[cls|CLs]] yöntemi p(s+b)'yi 1 − p(b)'ye "
    "böler; böylece deneyin duyarlı olmadığı bölgede yanlışlıkla dışlama yapılmaz. CLs = 0.05'i kestiği μ, %95 "
    "güvenle üst limittir. Yeşil ve sarı 'Brezilya' bantları, sinyal yokken beklenen limitin ±1σ ve ±2σ "
    "dağılımıdır; gözlenen çizgi banttan çıkıyorsa veride beklenmedik bir şey var demektir."),
   ("When nothing is found: the CLs upper limit",
    "If there is no signal, the question turns around: which values of μ can be excluded? The [[cls|CLs]] method "
    "divides p(s+b) by 1 − p(b), so the experiment does not exclude by accident where it has no sensitivity. The "
    "μ where CLs crosses 0.05 is the 95 % CL upper limit. The green and yellow 'Brazil' bands are the ±1σ and ±2σ "
    "spread of the limit expected without signal; an observed line outside them means something unexpected in "
    "the data."))
_s(P, "impacts", {"mode": "impacts"}, ["impact", "nuisance_parameter"],
   ("Hangi belirsizlik önemli? Etki sıralaması",
    "Her rahatsız edici parametre uydurmadan sonraki değerinin ±1σ'sına sabitlenir ve μ yeniden uydurulur: μ̂'nin "
    "kayması o belirsizliğin [[impact|etkisidir]]. Açık çubuklar ön tahmin (±1σ önsel), koyu çubuklar uydurma "
    "sonrası etkidir. Yayınlarda bu sıralama en üstteki birkaç belirsizliği gösterir ve bir sonraki ölçümde neyin "
    "iyileştirilmesi gerektiğini söyler. Kendi senaryonuzu Dosya menüsünden ya da `hadronz lab run` ile çalıştırın."),
   ("Which uncertainty matters? The impact ranking",
    "Each nuisance parameter is fixed at its post-fit value ±1σ and μ is fitted again: the shift of μ̂ is that "
    "uncertainty's [[impact|impact]]. Light bars are pre-fit (±1σ prior), dark bars post-fit. Publications show "
    "the top of this ranking, which says what must improve for the next measurement. Run your own scenario from "
    "the file button or with `hadronz lab run`."))

_c("likelihood",
   ("Olabilirlik fonksiyonu",
    "Bir modelin parametreleri verildiğinde gözlenen verinin olasılığı, parametrelerin fonksiyonu olarak "
    "okunur: L(μ, θ). Sayım deneylerinde her bölme için Poisson olasılıklarının çarpımı ile belirsizlikleri "
    "temsil eden kısıt terimlerinin çarpımıdır. Parametre tahmini, hipotez testi ve aralıklar hep L'den çıkar.",
    "Bir modelin, gördüğümüz veriyi ne kadar iyi açıkladığını ölçen fonksiyon."),
   ("Likelihood function",
    "The probability of the observed data given a model's parameters, read as a function of the parameters: "
    "L(μ, θ). In counting experiments it is the product of the Poisson probabilities of all bins and the "
    "constraint terms that represent the uncertainties. Parameter estimates, hypothesis tests and intervals all "
    "come from L.",
    "A function that measures how well a model explains the data we saw."),
   see=["histfactory", "profile_likelihood", "nuisance_parameter"])
_c("histfactory",
   ("HistFactory",
    "Bölmelenmiş olabilirlik modellerini kanallar, örnekler (sinyal, arka planlar) ve değiştiricilerle "
    "(normfactor, normsys, histosys, shapesys, staterror, lumi) tanımlayan standart. ATLAS analizlerinin çoğu bu "
    "biçimdedir ve tam olabilirlikler JSON olarak HEPData'da yayımlanır; pyhf bu JSON'u doğrudan çalıştırır.",
    "Fizikçilerin analiz modellerini aynı dilde yazmasını sağlayan ortak biçim."),
   ("HistFactory",
    "A standard for binned likelihood models built from channels, samples (signal, backgrounds) and modifiers "
    "(normfactor, normsys, histosys, shapesys, staterror, lumi). Most ATLAS analyses use it, and full likelihoods "
    "are published as JSON on HEPData; pyhf runs that JSON directly.",
    "A common format so physicists write their analysis models in the same language."),
   see=["likelihood", "nuisance_parameter"])
_c("nuisance_parameter",
   ("Rahatsız edici parametre",
    "Ölçmek istemediğimiz ama sonucu etkileyen bir büyüklük: ışınlık, enerji ölçeği, arka plan miktarı, "
    "teorik belirsizlik. Modele bir kısıtla (çoğu zaman Gauss) girer ve uydurmada μ ile birlikte serbest "
    "bırakılır; böylece belirsizliği sonuca otomatik yansır.",
    "Asıl merak etmediğimiz ama sonucu bulanıklaştıran her belirsizlik."),
   ("Nuisance parameter",
    "A quantity we do not want to measure but that affects the result: luminosity, energy scale, background "
    "amount, theory uncertainty. It enters the model with a constraint (usually Gaussian) and floats in the fit "
    "together with μ, so its uncertainty carries into the result automatically.",
    "Any uncertainty we are not after but that blurs the result."),
   see=["pull", "impact", "likelihood"])
_c("profile_likelihood",
   ("Profil olabilirlik oranı",
    "λ(μ) = L(μ, θ̂̂) / L(μ̂, θ̂): μ sabitken rahatsız edici parametreler üzerinden en büyük olabilirliğin, her şey "
    "serbestken en büyük olabilirliğe oranı. −2 ln λ, Wilks teoremine göre büyük örneklerde χ² gibi dağılır; "
    "keşif (q₀) ve limit (q̃μ) test istatistikleri bundan kurulur.",
    "Bir μ değerinin en iyi uyuma göre ne kadar kötü olduğunu ölçen oran."),
   ("Profile likelihood ratio",
    "λ(μ) = L(μ, θ̂̂) / L(μ̂, θ̂): the likelihood maximised over the nuisance parameters at fixed μ, divided by the "
    "likelihood maximised over everything. By Wilks' theorem −2 ln λ is χ²-distributed for large samples; the "
    "discovery (q₀) and limit (q̃μ) test statistics are built from it.",
    "A ratio saying how much worse a value of μ fits than the best fit."),
   see=["likelihood", "significance", "cls"])
_c("cls",
   ("CLs yöntemi",
    "Üst limitler için kullanılan oran: CLs = p(s+b) / (1 − p(b)). Yalnız p(s+b) kullanmak, deneyin duyarlı "
    "olmadığı sinyalleri de şans eseri dışlayabilir; CLs bu durumu önler. LEP'te Higgs aramalarında geliştirildi, "
    "bugün LHC'de standarttır. CLs < 0.05 olan μ değerleri %95 güvenle dışlanır.",
    "Bir sinyalin var olmadığını ne kadar güvenle söyleyebileceğimizi ölçen yöntem."),
   ("CLs method",
    "The ratio used for upper limits: CLs = p(s+b) / (1 − p(b)). Using p(s+b) alone could exclude by chance "
    "signals the experiment is not sensitive to; CLs prevents that. It was developed for the Higgs searches at LEP "
    "and is the standard at the LHC today. Values of μ with CLs < 0.05 are excluded at 95 % CL.",
    "A method measuring how confidently we can say a signal is not there."),
   see=["profile_likelihood", "asimov"])
_c("asimov",
   ("Asimov veri kümesi",
    "Her bölmede gözlenen sayının tam beklenen değere eşit olduğu yapay veri. Bu tek veri kümesiyle hesaplanan "
    "test istatistiği, çok sayıda yapay deneyin medyanını verir (Cowan, Cranmer, Gross, Vitells 2011). Adını "
    "Isaac Asimov'un, tek bir 'temsilci seçmen'in sonucu belirlediği öyküsünden alır.",
    "Gürültüsüz, tam ortalama bir yapay veri; beklenen sonucu tek hesapta verir."),
   ("Asimov data set",
    "Artificial data in which the count in every bin equals its expected value exactly. A test statistic "
    "computed on this single data set gives the median over many pseudo-experiments (Cowan, Cranmer, Gross, "
    "Vitells 2011). It is named after Isaac Asimov's story in which one 'representative voter' decides an "
    "election.",
    "Noise-free, exactly average artificial data that gives the expected result in one calculation."),
   see=["significance", "cls"])
_c("pull",
   ("Çekiş (pull)",
    "Bir rahatsız edici parametrenin uydurma sonrası değerinin ön değerinden farkının, önsel belirsizliğe "
    "oranı: (θ̂ − θ₀)/Δθ. Hata çubuğu 1'den küçükse veri o belirsizliği daraltmıştır. Büyük çekişler modelin "
    "veriyle gerilim içinde olduğunu gösterir ve analizlerde dikkatle incelenir.",
    "Bir belirsizliğin, veriye uymak için ne kadar oynatılması gerektiği."),
   ("Pull",
    "The difference between a nuisance parameter's post-fit value and its prior value, divided by the prior "
    "uncertainty: (θ̂ − θ₀)/Δθ. An error bar smaller than 1 means the data narrowed that uncertainty. Large pulls "
    "show tension between the model and the data and are examined closely in analyses.",
    "How far an uncertainty had to be moved to fit the data."),
   see=["nuisance_parameter", "impact"])
_c("impact",
   ("Etki (impact)",
    "Bir rahatsız edici parametre ±1σ'ya sabitlenip uydurma tekrarlandığında sinyal gücü μ̂'nin kayması. "
    "Parametreler etkilerine göre sıralanır; en üsttekiler ölçümün en büyük belirsizlik kaynaklarıdır.",
    "Her belirsizliğin sonucu ne kadar oynattığı."),
   ("Impact",
    "The shift of the signal strength μ̂ when a nuisance parameter is fixed at ±1σ and the fit is repeated. "
    "Parameters are ranked by impact; the top ones are the measurement's largest sources of uncertainty.",
    "How much each uncertainty moves the result."),
   see=["nuisance_parameter", "pull"])
