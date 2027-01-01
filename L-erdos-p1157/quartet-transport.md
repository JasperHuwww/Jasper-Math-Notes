# Moving signed answers on the quotient quartets

[PROOF, provisional hand proof] Assume [matching quartets (1)](matching-quartets.md) at the three pivots. We recover the sign description of [quartet equality](quartet-equality.md) up to small losses. We do not assume completion of the partial quotient, any further spectral bounds or a restriction on cycle lengths.

## 1. Statement

Use the retained table from matching quartets §7 and its quotient $B$. We may arrange that the three sets of quartets have equal size $m=(1+o(1))n/4$, deleting another $o(n^2)$ entries to achieve this. The shadow matrices $f,g,h$ are always read in the **original** table.

Then there are three sign boards $A_{XY},A_{XZ},A_{YZ}$ on the quotient, and labels of each quartet by the four combinations of two signs as in [quartet equality (3)](quartet-equality.md), with the following conclusions.

1. Outside $o(m^2)$ pair rectangles per orientation, each entire $4$ by $4$ physical sign rectangle is the sign from the quotient board times the two corresponding vertex signs. The three boards satisfy
$$
                      \|AA^\top-mI\|_*=o(m^2)                       \tag{1}
$$
where the norm is the sum of singular values.
2. On $(1-o(1))m^2$ quotient cells all eight physical entries agree exactly with the reconstruction rule. At any pivot, among distinct matched cells in this retained quotient whose two crossed pair positions are also retained, only $o(m^2)$ ordered pairs violate the oddness test. One can further delete $o(m^2)$ cells to leave all three tests **exact whenever the four base positions are present**. This last assertion concerns a dense partial Latin table, with all positions of a test required in that table.
3. Each of the original physical sign matrices has $n/4+o(n)$ singular values $(2+o(1))\sqrt n$ in the sense that all but $o(n)$ of its nonzero singular values lie in that range and the exceptional squared mass is $o(n^2)$.

## 2. The overlap vanishes

For an $X$ quartet $i$ take its three partitions into two pairs, indexed by $a=1,2,3$. Choose a balanced sign $s_{ia}$ for each partition. These three vectors divided by two are an orthonormal basis perpendicular to the constant. Write $p_{ia}$ for the fraction of all $y$ with $f(i,y)=\pm s_{ia}$, viewing this column on the quartet as a four-vector. Use $q_{ia}$ for $g(i,z)$. These distributions have mass one up to $o(1)$ in mean over $i$. By the [two-output list bound and its application](quartet-frequencies.md) we have
$$
                    \frac1m\sum_{i,a}p_{ia}q_{ia}=o(1).           \tag{2}
$$
This step uses the physical row sums in the original matrix and the matching across two distinct physical outputs. Apply it in the other two orientations as well.

## 3. Vanishing overlap forces one direction per quartet

Consider $ff^\top-gg^\top$ on $X$. On different quartets its entries have summed absolute value $o(n^2)$. Indeed the degree terms in the sign expansion cancel exactly because both degrees of a given letter count its actual entries. Now apply [matching quartets (7)](matching-quartets.md). The true double hits cost $o(n^2)$ and the two-hole counts outside the same quartet cost $o(n^2)$.

Compress the difference to the three orthonormal balanced vectors on each quartet. On one diagonal block the result differs from the diagonal with entries $4n(p_{ia}-q_{ia})$ by trace norm bounded by four times the number of unbalanced columns on either side. Summed over the quartets these errors are $o(n^2)$. The entire off-block error also has trace norm $o(n^2)$ by the entrywise bound before compression. The positive index of the compressed difference is at most $\operatorname{rank} f\le m+o(n)$.

For any fixed $\epsilon>0$ the diagonal model has at most $m+o(n)$ indices with $p_{ia}-q_{ia}\ge\epsilon$. Otherwise intersect their coordinate space with a subspace where the true difference is nonpositive. Each resulting independent orthonormal vector charges at least $4n\epsilon$ to the trace norm error. Since the mean overlap tends to zero, at most $o(n)$ indices have both $p_{ia},q_{ia}\ge\epsilon$. It follows that at most $m+o(n)$ indices have $p_{ia}\ge2\epsilon$. Each quartet outside $o(n)$ exceptions uses at least one such direction if $\epsilon<1/8$, so there is essentially only one. Sending $\epsilon$ to zero gives a choice $a_i$ with $\sum_i(1-p_{i,a_i})=o(n)$. The identical argument gives the other dominant direction for $g$, different except on $o(n)$ quartets. Apply on all three parts. At an exceptional quartet choose any two distinct partitions.

