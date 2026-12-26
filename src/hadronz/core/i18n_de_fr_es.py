"""Interface strings in German, French and Spanish (key|text per line). Missing keys fall back to English."""

DE = r"""
app_tagline|Teilchenphysik · CERN · LHC
page_sm|Standardmodell
page_hadron|Hadronen-Werkstatt
page_complex|CERN-Komplex
page_ring|LHC-Ring
page_detector|Kollision & Detektor
page_higgs|Higgs-Entdeckung
page_feynman|Feynman-Diagramme
page_decay|Zerfall & Zeit
page_glossary|Glossar
page_quiz|Quiz
page_qcd|QCD & Proton
page_cp|Materie & Antimaterie
page_neutrino|Neutrino-Oszillationen
page_future|HL-LHC & FCC
sub_sm|17 Elementarteilchen, die Massenleiter und Antimaterie
sub_hadron|Quarks kombinieren, Farbladung ausgleichen, Hadron finden
sub_complex|Die Reise eines Protons von der Wasserstoffflasche bis 6,8 TeV
sub_ring|Magnete, Pakete, Luminosität und Synchrotronstrahlung
sub_detector|Ereignisse in CMS-, ATLAS-, ALICE- und LHCb-ähnlichen Detektoren
sub_higgs|Der Buckel erscheint, während die Daten von 2011–2012 wachsen
sub_feynman|Die Bildsprache der Wechselwirkungen
sub_decay|Lebensdauern, Zeitdilatation und Zerfallsketten
sub_glossary|Jeder Begriff der App, auch in einfacher Sprache
sub_quiz|Teste, was du gelernt hast
sub_qcd|Partonen, PDFs, die wirklich kollidierende Energie und das laufende αs
sub_cp|CP-Verletzung, B-Oszillationen, sin 2β und das CKM-Dreieck
sub_neutrino|Drei Flavours, PMNS-Mischung, Baselines echter Experimente
sub_future|Die nächsten Collider, mit denselben Rechnern
module|MODUL
learn|LERNEN
guide|LEITFADEN
step_of|SCHRITT {i} / {n}
concepts_here|Begriffe in diesem Schritt
concept|Begriff
explain_simply|Einfach erklären
open_in_glossary|Im Glossar öffnen
play|Abspielen
pause|Pause
prev_step|Vorheriger Schritt
next_step|Nächster Schritt
first_step|Erster Schritt
last_step|Letzter Schritt
speed|Tempo
auto_advance|Schritte automatisch weiterschalten
status_ready|Bereit
m_file|&Datei
m_view|&Ansicht
m_play|&Wiedergabe
m_modules|&Module
m_learn|&Lernen
m_help|&Hilfe
a_export_png|Ansicht als PNG speichern…
a_export_event|Ereignis als JSON exportieren…
a_settings|Einstellungen…
a_quit|Beenden
a_theme|Design
a_language|Sprache
a_bigger|Größerer Text
a_smaller|Kleinerer Text
a_reset_size|Textgröße zurücksetzen
a_guide_panel|Leitfaden-Leiste
a_fullscreen|Vollbild
a_glossary|Glossar
a_quiz|Quiz
a_simple_first|Begriffe zuerst einfach erklären
a_shortcuts|Tastenkürzel
a_check_updates|Nach Updates suchen…
a_release_notes|Versionshinweise
a_report|Problem melden
a_about|Über hadronz
a_website|Projektseite
a_sources|Datenquellen
a_open_session|Sitzung öffnen…
a_save_session|Sitzung speichern…
a_pdf_report|Lektionsbericht (PDF)…
a_web|Web-Version
theme_observatory|Observatorium
theme_bubble|Blasenkammer
theme_paper|Laborbuch
theme_contrast|Hoher Kontrast
settings|Einstellungen
s_general|Allgemein
s_appearance|Darstellung
s_simulation|Simulation
s_learning|Lernen
s_updates|Updates
s_language|Sprache der Oberfläche
s_start_page|Mit Modul beginnen
s_restore|Mit dem zuletzt geöffneten Modul beginnen
s_theme|Design
s_text_size|Textgröße
s_ui_font|Schrift der Oberfläche
s_font_bundled|Inter (mitgeliefert)
s_font_system|Systemschrift
s_anim|Animationstempo
s_detector|Standarddetektor
s_pileup|Standard-Pile-up (zusätzliche Kollisionen)
s_bfield|Magnetfeld-Faktor
s_fisheye|Inneren Bereich in Ereignisbildern vergrößern
s_simple_first|Begriffskarten in einfacher Sprache öffnen
s_auto|Schritte beim Abspielen automatisch weiterschalten
s_step_secs|Schrittdauer (s)
s_check_start|Beim Start nach Updates suchen (einmal täglich)
ok|OK
cancel|Abbrechen
apply|Anwenden
close|Schließen
reset_defaults|Standard wiederherstellen
upd_title|Updates
upd_checking|PyPI wird geprüft…
upd_latest|Du hast die neueste Version ({v}).
upd_new|Neue Version verfügbar: {new} (du hast {cur}).
upd_fail|Prüfung fehlgeschlagen: {e}
upd_install|Jetzt aktualisieren
upd_cmd|Auf der Kommandozeile: {cmd}
upd_done|Aktualisiert. Starte hadronz neu, damit die Änderungen wirksam werden.
upd_frozen|Dies ist eine portable Version. Lade die neue Version von der GitHub-Release-Seite.
about_text|Eine Lern-App, die Teilchenphysik, CERN und den LHC mit Simulationen vermittelt.
about_data|Teilchendaten: PDG 2024. Beschleuniger- und Detektorwerte: Veröffentlichungen von CERN, ATLAS und CMS. Ereignisgenerator und Higgs-Daten sind vereinfachte Lehrmodelle.
about_fonts|Schriften: Inter, Space Grotesk, JetBrains Mono (SIL OFL 1.1).
shortcuts|Tastenkürzel
sc_play|Abspielen / Pause
sc_steps|Vorheriger / nächster Schritt
sc_ends|Erster / letzter Schritt
sc_modules|Module wechseln
sc_new_event|Neues Ereignis (Detektor)
sc_glossary|Glossar
sc_size|Textgröße
sc_full|Vollbild
saved_to|Gespeichert: {p}
mass|Masse
charge|Ladung
spin|Spin
lifetime|Lebensdauer
width|Breite
generation_n|Generation {n}
decays|Zerfälle
stable|stabil
discovered|Entdeckt
quark_content|Quarkinhalt
forces_felt|Wirkende Kräfte
f_strong|stark
f_em|elektromagnetisch
f_weak|schwach
k_quark|Quark
k_lepton|Lepton
k_gauge|Eichboson
k_scalar|skalares Boson
k_meson|Meson
k_baryon|Baryon
show_anti|Antiteilchen
view_grid|Tabelle
view_ladder|Massenleiter
band_quarks|QUARKS
band_leptons|LEPTONEN
hadrons_strip|Hadronen
fermions|FERMIONEN · Materie
bosons|BOSONEN · KRAFT
gen_label|GENERATION {n}
massless|masselos
nu_mass_note|< 0,8 eV (Obergrenze)
add_quark|Quark hinzufügen
add_antiquark|Antiquark hinzufügen
clear|Leeren
undo|Rückgängig
baryon_number|Baryonenzahl
strangeness|Strangeness
charmness|Charm
bottomness|Bottomness
colour_ok|Farbneutral (weiß) – kann in der Natur existieren
colour_bad|Farbe gleicht sich nicht aus – kann nicht allein existieren
need_more|Mindestens zwei Quarks nötig
match|Passendes Hadron
no_match|Diese Kombination steht nicht in der Tabelle – kann die Regeln aber erfüllen
exotic_note|Exotisches Hadron (Tetraquark / Pentaquark)
binding_mass|Summe der Quarkmassen
hadron_mass|Hadronmasse
from_binding|aus Bindungsenergie (Gluonen)
kinetic|Kinetische Energie
speed_c|Geschwindigkeit (% von c)
momentum|Impuls
behind_light|Hinter dem Licht
moon_race|Rückstand beim Mondrennen
rev_freq|Umlauffrequenz
dipole_field|Dipolfeld
size_m|Größe
since|Seit
circumference|Umfang
length|Länge
stage|Stufe
timeline|Zeitleiste
now|jetzt
m_source|H⁻-Quelle
m_north|Nordareal
ramp_time|Rampenzeit
beam_energy|Strahlenergie
dipole_current|Strom
rev_per_s|Umläufe / s
stored_energy|Energie / Strahl
sync_loss|Verlust / Umlauf
protons_bunch|Protonen / Paket
n_bunches|Pakete
emittance|Normierte Emittanz ε (μm)
crossing_angle|Kreuzungswinkel (μrad)
lumi|Luminosität
beam_size|Strahlgröße (IP)
rates|Pro Sekunde erzeugt
per_hour|pro Stunde
view_ring|Ring
view_dipole|Dipolquerschnitt
view_lumi|Luminosität
view_sync|Synchrotronstrahlung
proton|Proton
electron|Elektron
arc|Bogen
beam1|Strahl 1 (im Uhrzeigersinn)
beam2|Strahl 2 (gegen den Uhrzeigersinn)
rf_label|HF-Kavitäten
dump_label|Strahlabsorber
cleaning|Strahlreinigung
lep_note|LEP 104,5 GeV Elektronen
lhc_note|LHC 6,8 TeV Protonen
energy_gev|Energie (GeV)
loss_ev|Verlust pro Umlauf (eV)
helium|suprafluides He, 1,9 K
coil|NbTi-Spule
yoke|Eisenjoch
beam_pipe|Strahlrohr
field_lines|Feld
process|Prozess
detector|Detektor
new_event|Neues Ereignis
seed|Startwert
b_field|B-Feld
view_xy|Transversalansicht (x–y)
view_rz|Längsansicht (r–z)
view_lego|η–φ-Energiekarte
reco_objects|Rekonstruierte Objekte
masses|Massen
rare_one_in|≈ eine von {n} Kollisionen
xs|Wirkungsquerschnitt
tracks|Spuren
obj_e|Elektron
obj_mu|Myon
obj_gamma|Photon
fisheye|Lupe
legend|Legende
l_e|Elektron
l_mu|Myon
l_gamma|Photon
l_had|Hadron
trigger_accept|TRIGGER: ANGENOMMEN
trigger_reject|TRIGGER: ABGELEHNT
p_ttbar|t t̄ (semileptonisch)
p_dijet|QCD-Dijet
geo_cms|CMS-ähnlich (3,8 T)
geo_atlas|ATLAS-ähnlich (2 T)
geo_alice|ALICE-ähnlich (0,5 T, TPC)
geo_lhcb|LHCb-ähnlich (vorwärts)
layer_beampipe|Strahlrohr
layer_pixel|Pixel
layer_strip|Siliziumstreifen
layer_solenoid|Solenoid
layer_muon|Myonkammern
forward_note|LHCb ist ein Vorwärtsspektrometer (2 < η < 5): z–x-Ansicht, Spuren biegen im Dipol ab.
vertex_zoom|Vertex-Lupe
secondary_vtx|● Sekundärvertex (b)
drag_hint|Ziehen: drehen · Rad: zoomen
jet_members|Teilchen des Jets
particles_n|Teilchen
displacement|Versatz
jet_note|In b-Jets beginnen die Teilchen einige mm vom Primärvertex entfernt.
channel|Kanal
int_lumi|Integrierte Luminosität
events|Ereignisse
events_per_bin|Ereignisse / {w} GeV
local_sig|Lokale Signifikanz
combined_sig|Kombiniert (γγ + 4ℓ)
all_channels|Alle Kanäle
mass_fit|Higgs-Masse (Fit)
excess|Überschuss
bg_fit|Untergrund-Fit
bg_pred|Untergrund (Simulation)
data|Daten
signal_model|Signal + Untergrund
discovery|ENTDECKUNG
evidence|EVIDENZ
p0_title|Lokales p₀
show_signal|Signalmodell zeigen
milestone_2011|Ende 2011 · 7 TeV
milestone_2012_july|4. Juli 2012 · 7+8 TeV
milestone_2012_end|Ende 2012 · 8 TeV
milestone_run2|Ende Run 2 · 13 TeV
toy_note|Vereinfachtes Modell: Ausbeuten und Untergrund an ein Experiment von 2012 angepasst.
br_title|Higgs-Verzweigungsverhältnisse (m = 125 GeV)
lumi_slider|Daten
diagram|Diagramm
time_arrow|Zeit →
vertices|Vertizes
force|Kraft
order|Kopplungsordnung
animate_flow|Fluss animieren
line_fermion|Fermion
line_antifermion|Antifermion
line_photon|Photon
line_gluon|Gluon
particle|Teilchen
momentum_gev|Impuls (GeV)
energy_cosmic|Myonenergie (GeV)
survivors|Überlebend
expected|erwartet
half_life|Halbwertszeit
decay_len|Zerfallslänge
lab_lifetime|Laborlebensdauer
altitude|Höhe
ground|Boden
without_rel|Erreichen den Boden ohne Relativität
with_rel|Erreichen den Boden mit Relativität
restart|Neustart
mode_curve|Zerfallsgesetz
mode_cosmic|Kosmische Myonen
mode_length|Zerfallslänge
mode_ladder|Lebensdauerleiter
mode_chain|Zerfallskette
scale_hint|Maßstab: Detektorlagen
chain_total|Gesamtwahrscheinlichkeit der Kette
search|Suchen…
n_concepts|{n} Begriffe
quiz_q|FRAGE {i} / {n}
quiz_check|Antworten
quiz_next|Nächste Frage
quiz_right|Richtig!
quiz_wrong|Falsch – richtig ist: {a}
quiz_score|Punkte: {s} / {n}
quiz_done|Fertig! {s} / {n} richtig.
quiz_again|Neu beginnen
quiz_topic|Thema
quiz_all|Alle
learn_more|Mehr dazu: {t}
beam_protons|Protonen
beam_ions|Bleiionen
ion_word|Kern
qcd_proton|Im Proton
qcd_shat|Echte Energie √ŝ
qcd_lumi|Partonluminosität
qcd_alphas|Laufendes αs
valence|Valenz
gluons|Gluonen
sea_pairs|Seepaare
sea_quarks|Seequarks
momentum_share|Impulsanteile
parton_collisions|Gluon–Gluon-Kollisionen (relativ)
frac_above|Mit √ŝ > {m}
median_shat|Median √ŝ
confinement_zone|Confinement-Bereich
asymptotic_freedom|asymptotische Freiheit
lumi_ratio|gg-Luminositätsverhältnis / 13,6 TeV
ratio_text|Produktionsverhältnis {e} TeV / 13,6 TeV
alpha_s_label|αs (an der Skala)
gluon_share|Impulsanteil der Gluonen
sqrt_s_label|Proton-Kollisionsenergie √s
resolution_q|Auflösung Q
cp_universe|Universum
cp_mixing|Oszillation
cp_asym|CP-Asymmetrie
cp_ckm|CKM-Dreieck
early_universe|Kurz nach dem Urknall
today|Heute
matter_left|nur Materie ist übrig
asym_ratio|1 000 000 001 Quarks : 1 000 000 000 Antiquarks
matter|Materie
antimatter_word|Antimaterie
unmixed|noch B
mixed|jetzt B̄
osc_period|Oszillationsperiode
ckm_caption|Das Unitaritätsdreieck: eine Unitaritätsbedingung der CKM-Matrix. Seiten und Winkel werden in verschiedenen Zerfällen gemessen; alle treffen sich im selben Dreieck.
time_speed|Zeittempo
nu_solar|Sonnenproblem
nu_osc|Oszillation
nu_order|Massenordnung
antineutrino|Antineutrino
exp_superk|Super-K (Erddurchmesser)
normal_order|Normale Ordnung
inverted_order|Invertierte Ordnung
solar_caption|Gemessener Anteil der von der Sonne erwarteten Neutrinos
first_max|Erstes Oszillationsmaximum
nu_energy|Neutrinoenergie
fut_rings|Ringe
fut_compare|Vergleich
fut_magnets|Magnete
lake_geneva|Genfersee
rings_note|Schematisch: LHC und der vorgeschlagene FCC-Tunnel im selben Maßstab. Eine endgültige Entscheidung über den FCC-ee ist für 2028 angestrebt.
cmp_energy|Kollisionsenergie
cmp_lumi|Luminosität
cmp_higgs|Higgs pro Jahr
cmp_field|Dipolfeld
beam_energy_gev|Strahlenergie (GeV)
loss_per_turn_gev|Verlust pro Umlauf (GeV)
turn|Umlauf
dipole_field_t|Benötigtes Dipolfeld (T)
fcc_decision|FCC-ee-Entscheidung
session_loaded|Sitzung geöffnet: {p}
report_title|hadronz-Lektionsbericht
report_generated|Erstellt
lang_note|Lektions-, Glossar- und Quiztexte gibt es vorerst auf Türkisch und Englisch; andere Sprachen zeigen Englisch.
"""

