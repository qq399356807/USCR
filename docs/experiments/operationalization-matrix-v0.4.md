# Operationalization matrix — v0.4

**Status:** research-design proposal; not a validated instrument and not an approved human-subjects protocol.

## 1. Measurement boundary

The present simulator's six dimensions are conceptual functional domains. They are not six established components of consciousness, and their numeric values are not directly observable. A proxy is evidence about a narrowly defined task or construct, not a measurement of phenomenal experience.

The project must keep four levels separate:

1. **Observed indicator:** a recorded response, task outcome, physiological signal, or coded behavior.
2. **Construct estimate:** a statistical estimate supported by multiple indicators and a measurement model.
3. **Functional model state:** a model variable such as capacity, access, or supporting structure.
4. **Phenomenal claim:** a claim about subjective experience, which is not established by the preceding levels alone.

No single indicator, task, self-report, physiological signal, or composite score is to be called a consciousness measurement.

## 2. Candidate indicators by functional domain

| Model domain | Candidate observable indicators | What the indicators can support | Important confounds / limits |
|---|---|---|---|
| Perception | Signal-detection sensitivity (d′), discrimination accuracy, psychometric threshold, response time | Task-specific sensory discrimination and access under stated conditions | Attention, sensory acuity, motor speed, criterion, fatigue, task design |
| Memory | Delayed recall and recognition, retention across specified intervals, source-monitoring accuracy | Task-specific encoding, retention, and retrieval | Language, education, rehearsal, strategy, interference, motivation |
| Emotion | Validated self-report scales for a defined affective construct; task-evoked skin conductance, pupil response, heart-rate measures | Reported affect and autonomic correlates under a specified protocol | Self-report bias; autonomic signals are nonspecific and do not identify an emotion by themselves |
| Relation | Turn-taking, response contingency, behavioral coding of reciprocal interaction, validated social-cognition task outcomes | Observable interaction patterns and selected social-cognitive performance | Culture, language, norms, partner behavior, context, coder reliability |
| Self-model | Metacognitive calibration, confidence–accuracy correspondence, self/other source attribution, body-ownership task outcomes where relevant | Selected self-monitoring and self-attribution functions | Task-specificity; metacognition is not identical to a unified self or phenomenal selfhood |
| Abstraction | Relational reasoning, transfer to novel examples, rule generalization, compositional task performance | Selected forms of abstract reasoning and generalization | Education, language, prior knowledge, strategy, general intelligence |

The indicators are candidates for future protocol design, not a recommendation to combine them indiscriminately. Choose measures only after stating the exact construct and target population.

## 3. Mapping to the three model layers

| Model layer | Intended meaning | Candidate empirical strategy | Prohibited shortcut |
|---|---|---|---|
| Capacity C(i,t) | Relatively persistent task-relevant capability or learned competence | Repeated measurements across sessions; latent-variable or hierarchical models when justified | Equating one good task score with a stable capacity |
| Structure S(i,t) | Relatively persistent organization supporting a capability | Independently specified structural indicators appropriate to the system under study; for human studies, only validated and ethically collected measures | Treating C×S as independently measured when S is inferred from the same outcome |
| Access A(i,t) | Momentary availability of a capability under current conditions | Within-person task manipulation, performance sensitivity, response latency, report availability, and carefully chosen covert indicators | Calling arousal, attention, or reportability consciousness itself |
| Presentation P(i,t) | Model-derived functional proxy from C, S, A | Report the vector and each component; compare alternative aggregation rules | Labeling P a consciousness score, phenomenal intensity, or clinical measure |

The three layers are a proposed decomposition. Their discriminant validity and temporal stability remain untested. If indicators cannot distinguish C from S or A, the model must be simplified rather than preserving all three by definition.

## 4. Measurement model requirements

Before fitting any latent construct:

- Define each construct in terms independent of the model equation.
- Select at least two conceptually distinct indicators where feasible; justify exceptions.
- Test reliability, convergent validity, discriminant validity, measurement invariance, and missingness.
- Estimate within-person and between-person variation separately.
- Predefine transformations, exclusions, outlier handling, and scoring.
- Test whether language, education, motor ability, sensory impairment, age, culture, medication, and task familiarity explain apparent effects.
- Use held-out participants, sessions, or datasets for predictive evaluation.
- Report indicator-level results alongside any latent score.
- Publish null, adverse, and contradictory results.

A latent variable is not automatically a real causal entity. Model fit alone does not establish the ontology of a construct.

## 5. Multi-method triangulation

Where the research question warrants it, combine task performance, first-person report, and physiological indicators. These methods have different error structures and answer different questions. Agreement can increase confidence in a narrow inference; disagreement must be reported rather than averaged away. Physiological signals such as pupil size, skin conductance, respiratory changes, and heart measures may provide covert evidence but are not specific readouts of subjective experience.

## 6. First empirical sequence

1. Conduct a non-human-data methods review and identify suitable public, ethically documented datasets.
2. Reanalyse existing data only if the variables map to a prespecified narrow construct.
3. Run measurement reliability and discriminant-validity studies before fitting the full three-layer model.
4. Compare the three-layer model against simpler alternatives on held-out observations.
5. Only after independent review and ethics approval consider low-risk prospective human studies. Do not induce severe fear, trauma, sleep deprivation, or other harmful states to excite the model.
6. Keep the universe-level H1 claim outside this functional measurement pipeline until it has a distinct observable prediction that separates it from alternatives.

## 7. Stop conditions

Do not proceed to a composite functional model if:
- indicators do not show acceptable reliability for the intended use;
- C, S, and A cannot be distinguished empirically;
- the result depends on a single indicator or aggregation rule;
- measurement invariance fails across the comparison groups without an adequate model;
- simpler models predict held-out data equally well;
- the only apparent support is a physiological correlate or self-report relabeled as consciousness.

In such cases, revise the construct definitions or report that the proposed decomposition is not supported.
