# Repeated arrays on the same rectangle of triangles

[JOINT CONSEQUENCE, provisional hand proof] The two tests of [sublist centres (10)](sublist-centres.md) work on a common grid. We derive a counting statement on that grid without the small input product hypothesis. The basic issue is to retain two simultaneous repetitions. Large separate fourth moments do not suffice. The argument below clips a sequence of projections before taking the product of two tests, and applies the activation lemma of [activated bands §§2,4](activated-bands.md) to tensor products.

## 1. Statement

Use the half regime, $N=o(n^3)$, $K_\sigma=o(1)$ for either one sign, and the notation of [sublist centres §§1,5](sublist-centres.md). Fix $0<k\le1$, $0\le\beta<(k/2.82)^2$ and $C_0>0$. Use any list $\mathcal L$ of distinct triangles with
$$
              Q_\tau\ge k,\qquad m_{\mathcal L}\le C_0 v_*^\beta .
$$
No lower bound on $|\mathcal L|$ is required unless explicitly stated. At fixed $b$, the list is a set of positions $(s,t)$ of a single grid. On this grid keep two partial Latin tables
$$
                  A(s,t)=T_s t=a,\qquad
                  C(s,t)=P_s T_b t=c.                             \tag{1}
$$
Indeed $t\mapsto r=T_b t$ is injective, and the two cells with label $s$ give both Latin properties. The multiplicity of the **pair** of entries $(a,c)$ is $m_{\mathcal L}(a,b,c)$.

For a real matrix $P$ put $\ell(P)=\sigma_1(P/n)$ and $\mathcal H_P(j)=\sum_{i\le j}\sigma_i(P/n)^2$. Choose a scale $1\le d=d_n\le n$ tending to infinity such that for some fixed $L$ one of the following holds, allowing the choice to vary with $n$.

* The sign $g$ can be written as $g_0+g_1$ with normalized Frobenius norm $\|g_0\|_2=o(1)$ and $\ell(g_1)\le L/\sqrt d$.
* Both $f$ and $h$ admit such decompositions with the same $d,L$.

One automatic choice, rounded down, is
$$
                d=\max\{\ell(g)^{-2},\ \max(\ell(f),\ell(h))^{-2}\}.
                                                                    \tag{2}
$$
The signs have normalized squared Frobenius norm one and vanishing normalized operator norm by cut counting. Another choice is any $d$ with $\min(\mathcal H_g(d),\max(\mathcal H_f(d),\mathcal H_h(d)))=o(1)$ by removing the leading $d$ singular terms in the applicable matrices.

An ordered rectangle consists of $(s,t),(s,t'),(s',t),(s',t')$ in the list at the same $b$. We use only rectangles with four distinct entries in each table. For each of the two axes separately, choose either table to impose the following extra condition at the first corner.

* On changing $t$ to $t'$, the entry of the chosen table at $(s,t)$ must occur somewhere in its column $t'$.
* On changing $s$ to $s'$, the entry of the chosen table at $(s,t)$ must occur somewhere in its row $s'$.

Use the current list at $b$ for these conditions. Thus one may activate both directions in the first table, both in the second, or one in each. Fix one of the four choices. Write $a_U(\mathbf u)$ for the number of ordered rectangles satisfying both conditions with ordered entries $\mathbf u$ in table $U$ ($U=A,C$), always fixing $b$. Write $\lambda_U(R)$ for the ordered entry tuple of a rectangle $R$.

**Conclusion.** For every fixed $\delta>0$ there is $\eta>0$ such that outside $o(n)$ values of $b$, every subgrid of the list at $b$ with at least $\delta n^2$ positions has at least $\eta n^4$ such rectangles with
$$
       \boxed{\quad a_A(\lambda_A(R))\ge\eta d,\qquad
                       a_C(\lambda_C(R))\ge\eta d.\quad}           \tag{3}
