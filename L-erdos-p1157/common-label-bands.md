# Common spectral intervals from the two orientations of the lift

[PROOF, provisional hand proof] The positive-area test in [label product bands](label-product-bands.md) gave a choice of bands depending on the probe. The [spread model](spread-label-model.md) shows why the earlier inputs alone are insufficient to make this choice global. With [all cells (1)](all-cells.md) in both orientations, a bounded number of bands common to the entire matrix capture all but an arbitrarily small amount of energy.

## 1. Statement

Use the half regime, $N=O(n^2)$ and a symmetric simple label graph $D$ with $\mathbb E DK_3=o(1)$. Assume local saturation on $I\times J$, i.e. both densities are bounded below and $\mathbb E_{I\times J}D=1/2+o(1)$. Put $q(s,k)=2D(s,k)-1$ there. Extend it by zero to the full label parts. All norms are probability norms on the full parts. Singular values are those of the matrix divided by the square root of the product of its dimensions. Group the singular indices $2^j,\ldots,2^{j+1}-1$ in a band $j$, including an incomplete last band. Write $M_j$ for the matrix of the band of $M$, with any consistent choices in ties, and $e_j=\|M_j\|_2^2$ in normalized entry norm.

For $M=q$,
$$
            \boxed{\quad \lim_{u\downarrow0}\limsup_n
                        \sum_{j:e_j\le u} e_j=0 .\quad}           \tag{1}
$$
In particular,
$$
          \liminf_n\ \max_r \sqrt r\,\lambda_r(q)>0.              \tag{2}
$$
Indeed the energy on the rectangle is bounded below, and $e_j\le 2^j\lambda_{2^j}(q)^2$. Given an error allowance, (1) retains at most $1/u$ bands, without any restriction on how many other bands lie between them. The retained starting ranks diverge, by the cut bound on $q$ and hence vanishing operator norm. They are $O_u(1+\min(\tau_A,\tau_B))$ by [matching selectors (1)](matching-selectors.md) in both orientations, where $A,B$ are the full cell marks of the two label sets. In particular these ranks are sublinear.

In fact (1) holds for each pair of fixed positive integers $a,b$ and
$$
 M(\mathbf k,\mathbf s)=1_{J^b}(\mathbf k)1_{I^a}(\mathbf s)
       U(\mathbf k)V(\mathbf s)\,
             \Phi\big((q(s_i,k_j))_{i\le a,j\le b}\big),           \tag{3}
$$
with any real truth table $\Phi$ and masks $U,V$ bounded by one in absolute value. Use the independent product measures on each full label tuple before masking. There is no requirement that the masks have product form within either tuple. The claim that the bands escape every fixed rank need not hold for arbitrary truth tables.

## 2. A small-column estimate

Here is the analytic input. Let $L$ be a partial Latin table on three parts $K,Y,Z$ each of order $m$. Let $s$ range over a separate probability space, finite of any size. Use $k=k(y,z)$ on its real cells. Suppose $M(k,s)$ has entries bounded by one, and that
$$
              1_L(y,z)M(k(y,z),s)                                 \tag{4}
$$
is approximable on the three pairs $sy,sz,yz$ in the sense of all cells §1, uniformly along a sequence. Suppose also that $M$ is supported on labels $k$ of degree at least $\eta m$ for some fixed $\eta>0$. Then with $a_j(s)=\|M_j(\cdot,s)\|_2$,
$$
     \lim_{\delta\downarrow0}\limsup_n
          \sum_j \mathbb E_s a_j(s)^2 1_{\{a_j(s)\le\delta\}}=0.    \tag{5}
$$
The index $n$ here simply tracks the sequence. The same holds if the set of low-degree labels supporting $M$ has density $o(1)$.

Use
$$
          Z_j=M_j 1_{\{a_j(s)\le\delta\}},\qquad Z=\sum_j Z_j .
$$
The pieces are orthogonal within each column, even with these different column masks. Thus $\langle Z,M\rangle=\|Z\|_2^2$ is the sum in (5), and every column of $Z$ has norm at most one. For each band the rank is at most $2^j$ and the operator norm at most $2^{-j/2}c_j$ where $c_j=2^{j/2}\lambda_{2^j}(M)$. This uses the operator contraction of a column mask separately on each band. By charging the preceding interval, $\sum_j c_j^2\le3$.

The three-pair test of $1_L Z$ tends to zero as $\delta\downarrow0$, uniformly in the orders. In detail let $P(y,s),Q(z,s),C(y,z)$ be bounded by one. Test the lift against $PQC$. Decompose $P,Q$ into their own dyadic singular bands, leaving $C$ intact. For a triple of pieces, use rank on the lowest band, operator norm on the highest, and column norms on the remaining band and the lowest. The bound at indices $i\le l\le j$ is
$$
           2^{-(j-i)/2} c_j^{\rm high}
           \left(\mathbb E_s (a_i^{\rm low})^2(a_l^{\rm middle})^2
                                                     \right)^{1/2}. \tag{6}
$$
Here $a$ always denotes the relevant piece's column norm. This is [matching scales (6)](matching-scales.md). To see it fix the third Latin coordinate belonging to the middle factor, transport the lowest along its partial matching and multiply its columns by the middle entries. Include $C$ on that matching. The rank does not increase. Pair by nuclear norm against operator norm, then use Cauchy over the fixed coordinate, dropping the matching restriction in the squared norm. This works for each permutation and does not change the measure on $s$.

