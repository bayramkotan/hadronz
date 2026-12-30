# hdz — command reference

`hdz` is the short name of `hadronz`; both run the same program. Without a command it opens the desktop app.
Every command takes `--json` (machine-readable output), `--lang` (tr, en, az, de, fr, es, ru, ar, fa, zh) and
`--no-color`. `hdz COMMAND -h` shows the same text as below; `hdz commands` prints the whole tree.

Tab completion: `hdz completion bash --install` (also `zsh`, `fish`, `powershell`).

## `hdz gui`

open the desktop app (the default without a command).

```
usage: hdz gui [-h] [--json] [--lang LANG] [--no-color] [--page PAGE] [--step STEP]
               [--theme {observatory,aurora,bubble,paper,contrast}] [--session SESSION]
               [--fullscreen]

open the desktop app (the default without a command)

options:
  -h, --help            show this help message and exit
  --json                machine-readable JSON output
  --lang LANG           language for texts (tr, en, az, de, fr, es, ru, ar, fa, zh)
  --no-color            no ANSI colours
  --page PAGE           module to open: sm, hadron, complex, ring, detector, higgs, feynman,
                        decay, qcd, cp, neutrino, future, lab, glossary, quiz
  --step STEP           lesson step (1 = first)
  --theme {observatory,aurora,bubble,paper,contrast}
                        theme for this run
  --session SESSION     open a .hadronz session file
  --fullscreen
```

## `hdz version`

show the version (--verbose: Python, packages, install method).

```
usage: hdz version [-h] [--json] [--lang LANG] [--no-color] [-v]

show the version (--verbose: Python, packages, install method)

options:
  -h, --help     show this help message and exit
  --json         machine-readable JSON output
  --lang LANG    language for texts (tr, en, az, de, fr, es, ru, ar, fa, zh)
  --no-color     no ANSI colours
  -v, --verbose
```

## `hdz doctor`

check the installation and suggest fixes.

```
usage: hdz doctor [-h] [--json] [--lang LANG] [--no-color] [--offline]

check the installation and suggest fixes

options:
  -h, --help   show this help message and exit
  --json       machine-readable JSON output
  --lang LANG  language for texts (tr, en, az, de, fr, es, ru, ar, fa, zh)
  --no-color   no ANSI colours
  --offline    do not contact PyPI
```

## `hdz paths`

where settings, the package and the shortcuts live.

```
usage: hdz paths [-h] [--json] [--lang LANG] [--no-color]

where settings, the package and the shortcuts live

options:
  -h, --help   show this help message and exit
  --json       machine-readable JSON output
  --lang LANG  language for texts (tr, en, az, de, fr, es, ru, ar, fa, zh)
  --no-color   no ANSI colours
```

## `hdz open`

open a project page in the browser.

```
usage: hdz open [-h] [--json] [--lang LANG] [--no-color] [--print-only]
                {cli-docs,crates,docs,issues,lab-docs,npm,pdg,pypi,releases,repo,web}

open a project page in the browser

positional arguments:
  {cli-docs,crates,docs,issues,lab-docs,npm,pdg,pypi,releases,repo,web}

options:
  -h, --help            show this help message and exit
  --json                machine-readable JSON output
  --lang LANG           language for texts (tr, en, az, de, fr, es, ru, ar, fa, zh)
  --no-color            no ANSI colours
  --print-only          only print the address
```

## `hdz update`

update hadronz (pip, pipx; tells what to do for portable builds and source checkouts).

```
usage: hdz update [-h] [--json] [--lang LANG] [--no-color] [--check] [--lab] [--to VERSION]
                  [--pre] [--force] [-y] [--download] [--dry-run]

update hadronz (pip, pipx; tells what to do for portable builds and source checkouts)

options:
  -h, --help    show this help message and exit
  --json        machine-readable JSON output
  --lang LANG   language for texts (tr, en, az, de, fr, es, ru, ar, fa, zh)
  --no-color    no ANSI colours
  --check       only check (exit code 10 when a newer version exists)
  --lab         also install the statistics lab packages
  --to VERSION  install this exact version (also older ones)
  --pre         allow pre-releases
  --force       reinstall even when up to date
  -y, --yes     do not ask
  --download    portable build: download the new archive to Downloads
  --dry-run     show the commands without running them
```

