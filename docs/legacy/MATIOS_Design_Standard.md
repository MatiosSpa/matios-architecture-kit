MATIOS Architecture Kit v1.0 — Compact EN / ES / PT

Current installation / Instalación actual / Instalação atual: see root README.md. Use the root JSON for the two-panel layout; XML imports are optional alternatives. Instructions below for XML are manual alternative installation only.

# MATIOS Design Standard

# MATIOS Architecture Kit v1.0

Core: 103 elementos originales, 10 categorías. C4: 74 elementos nuevos, 10 categorías. Complete: 177 elementos.

## Importación
Descomprimir el ZIP. Archivo > Abrir biblioteca desde > Dispositivo. Seleccionar el XML de la raíz: MATIOS_Core.xml, MATIOS_C4.xml o MATIOS_Complete.xml, según el paquete. Para paneles desplegables separados, importar los XML numerados de 01_Bibliotecas en cada módulo, en lugar del XML global. No importar ambas variantes a la vez si se quiere evitar duplicados.

Los .drawio se abren como diagramas. Las tarjetas nativas son grupos: doble clic o desagrupar para editar campos/figuras. Las flechas son aristas nativas; los límites son swimlanes. Los SVG/PNG son exportaciones gráficas; no sustituyen el XML editable. Las exportaciones simplifican algunos detalles de renderizado.

## C4
C1: contexto de un sistema. C2: aplicaciones y almacenes de datos (no equivalen a Docker). C3: componentes dentro de un contenedor. C4: código, con ejemplos UML. Complementos: paisaje, dinámico, despliegue. Las relaciones C4 son dirigidas y deben etiquetarse; incluir protocolo entre contenedores. Cada elemento necesita tipo y descripción; contenedores/componentes necesitan tecnología. Añadir título, alcance y leyenda.

Las tarjetas y las relaciones son formas editables, no un modelo semántico sincronizado; actualizar manualmente las vistas relacionadas. Los ejemplos de certificados son ficticios, no documentación oficial de un sistema real.

Referencias: https://c4model.com/diagrams/notation ; https://c4model.com/diagrams ; https://www.drawio.com/docs/reference/format-custom-shape-library/

Validación: estructura XML y referencias programáticas; importación y renderización real en Draw.io pendientes.

## Paleta
- person: `#2563EB`
- system: `#2563EB`
- external: `#64748B`
- web: `#0891B2`
- service: `#7951C6`
- data: `#008C77`
- infra: `#007FA5`
- code: `#6555A8`
- note: `#C17B18`

Mantener contraste legible, tipografía Helvetica/Arial, formas nativas y etiquetas explícitas; el color nunca es el único indicador.