$$
Both counts and all the extra conditions are internal to that subgrid. The rectangle $R$ is the same in (3). Its two sets of partners may differ. If the list has $\Omega(n^3)$ occurrences, summing over $b$ gives $\Omega(n^5)$ choices of the common rectangle with $\Omega(d)$ choices on each side.

In particular, on the full list and at its own $b$, almost every occurrence is a specified corner of many such rectangles in the following sense. For any $\epsilon_n\downarrow0$, only $o(n^3)$ occurrences have fewer than $\epsilon_n n^2$ such rectangles at that corner with both counts at least $\epsilon_n d$. Otherwise take the contrary positions themselves as subgrids, giving a contradiction by (3) and monotonicity on enlarging the grids. This holds simultaneously for all fixed corner roles and all four conventions for the extra conditions, with different rectangles allowed.

## 2. Two tests of the same column product

Let $T(a,z)$ and $S(c,p)$ be the real tests of [sublist centres (10)](sublist-centres.md), with lower score $h_0/2>0$. At fixed $b$ define
$$
 \begin{split}
      P(s,p)&=\tfrac{\sigma}{2}1_{A_b}(p)(f(p,s)-h(s,P_b p)),\\
      Q(t,p)&=g(p,t),\\
      U(a,p)&=1_{A_b}(p)T(a,P_b p),\qquad V(c,p)=S(c,p).
 \end{split}
$$
Here $Q$ is a matrix, distinct from the scalar score $Q_\tau$. All matrices are bounded by one. The scale hypothesis gives **one** of $P,Q$ as a matrix of norm $\ell\le L/\sqrt d$ plus a vanishing normalized Frobenius error uniformly in $b$, since restriction and partial injection are contractions on the full spaces.

For $B=U,V$ write $e_B=A,C$ respectively and
$$
        F_B(s,t)=\mathbb E_p P(s,p)Q(t,p)B(e_B(s,t),p).
$$
Except on $o(n^3)$ occurrences, both $F_U,F_V$ are at least $h=h_0/3$. Indeed the difference from each score is the pairing with $(f(p,s)+h(s,P_b p))/2$ on the matching. For $T$ fix $a,b$ and use the cuts of the two signs after optimizing arbitrary weights on $s$. For $S$ fix $b,c$ and use the same cuts. Each $(a,b,s)$ and each $(b,c,s)$ determines at most one occurrence. This proves negligible absolute mean for the two errors. The use of $h$ for the scalar lower bound below will not involve the shadow sign.

By Markov we may exclude $o(n)$ values of $b$ so that on the rest the exceptional positions are $o(n^2)$ uniformly. For a subgrid as in §1 retain just the positions with both lower bounds. Its size is at least $\delta n^2/2$ for large orders. Denote it by $D$.

## 3. Bounded modification of both tests

We use a finite estimate from [matching scales (6)](../matching-scales.md). For any rank at most $q$ matrix $B_0$ of normalized Frobenius norm at most one,
$$
             n^{-2}\sum_{(s,t)\in D}|F_{B_0}(s,t)|
                         \le L\sqrt{q/d}+o(1),                    \tag{4}
$$
where either entry table may be used. To check this choose cell signs realizing the absolute values and take $P$ to be the small-operator factor, exchanging the axes if necessary. Its error part costs $o(1)$ by Cauchy over positions and probes, since $|Q|\le1$ and each entry appears at most $n$ times. At fixed $t$ the injection $s\mapsto e_B(s,t)$ takes $B_0$ to a matrix of rank at most $q$ and normalized Frobenius norm at most one, even after row signs and clipping to defined rows. Multiplying its columns by the bounded $Q(t,p)$ does not increase either bound. Pairing against the small-operator part of $P$ costs at most $L\sqrt{q/d}$ by the nuclear norm estimate. This proves (4), with a uniform error.

