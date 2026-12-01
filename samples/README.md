# Samples

All examples live here, organized first by language and then by thirteen groups.

| Language | Base | UML2 | BPMN | Security | Cloud | AI | Data | DevOps | Integration | Observability |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| English | [22 examples](en/base/README.md) | [32 examples](en/uml2/README.md) | [32 examples](en/bpmn/README.md) | [32 examples](en/security/README.md) | [32 examples](en/cloud/README.md) | [32 examples](en/ai/README.md) | [32 examples](en/data/README.md) | [32 examples](en/devops/README.md) | [32 examples](en/integration/README.md) | [32 examples](en/observability/README.md) |
| Spanish | [22 examples](es/base/README.md) | [32 examples](es/uml2/README.md) | [32 examples](es/bpmn/README.md) | [32 examples](es/security/README.md) | [32 examples](es/cloud/README.md) | [32 examples](es/ai/README.md) | [32 examples](es/data/README.md) | [32 examples](es/devops/README.md) | [32 examples](es/integration/README.md) | [32 examples](es/observability/README.md) |
| Portuguese | [22 examples](pt/base/README.md) | [32 examples](pt/uml2/README.md) | [32 examples](pt/bpmn/README.md) | [32 examples](pt/security/README.md) | [32 examples](pt/cloud/README.md) | [32 examples](pt/ai/README.md) | [32 examples](pt/data/README.md) | [32 examples](pt/devops/README.md) | [32 examples](pt/integration/README.md) | [32 examples](pt/observability/README.md) |

## Folder layout

```text
samples/
  en/ | es/ | pt/
    base/
      core/<scenario>/light/
      c4/<scenario>/<light|dark>/
      connectors/bendable-connectors/light/
    uml2/<scenario>/<light|dark>/
    bpmn/<scenario>/<light|dark>/
    security/<scenario>/<light|dark>/
    cloud/<scenario>/<light|dark>/
    ai/<scenario>/<light|dark>/
    data/<scenario>/<light|dark>/
    devops/<scenario>/<light|dark>/
    integration/<scenario>/<light|dark>/
    observability/<scenario>/<light|dark>/
    icons/<scenario>/<light|dark>/
    blocks/<scenario>/<light|dark>/
    network/<scenario>/<light|dark>/
```

Each theme folder contains `architecture.drawio`, an identical XML counterpart,
a vector SVG preview and a high-density PNG preview. There are 360 editable
examples per language, 1,080 in total. Base includes seven Core scenarios, seven
C4 scenarios in both themes, and one connector scenario. The nine architecture extension groups each have 16 scenarios in both themes;
Icons has seven scenarios, Blocks has eight and Network has ten, all in both themes.

Libraries, configuration, manifests and offline galleries remain under their
module directories in `src`. Their manifests link to the centralized examples.
There are no duplicated example trees, shortcuts or symbolic links.

## Migrating existing paths

The previous base folders now have a `base/` prefix within each language.
Examples previously under a module's `samples/<language>/<scenario>-<theme>/`
now live here under `<language>/<group>/<scenario>/<theme>/`.
Repository links, generators and standalone preview archives use this layout.
External bookmarks to old paths need updating. Diagram and image content is
unchanged, and the original base installer is preserved.

The [base catalog](index.json) preserves legacy sample slugs and records each
new path relative to its language folder. The additional groups use their module
manifests. The ten-group inventory is validated against both sources.

## Maintaining previews and indexes

Run from the repository root:

```sh
python scripts/build_sample_index.py
python scripts/validate.py
python -m unittest discover -s tests
```

The base export tool accepts `--language`, `--family`, `--sample` and `--theme`:

```sh
python scripts/export_drawio.py --exe drawio --language es --family c4 --sample c1-system-context --theme dark
```

Module generators (`build_uml.py`, `build_bpmn.py`, `build_security.py`, `build_cloud.py`, `build_ai.py`, `build_data.py`) now treat
`--output` as a **workspace root**, containing both `src` and `samples`. The
default is this repository. To generate an isolated copy, pass a new empty
workspace directory. Module exports use the paths in the generated manifest.
Rebuilding navigation does not require re-exporting images.

Each optional preview ZIP contains its module directory and its own centralized
sample folders. Extract the whole archive and retain the relative layout so its
gallery, documentation and editable examples remain linked.

## DevOps

Source, build, delivery and operations: 16 scenarios in both themes per language.
[English](en/devops/README.md) · [Spanish](es/devops/README.md) · [Portuguese](pt/devops/README.md).

## Integration

Connectivity, routing, messaging and reliability: 16 scenarios in both themes per language.
[English](en/integration/README.md) · [Spanish](es/integration/README.md) · [Portuguese](pt/integration/README.md).

## Observability

Instrumentation, pipelines, objectives and response: 16 scenarios in both themes per language.
[English](en/observability/README.md) · [Spanish](es/observability/README.md) · [Portuguese](pt/observability/README.md).

## Icons

[English](en/icons/README.md) · [Español](es/icons/README.md) · [Português](pt/icons/README.md): 14 examples per language.

## Blocks

[English](en/blocks/README.md) · [Español](es/blocks/README.md) · [Português](pt/blocks/README.md): 16 examples per language with reusable native compositions.

## Network

[English: 20 examples](en/network/README.md) · [Spanish: 20 examples](es/network/README.md) · [Portuguese: 20 examples](pt/network/README.md).

Topology symbols, detailed numbered ports, editable links and 12U/24U/42U rack elevations.
