# Expansion of a separated product chart at successive precisions

[PROOF, provisional hand proof] This is a relative version of [polynomial tolerance](polynomial-tolerance.md). The bound is uniform on every positive-area rectangle of actual cells in the full denominator. It also compares matches at two distances on auxiliary coordinate sets. Only the fine-scale cells in §1 must be real. Coarser hits need not be real.

## 1. Statement on arbitrary boxes

Let $E$ be partial Latin of order $n$ with $N=O(n^2)$ unordered four-sets spanning at most seven vertices. Fix any three internally one-separated lists $X,Z,Y$ in a group with bi-invariant metric. They can depend on the order. For $r$ in $[0,1/2)$ put
$$
      M_r=\{(x,i,z):\operatorname{dist}(X_x Z_z,Y_i)\le r\},
         \qquad A_\epsilon=E\cap M_\epsilon .
$$
Each $M_r$ is partial Latin by separation. Take a fixed integer $m\ge1$ and define
$$
 p=1600m,\quad a=48(2p+1)\epsilon,\quad b=146\epsilon,\quad
 w=\epsilon+p(4a+2b),\qquad s=4w,\qquad
 R_m=w+2\sum_{j=0}^{m-1} 3^j s=(4\cdot 3^m-3)w .                  \tag{1}
$$
Assume $\epsilon>0$ and $s 3^{m-1}\le1/16$, so $R_m<1/4$. For **any** subsets of the three axes with product box $P$, uniformly,
$$
                         2^m |A_\epsilon\cap P|
                                      \le |M_{R_m}\cap P|+o(n^2). \tag{2}
$$
Consequently the enlargement inside each such box supplies at least $(2^m-1)|A_\epsilon\cap P|-o(n^2)$ triples outside $A_\epsilon$. This conclusion counts new metric matches, not new edges of $E$. Boxes can be replaced by products of three nonnegative unit-bounded weights by integrating level sets. One also has
$$
         \sum_x\left(2^m\,|A_\epsilon(x;I,Z_0)|
                          -|M_{R_m}(x;I,Z_0)|\right)_+=o(n^2)      \tag{3}
$$
for arbitrary sets $I,Z_0$ of labels and symbols, since the positive set of rows can itself be used in (2). Here $A(x;I,Z_0)$ denotes the cells at row $x$ with the other two vertices restricted as indicated. The same holds for any choice of distinguished axis.

In particular, for any two subsets $U,V$ of different axes of sizes bounded below by positive multiples of $n$, at most a $2^{-m}+o(1)$ fraction of their pairs can come from $A_\epsilon$. The constant in front is independent of those positive multiples. The $o(1)$ need not be uniform as they tend to zero. At tolerance $1/b_0$, take the largest fixed $m$ allowed by (1). This gives $O(b_0^{-\log_3 2}(1+\log b_0)^{2\log_3 2})$ in the order limit, also for the supremum of rectangle densities at each fixed positive area. It is not enough just to apply the ambient-density bound to the restriction, which would lose the reciprocal area.

## 2. A shift with no possible gap

Start with any positive-density subtable $A\subseteq A_\epsilon$, of density bounded below by $\gamma>0$. Form $R,B$ with the normalizing left translation, the row density and the covers of [polynomial tolerance §2](polynomial-tolerance.md), using $\gamma$ in the constants of those covers. All rows in $R$ have degree at least $\gamma n/2$ in $A$. For any $T\subset R$ with $|T|\gg n$, write $D=T^{-1}T$. For sufficiently large $n$, every $u$ with
$$
                    4w\le u\le1/16
$$
admits some $g\in D^{1600}$ with $u<\|g\|\le2u$. Otherwise use the construction of [polynomial tolerance §5](polynomial-tolerance.md) at that $u$ with this $T$. In particular the cover radius $a$ is smaller than $u/2$, and the cell error $6\epsilon$ is at most $u$. That construction uses the original row degrees and the gap only, not an empirical hitting assertion. It gives $\omega(n^2)$ actual four-sets, a contradiction. This is uniform in $T$ at any fixed lower bound on $|T|/n$, by taking a contrary sequence.

Here is a form allowing separate probes. Let $L,Z'$ be one-separated sets of group elements, each of size comparable to $n$. Suppose
$$
       L B^{2p}\text{ has an }O(n)\text{-point cover of radius }a,
       \qquad R Z'\text{ has an }O(n)\text{-point cover of radius }b. \tag{4}