## `hdz uninstall`

remove shortcuts (and with --purge the settings), then the package.

```
usage: hdz uninstall [-h] [--json] [--lang LANG] [--no-color] [--purge] [-y] [--dry-run]

remove shortcuts (and with --purge the settings), then the package

options:
  -h, --help   show this help message and exit
  --json       machine-readable JSON output
  --lang LANG  language for texts (tr, en, az, de, fr, es, ru, ar, fa, zh)
  --no-color   no ANSI colours
  --purge      also delete the settings folder
  -y, --yes
  --dry-run
```

## `hdz shortcut`

menu and desktop shortcuts (create, remove, list).

```
usage: hdz shortcut [-h] [--json] [--lang LANG] [--no-color] ACTION ...

menu and desktop shortcuts (create, remove, list)

positional arguments:
  ACTION
    create     create the shortcuts (default)
    remove     remove them
    list       show them

options:
  -h, --help   show this help message and exit
  --json       machine-readable JSON output
  --lang LANG  language for texts (tr, en, az, de, fr, es, ru, ar, fa, zh)
  --no-color   no ANSI colours
```

### `hdz shortcut create`

create the shortcuts (default).

```
usage: hdz shortcut create [-h] [--json] [--lang LANG] [--no-color] [--no-desktop] [--no-menu]
                           [--dry-run]

options:
  -h, --help    show this help message and exit
  --json        machine-readable JSON output
  --lang LANG   language for texts (tr, en, az, de, fr, es, ru, ar, fa, zh)
  --no-color    no ANSI colours
  --no-desktop  only the application menu / Start menu
  --no-menu     only the desktop
  --dry-run
```

### `hdz shortcut remove`

remove them.

```
usage: hdz shortcut remove [-h] [--json] [--lang LANG] [--no-color] [--dry-run]

options:
  -h, --help   show this help message and exit
  --json       machine-readable JSON output
  --lang LANG  language for texts (tr, en, az, de, fr, es, ru, ar, fa, zh)
  --no-color   no ANSI colours
  --dry-run
```

### `hdz shortcut list`

show them.

```
usage: hdz shortcut list [-h] [--json] [--lang LANG] [--no-color] [--dry-run]

options:
  -h, --help   show this help message and exit
  --json       machine-readable JSON output
  --lang LANG  language for texts (tr, en, az, de, fr, es, ru, ar, fa, zh)
  --no-color   no ANSI colours
  --dry-run
```

## `hdz config`

settings: list, get, set, reset, path, edit.

```
usage: hdz config [-h] [--json] [--lang LANG] [--no-color] ACTION ...

settings: list, get, set, reset, path, edit

positional arguments:
  ACTION
    list       all settings (default)
    get        one setting
    set        change a setting, e.g. hdz config set lang en
    reset      back to the default (one key or all)
    path       the settings file
    edit       open the settings file in an editor

options:
  -h, --help   show this help message and exit
  --json       machine-readable JSON output
  --lang LANG  language for texts (tr, en, az, de, fr, es, ru, ar, fa, zh)
  --no-color   no ANSI colours
```

### `hdz config list`

all settings (default).

```
usage: hdz config list [-h] [--json] [--lang LANG] [--no-color]

options:
  -h, --help   show this help message and exit
  --json       machine-readable JSON output
  --lang LANG  language for texts (tr, en, az, de, fr, es, ru, ar, fa, zh)
  --no-color   no ANSI colours
```

### `hdz config get`

one setting.

```
usage: hdz config get [-h] [--json] [--lang LANG] [--no-color] key

positional arguments:
  key

options:
  -h, --help   show this help message and exit
  --json       machine-readable JSON output
  --lang LANG  language for texts (tr, en, az, de, fr, es, ru, ar, fa, zh)
  --no-color   no ANSI colours
```

### `hdz config set`

change a setting, e.g. hdz config set lang en.

