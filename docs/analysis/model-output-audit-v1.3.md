# Executable model/output audit — v1.3

**Audited implementation:** models/presentation_model.py, model version 0.3.0.
**Scope:** source-to-documentation consistency check; no executable behavior changed.
**Result:** the equations are broadly consistent with the conceptual model, but the access state is computed transiently and is not exported as a per-dimension output.

## 1. Update order in the implementation

For each time step, the implementation:

1. clamps the environment inputs to [0,1];
2. updates the smoothed stress state;
3. computes a dimension-specific access value;
4. aggregates capacity, integrity, and access into the current presentation proxy;
5. updates capacity using the current presentation value;
6. updates structural integrity using the current stress value;
7. exports presentation, capacity, integrity, threat, stress, and time.

The access value used at step 3 is not stored in State and is not included in the returned trajectory dictionary.

## 2. Executable equations and default parameters

Let dimension index $i\in\{0,1,2,3,4,5\}$ follow the code order: perception, memory, emotion, relation, self_model, abstraction.

Stress is updated first:

\[
F_{t+1}=\operatorname{clip}(\rho F_t+(1-\rho)E_t,0,1).
\]

Dimension-specific weights are:

\[
k_i=k_0(0.82+0.09i),\quad q_i=0.85+0.04i,
\]

and $r_i=1.0$ for emotion, relation, and self_model, otherwise $r_i=0.65$.

Access is then computed as:

\[
A_{i,t}=\sigma\left(1.45-k_i(0.8E_t+0.55F_{t+1})+g_Qq_iQ_t+g_Rr_iR_t\right).
\]

Presentation is aggregated using one of three explicit rules:

- product: $P_{i,t}=C_{i,t}S_{i,t}A_{i,t}$;
- additive: $P_{i,t}=(C_{i,t}+S_{i,t}+A_{i,t})/3$;
- minimum: $P_{i,t}=\min(C_{i,t},S_{i,t},A_{i,t})$.

Capacity is updated using the just-computed $P_{i,t}$:

\[
C_{i,t+1}=\operatorname{clip}\left(C_{i,t}+\eta(0.25+Q_t+0.5R_t)(1-C_{i,t})(0.25+P_{i,t}),0,1\right).
\]

The code applies an additional dimension-specific vulnerability multiplier $v_i=0.75+0.08i$ to structural damage:

\[
S_{i,t+1}=\operatorname{clip}\left(S_{i,t}-\delta v_iF_{t+1}^2+\gamma(1-F_{t+1})(1-S_{i,t}),0,1\right).
\]

Default parameters in the source are:

| Parameter | Default | Meaning in code |
|---|---:|---|
| $\eta$ | 0.025 | capacity learning rate |
| $\gamma$ | 0.012 | structural recovery rate |
| $\delta$ | 0.0025 | structural damage rate before dimension multiplier |
| $\rho$ | 0.72 | stress-memory coefficient |
| $k_0$ | 1.65 | threat-sensitivity base |
| $g_Q$ | 0.65 | curiosity gain |
| $g_R$ | 0.35 | social-support gain |

These values and dimension multipliers are design choices, not empirically fitted constants.

## 3. What the outputs actually contain

The time-series CSV exports:

- scenario, replicate, time, threat, and stress;
- dimension-level presentation values $P_i$;
- dimension-level capacity values $C_i$;
- dimension-level integrity values $S_i$;
- the mean of the six presentation values.

It does **not** export the dimension-level access values $A_i$. Access is computed inside the step function and used in aggregation, but is not returned in the trajectory record or written to CSV.

This matters for interpretation:

- C and S are available as simulated internal states in the generated files. They are not independently validated real-world measurements.
- A is an internal transient calculation, not a separately inspectable output series.
- P is a composite functional proxy, not a measure of phenomenal experience.
- For product aggregation, A could be algebraically recovered from simulated P, C, and S when C and S are nonzero. Such recovery uses the model's known synthetic states and is not evidence that A can be independently measured in people.
- For minimum aggregation, P may not identify A when another factor is the minimum. The aggregation-specific identifiability caveat remains important.

The phrase "all three factors are reported separately" in the original v0.1 model note overstates the current v0.3.0 export schema. That historical note is retained for version traceability, but it must not be read as a claim about the present CSV output. The precise statement is: C and S are exported; A is calculated transiently; P is exported as the aggregate.

## 4. Synthetic environment schedules

The implementation currently defines four fixed schedules:

- balanced: threat 0.12;
- acute_threat: threat 0.95 for steps 20–29, otherwise 0.12;
- chronic_threat: threat 0.72 for steps 10–79, otherwise 0.12;
- recovery_after_chronic: threat 0.72 for steps 10–54, otherwise 0.08.

Curiosity is set to 0.12 when threat is at least 0.6 and 0.35 otherwise. Social support is 0.25 in the chronic_threat scenario and 0.45 in the other scenarios. These are synthetic schedules, not sampled or calibrated population exposures.

## 5. Release implications

No code change is made in this audit, so the package version and output schema remain 0.3.0.

If a future release adds exported access trajectories, it should:
1. update the output schema and manifest documentation;
2. add deterministic tests for access values and CSV columns;
3. document backward compatibility and increment the software version according to the project's versioning policy;
4. distinguish exported model state from any empirically validated indicator.

Until such a change is made, downstream users must not assume that A is present in the generated CSV or JSON outputs.

## 6. Interpretation boundary

The implementation contains no cosmic consciousness field, cosmic subject, proto-phenomenal property, neutral base, or transmission source/channel. The model can only demonstrate consequences of its chosen functional equations under synthetic inputs. It does not measure qualia, test the ontological hypothesis, or provide clinical or individual assessment.
