"""Relativistic kinematics with natural units (c = 1, energies and momenta in GeV).

A four-vector is a plain tuple (E, px, py, pz) so the same code reads the same in the
Node and Rust ports.
"""
import math

C_LIGHT = 299_792_458.0          # m/s
GEV_PER_TESLA_METER = 0.299792458  # p[GeV] = 0.2998 * q * B[T] * R[m]


def p4(E, px, py, pz):
    return (float(E), float(px), float(py), float(pz))


def add(*vs):
    E = px = py = pz = 0.0
    for v in vs:
        E += v[0]
        px += v[1]
        py += v[2]
        pz += v[3]
    return (E, px, py, pz)


def mass2(v):
    return v[0] * v[0] - v[1] * v[1] - v[2] * v[2] - v[3] * v[3]


def mass(v):
    m2 = mass2(v)
    return math.sqrt(m2) if m2 > 0.0 else 0.0


def pt(v):
    return math.hypot(v[1], v[2])


def pmag(v):
    return math.sqrt(v[1] * v[1] + v[2] * v[2] + v[3] * v[3])


def phi(v):
    return math.atan2(v[2], v[1])


def eta(v):
    p = pmag(v)
    if p == abs(v[3]):
        return math.copysign(10.0, v[3]) if v[3] != 0 else 0.0
    return 0.5 * math.log((p + v[3]) / (p - v[3]))


def rapidity(v):
    if v[0] <= abs(v[3]):
        return math.copysign(10.0, v[3])
    return 0.5 * math.log((v[0] + v[3]) / (v[0] - v[3]))


def theta(v):
    return math.atan2(pt(v), v[3])


def from_pt_y_phi_m(ptv, y, ph, m):
    mt = math.sqrt(m * m + ptv * ptv)
    return (mt * math.cosh(y), ptv * math.cos(ph), ptv * math.sin(ph), mt * math.sinh(y))


def from_pt_eta_phi_m(ptv, et, ph, m):
    px = ptv * math.cos(ph)
    py = ptv * math.sin(ph)
    pz = ptv * math.sinh(et)
    return (math.sqrt(px * px + py * py + pz * pz + m * m), px, py, pz)


def boost(v, bx, by, bz):
    """Lorentz boost of v by velocity (bx, by, bz) (in units of c)."""
    b2 = bx * bx + by * by + bz * bz
    if b2 <= 0.0:
        return v
    if b2 >= 1.0:
        b2 = 1.0 - 1e-15
    g = 1.0 / math.sqrt(1.0 - b2)
    bp = bx * v[1] + by * v[2] + bz * v[3]
    g2 = (g - 1.0) / b2
    E = g * (v[0] + bp)
    k = g2 * bp + g * v[0]
    return (E, v[1] + k * bx, v[2] + k * by, v[3] + k * bz)


def beta_vec(v):
    return (v[1] / v[0], v[2] / v[0], v[3] / v[0])


def two_body_p(M, m1, m2):
    """Momentum of each daughter in the rest frame of M -> m1 + m2."""
    a = M * M - (m1 + m2) ** 2
    b = M * M - (m1 - m2) ** 2
    if a <= 0.0:
        return 0.0
    return math.sqrt(a * b) / (2.0 * M)


def decay2(parent, m1, m2, cos_t, ph):
    """Two-body decay with daughter 1 along (cos_t, ph) in the parent rest frame; lab frame result."""
    M = mass(parent)
    p = two_body_p(M, m1, m2)
    s = math.sqrt(max(0.0, 1.0 - cos_t * cos_t))
    px, py, pz = p * s * math.cos(ph), p * s * math.sin(ph), p * cos_t
    d1 = (math.sqrt(p * p + m1 * m1), px, py, pz)
    d2 = (math.sqrt(p * p + m2 * m2), -px, -py, -pz)
    bx, by, bz = beta_vec(parent)
    return boost(d1, bx, by, bz), boost(d2, bx, by, bz)


def delta_phi(a, b):
    d = a - b
    while d > math.pi:
        d -= 2.0 * math.pi
    while d < -math.pi:
        d += 2.0 * math.pi
    return d


def delta_r(v1, v2):
    return math.hypot(eta(v1) - eta(v2), delta_phi(phi(v1), phi(v2)))


def gamma_from_kinetic(ek, m):
    return 1.0 + ek / m


def beta_from_gamma(g):
    return math.sqrt(max(0.0, 1.0 - 1.0 / (g * g)))


def transverse_mass(l, met_x, met_y):
    ptl = pt(l)
    met = math.hypot(met_x, met_y)
    dphi = delta_phi(phi(l), math.atan2(met_y, met_x))
    return math.sqrt(max(0.0, 2.0 * ptl * met * (1.0 - math.cos(dphi))))
