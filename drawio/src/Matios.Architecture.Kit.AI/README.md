# MATIOS AI · Signature preview

A provider-neutral, native drawing vocabulary for inference, retrieval, agent/tool
orchestration and assurance. **59 shape kinds + 12 connector kinds**, each in light
and dark themes: **142 palette entries** and **96 editable examples**.

[Offline gallery](gallery.html) · [Palette inventory](CATALOG.md) ·
[Coverage and sources](../../docs/modules/ai-coverage.md) ·
[Validation and editor acceptance](../../docs/modules/ai-validation.md)

## Install and open

1. In Draw.io Desktop or diagrams.net, use **File → Open Library from → Device**
   and select `MATIOS_AI.xml` in this directory.
2. Alternatively, back up existing configuration and merge the `matios-ai` entry
   from `MATIOS_AI_Configuration.json` into its library collection. Preserve
   existing panels and settings; this optional module is not in the base installer.
3. Open an example with **File → Open from → Device**, selecting its
   `architecture.drawio` or identical `architecture.xml`.
4. Open `gallery.html` locally to filter examples by language, theme and view.
   Click an SVG preview for full size; PNG files are exported at 3× scale.

The standalone preview archive retains `src`, `samples` and `docs` as sibling
folders. Extract the whole archive to preserve relative links. A library XML
contains palette entries; an example XML contains a diagram, not an AI workflow.

## Example languages

[English](../../samples/en/ai/README.md) ·
[Spanish](../../samples/es/ai/README.md) ·
[Portuguese](../../samples/pt/ai/README.md)

Each language has 16 scenarios in light and dark themes (32 diagrams). Every
scenario includes DRAWIO, XML, vector SVG and high-density PNG. Library objects
carry EN/ES/PT/PT-BR labels; example documents use fixed localized labels.
Documentation and scenario folder identifiers remain English.

## Edit native diagrams

Cards contain native text, rails, badges and inline vector glyphs. Select the
semantic card to move it or attach an edge; decorative cells are not endpoints.
Boundary children move with their native parent. Edit labels in their text cells.
Connectors use native orthogonal routing: drag a segment or add waypoints, then
reconnect the endpoint to another semantic card. Preserve the connector kind
when changing its route; an authorized call means something different from a
proposal or observation. Library IDs are prefixed `ai-shape-` and `ai-edge-`.

## Interpretation

- A model generates a candidate; application code owns authorization and execution.
- Retrieval provides untrusted source data. ACLs, tenant scope, embedding versions
  and provenance must be implemented independently of the drawing.
- MCP examples pin the conceptual **2025-11-25** protocol revision. A host manages
  a client/server connection; tools, resources and prompts are distinct primitives.
- Agent loops have explicit step/cost limits and stop conditions. Human approval
  binds the exact proposed action, target and arguments in the supervised example.
- Evaluation includes held-out cases, calibrated judges and human review. Feedback
  does not update a live model automatically.

This is a complete local preview for the declared scope, not an exhaustive AI
standard, runtime, model SDK, prompt-injection defense, training job, deployment
or certification. It makes no provider-specific API or model-quality guarantees.
Interactive palette import, language switching and editing acceptance remain
separate Desktop/web checks in the validation guide.

## Rebuild

From the Draw.io edition root (`drawio/` in this repository):

```sh
python scripts/build_ai.py
python scripts/build_ai.py --export "<Draw.io executable>"
python scripts/package_ai.py
python -m unittest discover -s tests -p test_ai.py
```

The generator accepts `--output` as a workspace root, plus `--language`, `--theme`
and `--sample` to select exports. Generation always writes the complete native
matrix; filters select only previews. Rendering uses Draw.io's native exporter.
