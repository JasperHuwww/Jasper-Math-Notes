# Stability of large nearly closed boxes in bounded Latin products

[PROOF, provisional hand proof] This uses only the one-vertex estimate in [mixed returns §2](mixed-returns.md) for the stability assertion. No three-test, palette, or half-density assumption is involved in that part.

## 1. Stability and linear edit cost

On a full product of arbitrary Latin tables of orders at most $b$ let $A,B,C$ be sets on its three axes of common density $a\ge\alpha>0$. Denote the table by $L$ and use uniform independent $x,y$ with $z=L(x,y)$. Put
$$
                 d=\Pr(x\in A,y\in B,z\notin C).
$$
For sufficiently small $d$ depending on $b,\alpha$, there is an exact Latin subsquare on $A_0,B_0,C_0$ with
$$
     \Delta=\Pr(A\triangle A_0)+\Pr(B\triangle B_0)+\Pr(C\triangle C_0)
                         \le 6d/\alpha .                         \tag{1}
$$
The three probabilities refer to single uniform vertices. The exact order can change. In particular the density $a$ is within $2d/\alpha$ of the relative order of an exact subsquare.

First prove qualitative convergence $\Delta=o(1)$ along any sequence with $d=o(1)$. Take subsequences with $a\to a_*>0$. For fixed finite levels $j$ select deterministic vertex tags $D_j$ as in mixed returns §4, using only the three initial vertex indicators and the second requirement there. Thus for the residual of each indicator after conditioning on $D_j$, the operator of §2 on the opposite pair has norm tending to zero as the sequence tends to its limit and then $j\to\infty$. Each level is an actual finite table quotient with uniform fibres. All the finite laws may be taken to converge, with the finite quotient operations and connecting maps fixed after stabilization. Write $a_j,b_j,c_j$ for the three limiting conditional proportions at level $j$.

One can see the rigidity directly by taking independent points $p,q$ in the two inverse limits of tags with uniform marginals, and $r=L_\infty(p,q)$ given by the compatible finite tables. At each fixed $p$ the map $q\mapsto r$ preserves the uniform law, and analogously for every other ordering of the axes. This follows on each finite level by Latin uniqueness. Let $u(p),v(q),w(r)$ be the $L^2$ limits of $a_j,b_j,c_j$, which exist by orthogonal projection. Their means are all $a_*$. Then
$$
                    \mathbb E u(p)v(q)w(r)=a_*^2 .               \tag{2}
$$
Indeed replacing each original indicator by its tag mean costs at most the corresponding residual operator norm by testing against the other two vertex functions. At fixed level the new average converges to the finite quotient average, and the product converges in $L^1$ as the level grows. This proves (2). In particular all three products $uv(1-w),uw(1-v),vw(1-u)$ vanish almost surely since each pair of tags is independent.

If $u$ takes values strictly between zero and one on positive measure, pair this set with $v>0$ independently. Then $w=1$ there and $vw(1-u)>0$, impossible. Similarly $v,w$ are indicators. Consequently for almost every $p$,
$$
            a_* u(p)=\mathbb E_q v(q)w(L_\infty(p,q)).
$$
When $u=1$ this follows from $uv(1-w)=0$ and when $u=0$ from $vw(1-u)=0$. Approximate the right side by using $b_j,c_j$. The error is at most $\|v-b_j\|_1+\|w-c_j\|_1$ **uniformly** in $p$ by preservation of measure. The new function depends only on the finite level of $p$. At sufficiently large fixed $j$, thresholding at $a_*/2$ therefore recovers $u$ up to null sets. Do the same at the other two axes, raising the common level as necessary.

The three resulting subsets of one finite quotient have density $a_*$, and every pair in the indicated subsets completes into the third. Indeed a violation at any fixed pair would have positive limiting probability. Pull back these sets to obtain exact Latin subsquares in the original sequence. The disagreement probabilities tend to zero since the limiting proportions are already zero or one on this finite level. As this construction works on a further subsequence of every subsequence, the minimum $\Delta$ tends to zero.

To prove (1) write $t$ for the common relative order of such an exact subsquare, and $\delta_X,\delta_Y,\delta_Z$ for the three disagreement probabilities. The probability of exactly two of the original memberships is $3d$, by pairwise independence and equal densities. At any changed row, before changing the two other sets there are at least $tN$ choices of the other input giving exactly two memberships with the new row bit. For a removed row take the old columns. For an added row those columns give symbols outside the old symbol set by closure in the reverse orientation. Drop choices with any further change. Sum over the three choices of the unique changed axis. This gives
$$
       3d\ge t\Delta-2(\delta_X\delta_Y+\delta_X\delta_Z+
                                 \delta_Y\delta_Z)\ge(t-\Delta)\Delta .
