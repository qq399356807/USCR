# Aggregation structure comparison — v0.5

**Status:** algebraic and synthetic comparison only; no empirical adjudication.

## Question

Do the three v0.3 aggregation rules provide equivalent interpretations or solve the identifiability problem? No. They encode different assumptions about how capacity (C), integrity (S), and access (A) combine.

## Rules

For normalized inputs in [0,1]:

- Product: (P_{prod}=CSA). Every factor scales the output multiplicatively. A low value in any factor suppresses the result. The rule has an exact scale symmetry and does not allow C/S/A to be separately recovered from P alone.
- Additive mean: (P_{add}=(C+S+A)/3). Compensation is allowed: a high value in one factor can offset a low value in another. One scalar output still cannot identify three unrestricted factors.
- Minimum: (P_{min}=min(C,S,A)). This is a strict bottleneck rule. If one factor is uniquely smallest, local changes to the other two do not change P. It is nonsmooth at ties and discards information about non-minimum factors.

## Fixed-input illustration

For C=0.60, S=0.80, A=0.50:

| Rule | P |
|---|---:|
| Product | 0.2400 |
| Additive mean | 0.6333 |
| Minimum | 0.5000 |

These values are mathematical consequences of the chosen formulas, not observed magnitudes or evidence that one rule is correct.

## Sensitivity and interpretation

- Product has proportional sensitivity: for positive factors, the elasticity of P with respect to each factor is one.
- Additive mean has constant absolute derivative 1/3 for each factor, regardless of the other factors.
- Minimum has derivative one with respect to the unique minimum and zero with respect to strictly larger factors; at ties, ordinary derivatives are not unique.

Thus the aggregation choice materially changes what the output means. It must be treated as a model assumption and compared against prespecified data, not selected because it produces the preferred narrative.

## Decision rule

Until an empirical observation model exists, retain product only as a compatibility default for reproducing prior simulations. Do not call any of the three rules a consciousness metric. Future evaluation must compare predictive performance on held-out observations, report indicator-level outcomes, and test whether conclusions are robust to aggregation choice. If the factors are not independently measurable, do not fit all three merely to preserve the architecture.

## Reproducibility

```bash
python -m models.identifiability_audit --out outputs/identifiability_audit.json
python -m unittest discover -s tests -v
```

See [the identifiability audit](identifiability-audit-v0.5.md) for the exact scale-equivalence example and observation-scheme limits.
