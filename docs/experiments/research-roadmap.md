# Research roadmap and stage gates

This roadmap separates software completion from scientific validation. Passing one stage does not imply passing the next.

## Stage 1 — Conceptual specification
**Status:** first draft established in v0.3.

Deliverables:
- decomposed hypotheses and claim hierarchy;
- glossary separating phenomenal experience, access, report, functional proxy, medium, and ontology;
- competing explanations at matching explanatory levels;
- explicit non-claims and falsification conditions.

Gate: no core term is used in multiple senses without being flagged.

## Stage 2 — Model structure and software verification
**Status:** v0.3 implementation under development; first CI matrix run passed on Python 3.10–3.12.

Deliverables:
- state/capacity/structure variants;
- alternative presentation aggregation rules;
- parameter sensitivity and boundary tests;
- deterministic run manifests;
- documented assumptions and limitations.

Gate: tests and CI pass on the release commit; independent review finds no material software defect; outputs reproduce from a clean checkout.

## Stage 3 — Construct operationalization
**Status:** detailed candidate indicator matrix and preregistration framework drafted in v0.4; no validated USCR measurement battery exists.

Deliverables:
- operational definitions and candidate indicators by six functional domains;
- explicit mapping from observations to constructs and C/S/A/P model layers;
- measurement-quality, reliability, validity, and invariance requirements;
- preregistration template with nulls, alternatives, effect thresholds, and failure criteria;
- worked visual-discrimination example demonstrating an intentionally incomplete C/A mapping when S cannot be independently measured;
- theory-comparison protocol separating functional, neural, phenomenological, and ontological claims.

Gate: each primary construct has a justified measure, documented measurement-error model, independent reliability/validity evidence, and a preregistered mapping. The v0.4 documents are design scaffolds, not evidence that this gate has been passed.

## Stage 2A — Mathematical identifiability audit
**Status:** v0.5 synthetic algebraic audit completed; full dynamic structural identifiability remains open.

Deliverables:
- exact product-rule scale symmetry demonstrating multiple C/S/A decompositions for the same scalar P;
- explanation of why additive and minimum aggregation also cannot identify three unrestricted factors from one scalar output;
- deterministic audit script and unit tests;
- explicit distinction between structural identifiability, practical identifiability, state observability, and predictive adequacy.

Gate: specify an independent observation operator and known-input/initial-condition assumptions before claiming C, S, or A is estimable. Synthetic self-generated trajectories do not satisfy this gate.

## Stage 2B — Measurement-scheme local-rank audit
**Status:** v0.6 analytic Jacobian design audit completed at synthetic interior points; full dynamic observability remains open.

Deliverables:
- local rank comparison for P alone, P plus one independent factor indicator, and P plus two independent factor indicators;
- explicit bottleneck-branch and tie behavior for minimum aggregation;
- deterministic audit script, tests, and CI smoke checks;
- distinction between a mathematical information condition and validated real-world measurement.

Gate: a full-rank observation map is only a necessary local condition. The empirical gate still requires independently justified indicators, reliability/validity evidence, a measurement-error model, and held-out evaluation.

## Stage 2C — Randomized parameter-sensitivity screening
**Status:** v0.7 deterministic randomized OAT trajectory screen implemented over illustrative ranges; no empirical calibration.

Deliverables:
- seeded randomized parameter-space trajectories across four synthetic scenarios;
- signed and absolute mean elementary effects plus effect dispersion;
- explicit separation of sensitivity from identifiability and uncertainty;
- CI smoke checks and documented range limitations.

Gate: parameter ranges must be justified independently before scientific interpretation. Sensitivity rankings from the synthetic model do not establish estimability or real-world influence.

## Stage 2D — Ontological comparison and bridge-principle audit
**Status:** v0.8 comparison matrix and falsifiability audit completed; H1 remains an underdetermined philosophical hypothesis family.

Deliverables:
- comparison of H1 with physicalist emergence, micropsychism, cosmopsychism, panprotopsychism/Russellian monism, neutral monism, dual-aspect monism, dualism, and filter/transmission hypotheses;
- explicit candidate bridge principles and their additional commitments;
- claim-by-claim falsifiability status and minimum specification requirements;
- updated manuscript, Chinese abstract, literature matrix, and search log.

Gate: do not claim a novel or empirically testable ontology until the fundamental bearer/property, dependence relation, individualization account, causal role, discriminating predictions, and failure criteria are stated.