```
usage: hdz config set [-h] [--json] [--lang LANG] [--no-color] key value

positional arguments:
  key
  value

options:
  -h, --help   show this help message and exit
  --json       machine-readable JSON output
  --lang LANG  language for texts (tr, en, az, de, fr, es, ru, ar, fa, zh)
  --no-color   no ANSI colours
```

### `hdz config reset`

back to the default (one key or all).

```
usage: hdz config reset [-h] [--json] [--lang LANG] [--no-color] [key]

positional arguments:
  key

options:
  -h, --help   show this help message and exit
  --json       machine-readable JSON output
  --lang LANG  language for texts (tr, en, az, de, fr, es, ru, ar, fa, zh)
  --no-color   no ANSI colours
```

### `hdz config path`

the settings file.

```
usage: hdz config path [-h] [--json] [--lang LANG] [--no-color]

options:
  -h, --help   show this help message and exit
  --json       machine-readable JSON output
  --lang LANG  language for texts (tr, en, az, de, fr, es, ru, ar, fa, zh)
  --no-color   no ANSI colours
```

### `hdz config edit`

open the settings file in an editor.

```
usage: hdz config edit [-h] [--json] [--lang LANG] [--no-color]

options:
  -h, --help   show this help message and exit
  --json       machine-readable JSON output
  --lang LANG  language for texts (tr, en, az, de, fr, es, ru, ar, fa, zh)
  --no-color   no ANSI colours
```

## `hdz particle`

particle data (PDG 2024): one particle, a list, a kind or a search.

```
usage: hdz particle [-h] [--json] [--lang LANG] [--no-color]
                    [--kind {quark,lepton,gauge,scalar,meson,baryon}] [--search TEXT]
                    [key]

particle data (PDG 2024): one particle, a list, a kind or a search

positional arguments:
  key                   e.g. H, mu-, B0, Upsilon; 'list' for all

options:
  -h, --help            show this help message and exit
  --json                machine-readable JSON output
  --lang LANG           language for texts (tr, en, az, de, fr, es, ru, ar, fa, zh)
  --no-color            no ANSI colours
  --kind {quark,lepton,gauge,scalar,meson,baryon}
  --search TEXT
```

## `hdz chain`

CERN accelerator chain: energy, γ, speed, revolution frequency, field.

```
usage: hdz chain [-h] [--json] [--lang LANG] [--no-color] [--ions]

CERN accelerator chain: energy, γ, speed, revolution frequency, field

options:
  -h, --help   show this help message and exit
  --json       machine-readable JSON output
  --lang LANG  language for texts (tr, en, az, de, fr, es, ru, ar, fa, zh)
  --no-color   no ANSI colours
  --ions       lead ions: Linac3 → LEIR → PS → SPS → LHC
```

## `hdz ring`

storage-ring calculator: field, revolution, synchrotron loss, luminosity, pile-up.

```
usage: hdz ring [-h] [--json] [--lang LANG] [--no-color] [--energy ENERGY] [--particle {p,e}]
                [--rho RHO] [--circumference CIRCUMFERENCE] [--protons PROTONS]
                [--bunches BUNCHES] [--emittance EMITTANCE] [--beta-star BETA_STAR]
                [--crossing CROSSING]

storage-ring calculator: field, revolution, synchrotron loss, luminosity, pile-up

options:
  -h, --help            show this help message and exit
  --json                machine-readable JSON output
  --lang LANG           language for texts (tr, en, az, de, fr, es, ru, ar, fa, zh)
  --no-color            no ANSI colours
  --energy ENERGY       beam energy in GeV (default 6800)
  --particle {p,e}
  --rho RHO             bending radius in m (LHC 2803.95)
  --circumference CIRCUMFERENCE
                        in m (LHC 26658.883)
  --protons PROTONS     protons per bunch
  --bunches BUNCHES
  --emittance EMITTANCE
                        normalised emittance in μm
  --beta-star BETA_STAR
                        β* in m
  --crossing CROSSING   full crossing angle in μrad
```

## `hdz event`

generate one collision and reconstruct it in a detector.

