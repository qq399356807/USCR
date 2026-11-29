# Model decision log

This log records consequential implementation choices. It is not a record of empirical discoveries.

## D-001 — Keep the ontological hypothesis outside the simulator
**Decision:** The proposal that consciousness may be grounded in a universe-level basis is retained as a philosophical hypothesis, not encoded as an arbitrary numeric input.

**Reason:** No measurement rule, unit, or discriminating prediction has been specified. A made-up scalar would create false precision.

**Revisit when:** A variable can be operationally defined and yields predictions that differ from competing accounts.

## D-002 — Separate access, capacity, and supporting structure
**Decision:** Keep momentary accessibility, learned capacity, and supporting structural integrity conceptually distinct. In the current v0.3.0 implementation, accessibility is computed transiently; the generated outputs export capacity, integrity, and aggregate presentation, but not a separate access series.

**Reason:** Similar aggregate performance can arise from different modeled pathways. The separation is a useful hypothesis, not an established fact about consciousness. See the v1.3 executable model/output audit for the exact source-to-output mapping.

**Risk:** The three layers may not be identifiable from available measurements.

## D-003 — Use six provisional functional dimensions
**Decision:** Retain perception, memory, emotion, relation, self-model, and abstraction as a working taxonomy.

**Reason:** They provide an initial decomposition for simulation and future operationalization.

**Risk:** The dimensions are neither exhaustive nor validated, and must not be used to rank individuals.

## D-004 — Keep product aggregation as the compatibility default
**Decision:** Preserve P=C×S×A as the default to maintain continuity with v0.1, while implementing additive and minimum alternatives in v0.3.

**Reason:** The product rule encodes a strong bottleneck assumption. It must be treated as a testable modeling choice rather than a natural law.

**Revisit when:** Empirical or formal criteria justify one aggregation rule over the others.

## D-005 — Use synthetic scenarios only for software and logical checks
**Decision:** Balanced, acute-threat, chronic-threat, and recovery schedules remain synthetic.

**Reason:** They expose model behavior under controlled inputs but do not represent actual populations or establish causal effects.

**Revisit when:** A preregistered, ethically approved empirical dataset is available.

## D-006 — No post-mortem inference
**Decision:** The simulator makes no inference about consciousness after biological death.

**Reason:** Its variables and scope do not represent that question.
