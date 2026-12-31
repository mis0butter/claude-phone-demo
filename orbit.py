"""Planar two-body orbit propagation using only the Python standard library."""
import math

MU = 398600.4418      # Earth's gravitational parameter, km^3/s^2
R_EARTH = 6378.137    # Earth's equatorial radius, km


def period(rp, ra):
    """Orbital period in seconds from perigee and apogee radii in km."""
    a = 0.5 * (rp + ra)
    return 2 * math.pi * math.sqrt(a ** 3 / MU)


def perigee_state(rp, ra):
    """State (x, y, vx, vy) at perigee, with perigee on the +x axis."""
    a = 0.5 * (rp + ra)
    return (rp, 0.0, 0.0, math.sqrt(MU * (2 / rp - 1 / a)))


def derivative(s):
    x, y, vx, vy = s
    r3 = math.hypot(x, y) ** 3
    return (vx, vy, -MU * x / r3, -MU * y / r3)


def rk4_step(s, h):
    def shifted(k, c):
        return tuple(si + c * ki for si, ki in zip(s, k))

    k1 = derivative(s)
    k2 = derivative(shifted(k1, h / 2))
    k3 = derivative(shifted(k2, h / 2))
    k4 = derivative(shifted(k3, h))
    return tuple(si + h / 6 * (a + 2 * b + 2 * c + d)
                 for si, a, b, c, d in zip(s, k1, k2, k3, k4))


def energy(s):
    """Specific orbital energy, km^2/s^2."""
    x, y, vx, vy = s
    return 0.5 * (vx ** 2 + vy ** 2) - MU / math.hypot(x, y)


def propagate(rp, ra, samples=360, substeps=20):
    """States over one period, equally spaced in time, endpoints included."""
    h = period(rp, ra) / (samples * substeps)
    s = perigee_state(rp, ra)
    states = [s]
    for _ in range(samples):
        for _ in range(substeps):
            s = rk4_step(s, h)
        states.append(s)
    return states


def max_energy_drift(states):
    """Largest relative change in specific energy from the first state."""
    e0 = energy(states[0])
    return max(abs((energy(s) - e0) / e0) for s in states)
