# Numerical model: individual consciousness presentation (v0.1)

**Status:** exploratory computational model, not an empirical theory of consciousness.

## Purpose and boundary

This model formalizes how an individual's momentary functional presentation may vary with current conditions, learned capacity, and slower structural integrity. It does not simulate phenomenal consciousness, prove a cosmic consciousness substrate, or decide whether a brain is necessary for consciousness.

The proposed cosmic basis is an ontological hypothesis and is intentionally not a numeric input: there is no operational measurement, unit, or independently testable parameter for it at present. Adding an arbitrary scalar would create false precision.

## State-space variables

For individual j, dimension i, and discrete time t:

- C(i,t) in [0,1]: learned/available capacity.
- S(i,t) in [0,1]: structural integrity of the supporting medium.
- F(t) in [0,1]: smoothed accumulated stress-load proxy.
- E(t) in [0,1]: current threat-exposure input; it is not a direct measure of subjective fear.
- Q(t) in [0,1]: curiosity/exploration drive.
- R(t) in [0,1]: social support.
- A(i,t) in [0,1]: momentary accessibility.
- P(i,t) in [0,1]: observable functional presentation.

Six provisional dimensions: perception, memory, emotion, relation, self-model, and abstraction. This is a working taxonomy, not a validated psychometric scale.

### Stress accumulation

F(t+1) = clip(rho*F(t) + (1-rho)*E(t), 0, 1)

### Momentary accessibility

A(i,t) = sigmoid(b(i) - k(i)*(0.8*E(t)+0.55*F(t)) + gQ*Q(t) + gR*R(t))

where sigmoid(x)=1/(1+exp(-x)). Dimension-specific coefficients allow different response profiles without ranking people on a single consciousness scale.

### Current presentation

P(i,t) = C(i,t) * S(i,t) * A(i,t)

This separates capacity, structural support, and current access. A person may have available capacity and intact support while current access is temporarily reduced.

### Capacity learning

C(i,t+1) = clip(C(i,t) + eta*(0.25+Q(t)+0.5*R(t))*(1-C(i,t))*(0.25+P(i,t)), 0, 1)

### Structural change

S(i,t+1) = clip(S(i,t) - delta(i)*F(t)^2 + gamma*(1-F(t))*(1-S(i,t)), 0, 1)

Damage and recovery are simple phenomenological assumptions. Coefficients are not estimated from biological or clinical data. The model must not be used to infer that fear necessarily causes brain damage.

## State, capacity, structure

| Layer | Variables | Interpretation |
|---|---|---|
| Momentary state | A, P, F | What is accessible and expressed now |
| Available capacity | C | Learned functional reserve in this toy model |
| Supporting structure | S | Slower-changing reserve/constraint |

A low presentation score alone cannot identify which layer changed. All three are reported separately.

## Synthetic experiments

Four exposure schedules are included:

1. balanced: low steady threat;
2. acute_threat: a short high-threat pulse;
3. chronic_threat: prolonged elevated threat;
4. recovery_after_chronic: prolonged threat followed by a lower-threat period.

Schedules are illustrative inputs, not claims about real populations. Replicates vary initial conditions slightly. Outputs include dimension-level time series and endpoint summaries.

## Run

Python 3.10+; standard library only.

~~~bash
python -m models.presentation_model --outdir outputs --replicates 100 --steps 120 --seed 20261129
python -m unittest discover -s tests -v
~~~

Outputs:
- outputs/presentation_model_timeseries.csv
- outputs/presentation_model_summary.json

## Conditional predictions and falsification

The equations imply:

- A short threat pulse should reduce current presentation more quickly than it changes structural integrity.
- Sustained threat should produce a larger modeled structural decline than a brief pulse, given the assumed damage term.
- After threat reduction, stress/accessibility should recover faster than structural reserve damaged during exposure.
- Dimensions with different sensitivity coefficients should show different response profiles.

These are model implications, not established facts about people. Empirical tests require preregistered operational measures, validated instruments, ethical review, adequate sampling, and comparison with simpler alternatives.

The model should be revised if reliable data fail to show separable short-term accessibility and longer-term capacity/structure effects, if dimension-specific assumptions fail out of sample, or if a simpler model predicts observations as well or better. The cosmic-substrate hypothesis is not tested by these simulations.

## Limitations

- No measure of subjective experience or first-person qualia.
- No neurobiology, embodiment, development, sleep, medication, injury, or individual history.
- No fitted parameters, confidence intervals, or empirical calibration.
- The six dimensions and exposure schedules are provisional.
- A bounded score is a modeling convenience, not a natural unit of consciousness.
- Not a diagnostic, clinical, evolutionary, or individual-ranking tool.
- Media termination is outside v0.1; no claims are made about death or post-mortem consciousness.

## Development gates

1. Define observable measures for each dimension without treating proxies as consciousness itself.
2. Compare against state-only and structure-only alternatives.
3. Run parameter sensitivity analysis before adding biological interpretation.
4. Keep the cosmic-basis hypothesis in a separate, non-operational theory layer until it yields discriminating predictions.
5. Preserve negative results and model failures in versioned reports.

## Reproducibility manifest

Each simulator run also writes `outputs/run_manifest.json`, recording the model version, seed, step count, replicate count, parameter defaults, scenario names, dimensions, and an explicit note that outputs are synthetic. Preserve this manifest alongside CSV/JSON outputs when archiving a run.
