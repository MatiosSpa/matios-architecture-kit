# Installation / Instalación / Instalação

Follow the Quick Start in [English](../README.md), [Español](../README.es.md) or [Português](../README.pt.md). Use the root JSON for two palettes. Use the separate Core and C4 XML files for manual two-palette installation; Complete XML creates one flat library. Back up and merge unrelated configuration settings. Close duplicate MATIOS libraries. The distribution ZIP contains the original installer with root and module files; the repository adds localized examples and development tools.

## Optional notation modules

[UML2](../src/Matios.Architecture.Kit.UML2/README.md),
[BPMN](../src/Matios.Architecture.Kit.BPMN/README.md),
[Security](../src/Matios.Architecture.Kit.Security/README.md),
[Cloud](../src/Matios.Architecture.Kit.Cloud/README.md),
[AI](../src/Matios.Architecture.Kit.AI/README.md) and
[Data](../src/Matios.Architecture.Kit.Data/README.md) have independent XML libraries
and JSON configurations. Use File → Open Library from → Device for a palette,
and File → Open from → Device for an example DRAWIO. Merge optional JSON library
entries into existing configuration after backing it up. The original installer
and root two-palette configuration do not install these modules automatically.
BPMN uses native editable geometry; its XML examples are Draw.io documents, not
workflow-engine definitions. Each module includes an offline gallery and its own
installation, editing and acceptance guide.