```
usage: hdz event [-h] [--json] [--lang LANG] [--no-color]
                 [--process {dijet,h_4l,h_gg,jpsi,minbias,ttbar,w_enu,w_munu,z_ee,z_mumu}]
                 [--seed SEED] [--pileup PILEUP] [--detector {cms,atlas,alice,lhcb}] [--list]

generate one collision and reconstruct it in a detector

options:
  -h, --help            show this help message and exit
  --json                machine-readable JSON output
  --lang LANG           language for texts (tr, en, az, de, fr, es, ru, ar, fa, zh)
  --no-color            no ANSI colours
  --process {dijet,h_4l,h_gg,jpsi,minbias,ttbar,w_enu,w_munu,z_ee,z_mumu}
  --seed SEED
  --pileup PILEUP
  --detector {cms,atlas,alice,lhcb}
  --list                list the processes and cross-sections
```

## `hdz higgs`

Higgs pseudo-data: significance per channel, combination, mass fit.

```
usage: hdz higgs [-h] [--json] [--lang LANG] [--no-color] [--lumi LUMI] [--channels CHANNELS]

Higgs pseudo-data: significance per channel, combination, mass fit

options:
  -h, --help           show this help message and exit
  --json               machine-readable JSON output
  --lang LANG          language for texts (tr, en, az, de, fr, es, ru, ar, fa, zh)
  --no-color           no ANSI colours
  --lumi LUMI          integrated luminosity in fb⁻¹ (≤ 30)
  --channels CHANNELS  comma-separated: gg,4l,ww,tautau,bb
```

## `hdz decay`

lifetime, time dilation and decay length of a particle at a momentum.

```
usage: hdz decay [-h] [--json] [--lang LANG] [--no-color] [--p P] [--distance DISTANCE] key

lifetime, time dilation and decay length of a particle at a momentum

positional arguments:
  key

options:
  -h, --help           show this help message and exit
  --json               machine-readable JSON output
  --lang LANG          language for texts (tr, en, az, de, fr, es, ru, ar, fa, zh)
  --no-color           no ANSI colours
  --p P                momentum in GeV (default 10)
  --distance DISTANCE  also: fraction surviving after this many metres
```

## `hdz feynman`

Feynman diagrams in the app: list, or one diagram's lines.

```
usage: hdz feynman [-h] [--json] [--lang LANG] [--no-color] [key]

Feynman diagrams in the app: list, or one diagram's lines

positional arguments:
  key

options:
  -h, --help   show this help message and exit
  --json       machine-readable JSON output
  --lang LANG  language for texts (tr, en, az, de, fr, es, ru, ar, fa, zh)
  --no-color   no ANSI colours
```

## `hdz qcd`

QCD: running αs, parton densities, gluon–gluon luminosity ratio.

```
usage: hdz qcd [-h] [--json] [--lang LANG] [--no-color] ACTION ...

QCD: running αs, parton densities, gluon–gluon luminosity ratio

positional arguments:
  ACTION
    alphas     αs at scales Q
    pdf        x·f(x) of valence, gluon and sea
    lumi       how much more often a mass is made at a bigger collider

options:
  -h, --help   show this help message and exit
  --json       machine-readable JSON output
  --lang LANG  language for texts (tr, en, az, de, fr, es, ru, ar, fa, zh)
  --no-color   no ANSI colours
```

### `hdz qcd alphas`

αs at scales Q.

```
usage: hdz qcd alphas [-h] [--json] [--lang LANG] [--no-color] [--q [Q ...]]

options:
  -h, --help   show this help message and exit
  --json       machine-readable JSON output
  --lang LANG  language for texts (tr, en, az, de, fr, es, ru, ar, fa, zh)
  --no-color   no ANSI colours
  --q [Q ...]  scales in GeV
```

### `hdz qcd pdf`

x·f(x) of valence, gluon and sea.

```
usage: hdz qcd pdf [-h] [--json] [--lang LANG] [--no-color] [--x [X ...]]

options:
  -h, --help   show this help message and exit
  --json       machine-readable JSON output
  --lang LANG  language for texts (tr, en, az, de, fr, es, ru, ar, fa, zh)
  --no-color   no ANSI colours
  --x [X ...]
```

### `hdz qcd lumi`

how much more often a mass is made at a bigger collider.

