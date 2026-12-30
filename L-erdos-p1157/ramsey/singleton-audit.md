# Fourth singleton data, proof index and open cases

Local research handoff, Ramsey 893–910. All limiting claims below are provisional hand arguments. No comparison for priority or external certification is intended.

## Setup

Take $b_i=2^{d_i}-1$, minimum tending to infinity, and the coordinatewise Steiner operation $B$ of [binary pivot §1](binary-pivot.md). In the matched rectangle $(x,y),(u,y),(x,v),(u,v)$ use $s=B(u,y)=B(x,v)$, $K=\{i:x_i=v_i\}$. With independent uniform $u,y,x$, the mask bits are independent with probabilities $1/b_i$ and their letters are $s_K$. The issue here is **cancellation** of
$$
          \mathbb E f(u,y)g(x,y)h(u,v)W(K,s_K)
$$
against bounded tests $g,h,W$ for a fixed sequence of bounded $f$. In all results the pointwise absolute bounds are one. This is a question about a restricted fourth cell and arbitrary other fields. It is not the common-mark four-hit lower bound.

Write $c_j(S)=\sum_{i\in S} b_i^{-j}$. The first and second tests require vanishing probability-kernel operator norm of $f\chi_\xi(B(u,y))$ uniformly for $c_j(\operatorname{supp}\xi)\le C$ at every fixed $C$, respectively. The unrestricted test takes all frequencies. All three are distinct by [selected singletons §5](selected-singletons.md). Stability means that refreshing a small independent fraction of the indicated observed letters makes a vanishing mean square change in the iterated limit.

| Fourth weight class | Necessary and sufficient test for vanishing on that class | Main argument |
| --- | --- | --- |
| Entire mask only | First | [Fourth mask](fourth-mask.md), including the exact asymptotic conditional block formula |
| Stable on all letters, arbitrary mask | First | [Singleton noise](singleton-noise.md), bounded adaptive queries separately in [singleton queries](singleton-queries.md) |
| Select $J(K)\subset K$ with tight $c_1(J)$, stable outside it | Second | [Selected singletons](selected-singletons.md) |
| Arbitrary letters if $c_2(\text{all sites})=O(1)$ | Unrestricted | [Bounded overlaps](bounded-overlaps.md) |
| Stable amplitude times mask-dependent bounded-degree letter interactions | Unrestricted | [Singleton interactions](singleton-interactions.md), arbitrary multiplicities |
| All singleton data at arbitrary multiplicities | Unrestricted | [All singleton data](all-singletons.md) using [punctured energy](punctured-energy.md) |

The rows describe entire classes, with the tightness and stability assumptions on sequences. In particular there is no assertion of a converse for a single prescribed $W$. With restrictions on the outer fields one also has [shared influence](shared-influence.md) for arbitrary fourth singleton data.

## Priority audit order

1. [Binary cubic §§2–8](binary-cubic.md) and [copied coordinate §6](copied-coordinate.md) are pre-existing inputs. Check unit-vector normalization. In [fourth mask §§2–5](fourth-mask.md) check the order of the two conditional flags, adaptation to the random agreement set and especially the ratio in (10). The high-cost argument of binary cubic §7 is used when cutting the target block multiplier off.
2. [Singleton queries §2](singleton-queries.md) combines the mask formula with the actual-letter extension on a bounded-cost set. Control common diagonals before normalizing individual blocks. [Singleton noise §§2–5](singleton-noise.md) compresses first at unflagged sites, then at flagged sites. Sum all off-diagonal terms by their two differences of supports and common subset. Its proof does not need the adaptive revealment proof or [shared influence](shared-influence.md).
3. [Diffuse slices](diffuse-slices.md) is a stand-alone Walsh lemma. In [bounded overlaps §§3–5](bounded-overlaps.md), the full frequency effects depend only on the pattern and the original doubled input. Pay the slice error before taking the terminal marginal. In [selected singletons §2](selected-singletons.md) integrate the unused last move on the unselected letters before using that marginal. Check the additional probe probabilities in §4 and the order of parameter choices. These arguments do not need the product-sign results.
4. [Agreement masks](agreement-masks.md) is an independent prediction lemma. Combine it with selected singletons (2) in [singleton products §7](singleton-products.md) for arbitrary mask-dependent characters with a stable amplitude. Only this character case is needed in [singleton interactions §5](singleton-interactions.md). The latter uses a block sandwich with the first letter excluded at both outside moves, removing the need for the separate one-error argument of singleton products §2. The amplitude must ignore the retained neighborhoods at the moment of freezing.

## Checks and boundaries

[FourthMask.lean](FourthMask.lean) checks only four finite sublemmas. Finite tests are in [flags](check_fourth_mask.py), [noise](check_singleton_noise.py), [compression](check_bounded_overlaps.py), [selection](check_selected_singletons.py) and [interactions](check_singleton_interactions.py). None checks a limiting claim or all its dependencies.

The unrestricted result in 908–910 supersedes the overlap and interaction restrictions on the last inverse criterion. For its shortest audit, start with [punctured energy §§2–6](punctured-energy.md) and its [finite checker](check_punctured_energy.py). Check the conditional exclusion law, then the averaging over the auxiliary difference in §6. Next read [all singleton data §§2–4](all-singletons.md), in particular the absence of all flags on the outside moves of the retained sites. Its direct weight bound is independent of 893–907. For the last energy increment one needs the earlier mask-dependent character case of singleton products §7, along with its own inputs.

For an arbitrary fourth cell the remaining off-diagonal letters give a different problem. See [box slices §§1–2](box-slices.md) for a counterexample even to the strengthened unary test, and §§3–5 there for a sufficient criterion at bounded total reciprocal cost.

