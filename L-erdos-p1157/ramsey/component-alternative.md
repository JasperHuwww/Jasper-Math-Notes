# An alternative with no six-block assumption

[PROOF, provisional, depends on the new argument in six-block-gap] This note isolates what the argument gives when the target size is larger. The hypotheses here are on degrees and components. Small counts at a larger target need not imply either hypothesis.

**Strongest version.** Section 6 proves (1) for every fixed coverage floor strictly above $1/8$, including $1/7$. Section 5 first lowers the strict lower endpoint to $1/7$. The intermediate argument and its boundary examples are retained for independent checks.

## 1. Uniform alternative

Let $p$ be four-set coverage in a partial $S(4,5,n)$ and $B$ the number of unordered angles outside full simplex components as defined in [simplex squares](simplex-squares.md). Write $d_T$ for block degrees of triples. On every closed interval $J\subset(3/19,1/6)$ there are $\gamma>0,n_0$ such that
$$
      p\in J,\quad n\ge n_0
      \quad\Longrightarrow\quad
      \frac{B}{n^5}+\mathbb E_T\left(2d_T/n-p\right)^2\ge\gamma.    \tag{1}
$$
This includes systems with arbitrarily many six-block witnesses. More generally the same statement with $p\ge\inf J$ follows by the outside budget excluding $p>4/25+o(1)$ when $B=o(n^5)$, as shown below.

Otherwise take a subsequence with $p\to d\in J$ and both errors tending to zero. The only consequences needed from [full angle](full-angle.md) in the two new notes are the negligible number of angles outside full simplices and the degree condition. The five-set property follows directly since three owners recover their base set on a good angle. The inversion of simplex squares §2 gives completion count $dn/4+o(n)$ in mean over covered faces, since for constant $d_T\sim dn/2$ the linear combination is $4(dn/2)/3-10(dn/2)/12=dn/4$. Thus [link support](link-support.md) and [the strict gap proof](six-block-gap.md) apply with variable $d$ as follows.

* In the support classification an isolated quarter square would have mass $4d$, with $0<1-4d<3d$ since $d>1/7$. Thus all limit values are zero or $1/2$.
* For a marked near-bipartite support neighbourhood, the forced first component leaves $s=1-3d$. The four-clique inequality $3s\ge10d$ fails since $d>3/19$. A second component leaves $0<1-6d<2d$. This is impossible by regularity.
* The remaining argument uses only positive fixed $d$ and the strict comparisons just checked. This proves (1).

For the outside budget let $A=\sum_T\binom{d_T}2$ and let $M$ count blocks. A good component uses exactly 25 distinct pairs of a block and an outside point, paying for ten unordered angles. Distinct components use disjoint pairs, as is immediate from the angle links. Thus $5(A-B)/2\le(n-5)M$. On the other hand
$$
    2A\ge10M\big((n-3)p/2-1\big)
$$
by Cauchy. These show $p\le4/25+o(1)$ when $M=\Omega(n^4)$ and $B=o(n^5)$. In particular by compactness, (1) holds over $p\ge p_0$ for every fixed $p_0>3/19$.

The alternative also exhibits a finite tradeoff at $k=6$. Write $V=\mathbb E_T(2d_T/n-(n-3)p/n)^2$. By [old points §2](old-points.md) at most $X=15N_6+2M$ angles are discarded. Every retained nonfull component has $m\le5$, at most nine angles and $C\ge m$. It spends $2A_K+C$ outside pairs, exceeding $5A_K/2$ by at least $A_K/18$, since $C\ge5A_K/9$ (use the clique bound for $m\le4$). A full retained component is a simplex by full angle §2. Hence
$$
   \frac52 A+\frac{B}{18}\ \le\ (n-5)M+\frac{23}{9}X,\qquad
   2A=10M\big((n-3)p/2-1\big)+\frac{n^2}4\binom n3 V .              \tag{2}
$$
In the first inequality discard at most $5/2+1/18=23/9$ per omitted angle. This gives another derivation of the strict gap using (1) near $4/25$. No extraction of a numerical $\gamma$ from compactness is claimed.

