## What this adds

This proposes a MATIOS Architecture Kit entry in the Vector Libraries catalog, with a direct link that loads eleven XML libraries hosted in the project's own GitHub repository. The change is limited to the catalog README; it does not add editor code or change default palettes.

MATIOS provides 1,583 native editable entries across Core, C4, UML2, BPMN, Security, Cloud, AI, Data, DevOps, Integration and Observability. The libraries share a visual style and include English, Spanish and Portuguese label metadata. The project includes 930 editable sample files across languages and themes; this number counts localized/theme variants, not 930 distinct scenarios.

## Try and inspect

- [Load all eleven libraries](https://app.diagrams.net/?splash=0&clibs=Uhttps%3A%2F%2Fraw.githubusercontent.com%2FMatiosSpa%2Fmatios-architecture-kit%2Fmain%2FMATIOS_Core.xml;Uhttps%3A%2F%2Fraw.githubusercontent.com%2FMatiosSpa%2Fmatios-architecture-kit%2Fmain%2FMATIOS_C4.xml;Uhttps%3A%2F%2Fraw.githubusercontent.com%2FMatiosSpa%2Fmatios-architecture-kit%2Fmain%2Fsrc%2FMatios.Architecture.Kit.UML2%2FMATIOS_UML2.xml;Uhttps%3A%2F%2Fraw.githubusercontent.com%2FMatiosSpa%2Fmatios-architecture-kit%2Fmain%2Fsrc%2FMatios.Architecture.Kit.BPMN%2FMATIOS_BPMN.xml;Uhttps%3A%2F%2Fraw.githubusercontent.com%2FMatiosSpa%2Fmatios-architecture-kit%2Fmain%2Fsrc%2FMatios.Architecture.Kit.Security%2FMATIOS_Security.xml;Uhttps%3A%2F%2Fraw.githubusercontent.com%2FMatiosSpa%2Fmatios-architecture-kit%2Fmain%2Fsrc%2FMatios.Architecture.Kit.Cloud%2FMATIOS_Cloud.xml;Uhttps%3A%2F%2Fraw.githubusercontent.com%2FMatiosSpa%2Fmatios-architecture-kit%2Fmain%2Fsrc%2FMatios.Architecture.Kit.AI%2FMATIOS_AI.xml;Uhttps%3A%2F%2Fraw.githubusercontent.com%2FMatiosSpa%2Fmatios-architecture-kit%2Fmain%2Fsrc%2FMatios.Architecture.Kit.Data%2FMATIOS_Data.xml;Uhttps%3A%2F%2Fraw.githubusercontent.com%2FMatiosSpa%2Fmatios-architecture-kit%2Fmain%2Fsrc%2FMatios.Architecture.Kit.DevOps%2FMATIOS_DevOps.xml;Uhttps%3A%2F%2Fraw.githubusercontent.com%2FMatiosSpa%2Fmatios-architecture-kit%2Fmain%2Fsrc%2FMatios.Architecture.Kit.Integration%2FMATIOS_Integration.xml;Uhttps%3A%2F%2Fraw.githubusercontent.com%2FMatiosSpa%2Fmatios-architecture-kit%2Fmain%2Fsrc%2FMatios.Architecture.Kit.Observability%2FMATIOS_Observability.xml)
- [Load Core and C4 only](https://app.diagrams.net/?splash=0&clibs=Uhttps%3A%2F%2Fraw.githubusercontent.com%2FMatiosSpa%2Fmatios-architecture-kit%2Fmain%2FMATIOS_Core.xml;Uhttps%3A%2F%2Fraw.githubusercontent.com%2FMatiosSpa%2Fmatios-architecture-kit%2Fmain%2FMATIOS_C4.xml)
- [Project and examples](https://github.com/MatiosSpa/matios-architecture-kit)
- [Installation and language behavior](https://github.com/MatiosSpa/matios-architecture-kit/blob/main/docs/installation.md)
- [MIT license](https://github.com/MatiosSpa/matios-architecture-kit/blob/main/LICENSE)

XML libraries use the standard `mxlibrary` format with native graph entries. They can be imported individually without installing a plugin. Label translation depends on the editor's diagram-language settings; importing an XML library does not apply the project's separate JSON configuration.

## Visual examples

These are existing Draw.io exports from editable source diagrams, not mockups of the editor.

![C4 system context — light theme](https://raw.githubusercontent.com/MatiosSpa/matios-architecture-kit/main/docs/community/drawio-libs/images/c4-context.png)

![AI tenant-aware retrieval — dark theme](https://raw.githubusercontent.com/MatiosSpa/matios-architecture-kit/main/docs/community/drawio-libs/images/ai-tenant-rag.png)

[Six full-resolution examples and their native sources](https://github.com/MatiosSpa/matios-architecture-kit/blob/main/docs/community/drawio-libs/README.md#visual-examples).

## Scope and verification

Core and C4 form the base kit. The nine additional modules are previews with their broader acceptance checklists retained in the project. The local kit passes 107 automated tests and its base validator. A documented editor review covers eleven XML library imports and representative insertion/language behavior; the owner also confirmed all eleven configured panels loading together. These checks are distinct from validating the public URL-loading workflow for this submission.

[Editor review and remaining checks](https://github.com/MatiosSpa/matios-architecture-kit/blob/main/docs/editor-review-2026-11-30.md).

The project declares the MIT license, copyright MatiosSpa. Its own repository remains the source for libraries, examples and maintenance. This proposal requests a catalog listing, not bundled installation or official endorsement.
