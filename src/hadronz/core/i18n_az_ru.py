"""Interface strings in Azerbaijani and Russian (key|text per line). Missing keys fall back to English."""

AZ = r"""
app_tagline|hissəcik fizikası · CERN · LHC
page_sm|Standart Model
page_hadron|Hadron emalatxanası
page_complex|CERN kompleksi
page_ring|LHC halqası
page_detector|Toqquşma və detektor
page_higgs|Hiqqsin kəşfi
page_feynman|Feynman diaqramları
page_decay|Parçalanma və zaman
page_glossary|Lüğət
page_quiz|Test
page_qcd|QCD və proton
page_cp|Maddə və antimaddə
page_neutrino|Neytrino ossilyasiyası
page_future|HL-LHC və FCC
sub_sm|17 elementar hissəcik, kütlə nərdivanı və antimaddə
sub_hadron|Kvarkları birləşdir, rəng yükünü tarazla, hadronunu tap
sub_complex|Bir protonun hidrogen balonundan 6,8 TeV-ə qədər səyahəti
sub_ring|Maqnitlər, paketlər, işıqlılıq və sinxrotron şüalanması
sub_detector|CMS, ATLAS, ALICE və LHCb tipli detektorlarda hadisələr
sub_higgs|2011–2012 məlumatları artdıqca qabarıq görünür
sub_feynman|Qarşılıqlı təsirlərin şəkilli dili
sub_decay|Ömürlər, zamanın genişlənməsi və parçalanma zəncirləri
sub_glossary|Tətbiqdəki hər anlayış, sadə izahı ilə
sub_quiz|Öyrəndiklərini yoxla
sub_qcd|Partonlar, PDF-lər, həqiqətən toqquşan enerji və axan αs
sub_cp|CP pozulması, B ossilyasiyaları, sin 2β və CKM üçbucağı
sub_neutrino|Üç növ, PMNS qarışması, real təcrübələrin məsafələri
sub_future|Gələcək toqquşdurucular eyni hesablarla
module|MODUL
learn|ÖYRƏN
guide|BƏLƏDÇİ
step_of|ADDIM {i} / {n}
concepts_here|Bu addımdakı anlayışlar
concept|Anlayış
explain_simply|Sadə izah et
open_in_glossary|Lüğətdə aç
play|Oynat
pause|Fasilə
prev_step|Əvvəlki addım
next_step|Növbəti addım
first_step|İlk addım
last_step|Son addım
speed|Sürət
auto_advance|Addımları avtomatik keçir
status_ready|Hazır
m_file|&Fayl
m_view|&Görünüş
m_play|&Oynatma
m_modules|&Modullar
m_learn|Ö&yrən
m_help|&Kömək
a_export_png|Görünüşü PNG kimi saxla…
a_export_event|Hadisəni JSON kimi ixrac et…
a_settings|Parametrlər…
a_quit|Çıxış
a_theme|Mövzu
a_language|Dil
a_bigger|Mətni böyüt
a_smaller|Mətni kiçilt
a_reset_size|Mətn ölçüsünü sıfırla
a_guide_panel|Bələdçi paneli
a_fullscreen|Tam ekran
a_glossary|Lüğət
a_quiz|Test
a_simple_first|Anlayışları əvvəlcə sadə izah et
a_shortcuts|Klaviatura qısayolları
a_check_updates|Yeniləmələri yoxla…
a_release_notes|Buraxılış qeydləri
a_report|Problem bildir
a_about|hadronz haqqında
a_website|Layihə səhifəsi
a_sources|Məlumat mənbələri
a_open_session|Sessiya aç…
a_save_session|Sessiyanı saxla…
a_pdf_report|Dərs hesabatı (PDF)…
a_web|Veb versiya
theme_observatory|Rəsədxana
theme_bubble|Qabarcıq kamerası
theme_paper|Laboratoriya dəftəri
theme_contrast|Yüksək kontrast
settings|Parametrlər
s_general|Ümumi
s_appearance|Görünüş
s_simulation|Simulyasiya
s_learning|Öyrənmə
s_updates|Yeniləmələr
s_language|İnterfeys dili
s_start_page|Açılış modulu
s_restore|Son açıq modulla başla
s_theme|Mövzu
s_text_size|Mətn ölçüsü
s_ui_font|İnterfeys şrifti
s_font_bundled|Inter (daxil edilmiş)
s_font_system|Sistem şrifti
s_anim|Animasiya sürəti
s_detector|Defolt detektor
s_pileup|Defolt pile-up (əlavə toqquşmalar)
s_bfield|Maqnit sahəsi əmsalı
s_fisheye|Hadisə görüntülərində daxili hissəni böyüt
s_simple_first|Anlayış kartlarını sadə dillə aç
s_auto|Oynadarkən addımları avtomatik keçir
s_step_secs|Addım müddəti (s)
s_check_start|Açılışda yeniləmələri yoxla (gündə bir dəfə)
ok|Oldu
cancel|Ləğv et
apply|Tətbiq et
close|Bağla
reset_defaults|Defolt dəyərlər
upd_title|Yeniləmələr
upd_checking|PyPI yoxlanılır…
upd_latest|Ən son versiyadasınız ({v}).
upd_new|Yeni versiya var: {new} (sizdə {cur}).
upd_fail|Yoxlamaq olmadı: {e}
upd_install|İndi yenilə
upd_cmd|Komanda sətrindən: {cmd}
upd_done|Yeniləndi. Dəyişikliklər üçün hadronz-u yenidən başladın.
upd_frozen|Bu portativ versiyadır. Yenisini GitHub buraxılışlar səhifəsindən endirin.
about_text|Hissəcik fizikasını, CERN-i və LHC-ni simulyasiyalarla öyrədən təhsil tətbiqi.
about_data|Hissəcik məlumatları: PDG 2024. Sürətləndirici və detektor dəyərləri: CERN, ATLAS və CMS nəşrləri. Hadisə generatoru və Hiqqs məlumatları sadələşdirilmiş tədris modelləridir.
about_fonts|Şriftlər: Inter, Space Grotesk, JetBrains Mono (SIL OFL 1.1).
shortcuts|Klaviatura qısayolları
sc_play|Oynat / fasilə
sc_steps|Əvvəlki / növbəti addım
sc_ends|İlk / son addım
sc_modules|Modullar arasında keçid
sc_new_event|Yeni hadisə (detektor)
sc_glossary|Lüğət
sc_size|Mətn ölçüsü
sc_full|Tam ekran
saved_to|Saxlanıldı: {p}
mass|Kütlə
charge|Yük
spin|Spin
lifetime|Ömür
width|En
generation_n|{n}-ci nəsil
decays|Parçalanmalar
stable|stabil
discovered|Kəşf
quark_content|Kvark tərkibi
forces_felt|Hiss etdiyi qüvvələr
f_strong|güclü
f_em|elektromaqnit
f_weak|zəif
k_quark|kvark
k_lepton|lepton
k_gauge|kalibr bozonu
k_scalar|skalyar bozon
k_meson|mezon
k_baryon|barion
show_anti|Antihissəciklər
view_grid|Cədvəl
view_ladder|Kütlə nərdivanı
band_quarks|KVARKLAR
band_leptons|LEPTONLAR
hadrons_strip|Hadronlar
fermions|FERMİONLAR · maddə
bosons|BOZONLAR · QÜVVƏ
gen_label|{n}-Cİ NƏSİL
massless|kütləsiz
nu_mass_note|< 0,8 eV (yuxarı hədd)
add_quark|Kvark əlavə et
add_antiquark|Antikvark əlavə et
clear|Təmizlə
undo|Geri al
baryon_number|Barion ədədi
strangeness|Qəribəlik
charmness|Cazibə
bottomness|Gözəllik
colour_ok|Rəngsiz (ağ) — təbiətdə mövcud ola bilər
colour_bad|Rəng tarazlanmır — tək mövcud ola bilməz
need_more|Ən azı iki kvark lazımdır
match|Uyğun hadron
no_match|Bu birləşmə cədvəldə yoxdur — amma qaydalara uyğun ola bilər
exotic_note|Ekzotik hadron (tetrakvark / pentakvark)
binding_mass|Kvark kütlələrinin cəmi
hadron_mass|Hadron kütləsi
from_binding|rabitə (qluon) enerjisindən
kinetic|Kinetik enerji
speed_c|Sürət (c-nin %-i)
momentum|İmpuls
behind_light|İşıqdan geri
moon_race|Aya yarışda geriləmə
rev_freq|Dövr tezliyi
dipole_field|Dipol sahəsi
size_m|Ölçü
since|Fəaliyyətdə:
circumference|çevrə
length|uzunluq
stage|Mərhələ
timeline|Zaman xətti
now|indi
m_source|H⁻ mənbəyi
m_north|Şimal sahəsi
ramp_time|Rampa vaxtı
beam_energy|Dəstə enerjisi
dipole_current|Cərəyan
rev_per_s|Dövr / s
stored_energy|Enerji / dəstə
sync_loss|İtki / dövr
protons_bunch|Proton / paket
n_bunches|Paketlər
emittance|Normallaşdırılmış emittans ε (μm)
crossing_angle|Kəsişmə bucağı (μrad)
lumi|İşıqlılıq
beam_size|Dəstə ölçüsü (IP)
rates|Saniyədə yaranan
per_hour|saatda
view_ring|Halqa
view_dipole|Dipol kəsiyi
view_lumi|İşıqlılıq
view_sync|Sinxrotron şüalanması
proton|proton
electron|elektron
arc|qövs
beam1|Dəstə 1 (saat əqrəbi istiqamətində)
beam2|Dəstə 2 (saat əqrəbinin əksinə)
rf_label|RF rezonatorları
dump_label|Dəstənin boşaldılması
cleaning|Dəstənin təmizlənməsi
lep_note|LEP 104,5 GeV elektronlar
lhc_note|LHC 6,8 TeV protonlar
energy_gev|Enerji (GeV)
loss_ev|Dövr başına itki (eV)
helium|ifrataxıcı He, 1,9 K
coil|NbTi sarğı
yoke|dəmir boyunduruq
beam_pipe|dəstə borusu
field_lines|sahə
process|Proses
detector|Detektor
new_event|Yeni hadisə
seed|Toxum
b_field|B sahəsi
view_xy|Eninə görünüş (x–y)
view_rz|Uzununa görünüş (r–z)
view_lego|η–φ enerji xəritəsi
reco_objects|Bərpa olunan obyektlər
masses|Kütlələr
rare_one_in|≈ hər {n} toqquşmada bir
xs|Effektiv kəsik
tracks|İzlər
obj_e|elektron
obj_mu|müon
obj_gamma|foton
fisheye|Böyüdücü
legend|İşarələr
l_e|elektron
l_mu|müon
l_gamma|foton
l_had|hadron
trigger_accept|TRİQQER: QƏBUL
trigger_reject|TRİQQER: RƏDD
p_ttbar|t t̄ (yarımleptonik)
p_dijet|QCD iki jet
geo_cms|CMS tipli (3,8 T)
geo_atlas|ATLAS tipli (2 T)
geo_alice|ALICE tipli (0,5 T, TPC)
geo_lhcb|LHCb tipli (irəli istiqamət)
layer_beampipe|dəstə borusu
layer_pixel|piksel
layer_strip|silisium zolaqlar
layer_solenoid|solenoid
layer_muon|müon kameraları
forward_note|LHCb irəli istiqamətli spektrometrdir (2 < η < 5): z–x görünüşü, izlər dipolda əyilir.
vertex_zoom|Təpə nöqtəsi böyüdücüsü
secondary_vtx|● ikinci təpə nöqtəsi (b)
drag_hint|sürüşdür: fırlat · təkər: yaxınlaşdır
jet_members|Jetin hissəcikləri
particles_n|hissəcik
displacement|Yerdəyişmə
jet_note|b jetlərində hissəciklər əsas təpə nöqtəsindən bir neçə mm aralıda başlayır.
channel|Kanal
int_lumi|İnteqral işıqlılıq
events|Hadisə
events_per_bin|Hadisə / {w} GeV
local_sig|Lokal əhəmiyyətlilik
combined_sig|Birləşmiş (γγ + 4ℓ)
all_channels|Bütün kanallar
mass_fit|Hiqqs kütləsi (uyğunlaşdırma)
excess|Artıqlıq
bg_fit|fon uyğunlaşdırması
bg_pred|fon (simulyasiya)
data|məlumat
signal_model|siqnal + fon
discovery|KƏŞF
evidence|SÜBUT
p0_title|Lokal p₀
show_signal|Siqnal modelini göstər
milestone_2011|2011 sonu · 7 TeV
milestone_2012_july|4 iyul 2012 · 7+8 TeV
milestone_2012_end|2012 sonu · 8 TeV
milestone_run2|Run 2 sonu · 13 TeV
toy_note|Sadələşdirilmiş model: çıxışlar və fon 2012-ci ildəki bir təcrübəyə uyğunlaşdırılıb.
br_title|Hiqqs parçalanma payları (m = 125 GeV)
lumi_slider|Məlumat
diagram|Diaqram
time_arrow|zaman →
vertices|Təpələr
force|Qüvvə
order|Əlaqə dərəcəsi
animate_flow|Axını canlandır
line_fermion|fermion
line_antifermion|antifermion
line_photon|foton
line_gluon|qluon
particle|Hissəcik
momentum_gev|İmpuls (GeV)
energy_cosmic|Müon enerjisi (GeV)
survivors|Sağ qalan
expected|gözlənilən
half_life|Yarımparçalanma dövrü
decay_len|Parçalanma uzunluğu
lab_lifetime|Laboratoriya ömrü
altitude|Hündürlük
ground|yer
without_rel|Nisbilik olmadan yerə çatan
with_rel|Nisbiliklə yerə çatan
restart|Yenidən başlat
mode_curve|Parçalanma qanunu
mode_cosmic|Kosmik müonlar
mode_length|Parçalanma uzunluğu
mode_ladder|Ömür nərdivanı
mode_chain|Parçalanma zənciri
scale_hint|miqyas: detektor təbəqələri
chain_total|Zəncirin ümumi ehtimalı
search|Axtar…
n_concepts|{n} anlayış
quiz_q|SUAL {i} / {n}
quiz_check|Cavabla
quiz_next|Növbəti sual
quiz_right|Düzdür!
quiz_wrong|Səhv — düzgün cavab: {a}
quiz_score|Xal: {s} / {n}
quiz_done|Bitdi! {s} / {n} düz.
quiz_again|Yenidən başla
quiz_topic|Mövzu
quiz_all|Hamısı
learn_more|Ətraflı: {t}
beam_protons|Protonlar
beam_ions|Qurğuşun ionları
ion_word|nüvə
qcd_proton|Protonun içi
qcd_shat|Həqiqi enerji √ŝ
qcd_lumi|Parton işıqlılığı
qcd_alphas|Axan αs
valence|valent
gluons|qluonlar
sea_pairs|dəniz cütləri
sea_quarks|dəniz kvarkları
momentum_share|İmpuls payları
parton_collisions|Qluon–qluon toqquşmaları (nisbi)
frac_above|√ŝ > {m} olanlar
median_shat|Median √ŝ
confinement_zone|həbs zonası
asymptotic_freedom|asimptotik azadlıq
lumi_ratio|gg işıqlılıq nisbəti / 13,6 TeV
ratio_text|{e} TeV / 13,6 TeV istehsal nisbəti
alpha_s_label|αs (miqyasda)
gluon_share|Qluonların impuls payı
sqrt_s_label|Proton toqquşma enerjisi √s
resolution_q|Ayırdetmə Q
cp_universe|Kainat
cp_mixing|Ossilyasiya
cp_asym|CP asimmetriyası
cp_ckm|CKM üçbucağı
early_universe|Böyük Partlayışdan dərhal sonra
today|Bu gün
matter_left|yalnız maddə qalıb
asym_ratio|1 000 000 001 kvark : 1 000 000 000 antikvark
matter|maddə
antimatter_word|antimaddə
unmixed|hələ B
mixed|artıq B̄
osc_period|ossilyasiya dövrü
ckm_caption|Unitarlıq üçbucağı: CKM matrisinin unitarlıq şərti. Tərəfləri və bucaqları müxtəlif parçalanmalarda ölçülür; hamısı eyni üçbucaqda birləşir.
time_speed|Zaman sürəti
nu_solar|Günəş problemi
nu_osc|Ossilyasiya
nu_order|Kütlə sırası
antineutrino|Antineytrino
exp_superk|Super-K (Yer diametri)
normal_order|Normal sıra
inverted_order|Tərs sıra
solar_caption|Günəşdən gözlənilən neytrinoların ölçülən payı
first_max|İlk ossilyasiya maksimumu
nu_energy|Neytrino enerjisi
fut_rings|Halqalar
fut_compare|Müqayisə
fut_magnets|Maqnitlər
lake_geneva|Cenevrə gölü
rings_note|Sxematik: LHC və təklif olunan FCC tuneli eyni miqyasda. FCC-ee üzrə yekun qərarın 2028-ci ildə verilməsi hədəflənir.
cmp_energy|Toqquşma enerjisi
cmp_lumi|İşıqlılıq
cmp_higgs|İldə Hiqqs
cmp_field|Dipol sahəsi
col_fccee|FCC-ee (ZH, plan)
col_fcchh|FCC-hh (plan)
beam_energy_gev|Dəstə enerjisi (GeV)
loss_per_turn_gev|Dövr başına itki (GeV)
turn|dövr
dipole_field_t|Lazım olan dipol sahəsi (T)
fcc_decision|FCC-ee qərarı
session_loaded|Sessiya açıldı: {p}
report_title|hadronz dərs hesabatı
report_generated|Yaradıldı
lang_note|Dərs, lüğət və test mətnləri hələlik türk və ingilis dillərindədir; digər dillərdə ingiliscə göstərilir.
"""

