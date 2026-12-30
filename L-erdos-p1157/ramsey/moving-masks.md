# Averaging on different positive sets for different groups of labels

[PROOF, provisional hand proof] The application is the directed comparison in [one-way masks](one-way-masks.md). The common strip in [component packing §4](component-packing.md) is not needed for the rank argument. We use a weaker version of the angle premise in [weighted grid §1](weighted-grid.md) made possible by [grid crosses](grid-crosses.md).

## 1. One occupied crossing test is enough

Under [weighted grid (1)](weighted-grid.md) on the connected pattern with a $K_{3,3}$ subdivision, write $K(x,i,z)$ for a single branch table. Let $U(x,i)$ be a zero-one mask, with $K$ supported on $U=1$. The hypothesis
$$
     \mathbb E_{x,x',i,i',z}
           K(x,i,z)K(x',i',z) U(x,i')U(x',i)=o(1)                  \tag{1}
$$
suffices to imply $\mathbb E\prod_r K_r=o(m)$ in the notation there. The hypothesis only counts two positive crosses in one orientation, with independent repetitions.

Indeed repeat the sampling with $h=\lfloor m/(12e)\rfloor$ points per variable and inclusion probabilities $K_r/m$. If the conclusion failed, the cited proof would give $\Omega(h^4)$ grids in the sampled branch with probability bounded below. By grid crosses applied in one colour this implies $\Omega(h^3)$ ordered pairs of cells at a common symbol, with distinct row indices and distinct label indices and both crosses occupied. Both crosses have mask one. The expectation of the masked pairs before deletion is bounded by $h^5/m^2$ times the left side in (1). The two cell coins are independent for distinct index pairs, regardless of possible value repetitions. This is $o(h^3)$, a contradiction.

## 2. A moving positive mask

For a partial Latin square $E(x,j,z)$ of order $n$ use its $XY$ projection $F(x,j)$ and assume $C_Z=o(n^3)$ as in grid crosses. Let $\Pi_{ij}\ge0$ have all ordinary row and column sums at most one with $\max\Pi_{ij}\le m/n$, $m\to\infty$. Suppose
$$
       \epsilon=n^{-2}\sum_{x,i,j} U(x,i)\Pi_{ij}(1-F(x,j))=o(1).
                                                                    \tag{2}
$$
No test is made at $U=0$. Define
$$
              K(x,i,z)=nU(x,i)\sum_j\Pi_{ij}E(x,j,z).
$$
All three normalized line sums are at most one by Latin uniqueness and the two substochastic bounds. Entries are at most $m$. The left side of (1) is bounded by
$$
                        \frac{C_Z+|E|}{n^3}+2\epsilon.             \tag{3}