```
usage: hdz qcd lumi [-h] [--json] [--lang LANG] [--no-color] [--sqrt-s SQRT_S] [--mass MASS]

options:
  -h, --help       show this help message and exit
  --json           machine-readable JSON output
  --lang LANG      language for texts (tr, en, az, de, fr, es, ru, ar, fa, zh)
  --no-color       no ANSI colours
  --sqrt-s SQRT_S  collider energy in TeV
  --mass MASS      final-state mass in GeV
```

## `hdz cp`

B-meson mixing and the time-dependent CP asymmetry.

```
usage: hdz cp [-h] [--json] [--lang LANG] [--no-color] [--meson {B0,Bs}] [--t [T ...]]

B-meson mixing and the time-dependent CP asymmetry

options:
  -h, --help       show this help message and exit
  --json           machine-readable JSON output
  --lang LANG      language for texts (tr, en, az, de, fr, es, ru, ar, fa, zh)
  --no-color       no ANSI colours
  --meson {B0,Bs}
  --t [T ...]      proper times in ps
```

## `hdz nu`

neutrino oscillations: probabilities at L and E, or the real experiments.

```
usage: hdz nu [-h] [--json] [--lang LANG] [--no-color] [--source {e,mu,tau}] [--L L] [--E E]
              [--anti] [--inverted]
              [{osc,experiments}]

neutrino oscillations: probabilities at L and E, or the real experiments

positional arguments:
  {osc,experiments}

options:
  -h, --help           show this help message and exit
  --json               machine-readable JSON output
  --lang LANG          language for texts (tr, en, az, de, fr, es, ru, ar, fa, zh)
  --no-color           no ANSI colours
  --source {e,mu,tau}
  --L L                baseline in km
  --E E                energy in GeV
  --anti               antineutrinos
  --inverted           inverted mass ordering
```

## `hdz future`

future colliders: comparison, FCC-ee synchrotron loss, dipole field.

```
usage: hdz future [-h] [--json] [--lang LANG] [--no-color] [--sqrt-s SQRT_S] [--rho RHO]
                  [{colliders,fcc-ee,field}]

future colliders: comparison, FCC-ee synchrotron loss, dipole field

positional arguments:
  {colliders,fcc-ee,field}

options:
  -h, --help            show this help message and exit
  --json                machine-readable JSON output
  --lang LANG           language for texts (tr, en, az, de, fr, es, ru, ar, fa, zh)
  --no-color            no ANSI colours
  --sqrt-s SQRT_S       for field: collision energy in TeV
  --rho RHO             for field: bending radius in m
```

## `hdz lesson`

read the lessons in the terminal (list, a module, one step).

```
usage: hdz lesson [-h] [--json] [--lang LANG] [--no-color] [--step STEP] [page]

read the lessons in the terminal (list, a module, one step)

positional arguments:
  page

options:
  -h, --help   show this help message and exit
  --json       machine-readable JSON output
  --lang LANG  language for texts (tr, en, az, de, fr, es, ru, ar, fa, zh)
  --no-color   no ANSI colours
  --step STEP
```

## `hdz concept`

glossary: list, search, show.

```
usage: hdz concept [-h] [--json] [--lang LANG] [--no-color] ACTION ...

glossary: list, search, show

positional arguments:
  ACTION
    list       all concepts (default)
    search     search titles and texts
    show       one concept

options:
  -h, --help   show this help message and exit
  --json       machine-readable JSON output
  --lang LANG  language for texts (tr, en, az, de, fr, es, ru, ar, fa, zh)
  --no-color   no ANSI colours
```

### `hdz concept list`

all concepts (default).

```
usage: hdz concept list [-h] [--json] [--lang LANG] [--no-color]

options:
  -h, --help   show this help message and exit
  --json       machine-readable JSON output
  --lang LANG  language for texts (tr, en, az, de, fr, es, ru, ar, fa, zh)
  --no-color   no ANSI colours
```

### `hdz concept search`

search titles and texts.

```
usage: hdz concept search [-h] [--json] [--lang LANG] [--no-color] text

positional arguments:
  text

options:
  -h, --help   show this help message and exit
  --json       machine-readable JSON output
  --lang LANG  language for texts (tr, en, az, de, fr, es, ru, ar, fa, zh)
  --no-color   no ANSI colours
```