For each fixed target $0<\zeta<1$ we can replace both $U,V$ by matrices $\widetilde U,\widetilde V$ satisfying, for $B=U,V$,
$$
 \begin{gathered}
   |\widetilde B|\le M,\qquad
   \widetilde B=B_*+E_B,\qquad
   \ell(B_*)\le1/\sqrt{\theta d},\quad \|E_B\|_2\le\zeta,\\
     n^{-2}\sum_D |F_{\widetilde B}-F_B|\le\delta h/32.           \tag{5}
 \end{gathered}
$$
Here $M$ depends only on $\delta,h$, and $\theta>0$ may also depend on $L,\zeta$. In particular the entry bound is independent of the target error. The letter $E_B$ here is a matrix error, unrelated to the host.

Begin at the original bounded matrix. At each step take its part with singular values above $1/\sqrt{\theta d}$ in probability scaling. If this part has normalized Frobenius norm at most $\zeta$, stop and use that part as $E_B$. Otherwise remove that part and clip the residual entries to $[-M,M]$. Each such step decreases the squared norm by at least $\zeta^2$. There are at most $\zeta^{-2}$ removals, each of rank at most $\theta d$ since the squared norm never exceeds one. By (4) their total cost in the last line of (5) is at most $\zeta^{-2}L\sqrt\theta+o(1)$.

For an entry $x$ before clipping, the absolute change is at most $(x^2-M^2)_+/(2M)$. Thus the **sum** of the normalized $L^1$ changes from all clippings is at most $1/(2M)$ by telescoping the energy losses. The same bound applies to their total score cost by $|P|,|Q|\le1$ and the entry load at most $n$. Choose $M$ first with $1/(2M)<\delta h/100$, then $\theta$ with $\zeta^{-2}L\sqrt\theta<\delta h/100$. This proves (5). In particular large entries in two unbounded projections never have to be multiplied.

Retain the positions $D'$ of $D$ where both modified scores are at least $h/2$. By (5) there are at least $\delta n^2/4$ of them. All further counts may use $D'$.


## 4. A single rectangle integral

Let $j=(p,p')$ be an independent uniform pair of probes. Multiply the two modified scores at a position in $D'$, and put
$$
 B_{st}(j)=\widetilde U(A(s,t),p)\widetilde V(C(s,t),p'),
 \quad G_s(j)=P(s,p)P(s,p'),\qquad H_t(j)=Q(t,p)Q(t,p').
$$
Extend $B_{st}$ by zero off $D'$. Thus
$$
       \mathbb E_{s,t,j}G_s(j)H_t(j)B_{st}(j)\ge\delta h^2/16 .
$$
Use Cauchy over $s,j$ to remove $G_s$, then over $t,t',j$ to remove $H_tH_{t'}$. With rectangle measure $n^{-4}$ per ordered rectangle in $D'$ and
$q_B(\mathbf x)=\mathbb E_p\prod_{i=1}^4\widetilde B(x_i,p)$, this gives
$$
       \int_{\rm rect}|q_U(\lambda_A(R))q_V(\lambda_C(R))|
                                        \ \ge\ (\delta h^2/16)^4 . \tag{6}
$$
In fact the signed integral has the same lower bound. The two independent probes factor only after the four positions have been fixed.

Here is why one may impose both extra conditions in §1 while retaining a lower bound $\kappa>0$ depending only on $\delta,h,M$. Apply [activated bands §§2,4](activated-bands.md) with the following lists. At fixed $s,s'$ take the common columns $t$ with vectors $B_{st}B_{s't}$ in $L^2(j)$. At fixed $t,t'$ take the common rows $s$ with vectors $B_{st}B_{st'}$. Their norms are at most $M^4$. Both pair inner products give exactly the same signed integrand. The directed relation for the first lists requires that the entry in the chosen table at $(s,t)$ occurs in column $t'$. For any dense sublists the required relation has positive density by the triangle removal argument in activated bands §2 on this chosen Latin table. In detail fix $s'$ and take the retained positions $(s,t)$ at $s'$. They supply edge-disjoint triangles on the row, column and entry parts. For a positive fraction of $s'$ there are $\Omega(n^2)$ of them, so there are $\Omega(n^3)$ graph triangles on each such choice. A graph triangle gives the retained position yielding its entry at row $s$, another retained position in row $s$ at column $t'$ and the required incidence of the entry with $t'$. The second list relation has the transposed proof using its own chosen table.

