# Marked activations and actual arcs at a sublinear repetition scale

[PROOF, provisional hand proof] This combines the scalar-product argument of [escaping bands §2](escaping-bands.md), the activation order in p1157 [marked octahedra §2](../marked-octahedra.md) and the repeated-rectangle test of [centre bands §5](../centre-bands.md). We do not assume the half regime, an ambient host or a positive density of Latin octahedra. The external input is the tripartite triangle removal lemma, stated for example in [Tao, Theorem 1.1](https://arxiv.org/pdf/math/0503572#page=1).

## 1. A trilinear test

Let $D\subset X\times Y\times Z$ be a partial Latin square of order $n$, written with $Y$ as the entry part. Write $F_D,H_D$ for its projections to $XY,YZ$. We allow $D$ to be an arbitrary edge mark of a larger table. All tests, rectangles and activations in this note are in $D$ itself. At an occupied cell use the equivalent notation $s=s(y,u)$ for $(y,s,u)\in D$. An ordered rectangle and its two activating conditions are
$$
 \begin{array}{c|cc}
     &u&w\\\hline
   y&s&c\\
   x&b&d
 \end{array}
 \qquad\qquad F_D(x,s)H_D(s,w)=1.                                 \tag{1}
$$
Call it active when both conditions hold. Let $a_\lambda$ count active rectangles with ordered entries $\lambda=(s,c,b,d)$. Only in the output counts may we require all four entries distinct.

Use an independent test $j$ on $n$ points. Let $B(s,j)$ be a real matrix with all row and column probability $L^2$ norms at most one, satisfying
$\sigma_1(B/n)\le 1/\sqrt r$ for some $1\le r\le n$. Suppose
$$
  \left|n^{-3}\sum_{(y,s,u)\in D,j}
     U(y,s,u) A(y,j) C(u,j) B(s,j)\right|\ge\epsilon>0,           \tag{2}
$$
where $|U|,|C|\le1$ and the column probability $L^2$ norms of $A$ are at most one. Fixed bounds other than one are handled by rescaling. Then for fixed $\eta>0$ depending only on $\epsilon$, for sufficiently large $n$,
$$
       \boxed{\quad\sum_{\lambda:a_\lambda\ge\eta r}a_\lambda
                                   \ge\eta n^4.\quad}             \tag{3}
$$
In particular $\sum a_\lambda^2\ge\eta^2 r n^4$. At $r\to\infty$ the same conclusion with a smaller constant applies to ordered pairs of different active copies. Both activations are at the same corner. The proof does not divide an $o(n^5)$ error by $rn^4$.

## 2. A Gram estimate on lists of matching edges

Take at most $n^2$ lists $J_i$ of at most $n$ members. Each list has a directed relation $R_i$ on its members. Suppose that for arbitrary sublists $K_i\subseteq J_i$ we have
$$
    \liminf n^{-3}\sum_i|K_i|>0
       \quad\Longrightarrow\quad
     \liminf n^{-4}\sum_i\sum_{a,b\in K_i} R_i(a,b)>0              \tag{4}
$$
also on every subsequence. Give members bounded real Hilbert vectors $v_{ia}$ with a common norm bound, in a space allowed to depend on the list. Write $q_i(a,b)=\langle v_{ia},v_{ib}\rangle$. Then
$$
   \liminf n^{-4}\sum_i\sum_{a,b\in J_i}|q_i(a,b)|>0
     \quad\Longrightarrow\quad
   \liminf n^{-4}\sum_i\sum_{a,b\in J_i} R_i(a,b)|q_i(a,b)|>0 .   \tag{5}
$$
One may additionally require $q_i(a,b)$ strictly positive and bounded below on positive mass on the right.

Scale to norm at most one. In each list use a separate orthonormal eigenbasis in decreasing order for
$n^{-1}\sum_a v_{ia}\otimes v_{ia}$, padding by zeros. The trace is at most one. The error in the inner product after truncation at $m$ coordinates has squared mean at most $1/(m+1)$, with denominator $n^2$ per list, by summing squared eigenvalues in the tail. Place all these coordinates in the same unit ball of $\ell^2$. Extract weak limits in its compact coordinate topology of the following subprobability measures:
$$
 \mu_n=n^{-3}\sum_{i,a}\delta_{v_{ia}},\qquad
 \pi_n=n^{-4}\sum_{i,a,b}\delta_{(v_{ia},v_{ib})},\qquad
 \beta_n=n^{-4}\sum_{i,a,b}R_i(a,b)\delta_{(v_{ia},v_{ib})}.
$$
Write the limits as $\mu,\pi,\beta$. Both marginals of $\pi$ are dominated by $\mu$, and $\beta\le\pi$. As in escaping bands §2, integrals of bounded Lipschitz functions of the inner product pass to these joint limits by truncating first. We do not require $\pi=\mu\times\mu$.

For every norm-Borel set $W$ with $\mu(W)>0$ we have $\beta(W\times W)>0$. First use finite-coordinate continuity sets and (4) applied to their inverse images in each list. The lower bound at a fixed lower mass is uniform by a contrary sequence. Approximate a general $W$ in marginal measure and use the marginal domination. The norm and coordinate Borel sets coincide. The left side of (5) now implies positive $\mu$-mass of nonzero vectors. Some norm ball of positive mass has pairwise inner products bounded below by a fixed positive number, by separability and norm continuity at the diagonal of every nonzero vector. Use this ball in the preceding conclusion and pass back with a continuous positive-part test. This proves (5).

For our first application fix $i=(y,x)$ and list the common occupied columns $u$ in the two rows. A member supplies $(s(y,u),u)$ in $H_D$, a matching on the list, and $R_i(u,w)=H_D(s(y,u),w)$. For any positive-mass restriction of the lists and a positive fraction of $x$, there remain $\Omega(n^2)$ pairs $(y,u)$ at that $x$. The corresponding triples $(y,s(y,u),u)$ give edge-disjoint triangles in the graph of their three projections by Latin uniqueness. Triangle removal gives $\Omega(n^3)$ graph triangles for each such $x$. A graph triangle $(y,s,w)$ supplies the member $u$ giving $s$ at $y$, the member $w$ in the same row list and the required cross. It is determined by these data. This proves (4). For the second application fix $(u,w)$ and list the common rows, using $R_{u,w}(y,x)=F_D(x,s(y,u))$. Interchange the roles of the rows and columns in the same proof, fixing $w$ first. Both proofs work for arbitrary sublists.

## 3. Uniform control of large factors

For an ordered rectangle of entries $\lambda=(s_1,s_2,s_3,s_4)$ put
$$
                   q_B(\lambda)=\mathbb E_j\prod_{a=1}^4 B(s_a,j).
$$
All rectangle integrals below mean $n^{-4}\sum_{y,x,u,w}$ over actual rectangles. Any three entry coordinates have marginal dominated by full independent uniform counting. Indeed at most $n$ choices lift each prescribed triple, since one index and the three values determine the rest by Latin uniqueness. This includes degenerate tuples and arbitrary further restrictions.

For nonnegative functions $w_a$ of the individual entries, Hölder gives
$$
 \int_{\rm rect}\prod_{a=1}^4 w_a(s_a)
  \le \prod_{a=1}^4\left(\mathbb E_s w_a(s)^{4/3}\right)^{3/4}.    \tag{6}
$$
Write the product as the product over four omitted indices of the three other functions to power $1/3$. Apply Hölder with four equal exponents, then the triple marginal bound. At each fixed $j$, the right side is at most one for $w_a=|B(\cdot,j)|$. Restricting one factor to values exceeding $T$ in magnitude costs at most $T^{-1/2}$ by the column second moment. Also for any event of rectangle mass $\delta$,
$$
                  \int_{\rm event}|q_B|\le 4T^{-1/2}+T^4\delta .    \tag{7}
$$
In particular all deletions of vanishing rectangle mass cost $o(1)$ uniformly, without any bound on the entries of $B$.

## 4. Inserting the two conditions before clipping

By Cauchy twice as in [escaping bands §7](escaping-bands.md),
$$
                 \epsilon^4\le\int_{\rm rect}|q_B|.
$$
First use Cauchy over $u,j$ against $C$, expand the two rows, then use Cauchy over $y,x,j$ against $A(y,j)A(x,j)$, of squared mean at most one by the column bound. Expand the two columns, average over $j$ and drop the four bounded edge factors. No entry bound on $B$ was used.

At fixed $y,x$ take the vectors
$$
       v_{yx,u}(j)=B(s(y,u),j)B(s(x,u),j)
$$
in probability $L^2(j)$. At fixed $u,w$ the other representation is
$$
       v'_{uw,y}(j)=B(s(y,u),j)B(s(y,w),j).
$$
Both list inner products for the rectangle equal $q_B$. The sum of squared member norms in each representation, divided by $n^3$, is at most one. For example at fixed $u,j$, the sum over $y,x$ of the squared product is at most $n^2$ by injectivity at $u$ and the column bound. Members with norm above $M$ consequently affect rectangle mass at most $2/M^2$ in either representation, and by (7) their absolute contribution can be made arbitrarily small at a fixed sufficiently large $M$.

Trim the first representation and apply (5). After restoring the trimmed members by nonnegativity we obtain
$$
              \liminf\int_{\rm rect} H_D(s,w)|q_B|>0 .            \tag{8}
$$
In the second representation restrict $y$ to the sublist with $H_D(s(y,u),w)=1$. This restriction concerns the first member alone. Before restricting the second member, trim both at another fixed sufficiently large norm bound, retaining a positive lower bound in (8). Then the integral with $q_B^2$ in place of $|q_B|$ has positive lower limit by Cauchy. It is the inner product of the averages of $v'_{uw,y}\otimes v'_{uw,y}$ on the restricted and full trimmed lists, with normalization $1/n$ and averaging over $u,w$. The squared norm of the second average in this direct sum is bounded by the fourth power of the trimming level. Cauchy therefore gives positive squared norm for the first, which is exactly a positive integral of $q_B^2$ with **both** rows in the restricted trimmed list. Since their norms are bounded, the same is true with $|q_B|$. Apply (5) to these sublists with the other relation and drop the redundant condition on the second member. This gives
$$
                    \liminf\int_{\rm active}|q_B|>0 .             \tag{9}
$$
In fact the first activation $H_D(s,w)$ can be kept also on the second row, requiring $H_D(b,w)=1$. With the middle labels $s,b$ this last condition concerns different labels at a common symbol $w$. It need not give activation at a second corner. We explain below why the extra condition can be retained without changing the multiplicity proof.

## 5. Converting the lower bound to multiplicity

Keep the three conditions $H_D(s,w),H_D(b,w),F_D(x,s)$ from §4 and call the resulting counts $a_\lambda^*$. Their $|q_B|$ integral is bounded below. Clip just the last three factors at a large fixed $T$. By (6) the error is at most $3/\sqrt T$. Write $q'$ for the resulting scalar product. It has $|q'|\le T^3$ by the row bound. At fixed last three entries,
$$
        \mathbb E_{s_1}|q'(s_1,s_2,s_3,s_4)|^2\le T^6/r
$$
by the operator bound of $B$. Therefore
$$
        n^{-4}\sum_{a_\lambda^*<\delta r}a_\lambda^*|q'(\lambda)|
                  \le T^3\sqrt\delta
$$
by Cauchy, since $\sum_\lambda a_\lambda^*\le n^4$. Choose $\delta$ small at this fixed $T$. Positive rectangle mass remains with $a_\lambda^*\ge\delta r$. Repetitions of a row or column and repeated diagonal values cost $O(n^3)$ by Latin uniqueness. Repetition elsewhere already forces a repeated axis. This proves (3), even with $a_\lambda^*$ in place of $a_\lambda$. Transposition gives the alternate extra corner requirement $F_D(x,c)=1$. The two versions are separate counts.

## 6. A fourth host condition

Suppose now that $D$ lies in a half-regime host $E$ at $N=o(n^3)$. Fix either $j_0=0$ or $j_0=1$. The counts $a_\lambda^*$ in §5 can be restricted further by
$$
                             F_E(x,c)=j_0 .                       \tag{10}
$$
This is a host condition, with no membership in $D$ inferred at the fourth position. The transposed version uses $H_E(b,w)=j_0$ when the three marked positions are $F_D(x,s),F_D(x,c),H_D(s,w)$.

It suffices to add (10) to the relation of the second application of (4). For arbitrary dense sublists $K_{u,w}$ of rows with both marked cells, triangle removal already gives positive mass of $(u,w,y,x)$ with $y,x\in K_{u,w}$ and $F_D(x,s(y,u))=1$. Freeze $u$, and use the actual partial Latin position $(y,w)\mapsto c=c(y,w)$ in $D$ with independent test $x$ and tested host $E$. Membership of $y$ in $K_{u,w}$ is a position restriction, membership of $x$ a mask on $(x,w)$, and the known cross $F_D(x,s(y,u))$ a mask on $(x,y)$. Thus [moving glue §§1,3](moving-glue.md) gives both values in (10). The conclusion in the four-variable denominator follows by choosing a contrary sequence of frozen $u$ with positive initial mass and vanishing final mass if necessary. This proves (4) for the refined relation. Apply (5) with this relation and repeat §5 unchanged.

## 7. A local count of failures of the diamond comparison

Suppose $r\to\infty$ and use the original (3) in any ambient partial Latin square $E$, allowing $E=D$. At each $s$ use the rows $i$ with $(i,s,P_s i)\in D$. An arc $i\to j$ of colour $b$ means $(i,b,P_s j)\in D$. Define $S_s(i,k)=2G_E(i,P_s k)-1$. These definitions are meaningful without any tournament assumption. For $\Omega(n^3)$ arcs there are $\Omega(r)$ other arcs $i'\to j'$ at the same $s$ of that same colour, with
$$
                            S_s(i,i')=S_s(j,j').                  \tag{11}
$$
Thus the comparison in [octahedron diamonds (4)](octahedron-diamonds.md) fails on at least this scale. When the half regime is assumed we may restrict to arcs in the ordinary tournament after discarding its exceptional arcs as detailed below.

Indeed each active rectangle of four distinct entries in (1) gives a triangle of marked arcs at $s$ on $x,y,z=T_s w$, with $x\to y$ of colour $b$, $y\to z$ of colour $c$, and $x\to z$ of colour $d$. These three vertices are distinct, since $x=z$ would give $d=s$. Compare one of the $\Omega(n^4)$ heavy active rectangles to every other active copy with the same four entries. Among the three signs at the corresponding vertex pairs, two must agree, irrespective of reversals. Thus at least one of the three arcs has $\Omega(r)$ partners as in (11). The partners here are distinct. At fixed entries each of the three vertex slots in a new copy determines it uniquely by the marked matchings along the connected triangle. A given first arc occurs in at most $3n$ choices, by choosing the placement and remaining vertex. This proves the claimed supply. If one discards any $o(n^3)$ arcs in advance, the rectangles lost are $o(n^4)$ by the same upper bound. In fibres that lose more than half of their copies the total lost and remaining mass together is $o(n^4)$. On all other retained heavy fibres the argument still applies, justifying the stated tournament restriction.

For every first arc $(s,i,j,b)$ the arm at $P_s j$ on labels $s,b$ is fixed. Each partner contributes a different opposite coordinate $i'$ with both marked incidences. At centre $(i',P_s j)$ and labels $s,b$ the tested signs are precisely the two sides of (11), since $P_b i'=P_s j'$ and $T_b P_s j=i$. This proves an $\Omega(r)$ lower tail on a positive proportion of these three-index choices for **agreement**, allowing two occupied or two missing crosses together. Summing gives $\Omega(rn^3)$ such ordered records with all four arms in $D$. One cannot use a generic $o(n^4)$ complement or flip error to split this into prescribed signs for $r=o(n)$. Nor is this a positive constant lower bound for either centre bit.

