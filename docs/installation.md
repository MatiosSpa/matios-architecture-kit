# Installation / Instalación / Instalação

Start with the illustrated all-modules instructions in
[English](../README.md#quick-start), [Español](../README.es.md#inicio-rápido) or
[Português](../README.pt.md#início-rápido). All three guides use the same original
screenshots, with localized instructions. Core/C4-only installation is an optional
smaller setup. The historical base ZIP does not install all fourteen modules.

The screenshots show the Spanish interface and the original eleven-panel setup.
They illustrate navigation, not acceptance of the three newer panels. Use the
current IDs below for Icons, Blocks and Network as well. Click an image to view
it at its original resolution.

## Load all fourteen MATIOS palettes

Use [MATIOS_All_Modules_Configuration.json](../MATIOS_All_Modules_Configuration.json)
to enable Core, C4, UML2, BPMN, Security, Cloud, AI, Data, DevOps, Integration,
Observability, Icons, Blocks and Network together. It contains 3,819 entries across fourteen independent
palettes and preserves their existing native graphs and translations.

1. Back up your existing configuration and preferences. Open the all-modules JSON
   linked above as raw text or download it, then copy its entire contents.
2. Open **Extras → Configuration** in Draw.io (Spanish: **Extras → Configuración**).

[![Open Extras and select Configuration](assets/installation/01-extras-configuration.png)](assets/installation/01-extras-configuration.png)

3. Select the **JSON** tab and replace the previous MATIOS-only configuration
   with the complete JSON. If unrelated custom settings exist, merge them first.
   Click **Apply** and restart Draw.io.

[![Paste the all-modules JSON in Configuration; Preferences is a separate button](assets/installation/02-configuration-json.png)](assets/installation/02-configuration-json.png)

On a fresh profile, all fourteen MATIOS panels are selected by default. Existing
profiles can retain their previous selection; use the steps below if any panels
are missing.

### Existing profiles: only Core and C4 appear

The configuration registers libraries, while Preferences stores which ones are
currently selected. `defaultLibraries` supplies the initial selection; it does
not replace an existing Preferences `libraries` string. Reapplying the same
configuration alone does not update that saved selection.

After applying the combined configuration, open **More Shapes**, select the missing
MATIOS modules in **MATIOS KIT**, and apply. Alternatively, reopen
**Extras → Configuration → Preferences** (Spanish: **Preferencias**) and find the
`"libraries"` string:

[![Preferences libraries field in the original eleven-panel setup](assets/installation/03-preferences-libraries.png)](assets/installation/03-preferences-libraries.png)

Add any missing IDs from this complete fourteen-module list, separated by semicolons.
Preserve existing IDs, including non-MATIOS libraries, and avoid duplicates:

```text
matios-core;matios-c4;matios-uml2;matios-bpmn;matios-security;matios-cloud;matios-ai;matios-data;matios-devops;matios-integration;matios-observability;matios-icons;matios-blocks;matios-network
```

The screenshot predates Icons, Blocks and Network; their IDs are included above.
Change only the `"libraries"` value, keeping the surrounding JSON valid. Apply the
Preferences change and restart the editor. Check for Core, C4, UML2, BPMN, Security,
Cloud, AI, Data, DevOps, Integration, Observability, Icons, Blocks and Network in
the sidebar. If any are missing, verify both the combined configuration and the
saved selection.

Do not replace the whole Preferences object with the combined configuration.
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
