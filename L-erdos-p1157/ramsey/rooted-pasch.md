# Poisson counts through a typical block and control of the affected roots

[PROOF, provisional, high priority independent review] Uses [greedy entropy](greedy-entropy.md). This is a local distribution result. It does not bound the contribution of exceptional roots to an unbounded statistic on the entire host.

## 1. Statement

Use $d(H),t,r,\ell,M,U,D$ of greedy entropy. Fix a finite list of pairwise nonisomorphic packing patterns $F$ with $h=|F|\ge3$, $d(F)=t$, and
$$
                  d(H)>t\qquad (2\le |H|<h,\ H\subset F).          \tag{1}
$$
Call these minimal in what follows. Count copies as unordered sets of blocks isomorphic to $F$. For a block $B$ of a host $A$, let $Z_F(B;A)$ be the number of copies in $A$ containing $B$. In a uniform labelled $S(t,r,n)$ at admissible orders there is a subfamily $A$ missing $o(M)$ blocks on which the empirical joint distribution of $(Z_F(B;A))_F$ over $B\in A$ converges in probability to independent Poisson variables of means
$$
                 \lambda_F=\frac{h\,r!\,(\ell!)^{h-1}}
                                     {|\operatorname{Aut}F|}.       \tag{2}
$$
On this trimming all fixed mixed factorial moments converge as well. If the deterministic condition of §3 holds for the patterns, the distributional conclusion holds on the **entire** uniform host and simultaneously on all near-full subsets for any prescribed vanishing deletion fraction. We do not transfer the factorial moments to the entire host.

In particular in a uniform labelled Steiner triple system, with high probability the fraction of triples participating in exactly $j$ Pasches tends to $e^{-1}/j!$ for each fixed $j\ge0$. This includes triples of Pasch degree zero. The same holds after arbitrary deletion of $o(n^2)$ triples, with the quantifier above.

## 2. Factorial moments on a common trimming

Consider any fixed tuple of nonnegative moment orders, and order the requested copies within each type. Write $m$ for the total number, assumed positive. Each chosen copy has one distinguished edge mapping to the same actual root $B$. First count the case of disjoint vertex images outside $B$ between copies. Choose the root edge in each labelled pattern and arbitrary bijections to the first chosen edge. The resulting union is a packing with $d=t$. Indeed each new copy adds exactly $\ell(h-1)$ vertices. A subcollection within a copy using $j>0$ edges off the root uses at least $\ell j$ vertices outside the root, by including the root in the test. For a subcollection missing the root, count its first contributing copy in full and then use the outside bounds for all other copies. Thus every nonempty subpattern has $d\ge t$. The packing property between different copies follows because their only common points are on the root and each edge apart from the root meets it in at most $t-1$ points.

There are $(r!)^{m-1}\prod_{a=1}^m h_a$ choices of root edges and bijections. For each such choice [greedy entropy (2)](greedy-entropy.md) gives
$$
         (1+o(1))\, n^t(\ell !)^{1+\sum_a(h_a-1)}
$$
injective assignments. Each ordered tuple of rooted actual copies with the indicated disjointness is counted $\prod_a|\operatorname{Aut}F_a|$ times, by choosing an isomorphism separately for each copy. Dividing also by $|A|\sim M\sim n^t\ell!/r!$ gives $\prod_a\lambda_{F_a}$.

It remains to justify excluding further identifications. At the first copy sharing extra vertices with the preceding union, let $b>0$ be the number of its outside vertices already present, and $p$ its number of nonroot edges already present. If $p=0$ or $0<p<h-1$, then $b>\ell p$ by (1) on the shared edges together with the root, or by $b>0$. Thus the union up to here has $d<t$ and is absent on a suitable trimming by greedy entropy §1.

If $p=h-1$, group the nonroot edges of this copy by the preceding copy from which they come. The preceding copies have disjoint outside vertices. If two or more groups occur, each group is a proper part of the current nonroot edges, and together with the root it uses strictly more than $\ell$ outside vertices per edge in the group on average, by (1). The total would exceed $\ell(h-1)$, impossible. If one group occurs, the current copy is a subcollection of the earlier copy with $d=t$, so by minimality of the earlier pattern it must be identical. Factorial moments exclude identical copies within a type and the different types are nonisomorphic.