The absolute Gram comparison in activated bands (4)–(5) now inserts the first condition in (6). In the second lists the inserted condition restricts the **first** row alone, at fixed $t,t'$. The integral of the squared inner product between the restricted and full lists stays positive by Cauchy. It is the inner product of their averages of tensor squares with denominator $n$ per list, in the direct sum with probability weights on $t,t'$. Since the full vector norm there is bounded, the restricted vector has norm bounded below. Thus the integral of the squared inner product with both rows restricted stays positive, and so does the integral of the absolute inner product by boundedness. Apply the same Gram comparison to these restricted lists with the second relation. Discarding the redundant restriction on the other row gives
$$
   \int_{\rm conditioned}|q_U(\lambda_A(R))q_V(\lambda_C(R))|
                                                   \ge\kappa .    \tag{7}
$$
The lower constant is uniform by the subsequence form of the comparison. The proof does not involve $\zeta,\theta,d$ or use the second line of (5) after (6). Only the fixed bound $M$, the input lower bound in (6), and the universal relation estimate for Latin tables enter. This order of dependence is essential.

## 5. Retaining both multiplicities

For the selected conditions count ordered rectangles in $D'$ for now, including repetitions. For a fixed last three entries $\mathbf y$ in either table let
$$
 q_B^*(x,\mathbf y)=\mathbb E_p B_*(x,p)\prod_{i=1}^3\widetilde B(y_i,p).
$$
By (5),
$$
               \mathbb E_x |q_B^*(x,\mathbf y)|^2
                                 \le M^6/(\theta d).
$$
The rectangle integral of $|q_B-q_B^*|$ is at most $\zeta M^3$. Indeed the first entry has marginal bounded by the uniform law with full rectangle denominators, since each entry occurs at most $n$ times and each position has at most $n^2$ rectangle completions. Thus average the absolute value of the error matrix in (5).

On rectangles with $a_A(\lambda_A)<\alpha d$ the integral in (7) costs at most
$$
 M^7(\zeta+\sqrt{\alpha/\theta}) .                                 \tag{8}
$$
Bound $|q_V|$ by $M^4$ and pay the above error in $q_U$. For the remaining term use Cauchy in rectangle measure. Its second moment is at most $\alpha d$ times the uniform mean square of $q_U^*$ on four independent entries, by definition of the multiplicity threshold. This proves (8) and the symmetric bound for $C$. Choose $\zeta$ with $2M^7\zeta<\kappa/8$ before choosing $\theta$ in §3. Next take $\alpha>0$ with $2M^7\sqrt{\alpha/\theta}<\kappa/8$. Thus a positive mass of rectangles meets both thresholds simultaneously.

Deleting repeated entries from either array costs $O(n^3)$ rectangles in total. Indeed a coincidence of adjacent entries forces a repeated axis. A diagonal equality determines the fourth coordinate from the other three by the Latin property. Where either surviving multiplicity falls below half its former value, its total surviving count over those tuples is at most the deleted count. Therefore one may require both multiplicities at least $\alpha d/2$ with four distinct entries in each table throughout. Boundedness of (7) by $M^8$ gives the asserted number of rectangles. Passing back to the original subgrid only enlarges the counts and preserves both conditions. This proves (3).

## 6. Distinguishing the two kinds of partners

At a fixed first corner $(s,t)$ the two entries $(a,c)$ specify an outer triple when $b$ is fixed. Each allowed pair of ordered entry tuples lifts to at most
$$
                         m_{\mathcal L}(a,b,c)
