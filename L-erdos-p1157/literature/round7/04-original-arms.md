# Two original arms and an exact obstruction from Latin bitrades

Round 7, track 4. Local inputs are provisional. The external checks below are readings of the indicated statements and relevant proof passages. I found no result settling the restricted target. Two finite tests survive the zero-witness requirement. In particular, a partial bitrade with too many spherical components forces an actual four-set (§3). The missing step is to produce this structure or another source of short cycles.

The start and end checks both had [Ramsey 1208](../../ramsey/progress.md) and [BES §12.836](../../attack-log.md), with [crossing profiles](../../crossing-profiles.md) ahead of the latter.

## 1. Which test has to change

Use the [composition §7](../../crossing-composition.md) assumptions throughout. On parts $X,Y,Z$ of size $n$, $A,B$ are partial Latin with disjoint occupied boards and common domain and range at each $s\in Z$. The permutation $\pi_s=B_s^{-1}A_s$ consists of three-cycles. The product $M_s=A_s\pi_s$ is partial Latin globally, $m=|M|\ge\delta_0 n^2$, and the board of $M$ misses the board of $B$. Write
$$
 F=1_{\mathrm{board}(M)},\quad G=1_{\mathrm{proj}_{XZ}M},\quad
 H=1_{\mathrm{proj}_{YZ}M},\qquad
 2r=|\mathrm{board}(M)\triangle\mathrm{board}(A)|\le \xi m .
$$
Here $\xi>0$ is fixed. Every partial Latin subtable of $A\cup B$ satisfies (H) at all pivots along every subsequence. By [one-step signs, Theorem B](../../one-step-signs.md) the test on such a host $T$ uses balanced signs $\varepsilon$ on the whole grid with box fourth moment $b(\varepsilon)=o(1)$. It gives $\mathbb E_s b(\varepsilon\varepsilon_s)=o(1)$ for $\varepsilon_s(x,y)=\varepsilon(T_s^{-1}y,T_s x)$, zero off the domain. [Composition §9](../../crossing-composition.md) has all the hypotheses, even $r=o(n^2)$, but $M$ fails this in all orientations and has many four-sets.

All expectations use uniform sampling with replacement. Let $\nu=n1_M$ and $D_s=\operatorname{dom} M_s$. Keeping the two arms original gives
$$
 \mathcal T(F)=\mathbb E_{x,y,u,v,s}\nu(x,y,s)\nu(u,v,s)F(x,v)F(u,y)
           =\frac{m+Q^\circ_Z}{n^3},
 \qquad
 Q^\circ_Z=\sum_s\sum_{x\ne u\in D_s}F(x,M_su)F(u,M_sx).
 \tag{1}
$$
Each ordered off-diagonal hit gives two distinct original arms and two distinct crossed cells with their actual labels, spanning at most seven points. The crossed labels may coincide. One hit suffices. There is a copy of (1) at each pivot.

In [integrals §§1–3](../../crossing-integrals.md), a slot has both one-endpoint averages at most one for each $s$, and other slots have independent endpoint variables conditional on $s$. Bounded unary tests and binary factors between **different** slots may be arbitrary and independent of $s$, with a separate weight on $s$. For a telescoping step, remove one slot and average the others, allowing a repeated table. The catalogue hypothesis compares the removed density with its bounded reference on completion tests, including the tests needed to split colours simultaneously. The marginal bound alone supplies no such comparison. In [profiles §§1–2](../../crossing-profiles.md), after one matched arm is bounded, a crossed error $R(x,v)$ pairs, at fixed $s,u$, with separate bounded functions $\mathbb E_y\nu(x,y,s)p_d(u,y)$ and $K_b(u,v,s)$. If $K_b$ is also singular, its pointwise bound can grow like $n$.

