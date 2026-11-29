# Scoping-review protocol for the ontological and bridge-principle literature — v0.9

**Status:** protocol draft only; not registered; screening and extraction have not been completed.
**Review type:** scoping review, not a systematic effect-estimation review.
**Reporting guidance:** PRISMA-ScR and PRISMA-S.

## 1. Rationale

The current conceptual proposal spans heterogeneous literatures: metaphysics of consciousness, cosmopsychism and panpsychism, neutral and Russellian monism, emergence and dual-aspect theories, filter/transmission proposals, and empirical theories of conscious processing. These literatures do not share a common outcome measure or intervention, so statistical pooling would be inappropriate. A scoping review is the more suitable first step to map concepts, bridge principles, predictions, and evidence gaps.

This protocol is a preparation document. It does not claim that a systematic or scoping review has been completed, and it is not registered in OSF or another repository.

## 2. Review questions

1. Which contemporary metaphysical positions treat consciousness, proto-phenomenal properties, or a neutral base as fundamental?
2. How do these positions explain the relation between the fundamental level and individual subjects or local organized systems?
3. Which bridge principles are proposed (constitution, grounding, emergence, realization, filtering, transmission, partitioning, or other relations)?
4. What empirical or conceptual predictions are claimed to distinguish these positions from close competitors?
5. What criticisms, explanatory problems, and failure conditions are identified?
6. Which empirical consciousness theories and measurement methods are relevant to evaluating any proposed bridge, and what do they not establish?

## 3. Eligibility criteria

### Include
- Peer-reviewed philosophical articles, scholarly books/chapters, and reference works directly addressing consciousness ontology, panpsychism, cosmopsychism, panprotopsychism, Russellian monism, neutral monism, dual-aspect monism, emergence, or filter/transmission hypotheses.
- Peer-reviewed empirical or methodological studies that directly bear on conscious processing, measurement, theory comparison, or a clearly stated bridge prediction.
- Seminal historical primary sources when needed to explain the genealogy of a position; historical sources must be labelled as such.
- English-language publications, with translation or non-English sources considered if they are central and a reliable translation is available.
- Publications from 1900 through the final search date, with earlier primary works included where conceptually necessary.

### Exclude
- Popular media, promotional materials, and unsupported opinion pieces.
- Sources that mention consciousness only in passing.
- Empirical papers with no direct relevance to the review questions.
- Clinical or disorders-of-consciousness studies unless they directly inform measurement or a prespecified bridge claim.
- Quantum-consciousness proposals that do not specify a clear connection to the reviewed ontology or an empirically testable mechanism.
- Duplicate records and inaccessible records whose relevance cannot be established from reliable metadata or an available abstract.

Preprints and dissertations may be included in a separate grey-literature category, clearly distinguished from peer-reviewed sources.

## 4. Information sources to search

The intended database set is:
- PhilPapers and PhilArchive for philosophical literature and preprints;
- Scopus and Web of Science for cross-disciplinary citation coverage;
- PubMed/MEDLINE for biomedical and neuroscience literature;
- Crossref for DOI and bibliographic verification;
- Google Scholar or equivalent citation search for supplementary forward/backward citation tracing.

The present environment has not completed searches in subscription databases such as Scopus or Web of Science. Their absence must be reported if access is unavailable; it must not be represented as a completed search.

Supplementary sources: publisher websites, Stanford Encyclopedia of Philosophy archives, reference lists of included papers, and citation searches from key sources.

## 5. Search strategy

Searches should be adapted to each database syntax and fully preserved, including exact query, field restrictions, date run, filters, and number of records returned.

### Core ontology string

```text
(consciousness OR phenomenal consciousness OR subjective experience)
AND
(cosmopsychism OR panpsychism OR panprotopsychism OR Russellian monism
 OR neutral monism OR dual-aspect monism OR idealism OR emergence)
```

### Bridge and individualization string

```text
(consciousness OR phenomenal OR proto-phenomenal)
AND
(grounding OR constitution OR realization OR emergence OR individuation
 OR decombination OR combination problem OR filter theory
 OR transmission theory OR brain filter)
```

### Empirical theory and measurement string

```text
(consciousness OR conscious access OR awareness)
AND
(theory comparison OR adversarial collaboration OR measurement
 OR operationalization OR neural correlate OR report OR no-report
 OR covert measure OR preregistration)
```