## 8. Actual unsigned reversals or many double holes at individual edges

In the setting of §7, for some constant $\gamma>0$ and all large $n$, at least one of the following holds, with the choice allowed to depend on $n$.

* At least $\gamma n^3$ marked arcs have at least $\gamma r$ partners with **both signs positive**, with the given arc first in (11). Alternatively the same assertion holds with the given arc second throughout. In particular for at least $\gamma' n^2$ pairs $s,b$ we have $K_3(b,s)\ge\gamma' r/n$ in the notation of [pair centres §1](pair-centres.md), even requiring all four arms in $D$ and the two crosses in $E$.
* At least $\gamma n^2$ edges $(i,s,P_s i)$ in $D$ each have at least $\gamma r$ distinct other edges $(i',s,P_s i')$ in $D$ with
$$
                       S_s(i,i')=S_s(i',i)=-1.                    \tag{12}
$$

To see this, compare each heavy first copy to all other active copies with its entries. If neither order gives a paired arc with two positive signs, then each order has at most one positive sign on the three vertex slots. Some slot is negative in both orders. Thus each first copy contributes at least a constant times $r$ partners in one of nine classes, indexed by three arcs in either order or by three vertex slots for (12). Choose one class common to $\Omega(n^4)$ first copies. Each first arc has load at most $3n$ as in §7. Each edge at $s$ has load at most $3n^2$, by choosing a slot and the other two vertices. Each new copy gives a distinct corresponding arc and a distinct edge at the chosen slot. This proves the alternatives. In the first one each pair of labels has at most $n$ first-copy arcs, and the actual records have no multiplicity at fixed order since $(s,b,p,t)$ recovers the arcs. This proves the tail for $K_3$. Changing the order changes which coordinate of the centre is fixed. With $r\to\infty$ one can also remove partner arcs sharing an endpoint with the first arc, since the partial map of a fixed colour has both in-degree and out-degree at most one.

