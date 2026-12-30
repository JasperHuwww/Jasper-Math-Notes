# Centred row products and packets of matchings

[PROOF, local draft, unrefereed] 2026-12-29. A single square gives the growing-union estimate of [curve unions](curve-unions.md) under a weaker condition. It also gives a four-edge criterion on the original Latin square without a quotient. The proof uses real tests and normalized averages.

## 1. A nonnegative error with zero constant mode

Write $P:X\to L$ and $Q:J\to Y$ for bijections of sets of size $n$. Define the rectangle movement by the cell map
$$
          T(i,j)=(Qj,Pi).
$$
A letter of one Latin square gives $P=H_s$, $Q=H_s^{-1}$. A pair of letters of two squares gives $P=H_s$, $Q=(H'_t)^{-1}$. Here $Q$ is a map, unrelated to the hypothesis (Q). For arrays $f(i,j),v(y,l)$ of absolute value at most one put
$$
 A_{iI}(j)=f(i,j)f(I,j),\quad B_{lL'}(y)=v(y,l)v(y,L'),\qquad
 a_{iI}=\mathbb E_j A_{iI}(j),\quad d_{lL'}=\mathbb E_y B_{lL'}(y).
$$
Write $b(f)=\mathbb E_{i,I}a_{iI}^2$ for the fourth power of the normalized box norm. Define
$$
 \begin{split}
 Z_T(i,I)&=\mathbb E_j (A_{iI}(j)-a_{iI})(B_{Pi,PI}(Qj)-d_{Pi,PI}),\\
 D_T&=\mathbb E_{i,I}Z_T(i,I)^2 .
 \end{split}
$$
There are two exact identities,
$$
 b(f\cdot(v\circ T))=\mathbb E_{i,I}(a_{iI}d_{Pi,PI}+Z_T(i,I))^2 ,
 \qquad
 D_T=\langle U_f,(T^{\otimes2})^* V_v\rangle .
 \tag{1}
$$
Here $U_f(i,I,j,J)=(A_{iI}(j)-a_{iI})(A_{iI}(J)-a_{iI})$ and $V_v(y,Y',l,L')$ is the product of the two centred $B_{lL'}$ values at $y,Y'$. The star denotes pullback. Both functions are bounded by four and have mean zero in either one of the two tested variables, keeping the other three fixed. Their squared norms are at most one, since the conditional variances are at most one. These identities use only that $Q$ is bijective. The first is the expansion of a row-pair Gram entry and the second simply squares the centred inner product with an independent copy of the column.

Let $\nu$ be a probability law on such movements. Put
$$
 \xi(\nu)=\sup_{f,v}\mathbb E_\nu D_T .
$$
This number is nonnegative. It is at most the centred singular norm of the average rectangle move. It also suffices to control the bilinear form only between functions with the two indicated zero conditional means. If each move identifies fixed good sets on the two rectangle spaces of proportion $1-\delta$, and the centred singular norm there is $\rho$, then
$$
                     \xi(\nu)\le\rho+16\delta/(1-\delta).
 \tag{2}
$$
Indeed the good-set centred projections cost at most $\rho$ in full units, the two removed integrals are at most $4\delta$ each, and the bad contribution is at most $16\delta$.

## 2. Selecting movements

Suppose a nonnegative measure $\mu$ of mass $M$ is dominated by $\sum_j c_j\nu_j$ except for mass $\epsilon$, where the $c_j$ are nonnegative and $\nu_j$ are probability laws on the same pair of spaces. Labels may carry extra data and may repeat. Set $E_*=\epsilon+\sum_j c_j\xi(\nu_j)$. Nonnegativity **at every movement** gives $\int D_T\,d\mu\le E_*$, since $D_T\le1$ by Cauchy. By (1),
$$
 \left(\int b(f\cdot(v\circ T))\,d\mu\right)^{1/2}
 \le \sqrt{M\min(b(f),b(v))}+\sqrt{E_*}.
 \tag{3}
$$
Only the error pays the sum of the prices $c_j$. In particular, with arbitrary real unit-bounded tests $\alpha_T(i),\beta_T(j)$ even reading the extra data, define
$$
 \Lambda=\int\mathbb E_{i,j}f(i,j)v(Qj,Pi)\alpha_T(i)\beta_T(j)\,d\mu.
$$
Two Cauchy inequalities at a fixed movement, then Hölder, give
$$
 |\Lambda|^4\le M^3
 \left(\sqrt{M\min(b(f),b(v))}+\sqrt{E_*}\right)^2 .
 \tag{4}
$$
Here $b(f)$ is at most four times the normalized cut norm. For $M=O(1)$ and $E_*=o(1)$ this proves the required two diagonal estimates, even if the total covering mass tends to infinity. In particular there is no need to test the variance of the individual marginal movements.

## 3. Application to growing unions of curves

For the mixed estimate in [algebraic lifts §1](algebraic-lifts.md), allow the partial matching to be covered, except for $o(n)$ letters, by
$$
                            K=o(n^{1/20})
 \tag{5}
$$
plane curves of bounded individual degree. The two alphabets may be renamed differently on different curves by field Frobenius powers as in that proof. Give each selected pair mass $1/n$. In each geometric factorization use the full torus point law of every absolutely irreducible nonvertical, nonhorizontal component over $F$, with price equal to its number of points divided by $n$. All but $O(K)$ of the covered pairs are dominated by these laws. Each law has $\xi=O(n^{-1/20})$ by (2) and the mixed ten-step trace. This bound is invariant under separate renamings of the four alphabets, since the same row products are simply permuted. Thus (4) applies.

In fact the mean absolute deviation (1) of [curve unions](curve-unions.md) holds throughout (5). By (1) here the cost to drop $Z_T$ in that estimate is at most $2\sqrt{M E_*}$, since both uncentred and product means are bounded by one. For the remaining term $\mathbb E_{i,I}a_{iI}^2 d_{Pi,PI}^2$ use (2) of that note on $a^2,d^2$ with the subuniform first marginal. Restoring bad pairs costs $O(1/n)$. This last assertion assumes the first table with its original fixed coordinate system, and uses the original law of the matched letters, irrespective of how those letters were covered.

Consequently [the deterministic block theorem](algebraic-lifts.md) holds with (5) in rule 1. In particular $o(n^{1/40})$ bounded-degree rational choices per block suffice for actual permutations chosen pointwise. One may discard the constant choices at a loss of $o(n)$ letters per block and use the pairwise equations as in [curve unions §4](curve-unions.md). This supersedes both exponents in that note.

## 4. A criterion inside a partial Latin table

Let $E$ be an arbitrary order-$n$ partial Latin table, with $n\to\infty$. Suppose it contains a disjoint union $S$ of at least $\kappa n^2$ cells grouped in at most $C n$ nonempty sets $S_\lambda$, with $C\ge1$ constant. Each set has one actual letter. Several sets may have the same actual letter. Extend the matching of each $S_\lambda$ to a bijection $P_\lambda$ on the whole row alphabet, and use $T_\lambda$ with $P=P_\lambda$, $Q=P_\lambda^{-1}$. These extensions need not be mutually disjoint. Assume $\mu=n^{-1}\sum_\lambda\delta_{T_\lambda}$ admits a cover as in §2 with $E_*=o(1)$.

**Conclusion.** There are $\Omega_{\kappa,C}(n^3)$ nontrivial ordered boxes entirely in $S$, with the two repeated positions in the **same** $S_\lambda$. No quotient, cut condition on the occupancy, or density assumption at individual letters is required.

Write $F=1_S$. Count with the repeated positions marked by $S_\lambda$, so the normalized form is exactly $\Lambda$ with $v=f=F$ and
$$
 \alpha_\lambda(i)=1_{S_\lambda}(i,P_\lambda i),\qquad
 \beta_\lambda(j)=1_{S_\lambda}(P_\lambda^{-1}j,j).
$$
We record the slight change to [one-part counting](one-part-counting.md), since a dense set in each covering table need not exist.

Put $a=\kappa/2$ and $\Delta=\kappa a^4/(64C)$. For a row partition into $m$ sets let $P_0$ average $F$ over each set at each column. Refine the partition to give $P_1$ with normalized cut error at most $\varepsilon(m)$, where this tolerance is chosen so small that two diagonal replacements by (4) cost at most
$$
                  \frac{a^4}{4C}\left(\frac{\kappa}{4m}\right)^2
 \tag{6}
$$
for sufficiently small $E_*$. This choice precedes refinement. Each split by a witnessing row set increases normalized energy by at least $\varepsilon(m)^2$, so the number of new parts is bounded in terms of $m$. Starting at one part and iterating, within $\lfloor\Delta^{-2}\rfloor+1$ stages we have $\|P_1-P_0\|_2\le\Delta$. Only boundedly many values of $m$ occur, so $E_*=o(1)$ suffices for (6).

Some starting part $X$ has size at least $\kappa n/(4m)$, density of $S$ at least $a$ and local mean $|P_1-P_0|$ at most $a^4/(8C)$. The parts failing the respective tests carry at most $\kappa n^2/4$, $\kappa n^2/2$ and $\kappa n^2/8$ marked cells by their sizes, their densities and Cauchy. Restrict both rows to $X$. Replacing $F$ in the two diagonal positions by $P_1$ costs (6), since row masking does not increase cut norm. Passing from $P_1$ to $P_0$ in both positions costs, in raw counts, at most
$$
             2|X|\sum_{i\in X,j}|P_1-P_0|(i,j)
             \le a^4 |X|^2 n/(4C).
$$
Indeed at the first diagonal cell $(i,j)$, choose the second row in $X$. Its cell in column $j$ determines at most one $\lambda$ by disjointness and hence the remaining position. The second diagonal cell has the same bound.

On $X$ let $P_0(i,j)=p(j)$. The resulting raw sum is
$$
 \sum_\lambda \left(\sum_{(i,j)\in S_\lambda,\ i\in X}p(j)\right)^2
 \ge \frac{(|X|\sum_j p(j)^2)^2}{Cn}
 \ge a^4 |X|^2 n/C .
$$
Thus at least half the lower bound survives. At most $n^2$ tuples repeat a row. All other tuples give four different actual edges on at most seven vertices. There is no multiplicity from using several packets for one actual symbol, since each repeated cell belongs to just one packet.

## 5. An overlap obstruction for an arbitrary host

For each of a list of auxiliary full Latin squares on the same row and column sets define $\xi_j$ by §1 using a uniform letter with its forward and inverse matchings. The names of their letters and all their coordinate identifications are unrestricted. Suppose
$$
                              \sum_j \xi_j=o(1).
 \tag{7}
$$
Fix $d>0$. In a partial table $E$ with only $o(n^3)$ ordered nontrivial boxes, at most $o(n)$ actual letters have a matching containing at least $dn$ cells of **one** letter of **one** auxiliary square. Otherwise choose such an intersection for each of a positive fraction of the letters. For any one auxiliary letter, at most $1/d$ different actual letters can use it, by disjointness on its $n$ cells. The uniform auxiliary laws thus dominate the selected measure at price $1/d$ each. Apply §4 with $C=1$. Equivalently, writing $E_b$ for actual letter classes and $A_{j,s}$ for auxiliary letter classes,
$$
            \sum_b\max_{j,s}|E_b\cap A_{j,s}|=o(n^2).
 \tag{8}
$$
This conclusion is uniform over all choices satisfying the error budget. The maximum is taken **inside** the sum.

In particular at twisted-field orders one may use $o(n^{1/20})$ independently relabelled twisted squares from the fixed menu by [fixed exponents §3](fixed-exponents.md) and (2) here. The underlying partial table can be arbitrary. A full Latin square obtained by assigning a possibly different auxiliary square to each letter and using one of its entire matchings therefore has positive-density box supersaturation whenever (7) holds. The only consistency required of the assignment in this example is that the chosen matchings partition the grid. The same proof works with at most a fixed number of pieces per actual matching, and is stable under $o(n^2)$ cell errors.

Conversely, for a box-sparse table even covering the stated fraction of actual matchings at a fixed positive agreement rate by such twisted squares requires $\Omega(n^{1/20})$ squares. This is a necessary condition on a possible obstruction, not a way to construct the auxiliary squares for every table.

## 6. Preserving (H) under selection of whole matchings

There is a stronger conclusion when **one** packet suffices per actual letter. First let each auxiliary square be full. Suppose, after at most $\varepsilon n^2$ cell deletions, each actual matching is a submatching of one auxiliary matching. An auxiliary matching is assigned to at most $L$ actual letters, with arbitrary renamings fixed for each auxiliary table. Write $\xi_j^{\mathbb C}$ for §1 with complex tests, using conjugates as below. Then for $|k|\le1$ the original partial rectangle walk satisfies
$$
 \|W\Box k\|_2^2
       \le \left(\sqrt{b(k)}+\sqrt{L\sum_j \xi_j^{\mathbb C}}\right)^2
                  +8\varepsilon .
 \tag{7}
$$
In particular this transfers (H) with no constant loss in front of $b(k)$ in the limit. The bounded-use hypothesis can also be enforced by discarding short actual matchings and letting the length threshold decrease slowly. A single template matching used for several actual letters can contain at most $1/\eta$ disjoint pieces of length at least $\eta n$.

For complex tests use $A=f(i,j)\overline{f(I,j)}$ and $B=v(y,l)\overline{v(y,L')}$. In (1) square absolute values and conjugate the second factor of each centred kernel. The scalar tested on a moved cell is still $f\cdot(v\circ T)$, allowing $v$ itself to be conjugated. The estimates (2)–(4) hold with these conventions. In particular (2) is unchanged for complex tests since it uses the singular norm. The estimate in (2) applies to independently relabelled twisted templates with $\rho=O(n^{-1/20}),\delta=O(1/n)$.

For the trimmed table let $k_s$ be the crossed pullback of $k$ at actual letter $s$, extended by zero. The expression to bound is $\mathbb E_{s,t} b(\overline{k_t}k_s)$. At fixed $t$ keep $f=\overline{k_t}$. Enlarge the domain of $k_s$ to the assigned full matching, using the same array $k$ on the new positions. The original matrix product here is pointwise and is a row and column restriction of the enlarged one. Hence its box fourth power cannot increase, by contraction of the Schatten four norm under restriction. Equation (3) for the enlarged moves with weights $1/n$ now gives (7) for the trimmed table, since $b(k_t)\le b(k)$. Restoring the deleted cells costs at most $8\varepsilon$ by the union bound on four matching incidences at each of the two moves. Those incidences have the uniform row-letter or column-letter laws before requiring activity.

For a **full** assembly of full matchings the estimate can be centred at $b(k)^2$. Suppose the individual good rectangle singular bounds are $\rho_j$ with deleted proportions $\delta_j$ as in the twisted case, with good spaces given by products of pair sets preserved by every matching. Then
$$
 0\le \|W\Box k\|_2^2-b(k)^2
       \ll \left(L\sum_j(\rho_j+\delta_j)\right)^{1/2}
 \tag{8}
$$
provided $\delta_j\le1/2$. In fact the argument of §3 here works for the arbitrary selected list. The total integral of $D_T$ is $O(L\sum_j(\rho_j+\delta_j))$ by (2). For the product term in (1), the sum of the **squared** deviations of $\mathbb E_{i,I}|a_{iI}|^2 |d_{Pi,PI}|^2$ from $b(f)b(v)$, with weight $1/n$ per selected letter, is $O(L\sum_j(\rho_j+\delta_j))$ by the individual variance calculation [curve unions (2)](curve-unions.md). Indeed the integrands in the variance test are real and a restriction to good pairs changes each bounded pairing by $O(\delta_j)$. Use Cauchy over the selected probability measure only after summing the squares. Apply this with $f=\overline{k_t}$, $v=k$, where $b(k_t)=b(k)$ now holds exactly. The lower bound follows from preservation of the uniform mean. This gives a reconstruction of (H) for full assemblies without asking the resulting walk to have a singular gap on the whole rectangle space.

## 7. Several pieces per matching under an extra mixed hypothesis

The cross terms left open by §6 admit a separate test. Suppose after removal of $\varepsilon n^2$ cells each actual matching splits into at most $r$ disjoint submatchings. Extend the pieces to arbitrary full permutations $P_{s,a}$, one for each used slot. Use the measure
$$
 \mu=\frac1n\sum_s\ \sum_{a,b\ {\rm used\ at}\ s}
       \delta_{T_{s,a,b}},\qquad
 T_{s,a,b}(i,j)=(P_{s,b}^{-1} j,P_{s,a} i).
$$
Use (3) on the **whole** measure, including ordered pairs of different pieces, with the complex centred error budget $E_*$. Then
$$
 \|W\Box k\|_2^2\le
 r^2\left(r\sqrt{b(k)}+\sqrt{E_*}\right)^2+8\varepsilon
 \qquad(|k|\le1).
 \tag{9}
$$
In particular this transfers (H) at bounded $r$ and vanishing errors. One may also take a different fixed $r$ for each fixed permitted loss $\varepsilon$, then pass to $\varepsilon\downarrow0$ after taking a limit at $b(k)\to0$.

Indeed at fixed $t$ split $\overline{k_t}k_s$ into its disjoint row and column blocks. The $(a,b)$ block is a restriction of $\overline{k_t}\cdot(k\circ T_{s,a,b})$. For a matrix $Z$ split into row strips $Z_a$, the Schatten two triangle inequality on $Z^*Z=\sum Z_a^*Z_a$ gives $\|Z\|_{S_4}^2\le\sum_a\|Z_a\|_{S_4}^2$. Split each strip in columns by the same reasoning, keeping the original normalizations. Squaring costs at most $r^2$ by Cauchy. Sum (3), with mass at most $r^2$, and restore deleted cells as in §6.

For example, consider $J$ twisted templates on the same alphabets at order $n$, with independent permutations of their input alphabets. If each piece uses a template letter meeting the actual matching in at least $\eta n$ positions **in that piece**, the number of pieces per actual matching and the total uses of each template letter are at most $1/\eta$. For each ordered template pair collect its pairs of natural letters occurring together at any actual letter. Assume each collected relation is contained in at most $K$ curves of bounded individual degree, with $J^2 K=o(n^{1/20})$. For fixed $\eta$ the mixed budget is $o(1)$ by §3. Indeed the multiplicity of each ordered letter pair is at most $\eta^{-2}$ and each single letter has at most $\eta^{-2}$ incident occurrences for a fixed ordered template pair, so that horizontal, vertical and nongeometric components also have negligible total cost. This includes changes of template within a symbol with the same natural letter. For pieces of arbitrary size but bounded number discard those smaller than $\eta n$ and then let $\eta$ tend to zero. The same covering hypothesis on the remaining pairs is enough at each fixed $\eta$. Without the mixed hypothesis the positive-overlap counting criterion of §5 still applies.