RU = r"""
app_tagline|физика частиц · ЦЕРН · БАК
page_sm|Стандартная модель
page_hadron|Мастерская адронов
page_complex|Комплекс ЦЕРН
page_ring|Кольцо БАК
page_detector|Столкновение и детектор
page_higgs|Открытие бозона Хиггса
page_feynman|Диаграммы Фейнмана
page_decay|Распад и время
page_glossary|Глоссарий
page_quiz|Тест
page_qcd|КХД и протон
page_cp|Материя и антиматерия
page_neutrino|Осцилляции нейтрино
page_future|HL-LHC и FCC
sub_sm|17 элементарных частиц, лестница масс и антиматерия
sub_hadron|Соединяйте кварки, уравновешивайте цвет, найдите свой адрон
sub_complex|Путь одного протона от баллона с водородом до 6,8 ТэВ
sub_ring|Магниты, сгустки, светимость и синхротронное излучение
sub_detector|События в детекторах типа CMS, ATLAS, ALICE и LHCb
sub_higgs|Пик проявляется по мере роста данных 2011–2012 годов
sub_feynman|Графический язык взаимодействий
sub_decay|Времена жизни, замедление времени и цепочки распадов
sub_glossary|Каждое понятие приложения, в том числе простыми словами
sub_quiz|Проверьте, что вы узнали
sub_qcd|Партоны, PDF, энергия, которая реально сталкивается, и бегущая αs
sub_cp|Нарушение CP, осцилляции B, sin 2β и треугольник CKM
sub_neutrino|Три аромата, смешивание PMNS, базы реальных экспериментов
sub_future|Следующие коллайдеры с теми же калькуляторами
module|МОДУЛЬ
learn|УЧЁБА
guide|ГИД
step_of|ШАГ {i} / {n}
concepts_here|Понятия этого шага
concept|Понятие
explain_simply|Объяснить просто
open_in_glossary|Открыть в глоссарии
play|Воспроизвести
pause|Пауза
prev_step|Предыдущий шаг
next_step|Следующий шаг
first_step|Первый шаг
last_step|Последний шаг
speed|Скорость
auto_advance|Автоматически переходить к шагам
status_ready|Готово
m_file|&Файл
m_view|&Вид
m_play|&Воспроизведение
m_modules|&Модули
m_learn|&Учёба
m_help|&Справка
a_export_png|Сохранить вид как PNG…
a_export_event|Экспортировать событие в JSON…
a_settings|Настройки…
a_quit|Выход
a_theme|Тема
a_language|Язык
a_bigger|Крупнее текст
a_smaller|Мельче текст
a_reset_size|Сбросить размер текста
a_guide_panel|Панель гида
a_fullscreen|Полный экран
a_glossary|Глоссарий
a_quiz|Тест
a_simple_first|Сначала объяснять просто
a_shortcuts|Сочетания клавиш
a_check_updates|Проверить обновления…
a_release_notes|Примечания к выпуску
a_report|Сообщить о проблеме
a_about|О программе hadronz
a_website|Страница проекта
a_sources|Источники данных
a_open_session|Открыть сеанс…
a_save_session|Сохранить сеанс…
a_pdf_report|Отчёт по уроку (PDF)…
a_web|Веб-версия
theme_observatory|Обсерватория
theme_aurora|Аврора
theme_bubble|Пузырьковая камера
theme_paper|Лабораторный журнал
theme_contrast|Высокий контраст
settings|Настройки
s_general|Общие
s_appearance|Внешний вид
s_simulation|Моделирование
s_learning|Обучение
s_updates|Обновления
s_language|Язык интерфейса
s_start_page|Начинать с модуля
s_restore|Начинать с последнего открытого модуля
s_theme|Тема
s_text_size|Размер текста
s_ui_font|Шрифт интерфейса
s_font_bundled|Inter (встроенный)
s_font_system|Системный шрифт
s_anim|Скорость анимации
s_detector|Детектор по умолчанию
s_pileup|Пайлап по умолчанию (лишние столкновения)
s_bfield|Множитель магнитного поля
s_fisheye|Увеличивать центральную область в изображениях событий
s_simple_first|Открывать карточки понятий простым языком
s_auto|Автоматически переходить к шагам при воспроизведении
s_step_secs|Длительность шага (с)
s_check_start|Проверять обновления при запуске (раз в день)
ok|ОК
cancel|Отмена
apply|Применить
close|Закрыть
reset_defaults|Значения по умолчанию
upd_title|Обновления
upd_checking|Проверка PyPI…
upd_latest|У вас последняя версия ({v}).
upd_new|Доступна новая версия: {new} (у вас {cur}).
upd_fail|Не удалось проверить: {e}
upd_install|Обновить сейчас
upd_cmd|В командной строке: {cmd}
upd_done|Обновлено. Перезапустите hadronz, чтобы изменения вступили в силу.
upd_frozen|Это переносная сборка. Скачайте новую версию со страницы выпусков GitHub.
about_text|Образовательное приложение, которое учит физике частиц, ЦЕРН и БАК с помощью моделирования.
about_data|Данные о частицах: PDG 2024. Параметры ускорителей и детекторов: публикации ЦЕРН, ATLAS и CMS. Генератор событий и данные по Хиггсу — упрощённые учебные модели.
about_fonts|Шрифты: Inter, Space Grotesk, JetBrains Mono (SIL OFL 1.1).
shortcuts|Сочетания клавиш
sc_play|Воспроизведение / пауза
sc_steps|Предыдущий / следующий шаг
sc_ends|Первый / последний шаг
sc_modules|Переключение модулей
sc_new_event|Новое событие (детектор)
sc_glossary|Глоссарий
sc_size|Размер текста
sc_full|Полный экран
saved_to|Сохранено: {p}
mass|Масса
charge|Заряд
spin|Спин
lifetime|Время жизни
width|Ширина
generation_n|Поколение {n}
decays|Распады
stable|стабильна
discovered|Открыта
quark_content|Кварковый состав
forces_felt|Действующие силы
f_strong|сильное
f_em|электромагнитное
f_weak|слабое
f_higgs|Хиггс
k_quark|кварк
k_lepton|лептон
k_gauge|калибровочный бозон
k_scalar|скалярный бозон
k_meson|мезон
k_baryon|барион
show_anti|Античастицы
view_grid|Таблица
view_ladder|Лестница масс
band_quarks|КВАРКИ
band_leptons|ЛЕПТОНЫ
hadrons_strip|Адроны
fermions|ФЕРМИОНЫ · материя
bosons|БОЗОНЫ · СИЛА
gen_label|ПОКОЛЕНИЕ {n}
massless|безмассовый
nu_mass_note|< 0,8 эВ (верхний предел)
add_quark|Добавить кварк
add_antiquark|Добавить антикварк
clear|Очистить
undo|Отменить
baryon_number|Барионное число
strangeness|Странность
charmness|Очарование
bottomness|Прелесть
colour_ok|Бесцветный (белый) — может существовать в природе
colour_bad|Цвет не уравновешен — не может существовать отдельно
need_more|Нужны хотя бы два кварка
match|Подходящий адрон
no_match|Этой комбинации нет в таблице — но она может подчиняться правилам
exotic_note|Экзотический адрон (тетракварк / пентакварк)
binding_mass|Сумма масс кварков
hadron_mass|Масса адрона
from_binding|от энергии связи (глюонов)
kinetic|Кинетическая энергия
speed_c|Скорость (% от c)
momentum|Импульс
behind_light|Отставание от света
moon_race|Отставание в гонке до Луны
rev_freq|Частота обращения
dipole_field|Поле диполя
size_m|Размер
since|С
circumference|длина окружности
length|длина
stage|Ступень
timeline|Хронология
now|сейчас
m_source|Источник H⁻
m_north|Северная зона
ramp_time|Время разгона
beam_energy|Энергия пучка
dipole_current|Ток
rev_per_s|Оборотов / с
stored_energy|Энергия / пучок
sync_loss|Потери / оборот
protons_bunch|Протонов / сгусток
n_bunches|Сгустков
emittance|Нормализованный эмиттанс ε (мкм)
crossing_angle|Угол пересечения (мкрад)
lumi|Светимость
pileup|Пайлап μ
beam_size|Размер пучка (IP)
rates|Рождается в секунду
per_hour|в час
view_ring|Кольцо
view_dipole|Сечение диполя
view_lumi|Светимость
view_sync|Синхротронное излучение
proton|протон
electron|электрон
arc|арка
beam1|Пучок 1 (по часовой стрелке)
beam2|Пучок 2 (против часовой стрелки)
rf_label|ВЧ-резонаторы
dump_label|Сброс пучка
cleaning|Очистка пучка
lep_note|LEP, электроны 104,5 ГэВ
lhc_note|БАК, протоны 6,8 ТэВ
energy_gev|Энергия (ГэВ)
loss_ev|Потери за оборот (эВ)
helium|сверхтекучий He, 1,9 K
coil|обмотка NbTi
yoke|железное ярмо
beam_pipe|вакуумная камера
field_lines|поле
process|Процесс
detector|Детектор
new_event|Новое событие
seed|Зерно
pileup_n|Пайлап
b_field|Поле B
view_xy|Поперечный вид (x–y)
view_rz|Продольный вид (r–z)
view_lego|Карта энергии η–φ
reco_objects|Восстановленные объекты
masses|Массы
rare_one_in|≈ одно из {n} столкновений
xs|Сечение
tracks|Треки
obj_e|электрон
obj_mu|мюон
obj_gamma|фотон
obj_jet|джет
obj_bjet|b-джет
fisheye|Лупа
legend|Обозначения
l_e|электрон
l_mu|мюон
l_gamma|фотон
l_had|адрон
l_pu|пайлап
trigger_accept|ТРИГГЕР: ПРИНЯТО
trigger_reject|ТРИГГЕР: ОТКЛОНЕНО
p_ttbar|t t̄ (полулептонный)
p_dijet|КХД-диджет
p_minbias|Минимальный отбор
geo_cms|Типа CMS (3,8 Тл)
geo_atlas|Типа ATLAS (2 Тл)
geo_alice|Типа ALICE (0,5 Тл, TPC)
geo_lhcb|Типа LHCb (передний)
layer_beampipe|вакуумная камера
layer_pixel|пиксели
layer_strip|кремниевые стрипы
layer_solenoid|соленоид
layer_muon|мюонные камеры
forward_note|LHCb — передний спектрометр (2 < η < 5): вид z–x, треки изгибаются в диполе.
vertex_zoom|Лупа вершин
secondary_vtx|● вторичная вершина (b)
drag_hint|тянуть: вращать · колесо: масштаб
jet_members|Частицы джета
particles_n|частиц
displacement|Смещение
jet_note|В b-джетах частицы начинаются в нескольких мм от первичной вершины.
channel|Канал
int_lumi|Интегральная светимость
events|События
events_per_bin|Событий / {w} ГэВ
local_sig|Локальная значимость
combined_sig|Совместная (γγ + 4ℓ)
all_channels|Все каналы
mass_fit|Масса Хиггса (фит)
excess|Избыток
bg_fit|фит фона
bg_pred|фон (моделирование)
data|данные
signal_model|сигнал + фон
discovery|ОТКРЫТИЕ
evidence|СВИДЕТЕЛЬСТВО
p0_title|Локальное p₀
show_signal|Показать модель сигнала
milestone_2011|конец 2011 · 7 ТэВ
milestone_2012_july|4 июля 2012 · 7+8 ТэВ
milestone_2012_end|конец 2012 · 8 ТэВ
milestone_run2|конец Run 2 · 13 ТэВ
toy_note|Упрощённая модель: выходы и фон подогнаны под один эксперимент 2012 года.
br_title|Вероятности распадов Хиггса (m = 125 ГэВ)
lumi_slider|Данные
diagram|Диаграмма
time_arrow|время →
vertices|Вершины
force|Сила
order|Порядок связи
animate_flow|Анимировать поток
line_fermion|фермион
line_antifermion|антифермион
line_photon|фотон
line_gluon|глюон
line_higgs|Хиггс
particle|Частица
momentum_gev|Импульс (ГэВ)
energy_cosmic|Энергия мюона (ГэВ)
survivors|Выжившие
expected|ожидается
half_life|Период полураспада
decay_len|Длина распада
lab_lifetime|Время жизни в лаборатории
altitude|Высота
ground|земля
without_rel|Доходят до земли без относительности
with_rel|Доходят до земли с относительностью
restart|Заново
mode_curve|Закон распада
mode_cosmic|Космические мюоны
mode_length|Длина распада
mode_ladder|Лестница времён жизни
mode_chain|Цепочка распада
scale_hint|масштаб: слои детектора
chain_total|Полная вероятность цепочки
search|Поиск…
n_concepts|{n} понятий
quiz_q|ВОПРОС {i} / {n}
quiz_check|Ответить
quiz_next|Следующий вопрос
quiz_right|Верно!
quiz_wrong|Неверно — правильный ответ: {a}
quiz_score|Счёт: {s} / {n}
quiz_done|Готово! Верно {s} из {n}.
quiz_again|Начать заново
quiz_topic|Тема
quiz_all|Все
learn_more|Подробнее: {t}
beam_protons|Протоны
beam_ions|Ионы свинца
ion_word|ядро
qcd_proton|Внутри протона
qcd_pdf|PDF
qcd_shat|Реальная энергия √ŝ
qcd_lumi|Партонная светимость
qcd_alphas|Бегущая αs
valence|валентные
gluons|глюоны
sea_pairs|пары моря
sea_quarks|морские кварки
momentum_share|Доли импульса
parton_collisions|Глюон–глюонные столкновения (отн.)
frac_above|С √ŝ > {m}
median_shat|Медиана √ŝ
confinement_zone|область конфайнмента
asymptotic_freedom|асимптотическая свобода
lumi_ratio|Отношение gg-светимости / 13,6 ТэВ
ratio_text|Отношение рождения {e} ТэВ / 13,6 ТэВ
alpha_s_label|αs (на масштабе)
gluon_share|Доля импульса у глюонов
sqrt_s_label|Энергия столкновения протонов √s
resolution_q|Разрешение Q
cp_universe|Вселенная
cp_mixing|Осцилляция
cp_asym|CP-асимметрия
cp_ckm|Треугольник CKM
early_universe|Сразу после Большого взрыва
today|Сегодня
matter_left|осталась только материя
asym_ratio|1 000 000 001 кварк : 1 000 000 000 антикварков
matter|материя
antimatter_word|антиматерия
unmixed|всё ещё B
mixed|уже B̄
osc_period|период осцилляции
ckm_caption|Треугольник унитарности: условие унитарности матрицы CKM. Его стороны и углы измеряют в разных распадах; все сходятся в одном треугольнике.
time_speed|Скорость времени
nu_solar|Солнечная проблема
nu_osc|Осцилляция
nu_order|Иерархия масс
antineutrino|Антинейтрино
exp_superk|Super-K (диаметр Земли)
normal_order|Нормальная иерархия
inverted_order|Обратная иерархия
solar_caption|Измеренная доля нейтрино, ожидаемых от Солнца
first_max|Первый максимум осцилляции
nu_energy|Энергия нейтрино
fut_rings|Кольца
fut_compare|Сравнение
fut_magnets|Магниты
lake_geneva|Женевское озеро
rings_note|Схема: БАК и предлагаемый туннель FCC в одном масштабе. Окончательное решение по FCC-ee планируется принять в 2028 году.
cmp_energy|Энергия столкновения
cmp_lumi|Светимость
cmp_higgs|Хиггсов в год
cmp_pileup|Пайлап
cmp_field|Поле диполя
col_lhc|БАК Run 3
col_fccee|FCC-ee (ZH, план)
col_fcchh|FCC-hh (план)
beam_energy_gev|Энергия пучка (ГэВ)
loss_per_turn_gev|Потери за оборот (ГэВ)
turn|оборот
dipole_field_t|Нужное поле диполя (Тл)
fcc_decision|Решение по FCC-ee
session_loaded|Сеанс открыт: {p}
report_title|Отчёт hadronz по уроку
report_generated|Создано
lang_note|Тексты уроков, глоссария и теста пока на турецком и английском; на других языках показывается английский.
"""