## Stage 2E — Literature review protocol and reproducible screening
**Status:** v0.9 scoping-review protocol and extraction/screening templates prepared; no full database search or dual-reviewer screening has been completed.

Deliverables:
- review questions and eligibility criteria spanning metaphysical ontology, bridge principles, and relevant empirical measurement;
- planned databases, reproducible search strings, screening stages, extraction fields, and synthesis rules;
- PRISMA-ScR and PRISMA-S reporting requirements;
- explicit safeguards against claiming systematic-review completion without independent screening and complete search logs.

Gate: complete database searches, deduplication, two-reviewer screening, extraction, and PRISMA reporting before describing the review as completed or systematic. If those conditions cannot be met, report the search as a transparent limited scoping/narrative review.

## Stage 2F — Internal publication red-team review
**Status:** v1.0 internal review and journal-neutral checklist completed; external peer review and final submission preparation remain pending.

Deliverables:
- internal critical review identifying ontology, bridge, novelty, measurement, and literature-review blockers;
- journal-neutral checklist for methods, ethics, reproducibility, rights, authorship, and submission package;
- explicit recommendation to position the current manuscript as a conceptual framework/research agenda, not a validated theory.

Gate: do not submit until the conceptual issues are addressed, the literature review is honestly reported, and authorship/rights/license decisions are authorized. This internal review is not independent peer review.

## Stage 2G — AI-use provenance and venue-policy compliance
**Status:** v1.1 AI provenance record and journal-policy audit completed; manuscript remains unsuitable for Imprint Academic venues as drafted.

Deliverables:
- transparent record of substantive AI assistance across conceptual organization, drafting, literature discovery, mathematical reasoning, and code generation;
- publisher-policy audit distinguishing language-only assistance from generative content creation;
- submission checklist updated for venue-specific AI policies and human accountability.

Gate: human author must verify, revise, and take responsibility for all retained content. Do not submit to a venue whose policy prohibits the actual generative workflow. Disclosure alone does not override a prohibition.

## Stage 2H — Evidence audit and research-question convergence
**Status:** v1.2 targeted evidence audit and question register completed; this is not a completed scoping review.

Deliverables:
- source-level audit distinguishing primary experiments, reviews, methodological analyses, and reporting standards;
- explicit separation of observation, construct inference, functional proxy, phenomenal claim, and ontology;
- two independent research programmes for functional measurement and universe-level ontology;
- documented failure criteria and a targeted-search log.

Gate: no empirical result from a functional/neural study is used as evidence for a universe-level consciousness ontology without a separately justified bridge argument. Complete database searching, independent screening, and extraction before claiming a scoping review.

## Stage 2I — Ontology and bridge decomposition
**Status:** v1.3 comparative audit and claim register completed; no ontology or bridge principle selected.

Deliverables:
- comparison of physicalist emergence, panpsychism, cosmopsychism, panprotopsychism, Russellian monism, neutral monism, dual-aspect views, dualism, and filter/transmission proposals;
- explicit separation of fundamental bearer, property type, dependence relation, and subject-individuation problem;
- decomposition of the umbrella hypothesis into independently assessable ontology, bridge, functional, and construct claims;
- requirements for explanatory surplus, rival-discriminating consequences, and predeclared failure conditions.

Gate: do not claim a distinct ontology until one candidate is selected, its bridge and individuation account are defended, and at least one risky consequence differs from the closest competitors. A filter metaphor is not a transmission mechanism. Programme A results cannot validate Programme B.

## Stage 2J — Release blocker audit and publication gate
**Status:** v1.4 blocker inventory completed; no formal release is authorized or technically ready.

Deliverables:
- current status of the stacked PR chain and exact-head CI validation;
- separation of software release requirements from scientific manuscript publication requirements;
- explicit rights/license, author/citation, integration, human re-authorship, review, and venue-policy gates;
- a list of tasks that can be automated versus decisions requiring the responsible human maintainer/author.

Gate: do not infer a license, author list, PR merge, version tag, or submission approval. A successful CI run is not a scientific validation or a formal release.

## Stage 2K — Access output observability in the simulator
**Status:** v1.5 adds per-dimension access output and bumps the package/model to 0.4.0; exact-head CI is pending.

Deliverables:
- access A included in each trajectory result, CSV, and summary JSON;
- access included in sensitivity and aggregation analysis metrics;
- boundedness and output-schema regression tests;
- versioned implementation/output audit distinguishing simulated access from validated empirical measurement.

