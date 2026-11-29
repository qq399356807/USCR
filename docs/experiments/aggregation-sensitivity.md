# Presentation aggregation sensitivity (v0.3)

The simulator previously used only the product rule:

\[
P_i = C_i S_i A_i
\]

This rule encodes a strong bottleneck assumption: low capacity, structural support, or momentary access sharply reduces the resulting proxy. It is not a natural law and is not empirically established.

v0.3 implements three alternatives; v0.4 exports the per-dimension access value alongside presentation, capacity, and integrity:

| Rule | Definition | Interpretation |
|---|---|---|
| product | \(P_i=C_iS_iA_i\) | All three factors jointly constrain output. |
| additive | \(P_i=(C_i+S_i+A_i)/3\) | Compensatory average; a high factor can offset a low one. |
| minimum | \(P_i=\min(C_i,S_i,A_i)\) | Strict weakest-link bottleneck. |

Run the comparison:

~~~bash
python -m models.aggregation_analysis --out outputs/aggregation_comparison.csv --steps 120 --seed 20261129
~~~

For any identical normalized inputs C, S, A in [0,1], the three rules obey the pointwise ordering `product ≤ minimum ≤ additive mean`: the product cannot exceed the smallest factor, and the smallest factor cannot exceed the arithmetic mean. This ordering is a mathematical property of the definitions, not an empirical finding. The script uses the same deterministic initial seed and scenario schedules for each rule. Because presentation feeds back into the capacity-learning equation, rule differences can affect later states as well as the immediate proxy. This is an intentional consequence of the model structure and should be inspected rather than hidden.

## Interpretation protocol

- Always record the aggregation rule in the run manifest.
- Report all three alternatives; do not select the rule that best preserves the preferred hypothesis.
- A change in output across rules is evidence of structural sensitivity, not evidence that one rule is true.
- Report access A separately from the aggregate P; exporting A from the simulator does not validate it as an empirical measure.
- No empirical model selection is possible without preregistered observed measures and held-out data.
- Do not interpret the three output values as different amounts of subjective experience.

The original product rule remains the default for backward compatibility. It can be selected explicitly with `--aggregation product`.
