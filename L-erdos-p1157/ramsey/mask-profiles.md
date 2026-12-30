# Selection density on each part of a transported mask

[PROOF, provisional hand proof] The input is the reverse transition in [one-way masks §1](one-way-masks.md). All densities have full denominators. In particular the density of a selected set of targets is not conditioned on available cells.

## 1. Conditional transition tables

Let $E\subset X\times Y\times Z$ be a partial Latin square with parts of size $n$. Independently sample a pivot $i$ from an arbitrary finite probability space. For events on $i,x,k,z$ use the subprobability measure
$$
      \int L\,d\lambda=\mathbb E_i n^{-2}
                         \sum_{(x,k,z)\in E} L(i,x,k,z).
$$
Use a bit $D(i,k)$ and three classes $-,+,0$ on each of $(i,x)$ and $(i,z)$. Suppose that on $D=1$ all but $o(1)$ mass has one of the transitions
$$
                      --,\quad +0,\quad 0+,\quad 00.               \tag{1}
$$
This formulation allows a sequence of shrinking groups of pivots, with the errors measured in the new pivot law. There is no uniform cut assumption in this first statement.

After passage to a subsequence take simultaneous slowly refined conditional means of $D$ and the six class indicators. Denote their values by
$$
        P(i,k),\qquad \alpha(i,x)=(q,a-q,1-a),\qquad
                            \beta(i,z)=(r,b-r,1-b).
$$
Each true array differs from its profile by $o(1)$ in the cut norm on the two indicated variables. The following hold in the measure $\lambda$:
$$
 \int P|q-r|\,d\lambda=o(1),\qquad
 \int \sum_{s,t}\left(P C_{st}-\alpha_s\beta_t\right)_+
                   \,d\lambda=o(1),                              \tag{2}
$$
where
$$
 C=\begin{pmatrix}
       q & 0 & 0\\
       0 & 0 & a-q\\
       0 & b-r & 1-a-b+q
    \end{pmatrix}.
$$
The integral of the negative part of every entry of $PC$ is $o(1)$ as well. In particular
$$
       \int q(P-r)_+\,d\lambda=o(1).                              \tag{3}
$$
The coordinates $x,k,z$ here are a single actual cell. They need not be independent.

**Proof.** Partition the four axes, treating the pivot and target copies separately. At level $j$ refine the preceding partitions until every array has rectangle error at most $2^{-j}$ against its conditional means. Splitting on a violating rectangle increases the sum of the seven energies by at least $4^{-j}$, and that sum is bounded by seven. The partition sizes are bounded at each fixed level. Extract limits of these energies and take a diagonal level growing slowly so that its energy tends to the limit of the fixed-level limits. By nesting, each of the resulting profiles is approximated in $L^1$ by its fixed-level version in the iterated limit, first in order and then in level. The same applies in $\lambda$, since every two-coordinate marginal with the pivot is dominated by the product law.

For fixed bounded tests $A(i)B(x)T(k)V(z)$, one may replace any **two** class or selection factors on different nonpivot axes by their profiles, with $o(1)$ total error, uniformly for tests bounded by one. For example, for $D(i,k)$ and a row class $L(i,x)$ collapse $z$ first. The kernel
$$
       B(x) T(k)\sum_z E(x,k,z)V(z)
$$
is bounded by one. For fixed $x$, test $D-P$ against the pivot factor $A(i)L(i,x)$ and the displayed kernel in $k$. Next at fixed $k$ test the row error against $A(i)P(i,k)$ and this kernel in $x$. Signed tests cost at most four times the indicator cut norm. For a row class and a symbol class collapse $k$ instead. This is the step requiring Latin uniqueness.

For each allowed transition the selected mass against such a test is determined by the selected margins. The $--$ entry is the selected minus row and also the selected minus column. The $+0$ and $0+$ entries are the selected plus row and plus column. Subtract these three entries from the selected total for $00$, paying at most a constant times the forbidden mass. Thus the selected entries have the same tests as $PC$ up to $o(1)$. Unrestricted entries have the tests of $\alpha_s\beta_t$. Nonnegativity of the selected and unselected tables proves (2) against every fixed-level union of boxes, by summing a bounded number of errors. To take signs of the profile differences, first take signs at a fixed coarse level. All expressions are Lipschitz on the unit cubes and the integrated approximation error tends to zero in the iterated limit. This proves the integral statements. In particular there was no replacement of a product of **three** arbitrary fine factors by three profiles. Such a replacement would generally be false.

## 2. A local upper bound in the half regime

