# Releasing

1. Confirm MIT licensing and rights to all resources; confirm public donation addresses and branding.
2. Run structural validation and unit tests; check source/installer consistency.
3. On supported Draw.io Desktop and diagrams.net versions, import `drawio/MATIOS_DrawIO_Configuration.json`, confirm exactly two MATIOS palettes, test EN/ES/PT/PT-BR labels, edit native groups and bend/attach all eight new connectors. Check `drawio/MATIOS_All_Modules_Configuration.json` separately for all eleven panels, including existing Preferences selections. Open representative sample diagrams in all three languages and both themes; verify contrast, labels and edge routing.
4. If desired regenerate authoritative previews with Draw.io CLI (`drawio/scripts/export_drawio.py`); review output. The local renderer is approximate, not equivalent to the editor.
5. Review public contents, then tag v1.0.0 and create a GitHub release with the installer ZIP in `drawio/dist/`. Never tag an untested candidate as stable.

The supplied installer is preserved byte-for-byte. `scripts/package.py` creates a repository archive (not a regenerated installer); `drawio/scripts/build.py` regenerates the edition's XML and JSON from native module definitions. Installer updates require rebuilding and checking the installer too. Optional preview archives retain their standalone internal paths; the repository's `drawio/` prefix does not change those archive layouts.

## Repository archive

Commit the intended contents before running `python scripts/package.py <new-output.zip>`.
The default source is `HEAD`; `--ref <commit>` selects another committed revision.
The command archives the committed tree, excludes staged-only changes and local
untracked files, verifies ZIP integrity and writes a SHA-256 sidecar. Existing
archive or checksum destinations are rejected. Repeated builds of the same
commit with the same Git version produce identical bytes; line-ending settings
are fixed for export. The archive includes existing distribution files without
rebuilding the original installer or optional module packages.

See the [cross-module editor review](drawio/docs/editor-review-2026-11-30.md) for current
interactive evidence and the checks that remain open. A repository archive is
not a stable release or a replacement for those acceptance gates.
