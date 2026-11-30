# Installation and use

## Browse without installing development tools

Open [gallery.html](../gallery.html) in a browser. The gallery uses local SVG files
and works offline. Filter by group, language and theme; each card links to the
editable Mermaid source, vector SVG and PNG at 3× scale.

Every example has this edition-relative layout:

```text
samples/{en,es,pt}/{group}/{scenario}/{light,dark}/
  architecture.mmd
  architecture.svg
  architecture.png
```

Copy an `.mmd` file before editing it. Open it as text or paste its entire
contents into a compatible Mermaid renderer. Keep the leading frontmatter block
to retain the MATIOS theme. There is no Draw.io Configuration JSON to import and
no sidebar palette installation. See the [compatibility matrix](compatibility.md)
before assuming another host matches the packaged exports.

## Rebuild this edition

Prerequisites: Node.js 22.13 or newer and Python 3.12 or newer. From this edition's
directory, run:

```text
npm ci
npm run build
npm run render
npm run validate
npm run package
npm test
npm run test:browser
```

The first dependency installation downloads the pinned toolchain and Chromium.
Subsequent image generation uses the installed local renderer. The lockfile pins
Mermaid 12.4.0, Mermaid CLI 12.2.0 and Puppeteer 25.19.0, including transitive
dependencies. Python validation and packaging use the standard library.

`build` regenerates sources, manifests, themes and navigation from the canonical
catalog. `render` stages and checks all images before replacing the selected
previews. `package` refreshes the standalone preview ZIP and SHA-256 sidecar.
Preserve personal diagram copies outside the generated sample tree.

For a focused export, run:

```text
node scripts/render.mjs --match "core/service-landscape/es"
```

A focused export updates only those images. Run the full export before packaging
to refresh the complete provenance report. Failed exports remain in the ignored
staging directory for inspection and do not replace the selected existing images.

The [theme JSON files](../themes/matios-signature-dark.json) can also configure
the official CLI directly. Example from the edition directory:

```text
npx --no-install mmdc -i samples/es/core/service-landscape/dark/architecture.mmd -o my-diagram.svg
```

That command renders the themed native graph. The kit's `render` command also
adds the Signature title, frame and design-contract panel shown in the gallery.
