# Release blocker audit — v1.4

**Checked:** 2026-11-29.
**Status:** release preparation audit; no merge, tag, license, submission, or publication action performed.

> **Historical snapshot — superseded for current repository status.** This v1.4 audit records the state at its original review point, before the later integration of PRs #1–#19. Its statements that PRs #1–#13 remain open/unmerged and that integration is incomplete are historical, not current. For present-day status, use [`release-readiness.md`](release-readiness.md). The original observations and decisions below are retained as an audit trail.
**Purpose:** separate work that can be completed in the repository from decisions that require the responsible human maintainer/author.

## 1. Executive status

The v1.3 documentation branch is technically coherent and its latest CI run passed on commit `5357e57afa846a18a784d991c33dbe7913843b18` across Python 3.10, 3.11, and 3.12. This is not a formal release. The repository's development PR chain remains unintegrated: PRs #1–#13 were checked and are all open, draft, and unmerged. PR #13 is mergeable and remains based on the v1.2 branch.

Two separate release tracks must be distinguished:

- **Reproducible software release:** potentially achievable after rights, attribution, integration, and exact release-commit validation are resolved.
- **Scientific manuscript publication:** not ready; it additionally requires human-led intellectual authorship, complete contextual source verification, an appropriate venue, and independent scholarly review.

Passing CI does not satisfy either track's legal, authorship, or scientific requirements.

## 2. Repository facts checked

| Item | Observed state | Consequence |
|---|---|---|
| Development PR chain | PRs #1–#13 are open, draft, and unmerged | The work is not integrated into the default branch; dependent PRs must be integrated in order after review |
| v1.3 latest-head CI | Run 46243826938 passed on commit 5357e57 across Python 3.10/3.11/3.12 | Useful validation for that branch commit only; release CI must run again on the final release commit |
| Python package version | 0.3.0 in pyproject.toml and model source | Research-document version 1.3.0 is not a package version |
| Package maturity classifier | Development Status :: 2 - Pre-Alpha | The package is still explicitly marked pre-alpha |
| Software license | No LICENSE file; no license expression in package metadata | Rights and reuse terms are unresolved; do not advertise the package as open-source |
| Citation metadata | No CITATION.cff file | Citation attribution cannot be completed until author identity and preferred citation are confirmed |
| Manuscript author metadata | Deliberately blank in the manuscript | No author names, affiliations, order, or corresponding author can be inferred |
| AI-use provenance | Substantive generative assistance is documented | Human author must verify, revise/re-author, disclose, and accept accountability |
| Empirical validation | No project-generated participant dataset or empirical validation | The model remains a synthetic exploratory functional proxy |
| Literature review | Targeted evidence audit and a scoping-review protocol exist; full two-reviewer scoping review has not been completed | Do not claim a completed systematic/scoping review |
| Model output schema | v0.3.0 exports C, S, and P; A is computed transiently but not exported | Documentation must retain this limitation; no empirical measurement claim follows |

## 3. Hard blockers for a reproducible software release

### 3.1 Rights and licensing — unresolved

The repository has no LICENSE file. A public GitHub repository without a license does not grant general permission to reuse, modify, or redistribute the code. The responsible rights holder must decide whether reuse is intended and select terms accordingly. MIT, Apache-2.0, GPL-3.0, and retaining all rights have different consequences; none may be selected by inference.

Required human decision:
- confirm who owns or controls copyright in code and documentation;
- confirm that the relevant contributions may be licensed;
- choose and explicitly authorize software terms;
- decide whether documentation or future data need separate terms.

### 3.2 Author and citation attribution — unresolved

The manuscript has no confirmed author metadata, and no CITATION.cff exists. The repository owner/account name is not evidence of the proper scholarly author list or contribution allocation.

Required human decision:
- confirm author identity, order, affiliations, corresponding author, and contribution statements;
- confirm who may be named as author and who retains rights;
- approve the canonical citation metadata after version and release date are fixed.

### 3.3 Integration and final build — not complete

The v1.3 work remains in draft PR #13, and PRs #1–#12 are also drafts. No release candidate may be represented as integrated while these dependent changes remain unmerged.

Required technical sequence after human review:
1. review and integrate the stacked PR chain in dependency order;
2. resolve any conflicts against the intended default branch;
3. run the full test/build/wheel-install/smoke-test matrix on the exact final commit;
4. verify generated manifests and output schemas from a clean checkout;
5. reconcile package version, changelog, README, and release metadata;
6. only then prepare a release candidate for explicit approval.

## 4. Additional blockers for scientific publication

- The manuscript is a conceptual framework and research agenda, not a validated theory.
- The current ontology remains an underdetermined hypothesis family; no distinct bridge principle or unique prediction is established.
- The functional C/S/A/P simulator does not test the universe-level ontology or phenomenal experience.
- The manuscript and Chinese abstract have been aligned with v1.3, but a human author must independently verify and re-author the retained arguments and sources.
- The current literature work is targeted and selective. The v0.9 scoping-review protocol has not been executed with full database searching, deduplication, independent two-reviewer screening, extraction, and PRISMA reporting.
- No independent external philosophical or neuroscience/methods review has been completed.
- A conditional venue screen exists, but no journal is selected. Imprint Academic and *Theory & Psychology* are not suitable for the current draft as-is under their stated AI policies; Elsevier and Springer Nature options remain conditional on human-led re-authorship, verification, and exact journal-policy compliance.
- Funding, competing interests, acknowledgements, ethics/data statements, and final author approval remain to be completed or explicitly marked not applicable by the responsible author.

## 5. What can and cannot be automated

| Work item | Can be prepared in the repository | Requires human decision/action |
|---|---|---|
| Tests, builds, manifests, link checks | Yes | Review final results on the release commit |
| Version/changelog consistency | Yes | Approve the release version |
| License selection | Comparison only | Rights holder must choose and authorize |
| CITATION.cff | Template only, if useful | Author identity and attribution must be confirmed |
| Manuscript citations | Source discovery and metadata checks | Author must read sources in context and approve claims |
| AI disclosure | Provenance record and draft wording | Author must confirm actual use, review retained content, and approve disclosure |
| Journal screening | Policy/scope comparison | Author selects venue and approves submission |
| PR integration, tag, formal release | Can be technically performed after authorization | Must not be inferred from a general request to continue when rights and release decisions remain unresolved |
| Journal submission | Package can be prepared | Author must approve, attest, and submit |

## 6. Release decision

**Current decision: not release-ready.**

No license, author list, or citation attribution is inferred. No PR is merged, no tag is created, and no manuscript is submitted by this audit. The next technically useful work is to maintain the release candidate and validation documentation while preserving the explicit rights, authorship, and approval gates.

A successful software release would establish only that the selected code and artifacts are reproducible under the stated conditions. It would not validate the functional constructs, measure phenomenal experience, or support the universe-level ontological hypothesis.