$$
To check this, start with two original cells $(x,j,z),(x',j',z)$ and resample $i,i'$ by the indicated column weights. Both genuine crosses $F(x',j)=F(x,j')=1$ are covered by the first term, including equal cells. Otherwise for the error at the first one fix $x',j,i$ with $U(x',i)=1$ and $F(x',j)=0$. There are at most $n$ choices of $z$ and it determines $x,j'$ if defined. The other column weights sum to at most one. Divide by $n^3$ and repeat for the other error.

Consequently any matrices $C_i$ with $|C_i(x,z)|\le K(x,i,z)/n$ have both crossed fourth traces $o(m)$ for the uniform law of $i$, by the same 16-node expansion as [weighted grid §2](weighted-grid.md). No common positive set or global consistency of the other bits is assumed. By [crossed spectrum §6](crossed-spectrum.md) there is an output space $W$ of dimension $o(m)$ such that
$$
       \sup_{\|y\|,\|v\|\le1,\ y\perp W}
              \mathbb E_i|\langle y,C_i v\rangle|^2=o(1).          \tag{4}
$$
There is an analogous input space. Norms on vectors use probability. Both conclusions allow any fixed finite list of such families by summing the spaces.

## 3. Applying this to a directed selection

Work in the half regime with $N=o(n^3)$ and a putative positive-density directed comparison. Use [one-way masks (1)–(4)](one-way-masks.md), with one scalar class already absorbed. For a pivot $j$ write $Q_j,R_j$ also for the sets cut out by the two negative bits on $X,Z$. Thus $Q_j\subseteq A_j$, $P_j Q_j=R_j\subseteq B_j$.

Take disjoint groups $g$ of good pivots with the following properties for some fixed $\delta>0$ and $M\to\infty$.

1. Their union has size at least $\delta n$ and each group has size at least $n/M$.
2. Each has a reference $i$ with $U_g=Q_i,\ V_g=R_i$, both of size at least $\delta n$, and a set $S_g$ of at least $\delta n$ selected targets of $i$.
3. For each member $j$, the symmetric differences $Q_j\triangle U_g$ and $R_j\triangle V_g$ are $o(n)$ uniformly. The references have $o(n^2)$ reverse errors in (3) of one-way masks per reference, and all members have $o(n^2)$ ordinary flip errors per member.

One can always take singletons with $M=n$ after trimming in the positive-density case. More generally a cover of a fixed fraction of high-degree pivots with negative sets of positive size by $m_0$ sufficiently small **fixed** radius balls in the $Q$ distance gives such groups with $M=O(m_0)$. Indeed in each ball choose a maximal list with pairwise target overlaps less than $\sigma n$ for $\sigma$ smaller than half the square of the lower degree fraction. The list has bounded length by Cauchy applied to the sum of its target indicators. Assign each member to a reference with overlap at least $\sigma n$, allowing self-assignment. At ball radius below $\sigma/4$ in full normalized Hamming distance the last argument of one-way masks §2 gives property 3 uniformly after the stated trimming. Discard groups smaller than a sufficiently small constant times $n/m_0$. Here $m_0$ must diverge since $Q_j\subseteq A_j$ and the cut of $F$ excludes a common nearly occupied set of fixed positive size for a positive fraction of labels.

### Extending the reference on the negative part

For $j$ in $g$,
$$
  f(x,k)=-h(k,P_j x)\quad
     (x\in U_g\cap A_j,\ k\in S_g)                                \tag{5}
$$
has $o(n^2)$ errors uniformly in $j$, even though $j$ need not select $k$. On positions with $F(x,k)=1$, the reference reverse identity gives $P_k x\in V_g$ outside the reference errors. The switch to $R_j\subset B_j$ costs at most $n|V_g\setminus R_j|$ by injectivity at $k$. Thus $H(j,P_k x)=1$ and the row flip gives $h(k,P_j x)=-1$ outside the flip errors. For missing positions use the two cuts exactly as in [symmetric centres §3](../symmetric-centres.md). In the sum over $k\in S_g$ at any such row $x$, the contributions of $f(x,k)+h(k,P_j x)$ are nonnegative on active and nonpositive on missing positions. Its row sums have total absolute value $o(n^2)$ by the cuts and injectivity at $j$. This fills the remaining positions. The uniformity only requires the cuts on one fixed target set at a time.

Use the class-averaging $\Pi$ zero outside the groups and $U(x,i)=1_{U_g}(x)$ for $i\in g$, zero otherwise. Property 3 proves (2). For $i\in g$ put
$$
        C_i=1_{U_g}\frac1{|g|}\sum_{j\in g} M_j,\qquad
             (M_j v)(x)=1_{A_j}(x)v(P_j x)
$$
and take zero elsewhere. These matrices meet (4) with $m=M$. We may drop entries with $P_j x\notin V_g$ as well, at a cost $o(n)$ per $j$ by property 3. With this latter choice the transposes have the same form up to $o(n)$ omitted entries per original matching.

## 4. Recovering products despite the moving mask

Write $w_g=|g|/n$, and for each fixed $b\ge1$ put
$$
 \begin{split}
 u_{\mathbf k}(x)&=\prod_{l=1}^b f(x,k_l),\qquad
 v_{\mathbf k}(z)=\prod_{l=1}^b h(k_l,z),\\
 a(x,\mathbf k)&=\sum_g w_g 1_{U_g}(x)1_{S_g^b}(\mathbf k).
 \end{split}
$$
All norms below use full uniform measures unless specified. The array $a u$ admits rank $o(M)$ approximation with vanishing squared error, viewing $x$ and $\mathbf k$ as the two axes. Indeed by (5), averaging the sign products on the selected groups and using Jensen,
$$
     a(\cdot,\mathbf k)u_{\mathbf k}
        =(-1)^b\mathbb E_i 1_{\{\mathbf k\in S_{g(i)}^b\}} C_i v_{\mathbf k}
                         +o_{L^2(x,\mathbf k)}(1),                 \tag{6}
$$
with terms off the groups zero. Missing rows of a group cost $o(1)$ in full mean by property 3. For each tuple take the normalized residual of the main term off $W$ in (4). Cauchy bounds its norm by the square root in (4), uniformly in the tuple. Projection onto $W$ proves the rank assertion.

The following division step requires no positive lower bound on $a$. If $A$ is a rank $o(M)$ approximant in (6), fix an integer $r\ge1$ and multiply entrywise by
$$
                   p_r(a)=\sum_{d=0}^{r-1}(1-a)^d .
$$
Each factor $1-a$ is an average of matrices of rank at most two and entries in $[0,1]$, by drawing $g$ with probability $w_g$ and using the constant one for the leftover mass. Independent products give rank at most $2^d$ per sample by entrywise multiplication. Average $L$ independent samples of the sum defining $p_r$. The resulting matrix $B$ has rank at most $L(2^r-1)$, entries at most $r$ in absolute value and expected squared approximation error at most $r^2/L$. Hence for some choice
$$
 \mathbb E a |u-BA|^2
      \le 3/(2r+1)+3r^2/L+3r^2\mathbb E|au-A|^2,                 \tag{7}
$$
where $BA$ is entrywise. Use $a(1-a)^{2r}\le1/(2r+1)$ for the first term, $|au|\le1$ for the second and $|B|\le r$ for the third. The rank is at most $L(2^r-1)\operatorname{rank} A$. Take $r,L\to\infty$ sufficiently slowly. This gives a rank $o(M)$ approximation to $u$ in the measure weighted by $a$.

The error is the sum over $g$ with weights $w_g$ of the errors restricted to $U_g\times S_g^b$ in full denominators. The identical argument on the transposes with $V_g$ works since the two restrictions on $C_i$ in §3 lose only $o(n)$ edges per $j$. Thus for all but $o(1)$ mass of groups, with tolerances chosen by a slow diagonal, both of
$$
      (f(x,k))_{k\in S_g}^{\otimes b}\quad(x\in U_g),\qquad
      (h(k,z))_{k\in S_g}^{\otimes b}\quad(z\in V_g)
$$
admit rank $o(M)$ approximation in every fixed degree, in the corresponding restricted probability norms. Here one takes row spans of the approximants. All three restrictions have fixed positive lower density.

Finally the original directed comparisons on the **whole host** give the sparse frames for both sign tables by [transport obstruction §§2–4](transport-obstruction.md), using inverse matchings on the second side. Hence for any fixed tolerance and fixed allowed exceptional fraction, on a typical such group the rows on $U_g$ and columns on $V_g$ are each covered on $S_g$ by $o(M)$ sign balls after the allowed deletion. This is the finite tensor packing step in [component packing §4](component-packing.md). Its frame constants are uniform on all strips of the displayed minimum density. No growth assumption on $N/n^2$ is used here.

## 5. Scope

This gives simultaneous compression on the two paired parts particular to each reference. It does not give a new full $Q$-column cover. In particular the angular transpose of the first cover at $t$ describes $f(\cdot,j)$ only on $N_t^{-1}S_g$. It gives no direct membership test for $Q_j$ inside the positive positions of that column. Forward transport of these shadow probes uses incoming neighbourhoods of the labels in $S_g$, whereas the defining conservation of $Q_j$ uses outgoing neighbourhoods at the pivots. These need not agree. The arbitrary directed comparison at subcubic count remains open.

## 6. Checks

[DATA] [check_moving_masks.py](check_moving_masks.py), seed 1157272, checked the three line sums and (3) on 320 thinned tables and mixtures of partial permutations, and the defect inequalities for (5) on 19,275 rows. There were 66,950 rational tests of the scalar identities behind (7). The same run checked the uncut-mass bound of [Gram weights §5](gram-weights.md) on 40,800 cuts. The limiting approximation and covering statements are hand proofs.