## 2. What breaks below $3/19$

Assume instead the two errors in (1) tend to zero at fixed limiting $1/7<d\le3/19$. The support classification, connectivity and common half sections still hold. We record an extra rigidity statement valid throughout $1/8<d<1/6$. In a binary kernel with the degrees and edge codegrees of (1) in six-block-gap, **either** a typical marked vertex belongs to an isolated complete tripartite component with each part of measure $d$, **or** every bipartition of its neighbourhood has internal mass at least a constant $\xi(d)>0$. Here and below belonging to the component means having its prescribed row type, so the statement is insensitive to an exceptional null set. The assertion holds for split bipartitions too.

To check the uniform claim, suppose there is a sequence violating it. As in §3 of six-block-gap, after relabelling one finds parts $A_1,A_2,A_3$ of size $d$ with $o(1)$ total error from an isolated complete tripartite component. Indeed the limit has those values exactly, and cut convergence on the constant rectangles of value zero or one gives $L^1$ convergence there. The marked neighbourhood is close in measure to $A_1\cup A_2$. In the split case one may first take a deterministic cut with no larger error in the limit. To do so approximate the split probabilities by their averages on a partition of tiny pieces refining a good step approximation to the kernel, then choose sides independently per piece. The diagonal pieces cost at most the largest piece measure. Thus work with the original unsplit kernels.

Let $D=A_1\cup A_2\cup A_3$. Outside a set of $o(1)$ vertices, rows in $A_i$ differ by $o(1)$ uniformly in $L^1$ from the indicator of $D\setminus A_i$, and rows outside $D$ have $o(1)$ mass in $D$. Call the remaining vertices typical on their respective sides. For almost every vertex $w$, even an atypical one, its neighbours satisfy the common-neighbour identity with it almost everywhere. Put $p_i=\int_{A_i}H(w,z)\,dz$ and $p=\sum p_i$. If $w$ sees a positive measure of typical vertices outside $D$, then $p\le d+o(1)$. If it also sees typical vertices in $A_i$, then $p-p_i=d+o(1)$ and $p_i=o(1)$. The other indices either obey the same bound or contain only atypical neighbours of $w$, also of measure $o(1)$. This contradicts $p\ge d-o(1)$. So each row sees typical vertices on just one side. Since the exceptional set is small and the row mass is $2d$, one side must occur.

This separates the space into two parts, each differing by $o(1)$ in measure from its initial side. Two rows of opposite types have inner product $o(1)$, so there are no positive-measure cross edges. The first part has measure $3d+o(1)$ and hence satisfies the strict four-clique exclusion $3|D_{\rm new}|<10d$ for large orders. The weighted-neighbourhood argument of six-block-gap §3 now forces an isolated complete tripartite component in this part. The leftover there has measure $o(1)<2d$ and is empty up to null sets. The marked row sees a positive measure of typical vertices of this part and agrees with a component row by the degree and common-neighbour identities. Explicitly its masses on the three exact parts sum to $2d$, and any positive one must equal $d$ by taking a neighbour there. This is the excluded first case.

## 3. A synchronized component requirement

In the exchangeable representation of six-block-gap, for almost every triple mark $P_{abc}=1$ if its extension kernel $L_T$ is complete balanced bipartite up to null sets. Equivalently its triangle integral vanishes, by regularity and the weighted argument in §3 there. For each of its three choices of anchor, this means precisely that the third state belongs to an isolated complete tripartite component in that anchor's support. The forward implication uses the two-side argument of six-block-gap §3 with zero error, and the reverse is immediate. One can test the triangle integral directly, so no measurability of a choice of component representatives is required.

For almost every active four-set all four of its triples have the same mark. Indeed two triples sharing $ab$ have third states adjacent in $H_{ab}$, so either both or neither is in such a component. For a given anchor there is room for at most two of these components and two would leave a positive remainder $1-6d<2d$. Thus there is at most one. Define $J_{ab}$ by whether the component is present. Equivalently
$$
          \mathbb E[P_{abc}\mid v_a,v_b,u_{ab}]=3d\,J_{ab}.          \tag{3}
$$

