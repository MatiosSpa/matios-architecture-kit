# Cross-module editor review — 2026-11-30

This review covers the catalog at commit
`9ebe4940f627134290f65e6a624e032e1a8222bf`. It records specific observed
operations, not complete acceptance of every module or approval for release.
The module validation guides retain their broader acceptance checklists.

## Web catalog and palettes

The web editor reported version 32.7.10. All 930 source diagram pages were
copied into temporary multipage review documents and selected in the editor:
66 base pages and 96 pages for each of UML2, BPMN, Security, Cloud, AI, Data,
DevOps, Integration and Observability. Coverage includes EN/ES/PT and both
themes. This was a page-loading traversal, not 930 separate File Open actions
or an exhaustive visual inspection of every label and route.

All eleven XML libraries were imported together. Their entry counts were:

| Library | Entries |
| --- | ---: |
| Core | 111 |
| C4 | 74 |
| UML2 | 136 |
| BPMN | 222 |
| Security | 130 |
| Cloud | 126 |
| AI | 142 |
| Data | 154 |
| DevOps | 148 |
| Integration | 178 |
| Observability | 162 |

One representative native entry from each library was inserted into a review
page. Its labels followed diagram language EN, ES, PT and PT-BR. This confirms
those representative entries; it does not establish interactive editing of
every symbol in the libraries.

## Editing and exchange between editors

A ten-page Spanish/dark document contained these source scenarios:

| Group | Scenario |
| --- | --- |
| Base | C4 C1 system context |
| UML2 | Class |
| BPMN | Approval lanes |
| Security | Zero Trust |
| Cloud | Backup and restore |
| AI | Chat inference |
| Data | Batch ETL |
| DevOps | Artifact attestation |
| Integration | Transactional outbox |
| Observability | Collector pipeline |

The web-saved document was opened in Desktop 28.0.4, all ten pages were
selected, and a new copy was saved. That copy was imported back into the web
editor and all ten pages were selected again. Comparing the saved graph roots
confirmed equivalent cell attributes, text, geometry, parents, edge endpoints
and waypoints across the web and Desktop copies. XML formatting, attribute
order and equivalent numeric representations were normalized for comparison.
All ten pages retained `adaptiveColors="none"`.

Verified edits in these copies:

- UML class title changed from `Pedido` to `Pedido QA`, independently of its
  compartments. Dependency `persists` retained its dashed/open-arrow style,
  gained waypoint `(430, 480)`, and changed source from `repository` to `sqlrepo`
  while retaining target `order`.
- The base C4 group, BPMN pool `company` and Security scope `control-plane`
  moved ten units horizontally. Child parent references and relative geometry
  were preserved.
- Other attempted scope movements produced no saved geometry change and are
  not counted as successful movement checks.

## Themes and installation limits

Representative dark pages retained their palette with the web interface set
to Light. Light pages retained their palette with the interface set to Dark.
New blank pages can still adapt imported library colors until Adaptive Colors
is set to None. See the [installation guide](installation.md#sample-themes).
The web appearance was returned to Automatic after the review.

Root JSON installation and removal after restart were confirmed by the owner
on 2026-11-30. The owner removed the JSON from Extras, restarted the editor and
observed both MATIOS Core and MATIOS C4 disappear. After restoring the JSON in
Extras and restarting again, both palettes appeared. This passes the base
two-palette installation/removal check in the owner's tested environment.
The exact editor version was not specified in that confirmation.

This result supersedes the earlier inconclusive installation attempt, during
which two installed Desktop versions affected launch routing. No JSON or kit
defect was established. The root JSON intentionally installs only Core and C4;
optional modules have separate configurations and XML libraries.

The owner also confirmed successful loading of the combined
`MATIOS_All_Modules_Configuration.json` on 2026-11-30. Initially only Core and
C4 appeared because Preferences retained the earlier `libraries` selection.
After adding the nine optional module IDs to that string and restarting,
the owner's screenshot showed all eleven MATIOS panels together: Core, C4,
UML2, BPMN, Security, Cloud, AI, Data, DevOps, Integration and Observability.
Combined panel loading is therefore owner-confirmed. The exact editor version
was not specified. The [installation guide](installation.md#existing-profiles-only-core-and-c4-appear)
documents the saved-selection step without resetting unrelated preferences.

Remaining checks include standalone optional configurations and unrelated-setting merging, the full
Desktop example matrix, all connector presets, specialized nested editing,
offline reopening, and independent optional-module regression. The owner took
over manual testing. These panel-loading confirmations do not imply that
these other checks or the separate web installation matrix have passed.

No source diagrams, previews, palette definitions or original installers were
changed by these editor checks. Temporary edited copies and operational
evidence are kept outside the repository. Publication and remote CI remain
separate gates.

## Local regression results

The base structural validator passed, and the full repository suite passed
104 tests. Three new packaging regressions verify repeatable committed archives,
exclusion of uncommitted content, preservation of existing destinations and
failure without output for an invalid revision. All 144 local Markdown links
in the changed guides resolve. Baseline hashes confirm that existing graphical
assets and distribution archives are unchanged.