FR = r"""
app_tagline|physique des particules · CERN · LHC
page_sm|Modèle standard
page_hadron|Atelier des hadrons
page_complex|Complexe du CERN
page_ring|Anneau du LHC
page_detector|Collision et détecteur
page_higgs|Découverte du Higgs
page_feynman|Diagrammes de Feynman
page_decay|Désintégration et temps
page_glossary|Glossaire
page_quiz|Quiz
page_qcd|QCD et proton
page_cp|Matière et antimatière
page_neutrino|Oscillations des neutrinos
page_future|HL-LHC et FCC
sub_sm|17 particules élémentaires, l'échelle des masses et l'antimatière
sub_hadron|Combinez des quarks, équilibrez la couleur, trouvez votre hadron
sub_complex|Le voyage d'un proton, de la bouteille d'hydrogène à 6,8 TeV
sub_ring|Aimants, paquets, luminosité et rayonnement synchrotron
sub_detector|Événements dans des détecteurs de type CMS, ATLAS, ALICE et LHCb
sub_higgs|La bosse apparaît à mesure que les données 2011–2012 s'accumulent
sub_feynman|Le langage graphique des interactions
sub_decay|Durées de vie, dilatation du temps et chaînes de désintégration
sub_glossary|Chaque notion de l'application, aussi en langage simple
sub_quiz|Testez ce que vous avez appris
sub_qcd|Partons, PDF, l'énergie qui entre vraiment en collision et αs qui varie
sub_cp|Violation de CP, oscillations des B, sin 2β et triangle CKM
sub_neutrino|Trois saveurs, mélange PMNS, distances des vraies expériences
sub_future|Les prochains collisionneurs, avec les mêmes calculateurs
module|MODULE
learn|APPRENDRE
guide|GUIDE
step_of|ÉTAPE {i} / {n}
concepts_here|Notions de cette étape
concept|Notion
explain_simply|Expliquer simplement
open_in_glossary|Ouvrir dans le glossaire
play|Lire
pause|Pause
prev_step|Étape précédente
next_step|Étape suivante
first_step|Première étape
last_step|Dernière étape
speed|Vitesse
auto_advance|Avancer automatiquement
status_ready|Prêt
m_file|&Fichier
m_view|&Affichage
m_play|&Lecture
m_modules|&Modules
m_learn|A&pprendre
m_help|&Aide
a_export_png|Enregistrer la vue en PNG…
a_export_event|Exporter l'événement en JSON…
a_settings|Paramètres…
a_quit|Quitter
a_theme|Thème
a_language|Langue
a_bigger|Texte plus grand
a_smaller|Texte plus petit
a_reset_size|Taille de texte par défaut
a_guide_panel|Panneau guide
a_fullscreen|Plein écran
a_glossary|Glossaire
a_quiz|Quiz
a_simple_first|Expliquer d'abord simplement
a_shortcuts|Raccourcis clavier
a_check_updates|Rechercher des mises à jour…
a_release_notes|Notes de version
a_report|Signaler un problème
a_about|À propos de hadronz
a_website|Page du projet
a_sources|Sources des données
a_open_session|Ouvrir une session…
a_save_session|Enregistrer la session…
a_pdf_report|Rapport de leçon (PDF)…
a_web|Version web
theme_observatory|Observatoire
theme_bubble|Chambre à bulles
theme_paper|Cahier de labo
theme_contrast|Contraste élevé
settings|Paramètres
s_general|Général
s_appearance|Apparence
s_simulation|Simulation
s_learning|Apprentissage
s_updates|Mises à jour
s_language|Langue de l'interface
s_start_page|Démarrer avec le module
s_restore|Démarrer avec le dernier module ouvert
s_theme|Thème
s_text_size|Taille du texte
s_ui_font|Police de l'interface
s_font_bundled|Inter (incluse)
s_font_system|Police du système
s_anim|Vitesse d'animation
s_detector|Détecteur par défaut
s_pileup|Empilement par défaut (collisions en plus)
s_bfield|Facteur de champ magnétique
s_fisheye|Agrandir la zone centrale des affichages d'événements
s_simple_first|Ouvrir les fiches en langage simple
s_auto|Avancer automatiquement pendant la lecture
s_step_secs|Durée d'une étape (s)
s_check_start|Rechercher des mises à jour au démarrage (une fois par jour)
ok|OK
cancel|Annuler
apply|Appliquer
close|Fermer
reset_defaults|Valeurs par défaut
upd_title|Mises à jour
upd_checking|Vérification sur PyPI…
upd_latest|Vous avez la dernière version ({v}).
upd_new|Nouvelle version disponible : {new} (vous avez {cur}).
upd_fail|Vérification impossible : {e}
upd_install|Mettre à jour
upd_cmd|En ligne de commande : {cmd}
upd_done|Mis à jour. Redémarrez hadronz pour appliquer les changements.
upd_frozen|Version portable : téléchargez la nouvelle version sur la page des versions GitHub.
about_text|Une application éducative qui enseigne la physique des particules, le CERN et le LHC par la simulation.
about_data|Données des particules : PDG 2024. Valeurs des accélérateurs et détecteurs : publications du CERN, d'ATLAS et de CMS. Le générateur d'événements et les données du Higgs sont des modèles pédagogiques simplifiés.
about_fonts|Polices : Inter, Space Grotesk, JetBrains Mono (SIL OFL 1.1).
shortcuts|Raccourcis clavier
sc_play|Lire / pause
sc_steps|Étape précédente / suivante
sc_ends|Première / dernière étape
sc_modules|Changer de module
sc_new_event|Nouvel événement (détecteur)
sc_glossary|Glossaire
sc_size|Taille du texte
sc_full|Plein écran
saved_to|Enregistré : {p}
mass|Masse
charge|Charge
spin|Spin
lifetime|Durée de vie
width|Largeur
generation_n|Génération {n}
decays|Désintégrations
stable|stable
discovered|Découverte
quark_content|Contenu en quarks
forces_felt|Forces ressenties
f_strong|forte
f_em|électromagnétique
f_weak|faible
k_quark|quark
k_lepton|lepton
k_gauge|boson de jauge
k_scalar|boson scalaire
k_meson|méson
k_baryon|baryon
show_anti|Antiparticules
view_grid|Tableau
view_ladder|Échelle des masses
band_quarks|QUARKS
band_leptons|LEPTONS
hadrons_strip|Hadrons
fermions|FERMIONS · matière
bosons|BOSONS · FORCE
gen_label|GÉNÉRATION {n}
massless|sans masse
nu_mass_note|< 0,8 eV (limite supérieure)
add_quark|Ajouter un quark
add_antiquark|Ajouter un antiquark
clear|Effacer
undo|Annuler
baryon_number|Nombre baryonique
strangeness|Étrangeté
charmness|Charme
bottomness|Beauté
colour_ok|Incolore (blanc) – peut exister dans la nature
colour_bad|La couleur ne s'équilibre pas – ne peut exister seul
need_more|Il faut au moins deux quarks
match|Hadron correspondant
no_match|Cette combinaison n'est pas dans le tableau – mais elle peut respecter les règles
exotic_note|Hadron exotique (tétraquark / pentaquark)
binding_mass|Somme des masses des quarks
hadron_mass|Masse du hadron
from_binding|de l'énergie de liaison (gluons)
kinetic|Énergie cinétique
speed_c|Vitesse (% de c)
momentum|Impulsion
behind_light|Retard sur la lumière
moon_race|Retard dans la course vers la Lune
rev_freq|Fréquence de révolution
dipole_field|Champ dipolaire
size_m|Taille
since|Depuis
circumference|circonférence
length|longueur
stage|Étape
timeline|Chronologie
now|maintenant
m_source|Source H⁻
m_north|Zone Nord
ramp_time|Temps de rampe
beam_energy|Énergie du faisceau
dipole_current|Courant
rev_per_s|Tours / s
stored_energy|Énergie / faisceau
sync_loss|Perte / tour
protons_bunch|Protons / paquet
n_bunches|Paquets
emittance|Émittance normalisée ε (μm)
crossing_angle|Angle de croisement (μrad)
lumi|Luminosité
beam_size|Taille du faisceau (IP)
rates|Produits par seconde
per_hour|par heure
view_ring|Anneau
view_dipole|Coupe du dipôle
view_lumi|Luminosité
view_sync|Rayonnement synchrotron
proton|proton
electron|électron
arc|arc
beam1|Faisceau 1 (sens horaire)
beam2|Faisceau 2 (sens antihoraire)
rf_label|Cavités RF
dump_label|Arrêt du faisceau
cleaning|Nettoyage du faisceau
lep_note|LEP, électrons de 104,5 GeV
lhc_note|LHC, protons de 6,8 TeV
energy_gev|Énergie (GeV)
loss_ev|Perte par tour (eV)
helium|He superfluide, 1,9 K
coil|bobine NbTi
yoke|culasse en fer
beam_pipe|tube à vide
field_lines|champ
process|Processus
detector|Détecteur
new_event|Nouvel événement
seed|Graine
pileup_n|Empilement
b_field|Champ B
view_xy|Vue transverse (x–y)
view_rz|Vue longitudinale (r–z)
view_lego|Carte d'énergie η–φ
reco_objects|Objets reconstruits
masses|Masses
rare_one_in|≈ une collision sur {n}
xs|Section efficace
tracks|Traces
obj_e|électron
obj_mu|muon
obj_gamma|photon
fisheye|Loupe
legend|Légende
l_e|électron
l_mu|muon
l_gamma|photon
l_had|hadron
l_pu|empilement
trigger_accept|DÉCLENCHEUR : ACCEPTÉ
trigger_reject|DÉCLENCHEUR : REJETÉ
p_ttbar|t t̄ (semi-leptonique)
p_dijet|Dijet QCD
p_minbias|Biais minimum
geo_cms|Type CMS (3,8 T)
geo_atlas|Type ATLAS (2 T)
geo_alice|Type ALICE (0,5 T, TPC)
geo_lhcb|Type LHCb (vers l'avant)
layer_beampipe|tube à vide
layer_pixel|pixels
layer_strip|pistes de silicium
layer_solenoid|solénoïde
layer_muon|chambres à muons
forward_note|LHCb est un spectromètre vers l'avant (2 < η < 5) : vue z–x, les traces se courbent dans le dipôle.
vertex_zoom|Loupe des vertex
secondary_vtx|● vertex secondaire (b)
drag_hint|glisser : tourner · molette : zoomer
jet_members|Particules du jet
particles_n|particules
displacement|Déplacement
jet_note|Dans les jets b, les particules partent à quelques mm du vertex primaire.
channel|Canal
int_lumi|Luminosité intégrée
events|Événements
events_per_bin|Événements / {w} GeV
local_sig|Signification locale
combined_sig|Combinée (γγ + 4ℓ)
all_channels|Tous les canaux
mass_fit|Masse du Higgs (ajustement)
excess|Excès
bg_fit|ajustement du bruit de fond
bg_pred|bruit de fond (simulation)
data|données
signal_model|signal + bruit de fond
discovery|DÉCOUVERTE
evidence|INDICE FORT
p0_title|p₀ local
show_signal|Afficher le modèle de signal
milestone_2011|fin 2011 · 7 TeV
milestone_2012_july|4 juillet 2012 · 7+8 TeV
milestone_2012_end|fin 2012 · 8 TeV
milestone_run2|fin du Run 2 · 13 TeV
toy_note|Modèle simplifié : rendements et bruit de fond ajustés sur une expérience de 2012.
br_title|Rapports d'embranchement du Higgs (m = 125 GeV)
lumi_slider|Données
diagram|Diagramme
time_arrow|temps →
vertices|Vertex
force|Force
order|Ordre de couplage
animate_flow|Animer le flux
line_fermion|fermion
line_antifermion|antifermion
line_photon|photon
line_gluon|gluon
particle|Particule
momentum_gev|Impulsion (GeV)
energy_cosmic|Énergie du muon (GeV)
survivors|Survivants
expected|attendu
half_life|Demi-vie
decay_len|Longueur de désintégration
lab_lifetime|Durée de vie au labo
altitude|Altitude
ground|sol
without_rel|Arrivent au sol sans relativité
with_rel|Arrivent au sol avec la relativité
restart|Recommencer
mode_curve|Loi de désintégration
mode_cosmic|Muons cosmiques
mode_length|Longueur de désintégration
mode_ladder|Échelle des durées de vie
mode_chain|Chaîne de désintégration
scale_hint|échelle : couches du détecteur
chain_total|Probabilité totale de la chaîne
search|Rechercher…
n_concepts|{n} notions
quiz_q|QUESTION {i} / {n}
quiz_check|Répondre
quiz_next|Question suivante
quiz_right|Correct !
quiz_wrong|Faux – la bonne réponse : {a}
quiz_score|Score : {s} / {n}
quiz_done|Terminé ! {s} / {n} correctes.
quiz_again|Recommencer
quiz_topic|Sujet
quiz_all|Tout
learn_more|En savoir plus : {t}
beam_protons|Protons
beam_ions|Ions de plomb
ion_word|noyau
qcd_proton|Dans le proton
qcd_shat|Énergie réelle √ŝ
qcd_lumi|Luminosité partonique
qcd_alphas|αs qui varie
valence|valence
gluons|gluons
sea_pairs|paires de la mer
sea_quarks|quarks de la mer
momentum_share|Parts d'impulsion
parton_collisions|Collisions gluon–gluon (relatives)
frac_above|Avec √ŝ > {m}
median_shat|√ŝ médian
confinement_zone|zone de confinement
asymptotic_freedom|liberté asymptotique
lumi_ratio|Rapport de luminosité gg / 13,6 TeV
ratio_text|Rapport de production {e} TeV / 13,6 TeV
alpha_s_label|αs (à l'échelle)
gluon_share|Part d'impulsion des gluons
sqrt_s_label|Énergie de collision des protons √s
resolution_q|Résolution Q
cp_universe|Univers
cp_mixing|Oscillation
cp_asym|Asymétrie CP
cp_ckm|Triangle CKM
early_universe|Juste après le Big Bang
today|Aujourd'hui
matter_left|il ne reste que de la matière
asym_ratio|1 000 000 001 quarks : 1 000 000 000 antiquarks
matter|matière
antimatter_word|antimatière
unmixed|encore B
mixed|devenu B̄
osc_period|période d'oscillation
ckm_caption|Le triangle d'unitarité : une condition d'unitarité de la matrice CKM. Ses côtés et angles sont mesurés dans différentes désintégrations ; tous se rejoignent dans le même triangle.
time_speed|Vitesse du temps
nu_solar|Problème solaire
nu_osc|Oscillation
nu_order|Ordre des masses
antineutrino|Antineutrino
exp_superk|Super-K (diamètre terrestre)
normal_order|Ordre normal
inverted_order|Ordre inversé
solar_caption|Fraction mesurée des neutrinos attendus du Soleil
first_max|Premier maximum d'oscillation
nu_energy|Énergie du neutrino
fut_rings|Anneaux
fut_compare|Comparaison
fut_magnets|Aimants
lake_geneva|Lac Léman
rings_note|Schéma : le LHC et le tunnel proposé du FCC à la même échelle. Une décision finale sur le FCC-ee est visée pour 2028.
cmp_energy|Énergie de collision
cmp_lumi|Luminosité
cmp_higgs|Higgs par an
cmp_pileup|Empilement
cmp_field|Champ dipolaire
col_fccee|FCC-ee (ZH, projet)
col_fcchh|FCC-hh (projet)
beam_energy_gev|Énergie du faisceau (GeV)
loss_per_turn_gev|Perte par tour (GeV)
turn|tour
dipole_field_t|Champ dipolaire nécessaire (T)
fcc_decision|Décision FCC-ee
session_loaded|Session ouverte : {p}
report_title|Rapport de leçon hadronz
report_generated|Généré le
lang_note|Les textes des leçons, du glossaire et du quiz sont pour l'instant en turc et en anglais ; les autres langues affichent l'anglais.
"""