### `hdz concept show`

one concept.

```
usage: hdz concept show [-h] [--json] [--lang LANG] [--no-color] [--simple] key

positional arguments:
  key

options:
  -h, --help   show this help message and exit
  --json       machine-readable JSON output
  --lang LANG  language for texts (tr, en, az, de, fr, es, ru, ar, fa, zh)
  --no-color   no ANSI colours
  --simple     the plain-language version
```

## `hdz glossary`

all concepts (same as: hdz concept list).

```
usage: hdz glossary [-h] [--json] [--lang LANG] [--no-color]

all concepts (same as: hdz concept list)

options:
  -h, --help   show this help message and exit
  --json       machine-readable JSON output
  --lang LANG  language for texts (tr, en, az, de, fr, es, ru, ar, fa, zh)
  --no-color   no ANSI colours
```

## `hdz quiz`

interactive quiz in the terminal.

```
usage: hdz quiz [-h] [--json] [--lang LANG] [--no-color] [--topic TOPIC] [-n N] [--seed SEED]
                [--list]

interactive quiz in the terminal

options:
  -h, --help     show this help message and exit
  --json         machine-readable JSON output
  --lang LANG    language for texts (tr, en, az, de, fr, es, ru, ar, fa, zh)
  --no-color     no ANSI colours
  --topic TOPIC  module key, e.g. higgs, lab (see --list)
  -n N           number of questions (0 = all)
  --seed SEED    fixed order
  --list         topics and question counts
```

## `hdz screenshot`

PNG of a module at a lesson step (no window needed).

```
usage: hdz screenshot [-h] [--json] [--lang LANG] [--no-color] [--step STEP] [-o OUTPUT]
                      [--theme {observatory,aurora,bubble,paper,contrast}] [--size SIZE]
                      [--ticks TICKS] [--offscreen] [--clean] [--canvas-only]
                      page

PNG of a module at a lesson step (no window needed)

positional arguments:
  page

options:
  -h, --help            show this help message and exit
  --json                machine-readable JSON output
  --lang LANG           language for texts (tr, en, az, de, fr, es, ru, ar, fa, zh)
  --no-color            no ANSI colours
  --step STEP
  -o, --output OUTPUT
  --theme {observatory,aurora,bubble,paper,contrast}
  --size SIZE           window size, e.g. 1920x1080
  --ticks TICKS         animation frames to run before capturing
  --offscreen           force off-screen rendering
  --clean               ignore your settings (default look)
  --canvas-only         only the module's drawing
```

## `hdz report`

PDF lesson report of a module (no window needed).

```
usage: hdz report [-h] [--json] [--lang LANG] [--no-color] [--step STEP] [-o OUTPUT]
                  [--theme {observatory,aurora,bubble,paper,contrast}] [--size SIZE]
                  [--ticks TICKS] [--offscreen] [--clean]
                  page

PDF lesson report of a module (no window needed)

positional arguments:
  page

options:
  -h, --help            show this help message and exit
  --json                machine-readable JSON output
  --lang LANG           language for texts (tr, en, az, de, fr, es, ru, ar, fa, zh)
  --no-color            no ANSI colours
  --step STEP
  -o, --output OUTPUT
  --theme {observatory,aurora,bubble,paper,contrast}
  --size SIZE           window size, e.g. 1920x1080
  --ticks TICKS         animation frames to run before capturing
  --offscreen           force off-screen rendering
  --clean               ignore your settings (default look)
```

## `hdz session`

lesson sessions (.hadronz): info, open.

```
usage: hdz session [-h] [--json] [--lang LANG] [--no-color] ACTION ...

lesson sessions (.hadronz): info, open

positional arguments:
  ACTION
    info       what a session file holds
    open       open it in the app

options:
  -h, --help   show this help message and exit
  --json       machine-readable JSON output
  --lang LANG  language for texts (tr, en, az, de, fr, es, ru, ar, fa, zh)
  --no-color   no ANSI colours
```

### `hdz session info`