$$
Let $Y'$ be any finite one-separated set, with no bound needed on its cardinality. For $q\ge0$ define
$$
          F_q(l)=\Pr_{z\in Z'}(\operatorname{dist}(lz,Y')\le q)
                                   \qquad(l\in L).
$$
For $0\le q\le\epsilon$ we have
$$
          \mathbb E_{l\in L}
             \left(2^m F_q(l)-F_{q+R_m-\epsilon}(l)\right)_+=o(1). \tag{5}
$$
Neither the two probe lists nor their target $Y'$ need be coordinate lists from $E$. The role of the original chart is to prevent a gap in $D^{1600}$.

To see (5), take any fixed accuracy $\zeta>0$. In the sample argument of polynomial tolerance §3 use $L$ as the set of averaging rows and $Z'$ for the samples. The candidates $t$ still range over $R$. Replace $q_0=\epsilon$ by $q$, and the per-net comparison loss by $\zeta/(2p)$. The two needed covers are exactly (4). The pointwise passage to and from net centres costs only the prescribed changes in radius and the absolute empirical errors at those centres. Accordingly the positive part of each difference in (6) there, before averaging over the rows, has mean at most $\zeta/(2p)$. Taking the sample size sufficiently large gives $T$ of size $\gg_\zeta n$ and
$$
  \mathbb E_l\big(F_q(l)-F_{q+w-\epsilon}(l u)\big)_+\le\zeta
                                \qquad (u\in D^p),                 \tag{6}
$$
where the same formula defines $F$ at arguments outside $L$. This follows by adding positive losses over the $p$ steps. The list chosen for a step may depend on that step. No error estimate is needed for an individual row.

By the absence of gaps at $s,3s,\ldots,3^{m-1}s$, the subproduct argument of polynomial tolerance §4 supplies $2^m$ shifts $u$ of norms at most $R_m-w$, mutually separated by more than $s$. For disjointness one needs separation exceeding $2(q+w-\epsilon)$, ensured here by $s=4w$. More generally, for a larger $q$ replace the starting radius by
$$
                  s'=\max(4w,2(q+w-\epsilon))
$$
and require $3^{m-1}s'\le 1/16$. In this case the upper test radius in (5) must be replaced by $q+w-\epsilon+(3^m-1)s'$. In what follows we use $q=\epsilon$.

For each fixed $l,z$, two distinct shifted successes at the lower adjusted test radius $q+w-\epsilon$ would give labels at distance at most twice the upper test radius, strictly less than one. They would be the same label, contradicting separation of the shifts. Every success gives an unshifted hit at the upper radius. Thus the sum of all the shifted indicators is bounded by the single unshifted coarser indicator, pointwise. Combining with (6) gives an upper bound $2^m\zeta$ for the limsup of the mean positive excess. Let $\zeta$ decrease after taking the order limit.

## 3. Returning to the original box

Suppose (2) fails by at least $\nu n^2$ along a subsequence. By keeping only rows with positive excess at least $\nu n/2$, one retains total excess at least $\nu n^2/2$. Apply §2 to the fine actual cells in the restricted box. They have density at least $\gamma=\nu/2^{m+1}$. On passing to $R$ each row still has excess at least $\nu n/2$ on the original label and symbol sets of the box.

Use $L=R$ and the label coordinates of the box for $Y'$, with the same left normalization as $R$. For $Z'$ take the symbol coordinates in the box incident to at least $\kappa |R|$ of these rows by fine actual cells. Here $0<\kappa<\min(\gamma/4,\nu/2^{m+2})$ is fixed. The lost fine count is at most $\kappa |R|n$ and $|Z'|\gg n$ by the row degrees. Thus within $R\times Z'$ the excess is still at least $\nu |R|n/4$, even if the coarse count is charged in full. The first cover in (4) follows from the original cover on $B^{2p+1}$. For the second, select at most $n/(\kappa |R|)$ symbols with disjoint label sets, maximal by inclusion. Every symbol remaining is within $2\epsilon$ of $B^2$ times one of these representatives, giving radius $b$ as before.

Apply (5) at $q=\epsilon$. The fine match count there dominates the fine **actual** count, and the coarse count is exactly the number of unshifted pairs admitting a label of the box at radius $R_m$. This contradicts the retained excess and proves (2). The projection estimates follow because coarse matches are partial Latin.

## 4. A relative collision budget

