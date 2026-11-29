# Model architecture

## Separation of layers

The project distinguishes four layers that must not be collapsed:

1. **Ontological proposal:** a possible universe-level consciousness basis. It is a philosophical hypothesis and currently has no operational variable in the simulator.
2. **Medium / organism:** the physical system whose organization constrains functional activity. v0.1 represents this only through a coarse structural-integrity reserve.
3. **Functional state:** momentary accessibility affected by current threat, accumulated stress, curiosity, and social support.
4. **Observed proxy:** a bounded functional-presentation score. It is not identical to subjective experience.

## Computational flow

Environment inputs are converted to a smoothed stress state. Stress and current inputs affect momentary accessibility. Accessibility combines with learned capacity and structural integrity to produce the presentation proxy. The resulting presentation participates in a simple capacity-learning rule; structural integrity follows a slower damage/recovery rule.

The feedback from presentation into learning is an explicit modeling choice. The model does not yet represent rich autobiographical memory, social network dynamics, development, sleep, physiology, or the full neural substrate.

## Alternative aggregation rules

The compatibility default is P = C * S * A, a deliberately strong bottleneck assumption. v0.3 also implements an additive mean and a minimum/bottleneck rule. These alternatives encode different assumptions about compensation and weakest-link constraints. Because presentation feeds back into the learning rule, changing aggregation can alter later capacity trajectories as well as the immediate proxy. The comparison script reports these differences under identical synthetic scenarios; it cannot establish which rule is empirically correct. The product rule remains a software default, not a natural law.

## Units and scales

All state variables are normalized to [0,1]. Time is an abstract discrete step, not seconds, days, or years. Parameter values are dimensionless design choices. They are not fitted biological constants.

## What this architecture cannot infer

It cannot infer qualia, selfhood as a metaphysical substance, the existence of a cosmic consciousness field, or consciousness after the end of an individual's biological activity. It only explores the behavior of a chosen functional proxy under specified equations.


## Executable implementation and output boundary

The current v0.4.0 source computes dimension-specific access values and exports access, capacity, integrity, and aggregate presentation in trajectory results and CSV/JSON outputs. The additive output-schema change is documented in the [v1.5 executable model/output audit](../analysis/model-output-audit-v1.5.md); the earlier [v1.3 audit](../analysis/model-output-audit-v1.3.md) remains the historical description of v0.3.0. Exporting a modeled variable does not make it an independently validated real-world measure.
