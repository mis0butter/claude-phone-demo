import math
import unittest

import orbit

CASES = {
    "LEO": (orbit.R_EARTH + 400, orbit.R_EARTH + 400),
    "GTO": (orbit.R_EARTH + 250, 42164.0),
    "Molniya": (orbit.R_EARTH + 600, orbit.R_EARTH + 39750),
}


class OrbitTests(unittest.TestCase):
    def test_energy_is_conserved(self):
        for name, (rp, ra) in CASES.items():
            with self.subTest(name):
                self.assertLess(orbit.max_energy_drift(orbit.propagate(rp, ra)), 1e-7)

    def test_orbit_closes_after_one_period(self):
        for name, (rp, ra) in CASES.items():
            with self.subTest(name):
                s = orbit.propagate(rp, ra)
                gap = math.hypot(s[-1][0] - s[0][0], s[-1][1] - s[0][1])
                self.assertLess(gap / rp, 1e-4)

    def test_half_period_reaches_apogee(self):
        for name, (rp, ra) in CASES.items():
            with self.subTest(name):
                s = orbit.propagate(rp, ra)
                x, y = s[len(s) // 2][:2]
                self.assertAlmostEqual(math.hypot(x, y) / ra, 1.0, places=5)

    def test_circular_orbit_keeps_its_radius(self):
        rp, ra = CASES["LEO"]
        for x, y, _, _ in orbit.propagate(rp, ra):
            self.assertAlmostEqual(math.hypot(x, y) / rp, 1.0, places=8)

    def test_geostationary_period_is_one_sidereal_day(self):
        self.assertAlmostEqual(orbit.period(42164.17, 42164.17), 86164.1, delta=1.0)


if __name__ == "__main__":
    unittest.main()