$$
For small enough $d$ we have $\Delta\le\alpha/4$ and $t\ge\alpha-\Delta$, proving (1). In fact for equal densities on the three sides the bound gives $\Delta\le (3/a+o(1))d$ at fixed $\alpha$.

## 2. A relative forbidden-configuration threshold

Fix $\alpha>0$ and $b$. There are $\delta,\epsilon,c>0$ such that in the setting of §1, if $d\le\delta$, then any selection of at least $(1/2-\epsilon)(aN)^2$ cells lying in the box gives at least $c(aN)^3$ four-sets on at most seven points, for sufficiently large $N$. Indeed (1) lets us pass to the nearby subsquare at a loss of at most $\Delta N^2$ cells. Use [large subtables §1, case 1](large-subtables.md) at floor $\alpha/2$ and take $\epsilon$ and then $\delta$ sufficiently small in terms of its margin and $\alpha$. This also follows by a contrary sequence with $d\to0$, $\epsilon\to0$ and normalized counts tending to zero. A discrepancy $o(1)$ between the three densities is permissible in that version by trimming all three sets to the same size.

The boundedness of the factors matters for (1). For a single binary projective Steiner factor on the nonzero vectors in $\mathbb F_2^r$, take $A=B$ a nonzero coset of an index-two subspace $H$ and $C=(H\setminus\{0\})\cup\{v\}$ for one $v\notin H$. Then $d=(|H|-1)/(2^r-1)^2\to0$ from the equal inputs. No nearby exact subsquare exists by [large subtables §8](large-subtables.md). Two row and column sets both close to $A$ must intersect, so their output set must equal both, far from $C$. This refutes the exact repair in that family. It gives no counterexample to the threshold on the selected cells.

## 3. Balanced three-class crossings

In an arbitrary bounded Latin product split each of the three axes separately into classes of densities $1/3+o(1)$ indexed by $\mathbb F_3$. Suppose a partial table consists of rainbow cells, with each shadow between two different classes on two different axes tending to half in rectangular cut norm in full units. Then its four-set count is $\Omega_b(N^3)$ along any such sequence. This extends the bounded-factor part of [sparse fibres §3](ramsey/sparse-fibres.md) to arbitrary Latin factors. There is no assumption of a three-point section.

Indeed select the deterministic tags as above for all nine class indicators. For any compatible triple of finite tags let the conditional class probabilities in the limit be $p,q,r$. For all different $i,j,k$, counting the same selected cells by all three class pairs gives
$$
                        p_i q_j=p_i r_k=q_j r_k .
$$
Each cut is applied on the two prescribed tag-class sets. The third tag is determined and its class is forced by the rainbow requirement. All tag pairs have the same weight. The elementary rule of sparse fibres §2 implies either all three vectors are uniform or all three are point masses with the three class labels all equal or all distinct. Since every pair of tags on two different axes occurs, the choice between these two cases is global at that level.

If all finite levels are uniform, the same operator replacement as for (2) gives ambient probability $1/27+o(1)$ for any particular ordered rainbow assignment. Yet the selected probability is $1/18+o(1)$ by the corresponding shadow, impossible. Hence some finite level has pure labels. The class maps on this quotient have zero sum on every cell. Each class has density $1/3$ by the original balances. Pulling back gives three exact maps differing on $o(N)$ vertices from the original maps. The three inverse images for any one ordered rainbow assignment form a relative-order-$1/3$ Latin subsquare. On it the selected density tends to half by the cut on the first two axes and the $o(N)$ exceptional vertices. Case 1 of large subtables forces the result.

In particular the positive direction of [sparse fibres §§1,4](ramsey/sparse-fibres.md) permits **arbitrary bounded-order Latin products** as the prescribed crossing tables, again with independent relabellings at different blocks. At a fixed Steiner base take the same nonempty list detecting all nonconstant ternary forms. If the fibre proportions are uniform apply this section on one prescribed block. If pure, one prescribed block is rainbow and one uses the ordinary bounded-product result there. As in that argument, only one of the designated tables needs the balanced crossing result, and the others need the strict tripartite half gap. The conclusion is a strict one-third gap at that fixed base, conditional also on the single-set stability input [half cap §6](half-cap.md).

## 4. Checks

[DATA] [Checker](code/check_codex_large_subtables.py) verified the finite single-change lower bound with its exact quadratic correction on 12,980 comparisons, including a nonassociative loop. It verified the binary nonrepair family at orders 3, 7 and 15 by enumerating the possible exact subsquares. These are checks on the final edit charge and example. The uniform qualitative repair uses the asymptotic operator argument.
