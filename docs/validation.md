# Validation

Run `python scripts/validate.py` and `python -m unittest discover -s tests` from the repository root. The checks cover 185 compressed native library graphs, references, 315 translated objects, eight edges with waypoints, the two JSON palettes, 66 sample documents, identical XML counterparts, PNG signatures, SVG parseability, README links and the installer ZIP. They do not prove exact rendering or editor behavior. The included local preview renderer is approximate; use Draw.io Desktop CLI for authoritative exports. Manual checks are listed in [RELEASING.md](../RELEASING.md).