## 4. Reconstruction and the error scale

The two chosen signs on each quartet give four different sign pairs. On all but $o(m^2)$ rectangles the columns have the chosen row-part sign pattern up to negation, and the rows have the corresponding column-part sign pattern up to negation. This forces the entire sign rectangle to be the outer product times a single sign $A_{ij}$. Fill exceptional positions arbitrarily.

For the first part, compress the difference of §3 to the $m$ chosen $f$ directions, writing the isometric embedding as $D$. There
$$
      D^\top(ff^\top-gg^\top)D=4n I_m+E,\qquad \|E\|_*=o(n^2).
$$
The matrix $D^\top g$ has squared norm $o(n^2)$ by the two different dominant patterns. If $D'$ embeds the corresponding patterns on the second part, then $\|f-4D A (D')^\top\|_F=o(n)$ including the discarded letters. Using $\|UV^\top\|_*\le\|U\|_F\|V\|_F$ on the Gram differences gives $16AA^\top=4n I_m+o(n^2)$ in trace norm. This is (1). The same estimates on the whole board give conclusion 3 by projecting onto eigenspaces of $ff^\top$ above or below the indicated scale, or by the trace norm eigenvalue inequality. Rotate to the other two boards.

Remove quotient cells with a bad rectangle. All surviving cells have eight entries among the eight possibilities allowed by the three pair signs and hence agree with (3) of quartet equality. For two distinct cells at the same pivot with both crosses also present in this quotient, a positive product of the four quotient signs forces a true ordered hit. Choose the same lifted pivot, then flip the two free bits on one of the entries if necessary. Thus at most $4N=o(m^2)$ such ordered pairs violate the test per orientation, since the physical ordered witnesses determine the two base entries. Delete one cell per violation. No new complete test can arise on further deletion with the original boards. This proves §1.

## 5. One chart for both colours

For a full two-colouring with the ranks and witness budget of [quartet equality §5](quartet-equality.md), the conclusions above apply to both marks. In fact one can retain the same quartets and the same sign coordinates and boards for both colours, up to $o(n^2)$ further entry deletions. The positive and negative quotient tables may differ. The negative rule uses $-1$ on all pairs.

To see this, the proof of §4 gives the more explicit estimate
$$
                  \| ff^\top-4n DD^\top\|_*=o(n^2).
$$
The matrix $4DD^\top$ has entries of absolute value one within each retained row quartet and zero across different quartets. The two constructions have exactly the same physical Gram, since changing colour negates the physical sign matrix. The two models therefore differ by $o(n)$ in trace norm after rescaling to entries of size one. Their difference has operator norm at most eight, so the squared Frobenius difference is $o(n)$ as well. Since entries are integral, only $o(n)$ ordered positions differ. Thus outside $o(n)$ quartets the supports and the relative signs coincide. Use both incident boards and apply on all parts. On agreeing quartets absorb sign-coordinate negations in the quotient boards. On the nonexceptional rectangles the physical signs are negatives, so the same quotient sign with the minus convention works. Discarding affected cells preserves all the earlier assertions.

## 6. What a partial odd quotient would imply

Conversely take any partial Latin table with three sign boards satisfying the oddness tests whenever all four positions of a test are present, without a near-fullness assumption. The two lifts of quartet equality §1 on that partial base still have no monochromatic four-set on at most seven letters. Indeed a marked reciprocal pair necessarily has its two base crosses present. Both signs can be used in the same partial physical host. The density of either mark is half the base density. In particular a positive-density sequence of such signed bases would itself yield a counterexample to the general existence problem. Even the base alone can be partitioned into at most eight avoiding marks by recording the three incident signs at an entry.

This construction gives no small-rank converse for arbitrary incomplete bases. Positions missing from the base may affect the physical sign ranks on the occupied mark. The forward theorem needs no assumption of completability and makes no claim that the large-order near-equality regime occurs.

## 7. A further exact constraint on crossings through erased cells

For the forward theorem we can retain more information than the tests with four occupied base positions. After another $o(m^2)$ whole-cell deletion let
$$
      P_{ij}=\frac1{16}\sum_{x\in i,\ y\in j}x_Y y_X f(x,y)