There is a countable partition of the vertex-label interval into positive-measure classes up to null sets such that, for almost every $a,b$ in the same class and almost every $u_{ab}$, one has $J_{ab}=1$. To prove it choose the predictor tolerance $\delta$ in six-block-gap §§5–6 so that $32\delta/d^2+6\delta/d<\xi(d)$. Partition vertex labels by the first successful predictor in the countable family of that proof. Fix a positive-measure class and the mesh $1/m$ of its predictor. For a typical $v_a$ there, partition the data $(v_b,u_{ab})$ with $v_b$ in that class by the two further profile tests of §5, using $\tau<\min(1/8,\delta/m)$. One can again do this countably, with all pairwise errors within each cell under the stipulated tolerance. For almost every $(v_b,u_{ab})$ its cell has positive measure, so $(v_c,u_{ac})$ in that cell and free $u_{bc}$ give the comparison for almost all such choices by Fubini. The upper bound on the internal edge mass in §6 applies for those choices. By §2 here, $P_{abc}=1$ and hence $J_{ab}=1$.

It follows that for almost every $v_a$,
$$
          \Pr(J_{ac}=1\mid v_a)\ge3d,\qquad
          \Pr(P_{abc}=1\mid v_a)\ge9d^2 .                           \tag{4}
$$
In fact choose a typical partner $b$ and label $u_{ab}$ with $J_{ab}=1$, available by the partition just proved. Among the fresh $c$ the event $P_{abc}=1$ has probability $3d$ and forces $J_{ac}=1$. The marginal of $(v_c,u_{ac})$ is unchanged. For the second inequality average (3). These statements hold after fixing almost every global label. These are consequences of the first comparison alone. They require the asymptotic regularity and negligible nonsimplex angle hypotheses, which are not known at seven colours.

## 4. Finite tests and limits of the method

[Checker](check_six_block_gap.py). For $v\ge3$ let $T(v)$ be the graph on pairs of a $v$-set joining intersecting distinct pairs. Its degree is $2(v-2)$ and its edge codegree is $v-2$. The triples of underlying points give a designated edge partition into triangles. At any pivot pair $ij$, the other vertices of a designated triangle are $ik,jk$. For distinct third letters the joining edges are exactly the two parallel ones. Thus $H=T(11)$ on equal parts satisfies both support degree equations at $d=9/55\in(3/19,1/6)$ and all two-entry matching tests on its finite base. Its typical neighbourhood consists of two nine-cliques with a perfect matching between them. The 49-edge maximum cut, checked on 262,144 subsets, leaves normalized ordered internal mass $16/81$. The same minimum holds upon splitting the vertices by the independent rounding argument, since the finite graph has no loops. This example tests only the prescribed support equations. It does not realize the full system of link shadows.

At $d=3/19$ the disjoint union of $K_{3,3,3}$ and $T(5)$ with 19 equal parts satisfies the two degree equations and has bipartite neighbourhoods on the first component. Its residual has four-cliques. At $d=1/6$ two copies of $K_3$ on six equal parts give bipartite neighbourhoods throughout. Thus the endpoints matter for the specific uniform exclusion used in six-block-gap §3. These are support examples only.

The same checker tests the face resampling rule, the complementary-half alternatives, 157,104 bin estimates at alphabet sizes four, six and eight, 256 rectangle comparisons, and the $m^{-2}$ price on 168 single-atom error tests. It checks 1,116 oriented edge codegrees and 1,980 two-entry squares. These are diagnostics for the hand proof, without formal verification of any limit transfer.

## 5. A second comparison at the same vertices

[PROOF, provisional, high priority independent review] In fact (1) holds over $p\ge p_0$ for **every fixed $p_0>1/7$**. Assume towards a contradiction that the two errors tend to zero. The outside budget puts the limiting coverage $d$ in $(1/7,4/25]$. All steps of six-block-gap up to and including the last upper bound on the internal edge mass apply at this $d$, with the uniform dichotomy of §2 here replacing the unconditional lower bound. In particular we have binary supports, proper countable colours, connected extension kernels, and the common half partitions.

### A consequence of the half partitions