**[OBSTRUCTION]** [Three stars](../../three-stars.md) and [the audit §2](../../audits/codex/round7-bottlenecks.md) supply the check. At $n=\ell 2^{3\ell-1}$ the three shadows are cut-uniform with density $1/2$ and $|D_s|=n/2$. For both crosses from the same positive shift $g$, its board is contained in $F$. Thus the one-colour test $(1,1,g,g)$ is at most $\mathcal T(F)=1/(8\ell)$, whereas the constant crossed model gives $(1/2)^2\mathbb E_s(|D_s|/n)^2=1/16$. The example has $n^3/(32\ell)-n^2/8$ witnesses, positive for $\ell\ge2$.

The [tensor-curve comparison §§1–2](../../../arithmetic-tensor-geometry/tensor-curve-1157.md) already retains the joint law of reversed marks between two selected orbits under the uniform-shadow and $Q^\circ_Z=o(n^3)$ assumptions. The masses for $10,01,00,11$ are $\delta,\delta,1-2\delta,0$. The negative covariance $-\delta^2$ for the same unordered pair survives even when the other pairs factor. The limiting zero in the last slot allows all the witnesses just counted. No passage from the restricted assumptions to three uniform shadows is used below.

## 2. Exact completion on the actual shadows

**[DEDUCTION]** For a shadow triangle $F(x,y)G(x,s)H(y,s)=1$, form the integer
$$
 C_s(x,y)=\sum_{u\in D_s}F(x,M_su)F(u,y).
$$
The normalized function $C_s/n$ is precisely the completion of the first arm in (1). On a true entry $y=M_s x$, its diagonal term is one and every further term is an actual hit. On a spurious triangle, $u=x$ and $u=M_s^{-1}y$ are distinct and both contribute. Consequently
$$
 Q_Z^\circ=\sum_{(x,y,s)\in M}(C_s(x,y)-1),\qquad
 Q_Z^\circ=0\ \Longrightarrow\
 M=\{(x,y,s): FGH=1,\ C_s(x,y)=1\}.
 \tag{2}
$$
All $m-r$ entries of $A$ on the common board are spurious triangles of $M$ since $\pi_s$ has no fixed points. In particular the unnormalized completion separates $A$ from $M$ there under freeness. The normalized gap guaranteed by this argument is $1/n$. An additive $o(1)$ comparison of normalized averages does not resolve it.