$$
at **all** quotient pairs using the original board, and similarly in both other orientations. Then for any distinct retained $(i,j,k),(i',j',k)$,
$$
                     P_{ij'}=-A_{ij}A_{i'j'}P_{i'j}.               \tag{3}
$$
In particular whether $|P|=1$ agrees on the two crosses, and the same is true of $|P|$ itself. Neither crossed cell needs to be retained. Wherever $|P|=1$ the rectangle is the full signed outer product. The values in $(-1,1)$ occupy $o(m^2)$ positions.

Indeed remove a matched endpoint for each comparison between different retained cells where the physical signs agree, at all three pivots. These deletions cost $o(m^2)$ by the quadratic estimates of [two outputs §2](quartet-frequencies.md). For any physical $x\in i$ and $y'\in j'$ there is a unique common $z\in k$ and a unique choice of $y\in j,x'\in i'$ above the two entries. Use $z_X$ determined by $x_Z$ and $z_Y$ determined by $y'_Z$, then solve the other signs. This bijects the sixteen choices of $x,y'$ with the sixteen choices of $x',y$. In this correspondence
$$
       f(x,y')=-f(x',y),\qquad x'_Y y_X=A_{ij}A_{i'j'}x_Y y'_X.
$$
This proves (3). It even gives a signed permutation of all sixteen answers on the two rectangles.

One may therefore complete the odd signs on all nonzero $P$ positions by taking their signs. The only possible failures for retained matched endpoints have **both** crosses in the zero set. That zero set is invariant on all these comparisons. In particular at the finite level, any complete Latin subtable in the retained quotient admitting no simultaneous odd boards is excluded, for example the orders $12,16,20$ of [finite odd lists](finite-odd-lists.md). Any collection of pairwise entry-disjoint such fixed-order subtables before the exceptional quotient deletions has size $o(m^2)$. No completion on the zero set is proved by (3).

## 8. A single combined budget and an actual count

For one tripartite mark let
$$
 d=M/n^2,\quad \bar r=(r_X+r_Y+r_Z)/3,\quad
 P=\sum_{x,y,z} f(x,y)g(x,z)h(y,z),\quad
 V_i=D_i-M^2/n .
$$
There is an unconditional finite lower bound
$$
 \boxed{
 4N\ \ge
   P/8+n^3(d-1/2)(d-1/4)
    +\tfrac13\sum_i V_i+\frac{M^2}{2n\bar r}-M .}                 \tag{4}
$$
In fact the right side is a lower bound for the mean number of ordered distinct reciprocal hits across the three pivots. To see it, expand
$P=8L-4\sum D_i+6nM-n^3$. Thus for a single pivot, say $Z$,
$$
 L-D_Z/2 = P/8+n^3(d-1/2)(d-1/4)+(V_X+V_Y)/2.                     \tag{5}
$$
Average real shadow inertia (4), use $Q_i\le M+4N$, and apply $D_i\ge M^2/n$ and the arithmetic-harmonic mean inequality on the ranks.

In particular all the stability conclusions of this file hold for a single mark under just
$$
 \begin{split}
   &d\ge1/2-o(1),\qquad N=o(n^2),\qquad \bar r\le n/4+o(n),\\
   &P/8+n^3(d-1/2)(d-1/4)\ge-o(n^2).
 \end{split}                                                       \tag{6}
$$
Indeed (5) gives the individual triangle inequalities. At every pivot $M+o(n^2)\ge M^2/(2nr_i)$, so each rank is at least $n/4-o(n)$. The average cap therefore gives all three upper bounds. Also (4) forces $\sum V_i=o(n^2)$. At $d\ge1/2-o(1/n)$ the last hypothesis follows from $P\ge-o(n^2)$. A density loss of just $o(1)$ does not justify this simplification.

With $d\ge 1/2$, $\bar r\le n/4$, $P\ge0$ and $N=0$, the same calculation with no slack implies [quartet equality (1)](quartet-equality.md). For a full two-colouring the average rank cap across the three boards suffices without testing $P$ or either colour density, in both the exact and stability statements. Indeed each rank already has the corresponding lower bound by real shadow inertia (5). For any fixed $\epsilon>0$, a full two-colouring with $\bar r\le(1/4-\epsilon)n$ has $\Omega_\epsilon(n^2)$ monochromatic four-sets just by choosing the smallest rank.