### Search limits and updates
- Do not apply a narrow date limit during the initial search; use the eligibility period above.
- Record language and publication-type filters exactly.
- Run backward and forward citation searches for included key sources.
- Update the search within six months before submission, consistent with search-reporting guidance.
- Do not use a single web search engine as a substitute for all bibliographic databases.

## 6. Screening process

1. Export all records with complete bibliographic metadata and abstracts where available.
2. Deduplicate using DOI, title, author, and year; retain a log of manual decisions.
3. Pilot the eligibility criteria on a small sample and revise only before full screening; record all revisions.
4. Conduct title/abstract screening independently by two reviewers.
5. Retrieve full texts for potentially eligible records and screen independently by two reviewers.
6. Resolve disagreements by discussion; use a third reviewer if consensus is not reached.
7. Record one primary exclusion reason for each full-text exclusion.
8. Preserve a PRISMA flow count for identified, deduplicated, screened, retrieved, included, and excluded records.

**Current limitation:** no second reviewer has been assigned and no duplicate screening has been performed. The current source matrix is a seed bibliography, not the result of this process. A single-pass preliminary screen must not be described as independent dual screening.

## 7. Data charting and extraction

For each included source, extract:
- stable record ID, full citation, DOI/URL, publication status, and source type;
- target question and theoretical family;
- fundamental bearer and proposed fundamental nature;
- relation between fundamental and local levels;
- account of individual subject boundaries and unity;
- proposed mechanism or bridge principle;
- explicit predictions and stated failure conditions;
- empirical evidence type, design, sample, and measurement model where applicable;
- key arguments, objections, limitations, and unresolved assumptions;
- whether the source is supportive, critical, neutral, or a methodological reference;
- reviewer notes and extraction date.

Use the accompanying CSV template. Do not infer an author's commitments beyond what the source supports.

## 8. Critical appraisal and synthesis

A single risk-of-bias instrument is not suitable for all philosophical and empirical sources. Appraisal should therefore be claim-specific:

- **Philosophical sources:** clarity of definitions, validity of inferential steps, engagement with strongest objections, and explicitness of dependence relations.
- **Conceptual/mechanistic proposals:** mechanism specification, uniqueness of predictions, compatibility with established constraints, and stated failure conditions.
- **Empirical studies:** preregistration, construct validity, control conditions, sample justification, statistical transparency, data/code availability, replication, and whether results discriminate between the tested theories.
- **Reviews:** search transparency, scope, selection criteria, and balance of supportive and critical evidence.

Synthesize narratively and with structured comparison tables. Do not calculate a pooled effect across incompatible metaphysical or experimental questions. Keep philosophical arguments, functional-model results, neural evidence, and ontology-level claims in separate evidence categories.

## 9. Reporting

Use PRISMA-ScR (20 essential and 2 optional reporting items) for the scoping review report and PRISMA-S (16 search-reporting items) for search reproducibility. Include:
- completed checklists;
- full database-specific search strings;
- search dates and filters;
- deduplication and screening logs;
- PRISMA flow diagram;
- extraction table and synthesis method;
- deviations from this protocol.

## 10. Registration and governance

- Protocol registration: **not registered**.
- Ethics review: not applicable to literature review alone; no participant data are collected.
- Conflicts/funding: must be completed by the responsible author(s).
- Reviewers: not yet assigned.
- Search completion: not started as a full database search.
- Protocol amendments: date, reason, and affected sections must be recorded.

## 11. Current status and stop rule

The existing evidence matrix contains a small verified starting set. It is not comprehensive and cannot support claims about consensus or theoretical prevalence.

The review must not be labelled "systematic", "PRISMA-compliant", or "completed" until the searches, independent screening, extraction, and reporting steps above have actually been performed. If access to two independent reviewers or core databases is unavailable, report a transparent narrative/scoping search with those limitations rather than overstating the method.

## 12. Reporting-guideline references

- Tricco, A. C., Lillie, E., Zarin, W., et al. (2018). PRISMA Extension for Scoping Reviews (PRISMA-ScR): Checklist and Explanation. *Annals of Internal Medicine, 169*(7), 467–473. https://doi.org/10.7326/M18-0850
- Rethlefsen, M. L., Kirtley, S., Waffenschmidt, S., et al. (2021). PRISMA-S: An extension to the PRISMA Statement for Reporting Literature Searches in Systematic Reviews. *Systematic Reviews, 10*, 39. https://doi.org/10.1186/s13643-020-01542-z
