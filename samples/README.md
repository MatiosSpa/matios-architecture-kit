# Samples

Choose a language, then a diagram family:

| Language | Core, C4 and connectors | UML2 | BPMN | Security |
| --- | --- | --- | --- | --- |
| English | [Gallery](en/README.md) | [Examples](../src/Matios.Architecture.Kit.UML2/samples/en/README.md) | [Examples](../src/Matios.Architecture.Kit.BPMN/samples/en/README.md) | [Examples](../src/Matios.Architecture.Kit.Security/samples/en/README.md) |
| Spanish | [Gallery](es/README.md) | [Examples](../src/Matios.Architecture.Kit.UML2/samples/es/README.md) | [Examples](../src/Matios.Architecture.Kit.BPMN/samples/es/README.md) | [Examples](../src/Matios.Architecture.Kit.Security/samples/es/README.md) |
| Portuguese | [Gallery](pt/README.md) | [Examples](../src/Matios.Architecture.Kit.UML2/samples/pt/README.md) | [Examples](../src/Matios.Architecture.Kit.BPMN/samples/pt/README.md) | [Examples](../src/Matios.Architecture.Kit.Security/samples/pt/README.md) |

## Folder layout

Root samples follow `language/family/scenario/theme/`:

```text
samples/
  en/ | es/ | pt/
    core/
      multitier-web/light/
      ...
    c4/
      c1-system-context/light/
      c1-system-context/dark/
      ...
    connectors/
      bendable-connectors/light/
```

Each theme folder contains `architecture.drawio`, its identical XML counterpart,
a vector SVG preview, a high-density PNG preview and a README. Core has seven
scenarios, C4 has seven scenarios in both themes, and Connectors has one scenario:
22 variants per language, 66 in total. Themes without an existing example are
not added by this reorganization.

UML2, BPMN and Security retain their canonical examples inside their independent
modules. The language galleries link directly to those examples.

## Migrating existing paths

The previous `language/slug/` folders have moved. The [catalog](index.json)
preserves each legacy `slug` and records its new `family`, `scenario`, `theme`
and `path` relative to the language folder. For example:

| Previous folder within a language | Current folder |
| --- | --- |
| `multitier-web/` | `core/multitier-web/light/` |
| `c1-system-context/` | `c4/c1-system-context/light/` |
| `c1-system-context-dark/` | `c4/c1-system-context/dark/` |
| `bendable-connectors/` | `connectors/bendable-connectors/light/` |

Repository links use the new locations. External bookmarks to old folders need
updating; there are no duplicate files or redirects. Native diagrams and image
bytes are unchanged, and the original installer remains intact.

## Maintaining previews and indexes

Run these commands from the repository root:

```sh
python scripts/build_sample_index.py
python scripts/validate.py
python -m unittest discover -s tests
```

The export tool reads the catalog and supports `--language`, `--family`,
`--sample` and `--theme`. A scenario selects its available themes; a legacy
`-dark` slug still selects only that dark variant. For example:

```sh
python scripts/export_drawio.py --exe drawio --language es --family c4 --sample c1-system-context --theme dark
```

Use the layout and export tools only when intentionally changing diagram geometry
or previews. Rebuilding navigation does not require re-exporting images.
