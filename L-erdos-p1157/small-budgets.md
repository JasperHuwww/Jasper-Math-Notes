# A fourth-order saving at the small end of the witness budget

[PROOF, provisional hand proof] We give a rate in [core resampling (1)](core-resampling.md). The scales matter because the last resampling can have only order $r^2 n$ common inputs. Column pairs with large core load will be treated separately before this step.

## 1. Statement and order of limits

For all sufficiently small fixed $b>0$, there is an absolute $c>0$ such that the covering exponent in bits per $n^2$ for the half-density regime with $\limsup N/n^2\le b$ is at most
$$
                      \Psi(b)-c b^4,\qquad
          \Psi(b)=\frac{(3-\sqrt{9-64b})^2}{128}.                  \tag{1}
$$
This strengthens the fixed-budget strictness while leaving the leading term $(8/9)b^2$ unchanged. The edit radius may depend on the sequence as in [class records §4](class-records.md).

If (1) fails, take positive budgets tending to zero with limiting filling costs at least $\Psi(b)-o(b^4)$. For each budget first take the limiting probability law of class sizes as in [ambiguity cost §§2–4](ambiguity-cost.md). Write
$$
                   r=(3-\sqrt{9-64b})/4,\qquad 8b=3r-2r^2.
$$
After studying these laws we take one sufficiently large instance per budget. Every error tending to zero for fixed budget can be made $o(r^{100})$ in its own normalized units by diagonal choice. This applies to cut and flip discrepancies, the negative angle density, class diameters, the bounded-class charge and propagation errors, and to convergence of any fixed finite list of probabilities. We take $n$ sufficiently large also compared to powers of $1/r$. We call such errors negligible, and specify the remaining errors separately. In particular no rate of cut convergence at a moving budget is presumed. We use only the partitions of ambiguity cost §2, without the extra scale choices in §8 there.

## 2. Nearly sharp size laws

For the limiting law at a fixed budget let $A_*,B_*,C_*$ be the three class sizes minus one at a random actual cell, with means $a_1,a_2,a_3$. They are pairwise independent. Write $t=\mathbb E\min(A_*,B_*,C_*)$. By ambiguity cost (6) and the upper cost $t/8$,
$$
  r^2-o(r^4)\le t\le r^2,\qquad
     3\sqrt t\le\sum_i a_i\le 3r-2r^2+2t\le 3r.
$$
Thus $\sum_i a_i=3r+o(r^3)$ and $t\le a_i a_j$ for $i\ne j$. Each $a_i/r$ tends to one by the equality conditions for these scaled inequalities. Also
$$
             0\le \sum_{i<j}(a_i a_j-t)\le 3(r^2-t)=o(r^4).      \tag{2}
$$
Because $A_*B_*-\min(A_*,B_*,C_*)\ge (A_*-1)_+ B_*$, we have $\mathbb E(A_*-1)_+=o(r^3)$ and the same for all parts. In particular the probabilities $p_i$ of a class of size two satisfy
$$
             p_i\sim r,\quad \sum_i p_i=3r+o(r^3),\quad
                    p_i p_j=r^2+o(r^4).
$$
A cell with two size-two classes and a singleton has mass $o(r^4)$ by (2). The same holds with the singleton replaced by a class of size at least three, by pairwise independence and the preceding tail bound.

Use $A,B,C$ for the sets of vertices in size-two classes. Each has $(r+o(r))n$ vertices by the marginal cuts. Use type $1$ on these sets and $0$ on their complements, including all larger classes in the latter for now. Cells with exactly two ones have count $o(r^4 n^2)$. The number of cells meeting at least one of $A,B,C$ is
$$
               (3r-2r^2+o(r^3))n^2/2 .                            \tag{3}
$$
This follows by inclusion-exclusion, since the triple probability is $r^2+o(r^4)$. This calculation uses the limiting probabilities before choosing the diagonal.

## 3. Spending the witness budget

