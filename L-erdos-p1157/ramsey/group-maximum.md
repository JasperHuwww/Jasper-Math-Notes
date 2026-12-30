# An arithmetic obstruction to the maximum count in group tables

[PROOF, provisional, independent of general hitting] This refines the tripartite estimate in [maximum §§2–3,5](maximum.tex) for group tables. It quantifies which block counts can attain the upper logarithmic term and gives a different answer at almost every block count. The examples below already work in abelian groups under fixed positive density and fixed finite colourings. The upper bound allows arbitrary finite groups.

## 1. Parameters and result

Count sets of $k$ distinct cells in the multiplication table of a group of order $n$, on at most $k+3$ vertices in the three disjoint parts. Let $U(k)$ be the limsup as $n\to\infty$ of the logarithm to base $n$ of the maximum count over groups of order $n$. Define $L(k)$ the same way using only abelian groups and, within each host, the minimum number of monochromatic sets over markings of at least $\delta n^2$ cells with $r$ colours. Fix $0<\delta\le1$ and $r\ge1$. One can equivalently use the maximum count in a single colour for this exponent. In what follows logarithms are binary except where indicated.

Put
$$
 m=\sqrt{2k/3},\quad f=2k/3-2m,\quad
 \Delta(M)=(2k-3-3M(M-1))_+,\qquad
 \mathcal D(k)=\min_{M\in\mathbb Z_{\ge1}}
            (|M-m|+\log M_{\rm odd}+\sqrt{\Delta(M)}).            \tag{1}
$$
Here $M_{\rm odd}$ is the largest odd divisor of $M$. The deficit $\Delta$ is in the budget of three times the number of edges minus the number of points. It distinguishes missing a full subtable by one edge from missing it by a linear number.

For absolute positive constants $c,C$, as $k\to\infty$,
$$
 f+\log m-C(1+\mathcal D(k))
 \ \le\ L(k)\ \le\ U(k)\
 \le\ f+\log m+C-c\mathcal D(k).                                 \tag{2}
$$
Thus the upper expression $f+\log m$ of maximum.tex is attainable up to bounded error along a sequence exactly when there are integers $M$ with $M=m+O(1)$, **bounded odd part**, and $\Delta(M)=O(1)$. The bound on the deficit is one-sided. At almost all integer $k$ (natural density one) one has the stronger conclusion
$$
                   f-O(1)\le L(k)\le U(k)\le f+O(\log\log k).      \tag{3}
$$
This concerns the maximum over group tables. It does not assert a similar arithmetic obstruction in arbitrary Latin squares.

## 2. A small product-set argument

Consider subsets $X,Y,Z$ of a group and selected edges $xy=z$ between them. Let $m\to\infty$, $1\le E=o(m)$, and suppose each size is $m+O(E)$, there are $m^2-O(mE)$ or more selected edges, and each point has selected degree at least $\epsilon m$ for fixed $\epsilon>0$. Then a subgroup $H$ and elements $a,b$ exist with
$$
          |H|=m+O(E),\quad X\subseteq aH,\quad Y\subseteq Hb,
                           \quad Z\subseteq aHb.                   \tag{4}
$$
All constants here can depend on the input constants and $\epsilon$.