At anchor $ap$ and fixed data $v_a,v_b,v_p,u_{ab},s=u_{ap}$, consider the row of $H_{ap}$ at $b$ as a function of $t=u_{bp}$. This row as a vector in $L^1$ is constant on each of the two halves $Q_{bp}(a)$ and its complement. Indeed for a fresh $c$ with state $y=(v_c,u_{ac},u_{cp})$ we have
$$
     \tfrac12 H_{ap}\big((v_b,u_{ab},t),y\big)
           =\mathbb E_{u_{bc}} F(abpc).
$$
For almost all $y,u_{bc}$ the integrand as a function of $t$ is zero or an indicator of one of those two halves, by six-block-gap §4 with triple $abp$. Integrate and use Fubini. In particular, writing $k_b(t)=\kappa_{ap}(v_b,u_{ab},t)$ for the colour used in six-block-gap §5, almost every $t$ has
$$
                    |\{u:k_b(u)=k_b(t)\}|\ge1/2.                    \tag{5}
$$
This uses the specified row colouring. An arbitrary finer proper colouring might not have (5).

### Using the free label $u_{bc}$

Choose $\delta$ small and then the predictor and $m$ as in six-block-gap §5. Choose $\tau<\min(1/8,\delta/m)$ sufficiently small that
$$
           32\delta/d^2+6\tau/d<\xi(d).
$$
Take the data $v_a,v_b,v_c,u_{ab},u_{ac}$ in the two-stage selection there. We emphasize two features of this choice.

* For almost every value of the remaining label $u_{bc}$ the comparison in six-block-gap §6 produces a bipartition with internal mass below $\xi(d)$. No selection test used $u_{bc}$. By §2 here, $P_{abc}=1$ for almost every $u_{bc}$. In particular $J_{ab}=1$.
* For $k_c(u)=\kappa_{ap}(v_c,u_{ac},u)$, the mean $\mathbb E_{v_p,s} e(v_p,s)$ of $e(v_p,s)=|\{u:k_b(u)\ne k_c(u)\}|$ is less than $d/4$, since we may make the third comparison of that selection arbitrarily accurate. The comparison is between functions tested at the same argument. The two actual inputs $t,u$ remain independent.

Now average $F(abcp)$ over $u_{bc}$ and the independent extension state $(v_p,s,t,u)$, holding precisely the five selected data fixed. The left side below is $d$ by the constant extension law. Every active face has the same mark on all its triples, so it requires $P_{abp}=1$ because $P_{abc}=1$ almost surely here. This latter requirement on $abp$ depends only on $v_p,s,t$ and the fixed data of $ab$. At fixed $v_p,s,t,u$ the expectation over $u_{bc}$ is the support value at $ap$ divided by two. An edge requires distinct colours. By (5), for fixed $v_p,s,t$ the chance that $k_c(u)$ differs from $k_b(t)$ is at most $1/2+e(v_p,s)$. Thus
$$
 \begin{aligned}
   d
    &=\mathbb E F(abcp)\\
    &\le \tfrac12\,\mathbb E_{v_p,s,t}
           \left[P_{abp}\left(\tfrac12+e(v_p,s)\right)\right]\\
    &\le \tfrac14\cdot 3d+\tfrac12\mathbb E_{v_p,s} e(v_p,s)
      <7d/8 ,
 \end{aligned}
$$
using (3) at $ab$. This is impossible. All identities applied to the selected data are valid there by Fubini because the choices use positive-measure restrictions before freeing $u_{bc}$. The factor $1/2$ from averaging that label cannot be assumed while conditioning on its realized value.

This proves the extension of (1). It does not settle the boundary $d=1/7$. At that density the support classification allows one isolated square of value $1/4$ and measure $4/7$, with the other $3/7$ supporting a scaled complete tripartite kernel. Nor do the hypotheses $B=o(n^5)$ and vanishing degree variance follow from a six-block deficit at coverage $1/7$.

## 6. Excluding the quarter branch all the way to $d>1/8$

