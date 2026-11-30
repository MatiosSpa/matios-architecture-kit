# ADR 0008: Optional native DevOps vocabulary

Status: Accepted for local preview.

## Context

Reviewed source changes, builds and deployment decisions need distinct visual
contracts. Existing MATIOS modules supply consistent native geometry but do not
cover the complete source-to-recovery lifecycle.

## Decision

Deliver an independent 148-entry DevOps palette and 16 scenarios in EN/ES/PT,
light/dark. Keep examples in the canonical language/group/scenario/theme layout.
Reuse Signature geometry, extend it with native branch and feature-flag glyphs,
and preserve page-level fixed colors. Distinguish artifacts, evidence, execution
authority, traffic and recovery through connector kinds and explicit labels.

Use provider-neutral fictional examples informed by primary references. Keep
executable CI/CD configuration, account access and deployments outside this module.
Maintain original palettes and installer bytes. Package the preview independently.

## Consequences

The vocabulary works without runtime plugins or external stencils. Graph and
semantic checks can detect regressions, while actual Desktop/web editing needs
separate acceptance. Labels describe responsibilities, not implemented controls.
