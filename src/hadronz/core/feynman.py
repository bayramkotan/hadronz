"""Feynman diagrams as small graphs: points in a unit box (time runs left to right) and lines.

Line kinds: f (fermion, arrow along the line), af (antifermion, arrow against), photon,
gluon, w, z, higgs. Loops are drawn as fermion lines between three vertices.
"""

DIAGRAMS = [
    {"key": "ee_mumu", "title": "e⁻ e⁺ → γ* → μ⁻ μ⁺", "force": "em", "order": 2,
     "points": {"a": (0.0, 0.08), "b": (0.0, 0.92), "v1": (0.36, 0.5), "v2": (0.64, 0.5),
                "c": (1.0, 0.08), "d": (1.0, 0.92)},
     "lines": [("a", "v1", "f", "e⁻"), ("b", "v1", "af", "e⁺"), ("v1", "v2", "photon", "γ*"),
               ("v2", "c", "f", "μ⁻"), ("v2", "d", "af", "μ⁺")]},
    {"key": "compton", "title": "e⁻ γ → e⁻ γ", "force": "em", "order": 2,
     "points": {"a": (0.0, 0.2), "b": (0.0, 0.85), "v1": (0.36, 0.5), "v2": (0.64, 0.5),
                "c": (1.0, 0.2), "d": (1.0, 0.85)},
     "lines": [("a", "v1", "f", "e⁻"), ("b", "v1", "photon", "γ"), ("v1", "v2", "f", "e⁻"),
               ("v2", "c", "f", "e⁻"), ("v2", "d", "photon", "γ")]},
    {"key": "beta", "title": "n → p e⁻ ν̄ₑ  (d → u W⁻)", "force": "weak", "order": 2,
     "points": {"s1a": (0.0, 0.06), "s1b": (1.0, 0.06), "s2a": (0.0, 0.18), "s2b": (1.0, 0.18),
                "a": (0.0, 0.32), "v1": (0.46, 0.32), "c": (1.0, 0.32), "v2": (0.7, 0.72),
                "e": (1.0, 0.58), "nu": (1.0, 0.94)},
     "lines": [("s1a", "s1b", "f", "u"), ("s2a", "s2b", "f", "d"), ("a", "v1", "f", "d"),
               ("v1", "c", "f", "u"), ("v1", "v2", "w", "W⁻"), ("v2", "e", "f", "e⁻"),
               ("v2", "nu", "af", "ν̄ₑ")]},
    {"key": "muon_decay", "title": "μ⁻ → ν_μ e⁻ ν̄ₑ", "force": "weak", "order": 2,
     "points": {"a": (0.0, 0.3), "v1": (0.45, 0.3), "c": (1.0, 0.3), "v2": (0.7, 0.72),
                "e": (1.0, 0.58), "nu": (1.0, 0.94)},
     "lines": [("a", "v1", "f", "μ⁻"), ("v1", "c", "f", "ν_μ"), ("v1", "v2", "w", "W⁻"),
               ("v2", "e", "f", "e⁻"), ("v2", "nu", "af", "ν̄ₑ")]},
    {"key": "drell_yan", "title": "q q̄ → Z → ℓ⁻ ℓ⁺", "force": "weak", "order": 2,
     "points": {"a": (0.0, 0.08), "b": (0.0, 0.92), "v1": (0.36, 0.5), "v2": (0.64, 0.5),
                "c": (1.0, 0.08), "d": (1.0, 0.92)},
     "lines": [("a", "v1", "f", "q"), ("b", "v1", "af", "q̄"), ("v1", "v2", "z", "Z"),
               ("v2", "c", "f", "ℓ⁻"), ("v2", "d", "af", "ℓ⁺")]},
    {"key": "w_prod", "title": "u d̄ → W⁺ → e⁺ νₑ", "force": "weak", "order": 2,
     "points": {"a": (0.0, 0.08), "b": (0.0, 0.92), "v1": (0.36, 0.5), "v2": (0.64, 0.5),
                "c": (1.0, 0.08), "d": (1.0, 0.92)},
     "lines": [("a", "v1", "f", "u"), ("b", "v1", "af", "d̄"), ("v1", "v2", "w", "W⁺"),
               ("v2", "c", "f", "νₑ"), ("v2", "d", "af", "e⁺")]},
    {"key": "qq_gluon", "title": "q q → q q  (gluon exchange)", "force": "strong", "order": 2,
     "points": {"a": (0.0, 0.08), "v1": (0.5, 0.25), "c": (1.0, 0.08), "b": (0.0, 0.92),
                "v2": (0.5, 0.75), "d": (1.0, 0.92)},
     "lines": [("a", "v1", "f", "q"), ("v1", "c", "f", "q"), ("b", "v2", "f", "q"),
               ("v2", "d", "f", "q"), ("v1", "v2", "gluon", "g")]},
    {"key": "gg_tt", "title": "g g → t t̄", "force": "strong", "order": 2,
     "points": {"a": (0.0, 0.08), "b": (0.0, 0.92), "v1": (0.36, 0.5), "v2": (0.64, 0.5),
                "c": (1.0, 0.08), "d": (1.0, 0.92)},
     "lines": [("a", "v1", "gluon", "g"), ("b", "v1", "gluon", "g"), ("v1", "v2", "gluon", "g*"),
               ("v2", "c", "f", "t"), ("v2", "d", "af", "t̄")]},
    {"key": "ggf", "title": "g g → H  (top-quark loop)", "force": "strong+yukawa", "order": 3,
     "points": {"a": (0.0, 0.08), "b": (0.0, 0.92), "v1": (0.34, 0.26), "v2": (0.34, 0.74),
                "v3": (0.62, 0.5), "h": (1.0, 0.5)},
     "lines": [("a", "v1", "gluon", "g"), ("b", "v2", "gluon", "g"), ("v1", "v2", "f", "t"),
               ("v2", "v3", "f", "t"), ("v3", "v1", "f", "t"), ("v3", "h", "higgs", "H")]},
    {"key": "vbf", "title": "q q → q q H  (vector boson fusion)", "force": "weak", "order": 3,
     "points": {"a": (0.0, 0.06), "v1": (0.42, 0.2), "c": (1.0, 0.06), "b": (0.0, 0.94),
                "v2": (0.42, 0.8), "d": (1.0, 0.94), "v3": (0.62, 0.5), "h": (1.0, 0.5)},
     "lines": [("a", "v1", "f", "q"), ("v1", "c", "f", "q′"), ("b", "v2", "f", "q"),
               ("v2", "d", "f", "q′"), ("v1", "v3", "w", "W"), ("v2", "v3", "w", "W"),
               ("v3", "h", "higgs", "H")]},
    {"key": "h_gg", "title": "H → γ γ  (W loop)", "force": "em+weak", "order": 3,
     "points": {"h": (0.0, 0.5), "v1": (0.36, 0.5), "v2": (0.68, 0.2), "v3": (0.68, 0.8),
                "c": (1.0, 0.06), "d": (1.0, 0.94)},
     "lines": [("h", "v1", "higgs", "H"), ("v1", "v2", "w", "W"), ("v2", "v3", "w", "W"),
               ("v3", "v1", "w", "W"), ("v2", "c", "photon", "γ"), ("v3", "d", "photon", "γ")]},
    {"key": "h_4l", "title": "H → Z Z* → 4ℓ", "force": "weak", "order": 3,
     "points": {"h": (0.0, 0.5), "v1": (0.3, 0.5), "z1": (0.62, 0.24), "z2": (0.62, 0.76),
                "l1": (1.0, 0.04), "l2": (1.0, 0.4), "l3": (1.0, 0.6), "l4": (1.0, 0.96)},
     "lines": [("h", "v1", "higgs", "H"), ("v1", "z1", "z", "Z"), ("v1", "z2", "z", "Z*"),
               ("z1", "l1", "f", "μ⁻"), ("z1", "l2", "af", "μ⁺"), ("z2", "l3", "f", "e⁻"),
               ("z2", "l4", "af", "e⁺")]},
]


def get(key):
    for d in DIAGRAMS:
        if d["key"] == key:
            return d
    raise KeyError(key)


def vertices(d):
    """Interaction points: points touched by more than one line."""
    count = {}
    for a, b, _k, _l in d["lines"]:
        count[a] = count.get(a, 0) + 1
        count[b] = count.get(b, 0) + 1
    return [p for p, n in count.items() if n > 1]