[PROOF, provisional, high priority independent review] This strengthens the strict range again. The uniform alternative (1) holds over $p\ge p_0$ for every fixed $p_0>1/8$, in particular over $p\ge1/7$. It is a conclusion about deviations from the all-simplex regular regime.

Suppose $1/8<d\le4/25$ and both errors tend to zero. Repeat link support §§1–4 using the inputs of §1 here, stopping before the final size comparison there. At each anchor $ab$, the limit $W_{ab}$ is a disjoint union of an optional isolated square of value $1/4$ on a set of measure $4d$, and a remaining kernel taking only values zero and $1/2$. Indeed the square argument with $\alpha=d/4$ is unchanged, and two such squares cannot fit. The degree is $d$ and the common-neighbour integral on positive pairs is $d/4$ throughout.

### The same classification on the labelled state space

One detail needs care because the represented link is obtained up to cut distance zero. Perform the sampling transfer of six-block-gap §2 with the new family of limits. Suppose a limit has an isolated quarter square $U$ of measure $4d$. The represented link inherits the same decomposition. To see it, transport this square along the cut approximations, yielding sets $U_j$ on the represented space with
$$
          \int_{U_j\times U_j^c}W_{ab}=o(1),\qquad
          \|(W_{ab}-1/4)1_{U_j\times U_j}\|_{\rm cut}=o(1).
$$
Use measure-preserving bijections modulo null sets in cut distance. Extract a weakly convergent subsequence of the indicators in $L^2$, with limit $0\le h\le1$ of integral $4d$. Products of two copies converge against any fixed bounded kernel by approximation with finite rectangle sums. Thus $W_{ab}(x,y)h(x)(1-h(y))=0$ almost everywhere. Symmetry and positive constant degree imply $h$ is binary. The indicators then converge strongly and the second estimate forces value $1/4$ on that square. The residual is zero or $1/2$ by the same upper bound and equality of squared norms at distance zero used in six-block-gap §2, subtracting the common square. If there is no square the earlier transfer applies directly.

All mark tests can be made measurable by row integrals. Indeed $r(x)=\int W_{ab}(x,y)^2\,dy$ equals $d/4$ on the quarter square and $d/2$ elsewhere. Write $I_{ab}$ for presence of the square and mark $R_{abc}=1$ if the state of $c$ is in it.

For clarity this mark is symmetric in the three letters. At a fixed triple the kernel $2\int C\,dr$ of six-block-gap §3 is still defined. Its projection to $ab$ is twice $W_{ab}$ on the neighbours of $c$ under probability measure $W_{ab}(c,y)\,dy/d$, since this is precisely the projected extension law. When $c$ is in the square this kernel is constant $1/2$, and otherwise it is binary. These alternatives are intrinsic to the triple by (2) of that note. Thus they give the same mark by all three choices of anchor. On an active four-set all four triples have the same mark, by taking a shared pair as anchor and noting the absence of cross edges between the two regions.

### A second graph at one fixed vertex

Fix $a$ and take independent states $b=(v_b,u_{ab})$, $c=(v_c,u_{ac})$, $p=(v_p,u_{ap})$. For this paragraph only write
$$
                 R(b,c)=\mathbb E_{u_{bc}} R_{abc}.
$$
The row degree of $R$ at $b$ is $4d I_{ab}$. The conditional probability of an active four-set $abcp$ with mark one, given the three states, is
$$
       \tfrac14 R(b,c)R(b,p)
          =\tfrac14 R(c,b)R(c,p)
          =\tfrac14 R(p,b)R(p,c).                                    \tag{6}
$$
In the first evaluation integrate $u_{cp}$ last at anchor $ab$ after drawing the two independent labels $u_{bc},u_{bp}$ determining square membership. Both must give membership and the entry then has mean $1/4$. The other evaluations use symmetry.

For almost every positive pair $b,c$ the rows of $R$ at those two states are equal by cancellation in (6). Hence if $R$ is nonzero its positive rows form one class $Y$ of equal rows. Indeed every typical positive row has its positive neighbourhood inside its own row class, so that class has measure at least $4d>1/2$. Two different such classes cannot exist. Symmetry now gives $R=\beta 1_{Y\times Y}$ with $\beta |Y|=4d$ and $Y=\{b:I_{ab}=1\}$ modulo null sets. In particular $\beta>1/2$.

