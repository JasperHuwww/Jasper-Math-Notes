# Ambient cube loads control all smaller orders

[PROOF, finite] Let $E$ be any partial Latin square of order $n$, written $L(x,z)=b$ in row-symbol coordinates. Let $\mathcal N_E$ count ordered pairs of rectangles with the same four labels, repetitions permitted. For a real cell $e$ put
$$
          p_E(e)=n^{-3}\#\{\text{such pairs with }e
                         \text{ at the first corner of copy one}\}.
$$
Thus $p_E\in[0,1]$ and $\sum_E p_E=\mathcal N_E/n^3$. All three choices of entry axis give the same load on the same cell. Indeed a pair of rectangles is an assignment to the eight nodes of a cube, the three edge directions indicating which coordinate is shared by adjacent cells. Permuting these directions fixes the distinguished node. This works also for degenerate assignments.

## 1. A relative estimate with no global error

Let $A\subseteq E$ be any nonempty mark, using at most $x$ rows, $z$ symbols and $s$ labels. Put $P=\sum_{e\in A}p_E(e)$. Then
$$
 \boxed{\quad \mathcal N_A\ \ge\ 
         \frac{P^8}{x^4 z^4 s^3}\ .\quad}                          \tag{1}
$$
In particular for **any** order $m$ and any mark supported on at most $m$ vertices of each part, we have
$$
           \frac{\mathcal N_A}{m^5}\ \ge\
                 \left(\frac{\sum_{e\in A}p_E(e)}{m^2}\right)^8 .   \tag{2}
$$
The usual global reflection argument of [synchronized boxes (6)–(7)](ramsey/synchronized-boxes.md) uses order $n$ on both sides. Here the loads on the right still use the full ambient order $n$ even if $m/n$ tends to zero. The choice of $A$ and $m$ can be made after all loads are known. With unequal sizes take $s$ to be the largest size in (1).

Index partial injections by $\alpha=(u,v,u',v')$ with $L(u,v)=L(u',v')$ defined. Give each index mass $n^{-3}$, padding to probability one with empty maps. As in [shared transports §5](shared-transports.md), use
$$
       r\mapsto r'\ \text{ by }\ L(r,v)=L(r',v'),\qquad
       t\mapsto t'\ \text{ by }\ L(u,t)=L(u',t').
$$
The image hit probability $r\mapsto r'$ for any fixed $r,r'$ is at most $1/n$. Indeed choose $v,u$ and solve for $v'$ then $u'$. Similarly for $t\mapsto t'$. Write $A_\alpha$ for the cells of $A$ mapped to actual cells of the **same label**, anywhere in $E$. We have
$$
        \Pr_\alpha(e\in A_\alpha)=p_E(e) \qquad(e\in A).
$$
For an ordered rectangle of $A$ with word $\lambda$, the chance all four cells survive is at most $q_E(\lambda)/n$, where $q$ denotes the count of rectangles with that word. Indeed the first image row determines the image rectangle. Hence
$$
 \frac{P^4}{x^2 z^2}
   \ \le\ \mathbb E_\alpha\operatorname{hom}(C_4,A_\alpha)
   \ \le\ \sum_{\lambda\in S^4} q_A(\lambda)\frac{q_E(\lambda)}n, \qquad
                    S=\{\text{labels of }A\}.                    \tag{3}
$$
The first bound is the rectangle count by two applications of Cauchy and Jensen. For any prescribed three labels along a path around the rectangle there are at most $n$ choices of the starting row, after which all vertices are determined. Thus
$$
       \sum_{\lambda\in S^4}\left(\frac{q_E(\lambda)}n\right)^2
                  \le\sum_{\lambda\in S^4}\frac{q_E(\lambda)}n
                  \le s^3.
$$
Apply Cauchy to (3) to prove (1). In particular $E$ need not map the smaller vertex sets into themselves.

The same mixed moment gives a quantitative overlap. For $x,z,s\le m$, $P\ge d m^2$ and $\lambda$ counted in (3), we have
$$
   \sum_{\substack{q_E(\lambda)\,\ge\, d^4 n/4\\
                   q_A(\lambda)\,\ge\, d^4 m/4}} q_A(\lambda)
                            \frac{q_E(\lambda)}{n}
                               \ \ge\ d^4 m^4/2.                 \tag{4}
$$
Indeed the two discard costs are bounded using $\sum q_A\le m^4$ and $\sum_{S^4}q_E/n\le m^3$. At least $d^4 m^3/2$ distinct words work. At growing $m$ this remains true with a slightly smaller constant after excluding repeated labels or repeated vertices within the first rectangle. The two prescribed edges of a label coincidence form a forest on its formal vertices and cost at most $m^3$ assignments.

## 2. Arbitrary connected patterns