what a session file holds.

```
usage: hdz session info [-h] [--json] [--lang LANG] [--no-color] file

positional arguments:
  file

options:
  -h, --help   show this help message and exit
  --json       machine-readable JSON output
  --lang LANG  language for texts (tr, en, az, de, fr, es, ru, ar, fa, zh)
  --no-color   no ANSI colours
```

### `hdz session open`

open it in the app.

```
usage: hdz session open [-h] [--json] [--lang LANG] [--no-color] file

positional arguments:
  file

options:
  -h, --help   show this help message and exit
  --json       machine-readable JSON output
  --lang LANG  language for texts (tr, en, az, de, fr, es, ru, ar, fa, zh)
  --no-color   no ANSI colours
```

## `hdz web`

web edition: open it, or build it from a source checkout.

```
usage: hdz web [-h] [--json] [--lang LANG] [--no-color] [-o OUTPUT] [--open] [--print-only]
               [{open,build}]

web edition: open it, or build it from a source checkout

positional arguments:
  {open,build}

options:
  -h, --help           show this help message and exit
  --json               machine-readable JSON output
  --lang LANG          language for texts (tr, en, az, de, fr, es, ru, ar, fa, zh)
  --no-color           no ANSI colours
  -o, --output OUTPUT  build: output folder
  --open               build: open the result
  --print-only
```

## `hdz lab`

statistical analysis: fits, discovery, CLs limits, scans, impacts.

```
usage: hdz lab [-h] {run,example,info,export} ...

statistics lab: likelihood fits, discovery, CLs limits, scans, impacts (pyhf)

positional arguments:
  {run,example,info,export}
    run                 run a scenario (TOML, JSON or YAML)
    example             write an example scenario
    info                describe the model a scenario builds
    export              write the scenario's model as a pyhf / HistFactory JSON workspace

options:
  -h, --help            show this help message and exit
```

### `hdz lab run`

run a scenario (TOML, JSON or YAML).

```
usage: hdz lab run [-h] [-o OUT] [--tasks TASKS] [--toys TOYS] [--json] scenario

positional arguments:
  scenario

options:
  -h, --help     show this help message and exit
  -o, --out OUT  output folder (default: <scenario>_results)
  --tasks TASKS  comma-separated subset of: fit,discovery,limit,scan,impacts
  --toys TOYS    use toy experiments with this many toys instead of asymptotics
  --json         print results.json to stdout as well
```

### `hdz lab example`

write an example scenario.

```
usage: hdz lab example [-h] [-o OUT] {counting,higgs,hl-lhc,shape,workspace}

positional arguments:
  {counting,higgs,hl-lhc,shape,workspace}

options:
  -h, --help            show this help message and exit
  -o, --out OUT         file to write (default: stdout)
```

### `hdz lab info`

describe the model a scenario builds.

```
usage: hdz lab info [-h] scenario

positional arguments:
  scenario

options:
  -h, --help  show this help message and exit
```

### `hdz lab export`

write the scenario's model as a pyhf / HistFactory JSON workspace.

```
usage: hdz lab export [-h] -o OUT scenario

positional arguments:
  scenario

options:
  -h, --help     show this help message and exit
  -o, --out OUT
```

## `hdz completion`

shell completion: bash, zsh, fish, powershell.

```
usage: hdz completion [-h] [--json] [--lang LANG] [--no-color] [--install]
                      {bash,fish,powershell,zsh}

shell completion: bash, zsh, fish, powershell

positional arguments:
  {bash,fish,powershell,zsh}

options:
  -h, --help            show this help message and exit
  --json                machine-readable JSON output
  --lang LANG           language for texts (tr, en, az, de, fr, es, ru, ar, fa, zh)
  --no-color            no ANSI colours
  --install             write it where the shell loads it
```

## `hdz commands`

every command and option.

```
usage: hdz commands [-h] [--json] [--lang LANG] [--no-color]

every command and option

options:
  -h, --help   show this help message and exit
  --json       machine-readable JSON output
  --lang LANG  language for texts (tr, en, az, de, fr, es, ru, ar, fa, zh)
  --no-color   no ANSI colours
```

