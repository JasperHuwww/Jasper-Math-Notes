# Proof audits

This directory holds the independent reviews of the local BES and Ramsey work. New Codex reviews go in [codex/](codex/). Each review states the claim, assumptions, checks, and unresolved dependencies. The original research notes remain in [p1157](../) and [Ramsey](../ramsey/).

## Current audit

The [round 4 register and decisions](codex/round4-register.md) covers the active BES and Ramsey branches. See the [literature and tools inventory](codex/round4-resources.md) and [brief for the separate external search](../literature/round4/README.md). Local verdicts are scoped to the steps reviewed.

| Question | Finding | Source |
|---|---|---|
| Can a typical limiting column have an atom at either endpoint under the quadratic count and vanishing occupied-centre sign? | Endpoint exclusion verified with the subsequence and fixed deletion tolerance in §8. The argument supplies the flatness and absolute-mean inputs of Ramsey item 684. | [Independent proof](codex/occupied-diagonal-8.md) · [Counting details](codex/occupied-diagonal-counts.md) · [Original statement](../occupied-diagonal.md#8-no-saturated-mass-in-a-typical-product-limit) |

This resolves the endpoint question left in [round 3, §3](round3/audit-682-684.md). The full proof of item 684 has other inputs. The archived reports below retain their original verdicts and dates.

## Claude archive

| Round | Reviews and supporting material |
|---|---|
| 1 | [Adversarial audit](adversarial-audit/audit-12-286-296.md) · [Counterexamples](adversarial-audit/counterexamples.md) · [Abelian labelling](additive-combinatorics/abelian-labelling-audit.md) · [Lead checks](lead-verification.md) |
| 2 | [Metric argument](round2/metric-proof-audit.md) · [64-cell recursion](round2/configuration-recursion.md) · [Independent audit](round2/independent-audit.md) · [Ramsey draft](round2/agentE/ramsey-paper-audit.md) · [Score gap](round2/agentF/score-gap-audit.md) |
| 3 | [Rare strips](round3/rare-strips-audit.md) · [Items 656–681](round3/audit-656-681.md) · [Items 682–684](round3/audit-682-684.md) · [Independent checks](round3/agentD/experiments/) |

The moved reports and their supporting files have one canonical copy. Relative symbolic links keep the former paths under [literature/](../literature/) usable. The directory depth is preserved for internal references. Research surveys, optimization reports, mixed method notes and [round 3 handover](../literature/round3/HANDOVER.md) remain in the literature archive.