ES = r"""
app_tagline|física de partículas · CERN · LHC
page_sm|Modelo Estándar
page_hadron|Taller de hadrones
page_complex|Complejo del CERN
page_ring|Anillo del LHC
page_detector|Colisión y detector
page_higgs|Descubrimiento del Higgs
page_feynman|Diagramas de Feynman
page_decay|Desintegración y tiempo
page_glossary|Glosario
page_quiz|Cuestionario
page_qcd|QCD y el protón
page_cp|Materia y antimateria
page_neutrino|Oscilaciones de neutrinos
page_future|HL-LHC y FCC
sub_sm|17 partículas elementales, la escalera de masas y la antimateria
sub_hadron|Combina quarks, equilibra la carga de color, encuentra tu hadrón
sub_complex|El viaje de un protón desde una botella de hidrógeno hasta 6,8 TeV
sub_ring|Imanes, paquetes, luminosidad y radiación sincrotrón
sub_detector|Sucesos en detectores tipo CMS, ATLAS, ALICE y LHCb
sub_higgs|El bulto aparece a medida que crecen los datos de 2011–2012
sub_feynman|El lenguaje gráfico de las interacciones
sub_decay|Vidas medias, dilatación del tiempo y cadenas de desintegración
sub_glossary|Cada concepto de la aplicación, también en lenguaje sencillo
sub_quiz|Pon a prueba lo que has aprendido
sub_qcd|Partones, PDF, la energía que realmente choca y el αs que corre
sub_cp|Violación de CP, oscilaciones de B, sin 2β y el triángulo CKM
sub_neutrino|Tres sabores, mezcla PMNS, distancias de experimentos reales
sub_future|Los próximos colisionadores, con las mismas calculadoras
module|MÓDULO
learn|APRENDER
guide|GUÍA
step_of|PASO {i} / {n}
concepts_here|Conceptos de este paso
concept|Concepto
explain_simply|Explicar sencillo
open_in_glossary|Abrir en el glosario
play|Reproducir
pause|Pausa
prev_step|Paso anterior
next_step|Paso siguiente
first_step|Primer paso
last_step|Último paso
speed|Velocidad
auto_advance|Avanzar pasos automáticamente
status_ready|Listo
m_file|&Archivo
m_view|&Ver
m_play|&Reproducción
m_modules|&Módulos
m_learn|A&prender
m_help|A&yuda
a_export_png|Guardar vista como PNG…
a_export_event|Exportar suceso como JSON…
a_settings|Ajustes…
a_quit|Salir
a_theme|Tema
a_language|Idioma
a_bigger|Texto más grande
a_smaller|Texto más pequeño
a_reset_size|Restablecer tamaño de texto
a_guide_panel|Panel de guía
a_fullscreen|Pantalla completa
a_glossary|Glosario
a_quiz|Cuestionario
a_simple_first|Explicar primero de forma sencilla
a_shortcuts|Atajos de teclado
a_check_updates|Buscar actualizaciones…
a_release_notes|Notas de la versión
a_report|Informar de un problema
a_about|Acerca de hadronz
a_website|Página del proyecto
a_sources|Fuentes de datos
a_open_session|Abrir sesión…
a_save_session|Guardar sesión…
a_pdf_report|Informe de la lección (PDF)…
a_web|Versión web
theme_observatory|Observatorio
theme_bubble|Cámara de burbujas
theme_paper|Cuaderno de laboratorio
theme_contrast|Alto contraste
settings|Ajustes
s_general|General
s_appearance|Apariencia
s_simulation|Simulación
s_learning|Aprendizaje
s_updates|Actualizaciones
s_language|Idioma de la interfaz
s_start_page|Empezar con el módulo
s_restore|Empezar con el último módulo abierto
s_theme|Tema
s_text_size|Tamaño del texto
s_ui_font|Fuente de la interfaz
s_font_bundled|Inter (incluida)
s_font_system|Fuente del sistema
s_anim|Velocidad de animación
s_detector|Detector predeterminado
s_pileup|Pile-up predeterminado (colisiones extra)
s_bfield|Factor del campo magnético
s_fisheye|Ampliar la zona interior en las vistas de sucesos
s_simple_first|Abrir las fichas en lenguaje sencillo
s_auto|Avanzar pasos automáticamente al reproducir
s_step_secs|Duración del paso (s)
s_check_start|Buscar actualizaciones al iniciar (una vez al día)
ok|Aceptar
cancel|Cancelar
apply|Aplicar
close|Cerrar
reset_defaults|Restaurar valores
upd_title|Actualizaciones
upd_checking|Consultando PyPI…
upd_latest|Tienes la última versión ({v}).
upd_new|Hay una versión nueva: {new} (tienes {cur}).
upd_fail|No se pudo comprobar: {e}
upd_install|Actualizar ahora
upd_cmd|Desde la línea de comandos: {cmd}
upd_done|Actualizado. Reinicia hadronz para aplicar los cambios.
upd_frozen|Esta es una versión portátil. Descarga la nueva desde la página de versiones de GitHub.
about_text|Una aplicación educativa que enseña física de partículas, el CERN y el LHC con simulaciones.
about_data|Datos de partículas: PDG 2024. Valores de aceleradores y detectores: publicaciones del CERN, ATLAS y CMS. El generador de sucesos y los datos del Higgs son modelos didácticos simplificados.
about_fonts|Fuentes: Inter, Space Grotesk, JetBrains Mono (SIL OFL 1.1).
shortcuts|Atajos de teclado
sc_play|Reproducir / pausa
sc_steps|Paso anterior / siguiente
sc_ends|Primer / último paso
sc_modules|Cambiar de módulo
sc_new_event|Nuevo suceso (detector)
sc_glossary|Glosario
sc_size|Tamaño del texto
sc_full|Pantalla completa
saved_to|Guardado: {p}
mass|Masa
charge|Carga
spin|Espín
lifetime|Vida media
width|Anchura
generation_n|Generación {n}
decays|Desintegraciones
stable|estable
discovered|Descubierta
quark_content|Contenido de quarks
forces_felt|Fuerzas que siente
f_strong|fuerte
f_em|electromagnética
f_weak|débil
k_quark|quark
k_lepton|leptón
k_gauge|bosón gauge
k_scalar|bosón escalar
k_meson|mesón
k_baryon|barión
show_anti|Antipartículas
view_grid|Tabla
view_ladder|Escalera de masas
band_quarks|QUARKS
band_leptons|LEPTONES
hadrons_strip|Hadrones
fermions|FERMIONES · materia
bosons|BOSONES · FUERZA
gen_label|GENERACIÓN {n}
massless|sin masa
nu_mass_note|< 0,8 eV (límite superior)
add_quark|Añadir quark
add_antiquark|Añadir antiquark
clear|Borrar
undo|Deshacer
baryon_number|Número bariónico
strangeness|Extrañeza
charmness|Encanto
bottomness|Belleza
colour_ok|Sin color (blanco): puede existir en la naturaleza
colour_bad|El color no se equilibra: no puede existir solo
need_more|Se necesitan al menos dos quarks
match|Hadrón correspondiente
no_match|Esta combinación no está en la tabla, pero puede cumplir las reglas
exotic_note|Hadrón exótico (tetraquark / pentaquark)
binding_mass|Suma de masas de los quarks
hadron_mass|Masa del hadrón
from_binding|de la energía de enlace (gluones)
kinetic|Energía cinética
speed_c|Velocidad (% de c)
momentum|Momento
behind_light|Detrás de la luz
moon_race|Retraso en la carrera a la Luna
rev_freq|Frecuencia de revolución
dipole_field|Campo dipolar
size_m|Tamaño
since|Desde
circumference|circunferencia
length|longitud
stage|Etapa
timeline|Cronología
now|ahora
m_source|Fuente de H⁻
m_north|Área Norte
ramp_time|Tiempo de rampa
beam_energy|Energía del haz
dipole_current|Corriente
rev_per_s|Vueltas / s
stored_energy|Energía / haz
sync_loss|Pérdida / vuelta
protons_bunch|Protones / paquete
n_bunches|Paquetes
emittance|Emitancia normalizada ε (μm)
crossing_angle|Ángulo de cruce (μrad)
lumi|Luminosidad
beam_size|Tamaño del haz (IP)
rates|Producidos por segundo
per_hour|por hora
view_ring|Anillo
view_dipole|Corte del dipolo
view_lumi|Luminosidad
view_sync|Radiación sincrotrón
proton|protón
electron|electrón
arc|arco
beam1|Haz 1 (horario)
beam2|Haz 2 (antihorario)
rf_label|Cavidades de RF
dump_label|Volcado del haz
cleaning|Limpieza del haz
lep_note|LEP, electrones de 104,5 GeV
lhc_note|LHC, protones de 6,8 TeV
energy_gev|Energía (GeV)
loss_ev|Pérdida por vuelta (eV)
helium|He superfluido, 1,9 K
coil|bobina de NbTi
yoke|yugo de hierro
beam_pipe|tubo del haz
field_lines|campo
process|Proceso
detector|Detector
new_event|Nuevo suceso
seed|Semilla
b_field|Campo B
view_xy|Vista transversal (x–y)
view_rz|Vista longitudinal (r–z)
view_lego|Mapa de energía η–φ
reco_objects|Objetos reconstruidos
masses|Masas
rare_one_in|≈ una de cada {n} colisiones
xs|Sección eficaz
tracks|Trazas
obj_e|electrón
obj_mu|muon
obj_gamma|fotón
fisheye|Lupa
legend|Leyenda
l_e|electrón
l_mu|muon
l_gamma|fotón
l_had|hadrón
trigger_accept|TRIGGER: ACEPTADO
trigger_reject|TRIGGER: RECHAZADO
p_ttbar|t t̄ (semileptónico)
p_dijet|Dijet de QCD
p_minbias|Sesgo mínimo
geo_cms|Tipo CMS (3,8 T)
geo_atlas|Tipo ATLAS (2 T)
geo_alice|Tipo ALICE (0,5 T, TPC)
geo_lhcb|Tipo LHCb (frontal)
layer_beampipe|tubo del haz
layer_pixel|píxeles
layer_strip|tiras de silicio
layer_solenoid|solenoide
layer_muon|cámaras de muones
forward_note|LHCb es un espectrómetro frontal (2 < η < 5): vista z–x, las trazas se curvan en el dipolo.
vertex_zoom|Lupa de vértices
secondary_vtx|● vértice secundario (b)
drag_hint|arrastrar: girar · rueda: zoom
jet_members|Partículas del jet
particles_n|partículas
displacement|Desplazamiento
jet_note|En los jets b las partículas empiezan a unos mm del vértice primario.
channel|Canal
int_lumi|Luminosidad integrada
events|Sucesos
events_per_bin|Sucesos / {w} GeV
local_sig|Significancia local
combined_sig|Combinada (γγ + 4ℓ)
all_channels|Todos los canales
mass_fit|Masa del Higgs (ajuste)
excess|Exceso
bg_fit|ajuste del fondo
bg_pred|fondo (simulación)
data|datos
signal_model|señal + fondo
discovery|DESCUBRIMIENTO
evidence|EVIDENCIA
p0_title|p₀ local
show_signal|Mostrar el modelo de señal
milestone_2011|fin de 2011 · 7 TeV
milestone_2012_july|4 de julio de 2012 · 7+8 TeV
milestone_2012_end|fin de 2012 · 8 TeV
milestone_run2|fin del Run 2 · 13 TeV
toy_note|Modelo simplificado: rendimientos y fondo ajustados a un experimento de 2012.
br_title|Fracciones de desintegración del Higgs (m = 125 GeV)
lumi_slider|Datos
diagram|Diagrama
time_arrow|tiempo →
vertices|Vértices
force|Fuerza
order|Orden de acoplamiento
animate_flow|Animar el flujo
line_fermion|fermión
line_antifermion|antifermión
line_photon|fotón
line_gluon|gluon
particle|Partícula
momentum_gev|Momento (GeV)
energy_cosmic|Energía del muon (GeV)
survivors|Supervivientes
expected|esperado
half_life|Semivida
decay_len|Longitud de desintegración
lab_lifetime|Vida en el laboratorio
altitude|Altitud
ground|suelo
without_rel|Llegan al suelo sin relatividad
with_rel|Llegan al suelo con relatividad
restart|Reiniciar
mode_curve|Ley de desintegración
mode_cosmic|Muones cósmicos
mode_length|Longitud de desintegración
mode_ladder|Escalera de vidas medias
mode_chain|Cadena de desintegración
scale_hint|escala: capas del detector
chain_total|Probabilidad total de la cadena
search|Buscar…
n_concepts|{n} conceptos
quiz_q|PREGUNTA {i} / {n}
quiz_check|Responder
quiz_next|Siguiente pregunta
quiz_right|¡Correcto!
quiz_wrong|Incorrecto: la respuesta correcta es {a}
quiz_score|Puntos: {s} / {n}
quiz_done|¡Terminado! {s} / {n} correctas.
quiz_again|Empezar de nuevo
quiz_topic|Tema
quiz_all|Todos
learn_more|Más información: {t}
beam_protons|Protones
beam_ions|Iones de plomo
ion_word|núcleo
qcd_proton|Dentro del protón
qcd_shat|Energía real √ŝ
qcd_lumi|Luminosidad partónica
qcd_alphas|αs que corre
valence|valencia
gluons|gluones
sea_pairs|pares del mar
sea_quarks|quarks del mar
momentum_share|Repartos del momento
parton_collisions|Colisiones gluon–gluon (relativas)
frac_above|Con √ŝ > {m}
median_shat|√ŝ mediana
confinement_zone|zona de confinamiento
asymptotic_freedom|libertad asintótica
lumi_ratio|Cociente de luminosidad gg / 13,6 TeV
ratio_text|Cociente de producción {e} TeV / 13,6 TeV
alpha_s_label|αs (en la escala)
gluon_share|Parte del momento de los gluones
sqrt_s_label|Energía de colisión de protones √s
resolution_q|Resolución Q
cp_universe|Universo
cp_mixing|Oscilación
cp_asym|Asimetría CP
cp_ckm|Triángulo CKM
early_universe|Justo después del Big Bang
today|Hoy
matter_left|solo queda materia
asym_ratio|1 000 000 001 quarks : 1 000 000 000 antiquarks
matter|materia
antimatter_word|antimateria
unmixed|todavía B
mixed|ya B̄
osc_period|periodo de oscilación
ckm_caption|El triángulo de unitariedad: una condición de unitariedad de la matriz CKM. Sus lados y ángulos se miden en distintas desintegraciones; todos coinciden en el mismo triángulo.
time_speed|Velocidad del tiempo
nu_solar|Problema solar
nu_osc|Oscilación
nu_order|Orden de masas
antineutrino|Antineutrino
exp_superk|Super-K (diámetro terrestre)
normal_order|Orden normal
inverted_order|Orden invertido
solar_caption|Fracción medida de los neutrinos esperados del Sol
first_max|Primer máximo de oscilación
nu_energy|Energía del neutrino
fut_rings|Anillos
fut_compare|Comparación
fut_magnets|Imanes
lake_geneva|Lago Lemán
rings_note|Esquema: el LHC y el túnel propuesto del FCC a la misma escala. Se aspira a una decisión final sobre el FCC-ee en 2028.
cmp_energy|Energía de colisión
cmp_lumi|Luminosidad
cmp_higgs|Higgs al año
cmp_field|Campo dipolar
col_fccee|FCC-ee (ZH, plan)
col_fcchh|FCC-hh (plan)
beam_energy_gev|Energía del haz (GeV)
loss_per_turn_gev|Pérdida por vuelta (GeV)
turn|vuelta
dipole_field_t|Campo dipolar necesario (T)
fcc_decision|Decisión FCC-ee
session_loaded|Sesión abierta: {p}
report_title|Informe de lección de hadronz
report_generated|Generado
lang_note|Los textos de lecciones, glosario y cuestionario están por ahora en turco e inglés; los demás idiomas muestran inglés.
"""