**[SOURCE]** [Wu–Peng, v3.0.0, Appendix A, p. 14, “Where a completion can lie”](https://zenodo.org/api/records/25067086/files/main.pdf/content#page=14) gives the other pointwise implication. At a spurious triangle $(x,y,s)$ write the actual completions as $(x,y,t),(x,v,s),(u,y,s)$. Among these six vertices the pairs $st,yv,xu$ are automatically absent by partiteness. The three substantive exclusions are
$$
 F(u,v)=G(u,t)=H(v,t)=0 .
 \tag{3}
$$
Indeed any triple containing one of these pairs is a fourth distinct edge and adds at most one vertex. This uses full freeness. For just $Q_Z^\circ=0$ the first exclusion follows immediately. It would be insufficient to assert the two other exclusions on that basis alone. In particular (3) forbids opposite transitions at every pivot, including at the scale of a single common cell.

## 3. Counting short cycles with board errors

**[SOURCE]** [Cavenagh, Drápal and Hämäläinen, arXiv:0704.1730v2, 8 March 2008, §2, Definitions 2.1 and 2.3, pp. 3–4](https://arxiv.org/pdf/0704.1730v2#page=3) describe Latin bitrades and permutations from the three pair-preserving bijections. Exact board equality gives this structure with $T^\circ=M,\ T^\star=A$. We use ordinary right-to-left function composition. The completion with errors and the bounds below are deductions here.

**[DEDUCTION]** For $i=X,Y,Z$ let $b_i:A\to M$ preserve the other two coordinates when possible. The maps $b_X,b_Y$ are bijections. For $b_Z$, the $m-r$ common cells give genuine pair matches. Complete it by **any** bijection from the remaining $r$ entries of $A$ to the remaining $r$ entries of $M$. Call these $r$ evaluations bad. Set
$$
 \rho_X=b_Z b_Y^{-1},\qquad \rho_Y=b_X b_Z^{-1},
 \qquad \rho_Z=b_Y b_X^{-1}.
$$
Then $\rho_Y\rho_X\rho_Z=1$, and $\rho_Z$ consists of three-cycles since $M_s^{-1}A_s=\pi_s^{-1}$. On an orbit $O$ under these permutations write $q=|O|$, $c_i$ for the number of cycles of $\rho_i$ there, and $r_O$ for the number of bad $b_Z$ images in $O$. All three images of each $a\in A$ belong to the same orbit. Define
$$
 \chi_O=c_X+c_Y+c_Z-q,\qquad
 L_O=\sum_{\substack{\gamma\text{ cycle of }\rho_X\text{ or }\rho_Y\\\text{in }O}}
                      (|\gamma|-3)_+ .
$$
Here $\chi_O$ is the Euler characteristic of an abstract oriented surface. Glue the $q$ triangles from each side along the three types of opposite edges by $b_i$, with vertex types matched and opposite orientations on the two sides. There are $2q$ faces, $3q$ edges and $c_X+c_Y+c_Z$ vertices, as the links follow the permutation cycles. Even at bad gluings this uses only vertex types, with no assertion that the vertex names match. Each link is a circle and the orbit ensures connectedness. Call $\chi_O=2$ spherical.

**Claim.** If $M$ is free then for every completion and every orbit
$$
                 3\chi_O+L_O\le \tfrac52 r_O.
 \tag{4}
$$
In particular each spherical orbit consumes at least three errors. More than $r/3$ spherical orbits for any one completion force a genuine witness in $M$. With exact board equality, each orbit has $\chi_O\le0$, and equality requires exclusively three-cycles in all three permutations.

**Proof.** Each $a\in A$ supplies the steps $b_Y(a)\to b_Z(a)$ of $\rho_X$ and $b_Z(a)\to b_X(a)$ of $\rho_Y$. Good steps preserve the indicated coordinate and cannot be fixed points. Suppose two good steps of $\rho_X$ form a two-cycle between $(x,y_1,s_1),(x,y_2,s_2)\in M$. Then $(x,y_2,s_1),(x,y_1,s_2)\in A$. Since the $YZ$ projections agree, both crossed $YZ$ pairs are occupied in $M$, giving a hit at $X$. For $\rho_Y$ the two steps preserve $y$, and the $XZ$ projection gives the same conclusion at $Y$.

Let $f_j$ count cycles of length $j$ in the two permutations combined. Since $3c_Z=q$, the identity $3\chi_O+L_O=2f_1+f_2$ follows by summing $3-|\gamma|$. Under freeness every short cycle has a bad step. Charge two units for a fixed point and split one unit equally among the bad steps of each two-cycle. A bad $a$ with no fixed step pays at most two. It cannot give two fixed steps since $b_X(a)\ne b_Y(a)$. If $b_Z(a)=b_Y(a)$, the $\rho_Y$ step changes the $Y$ coordinate since $b_X(a)$ and $b_Y(a)$ use different columns. A two-cycle containing this step would need a second bad step to return. Its extra charge is at most $1/2$. The case $b_Z(a)=b_X(a)$ interchanges the coordinates. Summation gives (4). A violating orbit yields a good two-cycle and hence two actual arms and two actual completions. $\square$

The three-error price for an isolated sphere is sharp locally. Take one active label and three rows, with $M$ the identity and $A,B$ opposite cyclic shifts. Use $b_Z=b_Y$. The orbit has $q=r_O=3$ and cycle counts $(3,1,1)$, with only three actual triples. At the other extreme I independently enumerated the [order-seven base of composition §9](../../crossing-composition.md), using its displayed differences. Among $\binom{21}4=5985$ four-subsets none has span at most seven. There is one orbit of size 21, each permutation having seven three-cycles, so $\chi_O=0$. These are finite checks only.

**[CONDITIONAL]** A way to use this with the fixed error budget is to exhibit $\alpha m$ spherical components for some fixed $\alpha>\xi/6$, or an orbit violating (4) via long cycles. The orbit test is finite and can be run on the chosen packing before discarding its common cells. The missing lower bound is serious. Density and (H) on $A\cup B$ give no available estimate on these permutation orbits involving the actual $M$. A transitive orbit of large negative Euler characteristic need not come close to violating (4). The inequality alone will not settle the restricted case.

## 4. Sparse comparison and relative removal

### Dense models on selected tests

**[SOURCE]** [Reingold–Trevisan–Tulsiani–Vadhan, arXiv:0806.0381v1, 2 June 2008, Theorem 1.1, p. 2](https://arxiv.org/pdf/0806.0381v1#page=2) state the Green–Tao–Ziegler theorem on a finite uniform space. For a finite family of $[-1,1]$ tests and tolerance $\epsilon$, one needs $\nu'\ge0$, $\mathbb E\nu'\le1$ and discrepancy from $1$ at most $\exp(-\operatorname{poly}(1/\epsilon))$ on products of up to $\operatorname{poly}(1/\epsilon)$ tests. Each $0\le g\le\nu'$ has a same-mean $[0,1]$ model within $\epsilon$ on the original tests. For (1) those tests must include the completion generated by the other occurrence, followed by completions with the replacement in place. If one takes $\nu'=n1_M$, the product-test premise is additional, even at the single-test level. Separate same-mean models for colours also need a joint splitting argument as in [integrals §3](../../crossing-integrals.md).

### Full pair tests are too strong for any majorant

**[SOURCE]** [Dodos–Kanellopoulos–Karageorgos, arXiv:1510.07139v4, 25 February 2018, Theorem 2.2, p. 5, Definition 6.1, pp. 16–17, Theorem 7.1, pp. 21–22](https://arxiv.org/pdf/1510.07139v4#page=17) allow $L^p$ reference densities. For a triple edge, pseudorandomness (C2)(a) requires an $L^p$ model of norm at most $C$, $1<p\le\infty$, within $\eta$ on intersections of pair cylinders. The local forms and marginal requirements are further conditions.

**[OBSTRUCTION]** Suppose $\nu'\ge c n1_M$ for fixed $c>0$ with such a model $\psi$. Tag each $s$ independently uniformly in $[K]$. For each tag $j$ test the intersection of

* the $XY$ cells occupied by a label tagged $j$, and
* the $XZ$ cylinder saying $s$ has tag $j$.

The $YZ$ cylinder is unrestricted. The $K$ intersections are disjoint, and their union $U$ contains $M$. The expected ambient measure of $U$ is $(m/n^2)(1/n+(1-1/n)/K)$ by uniqueness of the cell label. Choose a tagging of measure at most $1/n+1/K$. Summing the $K$ discrepancies and using Hölder gives
$$
 c\delta_0\le\mathbb E\nu'1_U\le K\eta+C(1/n+1/K)^{1-1/p}.
 \tag{5}
$$
This fails for $K$ large fixed, then $\eta$ small and $n$ large. This rules out even changing the ambient majorant at constant normalization. The $XY$ cylinder uses the two endpoints of **one** slot, precisely a test excluded by the local star integral. Thus (5) leaves the restricted catalogue approach intact.

### Other counting hypotheses

* **[SOURCE, OBSTRUCTION]** [Conlon–Fox–Zhao, arXiv:1305.5440v2, 25 November 2014, Definition 2.8 and footnote 3, p. 5, Theorems 2.12 and 2.17, pp. 6–7](https://arxiv.org/pdf/1305.5440v2#page=5) use linear forms for relative removal and counting. Expand the two crosses with independent labels $t,w$, obtaining edges $xys,uvs,xvt,uyw$ and the same normalization as (1). Even the weak two-fold blow-up permits all eight copies of a single distinguished triple edge. On the event that the three pairs of duplicated variables coincide, of probability $n^{-3}$, the remaining triple belongs to $M$ with probability $m/n^3$. For $\nu'\ge c n1_M$ this contributes at least $c^8\delta_0 n^4$ to an expectation required to be $1+o(1)$. Injectivity restrictions would require another theorem.
* **[SOURCE, OBSTRUCTION]** [Kohayakawa–Mota–Schacht–Taraz, arXiv:1602.08782v1, 28 February 2016, Definitions on p. 2 and Theorem 1.4, p. 3](https://arxiv.org/pdf/1602.08782v1#page=3) treat embeddings of linear connector-free patterns under bounded common extensions and typical pairs. Our seven-variable pattern has maximum degree two, hence no connector, and $D_H=2$. The required $p\gg N^{-1/2}$ exceeds the actual $p=\Theta(1/N)$ at $N=3n$. Two distinct $XY$ cells carrying a common label have one common extension, exceeding $CNp^2=o(1)$.
* **[SOURCE, OBSTRUCTION]** [Allen–Böttcher–Skokan–Stein, arXiv:1606.01168v2, 7 February 2019, Lemma 3, p. 3](https://arxiv.org/pdf/1606.01168v2#page=3) give one-sided regularity inheritance to typical neighbourhoods. Using a fixed-label matching as the first ambient pair at $p=1/n$ would require bijumbledness parameter at most $cp^{3/2}n=c/\sqrt n$. Even singleton sets at an edge require at least $1-p$. Inheritance of dense shadow regularity to large sets would still leave the prescribed matching within them uncontrolled.

## 5. What recent BES inputs distinguish

**[SOURCE]** [Gishboliner–Solymosi, arXiv:2606.25931v1, 24 June 2026, Corollary 1.3, p. 2](https://arxiv.org/pdf/2606.25931v1#page=2) force a configuration in a linear system on $v$ vertices at $m>2v^2/27+v/3$. With $v=3n$ this is $m>2n^2/3+n$. The disjoint equal-size boards of $B,M$ already impose $m\le n^2/2$.

**[SOURCE]** [Wu–Peng, Zenodo 25067086, v3.0.0, 11 December 2026](https://doi.org/10.5281/zenodo.25067086) remained the [latest version of that deposit](https://zenodo.org/api/records/25067086/versions/latest) in the 1 January 2027 check. The PDF matched the recorded MD5 a6900c7a64b492db50117802ec414439. I checked the statements and relevant arguments in [the deposited text](https://zenodo.org/api/records/25067086/files/main.pdf/content), including the following distinctions.

* Theorem 1, p. 1 gives $b_4=b_4^{\rm lin}\le1/18$ in units of $v^2$. Proposition 1, p. 4 bounds limiting shadow density $6m/v^2$ by $1/3$ under freeness and identifies the equality limit as balanced tripartite with cross-density $1/2$. Again this yields only $m/n^2\le1/2+o(1)$ here.
* Lemma 1, pp. 2–3 needs only $R=o(v^3)$ for the pointwise graphon cap $W\le1/2$. Their $R$ counts ordered oriented link pairs at all roots. In this tripartite setting $R=2\sum_i Q_i^\circ$, since only the two compatible orientations of the two edges can have both crosses covered. The cap allows the three-stars example.
* The finite argument before Proposition 1 and Appendix A, pp. 13–14 use exact local exclusions. In a link, between any two matched pairs at most one shadow edge can run. Formula (3) and the good-step prohibition in §3 use this scale of information. The limiting cap loses it. I did not verify the computational extremal tables.

**[CONDITIONAL] A structured case with a direct witness.** [Solymosi, arXiv:1309.0133v1, 31 August 2013, Theorem 5, p. 4](https://arxiv.org/pdf/1309.0133v1#page=4) is enough if $M$ agrees on at least $\kappa h^2$ entries, $\kappa>0$ fixed, with a relabelled multiplication table of a group of order $h\to\infty$ inside the three parts. Indeed the four selected cells $(a,b),(a,c),(d,c),(d,b)$ satisfy $ab=dc$, giving the common original label. It even suffices to embed the rows and columns injectively and have a fixed map from group products to actual labels on the agreement set. This handles the binary inner squares in composition §9. Freeness would force vanishing agreement on every such growing block. A useful inverse theorem would have to extract one block from failure of (H) on the composed table under the other assumptions, or handle the remaining case by a different test such as (4). A moved-sign correlation gives no available multiplication law on actual entries. This is the outstanding structural gap.