At a cell meeting a size-two class both choices of an angle using its prescribed mate give a witness except on a negligible fraction. Indeed the mate has both neighbourhoods close and the pairing has multiplicity one. Compare (3) with the upper bound $4N\le (3r-2r^2)n^2/2$ up to negligible errors. The sum of witness incidences beyond one at cells in (3), together with **all** incidences at other cells, is $o(r^3 n^2)$. With these errors every cell in (3) has a unique witness, a Pasch because the two pivot choices must agree. At $111$ the Pasch uses all three pairs. At a mixed cell with just one paired vertex the other two partners are outside the paired sets except at $o(r^4 n^2)$ additional errors from the two-paired types. Indeed the prescribed paired vertices determine the Pasch from any one of its cells when their part is specified. We may discard all cells of each exceptional Pasch at bounded cost.

In the $111$ part the retained full Pasches descend to a half table of order $(r/2+o(r))n$ after padding. The count outside the prescribed Pasches there is $o(r^3 n^2)$, so the same holds downstairs by lifting angles. Its projected sets differ from the original core restrictions by $o(r^3 n^2)$ pairs. For tests needing higher accuracy below we use the **original** core, in which the number of unrepresented pairs in its restricted shadows is only $o(r^4 n^2)$ by the two-paired count.

For the mixed Pasches at the paired symbols $c\in C$ the two rows agree on $G$ up to negligible errors, and the two columns agree on $H$, by [companion pairs §8](companion-pairs.md) applied first at each fixed budget to the law of prescribed Pasches. The four cell atoms are bounded by $O_b(1/n^2)$ and each partner $c'$ is given by the class. If the family has limiting mass zero one can discard it for that budget. This works also after transposing. The estimates concern the agreements on actual Pasches, so no propagation through missing cells is needed.

## 4. Finding the row change at adequate accuracy

Call a vertex outside the paired region light if its incident cells have together at most $.01n$ witness incidences. At most $o(r^3 n)$ such vertices per part are not light. Indeed the one incidence allowed at each cell in (3) costs at most $(2r+o(r))n$ at such a vertex. Also drop vertices with atypical degrees at the negligible accuracy fixed in §1.

Among the remaining rows a given row has at most one different row agreeing on $G$ within $.001 n$ positions. For such a pair the $F$ intersection is at most $.011n$ by injectivity and the witness incidence bound. Two partners would thus have $F$ sets nearly contained in the complement of the first $F$ set, giving intersection greater than $.4n$, whereas their $G$ distance is at most $.002n$. This contradicts lightness. By using just the actual prescribed mixed Pasches from §3 at negligible agreement tolerance we obtain an involution $P_X$ carrying almost all of the $001$ cells to the opposite rows. Extend by the identity elsewhere. The lost count is $o(r^3 n^2)$, including all cells using excluded vertices, and $P_X$ misses only $o(r^2 n)$ rows outside $A$ since typical such rows have $(r/2+o(r))n$ incidences to $C$ and there are $o(r^4 n^2)$ two-paired exceptions. For the degree here and below one may use the cut with absolute error $o(r^{10}n)$ relative to the actual set size divided by two. The involution preserves $G$ to negligible tolerance. Obtain the analogous $P_Y$ and the other mixed involutions in exactly the same way.

For $b\in B$, the $F$ values at $x,P_Xx$ are complementary outside $o(r^2 n^2)$ positions. To see this, simultaneous ones with $P_Xx\ne x$ give a witness apart from negligible losses by $G$ agreement. At a typical such mixed cell its prescribed $010$ Pasch must use those two rows, yet the rows in that Pasch agree on $F$ by the propagated agreement of §3. They cannot have $F$ intersection at most $.011n$. Thus simultaneous ones cost $o(r^3 n^2)$ including the lost positions in §3 and the $o(r^2 n)$ fixed rows times $|B|$. The cut to $B$ gives the assertion on simultaneous zeros, even with error $o(r^3 n^2)$ by the chosen accuracy.

