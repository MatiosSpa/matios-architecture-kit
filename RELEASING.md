# Releasing

1. Confirm MIT licensing and rights to all resources; confirm public donation addresses and branding.
2. Run structural validation and unit tests; check source/installer consistency.
3. On supported Draw.io Desktop and diagrams.net versions, import the root JSON, confirm exactly two MATIOS palettes, test EN/ES/PT/PT-BR labels, edit native groups and bend/attach all eight new connectors. Open representative sample diagrams in all three languages and both themes; verify contrast, labels and edge routing.
4. If desired regenerate authoritative previews with Draw.io CLI (`scripts/export_drawio.py`); review output. The local renderer is approximate, not equivalent to the editor.
5. Review public contents, then tag v1.0.0 and create a GitHub release with the installer ZIP in dist/. Never tag an untested candidate as stable.

The supplied installer is preserved byte-for-byte. `scripts/package.py` creates a repository archive (not a regenerated installer); `scripts/build.py` regenerates root XML and JSON from native module definitions. Installer updates require rebuilding and checking the installer too.