Only finitely many tests and exclusions were used at any fixed orders. Take a slow diagonal to obtain one trimming for all fixed orders with convergence in probability. For instance, impose the first $j$ moment tests to accuracy $1/j$ and a deletion budget $M/j$ with failure at most $1/j$, increasing $j$ sufficiently slowly. The independent Poisson laws are determined by their moments. Alternatively take a converging subsequence of empirical laws using first moments for tightness, and use higher moments for uniform integrability at each order. The limiting factorial moments yield the exponential generating function by nonnegative expansion of $\prod(1+s_F)^{Z_F}$ for $s_F\ge0$. This identifies the law. This argument applies along every deterministic sequence passing the diagonal tests.

## 3. From removed blocks to the roots they can affect

A sufficient extra condition is that for every $i\in F$ and any $j\in F\setminus\{i\}$, in any full design each prescribed block occurs in slot $j$ in at most
$$
                       O_F(n^{d(F-i)-t})                            \tag{3}
$$
injective assignments of $F-i$. We use it only to bound the number of assignments in the full design with some slot in a marked set of $o(M)$ blocks by $o(n^{d(F-i)})$. The same proof works with just this latter property holding with high probability.

We claim that with high probability, for every marked set $S$ of size at most $\epsilon_n M$, $\epsilon_n\to0$, only $o(M)$ unmarked blocks belong to any copy of $F$ meeting $S$. Suppose otherwise along a subsequence of positive failure probability. Choose the marked set and one such copy for each affected unmarked root before ordering each failing design. Choose a labelled encoding with the root distinguished. Restrict to the family of failing designs. Use [greedy entropy (3)](greedy-entropy.md) with the mark vector of positions in the random ordering as side information, of entropy $o(M)$.

Fix $0<a<1/q$ and $m=\lfloor aM\rfloor$. Count selected root-copy records in the first $m$ positions with the root **last** among their $h$ blocks. Their expectation is the mean number of affected roots times $(m)_h/(h(M)_h)$, of order $M$ by hypothesis. At each step they contribute at most one, since a root has only one selected record. The predictable indicator test on the next candidate asks whether it completes any labelled copy with some previously exposed marked block and all other slots previously exposed, in any role for the candidate. This test counts at least each selected record when its root is last. By the entropy comparison its true expected sum is at most the reference expected sum plus $o(M)$.

For each possible last role $i$ there are only $o(n^{d(F-i)})$ earlier partial assignments meeting the marked set by (3). Each extends to at most $n^{v(F)-v(F-i)}$ candidates including label choices. Their product is $o(n^{d(F)+\ell})=o(n^r)$, uniformly in the history. The reference law is uniform on at least $(1-qa)U$ candidates, so the total reference expected sum is $o(M)$. This is a contradiction.

Apply the claim to the union of the deletion set of §2 and any further vanishing modification by deletion from the full host. Outside the marked blocks and the affected roots, all the counts agree with the corresponding full-host counts. The empirical distributions therefore differ by $o(1)$ in total variation. This uses a bounded incidence indicator and does not prove a bound on the number of copies through the affected roots.

## 4. Examples and literature boundary

For the Pasch on six points in an STS the four triples are indexed by the vertices of $K_4$ with their intersections indexed by its edges. The automorphism order is $24$, and (1) holds since two edges span five points and three span six. Thus (2) gives mean one. After removing one edge the three others form a loose triangle. Given one block of it, choose two of its vertices in order in boundedly many ways and choose the remaining intersection vertex freely. The other two blocks are then determined. This is $O(n)$ as required in (3).

Every three-edge pattern satisfying (1) also has (3) in any parameters. After fixing one of two remaining blocks, if their intersection has size $b<t$, the other block through those $b$ prescribed points has $O(n^{t-b})$ choices, by counting covered $t$-sets. This is the exponent $d(F-i)-t$. For example at $t=3,r=4$ the three unions of pairs from three disjoint pairs give mean $3\cdot24/(2^3\cdot 3!)=3/2$.

[Simkin, Theorem 3.2](https://math.mit.edu/~msimkin/files/papers/pasch_in_sts.pdf#page=2) already gives a typical lower bound $(1-o(1))n^2/24$ for the untrimmed total number of Pasches. [Nonlinear lower-tail large deviations at criticality, Theorem 1.17 and Remark 1.18](https://arxiv.org/pdf/2610.10233#page=10) addresses the zero-Pasch probability and discusses the obstacle to the upper bound on the expectation. The empirical point probabilities here would not give that upper bound without uniform integrability in the full host. No priority claim is made for this local argument.
