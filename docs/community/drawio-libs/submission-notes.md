# Review and submission notes

This packet is ready for local content review, not for immediate submission. No external write has been performed.

## Proposed upstream change

`upstream-readme.patch` adds one external-library entry to `jgraph/drawio-libs` under Vector Libraries. It does not copy MATIOS libraries into JGraph's repository. The patch uses zero context; apply it to the reviewed snapshot with `git apply --unidiff-zero upstream-readme.patch`. The source README was read on 2026-11-30; its SHA-256 is `9f5284ed1f4070a664c99c67785a5a03120490cd676cb1e101282997d425b86b`. Rebase the small insertion onto the target branch selected by the maintainers before submission; this snapshot does not establish the current default branch.

The eleven target XMLs contain 1,583 entries in total. The source MATIOS revision is `88de85f92ff9b1faeda0276e428c7f6f007d6ea2`. `manifest.json` records the exact source paths and hashes. Existing MIT notices remain in the MATIOS repository; this proposal does not change licensing or assert affiliation.

## Before sending

1. Review and approve the wording, six images and proposed scope with the owner. The entry includes nine preview modules explicitly labeled as such.
2. Obtain explicit authorization for publishing the MATIOS revision. Publish the approved libraries, documentation and image assets before relying on the proposed public URLs. This packet intentionally uses `main` URLs, which follow future project updates.
3. Retrieve every public XML and image URL and verify it resolves to the intended content. If stable pinned links are preferred, replace `main` consistently with the approved public tag or commit and regenerate the catalog patch.
4. Have the owner open the Core/C4 and all-eleven `clibs` links in a clean diagrams.net session, confirm the eleven libraries, insert representative shapes and check language behavior. The already-confirmed Extras JSON workflow is different and does not establish this URL-loading check.
5. Inspect the current upstream contribution instructions and target branch, then apply the single-entry patch. Use `pr-title.txt` and `pull-request.md`; keep the preview images in the PR description rather than adding large images to the catalog README.
6. Obtain explicit authorization before creating a fork, pushing a branch, opening a PR or posting any message. No submission action is executed by this packet.

## Evidence boundaries

The baseline kit has 107 passing automated tests and a passing base validator. The documented review records specific web/Desktop operations and the owner confirmed eleven configured panels. Broader module acceptance remains separate. No claim is made that every symbol has completed manual acceptance or that the proposed public launch URLs have been exercised.

The six previews preserve the original PNG and SVG files without resizing or relabeling. Their diagram sources are linked in the README and visual review. The local HTML has no remote dependencies and performs no submission or installation automatically.
