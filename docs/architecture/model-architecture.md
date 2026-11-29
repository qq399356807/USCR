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

## Why three factors are multiplied

P = C * S * A is a deliberately transparent bottleneck assumption: a functional output is reduced if capacity, structural support, or momentary access is low. Other combinations (additive, minimum/bottleneck, interaction, or nonlinear forms) are plausible alternatives and should be compared before interpreting the product form as meaningful.

## Units and scales

All state variables are normalized to [0,1]. Time is an abstract discrete step, not seconds, days, or years. Parameter values are dimensionless design choices. They are not fitted biological constants.

## What this architecture cannot infer

It cannot infer qualia, selfhood as a metaphysical substance, the existence of a cosmic consciousness field, or consciousness after the end of an individual's biological activity. It only explores the behavior of a chosen functional proxy under specified equations.
