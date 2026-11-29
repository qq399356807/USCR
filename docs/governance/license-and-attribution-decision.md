# License, attribution, and citation decisions

**Status:** unresolved; no license or author identity is inferred.

## 1. Why a decision is required

A public GitHub repository without a license does not grant general permission to copy, modify, redistribute, or incorporate its code. A release intended for reuse needs an explicit software license. Documentation and any future datasets may require separate terms.

The repository currently has no LICENSE file. This is a publication blocker for a release advertised as open-source software.

## 2. Software-license families to consider

| License family | General effect | Typical reason to choose it |
|---|---|---|
| MIT | Permissive; allows reuse, modification, and redistribution subject to notice and disclaimer conditions. | Simple permissive reuse. |
| Apache-2.0 | Permissive with express patent-license and patent-termination provisions plus notice requirements. | Permissive reuse with explicit patent terms. |
| GPL-3.0 | Copyleft; derivative distributions must comply with GPL terms. | Require downstream distributed derivatives to remain under compatible copyleft terms. |
| No license | Default copyright restrictions remain; public visibility is not reuse permission. | Deliberately retain all rights and do not invite reuse. |

This table is a general orientation, not legal advice. The appropriate choice depends on the rights holder's intent and any third-party contributions.

## 3. Separate decisions

The responsible maintainer must confirm:
- who owns or controls the copyright in the code and documentation;
- whether the code is intended for open reuse;
- whether documentation should use the same or a separate license;
- whether future datasets, if any, need separate data-use terms;
- whether all contributors have agreed to the chosen terms.

Do not add a license automatically or assume that a repository owner's GitHub account is sufficient evidence of authorship or rights ownership.

## 4. Citation metadata

A complete CITATION.cff should be created only after the responsible author(s) and preferred citation attribution are confirmed. It should include the canonical title, version, release date, repository URL, author names/affiliations as appropriate, and the chosen license if applicable.

The current manuscript is an internal draft and must not be cited as a peer-reviewed publication.