In particular it suffices to rule out (12) in probability at a typical marked edge on scale $r$. A sufficient condition is $o(rn^2)$ ordered double holes there, but even larger counts concentrated at $o(n^2)$ first edges are harmless. With $E=D$ the first alternative gives $\Omega(rn^3)$ genuine six-edge records inside $D$. With four disjoint endpoints, the rows $i,i',j$ are pairwise distinct, as are the columns $P_s j,P_s j',P_s i'$. The four arms are $(i',s,P_s i'),(i',b,P_s j'),(i,b,P_s j),(j,s,P_s j)$. The extra edges on $(i,P_s i')$ and $(j,P_s j')$ are distinct and use neither $s$ nor $b$, by Latin uniqueness. The total is at most ten vertices, with bounded multiplicity as an unordered six-set. Exchange the arcs for the reverse order. No positive lower bound at full denominator follows at $r=o(n)$.

## 9. Two uses of the same rank

The last trilinear tests of [escaping bands §7](escaping-bands.md) meet (2) after scaling by fixed constants. Thus under the missing-mark hypotheses there, in each of the three orientations one obtains the three marked positions of §5, either choice of the fourth host bit in §6, and the conclusions of §§7–8, at the same diverging rank $r=R^{o(1)}$. The families can differ across orientations, transpositions and choices of bit.

More generally if one factor of a bounded trilinear test on a marked table has been replaced by a single contributing dyadic band at rank $r$ with row and column probability norms at most one and normalized operator norm at most $1/\sqrt r$, we can use **any** axis as entries. For the axis of this band apply (2) directly. For either of the other axes, expand the two remaining bounded factors in dyadic bands, rescaling them to magnitude at most one first. The proof of [matching scales (8)](../matching-scales.md) gives a summable width tail with the specified band held fixed. This uses the rank bound $r$ on the chosen band and its operator bound if it has highest index. Indeed the proof with that one index retained only drops nonnegative terms in the upper bound. Discard terms where the new entry index differs by more than fixed $H$ from the original one, at cost below half the contribution. Restore the last factor whole on the other terms. One of at most $2H+1$ new entry bands now contributes. Use the original band as $A$ in (2), the new one as $B$ and the bounded remaining factor as $C$. Its rank scale differs by at most $2^H$. This argument applies to a singular band of a matrix of row and column probability norms at most one, with the original dyadic indexing also used if the band has zero singular values.

## 10. Finite checks

[DATA] [Integer checks](check_activated_bands.py), seed 1157355, used 98 boards including transposes. They checked 29,968 sublist triangles, 68,190 ordered rectangles, 2,940 Hölder bounds for the full or restricted products, the two list norm bounds and the Cauchy step keeping both rows. Among 24,622 active copies of distinct-entry tuples the three marked conditions occurred with the last host bit zero 1,264 times and with one 21,279 times. There were 131,888 ordered comparisons between distinct copies of the same tuple, 48 requiring the double-hole alternative. All 276,066 positive arc placements with disjoint endpoints passed the two centre identities and the six-edge check. The boards need not be half-regime examples. These are checks on the finite accounting only.

