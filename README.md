# Two-Body Orbit Plotter

A one-page site that animates LEO, GTO and Molniya orbits. The orbits are
propagated in Python with RK4, using only the standard library.

```bash
python3 -m unittest      # run the tests
python3 build.py         # regenerate index.html
open index.html          # view it (macOS)
```

To add an orbit, edit `PRESETS` in `build.py` and rebuild. Edit `template.html`
to change the page; `index.html` is generated.