We can now use (2) of core resampling, with $x\notin A,t\notin C$. Indeed its projection formula (3) holds with $o(r^3 n^2)$ errors. On one side use the retained $010$ Pasches and the corresponding involution preserving $H$ on the symbol side. For the converse, away from fixed symbols and negligible injectivity errors, simultaneous hits give a witness. Incidences at cells of type $000$ cost $o(r^3 n^2)$, and fixed symbols may cost $o(r^2 n^2)$ if all their rows are counted. **For this formula only**, use the product multiplied by the indicator that the symbol is moved. On fixed symbols the discarded true $010$ cells number $o(r^3 n^2)$ by the lost Pasch count. This corrected expression is still invariant in measure under the row change $P_X$. Thus on all but $o(r^3 n^2)$ mixed incidences we have (2) with $b,b'$ in different paired classes, by the complementation test. The uniform law on these positions has denominator $(r/2+o(r))n^2$.

## 5. Splitting off large loads

Use $b,b'$ for columns as in core resampling (2), and $I_b,J_b,R,S$ as there. Sample a uniform comparison (2). Both column marginals are bounded by $O(1/(rn))$, the $x,t$ marginals by $O(1/n)$ because there are only $|B|$ possible columns in either row or symbol. All the indicated two-coordinate atoms are $O(1/(rn^2))$.

The following estimates are needed before conditioning on thin events.