In fact $\beta=1$. If $\beta<1$, for almost every $b,c\in Y$ a positive measure of labels $u_{bc}$ gives $R_{abc}=0$. Each such triple has extension probability $d$ almost surely. By Fubini, for fixed typical $b,c$ there is positive extension mass where this happens. Hold the extension data fixed and vary $u_{bc}$. At an active zero-mark occurrence the anchor $ap$ has its two states in the binary residual, since $R_{apb}=0$. This fact does not depend on $u_{bc}$. The feasible section therefore has measure $1/2$, and every active occurrence in this section still requires $R_{abc}=0$. But the available measure is only $1-\beta<1/2$. This proves the claim without any common-partition assumption on mixed links.

Now $|Y|=4d<1$. Choose a typical $c$ outside $Y$. For almost every $b,p\in Y$ we have $R_{abp}=1$ and $R_{abc}=0$, regardless of the free labels up to null sets. Thus $F(abcp)=0$ almost surely for those states. At anchor $ac$ the set of outside states whose $(v_b,u_{ab})$ part lies in $Y$ is therefore independent, of measure $4d>1/2$. A positive regular symmetric kernel cannot have such an independent set, since all its incident mass goes to the complement and exceeds the latter's entire degree budget. The contradiction shows that $I_{ab}=0$ almost surely.

### Finishing the interval

We are back in the binary-support case. The near-neighbourhood rigidity in §2 only used that a component near size $3d$ has size less than $10d/3$, a strict inequality for every $d>0$. The uniqueness step for (3) needs $0<1-6d<2d$, which holds for $1/8<d<1/6$. Thus §§3 and 5 give precisely the same contradiction as before. This completes the extension. The proof does not cover $d=1/8$, where two quarter squares could fit and $4d$ is exactly half.

## 7. Anchors and checks

This structural alternative transfers to every fixed $t\ge4$ with block size $t+1$ at the same coverage floor. Let $B_t$ be the number of unordered angles outside full $(t+1)$-owner simplex components and $d_P$ be the block degrees of $(t-1)$-sets. Then for fixed $p_0>1/8$ and $p\ge p_0$,
$$
       B_t/n^{t+1}+\mathbb E_P (2d_P/n-p)^2\ \ge\ \gamma_t(p_0)>0
$$
at all sufficiently large orders. Indeed otherwise take the link at a uniform $(t-4)$-set. An angle in a link is an angle in the host, with all its link adjacencies preserved on restoring the anchor. If it is good in the host then the anchor is in the intersection of its two base faces. Exactly five owners of this full simplex contain the anchor. They give a full simplex in the link and cannot have any further angle links there. Thus the sum of the link bad counts is at most $\binom{t-1}{3}B_t$, by choosing the anchor within each bad intersection. The mean square degree errors averaged over links and triples equal the ambient error up to $o(1)$ from the change of order. Consequently almost every link has arbitrarily small errors relative to $p$, and its coverage differs from $p$ by $o(1)$ by averaging its triple degrees. Use (1) with a slightly smaller fixed floor still above $1/8$. The actual six-block conclusion at coverage $4/25-\epsilon$ uses averaging of the witness theorem instead, as in six-block-gap §1.

[Additional finite checks](check_component_alternative.py) test 44,280 two-half colour comparisons, all 59,049 symmetric tables on four types with entries $0,1/2,1$ including loops (227 satisfy the product identity, five have common positive row mean above half), the finite nonfull angle prices and the quarter-plus-tripartite kernel at $1/7$. These tests include the negative control that three equally frequent colours need not obey the $1/2$ mismatch bound. The two-half conclusion uses connectivity of the extension kernel and the one-coordinate section argument. It cannot be imposed on an arbitrary measurable proper colouring.

For an almost complete seven-coloured host, the largest class is above a fixed floor $>1/8$ whenever the missing fraction is bounded by a fixed constant below $1/8$. The conclusion here is the alternative for that class. It does not bound its number of actual six-block witnesses from below by itself.
