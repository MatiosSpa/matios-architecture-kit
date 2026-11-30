# ADR 0004 — Optional Security drawing module

Status: accepted for the local preview.

Security reviews need to distinguish identity, authorization, trust boundaries,
threats and evidence. Generic service boxes alone cannot express those distinctions.
The kit also needs to preserve the existing Core/C4, UML2 and BPMN assets.

Deliver a separate MATIOS Signature palette with 55 shape kinds and ten connector
kinds in two themes. Use native containers, terminals, vector glyphs and translated
labels. The resulting 130 palette entries have stable `security-<kind>-<theme>` IDs.
Deliver 16 fictional scenarios in EN/ES/PT and light/dark: 96 native examples,
matching XML, official vector SVG and high-density PNG previews.

This is a custom, vendor-neutral drawing vocabulary. References inform example
semantics; they do not make the palette an official NIST, OWASP or protocol notation.
Use independent configuration and packaging. Reuse development helpers for fonts,
translations, compression and Draw.io export; no other palette is required at runtime.

The module is unrelated to the Matios.Security NuGet package. It supplies no
security runtime, threat scanner, compliance certification, risk calculator or
executable OAuth/WebAuthn implementation. Editor acceptance remains a separate gate.
The original 1.0.0 installer is unchanged.