* The mean of $|(J_b\triangle J_{b'})\cap S|$ is $o(r^3n)$. Indeed in the first test of core resampling (4), the lost $001$ cells with $c\in S$ have total count $o(r^3 n^2)$ including two-paired types, so use the $O(1/n)$ marginal of $x$. Flip and propagation losses are negligible even after division by $r$. Also $|J_b\cap S|=(r/4+o(r))n$ except with negligible probability by cut.
* The matching at $b$ between $I_b,J_b$ misses $o(r^3n)$ members in mean. Divide the $o(r^4 n^2)$ two-paired count by $rn$. The same applies at $b'$. This estimate is for actual cells before dropping the defective Pasches. The flip errors in core resampling (5) are negligible.

Let $E_{bb'}$ be the number of both-positive angles at a common $a\in A$ with two actual core cells using $b,b'$, when the paired classes are distinct. Its total is $o(r^3 n^2)$ by §3. Therefore
$$
                       \mathbb E E_{bb'}=o(r^2 n).                \tag{4}
$$
This uses only the $O(1/(rn))$ first-column marginal. The proof of core resampling (6) gives
$$
               |I\setminus R|\le E_{bb'}+D,\qquad
       I=I_b\cap I_{b'},\qquad \mathbb E D=o(r^3 n),               \tag{5}
$$
where $D\ge0$ sums the matching, strip and flip errors above with bounded multiplicities.

We shall prove for every fixed $\xi>0$
$$
                           \Pr(|I|\ge\xi rn)=o(r).                 \tag{6}
$$
First take pairs with $E_{bb'}>r^3 n$. There are $o(n)$ such pairs. By the cut of $G$ on $C$, the restriction of $J_b\triangle J_{b'}$ to $S$ sees half its size to error $o(r^{10}n)$ except for negligible probability on this list. Indeed at each pair only $o(r^{50}n)$ rows can violate that estimate, and each row specifies $t$ at fixed $b$. Thus on this list $|J_b\triangle J_{b'}|=o(rn)$ outside probability $o(r)$ by the first bullet. A common row of $I$ gives a both-positive angle except at the cost of the missing matching entries and the symmetric difference by injectivity. Equations (4) and Markov's inequality now give (6) on the list.

If (6) fails off the list, retain a subfamily of mass at least $c_1 r$ for fixed $c_1>0$, with $|I|\ge\xi rn$ and $E_{bb'}\le r^3 n$. On this law $\mathbb E|I\setminus R|=o(r^2 n)$ by (5). As in core resampling §4, almost every key then has at least $rn/5$ double-negative angles. All losses there are $o(r^2 n)$ in mean, since the two bullet estimates are divided at most by $c_1 r$. Thus the set of possible keys after discarding vanishing conditional mass has size $o(r^{90}n^2)$ by our choice of negative angle discrepancy.

Discard keys of conditional mass less than $r^{-20}/n^2$ in this family. Resample $t_1,t_2$ as in core resampling §5. The conditional two-coordinate atom on $b,t$ **before fixing the key** is $O(1/(r^2 n^2))$. Hence given the key the maximum atom of $t$ is $O(r^{18})$. The marginal after the cuts is $O(1/(rn))$. The repetition probability is $O(r^{18})$ and the joint atom on a distinct pair is $O(r^{17}/n)$. The expected both-positive load is therefore $o(r^2 n)$ by the global $O(n^2)$ bound.

As in that proof use inverse matchings with outputs restricted to $I$. Common inputs cost at most this load plus $o(r^2 n)$ for expected missed outputs and repetitions. But Cauchy and conditional independence give at least $(\xi r n-o(r^2 n))^2/n$ common inputs in mean. This contradiction proves (6).

## 6. Spending only a vanishing fraction of $r$

We can now use core resampling §§6–7 with explicit losses. Outside probability $o(r)$ we have $|I|=o(rn)$ by (6) and slow diagonalization. Each of $I_b,I_{b'}$ has size $|A|/2+o(rn)$ off negligible probability. Thus the complement test on the row part of the core holds to $o(rn)$ errors.

Passing to the descended core loses $o(r^3 n^2)$ pairs in total. The columns with projection discrepancies exceeding a slowly vanishing multiple of $rn$ number $o(r^2 n)$, so under either column marginal their cost is $o(r)$. The same cutoff on total positive load in the descended table discards only $o(r^2 n)$ more columns in the original units. Apply the three-column packing proof of core resampling §6, using sizes $(r/4+o(r))n$ and errors $o(rn)$. The resulting list has $O(rn)$ pairs. The cut test on $J_b\triangle J_{b'}$ now works just as on the large-load list in §5. Hence the two $J$ sets are within $o(rn)$ except at cost $o(r)$ in probability. Uniqueness of the partner class $\pi(b)$ follows by the positive load bound downstairs, after exactly the preceding exclusions.

Thus there are only $o(r^2 n^2)$ uncovered $X_0,B$ incidences in the return argument of core resampling §7. Here $X_0=X\setminus A$. The error for $F(x,b')=0$ is $o(r^3 n^2)$ by §4, since $(x',b')$ has multiplicity one. On good positions the two $F$ columns consequently agree on only $o(rn)$ members of $X_0$ **in mean**. To see the averaging precisely, for each first $b$ bound the intersection using the number of uncovered incidences at $b$, the complementation errors and the diameter errors of its one partner class. Sum with first marginal $O(1/(rn))$. The two near-half degrees into $X_0$ have negligible errors by cut and the two column marginals. The discarded probability $o(r)$ contributes $o(rn)$ even at worst cost $n$. On $A$ use (6) and the near-half degrees there. We obtain the strengthened bound
$$
                  \mathbb E\,|\{u:F(u,b)=F(u,b')\}|=o(rn).       \tag{7}
$$

The set $V_x$ in core resampling §7 has size $(r/2+o(r))n$ in mean absolute error at this scale. Use the cut, the two-paired count and the $O(1/n)$ marginal on $x$. The $001$ Pasch errors on $V_x$ cost $o(r^3 n)$ in mean. The cut of $H$ and the two-coordinate atom on $x,t$ give mean $(r/4+o(r))n$ active members of $V_x$. Each uses $F(x,y)=F(x',y)=1$ apart from the stated errors. The flip at $t$ with (7) gives an upper bound $o(rn)$, impossible. This proves (1).

The reason for the separate large-load list is that (4) alone need not pay the $o(r^2n)$ cost after conditioning at probability of order $r$. The distinction is also relevant to the open question of saving a cubic term instead.
