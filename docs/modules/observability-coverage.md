# Observability coverage and design contracts

The optional Signature preview provides **68 shape kinds** (62 cards and six
native scopes), **13 relationship kinds**, **162 palette entries** and **16
scenarios / 96 examples**. Coverage is complete for this declared set, not for
every monitoring product, signal type or operational process.

## Scenario matrix

| View | Scenario | Main contract |
| --- | --- | --- |
| Instrumentation | `trace-context` | Trace identity correlates spans; it is not authority |
| Instrumentation | `metric-histograms` | Aggregate compatible distributions before quantile estimation |
| Instrumentation | `structured-logs` | Minimized records retain safe correlation and timing |
| Instrumentation | `synthetic-probes` | Synthetic journeys have a separate population |
| Pipelines | `collector-pipeline` | Ordered processing minimizes before persistence |
| Pipelines | `tail-sampling` | Trace affinity, bounded waiting and selection bias |
| Pipelines | `resilient-export` | Bounded queues/retries retain loss and duplication risks |
| Pipelines | `tenant-isolation` | Identity controls ingest; reads are separately authorized |
| Objectives | `availability-slo` | Good/eligible ratio shares one population and window |
| Objectives | `latency-slo` | Count threshold-qualified events, not averaged percentiles |
| Objectives | `burn-rate-alerts` | AND inside window pairs, OR across pairs |
| Objectives | `telemetry-health` | Independent checks detect missing observation paths |
| Response | `alert-routing` | Grouping, suppression, notification and resolution differ |
| Response | `incident-response` | Approved mitigation precedes recovery verification |
| Response | `recovery-verification` | Isolated restore measures time and recovered checkpoint |
| Response | `retention-governance` | Minimize, authorize, retain, hold and verify expiry |

[English](../../samples/en/observability/README.md) ·
[Spanish](../../samples/es/observability/README.md) ·
[Portuguese](../../samples/pt/observability/README.md) ·
[Palette inventory](../../src/Matios.Architecture.Kit.Observability/CATALOG.md)

## Reading the diagrams

Blue cards represent applications and people; cyan represents collection/routing;
violet represents processing/control; teal represents evidence; gold represents
policy/objectives; rose represents failures or missing evidence. Native children
move with their cards and scopes. Relationships separate telemetry, propagated
context, requests/results, processing, export, queries, writes, policy,
notifications, rejection, references and recovery. Their full labels appear in
the palette inventory. Waypoints and semantic endpoints remain editable;
decorative cells are not connectable.

All scenarios are fictional. An edge describes an architectural responsibility,
not a configured protocol or operational guarantee. Authentication, payload
validation and secret protection remain required even where not expanded into
individual cards. Recovery describes an exercise, not live failover.

## Signal and pipeline contracts

Trace context carries causal identifiers across instrumentation boundaries;
it is not a credential. Logs can retain correlation IDs when the referenced
trace is unavailable. These conventions are informed by
[OpenTelemetry context propagation](https://opentelemetry.io/docs/concepts/context-propagation/).

Metric units, temporality and population must remain compatible. Combine histogram
observations before estimating a fleet quantile; per-instance percentiles cannot
simply be averaged. This format-neutral preview makes bucket compatibility and
threshold equality explicit. See
[Prometheus histograms and summaries](https://prometheus.io/docs/practices/histograms/).

Tail sampling chooses after observing trace fragments. The example requires
stable routing, bounded decision waiting and handling of late or evicted spans.
It cannot recover earlier head-sampling drops. Error-biased selected traces are
unsuitable as an unqualified availability denominator. See
[OpenTelemetry sampling](https://opentelemetry.io/docs/concepts/sampling/).

Minimization starts at instrumentation and continues before persistent queues.
Hashing predictable identifiers does not ensure anonymity. The tenant example
binds trusted workload identity to routing and independently authorizes queries.
These design choices are informed by
[OpenTelemetry sensitive-data handling](https://opentelemetry.io/docs/security/handling-sensitive-data/).

Sending queues, persistent storage and retries reduce loss under some failures.
Full storage, permanent errors and exceeded retry limits still cause loss; a lost
response can result in duplicate delivery. There is no exactly-once claim. See
[OpenTelemetry Collector resiliency](https://opentelemetry.io/docs/collector/resiliency/).

## Objective calculations

The availability example defines `SLI = good / eligible` over one rolling 30-day
window with a fictional 99.9% target. Its allowed bad fraction is
`1 - 0.999 = 0.001`: 100 bad events for 100,000 eligible events. Zero eligible
events produce an undefined ratio, not automatic success. Missing evidence
stays unknown.

The latency example defines 99% of eligible events at or below 0.3 seconds over
30 days. Its threshold includes equality and its allowed bad fraction is 1%.
Errors, timeouts and exclusions must be declared consistently in both counts.
Neither target is an SLA commitment or an observed production result.

For the 99.9% example, `burn rate = bad-event ratio / 0.001`. The diagram uses
`(1 h > 14.4 AND 5 min > 14.4) OR (6 h > 6 AND 30 min > 6)` in burn-rate units.
These are illustrative thresholds for that objective; sparse traffic, missing
series and routing/deduplication require explicit policy. The pairing is informed
by [Google SRE: alerting on SLOs](https://sre.google/workbook/alerting-on-slos/).

## Response and continuity

Grouping reduces notification noise. Silences and dependency inhibition suppress
notifications without repairing the underlying condition. An acknowledged
notification is not a resolved incident. See
[Prometheus Alertmanager](https://prometheus.io/docs/alerting/latest/alertmanager/).

The incident diagram separates impact assessment, evidence, action authority,
mitigation and verification. A timeline retains failed and successful operations.
Learning reviews assign follow-ups rather than declaring a cause from correlation
alone, informed by [Google SRE incident management](https://sre.google/sre-book/managing-incidents/)
and [postmortem culture](https://sre.google/sre-book/postmortem-culture/).

The recovery exercise declares its start, restored checkpoint and readiness
criteria before measuring elapsed time and data gap. Targets are not results.
An isolated restore supplies evidence for that scope, not every failure mode or
permission to change live traffic. Telemetry expiry needs an explicit inventory
of copies, indexes, caches and approved holds.

## Reuse and limits

The generator reuses existing Signature card, text, scope and vector machinery.
New trace, histogram, pulse, target, bell and tag glyphs are inline vectors.
Existing Core/C4, UML2, BPMN, Security, Cloud, AI, Data, DevOps and Integration
palettes remain independent. Samples live only under the language-first
Observability group and preserve `adaptiveColors="none"`.

This preview does not execute collectors, queries, alert rules, incident actions,
backups or deletion. It is not a vendor certification, full signal schema,
complete profiling taxonomy, measured reliability claim or compliance assessment.
Primary references were consulted on 2026-11-30. Product-specific configuration
is outside this graphical vocabulary.

See [validation and interactive acceptance](observability-validation.md).
