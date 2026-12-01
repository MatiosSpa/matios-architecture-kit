# Installation / Instalación / Instalação

Follow the Quick Start in [English](../README.md), [Español](../README.es.md) or [Português](../README.pt.md). Use the root JSON for two palettes. Use the separate Core and C4 XML files for manual two-palette installation; Complete XML creates one flat library. Back up and merge unrelated configuration settings. Close duplicate MATIOS libraries. The distribution ZIP contains the original installer with root and module files; the repository adds localized examples and development tools.

## Load all fourteen MATIOS palettes

Use [MATIOS_All_Modules_Configuration.json](../MATIOS_All_Modules_Configuration.json)
to enable Core, C4, UML2, BPMN, Security, Cloud, AI, Data, DevOps, Integration,
Observability, Icons, Blocks and Network together. It contains 3,819 entries across fourteen independent
palettes and preserves their existing native graphs and translations.

1. Open that JSON in a text editor and copy its entire contents.
2. Open **Extras → Configuration** in Draw.io; select the **JSON** tab if present.
3. Replace the previous MATIOS-only configuration with the complete JSON. If
   unrelated custom settings exist, back them up and merge them first.
4. Apply the configuration and restart Draw.io. On a fresh profile, all fourteen
   MATIOS panels are selected by default. Existing profiles can retain their
   previous selection; use the steps below if only Core and C4 appear.

### Existing profiles: only Core and C4 appear

The configuration registers libraries, while Preferences stores which ones are
currently selected. `defaultLibraries` supplies the initial selection; it does
not replace an existing Preferences `libraries` string. Reapplying the same
configuration alone does not update that saved selection.

After applying the combined configuration, open **More Shapes**, select the twelve
additional MATIOS modules in **MATIOS KIT**, and apply. Alternatively, in
**Extras → Configuration → Preferences**, append the following IDs to the
existing `libraries` string, separated by semicolons:

```text
matios-uml2;matios-bpmn;matios-security;matios-cloud;matios-ai;matios-data;matios-devops;matios-integration;matios-observability;matios-icons;matios-blocks;matios-network
```

Keep existing IDs, including `matios-core` and `matios-c4`, and avoid duplicates.
Apply the Preferences change and restart the editor. Change only that field;
do not replace the whole Preferences object with the combined configuration.
The configuration's `libraries` array and the Preferences `libraries` string
serve different purposes. No preference reset is required.

This distinction is documented in the official
[configuration reference](https://www.drawio.com/docs/reference/configure-diagram-editor/)
and [preferences implementation](https://github.com/jgraph/drawio/blob/dev/src/main/webapp/js/diagramly/Settings.js).

This is an opt-in combined configuration. The original
`MATIOS_DrawIO_Configuration.json` still installs only Core and C4, and the
original installer is unchanged. Close manually imported duplicate MATIOS XML
libraries if they are also open. The combined configuration does not change
existing diagram page colors; see Sample themes below.

Regenerate the combined file after changing any source configuration with
`python scripts/build_all_modules_config.py`. Automated tests verify source
equality, all fourteen enabled IDs, entry counts and deterministic generation.

### Icons upgrade

Icons is the new twelfth panel, with 14 category sections and 2,132 entries.
A profile that already shows the original eleven panels only needs to enable
`matios-icons`. Its interactive acceptance remains pending; the confirmation
below concerns the original eleven. [Icons guide](../src/Matios.Architecture.Kit.Icons/README.md).

### Blocks upgrade

Blocks is panel thirteen, with 16 reusable compositions and 32 light/dark entries.
Enable `matios-blocks` after applying the updated configuration. Each block embeds
its artwork and works without loading Icons separately. Existing preferences can
hide new panels; preserve unrelated settings. Interactive Blocks acceptance remains
pending. [Blocks guide](../src/Matios.Architecture.Kit.Blocks/README.md).

### Network upgrade

Network is panel fourteen, with 30 device shapes and six link types in two themes
(72 entries). Enable `matios-network` after applying the updated configuration.
The panel contains topology symbols, numbered equipment fronts, rack components
and native connections. Interactive acceptance remains pending.
[Network guide](../src/Matios.Architecture.Kit.Network/README.md).

### Confirmed installation — 2026-11-30

The owner confirmed successful loading of all eleven MATIOS panels after
updating the Preferences `libraries` selection and restarting. The supplied
screenshot shows Core, C4, UML2, BPMN, Security, Cloud, AI, Data, DevOps,
Integration and Observability together. The combined JSON was already loaded;
the saved selection was the missing installation step. No preference reset or
change to the library definitions was needed.

This confirms combined panel loading in the owner's tested environment. The
exact editor version was not provided; this result does not certify every
editing operation or separate installation in another editor.

## Optional notation modules

[UML2](../src/Matios.Architecture.Kit.UML2/README.md),
[BPMN](../src/Matios.Architecture.Kit.BPMN/README.md),
[Security](../src/Matios.Architecture.Kit.Security/README.md),
[Cloud](../src/Matios.Architecture.Kit.Cloud/README.md),
[AI](../src/Matios.Architecture.Kit.AI/README.md),
[Data](../src/Matios.Architecture.Kit.Data/README.md),
[DevOps](../src/Matios.Architecture.Kit.DevOps/README.md),
[Integration](../src/Matios.Architecture.Kit.Integration/README.md) and
[Observability](../src/Matios.Architecture.Kit.Observability/README.md) have independent XML libraries
and JSON configurations. Use File → Open Library from → Device for a palette,
and File → Open from → Device for an example DRAWIO. Merge optional JSON library
entries into existing configuration after backing it up. The original installer
and root two-palette configuration do not install these modules automatically.
BPMN uses native editable geometry; its XML examples are Draw.io documents, not
workflow-engine definitions. Each module includes an offline gallery and its own
installation, editing and acceptance guide.

## Sample themes

The `light` and `dark` folders define the diagram palette independently of the
editor's own appearance. Every sample page saves `adaptiveColors="none"`, so
Draw.io does not invert an already-dark MATIOS palette a second time. This
applies to Core/C4/connectors, UML2, BPMN, Security, Cloud, AI, Data, DevOps, Integration and Observability.

Close an older open copy and reopen the updated DRAWIO or XML. For a personal
diagram created from an older copy, select **Adaptive Colors → None** in the
page settings (the location varies by editor version). Repeat for each page.
You can keep the editor interface in either Light or Dark mode.

In diagrams.net 32.7.10, the observed path is **File → Page Setup → Advanced →
Adaptive Colors → None → Apply**. With the Spanish interface, use **Archivo →
Configuración de la Página → Avanzado → Colores adaptables → Ninguno → Aplicar**.
Repeat this for each page of a personal diagram. Existing catalog samples
already store this setting.

Importing a palette into an existing document does not change that document's
page settings. Select None there if you want to preserve the library's authored
colors. This correction does not overwrite global editor preferences.

See the official [adaptive colors documentation](https://www.drawio.com/docs/manual/editor/appearance/adaptive-colours/)
for the automatic, simple and none behaviors.
