# Executable model/output audit — v1.5

**Audited implementation:** models/presentation_model.py, model version 0.4.0.
**Change from v0.3.0:** the transient dimension-level access calculation is now included in trajectory results and exported outputs. The underlying equations, parameter defaults, environment schedules, and aggregation rules are unchanged.

## 1. Access output

The step function now returns four dimension-level dictionaries:

- presentation: $P_i$, the selected aggregate of capacity, integrity, and access;
- access: $A_i$, the current transient access value computed from threat, smoothed stress, curiosity, support, and dimension weights;
- capacity: $C_i$, the model's learned capacity reserve;
- integrity: $S_i$, the model's supporting-structure reserve.

The access value is still not stored as persistent state. It is recalculated at each time step and copied into that step's trajectory result. Because the access equation depends on environmental inputs and parameters rather than the selected P aggregation rule, access trajectories are invariant across product, additive, and minimum aggregation for identical inputs and seeds. A regression test checks this invariant. This makes the modeled access pathway inspectable without changing the state-transition equations.

## 2. Output schema changes

The time-series CSV adds six columns:

- access_perception
- access_memory
- access_emotion
- access_relation
- access_self_model
- access_abstraction

The summary JSON adds:

- final_access_mean
- final_access_min
- final_access_max

The run manifest reports model_version 0.4.0. Sensitivity and aggregation analyses now include access as a separate output metric where appropriate.

## 3. Versioning and compatibility

The package version and MODEL_VERSION are both 0.4.0. This is an additive output-schema change relative to 0.3.0. Existing output consumers that select named fields should continue to work; consumers that require an exact CSV column list or exact dictionary-key set may need updating.

The new tests verify that access values remain within [0,1], that the trajectory and simulation outputs contain access, and that sensitivity/aggregation analyses report the new metric. CI must pass on the exact candidate commit before any release claim.

## 4. Interpretation boundary

Exporting A improves inspection of the model's own synthetic calculations. It does not make A an independently validated measure in people, and it does not identify C, S, and A from empirical observations. The output remains synthetic and theory-laden.

P remains a functional proxy, not a measure of phenomenal character or qualia. The model contains no cosmic consciousness field, cosmic subject, proto-phenomenal base, neutral base, or transmission channel. No v0.4.0 output can test the universe-level ontological hypothesis.

## 5. Release note

The v0.3.0 output limitation is preserved in the historical [v1.3 output audit](model-output-audit-v1.3.md). This v1.5 audit supersedes it for the v0.4.0 implementation only. No claim is made that the v0.3.0 outputs contained access columns.
