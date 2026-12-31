"""Propagate the preset orbits and write a self-contained index.html."""
import json
import math
from pathlib import Path

import orbit

# Name, perigee altitude (km), apogee altitude (km)
PRESETS = [
    ("LEO", 400, 400),
    ("GTO", 250, 35786),
    ("Molniya", 600, 39750),
]


def build():
    orbits = []
    for name, perigee, apogee in PRESETS:
        rp, ra = orbit.R_EARTH + perigee, orbit.R_EARTH + apogee
        states = orbit.propagate(rp, ra)
        orbits.append({
            "name": name, "perigee": perigee, "apogee": apogee,
            "period": orbit.period(rp, ra),
            "drift": orbit.max_energy_drift(states),
            "points": [[round(x, 1), round(y, 1), round(math.hypot(vx, vy), 4)]
                       for x, y, vx, vy in states],
        })
    here = Path(__file__).parent
    data = json.dumps({"earth": orbit.R_EARTH, "orbits": orbits}, separators=(",", ":"))
    page = (here / "template.html").read_text(encoding="utf-8").replace("/*DATA*/", data)
    (here / "index.html").write_text(page, encoding="utf-8")
    for o in orbits:
        print(f"{o['name']:8} period {o['period'] / 3600:6.2f} h   energy drift {o['drift']:.1e}")


if __name__ == "__main__":
    build()
