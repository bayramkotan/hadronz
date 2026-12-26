"""Interface strings in Arabic, Persian and Chinese (key|text per line). Missing keys fall back to English."""

AR = r"""
app_tagline|فيزياء الجسيمات · سيرن · مصادم الهادرونات
page_sm|النموذج القياسي
page_hadron|ورشة الهادرونات
page_complex|مجمّع سيرن
page_ring|حلقة المصادم
page_detector|التصادم والكاشف
page_higgs|اكتشاف بوزون هيغز
page_feynman|مخططات فاينمان
page_decay|الاضمحلال والزمن
page_glossary|المسرد
page_quiz|اختبار
page_qcd|الكروموديناميكا والبروتون
page_cp|المادة والمادة المضادة
page_neutrino|تذبذب النيوترينو
page_future|HL-LHC وFCC
sub_sm|17 جسيمًا أوليًا وسلّم الكتل والمادة المضادة
sub_hadron|اجمع الكواركات ووازن الشحنة اللونية واعثر على هادرونك
sub_complex|رحلة بروتون من قارورة هيدروجين حتى 6.8 تيرا إلكترون فولت
sub_ring|المغانط والحزم واللمعانية وإشعاع السنكروترون
sub_detector|أحداث في كواشف شبيهة بـ CMS وATLAS وALICE وLHCb
sub_higgs|تظهر الحدبة مع ازدياد بيانات 2011–2012
sub_feynman|اللغة المصوّرة للتفاعلات
sub_decay|الأعمار وتمدد الزمن وسلاسل الاضمحلال
sub_glossary|كل مفهوم في التطبيق مع شرح مبسّط
sub_quiz|اختبر ما تعلّمته
sub_qcd|البارتونات ودوال التوزيع والطاقة التي تتصادم فعلًا وαs المتغيّرة
sub_cp|انتهاك CP وتذبذب ميزونات B وsin 2β ومثلث CKM
sub_neutrino|ثلاث نكهات ومزج PMNS ومسافات التجارب الحقيقية
sub_future|المصادمات القادمة بالحاسبات نفسها
module|الوحدة
learn|تعلّم
guide|الدليل
step_of|الخطوة {i} / {n}
concepts_here|مفاهيم هذه الخطوة
concept|مفهوم
explain_simply|اشرح ببساطة
open_in_glossary|افتح في المسرد
play|تشغيل
pause|إيقاف مؤقت
prev_step|الخطوة السابقة
next_step|الخطوة التالية
first_step|الخطوة الأولى
last_step|الخطوة الأخيرة
speed|السرعة
auto_advance|التقدّم التلقائي بين الخطوات
status_ready|جاهز
m_file|&ملف
m_view|&عرض
m_play|ت&شغيل
m_modules|ال&وحدات
m_learn|ت&علّم
m_help|م&ساعدة
a_export_png|حفظ العرض كصورة PNG…
a_export_event|تصدير الحدث بصيغة JSON…
a_settings|الإعدادات…
a_quit|خروج
a_theme|السمة
a_language|اللغة
a_bigger|تكبير النص
a_smaller|تصغير النص
a_reset_size|إعادة حجم النص
a_guide_panel|لوحة الدليل
a_fullscreen|ملء الشاشة
a_glossary|المسرد
a_quiz|اختبار
a_simple_first|اشرح المفاهيم ببساطة أولًا
a_shortcuts|اختصارات لوحة المفاتيح
a_check_updates|البحث عن تحديثات…
a_release_notes|ملاحظات الإصدار
a_report|الإبلاغ عن مشكلة
a_about|عن hadronz
a_website|صفحة المشروع
a_sources|مصادر البيانات
a_open_session|فتح جلسة…
a_save_session|حفظ الجلسة…
a_pdf_report|تقرير الدرس (PDF)…
a_web|النسخة الإلكترونية
theme_observatory|المرصد
theme_aurora|الشفق
theme_bubble|غرفة الفقاعات
theme_paper|دفتر المختبر
theme_contrast|تباين عالٍ
settings|الإعدادات
s_general|عام
s_appearance|المظهر
s_simulation|المحاكاة
s_learning|التعلّم
s_updates|التحديثات
s_language|لغة الواجهة
s_start_page|البدء بالوحدة
s_restore|البدء بآخر وحدة مفتوحة
s_theme|السمة
s_text_size|حجم النص
s_ui_font|خط الواجهة
s_font_bundled|Inter (مضمّن)
s_font_system|خط النظام
s_anim|سرعة الحركة
s_detector|الكاشف الافتراضي
s_pileup|التراكم الافتراضي (تصادمات إضافية)
s_bfield|معامل المجال المغناطيسي
s_fisheye|تكبير المنطقة الداخلية في عرض الأحداث
s_simple_first|فتح بطاقات المفاهيم بلغة مبسّطة
s_auto|التقدّم التلقائي أثناء التشغيل
s_step_secs|مدة الخطوة (ث)
s_check_start|البحث عن تحديثات عند البدء (مرة يوميًا)
ok|موافق
cancel|إلغاء
apply|تطبيق
close|إغلاق
reset_defaults|استعادة الافتراضيات
upd_title|التحديثات
upd_checking|جارٍ فحص PyPI…
upd_latest|لديك أحدث إصدار ({v}).
upd_new|يتوفر إصدار جديد: {new} (لديك {cur}).
upd_fail|تعذّر الفحص: {e}
upd_install|حدّث الآن
upd_cmd|من سطر الأوامر: {cmd}
upd_done|تم التحديث. أعد تشغيل hadronz لتطبيق التغييرات.
upd_frozen|هذه نسخة محمولة. نزّل الإصدار الجديد من صفحة الإصدارات على GitHub.
about_text|تطبيق تعليمي يعلّم فيزياء الجسيمات وسيرن ومصادم الهادرونات الكبير عبر المحاكاة.
about_data|بيانات الجسيمات: PDG 2024. قيم المسرّعات والكواشف: منشورات سيرن وATLAS وCMS. مولّد الأحداث وبيانات هيغز نماذج تعليمية مبسّطة.
about_fonts|الخطوط: Inter وSpace Grotesk وJetBrains Mono (SIL OFL 1.1).
shortcuts|اختصارات لوحة المفاتيح
sc_play|تشغيل / إيقاف مؤقت
sc_steps|الخطوة السابقة / التالية
sc_ends|الخطوة الأولى / الأخيرة
sc_modules|التنقّل بين الوحدات
sc_new_event|حدث جديد (الكاشف)
sc_glossary|المسرد
sc_size|حجم النص
sc_full|ملء الشاشة
saved_to|تم الحفظ: {p}
mass|الكتلة
charge|الشحنة
spin|اللف المغزلي
lifetime|العمر
width|العرض
generation_n|الجيل {n}
decays|الاضمحلالات
stable|مستقر
discovered|الاكتشاف
quark_content|المحتوى الكواركي
forces_felt|القوى التي يتأثر بها
f_strong|القوية
f_em|الكهرومغناطيسية
f_weak|الضعيفة
f_higgs|هيغز
k_quark|كوارك
k_lepton|لبتون
k_gauge|بوزون معياري
k_scalar|بوزون عددي
k_meson|ميزون
k_baryon|باريون
show_anti|الجسيمات المضادة
view_grid|جدول
view_ladder|سلّم الكتل
band_quarks|الكواركات
band_leptons|اللبتونات
hadrons_strip|الهادرونات
fermions|الفرميونات · المادة
bosons|البوزونات · القوة
gen_label|الجيل {n}
massless|عديم الكتلة
nu_mass_note|< 0.8 إلكترون فولت (حدّ أعلى)
add_quark|أضف كواركًا
add_antiquark|أضف كواركًا مضادًا
clear|مسح
undo|تراجع
baryon_number|العدد الباريوني
strangeness|الغرابة
charmness|السحر
bottomness|القاعية
colour_ok|عديم اللون (أبيض) — يمكن أن يوجد في الطبيعة
colour_bad|اللون غير متوازن — لا يمكن أن يوجد منفردًا
need_more|يلزم كواركان على الأقل
match|الهادرون المطابق
no_match|هذا التركيب ليس في الجدول — لكنه قد يتّبع القواعد
exotic_note|هادرون غريب (رباعي / خماسي الكواركات)
binding_mass|مجموع كتل الكواركات
hadron_mass|كتلة الهادرون
from_binding|من طاقة الربط (الغلوونات)
kinetic|الطاقة الحركية
speed_c|السرعة (% من c)
momentum|الزخم
behind_light|التأخّر عن الضوء
moon_race|التأخّر في سباق إلى القمر
rev_freq|تردد الدوران
dipole_field|مجال ثنائي القطب
size_m|الحجم
since|منذ
circumference|المحيط
length|الطول
stage|المرحلة
timeline|الخط الزمني
now|الآن
m_source|مصدر H⁻
m_north|المنطقة الشمالية
ramp_time|زمن التسريع
beam_energy|طاقة الحزمة
dipole_current|التيار
rev_per_s|دورات / ث
stored_energy|الطاقة / حزمة
sync_loss|الفقد / دورة
protons_bunch|بروتونات / عنقود
n_bunches|العناقيد
emittance|الانبعاثية المعيارية ε (ميكرومتر)
crossing_angle|زاوية التقاطع (ميكرو راديان)
lumi|اللمعانية
pileup|التراكم μ
beam_size|حجم الحزمة (نقطة التصادم)
rates|المنتَج في الثانية
per_hour|في الساعة
view_ring|الحلقة
view_dipole|مقطع ثنائي القطب
view_lumi|اللمعانية
view_sync|إشعاع السنكروترون
proton|بروتون
electron|إلكترون
arc|قوس
beam1|الحزمة 1 (مع عقارب الساعة)
beam2|الحزمة 2 (عكس عقارب الساعة)
rf_label|تجاويف الترددات الراديوية
dump_label|تفريغ الحزمة
cleaning|تنظيف الحزمة
lep_note|LEP إلكترونات 104.5 غيغا
lhc_note|LHC بروتونات 6.8 تيرا
energy_gev|الطاقة (GeV)
loss_ev|الفقد في الدورة (eV)
helium|هيليوم فائق الميوعة، 1.9 كلفن
coil|ملف NbTi
yoke|نير حديدي
beam_pipe|أنبوب الحزمة
field_lines|المجال
process|العملية
detector|الكاشف
new_event|حدث جديد
seed|البذرة
pileup_n|التراكم
b_field|المجال B
view_xy|عرض مستعرض (x–y)
view_rz|عرض طولي (r–z)
view_lego|خريطة الطاقة η–φ
reco_objects|الأجسام المعاد بناؤها
masses|الكتل
rare_one_in|≈ واحد من كل {n} تصادم
xs|المقطع العرضي
tracks|المسارات
obj_e|إلكترون
obj_mu|ميون
obj_gamma|فوتون
obj_jet|نفاثة
obj_bjet|نفاثة b
fisheye|مكبّر
legend|المفتاح
l_e|إلكترون
l_mu|ميون
l_gamma|فوتون
l_had|هادرون
l_pu|تراكم
trigger_accept|المُطلِق: قبول
trigger_reject|المُطلِق: رفض
p_ttbar|t t̄ (شبه لبتوني)
p_dijet|نفاثتان (QCD)
p_minbias|انحياز أدنى
geo_cms|شبيه CMS (3.8 تسلا)
geo_atlas|شبيه ATLAS (2 تسلا)
geo_alice|شبيه ALICE (0.5 تسلا، TPC)
geo_lhcb|شبيه LHCb (أمامي)
layer_beampipe|أنبوب الحزمة
layer_pixel|بكسل
layer_strip|شرائح سيليكون
layer_solenoid|ملف لولبي
layer_muon|غرف الميونات
forward_note|LHCb مطياف أمامي (2 < η < 5): عرض z–x، تنحني المسارات في ثنائي القطب.
vertex_zoom|مكبّر الرؤوس
secondary_vtx|● رأس ثانوي (b)
drag_hint|اسحب: تدوير · العجلة: تكبير
jet_members|جسيمات النفاثة
particles_n|جسيمات
displacement|الإزاحة
jet_note|في نفاثات b تبدأ الجسيمات على بعد بضعة مليمترات من الرأس الأساسي.
channel|القناة
int_lumi|اللمعانية المتكاملة
events|الأحداث
events_per_bin|أحداث / {w} GeV
local_sig|الدلالة المحلية
combined_sig|مجتمعة (γγ + 4ℓ)
all_channels|كل القنوات
mass_fit|كتلة هيغز (ملاءمة)
excess|الفائض
bg_fit|ملاءمة الخلفية
bg_pred|الخلفية (محاكاة)
data|بيانات
signal_model|إشارة + خلفية
discovery|اكتشاف
evidence|دليل
p0_title|p₀ المحلي
show_signal|إظهار نموذج الإشارة
milestone_2011|نهاية 2011 · 7 TeV
milestone_2012_july|4 يوليو 2012 · 7+8 TeV
milestone_2012_end|نهاية 2012 · 8 TeV
milestone_run2|نهاية Run 2 · 13 TeV
toy_note|نموذج مبسّط: العوائد والخلفية مضبوطة على تجربة واحدة في 2012.
br_title|نسب تفرّع هيغز (m = 125 GeV)
lumi_slider|البيانات
diagram|المخطط
time_arrow|الزمن ←
vertices|الرؤوس
force|القوة
order|رتبة الاقتران
animate_flow|تحريك التدفق
line_fermion|فرميون
line_antifermion|فرميون مضاد
line_photon|فوتون
line_gluon|غلوون
line_higgs|هيغز
particle|الجسيم
momentum_gev|الزخم (GeV)
energy_cosmic|طاقة الميون (GeV)
survivors|الباقية
expected|المتوقع
half_life|عمر النصف
decay_len|طول الاضمحلال
lab_lifetime|العمر في المختبر
altitude|الارتفاع
ground|الأرض
without_rel|الواصلة إلى الأرض دون النسبية
with_rel|الواصلة إلى الأرض مع النسبية
restart|إعادة البدء
mode_curve|قانون الاضمحلال
mode_cosmic|الميونات الكونية
mode_length|طول الاضمحلال
mode_ladder|سلّم الأعمار
mode_chain|سلسلة الاضمحلال
scale_hint|المقياس: طبقات الكاشف
chain_total|الاحتمال الكلي للسلسلة
search|بحث…
n_concepts|{n} مفهومًا
quiz_q|السؤال {i} / {n}
quiz_check|أجب
quiz_next|السؤال التالي
quiz_right|صحيح!
quiz_wrong|خطأ — الإجابة الصحيحة: {a}
quiz_score|النتيجة: {s} / {n}
quiz_done|انتهى! {s} / {n} صحيحة.
quiz_again|ابدأ من جديد
quiz_topic|الموضوع
quiz_all|الكل
learn_more|المزيد: {t}
beam_protons|البروتونات
beam_ions|أيونات الرصاص
ion_word|نواة
qcd_proton|داخل البروتون
qcd_pdf|دوال التوزيع
qcd_shat|الطاقة الفعلية √ŝ
qcd_lumi|لمعانية البارتونات
qcd_alphas|αs المتغيّرة
valence|التكافؤ
gluons|الغلوونات
sea_pairs|أزواج البحر
sea_quarks|كواركات البحر
momentum_share|حصص الزخم
parton_collisions|تصادمات غلوون–غلوون (نسبية)
frac_above|ذات √ŝ > {m}
median_shat|وسيط √ŝ
confinement_zone|منطقة الحبس
asymptotic_freedom|الحرية المقاربة
lumi_ratio|نسبة لمعانية gg / 13.6 TeV
ratio_text|نسبة الإنتاج {e} TeV / 13.6 TeV
alpha_s_label|αs (عند المقياس)
gluon_share|حصة الغلوونات من الزخم
sqrt_s_label|طاقة تصادم البروتونات √s
resolution_q|الدقة Q
cp_universe|الكون
cp_mixing|التذبذب
cp_asym|عدم تناظر CP
cp_ckm|مثلث CKM
early_universe|بعد الانفجار العظيم مباشرة
today|اليوم
matter_left|لم يبقَ إلا المادة
asym_ratio|1 000 000 001 كوارك : 1 000 000 000 كوارك مضاد
matter|مادة
antimatter_word|مادة مضادة
unmixed|ما يزال B
mixed|أصبح B̄
osc_period|دورة التذبذب
ckm_caption|مثلث الأحادية: شرط أحادية لمصفوفة CKM. تُقاس أضلاعه وزواياه في اضمحلالات مختلفة، وكلها تلتقي في المثلث نفسه.
time_speed|سرعة الزمن
nu_solar|مشكلة الشمس
nu_osc|التذبذب
nu_order|ترتيب الكتل
antineutrino|نيوترينو مضاد
exp_superk|Super-K (قطر الأرض)
normal_order|الترتيب العادي
inverted_order|الترتيب المعكوس
solar_caption|النسبة المقيسة من النيوترينوات المتوقعة من الشمس
first_max|أول قمة تذبذب
nu_energy|طاقة النيوترينو
fut_rings|الحلقات
fut_compare|مقارنة
fut_magnets|المغانط
lake_geneva|بحيرة جنيف
rings_note|مخطط: المصادم الكبير ونفق FCC المقترح بالمقياس نفسه. يُستهدف قرار نهائي بشأن FCC-ee في 2028.
cmp_energy|طاقة التصادم
cmp_lumi|اللمعانية
cmp_higgs|هيغز في السنة
cmp_pileup|التراكم
cmp_field|مجال ثنائي القطب
col_fccee|FCC-ee (ZH، مخطط)
col_fcchh|FCC-hh (مخطط)
beam_energy_gev|طاقة الحزمة (GeV)
loss_per_turn_gev|الفقد في الدورة (GeV)
turn|دورة
dipole_field_t|المجال اللازم (تسلا)
fcc_decision|قرار FCC-ee
session_loaded|فُتحت الجلسة: {p}
report_title|تقرير درس hadronz
report_generated|أُنشئ في
lang_note|نصوص الدروس والمسرد والاختبار متاحة حاليًا بالتركية والإنجليزية؛ تُعرض باللغات الأخرى بالإنجليزية.
"""