Use a connected bipartite graph $J$ with $v$ vertices, one label per edge, and let $q^J_A(\lambda)$ count its actual embeddings with prescribed labels, allowing repetitions. For fixed spanning tree labels and first image row there is at most one image assignment, so
$$
 \mathbb E_\alpha \operatorname{hom}(J,A_\alpha)
     \le \sum_{\lambda} q^J_A(\lambda) q^J_E(\lambda)/n,\qquad
 \sum_{\lambda\in S^{E(J)}}q^J_E(\lambda)/n\le s^{v-1}.           \tag{5}
$$
The second bound has constant **one** independently of diagram size. At a fixed tree word, the chances of the possible full words are dominated by a common subprobability, namely the proportions of the $n$ image roots giving those words. In particular at most $1/\xi$ full words admit even a single original assignment with simultaneous survival probability at least $\xi$. The same last assertion holds with any seed of [shared transports §2](shared-transports.md). This transport uses the positive rectangle maps. They do not play the role of the common adjacent label $h$ in that note.

For $J=K_{a,b}$, $v=a+b$, $\ell=ab$, $x,z,s\le m$ and $P\ge d m^2$, two Jensen steps on its sides, then Jensen on $\alpha$, yield a lower bound $d^\ell m^v$ for the left side in (5). As in (4), at least $d^\ell m^v/2$ first assignments have simultaneously
$$
            q^J_A\ge d^\ell m/4,\qquad q^J_E\ge d^\ell n/4.
$$
Consequently for any fixed $l\ge1$ the number of ordered $l$-tuples in $A$ having the same entry array is at least $(d^\ell/2)(d^\ell/4)^{l-1}m^{v+l-1}$. These bounds include repetitions. For fixed parameters and $m$ growing, prescribing all vertices within the individual parts to be distinct even across the $l$ assignments (apart from the prescribed label identifications) loses $O_{J,l}(m^{v+l-2})$, by the two-edge coincidence bound and propagation from any shared vertex.

## 3. Covering all the small tables of an active mark

[PROOF, conditional on earlier hand lemmas] In the half regime with quadratic count and a graph $D$ of negligible unsigned reversals, fix $\delta>0$. For every fixed $\eta>0$ there is a constant $\kappa>0$ such that, for all large orders,
$$
  \#\{e\in E: |D_{b(e)}|\ge\delta n,\ p_E(e)<\kappa\}\le\eta n^2. \tag{6}
$$
If the contrary held choose a dense exceptional mark with cutoff tending to zero. Its normalized cube count would tend to zero by the single-slot bound, contradicting [neighbour octahedra (2)](neighbour-octahedra.md). At the one-quarter endpoint we can discard the degree test at the cost of a vanishing fraction. More generally the same extraction works relative to a prescribed dense mark $B$ of active cells, with $p_B$ in place of $p_E$, still using $n$ as order. One applies the same contradiction to subsets of $B$.

After this one deletion, **every** $m$-order mark $A$ of the remaining cells has
$$
             \mathcal N_A/m^5\ge (\kappa |A|/m^2)^8.              \tag{7}
$$
There is no lower cutoff on $m$. In particular the assertion controls every positive-density restriction in each of the small subtables in [label tiles](label-tiles.md), [three-axis tiles](three-axis-tiles.md) and [cross tiles](cross-tiles.md), once we have passed to surviving cells. For edge-disjoint subtables of size at least $a m^2$, at most $2\eta n^2/(a m^2)$ subtables lose more than half their edges. The others have (7) for all submarks of their remainder with their **own** denominator. More generally, if $A_i$ are disjoint, $m_i$ may vary, $|A_i|\ge a m_i^2$ and $\mathcal N_{A_i}<(\kappa a/2)^8m_i^5$, then $\sum_i |A_i|\le2\eta n^2$ for the active portion when the $A_i$ consist of active cells. With bounded overlap multiply the loss by that bound.

At any growing order and fixed positive local density, [synchronized boxes §§1–3](ramsey/synchronized-boxes.md) now give $\Omega(m^4)$ internal reversals, even with their seventh cell, entirely inside each such remaining mark. The two-copy count gives $\Omega(m^5)$ fourteen-sets on at most seventeen points. These are local counts. They use no half or cut hypothesis at the small order. If the internal four-set count is $O(m^2)$ we may require the missing centre **in the small table**, since the reverse cross would cost only $O(m^3)$ choices on the seven-cell list. There is no assertion that a centre missing there is missing in the full host.

[Scope] The implication (6) uses a positive fixed degree fraction and a fixed loss. Formula (7) does not say that the original graph $D$ has small average reversal counts after arbitrary restriction to shrinking vertex sets. Nor does an arbitrary submark inherit the original lower bound on $p_E$ with ambient loads replaced by its own.

## 4. Finite accounting

[DATA] [Checks](code/check_codex_shared_transports.py) on 32 tables include 3,522 axis comparisons, 630 unequal-side tests with 252 strict local orders, and 1,272 joint threshold tests. The counts include degeneracies. The asymptotic applications of (6) require the earlier reversal lemmas.