$$
rectangles on the grid, since one can choose the top left position in that many ways and the first table alone fixes $t',s'$ from the other entries in its top row and left column. More generally the same bound holds at any chosen corner with that corner's multiplicity. Thus a repeated first array in (3) has at least $\eta d/(C_0 v_*^\beta)$ distinct second arrays among its copies, and conversely. This is useful if $d/v_*^\beta$ grows. It is an upper bound on **common** partners. It gives no lower bound for them beyond the rectangle itself.

There is also a host coincidence along the column change at fixed $s$. In the matching of $s$, both arcs $r\to a$ and $r'\to a'$ for these positions have colour $b$, where $r'=T_b t'$ and $a'=T_s t'$. By [centre split §5 (7)](../centre-split.md) and skew on this matching,
$$
                        g(a,t')=g(r',c)
$$
except for $o(n^4)$ choices of $(b,s,t,t')$. Indeed the comparison gives $g(a,t')=-g(r,P_s r')$, then use skew at $s$. Thus the two column-change conditions coincide when tested in the host, up to $o(n^5)$ rectangles summed over $b$. We may enforce this equality at the original and partner rectangles in (3), after excluding another $o(n)$ values of $b$, by the same deletion argument as in §5. It does not give the second marked incidence when only the first was required. Nor is the corresponding assertion for a row change proved here.


## 7. A sharp distinction at the level of two Latin tables

[COUNTEREXAMPLE to a stronger abstract inference] Let $V$ be the vector space of binary strings of even length $2l\ge2$, of order $n$. On consecutive coordinate pairs take $L(x,y)=(y,x+y)$, so $L$ and $I+L$ are bijective. On the full grid use
$$
          A(s,t)=s+t,\qquad C(s,t)=s+Lt.
$$
Both tables are Latin and the ordered pair is a bijection. For $\chi_p(x)=(-1)^{p\cdot x}$ take the abstract matrices of §2 to be
$$
 P(s,p)=\chi_p(s),\qquad Q(t,p)=(\chi_p(t)+\chi_p(Lt))/2,\qquad
                   U(a,p)=\chi_p(a),\quad V(c,p)=\chi_p(c).
$$
Here $V(c,p)$ denotes the test, with no confusion with the ambient space. Orthogonality gives both scores $(1+1_{\{t=0\}})/2$ on every position, and $\ell(P)=1/\sqrt n$. The rectangle sign averages for both tables are exactly one. All four extra-condition conventions hold. Each array repeats $n$ times, since fixing the row and column differences and the top left entry leaves one free base row. These differences are recovered from either array and determine the differences in the other, so restriction to four distinct entries in both tables preserves these repetitions on every proper array satisfying that restriction. But a pair of entry arrays has exactly one lift, by injectivity at the first corner.

Thus even at scale $n$, two large tests with the same input factors, both Latin properties and both directional conditions cannot on their own force a second **common** copy. This example does not model the half-regime signs, the actual matchings, the score $Q_\tau$ or the centre hypothesis.

## 8. Checks

[DATA] [Finite checks](check_paired_arm_tables.py) used seed 1157414 on 447 grids, including two full examples of §7, their restrictions and grids obtained from partial Latin squares. The program checked 110,382 ordered rectangles, 7,152 combinations of the two conditions and a multiplicity threshold, and the bound on common lifts at each corner. The symbol and row lists are padded by zeros off the grid. It also checked the equality of the two host conditions on the 73 pairs having both the diamond comparison and the skew comparison out of 308 same-colour pairs. These boards were not assumed to be in the limiting regime.

The numerical clipping check used a small test cap of one, including an explicit eight-row sign matrix found with seed 1157415 on which a second removal is needed at normalized cutoff $1/2$. In total, 38 removals included 18 nontrivial clips. There were 12,446 residual second-moment comparisons. The projection calculations are floating point. The asymptotic arguments, including the use of the Gram insertion lemma, are hand proofs pending review.


## 9. Two host bits in the same row change

[JOINT CONSEQUENCE, provisional] A simultaneous use of the host is possible with a different uniformity in $b$. For any prescribed bits $i,j,l\in\{0,1\}$, any fixed $\delta>0$ and any $\eta_n\downarrow0$, outside $o(n)$ values of $b$ every subgrid with at least $\delta n^2$ positions has at least $\eta_n n^4$ rectangles with both multiplicities at least $\eta_n d$ and the old two conditions **replaced** by
$$
 \boxed{\quad F(A(s,t),s')=i,\qquad H(s',C(s,t))=j,\qquad
               G(A(s,t),t')=G(T_b t',C(s,t))=l .\quad}            \tag{9}
$$
In addition we may require either one of the following refinements, separately.

* The same first two bits $i,j$ hold with $t'$ in place of $t$.
* The same last bit $l$ on both sides of the equality holds with $s'$ in place of $s$.

All partners counted in the two multiplicities satisfy the chosen conditions. These are **host** bits. A positive incidence in (9) is not required to be a marked edge. For $l=1$, in the first refinement one may require the column change in one chosen table to be marked, as in §1. The equality for that bit still uses the host.

### 9.1. Row relation for arbitrary sublists

Take arbitrary sets $K_{b,t,t'}$ of rows $s$ present in both columns of the respective subgrids. Suppose $\sum_{b,t,t'}|K_{b,t,t'}|=\Omega(n^4)$. Then
$$
 \sum_{b,t,t'}\ \sum_{s,s'\in K_{b,t,t'}}
             1_{\{F(A(s,t),s')=i,\ H(s',C(s,t))=j\}}=\Omega(n^5). \tag{10}
$$
First keep just the $F$ test. At $t$ the two rows $T_s t,T_{s'}t$ are matched to $s,s'$. The two orders have complementary $F$ values apart from $o(n^3)$ triples $(t,s,s')$, each costing at most $n^2$ choices of $b,t'$. Thus either prescription on $F$ has positive mass by Cauchy on the list sizes. This includes arbitrary prior pruning of the lists.

To impose the second bit, **freeze $t,t'$ and allow $b$ to vary**. Use $r=T_b t$ instead of $b$. The matching at $t$ is an injection in both directions. Use the auxiliary partial Latin table
$$
                        (r,s)\longmapsto C(s,t)=P_s r
$$
restricted to $b=M_t r$ defined and $s\in K_{b,t,t'}$, where $M_t$ sends a row at $t$ to its label. The free test point is $s'$. Membership $s'\in K_{M_t r,t,t'}$ is a mask on $(r,s')$. The prescribed $F(T_s t,s')=i$ is a mask on $(s,s')$. Thus [moving glue §§1,3](moving-glue.md) applied to the $H$ shadow supplies either prescribed value of $H(s',P_s r)$. It is important that the first mask can encode the whole selected subgrid at $b$, and that the second does not use $r$. To verify the passage to the average, a failure would give a subsequence with the prescribed final mass tending to zero but the first mass bounded below. Choose $t,t'$ with first density bounded below and final density tending to zero, contradicting the moving-glue implication on that sequence. This proves (10).

### 9.2. Column relation and application

For arbitrary dense sublists of columns at fixed $(b,s,s')$ in the aggregate, either value $l$ of $G(A(s,t),t')$ occurs on positive pair mass. Indeed the two orders are complementary by the angle flip at $s$ with at most $o(n^3)$ bad $(s,t,t')$ and at most $n^2$ further choices each. The equality with $G(T_b t',C(s,t))$ then follows on all but $o(n^5)$ tuples by §6. One may instead use the marked relation at $l=1$ by the same removal argument as in §4 applied also over $b$.

Run §4 in the direct sum over all selected labels $b$ with denominator $n$ on this index. The lists now have three indices, member mass with denominator $n^4$ and pair mass with denominator $n^5$. The Gram comparison is unchanged, since it uses just the marginal domination and the implication for every positive-mass restriction on every subsequence. Use (10) as the first relation and §9.2's column relation second. The step restricting **both** members of the second lists then enforces the two row bits at both columns. Reversing the order gives the second refinement. One may include both host equalities of the last bit directly in the corresponding relation, paying the same total exceptional bound. From (7) onwards average over $b$ with the tuple counts taken separately at each $b$.

For the quantifier at the start of §9 suppose a positive fraction of labels have a bad subgrid at threshold $\eta_n$ on a subsequence. Select one such subgrid at each of these labels, ignoring the $o(n)$ exceptions in §2. Keep the other grids empty. There is now a fixed positive lower bound in the averaged (6). In §3 choose $M$ as before, and the target $\zeta$ small enough for the resulting aggregate insertion bound, which can depend on that positive fraction. The averaged proof gives $\Omega(n^5)$ rectangles meeting both counts at some fixed positive multiple of $d$, contradicting the choice of grids. Equivalently, for any fixed tolerated fraction of exceptional labels there is a fixed lower constant depending on that fraction and $\delta$. Unlike §1 we do not claim a single fixed lower constant valid outside $o(n)$ labels for (9). The moving-glue step used $b$ as a free variable.

In particular, on any positive-mass list the common rectangles with any one of these prescriptions have total count $\Omega(n^5)$ and both multiplicities $\Omega(d)$ on this many rectangles. This follows by the same aggregate proof on the list, retaining labels of fixed positive grid density. The specified-corner statement at vanishing thresholds from §1 works with (9) as well, by applying this last assertion to a putative positive mass of bad positions.


## 10. A realization of the grid and the role of the angle hypothesis

The Latin part of the example in §7 can be realized at a genuine matching of a partial Latin square. Write $q$ for the group order and use part size $n=2q$. Take disjoint row copies $x_a,r_t$, disjoint symbol copies $z_t,w_c$, and labels $s$ from the group together with $b$ outside the group. Pad unused labels. Take exactly the cells
$$
      (x_{s+t},s,z_t),\qquad (r_t,s,w_{s+Lt}),\qquad
                   (r_t,b,z_t)
$$
over all $s,t$, counting the middle-label cells just once. Pair uniqueness follows from disjoint copies and the Latin properties. There are $2q^2+q$ cells, so the raw density tends to $1/2$. All positions $(s,t)$ at $b$ give the triangles of (1). The three outer pairs are holes, and the full multiplicity at each of these outer triples is one. On $p=r_u$ both $G(x_{s+t},z_u)$ and $G(r_u,w_{s+Lt})$ are one. Thus $Q_\tau=1$ throughout the grid.

This realization fails the few-configuration hypothesis. For each nonzero group element $v$, rows $x_a,x_{a+v}$ and labels $s,s+v$ support a two-symbol rectangle on six vertices, giving $q^2(q-1)/4$ distinct four-cell sets already. Also the first two bits in (9) are always one on this grid. The abstract character tests of §7 are not asserted to be its shadow signs. This example separates the consequences of Latin uniqueness and raw density from those of cut discrepancy and the actual angle identities.


[DATA] [Host checks](check_host_rows.py), seed 1157416, checked the change of variables in (10) on 2,284 frozen column pairs, including 1,697 with several middle labels. There were 71,280 restricted Latin positions and 439,278 ordered row tests including repetitions. The 302,688 defective row comparisons were charged in the direct finite count. All eight patterns were seen among the tested nondegenerate positions before imposing additional conditions. The explicit systems of §10 at $q=4,16,64$ gave 12, 960 and 64,512 distinct designated four-cell sets. These examples verify the obstruction to an inference from the two Latin arrays alone. They do not test the asymptotic removal implication.