FA = r"""
app_tagline|فیزیک ذرات · سرن · LHC
page_sm|مدل استاندارد
page_hadron|کارگاه هادرون
page_complex|مجموعه سرن
page_ring|حلقه LHC
page_detector|برخورد و آشکارساز
page_higgs|کشف بوزون هیگز
page_feynman|نمودارهای فاینمن
page_decay|واپاشی و زمان
page_glossary|واژه‌نامه
page_quiz|آزمون
page_qcd|QCD و پروتون
page_cp|ماده و پادماده
page_neutrino|نوسان نوترینو
page_future|HL-LHC و FCC
sub_sm|۱۷ ذره بنیادی، نردبان جرم و پادماده
sub_hadron|کوارک‌ها را ترکیب کن، بار رنگی را متوازن کن، هادرونت را پیدا کن
sub_complex|سفر یک پروتون از کپسول هیدروژن تا ۶٫۸ ترا الکترون‌ولت
sub_ring|آهنرباها، بسته‌ها، درخشندگی و تابش سنکروترون
sub_detector|رویدادها در آشکارسازهای شبیه CMS، ATLAS، ALICE و LHCb
sub_higgs|با رشد داده‌های ۲۰۱۱ تا ۲۰۱۲ برآمدگی پدیدار می‌شود
sub_feynman|زبان تصویری برهم‌کنش‌ها
sub_decay|طول عمرها، اتساع زمان و زنجیره‌های واپاشی
sub_glossary|هر مفهوم برنامه، همراه با توضیح ساده
sub_quiz|آموخته‌هایت را بیازما
sub_qcd|پارتون‌ها، توابع توزیع، انرژی واقعی برخورد و αs روان
sub_cp|نقض CP، نوسان مزون‌های B، sin 2β و مثلث CKM
sub_neutrino|سه طعم، آمیختگی PMNS، فاصله‌های آزمایش‌های واقعی
sub_future|برخورددهنده‌های آینده با همان محاسبه‌گرها
module|بخش
learn|یادگیری
guide|راهنما
step_of|گام {i} / {n}
concepts_here|مفاهیم این گام
concept|مفهوم
explain_simply|ساده توضیح بده
open_in_glossary|باز کردن در واژه‌نامه
play|پخش
pause|توقف
prev_step|گام قبلی
next_step|گام بعدی
first_step|گام نخست
last_step|گام آخر
speed|سرعت
auto_advance|رفتن خودکار به گام بعد
status_ready|آماده
m_file|&پرونده
m_view|&نما
m_play|پ&خش
m_modules|ب&خش‌ها
m_learn|&یادگیری
m_help|&راهنما
a_export_png|ذخیره نما به صورت PNG…
a_export_event|صدور رویداد به صورت JSON…
a_settings|تنظیمات…
a_quit|خروج
a_theme|پوسته
a_language|زبان
a_bigger|متن بزرگ‌تر
a_smaller|متن کوچک‌تر
a_reset_size|بازنشانی اندازه متن
a_guide_panel|پنل راهنما
a_fullscreen|تمام‌صفحه
a_glossary|واژه‌نامه
a_quiz|آزمون
a_simple_first|نخست مفاهیم را ساده توضیح بده
a_shortcuts|میان‌برهای صفحه‌کلید
a_check_updates|بررسی به‌روزرسانی…
a_release_notes|یادداشت‌های انتشار
a_report|گزارش مشکل
a_about|درباره hadronz
a_website|صفحه پروژه
a_sources|منابع داده
a_open_session|باز کردن نشست…
a_save_session|ذخیره نشست…
a_pdf_report|گزارش درس (PDF)…
a_web|نسخه وب
theme_observatory|رصدخانه
theme_aurora|شفق
theme_bubble|اتاقک حباب
theme_paper|دفتر آزمایشگاه
theme_contrast|کنتراست بالا
settings|تنظیمات
s_general|عمومی
s_appearance|ظاهر
s_simulation|شبیه‌سازی
s_learning|یادگیری
s_updates|به‌روزرسانی‌ها
s_language|زبان رابط
s_start_page|شروع با بخش
s_restore|شروع با آخرین بخش باز
s_theme|پوسته
s_text_size|اندازه متن
s_ui_font|قلم رابط
s_font_bundled|Inter (همراه برنامه)
s_font_system|قلم سیستم
s_anim|سرعت پویانمایی
s_detector|آشکارساز پیش‌فرض
s_pileup|انباشت پیش‌فرض (برخوردهای اضافی)
s_bfield|ضریب میدان مغناطیسی
s_fisheye|بزرگ‌نمایی ناحیه درونی در نمایش رویدادها
s_simple_first|باز کردن کارت‌های مفهوم با زبان ساده
s_auto|رفتن خودکار به گام بعد هنگام پخش
s_step_secs|مدت هر گام (ثانیه)
s_check_start|بررسی به‌روزرسانی هنگام شروع (روزی یک بار)
ok|تأیید
cancel|لغو
apply|اعمال
close|بستن
reset_defaults|بازگرداندن پیش‌فرض‌ها
upd_title|به‌روزرسانی‌ها
upd_checking|در حال بررسی PyPI…
upd_latest|آخرین نسخه را دارید ({v}).
upd_new|نسخه جدید موجود است: {new} (نسخه شما {cur}).
upd_fail|بررسی ممکن نشد: {e}
upd_install|اکنون به‌روزرسانی کن
upd_cmd|از خط فرمان: {cmd}
upd_done|به‌روزرسانی شد. برای اعمال تغییرات hadronz را دوباره اجرا کنید.
upd_frozen|این نسخه قابل‌حمل است. نسخه جدید را از صفحه انتشارهای GitHub دریافت کنید.
about_text|برنامه‌ای آموزشی که فیزیک ذرات، سرن و LHC را با شبیه‌سازی آموزش می‌دهد.
about_data|داده‌های ذرات: PDG 2024. مقادیر شتاب‌دهنده و آشکارساز: انتشارات سرن، ATLAS و CMS. مولد رویداد و داده‌های هیگز مدل‌های آموزشی ساده‌شده‌اند.
about_fonts|قلم‌ها: Inter، Space Grotesk، JetBrains Mono (SIL OFL 1.1).
shortcuts|میان‌برهای صفحه‌کلید
sc_play|پخش / توقف
sc_steps|گام قبلی / بعدی
sc_ends|گام نخست / آخر
sc_modules|جابه‌جایی میان بخش‌ها
sc_new_event|رویداد جدید (آشکارساز)
sc_glossary|واژه‌نامه
sc_size|اندازه متن
sc_full|تمام‌صفحه
saved_to|ذخیره شد: {p}
mass|جرم
charge|بار
spin|اسپین
lifetime|طول عمر
width|پهنا
generation_n|نسل {n}
decays|واپاشی‌ها
stable|پایدار
discovered|کشف
quark_content|محتوای کوارکی
forces_felt|نیروهایی که حس می‌کند
f_strong|قوی
f_em|الکترومغناطیسی
f_weak|ضعیف
f_higgs|هیگز
k_quark|کوارک
k_lepton|لپتون
k_gauge|بوزون پیمانه‌ای
k_scalar|بوزون نرده‌ای
k_meson|مزون
k_baryon|باریون
show_anti|پادذره‌ها
view_grid|جدول
view_ladder|نردبان جرم
band_quarks|کوارک‌ها
band_leptons|لپتون‌ها
hadrons_strip|هادرون‌ها
fermions|فرمیون‌ها · ماده
bosons|بوزون‌ها · نیرو
gen_label|نسل {n}
massless|بی‌جرم
nu_mass_note|< ۰٫۸ الکترون‌ولت (حد بالا)
add_quark|افزودن کوارک
add_antiquark|افزودن پادکوارک
clear|پاک کردن
undo|واگرد
baryon_number|عدد باریونی
strangeness|شگفتی
charmness|افسون
bottomness|ته‌بودن
colour_ok|بی‌رنگ (سفید) — می‌تواند در طبیعت وجود داشته باشد
colour_bad|رنگ متوازن نیست — نمی‌تواند تنها وجود داشته باشد
need_more|دست‌کم دو کوارک لازم است
match|هادرون متناظر
no_match|این ترکیب در جدول نیست — اما ممکن است از قواعد پیروی کند
exotic_note|هادرون عجیب (چهارکوارکی / پنج‌کوارکی)
binding_mass|مجموع جرم کوارک‌ها
hadron_mass|جرم هادرون
from_binding|از انرژی بستگی (گلوئون)
kinetic|انرژی جنبشی
speed_c|سرعت (٪ از c)
momentum|تکانه
behind_light|عقب‌تر از نور
moon_race|عقب‌ماندگی در مسابقه تا ماه
rev_freq|بسامد گردش
dipole_field|میدان دوقطبی
size_m|اندازه
since|از
circumference|محیط
length|طول
stage|مرحله
timeline|خط زمان
now|اکنون
m_source|منبع H⁻
m_north|ناحیه شمالی
ramp_time|زمان شیب‌دهی
beam_energy|انرژی باریکه
dipole_current|جریان
rev_per_s|دور / ثانیه
stored_energy|انرژی / باریکه
sync_loss|اتلاف / دور
protons_bunch|پروتون / بسته
n_bunches|بسته‌ها
emittance|گسیلندگی بهنجار ε (میکرومتر)
crossing_angle|زاویه تقاطع (میکرورادیان)
lumi|درخشندگی
pileup|انباشت μ
beam_size|اندازه باریکه (نقطه برخورد)
rates|تولید در ثانیه
per_hour|در ساعت
view_ring|حلقه
view_dipole|برش دوقطبی
view_lumi|درخشندگی
view_sync|تابش سنکروترون
proton|پروتون
electron|الکترون
arc|قوس
beam1|باریکه ۱ (ساعتگرد)
beam2|باریکه ۲ (پادساعتگرد)
rf_label|کاواک‌های RF
dump_label|تخلیه باریکه
cleaning|پاک‌سازی باریکه
lep_note|LEP، الکترون‌های ۱۰۴٫۵ گیگا
lhc_note|LHC، پروتون‌های ۶٫۸ ترا
energy_gev|انرژی (GeV)
loss_ev|اتلاف در هر دور (eV)
helium|هلیوم ابرشاره، ۱٫۹ کلوین
coil|سیم‌پیچ NbTi
yoke|یوغ آهنی
beam_pipe|لوله باریکه
field_lines|میدان
process|فرایند
detector|آشکارساز
new_event|رویداد جدید
seed|دانه
pileup_n|انباشت
b_field|میدان B
view_xy|نمای عرضی (x–y)
view_rz|نمای طولی (r–z)
view_lego|نقشه انرژی η–φ
reco_objects|اشیای بازسازی‌شده
masses|جرم‌ها
rare_one_in|≈ یکی در هر {n} برخورد
xs|سطح مقطع
tracks|ردها
obj_e|الکترون
obj_mu|میون
obj_gamma|فوتون
obj_jet|جت
obj_bjet|جت b
fisheye|ذره‌بین
legend|راهنمای نمادها
l_e|الکترون
l_mu|میون
l_gamma|فوتون
l_had|هادرون
l_pu|انباشت
trigger_accept|ماشه: پذیرفته
trigger_reject|ماشه: رد
p_ttbar|t t̄ (نیمه‌لپتونی)
p_dijet|دوجت QCD
p_minbias|کمینه‌سوگیری
geo_cms|شبیه CMS (۳٫۸ تسلا)
geo_atlas|شبیه ATLAS (۲ تسلا)
geo_alice|شبیه ALICE (۰٫۵ تسلا، TPC)
geo_lhcb|شبیه LHCb (رو به جلو)
layer_beampipe|لوله باریکه
layer_pixel|پیکسل
layer_strip|نوارهای سیلیکونی
layer_solenoid|سولنوئید
layer_muon|اتاقک‌های میون
forward_note|LHCb طیف‌سنجی رو به جلو است (2 < η < 5): نمای z–x، ردها در دوقطبی خم می‌شوند.
vertex_zoom|ذره‌بین رأس‌ها
secondary_vtx|● رأس ثانویه (b)
drag_hint|کشیدن: چرخش · چرخ: بزرگ‌نمایی
jet_members|ذرات جت
particles_n|ذره
displacement|جابه‌جایی
jet_note|در جت‌های b ذرات چند میلی‌متر دورتر از رأس اصلی آغاز می‌شوند.
channel|کانال
int_lumi|درخشندگی انتگرالی
events|رویدادها
events_per_bin|رویداد / {w} GeV
local_sig|معناداری محلی
combined_sig|ترکیبی (γγ + 4ℓ)
all_channels|همه کانال‌ها
mass_fit|جرم هیگز (برازش)
excess|افزونی
bg_fit|برازش زمینه
bg_pred|زمینه (شبیه‌سازی)
data|داده
signal_model|سیگنال + زمینه
discovery|کشف
evidence|شاهد
p0_title|p₀ محلی
show_signal|نمایش مدل سیگنال
milestone_2011|پایان ۲۰۱۱ · 7 TeV
milestone_2012_july|۴ ژوئیه ۲۰۱۲ · 7+8 TeV
milestone_2012_end|پایان ۲۰۱۲ · 8 TeV
milestone_run2|پایان Run 2 · 13 TeV
toy_note|مدل ساده‌شده: بازده‌ها و زمینه بر اساس یک آزمایش در ۲۰۱۲ تنظیم شده‌اند.
br_title|نسبت‌های انشعاب هیگز (m = 125 GeV)
lumi_slider|داده
diagram|نمودار
time_arrow|زمان ←
vertices|رأس‌ها
force|نیرو
order|مرتبه جفت‌شدگی
animate_flow|پویانمایی جریان
line_fermion|فرمیون
line_antifermion|پادفرمیون
line_photon|فوتون
line_gluon|گلوئون
line_higgs|هیگز
particle|ذره
momentum_gev|تکانه (GeV)
energy_cosmic|انرژی میون (GeV)
survivors|باقی‌مانده
expected|مورد انتظار
half_life|نیمه‌عمر
decay_len|طول واپاشی
lab_lifetime|طول عمر در آزمایشگاه
altitude|ارتفاع
ground|زمین
without_rel|رسیده به زمین بدون نسبیت
with_rel|رسیده به زمین با نسبیت
restart|شروع دوباره
mode_curve|قانون واپاشی
mode_cosmic|میون‌های کیهانی
mode_length|طول واپاشی
mode_ladder|نردبان طول عمر
mode_chain|زنجیره واپاشی
scale_hint|مقیاس: لایه‌های آشکارساز
chain_total|احتمال کل زنجیره
search|جستجو…
n_concepts|{n} مفهوم
quiz_q|پرسش {i} / {n}
quiz_check|پاسخ
quiz_next|پرسش بعدی
quiz_right|درست است!
quiz_wrong|نادرست — پاسخ درست: {a}
quiz_score|امتیاز: {s} / {n}
quiz_done|تمام شد! {s} از {n} درست.
quiz_again|شروع دوباره
quiz_topic|موضوع
quiz_all|همه
learn_more|بیشتر بدانید: {t}
beam_protons|پروتون‌ها
beam_ions|یون‌های سرب
ion_word|هسته
qcd_proton|درون پروتون
qcd_pdf|توابع توزیع
qcd_shat|انرژی واقعی √ŝ
qcd_lumi|درخشندگی پارتونی
qcd_alphas|αs روان
valence|ظرفیت
gluons|گلوئون‌ها
sea_pairs|جفت‌های دریا
sea_quarks|کوارک‌های دریا
momentum_share|سهم‌های تکانه
parton_collisions|برخوردهای گلوئون–گلوئون (نسبی)
frac_above|با √ŝ > {m}
median_shat|میانه √ŝ
confinement_zone|ناحیه حبس
asymptotic_freedom|آزادی مجانبی
lumi_ratio|نسبت درخشندگی gg / 13.6 TeV
ratio_text|نسبت تولید {e} TeV / 13.6 TeV
alpha_s_label|αs (در مقیاس)
gluon_share|سهم تکانه گلوئون‌ها
sqrt_s_label|انرژی برخورد پروتون‌ها √s
resolution_q|تفکیک Q
cp_universe|کیهان
cp_mixing|نوسان
cp_asym|عدم تقارن CP
cp_ckm|مثلث CKM
early_universe|درست پس از مهبانگ
today|امروز
matter_left|تنها ماده باقی مانده است
asym_ratio|۱ ۰۰۰ ۰۰۰ ۰۰۱ کوارک : ۱ ۰۰۰ ۰۰۰ ۰۰۰ پادکوارک
matter|ماده
antimatter_word|پادماده
unmixed|هنوز B
mixed|اکنون B̄
osc_period|دوره نوسان
ckm_caption|مثلث یکانی: یک شرط یکانی ماتریس CKM. ضلع‌ها و زاویه‌هایش در واپاشی‌های گوناگون اندازه‌گیری می‌شوند و همه در یک مثلث به هم می‌رسند.
time_speed|سرعت زمان
nu_solar|مسئله خورشیدی
nu_osc|نوسان
nu_order|ترتیب جرم
antineutrino|پادنوترینو
exp_superk|Super-K (قطر زمین)
normal_order|ترتیب عادی
inverted_order|ترتیب وارونه
solar_caption|سهم اندازه‌گیری‌شده از نوترینوهای مورد انتظار از خورشید
first_max|نخستین بیشینه نوسان
nu_energy|انرژی نوترینو
fut_rings|حلقه‌ها
fut_compare|مقایسه
fut_magnets|آهنرباها
lake_geneva|دریاچه ژنو
rings_note|طرح‌واره: LHC و تونل پیشنهادی FCC در یک مقیاس. هدف، تصمیم نهایی درباره FCC-ee در سال ۲۰۲۸ است.
cmp_energy|انرژی برخورد
cmp_lumi|درخشندگی
cmp_higgs|هیگز در سال
cmp_pileup|انباشت
cmp_field|میدان دوقطبی
col_fccee|FCC-ee (ZH، طرح)
col_fcchh|FCC-hh (طرح)
beam_energy_gev|انرژی باریکه (GeV)
loss_per_turn_gev|اتلاف در هر دور (GeV)
turn|دور
dipole_field_t|میدان دوقطبی لازم (تسلا)
fcc_decision|تصمیم FCC-ee
session_loaded|نشست باز شد: {p}
report_title|گزارش درس hadronz
report_generated|تهیه‌شده در
lang_note|متن درس‌ها، واژه‌نامه و آزمون فعلاً به ترکی و انگلیسی است؛ در زبان‌های دیگر انگلیسی نمایش داده می‌شود.
"""

