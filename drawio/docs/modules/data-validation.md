# Data validation

Run development commands from the Draw.io edition directory (`drawio/` in the repository).

Scope: 154 palette entries, 63 shape kinds, 14 connector kinds and 96 examples
across modeling, movement, platforms and governance.

## Reproduction

Run from the Draw.io edition root (`drawio/` in this repository):

```sh
python scripts/build_data.py
python scripts/build_data.py --export "<Draw.io executable>"
python scripts/package_data.py
python scripts/validate.py
python -m unittest discover -s tests
```

Nine Data tests check library/configuration equality, unique IDs, translations,
full language/theme/scenario coverage, all palette kinds exercised, semantic
endpoints, child containment, deterministic generation, native SVG text, PNG
scale, gallery/manifest links and independent package reproducibility. Modeling
checks cover key annotations, optional receipt cardinality, star-schema references
and grain. Flow checks distinguish ETL from ELT, CDC from batch transfer,
event-time lateness, quality rejection, job/run identity and checkpoint advancement.

## Rendering

Official SVG/PNG exports use Draw.io Desktop 28.0.4. SVG retains vector geometry,
text and an explicit theme background. PNG is exported at 3× scale with a DPI
consistency check; text uses at least 18 canvas units. Staged exports are verified
before replacement. Badges and cardinality markers use inline/native vectors,
without external icon, stencil or font downloads.

## Local evidence

Verified locally on 2026-11-30:

- Full repository suite: 67 tests passed, including nine Data tests.
- All 96 native examples have matching XML, official vector SVG and 3× PNG.
  PNG dimensions are 3002 pixels wide and 4088–6518 pixels high.
- Visual review covered six language/theme contact sheets, eight palette sheets
  containing all 154 entries, and enlarged relational, dimensional and lakehouse
  diagrams. Fields, crow's-foot markers, native boundaries and routing are legible.
- All 2572 pre-existing diagram, image and archive files retain their SHA-256
  hashes; 8426 local documentation/gallery links resolve.
- The independent ZIP contains 396 files. Repeated packaging is byte-identical;
  missing assets fail preflight without replacing an existing package.
- The sample catalog now contains 642 native examples across seven groups,
  with 214 examples per language.

An auxiliary palette batch encountered a Draw.io process error. Re-exporting
each palette sheet individually succeeded and all resulting images were reviewed.

## Manual editor acceptance

| Check | Expected result | Desktop | Web |
| --- | --- | --- | --- |
| Import XML palette | One optional Data palette with 154 entries | Pending | Pending |
| Merge JSON configuration | Data panel appears alongside existing panels | Pending | Pending |
| Open examples | Native shapes, text, fields and edges stay editable | Pending | Pending |
| Edit table fields | Keys, types and field labels can be edited independently | Pending | Pending |
| Move native scopes | Children move with their domain/zone/product parent | Pending | Pending |
| Bend and reconnect edges | Crow's-foot markers and waypoints persist | Pending | Pending |
| Switch library language | EN/ES/PT/PT-BR metadata follows selection | Pending | Pending |
| Save, close and reopen | Fields, geometry, containment and connections persist | Pending | Pending |
| Reopen offline | No external icon, stencil or font download | Pending | Not applicable |
| Other-module regression | Previous palettes remain independently usable | Pending | Pending |

Local automation and visual review do not establish remote CI or interactive
acceptance. Drawings do not execute SQL, implement data services or certify
production behavior. [Coverage and references](data-coverage.md) define scope.
