# Editing and extending examples

Start with a copy of a sample `.mmd`. The first block contains configuration;
the diagram declaration follows it. Edit visible labels while preserving IDs
and relationship endpoints. Both themed files describe the same graph.

For example, a flow node uses Markdown text inside a quoted Mermaid label:

```text
orders["`SERVICE
**Order service**
Business rules`"]:::service
orders -->|"Commit order"| store
```

Keep a verb or protocol on each arrow. A class name after `:::` selects one of
the declared responsibility styles. The source's final `classDef` statements
carry role-specific colors; theme JSON alone does not define these flow classes.

For repository changes, edit the canonical scenario catalog and regenerate.
Each translated string stores English, Spanish and Portuguese in that order,
separated by `|`. Graph IDs remain stable across languages; code identifiers
such as `order_id`, `unitPrice` and `confirm()` intentionally stay unchanged.
Do not insert that separator inside a translated string.

The catalog distinguishes synchronous, asynchronous, control and failure edges.
Add both sides of every decision and document exceptional or deferred paths
when they are part of the scenario. Examples are focused design views rather
than exhaustive executable state machines.

Run `npm run build`, `npm run render`, `npm run validate`, `npm run package`,
`npm test` and `npm run test:browser` from the edition directory. Inspect both
themes and the longest translated labels before committing generated files.

The generator writes only within its output directory. `--output <directory>`
on the Python build script creates a separate source/navigation tree for
comparison. It does not export images. Add new catalog scenarios and expected
coverage together; tests intentionally check the delivered 23-scenario matrix.