ZH = r"""
app_tagline|粒子物理 · 欧洲核子研究中心 · 大型强子对撞机
page_sm|标准模型
page_hadron|强子工坊
page_complex|CERN 加速器群
page_ring|LHC 环
page_detector|碰撞与探测器
page_higgs|希格斯玻色子的发现
page_feynman|费曼图
page_decay|衰变与时间
page_glossary|术语表
page_quiz|测验
page_qcd|QCD 与质子
page_cp|物质与反物质
page_neutrino|中微子振荡
page_future|HL-LHC 与 FCC
sub_sm|17 种基本粒子、质量阶梯与反物质
sub_hadron|组合夸克，平衡色荷，找到你的强子
sub_complex|一个质子从氢气瓶到 6.8 TeV 的旅程
sub_ring|磁铁、束团、亮度与同步辐射
sub_detector|类 CMS、ATLAS、ALICE 与 LHCb 探测器中的事例
sub_higgs|随着 2011–2012 年数据增加，峰逐渐显现
sub_feynman|相互作用的图形语言
sub_decay|寿命、时间膨胀与衰变链
sub_glossary|应用中的每个概念，并附通俗解释
sub_quiz|检验你学到的知识
sub_qcd|部分子、PDF、真正发生碰撞的能量与跑动的 αs
sub_cp|CP 破坏、B 介子振荡、sin 2β 与 CKM 三角
sub_neutrino|三种味、PMNS 混合与真实实验的基线
sub_future|用同样的计算器看下一代对撞机
module|模块
learn|学习
guide|向导
step_of|第 {i} / {n} 步
concepts_here|本步涉及的概念
concept|概念
explain_simply|通俗解释
open_in_glossary|在术语表中打开
play|播放
pause|暂停
prev_step|上一步
next_step|下一步
first_step|第一步
last_step|最后一步
speed|速度
auto_advance|自动前进
status_ready|就绪
m_file|文件(&F)
m_view|视图(&V)
m_play|播放(&P)
m_modules|模块(&M)
m_learn|学习(&L)
m_help|帮助(&H)
a_export_png|将视图保存为 PNG…
a_export_event|将事例导出为 JSON…
a_settings|设置…
a_quit|退出
a_theme|主题
a_language|语言
a_bigger|放大文字
a_smaller|缩小文字
a_reset_size|重置文字大小
a_guide_panel|向导面板
a_fullscreen|全屏
a_glossary|术语表
a_quiz|测验
a_simple_first|先用通俗方式解释概念
a_shortcuts|键盘快捷键
a_check_updates|检查更新…
a_release_notes|发行说明
a_report|报告问题
a_about|关于 hadronz
a_website|项目主页
a_sources|数据来源
a_open_session|打开会话…
a_save_session|保存会话…
a_pdf_report|课程报告（PDF）…
a_web|网页版
theme_observatory|天文台
theme_aurora|极光
theme_bubble|气泡室
theme_paper|实验笔记本
theme_contrast|高对比度
settings|设置
s_general|常规
s_appearance|外观
s_simulation|模拟
s_learning|学习
s_updates|更新
s_language|界面语言
s_start_page|启动时打开的模块
s_restore|启动时打开上次的模块
s_theme|主题
s_text_size|文字大小
s_ui_font|界面字体
s_font_bundled|Inter（内置）
s_font_system|系统字体
s_anim|动画速度
s_detector|默认探测器
s_pileup|默认堆积（额外碰撞）
s_bfield|磁场系数
s_fisheye|在事例显示中放大内部区域
s_simple_first|以通俗语言打开概念卡片
s_auto|播放时自动前进
s_step_secs|每步时长（秒）
s_check_start|启动时检查更新（每天一次）
ok|确定
cancel|取消
apply|应用
close|关闭
reset_defaults|恢复默认
upd_title|更新
upd_checking|正在检查 PyPI…
upd_latest|你使用的是最新版本（{v}）。
upd_new|有新版本：{new}（当前 {cur}）。
upd_fail|无法检查：{e}
upd_install|立即更新
upd_cmd|命令行：{cmd}
upd_done|已更新。重新启动 hadronz 以使更改生效。
upd_frozen|这是便携版。请从 GitHub 发布页面下载新版本。
about_text|一款通过模拟讲授粒子物理、CERN 与 LHC 的教育应用。
about_data|粒子数据：PDG 2024。加速器与探测器参数：CERN、ATLAS 与 CMS 的公开资料。事例产生器与希格斯数据为简化的教学模型。
about_fonts|字体：Inter、Space Grotesk、JetBrains Mono（SIL OFL 1.1）。
shortcuts|键盘快捷键
sc_play|播放 / 暂停
sc_steps|上一步 / 下一步
sc_ends|第一步 / 最后一步
sc_modules|切换模块
sc_new_event|新事例（探测器）
sc_glossary|术语表
sc_size|文字大小
sc_full|全屏
saved_to|已保存：{p}
mass|质量
charge|电荷
spin|自旋
lifetime|寿命
width|宽度
generation_n|第 {n} 代
decays|衰变
stable|稳定
discovered|发现
quark_content|夸克组成
forces_felt|受到的力
f_strong|强
f_em|电磁
f_weak|弱
f_higgs|希格斯
k_quark|夸克
k_lepton|轻子
k_gauge|规范玻色子
k_scalar|标量玻色子
k_meson|介子
k_baryon|重子
show_anti|反粒子
view_grid|表格
view_ladder|质量阶梯
band_quarks|夸克
band_leptons|轻子
hadrons_strip|强子
fermions|费米子 · 物质
bosons|玻色子 · 力
gen_label|第 {n} 代
massless|无质量
nu_mass_note|< 0.8 eV（上限）
add_quark|添加夸克
add_antiquark|添加反夸克
clear|清空
undo|撤销
baryon_number|重子数
strangeness|奇异数
charmness|粲数
bottomness|底数
colour_ok|无色（白色）——可以存在于自然界
colour_bad|颜色不平衡——不能单独存在
need_more|至少需要两个夸克
match|对应的强子
no_match|该组合不在表中——但可能仍符合规则
exotic_note|奇特强子（四夸克 / 五夸克态）
binding_mass|夸克质量之和
hadron_mass|强子质量
from_binding|来自结合（胶子）能
kinetic|动能
speed_c|速度（c 的百分比）
momentum|动量
behind_light|落后于光
moon_race|奔月赛跑中的落后距离
rev_freq|回旋频率
dipole_field|二极磁场
size_m|尺寸
since|启用于
circumference|周长
length|长度
stage|级
timeline|时间线
now|现在
m_source|H⁻ 离子源
m_north|北区
ramp_time|升能时间
beam_energy|束流能量
dipole_current|电流
rev_per_s|圈 / 秒
stored_energy|能量 / 束
sync_loss|损失 / 圈
protons_bunch|质子 / 束团
n_bunches|束团数
emittance|归一化发射度 ε（μm）
crossing_angle|交叉角（μrad）
lumi|亮度
pileup|堆积 μ
beam_size|束斑大小（IP）
rates|每秒产生
per_hour|每小时
view_ring|环
view_dipole|二极磁铁截面
view_lumi|亮度
view_sync|同步辐射
proton|质子
electron|电子
arc|弧段
beam1|束流 1（顺时针）
beam2|束流 2（逆时针）
rf_label|射频腔
dump_label|束流垃圾桶
cleaning|束流准直
lep_note|LEP 104.5 GeV 电子
lhc_note|LHC 6.8 TeV 质子
energy_gev|能量（GeV）
loss_ev|每圈损失（eV）
helium|超流氦，1.9 K
coil|NbTi 线圈
yoke|铁轭
beam_pipe|束流管
field_lines|磁场
process|过程
detector|探测器
new_event|新事例
seed|种子
pileup_n|堆积
b_field|B 场
view_xy|横向视图（x–y）
view_rz|纵向视图（r–z）
view_lego|η–φ 能量图
reco_objects|重建的物理对象
masses|质量
rare_one_in|≈ 每 {n} 次碰撞一次
xs|截面
tracks|径迹
obj_e|电子
obj_mu|μ 子
obj_gamma|光子
obj_jet|喷注
obj_bjet|b 喷注
fisheye|放大镜
legend|图例
l_e|电子
l_mu|μ 子
l_gamma|光子
l_had|强子
l_pu|堆积
trigger_accept|触发：接受
trigger_reject|触发：拒绝
p_ttbar|t t̄（半轻子）
p_dijet|QCD 双喷注
p_minbias|最小偏置
geo_cms|类 CMS（3.8 T）
geo_atlas|类 ATLAS（2 T）
geo_alice|类 ALICE（0.5 T，TPC）
geo_lhcb|类 LHCb（前向）
layer_beampipe|束流管
layer_pixel|像素
layer_strip|硅微条
layer_solenoid|螺线管
layer_muon|μ 子室
forward_note|LHCb 是前向谱仪（2 < η < 5）：z–x 视图，径迹在二极磁铁中偏转。
vertex_zoom|顶点放大镜
secondary_vtx|● 次级顶点（b）
drag_hint|拖动：旋转 · 滚轮：缩放
jet_members|喷注中的粒子
particles_n|个粒子
displacement|位移
jet_note|在 b 喷注中，粒子起始于离主顶点几毫米处。
channel|道
int_lumi|积分亮度
events|事例
events_per_bin|事例 / {w} GeV
local_sig|局部显著性
combined_sig|合并（γγ + 4ℓ）
all_channels|所有道
mass_fit|希格斯质量（拟合）
excess|超出
bg_fit|本底拟合
bg_pred|本底（模拟）
data|数据
signal_model|信号 + 本底
discovery|发现
evidence|证据
p0_title|局部 p₀
show_signal|显示信号模型
milestone_2011|2011 年底 · 7 TeV
milestone_2012_july|2012 年 7 月 4 日 · 7+8 TeV
milestone_2012_end|2012 年底 · 8 TeV
milestone_run2|Run 2 结束 · 13 TeV
toy_note|简化模型：产额与本底按 2012 年的一个实验调整。
br_title|希格斯分支比（m = 125 GeV）
lumi_slider|数据
diagram|图
time_arrow|时间 →
vertices|顶点
force|力
order|耦合阶数
animate_flow|动画演示流动
line_fermion|费米子
line_antifermion|反费米子
line_photon|光子
line_gluon|胶子
line_higgs|希格斯
particle|粒子
momentum_gev|动量（GeV）
energy_cosmic|μ 子能量（GeV）
survivors|存活
expected|预期
half_life|半衰期
decay_len|衰变长度
lab_lifetime|实验室系寿命
altitude|高度
ground|地面
without_rel|不考虑相对论时到达地面
with_rel|考虑相对论时到达地面
restart|重新开始
mode_curve|衰变定律
mode_cosmic|宇宙线 μ 子
mode_length|衰变长度
mode_ladder|寿命阶梯
mode_chain|衰变链
scale_hint|尺度：探测器层
chain_total|整条衰变链的概率
search|搜索…
n_concepts|{n} 个概念
quiz_q|第 {i} / {n} 题
quiz_check|作答
quiz_next|下一题
quiz_right|正确！
quiz_wrong|错误——正确答案：{a}
quiz_score|得分：{s} / {n}
quiz_done|完成！答对 {s} / {n} 题。
quiz_again|重新开始
quiz_topic|主题
quiz_all|全部
learn_more|了解更多：{t}
beam_protons|质子
beam_ions|铅离子
ion_word|原子核
qcd_proton|质子内部
qcd_shat|真实能量 √ŝ
qcd_lumi|部分子亮度
qcd_alphas|跑动的 αs
valence|价
gluons|胶子
sea_pairs|海夸克对
sea_quarks|海夸克
momentum_share|动量份额
parton_collisions|胶子–胶子碰撞（相对）
frac_above|√ŝ > {m} 的比例
median_shat|√ŝ 中位数
confinement_zone|禁闭区
asymptotic_freedom|渐近自由
lumi_ratio|gg 亮度比 / 13.6 TeV
ratio_text|{e} TeV / 13.6 TeV 产生比
alpha_s_label|αs（在该能标）
gluon_share|胶子的动量份额
sqrt_s_label|质子碰撞能量 √s
resolution_q|分辨能标 Q
cp_universe|宇宙
cp_mixing|振荡
cp_asym|CP 不对称
cp_ckm|CKM 三角
early_universe|大爆炸之后不久
today|今天
matter_left|只剩下物质
asym_ratio|1 000 000 001 个夸克 : 1 000 000 000 个反夸克
matter|物质
antimatter_word|反物质
unmixed|仍是 B
mixed|已变为 B̄
osc_period|振荡周期
ckm_caption|幺正三角：CKM 矩阵的一个幺正条件。它的边与角在不同衰变中测量，全部汇合于同一个三角形。
time_speed|时间速度
nu_solar|太阳中微子问题
nu_osc|振荡
nu_order|质量顺序
antineutrino|反中微子
exp_superk|Super-K（地球直径）
normal_order|正常顺序
inverted_order|反常顺序
solar_caption|测得的太阳预期中微子比例
first_max|第一个振荡极大
nu_energy|中微子能量
fut_rings|环
fut_compare|比较
fut_magnets|磁铁
lake_geneva|日内瓦湖
rings_note|示意图：LHC 与拟建的 FCC 隧道按同一比例绘制。关于 FCC-ee 的最终决定目标在 2028 年作出。
cmp_energy|碰撞能量
cmp_lumi|亮度
cmp_higgs|每年希格斯数
cmp_pileup|堆积
cmp_field|二极磁场
col_fccee|FCC-ee（ZH，规划）
col_fcchh|FCC-hh（规划）
beam_energy_gev|束流能量（GeV）
loss_per_turn_gev|每圈损失（GeV）
turn|圈
dipole_field_t|所需二极磁场（T）
fcc_decision|FCC-ee 决定
session_loaded|已打开会话：{p}
report_title|hadronz 课程报告
report_generated|生成于
lang_note|课程、术语表与测验文本目前提供土耳其语和英语；其他语言显示英语。
"""