For fixed offsets the sum of (6) costs at most $\sqrt{3}\,2^{-(j-i)/2}$ by the square sums. In the range of width at most $H$, instead use rank and operator on $P,Q$ and leave $Z_j$ as the third factor, whose column norm is at most $\delta$. For each pair of offsets relative to the index on $P$, Cauchy gives at most $\sqrt3\,2^{H/2}\delta$. Thus a uniform bound is
$$
  6\sqrt3\sum_{d>H}(d+1)2^{-d/2}
                  +(2H+1)^2\sqrt3\,2^{H/2}\delta .                \tag{7}
$$
Choose $H$ large and then $\delta$ small. The only approximation of (4) needed is at fixed accuracy, chosen **before** these parameters. Indeed the lift of $Z$ has normalized norm at most one. Test it against (4) multiplied by $m/\deg_L(k)$ on the eligible cells, zero elsewhere. This is still approximable on three pairs, since the extra bounded factor belongs to the cell. The pairing is exactly $\langle Z,M\rangle$ on the eligible labels. Any omitted $o(1)$ mass of labels costs $o(1)$ by Cauchy. Approximate the bounded test at arbitrarily small fixed $L^2$ error and use (7) for each term. This proves (5).

## 3. Two successive restrictions give common bands

This step is finite and uses only bounded entries and the singular bands. Suppose (5) holds and also holds for rows, writing $b_j(k)=\|M_j(k,\cdot)\|_2$. Denote the two sums in (5) by $E_c(\delta)$ and $E_r(\delta)$. For any set of indices $L$ form
$$
      P_L=\sum_{j\in L} M_j 1_{\{a_j>\delta\}},\qquad
      Q_L=\sum_{j\in L} M_j 1_{\{a_j>\delta\}}1_{\{b_j>\gamma\}}.
$$
For $M_L=\sum_{j\in L}M_j$, column orthogonality and then pointwise Cauchy give
$$
       \|M_L-P_L\|_2^2\le E_c(\delta),\qquad
       \|P_L-Q_L\|_2^2\le\delta^{-2} E_r(\gamma).                 \tag{8}
$$
The second bound uses at most $\delta^{-2}$ surviving terms at any column because their squared column norms sum to at most one. It does not assert orthogonality after restricting rows.

Take $L=\{j:e_j\le u\}$. By independence of the row and column coordinates, and Markov in each,
$$
       \Pr(Q_L\ne0)\le\sum_{j\in L}\frac{e_j^2}{\delta^2\gamma^2}
                                \le\frac{u}{\delta^2\gamma^2}.
$$
Put $E=\sqrt{E_c(\delta)}+\delta^{-1}\sqrt{E_r(\gamma)}$. Since $\|Q_L\|_2\le1+E$, pairing with the original bounded matrix gives
$$
          \sum_{j\in L}e_j=\langle M,M_L\rangle
                       \le E+(1+E)\frac{\sqrt u}{\delta\gamma}.    \tag{9}
$$
Choose $\delta$ first, then $\gamma$ in terms of it, and finally $u$. This proves (1). In particular one cannot infer this argument from a single large band per column. The full small-band energy in (5) is needed on both axes.

## 4. Checking the two inputs

Use the table of actual row-symbol cells with entry $k$ and the full label axis, first on the $J$ side. Apply all cells (1), with $s$ extended by zeros off $I$. Degrees are $(1/2+o(1))n$ outside $o(n)$ labels by the half cuts. This proves (5) for $q$. Reverse the sides, using symmetry of $D$, to get the other estimate.

For (3) take the $b$-fold direct product of the actual Latin table. Its three parts each have size $n^b$. All but $o(n^b)$ label tuples have degree at least $3^{-b}n^b$. No small-witness assertion for the direct product is needed. The lift of each sign entry $q(s_i,k_j)$ on the corresponding mark is approximable on the three enlarged pairs $(\mathbf s,\mathbf y),(\mathbf s,\mathbf z),(\mathbf y,\mathbf z)$, by (1) of all cells and independence of the tuple coordinates before masks. The two masks are allowed, since the entire label tuple $\mathbf k$ is specified by the cell. Expand the truth table by its finite multilinear expansion and include the domain indicators. This proves (4) in this orientation. The $a$-fold product table gives the reverse orientation. Thus (9) applies without restrictions on the masks within either part.

In particular the spread example fails the full prediction property, although it passes the hereditary three-variable lower bounds used in label product bands. The obstruction (2) is a necessary condition in the local saturation problem. At present it does not exclude a matrix with a bounded number of moving scales at each precision.

## 5. Finite checks

[DATA] [Checks](code/check_codex_common_label_bands.py) use exact orthogonal columns of integer multiples of Householder reflections, including rectangular systems with ties. Of 432 successive restrictions, 208 incur both losses and 302 have nonzero final support. The tests include the three separate charges giving (9) before taking square roots. The six rank/operator orders in (6) passed 7,560 comparisons with a column mask in one band, of which 7,422 had nonzero score. They do not test asymptotic approximability.