Suppose there are at least $\delta |U||V|$ actual cells between sets $U,V$ as in §1. Put $m$ least with $2^m>2/\delta$ and take $b_1=64000(1600m)^2 3^{m-1}$. For sufficiently large orders, there are at least $\delta |U||V|/(2 b_1)$ disjoint sets of cells from this rectangle witnessing same-axis generator collisions at area at most $b_1$ in the sense of [local discretization §8](local-discretization.md). Indeed while the density relative to the rectangle is at least $\delta/2$, absence of such a witness supplies a separated free-group chart on its remaining cells with error at most $1/b_1$. The unused vertices can be left as free generators. Apply (2), and then delete the cells of one witness at each step. The argument works in any orientation by rearranging the product and using inversion.

[Scope] No such conclusion has been obtained here uniformly when a side of the rectangle has size $o(n)$. The estimate does not identify a fixed witness shape, nor does it turn the extra triples in (2) into actual witnesses of BES(7,4).

## 5. Multiplicative energy on a row set

Use the normalized $R$ extracted from any fixed positive-density mark in §2. For $r\in R$, $s\in R$, write $d(r,s)=r s^{-1}$. In particular the following applies to the *unrestricted* row-pair table, rather than a list of cells selected for one common column. For a product of four arbitrary subsets $P\subset R^4$ let
$$
     E_\lambda(P)=\#\{(r,s,y,t)\in P:
                  \operatorname{dist}(d(r,s),d(y,t))\le\lambda\}.
$$
Then
$$
                        2^m E_\epsilon(P)\le E_{R_m}(P)+o(n^3).   \tag{7}
$$
In (5) take $L$ to be the first subset, $Z'$ the inverses of the second, and $Y'$ the third subset times $t^{-1}$ for fixed $t$ in the fourth. The covers in (4) follow from $R B^{2p}\subset B^{2p+1}$ and $R R^{-1}\subset B^2$. The assertion is uniform in $t$, and even permits the third subset to depend on $t$. If any projection of the box is sublinear the corresponding tuple count is $o(n^3)$ by separation, so one may pass to subsequences with the required lower bounds on the probe sizes. Both the choice of $R$ and the tolerance are independent of the four subsets.

There is also a version with $4\epsilon$ in place of $\epsilon$ and $R_m+3\epsilon$ in place of $R_m$. Indeed $2(w+3\epsilon)<4w$ and the broadened upper radius is still less than $1/2$. This latter version detects the equalities forced by two cells on a common symbol and another pair with the very same two labels. Both row quotients are within $2\epsilon$ of the corresponding label quotient. For given four rows and a choice of first symbol, the two labels and the second symbol are forced by Latin uniqueness. Thus each contributing row tuple can account for at most $n$ such ordered pairs of paths.

Two consequences of (7) are as follows.

* Any cover of $RR^{-1}$ by balls of radius $\epsilon/2$ needs at least $(2^m-o(1))|R|$ balls. Assign each of the $|R|^2$ pairs to a covering ball and use Cauchy. The number of ordered collisions is at most $E_\epsilon(R^4)$ and $E_{R_m}(R^4)\le|R|^3$ by separation. Here $|R|\gg n$.
* For any fixed $k\ge3$, count $k$-tuples in $R^k$ for which a word $r_1 r_2^{-1} r_3^{e_3}\cdots r_k^{e_k}$, $e_j\in\{1,-1\}$, is within $\epsilon$ of a prescribed group element. Its count multiplied by $2^m$ is at most the count at radius $R_m$ plus $o(n^{k-1})$. Freeze $r_4,\ldots,r_k$ and move all factors except $r_1 r_2^{-1}$ to the target, obtaining a one-separated list as $r_3$ varies. Apply (5) as for (7). This works with separate restrictions on the letters and target depending on the frozen suffix. It does not cover repeated dependent variables.

All these inequalities use the same order of limits as (2). They apply to the free-group metrics of [local discretization §8](local-discretization.md) whenever the generators on each axis are one-separated. The existence of many approximate coincidences at the coarser scale is a necessary condition. It does not contradict a given inverse theorem on its own.

## 6. Checks

[DATA] [Finite checks](code/check_codex_chart_expansion.py) passed for 3,456 pointwise comparisons (1,658 positive comparisons, including hits at the identity), 576 row charges with empirical deficits retained, 192 energy identities and 48 Cauchy estimates. These are finite bookkeeping tests and do not test the asymptotic absence of gaps.
