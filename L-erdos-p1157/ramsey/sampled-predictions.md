# An effective loss between two complementary label classes

**Update.** [Active six-cycles](active-six-cycles.md) supersedes the rectangular application. The last section below records the comparison and scope.

[JOINT PROOF, provisional hand proof for independent audit] We give constants in a restricted form of the qualitative prediction obstruction from [moving glue](moving-glue.md). The inputs are [two-class loss §§1–3](two-class-loss.md), the tensor and column arguments in [two-class rank §§2–4](two-class-rank.md), and the elementary abelian covering argument of [binary labels §§1–4](../binary-labels.md). The last argument is quantified in the appendix below using [D. H. J. Polymath, Theorem 1.4](https://arxiv.org/pdf/0910.3926#page=2). Our bound uses a finite density Hales–Jewett number. It is far too small for a useful decimal estimate.

## 1. Statement

Assume a sequence of order-$n$ partial Latin squares at half density with $N=o(n^3)$ as in [half cap §7](../half-cap.md). For $Y=B\sqcup L$ with $|B|\ge n/2$ and $|L|\ge n/4$, let $d_{bs}$ be the clipped skew bias of two-class loss §1. Put
$$
                  \delta=\mathbb E_{b\in B,s\in L}(1-d_{bs}^2).
$$
Use the intercalate constants $\eta_*,c_*$ from §7 at density $\alpha=2^{-600}$ and separation $1/8$. Define
$$
 \theta=\min(2^{-400},\eta_*/8,\alpha c_*/16),\qquad
              \epsilon=2^{-160}\theta,\qquad
              \delta_*=2^{-160}\epsilon .
$$
Then
$$
                         \boxed{\liminf\delta\ge\delta_* .}        \tag{1}
$$
This has no centre assumption. The proof uses the larger class $B$ as the source in the column estimates but takes actual cells of the **smaller** class $L$ when sampling. The estimate is for the loss on $B\times L$, with both factors normalized on their own sets.

By [two-class loss §5](two-class-loss.md), for arbitrary fractional omissions $D\in[0,1]$ of mean $e$, on the original occurrence law,
$$
  \boxed{\quad
     \mathbb E (1-D)\bar q+(e-1/4)_+
            \ \ge\ 1/12+(\delta_*/1700)^4-o(1).\quad}            \tag{2}
$$
Here $\bar q$ averages the two cyclic agreement probabilities. For the actual retained score the right side can be reduced by the retained baseline failure count $B_R\le64K_+^Y+o(1)$ as in [opposite cuts §7](opposite-cuts.md). Indeed on limits with fourth root of the excess $w<1/50000$ the partition produced there via [common cut rates (1)](common-cut-rates.md) has both classes of density at least $1/4$, and two-class loss §5 gives $\delta\le17\cdot99 w$. Relabel to put the larger class first without changing the rectangular loss. For larger $w$ the inequality is immediate. The earlier uniform qualitative gap was already known. This gives a formula for one permissible gap, without obtaining the polynomial multiplicity tail after unrestricted quarter deletion.

## 2. Choice of ranks and surviving columns

Suppose along a subsequence $\limsup\delta\le\delta_*$. Let $r$ be the first rank at which the sign matrix $h_L$ on $Z\times L$ has head mass at least $1/2$. Here and below all operator norms and squared energies use the probability measures on the actual two parts of the matrix. The cuts give $r\to\infty$. Use the sign matrix $R_{bs}$ on $B\times L$ from two-class loss, with reverse matrix $-R^\top$. Set
$$
      k=\lfloor(r-1)/2^{80}\rfloor,\qquad
                             l=\lfloor k/2^{40}\rfloor .
$$
For each $U=f_B,h_B$, two-class loss (1) at $k,r-1$ gives
$$
        p_U(k)\le32\delta+64\cdot2^{-20}+o(1)<2^{-13}.
$$
By its (4) on $-R^\top$ at $l$ and $f_B$ at $k$,
$$
       p_R(l)\le p_{f_B}(k)+4\delta+8\cdot2^{-20}+o(1)<2^{-12}.     \tag{3}
$$
Write $V=R-R_l$. Then $\|V\|_{\rm op}^2\le2^{121}/r$. The same bound holds for the residuals of $f_B,h_B$ at $k$.

On $L$ use the good labels of two-class rank §3 with $e_s\le\epsilon$ and both degrees at least $.49n$. Require in addition $\|R_l(:,s)\|_2^2\le1/16$. In detail, $e_s$ is the mass of prediction failures $f(i,s)h(s,t)\ne R_{bs}$ on the $B$ cells $(i,b,t)$, in measure $2/(n|B|)$. The excluded fraction in $L$ is at most $2^{-161}+16\cdot2^{-12}+o(1)<1/128$ by (3), the degree estimates and two-class loss (3).

## 3. Many small classes separated in one common metric

Use the notation
$$
          u_s=f_L(:,s),\quad v_s=h_L(:,s),\quad c_s=R(:,s),
             \qquad a_{ss'}=\langle u_s,u_{s'}\rangle .
$$
These are sign vectors in three different spaces. Distances are normalized Hamming distances on their respective axes. Define the symmetric weight
$$
      W_{ss'}=1_{\{s,s'\ \mathrm{good},\ |a_{ss'}|\ge2^{-72}\}}
                           \langle V(:,s),V(:,s')\rangle^2 .
$$
We have
$$
     0\le W\le1,\quad \mathbb E_{s,s'}W_{ss'}\ge 2^{-13}/r,
                   \quad \mathbb E_{s'}W_{ss'}\le2^{121}/r.        \tag{4}
$$
For the lower bound repeat the projection of two-class rank §3. The projected occupied tensor has norm at least $1/2-\sqrt\delta-\sqrt{1/128}-\sqrt{2^{-12}}-o(1)>1/8$. Hence the full tensor with columns $u_s\otimes V(:,s)$, zero on discarded columns, has fourth singular sum at least $2^{-12}/r$. Terms with small $|a_{ss'}|$ contribute at most $2^{-144}2^{121}/r$ by the fourth moment of $V$. This proves the claimed mean. For the row bound use the squared operator norm of $V$ against the one column $V(:,s)$ of norm at most one.

On the support of $W$ the calculation of two-class rank (5)–(6), with $\kappa=2^{-72}$, gives
$$
 \min_{\pm}\operatorname{dist}(u_s,\pm u_{s'}),
 \quad \min_{\pm}\operatorname{dist}(v_s,\pm v_{s'})
                        \ \le\ 20\epsilon/\kappa^2,\qquad
 \min_{\pm}\operatorname{dist}(c_s,\pm c_{s'})
                        \ \le\ 5\epsilon/\kappa .                 \tag{5}
$$
The signs in the three comparisons may be chosen separately. With the choices in §1,
$$
            20\epsilon/\kappa^2=20\cdot2^{-16}\theta<\theta/2,       \tag{6}
$$
and the third bound is smaller still.

Call a good $s$ a candidate if its row mean in (4) is at least $2^{-14}/r$. Candidates have density at least $2^{-135}$ in $L$. A ball of radius $1/5$ about a candidate in the projective metric of the $c_s$ vectors contains at most $2^{123}|L|/r$ good labels. Indeed the absolute inner product is at least $3/5$, and the discarded head inner product in absolute value is at most $1/16$ by the two column bounds and orthogonality. Thus the corresponding absolute inner product of residuals is above $1/2$, and the row bound for the squared residual correlations before restricting to $W$ applies.

Take a maximal collection of candidates at pairwise projective distances greater than $1/5$. It has at least $2^{-258}r$ members. For each such centre the support in (4) contains at least $2^{-14}|L|/r$ labels. Split by the three signs in (5), using at most eight bins, and take a largest bin. Keep in each bin exactly
$$
                         q=\left\lceil2^{-19}n/r\right\rceil
$$
members, possible since $|L|\ge n/4$. The bins of different centres are disjoint by the projective distance. Denote the selected classes by $\mathcal C$. Their number lies between $2^{-258}r$ and $2^{19}r$, and their union $L_0$ has size at least $2^{-277}n$. In each class $C$ choose a representative $s_C$ in it. All three ordinary sign distances to the representative are at most $\theta$. In particular the $F$ columns of actual labels can be compared on the whole row set. The vectors $-c_{s_C}$ for different classes are separated by at least $1/5-\theta>1/8$.

## 4. A dense set of actual cells

On $X,Z$ take the vectors
$$
              U_i=(f(i,b))_{b\in B},\qquad
              V_t'=(h(b,t))_{b\in B}.
$$
Keep rows and symbols whose corresponding head at rank $k$ has squared row norm at most $1/16$. Each excluded proportion is below $1/128$ by (3) and its preceding estimate. Just as for the columns in §3, a ball of radius $1/5$ around a kept vector contains at most $2^{123} n/r$ kept points on its own side. Here the row form of orthogonality uses the right singular subspace. This count includes the centre and counts actual vertices, even if some vectors coincide.

Take cells $(i,s,t)$ with $s\in L_0$ and both endpoints kept. Write $C=C(s)$. Further require
$$
       F(i,s_C)=1,\qquad
        \operatorname{dist}(U_i V_t',-c_s)\le\theta.              \tag{7}
$$
The resulting set $D$ has at least $2^{-280}n^2$ cells for large orders. Indeed the total before endpoint restrictions is $(1/2+o(1))n|L_0|$ by the cut, and each endpoint restriction costs at most $(1/256+o(1))n|L_0|$ by the cuts on the chosen sets. The first requirement costs at most $\theta n|L_0|$ by within-class distance. For the second, the full mean distance in measure $2/(n|L|)$ over the actual $L$ cells is at most $\delta/2+o(1)$ by the reversed prediction. Thus at most $(\delta/(4\theta)+o(1))n^2$ cells are lost. In particular $\delta_*/(4\theta)=2^{-322}$ and
$
 |D|/n^2\ge 2^{-277}(1/2-2/256-\theta)-2^{-322}-o(1)>2^{-280}.
$
These estimates hold even though the marks were chosen from the system. Every retained cell satisfies the metric equation with label $-c_{s_C}$ to tolerance $2\theta$, in the exponent-two group of signs on $B$.

## 5. Sampling and compression

Independently draw $m=\lfloor2^{-130}r\rfloor$ rows and $m$ symbols uniformly with replacement. On each side delete all draws of unkept vertices and every kept draw within distance $1/5$ of any other kept draw on that side. Conditional on the two draws of a specified position giving a cell of $D$, the union bound shows it survives with probability at least $1-2m\,2^{123}/r\ge1/2$.

On the surviving rows and symbols use $D$ as the occupied positions, replacing each actual label $s$ by its class $C(s)$. This is a partial Latin table. Two positions in one row with the same class would give two symbol vectors within $4\theta$ of each other, and likewise in a column. All three vertex sets have internally separated labels at distance at least $1/8$. Pad to order
$$
                             M=2^{19}r .
$$
One can give each dummy vertex a fresh separated label in an extra direct summand, with the maximum metric and a discrete distance of one. No dummy appears in a cell.

The expected number of occupied positions is at least $2^{-281}m^2\ge2^{-581}M^2$ for large orders, since $m\ge 2^{-131}r$. The probability of density at least $\alpha$ in this padded table is therefore at least $\alpha$. Apply §7 at tolerance $2\theta\le\eta_*$. The expected number of ordered intercalates is at least $\alpha c_* M^3$ for all large orders.

## 6. Charging an intercalate without summing a fourth free index

An ordered intercalate in the sampled table is determined by the two ordered row draws and its first symbol draw. The other symbol is unique by the partial Latin property of the **class** table. Let the original two cells at this first symbol be $(i,s,t)$ and $(j,s',t)$. The opposite two cells in the compressed intercalate and (7) give
$$
                      F(j,s_{C(s)})=F(i,s_{C(s')})=1 .
$$
If both $F(j,s),F(i,s')$ equal one, the initial triple $(i,j,t)$ is among $o(n^3)$ original double-positive angles by the half hypothesis. The two labels are distinct since the rows are distinct at the same symbol. Otherwise for fixed first cell $(i,s,t)$ at most $\theta n$ choices of $j$ have $F(j,s_{C(s)})=1$ but $F(j,s)=0$. Charge the analogous exception on the other side too. In total at most $(2\theta+o(1))n^3$ initial triples can support an intercalate. The draw indices of its two rows are distinct. Before any pruning these two draws and the first symbol are independent uniform vertices. The expected number of ordered intercalates is therefore at most
$$
                           (2\theta+o(1))m^3.
$$
This contradicts §5. No factor for the number of choices of a second symbol, nor for the size of a class, enters the upper bound. This proves (1) with (6).


## 7. Appendix. A choice of the two intercalate constants

Here is the quantitative version of [binary labels §§2–4](../binary-labels.md) used above. Use additive notation for an abelian group of exponent two with translation-invariant metric. Assume all three parts have size at most $M$, with labels separated by at least $1/8$ within each part. Assume at least $\alpha M^2$ occupied positions in a partial Latin table and distance at most $\eta_*$ between the sum of input labels and the entry label at each occupied position. For sufficiently large $M$ there are at least $c_*M^3$ ordered intercalates, meaning two distinct ordered rows and two distinct ordered columns with both opposite pairs of entries equal.

Use the following finite parameters:
$$
\begin{gathered}
    p=\alpha^3/4096,\quad C=8/(\alpha p^2),\quad
    c=\alpha^2/(256C),\quad C_4=(C/c)^4,\quad
    J=\lceil16C_4/\alpha\rceil,\\
    C_2=(C+1)(1+64/\alpha^2)2^J,\qquad d_0=\alpha^2/64,
       \qquad d=d_0/C_2^2,\\
    m_0=\operatorname{DHJ}(4,d/2),\qquad R_*=1024(m_0+2),\\
    \boxed{\quad \eta_*=\frac{1}{1000R_*},\qquad
                   c_*=\frac{d\alpha d_0}{64\cdot 5^{m_0}} .\quad} \tag{8}
\end{gathered}
$$
Here $\operatorname{DHJ}(4,d/2)$ is any dimension at which every subset of $[4]^{m_0}$ of density at least $d/2$ contains a combinatorial line. Existence is the only external theorem used in this appendix. The least such dimension is a finite computable specification by exhaustive search. We do not evaluate it.

### A. Small covers

Discard rows of degree below $\alpha M/2$. At least $\alpha M/4$ columns then have degree at least $\alpha M/4$, by the remaining edge count. Call an ordered pair of rows poor if they share fewer than $pM$ columns. The sum over columns of the number of poor pairs in the neighbourhood is at most $pM^3$. Some such large column with $m'\ge\alpha M/4$ neighbours thus has at most $4pM^2/\alpha$ poor pairs. Remove from its neighbourhood the rows with more than $m'/4$ poor partners there. At most $16pM^2/(\alpha m')\le\alpha M/64$ rows are removed. Write $A$ for the remaining row labels, with $|A|\ge\alpha M/8$.

Between any two rows in $A$ there are at least $(m'/2)p^2M^2\ge M^3/C$ walks of length four in the occupied position graph. Choose a middle row in the original neighbourhood good with both and then two common columns. Their four output labels sum within $4\eta_*$ of the two end labels' sum. At a fixed first row these four outputs determine the walk by Latin uniqueness. For a list of pair sums more than $8\eta_*$ apart, choose one representation per sum. Their output lists are disjoint, so there are at most $CM$ such sums. This gives a cover of $A+A$ by $CM$ balls of radius $8\eta_*$.

Assign the ordered pairs to covering centres. At most $CcM^2$ pairs are in classes of size below $cM$, less than half of $|A|^2$. Choose $a_*\in A$ with a set $D_0\subseteq A$ of at least $\alpha M/16$ partners in large classes. For each $a\in D_0$, the sum $a+a_*$ has at least $cM$ ordered representations to accuracy $16\eta_*$ in $A+A$.

For four such $a_i$, choose those representations $x_i+y_i$ independently and record the covering centres of $y_i+x_{i+1}$ cyclically. These centres sum within $96\eta_*$ of the sum of the $a_i$. For fixed $a_i$ and centres there are at most $M$ choices of the original representations. Choose $x_1$ and successively use the two approximations and separation to recover the other vertices uniquely. Thus every such sum has at least $c^4 M^3$ centre tuples, out of at most $(CM)^4$. A packing at distances greater than $192\eta_*$ gives a cover of $4D_0$ by $C_4 M$ balls of that radius.

Choose a maximal $P\subset 3D_0$ whose translates $p'+D_0$ are pairwise at distance greater than $384\eta_*$. Each translate is internally separated. Their union thus has size at most $C_4 M$, so $|P|\le J$. Maximality gives
$$
          3D_0\subset P+2D_0+\operatorname{Ball}(384\eta_*).
$$
Induction gives for $j\ge2$,
$$
          jD_0\subset \langle P\rangle+2D_0+
                         \operatorname{Ball}(384(j-2)\eta_*).
$$
The generated subgroup has at most $2^J$ elements by exponent two.

Retain columns $B_0$ having at least $\alpha |D_0|/4$ incidences on these rows. There are at least $d_0 M^2$ remaining positions $E_0$ by the original row degrees. Select a maximal set of columns with disjoint sets of outputs on $D_0$, of size at most $64/\alpha^2$. Each other retained column shares an output with one of them, so its label lies within $2\eta_*$ of a selected column label plus a sum from $2D_0$. Consequently for $0\le j\le m_0$ both $D_0+jD_0$ and $B_0+jD_0$ admit covers by at most $C_2M$ sets of diameter at most $R_*\eta_*$. Indeed the larger ball diameter needed is at most $2(2+8+384m_0)\eta_*$. Use singletons for $D_0$ when $j=0$.

### B. Independent samples and the line

Draw $(a,b)$ uniformly from $E_0$ in label coordinates, and $g_i,g_i'$ independently uniformly from $D_0$ for $i\le m_0$. Write $h_i=g_i+g_i'$. Index an array by subsets $u,v$ of $[m_0]$. Mark $(u,v)$ if
$$
        \left(a+\sum_{i\in u}h_i,\ b+\sum_{i\in v}h_i\right)
$$
is within $R_*\eta_*$ in each coordinate of a point of $E_0$, which is unique by separation. For each fixed $u,v$, first use just $g_i$ in the displayed expression. Assign the result to one of at most $C_2^2 M^2$ product bins from A. An independent copy with $(a',b'),g_i'$ lands in the same bin with probability at least $1/(C_2^2 M^2)$ by Cauchy. Conditional on $(a,b)$ and all the directions $g_i,g_i'$, a collision requires the mark and determines $(a',b')$ if possible. Hence each point is marked with probability at least $|E_0|/(C_2^2 M^2)\ge d$.

The probability of marked density at least $d/2$ is at least $d/2$. By the definition of $m_0$ there is then a line given by a nonempty variable set $I$ and fixed bits outside $I$. Its four near positions form a rectangle by separation. The two row labels sum within $2R_*\eta_*$ of $\sum_{i\in I}h_i$, as do the column labels. Thus opposite entries have distance at most $(4R_*+2)\eta_*<1/8$, so are equal.

For each of at most $5^{m_0}$ lines, a repeated row or column on the marked event forces a specified $g_i$, $i\in I$, given all other directions. The ball of possible values has radius $2R_*\eta_*$ and hence contains at most one label. For large $M$ at least $d/4$ probability remains with a nondegenerate marked line. For a fixed ordered rectangle and a fixed line the same conditioning fixes at most one $g_i$ by the row sum. Given the directions the initial occupied position is unique by separation. The probability for this line and rectangle is at most $1/(|D_0||E_0|)$. Summing gives at least $(d/4)|D_0||E_0|/5^{m_0}\ge c_* M^3$ ordered intercalates as required. The argument does not assert numerical smallness of the threshold order at which these constants apply.


## 8. Correction and finite audit

The preliminary choice $\delta_*=2^{-20}\epsilon$ failed the density bound in §4. It charged $2^{-182}$ in full units, larger than the guaranteed pre-trimming density. The repaired choice $2^{-160}\epsilon$ charges $2^{-322}$ and is used throughout. [Exact margins and finite checks](check_sampled_predictions.py) also covered 6,684 draws with replacement, of which 5,877 needed pruning, 3,704 ordered intercalates including 86 representative discrepancies, and 55,296 marked lines, of which 39,936 were nondegenerate. They test the finite reductions only.

The main application has a substantially shorter proof. The old [weighted glue](weighted-glue.md) applies after interchanging the first two parts of the test host. See [active six-cycles](active-six-cycles.md) for this point and a numerical improvement. No DHJ input is required for the preferred bound. The present appendix records the alternate metric argument.