Gate: the exact candidate commit must pass CI and clean-install/output-schema tests. Exporting A improves simulator transparency but does not solve empirical construct validity or identify C/S/A from observations.

## Stage 2L — Journal venue-fit and AI-policy review
**Status:** v1.6 venue ranking completed; no journal selected and no submission authorized.

Deliverables:
- cross-publisher and journal-specific scope/policy comparison;
- provisional ranking of venues by topical fit and AI-use conditions;
- explicit human re-authorship, source verification, disclosure, and author-approval requirements;
- approximate current manuscript word counts for later venue-specific formatting.

Gate: select a journal only after the responsible human author approves the article's intellectual contribution and the exact current author instructions are checked. No editor contact or submission has occurred.

## Stage 2M — Corrective journal-policy verification
**Status:** v1.7 resolves an overbroad interpretation of the Taylor & Francis general policy by incorporating its detailed manuscript-preparation guidance.

Deliverables:
- explicit distinction between publisher-level idea-exploration permission and the prohibition on AI-generated first drafts;
- correction that Philosophical Psychology is a topical match but not available for the current AI-drafted manuscript as-is;
- revised conditional ranking and required human-authorship actions.

Gate: no submission until a human author has independently authored the final manuscript and checked the exact journal instructions.

## Stage 2N — Human-authorship handoff
**Status:** v1.8 workbook prepared; all substantive authoring, verification, and declarations remain for the responsible human author.

Deliverables:
- blank argument-ownership and source-verification matrices;
- human-led manuscript outline prompts rather than AI-written replacement prose;
- software reproduction checklist for model v0.4.0;
- AI-use disclosure and author-declaration record templates;
- explicit venue-specific stop conditions.

Gate: a human author must independently write/approve the manuscript, verify every claim, confirm authorship and rights, and approve the exact journal and final submission files.

## Stage 2O — Independent falsifiability and empirical-validation plan
**Status:** v1.9 research-design draft completed; no empirical study or ontology test has been run.

Deliverables:
- claim-by-claim testability register for H1-A–H1-D and H2-A–H2-C;
- rival explanations, discriminating-prediction requirements, and explicit stop rules;
- separation of Programme A functional-model validation from Programme B ontology/phenomenal-bridge assessment;
- prospective low-risk measurement sequence and held-out comparison against simpler and competing models;
- identifiability, reliability, validity, adverse-result, ethics, preregistration, and review requirements;
- reproducible two-reviewer scoping-review execution plan.

Gate: do not claim functional validation until independent indicators, reliability/validity evidence, ethics review where required, preregistration, and held-out empirical evaluation are complete. Do not claim ontology support unless a risky prediction distinguishes the proposal from named alternatives. Programme A cannot validate Programme B without a separately defended bridge principle. v1.9 is a design document, not empirical evidence.

## Stage 4 — Low-risk empirical pilot
**Status:** not started. The v0.5 audit shows why the current composite output cannot identify all three latent factors without independent measurements.

Design constraints:
- observational or benign task-based study;
- independent ethics review and informed consent;
- no deliberate induction of severe fear or trauma;
- preregistered outcomes, exclusions, stopping rules, and analysis;
- explicit handling of confounds and missing data.

Gate: feasibility and measurement reliability demonstrated; no claim of consciousness measurement.

## Stage 5 — Confirmatory and comparative evaluation
**Status:** not started.

Deliverables:
- adequate sample and power rationale;
- held-out prediction;
- comparison against simpler and competing models;
- calibration, residual, robustness, and uncertainty analysis;
- independent replication.

Gate: model provides reproducible predictive value beyond simpler alternatives on preregistered outcomes.

## Stage 6 — Ontological bridge assessment
**Status:** not started; cannot be completed by current simulator.

Deliverables:
- precise statement of the universe-level hypothesis;
- discriminating predictions not shared by competitors;
- defensible measurement/observation link;
- explicit failure conditions and potential counterevidence.

Gate: an empirical result would rationally change the relative standing of the ontological hypothesis versus named alternatives. If no such test can be formulated, keep the claim in philosophy rather than relabeling compatibility as evidence.

## Stage 7 — Public release
**Status:** not reached.

Required:
- version and documentation consistency;
- CI passing for exact tag/commit;
- clean-install/run instructions;
- archived outputs and manifests;
- license and contribution governance;
- citation verification;
- release notes that distinguish software quality from empirical status.

A public software release can be scientifically honest while stating that the central ontological hypothesis remains untested.