Now take $i$ uniform on the labels, $Q_i,R_i$ the two minus masks, and $a,b$ the profiles of $F(x,i),H(i,z)$ in [one-way masks](one-way-masks.md). Assume the three half cuts, with $N=o(n^3)$ as there. Then $a,b=1/2+o_{L^1}(1)$ by the cuts on each fixed coarse level and the energy approximation. In particular $0\le q,r\le1/2$ up to $o(1)$ in mean. In this application (2) implies
$$
 \begin{split}
 \mathbb E_{i,k,x} q(i,x)\big(P(i,k)-q(i,x)\big)_+ &=o(1),\\
 \mathbb E_{i,k,z} r(i,z)\big(P(i,k)-r(i,z)\big)_+ &=o(1),\\
 \mathbb E_{i,k}(P(i,k)-1/2)_+ &=o(1).
 \end{split}                                                       \tag{4}
$$
Here the three averages are genuine product averages.

Indeed $q(P-q)_+\le q(P-r)_++P|q-r|$ by distinguishing $P>q$ and $P\le q$. Integrate (2)–(3) and remove the remaining domain mask $F(x,k)$ at factor $1/2$. This uses the cut for each fixed $i$, approximating the two-variable continuous function on the unit square by a bounded step function at any fixed accuracy. The proof for $r$ uses the other minus margin. The $+0$ entry gives $(a-q)(P+b-1)_+$ of negligible integral. Replace $a,b$ by $1/2$ and add the minus inequality to get the last line after removing the domain mask. This last cap is also a consequence of the earlier comparison parity argument.

In particular, on **any** sequence of measurable pivot sets $I$ and target sets $K$, if a fixed $\eta>0$ of the row mass at each $i\in I$ has profile $q$ between $\eta$ and $u$ for a fixed $u>0$, then
$$
     \mathbb E_{i,k}1_I(i)1_K(k)D(i,k)
                  \le u\,\Pr(I)\Pr(K)+o(1).                       \tag{5}
$$
Use (4) and cut approximation, without conditioning on small rectangles. This is stronger than the bound of the total outgoing degree by the full minus size in regimes where a selected rectangle is small and the positive profiles are low. It is not a bound on the individual entries of the binary selector.

## 3. Sizes and levels

Discard a vanishing fraction of pivots to make all the per-pivot nonnegative errors in (2) and (4) uniformly vanishing, and likewise the errors in replacing $a,b$ by $1/2$. The full means of $q(i,\cdot),r(i,\cdot),P(i,\cdot)$ agree up to vanishing errors with the actual minus sizes and selected degree by the respective cut estimates and a further such deletion.

Along any sequence of remaining pivots take convergent subsequences of the empirical laws of $q(i,x),r(i,z),P(i,k)$ on their separate axes. Denote by $d>0$ the limiting mean selection, if positive, by $s$ the mass of its limiting law on $(0,1]$, and by $p_*$ its essential supremum. The two minus laws then coincide and are supported on **at most** $\lfloor 1/s\rfloor$ points. Each atom has mass at least $s$. Each positive atom value $v$ satisfies
$$
                      d/s\le p_*\le v\le1/2.                      \tag{6}
$$
In particular $s\ge 2d$, and every positive level carries minus mass at least $d$ in the full denominator.

For the proof take an interval $B$ whose endpoints are continuity points for both minus laws. Its row and symbol sets are $U=\{q\in B\},V=\{r\in B\}$. By (2), selected with weight $P$, the mismatch of these memberships on $E$ has vanishing normalized count. Discard values near the endpoints first. By the two cuts their masses under the weighted edge measure are $d\,|U|/(2n)+o(1)$ and $d\,|V|/(2n)+o(1)$. Thus the two laws coincide. For any positive continuity point $\xi$ of the selection law, use instead all $k$ with $P(i,k)>\xi$. The unweighted mismatch still vanishes at this fixed threshold. If the limiting common interval mass is $p$ and the limiting fraction of these targets is $s_\xi$, their internal edge mass is $p s_\xi/2+o(1)$ but is at most $p^2/2+o(1)$ by the $G$ cut. Let $\xi$ decrease to zero. Thus $p=0$ or $p\ge s$, proving the support assertion by taking disjoint small intervals around distinct support points. The product averages in (4) now give (6), by weak convergence of the separate laws. The interval argument also applies with half-infinite intervals at the ends.

For example, if the limiting full minus size is $\mu>0$, the number of positive levels is at most $\lfloor\mu/d\rfloor$. For $d>\mu/2$ there is exactly one positive level, of mass $p$ and value $\mu/p$, with at most one further level at zero. When $s>1/2$ both profiles concentrate at $\mu$ and every target rectangle has the corresponding cap in the sense of (4)–(5). These statements do not assert that the original zero-one minus masks are determined by their profiles.
