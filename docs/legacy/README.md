# MATIOS Architecture Kit v1.0 — Complete / Compact · EN / ES / PT

## English — default
185 editable elements: MATIOS Core (111) and MATIOS C4 (74), in two independent palettes. English is the base label and fallback; Spanish (`es`) and Portuguese (`pt`, `pt-br`) are native label translations. The two Portuguese codes use the same Brazilian-oriented technical translation. Palette item titles are fixed multilingual search strings. The editor language or existing diagram preferences may determine the displayed language; the configuration does not force the editor language.

1. Extract the entire ZIP. Back up your existing Draw.io configuration and close previously imported MATIOS libraries.
2. Open Extras > Configuration > JSON and paste the **root `MATIOS_DrawIO_Configuration.json`**. Merge unrelated settings if necessary. Apply and restart.
3. Enable MATIOS Core and MATIOS C4 in More Shapes > MATIOS KIT if needed. Do not also import the XML unless you want duplicates.
4. Use Extras > Diagram Language (`en`, `es`, `pt`, `pt-br`) to select the language for supported shape labels.

The root `MATIOS_Complete.xml` is the portable flat library; it does not create two panels. `MATIOS_Core.xml` and `MATIOS_C4.xml`, and the module-level JSON/XML files, allow separate installation. ES/EN-suffixed root files and the EN folder library files are compatibility aliases or additional resources, not separate required installations. The category XML files are optional; importing them creates extra panels. Editable `.drawio` catalogues and templates, SVG and PNG assets are preserved as static reference resources, not dynamically translated. Native vector shapes and connectors remain editable; imported SVG/PNG graphics are not internally editable. C4 diagrams are manual views, not a synchronized semantic model.

## Español
185 elementos, dos paneles: MATIOS Core y MATIOS C4. Inglés es el idioma base y de respaldo. Para instalar, descomprime el ZIP, respalda la configuración previa, cierra las bibliotecas MATIOS anteriores y pega solo el JSON principal en Extras > Configuración > JSON. Aplica y reinicia. Usa Extras > Idioma del diagrama para elegir `en`, `es`, `pt` o `pt-br`. El XML principal es la biblioteca plana y portable; no lo importes además del JSON. Los XML/JSON de cada módulo permiten instalación independiente. Los títulos del buscador son trilingües fijos; los catálogos, plantillas e imágenes son recursos estáticos conservados. La configuración no fuerza el idioma de la interfaz.

## Português
185 elementos, dois painéis: MATIOS Core e MATIOS C4. O inglês é o idioma base e de fallback. Extraia o ZIP, faça backup da configuração anterior, feche as bibliotecas MATIOS anteriores e cole apenas o JSON principal em Extras > Configuração > JSON. Aplique e reinicie. Selecione `en`, `es`, `pt` ou `pt-br` em Extras > Idioma do diagrama. O XML principal é uma biblioteca plana e portátil; não o importe junto com o JSON. Cada módulo tem XML e JSON próprios. Os títulos de busca são fixos e trilíngues. Catálogos, modelos e imagens são recursos estáticos preservados. A configuração não força o idioma da interface.

## Package layout
- Root: Complete, Core and C4 XML, main JSON, catalogues and multilingual manuals.
- `01_Core/`, `02_C4_Model/`, `03_Complete/`: each has its own XML and JSON, plus resources.
- `04_Documentacion_General/`: design standard, changelog and instructions.
- `EN/`: additional English reference resources and library aliases.

## Validation
Release package, XML/JSON structure and component preservation checked programmatically. Live import and rendering in Draw.io have not been tested for this release.

References: https://c4model.com/diagrams/notation ; https://www.drawio.com/docs/reference/format-custom-shape-library/

## Bendable connectors / Conectores con puntos de paso / Conectores com pontos de passagem
8 additional native edges: L, Z, U, bidirectional, asynchronous, error, rounded and curved. Select an edge and drag a segment or right-click > Add Waypoint. The preconfigured orthogonal edges use segment routing and explicit waypoints. The existing 9 Core connectors remain available.
ES: Selecciona una flecha y arrastra un segmento o usa Añadir punto de paso. Los ocho nuevos conectores están en MATIOS Core.
PT: Selecione uma seta e arraste um segmento ou use Adicionar ponto de passagem. Os oito novos conectores estão em MATIOS Core.
See `01_Core/02_Catalogo/MATIOS_Bendable_Connectors.drawio` for native examples. Historical catalogues and static exports are retained; they do not include the eight new edges. Live editor testing is pending.