Take $X_0$ of size at least $0.95m$ each of whose rows misses $O(E)$ pairs into $Y$, possible by averaging with a sufficiently large constant. Then $|xY\triangle Z|=O(E)$ on $X_0$. Write $S=X_0^{-1}X_0$. Each $s\in S^3$ satisfies $|sY\triangle Y|=O(E)$ by translation invariance and the triangle inequality. Counting $|sY\cap Y|$ over all $s$ gives $|Y|^2$, hence $|S^3|\le m+O(E)$. For $h,h'\in S^2$ the two subsets $hS,(h')^{-1}S$ of $S^3$ intersect since $2|S|>|S^3|$. Therefore $h'h\in S^2$. Thus $H=S^2$ is a subgroup. Averaging $|hY\cap Y|$ over $H$ gives
$$
 \frac1{|H|}\sum_{Hb'}|Y\cap Hb'|^2\ge |Y|-O(E)
$$
where the sum uses each distinct coset once. Some $Hb$ contains at least $|H|-O(E)$ points of $Y$.

For clarity, the lower size bound follows without assuming concentration. Write $M=|H|\ge0.95m$ and $b_1\ge b_2\ge\cdots$ for the occupancies. We just obtained $b_1\ge M-O(E)$. The total defect $\sum b_i(M-b_i)=O(ME)$ by the average bound. For $i\ge2$ we have $b_i\le |Y|-b_1\le 0.1m$ for large $m$. Therefore $\sum_{i\ge2}b_i=O(E)$, proving both conclusions.

Fix $a\in X_0$. Then $X_0\subseteq aH$ and $Z$ is within $O(E)$ points of $aHb$ using $aY$. A point $x$ outside $aH$ could only use exceptional $y$ or $z$, with at most $O(E)$ selected edges by linearity. Thus $X\subseteq aH$. The same argument for $y$ and $z$ gives (4).

## 3. Locating and counting the core

Write $\Omega(M)$ for the number of prime factors with multiplicity, with $\Omega(1)=0$. We first give a bound for one incidence pattern $F$ realized inside the table. Use $i,b,p,q,C$ as in maximum.tex §3. There are $i$ isolated edges, $b$ mixed edges with one or two private points, and $p$ removed vertices in the pruning of the nonprivate points at degree $\sqrt k/1000$. The residual core $C$ has $q$ vertices. In this section implicit constants are absolute. If the exponent from the generating number is less than $f$, the upper bounds needed below follow immediately since $\mathcal D(k)\le\log m+O(1)$ by choosing $M=\lceil m\rceil+1$.

Otherwise there are at most $20\sqrt k$ nonprivate points by the random priority estimate in maximum.tex, and the crude bound there gives $\operatorname{gen}(C)=O(\log k)$. With
$$
                   E=1+p+b+(q-3m)_+,
$$
the budget and capacity inequalities of that section give
$$
      E=O(\log k),\quad q=3m+O(E),\quad
      |E(C)|\ge m^2-O(mE).                                       \tag{5}
$$
Indeed the subtractions in the budget bound are at least $(E-1)/30$. The capacity inequality $q^2/9\ge m^2-1-b-p\sqrt k/1000$ controls any negative deviation. Each part of the core has size $m+O(E)$. For the largest part, the other two have product at least $m^2-O(mE)$, hence sum at least $2m-O(E)$. This bounds the largest and then the smallest. Its minimum degree is linear in $m$, so (4) applies in each embedding.

For the resulting $M=|H|=m+O(E)$ we also have
$$
                          \Delta(M)=O(E^2).                       \tag{6}
$$
To see this discard the $i$ isolated edges and their $3i$ points. This preserves $3k-v$ where $v$ is the span. All but at most $p+2b$ remaining vertices are in the three cosets of (4). A cell with two vertices in these cosets automatically has its third in the corresponding coset. Thus at most $\binom{p+2b}{2}$ edges lie outside the subtable by linearity. Inside there are at most $M^2$. The remaining span is at least $q=3M-O(E)$. Consequently $2k-3\le 3k-v\le 3M^2-3M+O(E^2)$ as required.

A subgroup of order $M$ is generated by at most $\Omega(M)$ elements, by starting with the identity and noting that each proper enlargement uses at least one prime factor of the remaining index. Thus the group has at most $O_k(n^{\Omega(M)})$ such subgroups. The two translates cost at most $n^2$ choices, and inside them all core maps together cost at most $(3M)^q=O_k(1)$. For each fixed core embedding the fringe lemma of maximum.tex bounds the number of extensions by
$$
                    n^{2(v-q)/3-(p+b)/15}.
$$
Indeed both orders in its proof place the generated core first and the chosen seeds outside it depend only on $F$. Combining them gives the same saving conditional on any fixed core. Using again the capacity inequality if $q<3m$, the count exponent is at most
$$
                     f+\Omega(M)+O(1)-c_0 E                       \tag{7}
$$
for some absolute $c_0>0$. There are boundedly many $M$ and patterns for fixed $k$. Finally
$$
 \Omega(M)\le \log M-(1-1/\log 3)\log M_{\rm odd}.
$$
Together (4), (6), (7) prove the upper bound in (2). The bound counts embeddings and hence also unlabelled sets.

## 4. Lower bound in abelian hosts

Take $M=2^t u$ achieving (1), with $u$ odd. Then $|M-m|+\log u+\sqrt{\Delta(M)}=O(\log k)$. Let $P$ be the smallest power of two at least $2+\sqrt{\Delta(M)/3}$. Thus $P=O(1+\sqrt{\Delta(M)})$ and $P(P-1)\ge\Delta(M)/3$. Plan to use disjoint subtables of orders $M$ and $P$, and then
$$
      l=\lfloor(k+3-3M-3P)/3\rfloor
$$
further arbitrary edges. We need $h=k-l=\lceil 2k/3-1+M+P\rceil$ edges in the two subtables. The inequality for $P(P-1)$ gives $h\le M^2+P^2$, and $h-P^2\ge M$ for large $k$. Use every edge in the small subtable and $h-P^2$ in the large one, making sure every row and column of the large one is used. This is possible by starting with the diagonal of any listing of its rows and columns. The span after extension is at most $3M+3P+3l\le k+3$.

Here are details producing many such pairs of subtables of one colour. They use just [density Hales–Jewett](https://arxiv.org/pdf/0910.3926v2#page=2) and elementary affine sampling. Use the abelian group
$$
               G_D=\mathbb F_2^D\times(\mathbb Z/u\mathbb Z)^J
$$
where $J$ is fixed sufficiently large in terms of $k,\delta,r$, and $D\to\infty$. Start with a colour of density at least $\alpha=\delta/r$. A fraction at least $\alpha/2$ of the ordered binary cell pairs have a fibre of this colour of density at least $\alpha/2$. Apply density Hales–Jewett on the alphabet of $u^2$ cells to get a monochromatic copy of the cyclic table of order $u$ in each such fibre. This means one common set of row, column and symbol lists within a fibre, using a line with at least one active coordinate. For $u=1$ the assertion is immediate. Pigeonhole the same lists on a positive fraction of binary pairs. Call the resulting dense binary set $A$.

For any fixed $a$, there are $\gg_{k,\alpha,a} 2^{D(a+2)}$ affine tables
$$
        (x+\phi(s),y+\phi(t')),\qquad s,t'\in\mathbb F_2^a,        \tag{8}
$$
lying in $A$, where $\phi$ is linear injective. To verify this choose a fixed large $B\ge a$ and sample (8) with dimension $B$, using independent uniform offsets and a uniform linear injection. Its expected marked density equals the density of $A$, so with positive probability the pullback has at least half that density. Inside this fixed table, density Hales–Jewett on alphabet $(\mathbb F_2^a)^2$, grouping $a$ coordinates together and taking $B$ a suitable multiple of $a$, gives a subtable (8) of dimension $a$. The active blocks repeat the same vector, giving the **same linear injection** on both axes. There are finitely many candidate maps in the fixed table, and composing any one of them with the random embedding gives uniform independent offsets and a uniform linear injection in dimension $D$. A union bound gives the claim. The case $a=0$ is immediate.

Take $a=\max(t,\log P)+2$. In each (8) use the first $t$ directions to get a binary table of order $2^t$, and combine it with the fixed odd lists to get the large table of order $M$. For the small table take the first $\log P$ directions and a single odd cell of those lists, translating the row and column by the last two different basis vectors, respectively. Their sum translates the symbol by a nonzero vector outside the first $a-2$ directions, so the two tables are disjoint in all three parts. The large row and column sets determine the binary subspace of the first $t$ directions and both offset cosets. At most $O_k(2^{D(a-t)})$ choices of (8) give these data, since only the remaining directions are unrestricted. Thus there are $\gg_{k,\delta,r} n^{t+2}$ different choices of large row and column sets, with $n=|G_D|$.

Apply the planned selection and add $l$ arbitrary further distinct edges of the dense colour, giving $\gg_{k,\delta,r} n^{t+2+2l}$ sets. The multiplicity loss is bounded since a choice of the designated $h-P^2$ edges among the $k$ recovers the large row and column sets, and we use just one selection and one small table per such pair of sets. Finally
$$
    t+2+2l=f+\log m-2(M-m)-2P-\log u+O(1).
$$
This gives the lower bound in (2). Taking $M=\lceil m\rceil+1$ directly in the same construction, $P$ is bounded and $t\ge0$, giving $L(k)\ge f-O(1)$ for every sufficiently large $k$.

## 5. Almost every block count

By (5) and (7), the only additional term needed above $f+O(1)$ is
$$
                \max_{|M-m|\le C\log k}\Omega(M).
$$
For $X$ large, use $z=3/2$ and $\sigma=1+1/\ln X$. The elementary Euler product estimate
$$
  \sum_{M\le X} z^{\Omega(M)}
  \le X^\sigma\prod_{\ell\ {\rm prime}}(1-z/\ell^\sigma)^{-1}
  \ll X\left(\sum_{j\ge1}j^{-\sigma}\right)^z
  \ll X(\ln X)^z
$$
follows by cancellation of the linear terms in the logarithms of the two products, with error $O(\sum_{j\ge2}j^{-2})$. The sum is bounded by the integral test. Hence all but $O(X/(\ln X)^4)$ integers $M\le X$ have $\Omega(M)\le C_1\ln\ln X$ for a sufficiently large absolute $C_1$.

For $K\le k\le2K$ there are only $O(\sqrt K\log K)$ values of $k$ per exceptional $M$ within the displayed window, by squaring the bounds on $m$. Take $X=3\sqrt K$. The exceptional $k$ total $O(K/(\log K)^3)$, proving (3) by dyadic summation. No distribution result about individual short intervals of primes is used.

## 6. Sharp correction to bounded additive error

[PROOF, strengthening of §§1–5] Define $t(1)=0$, $t(M)=\max_{\ell\ {\rm prime}}v_\ell(M)$ for $M>1$. Then
$$
 \boxed{\quad L(k)=f+B(k)+O(1),\qquad U(k)=f+B(k)+O(1),\quad
 B(k)=\max_{M\ge1}\left\{t(M)-\tfrac23\big(|M-m|+\sqrt{\Delta(M)}\big)\right\}.\quad} \tag{8a}
$$
In particular the difference between the dense coloured abelian lower bound and the unrestricted group maximum is bounded in the exponent, uniformly in $k$. The maximum need only be taken over $|M-m|+\sqrt{\Delta(M)}=O(\log k)$. Indeed $M=\lceil m\rceil+1$ gives $B(k)\ge-4/3$, whereas $t(M)\le\log M$ and $M\ge 2m$ is uncompetitive for large $k$.

For the upper bound we use the finite group generation theorem of Guralnick and Lucchini as stated in [Lucchini, Introduction, p. 1](https://arxiv.org/pdf/1603.08098#page=1). If all Sylow subgroups can be generated by $t$ elements, then the group can be generated by $t+1$ elements. Each Sylow subgroup of a group of order $M$ needs at most $t(M)$ generators by its order. Consequently we may use $n^{t(M)+O(1)}$ choices of subgroup in §3. The abelian case follows immediately by choosing generators in the primary components and aligning their lists. The weaker (2)–(3) did not require this external input.

### 6.1. The cost of vertices outside a subtable

Discard isolated edges as in §3. Among the remaining points let $3M-s$ be inside the three cosets, and let $l$ be outside. Both $s,l$ are $O(\log k)$ by (4)–(5). Let $e$ count edges outside the subtable. Each uses two or three outside points. We claim that, with every inside image specified, the number of possibilities for the outside images is at most
$$
                    n^{2l/3-2\sqrt{3e}/3+O(1)}.                  \tag{9}
$$
The edge types here retain the three parts and the given inside incidences. Our cost estimate allows all pair completions, ignoring injectivity during the upper bound.

First, there is an absolute $c_1>0$ saving $c_1 l$ from $2l/3$. Let $l_2$ count outside points of degree at least two. In random priority order on outside points, with inside points first, there is a saving at least $2l_2/15$ as in maximum.tex. A second order seeds all $l_2$ points, then uses all but one leaf on each edge having leaves. Such an edge has at most two outside leaves since there are no isolated edges. Thus the seed cost of this order is at most $l_2+(l-l_2)/2$. For $l_2\ge l/6$ use the first order, otherwise the second. This proves the saving, e.g. with $c_1=1/45$.

For the sharper estimate return to the random order. For an outside vertex $v$ let $a_v$ be its number of incident edges having two outside points and $d_v$ the number having three. The probability of needing a seed there is exactly
$$
               u_v=\int_0^1(1-x)^{a_v}(1-x^2)^{d_v}\,dx,
               \qquad w_v=1-\tfrac32u_v\in[0,1].
$$
Indeed conditional on priority $x$, the other outside points in the incident edges are disjoint by linearity. One may always determine a point if it is last among the outside points of one such edge. Set $W=\sum_v w_v$. We have
$$
                         3e\le W^2+O(l).                         \tag{10}
$$
Give each cross-part pair of outside vertices weight $3w_vw_{v'}$. The total available weight is at most $W^2$ by the three part sums. A two-outside edge receives its one pair and has shortfall from three at most $\tfrac92(u_v+u_{v'})$. The total such shortfall is at most $9l/2$ since $a_v u_v\le1$. A three-outside edge receives all its three pairs. If all three vertices have degree at least a sufficiently large absolute $D$, then $w_v\ge 1/\sqrt3$ at each, using $u_v\le\int_0^1(1-x^2)^D dx$. Thus its weight is at least three. At most $Dl$ other three-outside edges need an allowance of three each. No pair is used twice, proving (10).

If $l$ exceeds a sufficiently large constant times $\sqrt{3e}$, the first saving already implies (9). Otherwise (10) gives $W\ge\sqrt{3e}-O(1)$ by taking a difference of squares. The expected seed cost is $2(l-W)/3$, proving (9). The case $e=0$ has $l=0$.

### 6.2. Matching the two budget terms

Inside the cosets at most $M^2-Ms+s^2/3$ edges are available. Each missing point deletes $M$ cells and each pair of missing points from different parts adds back at most one by inclusion-exclusion. Let $J=3M^2-3M-2k+3$. The span inequality after removing the isolated edges gives
$$
                 (3M-1)s-s^2 \le J+3e-l.                         \tag{11}
$$
In particular $\Delta(M)\le3e$. Also $e=O(l^2)$ and $s,l,|M-m|=O(\log k)$. Since
$$
                  J=6M(M-m)-3(M-m)^2-3M+3,
$$
we have $s\le 2(M-m)-1+O((\log k)^2/M)$ and $M>m$ for large $k$.

Choose the subgroup and translates and specify all inside images after classifying the finitely many possible inside sets for the pattern. With $i$ isolated edges, (9) gives an exponent at most
$$
 \begin{split}
 t(M)+O(1)+2i+2l/3-2\sqrt{3e}/3
 &\le t(M)+O(1)+2(k+3-3M+s)/3-2\sqrt{\Delta(M)}/3\\
 &\le f+t(M)-\tfrac23(|M-m|+\sqrt{\Delta(M)})+O(1).
 \end{split}
$$
Here $3i+l+3M-s=v\le k+3$. Patterns of generating number below $f$ are already covered since $B(k)\ge-4/3$. This proves the upper half of (8a).

### 6.3. Completing with a second coset

Take a maximizing $M$ in (8a), writing $M=\ell^t u$ with $\ell$ prime and $t=t(M)$. We have $M-m=O(\log k)$ and $\Delta(M)=O((\log k)^2)$, hence $M>m$ for large $k$. Set
$$
       s=\max(0,\lfloor J/(3M-1)\rfloor),\qquad
       R=\left\lceil(\sqrt{\Delta(M)}+2)/3\right\rceil .
$$
Thus $s=2(M-m)+O(1)$, $3R=\sqrt{\Delta(M)}+O(1)$ and $9R^2-3R\ge\Delta(M)$.

Work inside a completely monochromatic translated addition table of a group of order $2M$ with an index-two subgroup of order $M$, specifically $\mathbb F_\ell^t\times\mathbb Z/(2u)$ with the even subgroup in the last coordinate. Use $M-s$ rows and all columns and symbols of the subgroup. Take $R$ more points in the other coset in each part. Every pair of these outside points in different parts completes to an inside point. Choose the $s$ omitted inside rows **after** the outside points to avoid all at most $R^2$ rows required by outside column-symbol pairs. This is possible since $s+R^2=o(M)$. The three classes of pairs give $3R^2$ different extra edges, each with exactly two outside points. The resulting pattern has
$$
              v_0=3M-s+3R,\qquad e_0=M^2-Ms+3R^2,\qquad
              3e_0-v_0\ge 2k-3 .
$$
The last inequality follows from $J-(3M-1)s+9R^2-3R\ge0$. Use $i=\lfloor(k+3-v_0)/3\rfloor$ further arbitrary edges and select $k-i\le e_0$ of the displayed edges. For large $k$ we can insist on including all $M$ cells of one inside row across the subgroup columns. These recover both inside column and symbol sets.

To see the multiplicity in a dense marking, use the hosts $\mathbb F_\ell^D\times(\mathbb Z/(2u))^{J_0}$ with $J_0$ a fixed sufficiently large number of coordinates, independent of $D$. Apply the fibre and affine sampling of §4 with cyclic order $2u$, field $\mathbb F_\ell$ and dimension $a=t$. Density Hales–Jewett still repeats a common variable block on both axes with arbitrary fixed coordinates. Thus there are $\gg_{k,\delta,r} n^{t+2}$ monochromatic copies for the same colour, distinct by their inside column and symbol sets. Indeed the binary argument in §4 is unchanged in the prime field. The projected column set determines the linear subspace and its column coset, and the projected symbol set then determines the row coset. The multiplicity of bases and offsets is bounded for fixed $k$. Use one chosen construction per such pair of sets. Any output $k$-set determines at most $\binom kM$ candidates for the selected row of $M$ edges and hence a bounded number of starting choices. The remaining $i$ edges give order $n^{2i}$ choices from the dense colour.

The exponent is at least
$$
 t+2+2i=f+t-2(M-m)+2s/3-2R+O(1)=f+B(k)+O(1).
$$
This completes (8a). Both the upper and lower bounds use the same coefficient for the square-root cost. Counting only the number of points of a nearly full subtable would miss this term.

## 7. Frequencies of the correction

For each integer $h\ge2$ the natural density of $k$ with $B(k)\ge h$ exists. As $h\to\infty$ it is
$$
                       \tfrac54\,2^{-h}+O(3^{-h}).                \tag{12}
$$
This coefficient concerns $B$ itself. The bounded errors in (8a) imply only comparability to $2^{-h}$ for the upper and lower densities of the corresponding events $U(k)-f\ge h$ and $L(k)-f\ge h$.

Indeed every competitive $M$ satisfies $|M-m|+\sqrt{\Delta(M)}=O(\log k)$ by §6. Competition with $\Delta(M)>0$ requires $m=M-1/2+O((\log k)^2/M)$, which occurs for $O((\log M)^2)$ integers $k$ per $M$ and hence on a set of density zero. The same exceptional set covers replacing $\Delta(M)=0$ by $m\le M-1/2$, since the exact boundary is $\sqrt{M^2-M+1}$. Outside it the event asks whether, for some prime $\ell$ and some $j\ge1$,
$$
       \ell^{h+j}\mid M,\qquad
                   M-\tfrac32 j\le m\le M-\tfrac12 .               \tag{13}
$$
The union over any finite set of pairs $(\ell,j)$ is periodic in the real variable $m$, with finitely many interval endpoints per period. Its natural frequency in $k$ is its length fraction. For a fixed period $P$, count using $k=3m^2/2$ on the translated intervals. The linear weight $3m$ changes by at most $3P$ within a period and rounding costs a bounded number of points there, both negligible after summing over periods.

For passage to the infinite union the contribution of any collection of pairs has upper density at most a constant times $\sum_{\ell,j} j/\ell^{h+j}$ over that collection. For a dyadic range $K\le k\le2K$ use $M\le3\sqrt K$ for large $K$, since $j\le\log M$. There are at most $3\sqrt K/\ell^{h+j}$ multiples and $O(j\sqrt K)$ possible integers $k$ per multiple. The series converges, giving the density claim and $O(3^{-h})$ for all odd primes together.

For the prime two, combine the nested windows at each $M$ using its **exact** valuation $h+j$. Its integer frequency is $2^{-h-j-1}$. For $1\le j\le2^h$ the windows about different such multiples are disjoint, since their centres $M$ are spaced by at least $2^{h+1}$. The longer windows cost $O(3^{-h})$ by the same tail bound. Thus the main term is
$$
                \sum_{j\ge1} (\tfrac32j-\tfrac12)2^{-h-j-1}
                           =\tfrac54\,2^{-h}.
$$
The order of limits is first $k$-density at fixed $h$, then $h\to\infty$.

[Checks](check_group_maximum.py) test small triple products and nonnormal cosets, integer choices on 188,861 windows near the edge budget, explicit two-coset incidences in cyclic examples, exact rational priority integrals and 288 random outside systems. Finite threshold counts are illustrative, with no density inference made from the data.
