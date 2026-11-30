# Repository edition layout

The 2026-11-30 migration separates the existing Draw.io edition before Mermaid
implementation. The repository remains a single project with shared governance,
branding and history.

| Previous repository-relative location | Current repository-relative location |
|---|---|
| `MATIOS_*.json`, `MATIOS_*.xml` | `drawio/` with the same filenames |
| `src/`, `samples/`, `catalogs/`, `locales/` | The same directories under `drawio/` |
| `docs/`, `dist/` | `drawio/docs/`, `drawio/dist/` |
| Draw.io `scripts/`, `tests/`, `requirements-dev.txt` | The same locations under `drawio/` |
| `README.md`, `README.es.md`, `README.pt.md` | Full edition guides under `drawio/`; navigation retained at the root |
| `assets/` | `shared/assets/` |
| `scripts/package.py` and its test | Remain at the repository root |

Examples still use `samples/{en,es,pt}/{group}/.../{light,dark}/architecture.drawio`
relative to this edition. The groups remain base, UML2, BPMN, Security, Cloud,
AI, Data, DevOps, Integration and Observability; base contains Core, C4 and
connectors. There is one physical copy of each example.

## Commands and distributions

Run the module commands in this edition's guides from the `drawio/` directory.
All Draw.io scripts resolve their edition root from their own file location.
Repository-wide checks, archive tooling and CI remain at the repository root;
the [main guide](../../README.md#development) lists the complete checks.

The original Core/C4 installer remains byte-for-byte unchanged. Optional preview
archives retain their standalone internal paths (`src/`, `samples/`, `docs/`,
`LICENSE`); their documentation now identifies the edition working directory.
The edition's LICENSE is an exact distribution copy of the repository license,
checked by the repository layout tests.

No palette IDs, native diagram content, theme policies or image resolution change
as part of this migration. Installed JSON configurations remain self-contained;
no editor preference reset or reinstallation is required because of the folder
move. File shortcuts and bookmarks to old checkout paths need the new locations.

Mermaid currently has only a reserved directory and scope document. Its diagrams,
themes, examples and compatibility checks will be implemented separately.

## Migration verification

Local verification on 2026-11-30 passed the structural validator, 104 Draw.io
tests and five repository-wide tests. The documentation scan resolved 12,072
local links without missing targets. All 930 native sample documents remain
present; byte comparisons preserved every existing native/XML and image asset,
as well as the original installer and configuration files.

All nine optional preview archives retain their previous entry lists and differ
only in Markdown documentation contents. Reproducibility and archive/source
consistency checks passed. These results validate the repository migration;
the earlier owner-confirmed panel installation and remaining interactive
acceptance scope are unchanged. No new editor session was used for this check.
