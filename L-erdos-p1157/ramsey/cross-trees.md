# Cross pairs in tight components of linear uniform systems

[PROOF, provisional] This continues [the tripartite calculation](wp-tripartite.md) and [the flag count](flag-density.md). The arguments in §§1–2 work in every uniformity $r\ge3$. The arrow argument of §3 is specific to triples. No assumptions on an ordering of the ambient vertex set or on the existence of a colouring are needed.

## 1. One tree for each uncovered pair and angle component

Use the notation of [many.tex](many.tex), Lemmas tight, glue, triangles and projectionfan. An angle is an unordered intersecting pair of blocks. The three angles of each loose triangle are linked, and we take components of this graph, including singletons. A member angle of $K$ belongs to that component. A pair of blocks of its family $H_K$ need not be a member angle. Write $m=|H_K|$, $A=|K|$, $L$ for the number of loose triangles of $K$, and assume tightness
$$
                      v(H_K)=(r-2)m+3.
$$
This means that exploration from any angle, listing blocks when first seen, adds exactly two old points per block after the first two. Conversely the argument below applies to **all** components at each prefix of any such growth, including blocks inserted without making a triangle.

For two points $x,y$ of the prefix not together in a block, take as left and right vertices the blocks containing $x$ and $y$ respectively. For each current component $D$ keep only edges given by its member angles, dropping isolates. Denote the resulting graph by $G_D(x,y)$.

**Claim.** Every nonempty $G_D(x,y)$ is a tree. An insertion never unites distinct old angle components.

Initially there is at most one edge. Insert $B$ through old $x,y$, with all its remaining points fresh. Every new triangle uses an old angle crossing $x,y$. Two such triangles with a common new angle $\{B,f\}$ come from the same old component. Indeed, taking $x\in f$, the other two old blocks $g,g'$ both contain $y$, and meet $f$ at distinct points by linearity. Thus $f,g,g'$ were already a loose triangle. All new angles not used by such triangles start isolated. This proves the nonmerger assertion and shows precisely how the new angles attach to the old components.

Now consider any still uncovered pair of old points. A new edge for it needs an endpoint $B$, so up to exchange the pair is $x,v$ with $v\ne y$. Its other endpoint $f$ contains $v,y$ and is unique if it exists. In an extended old component, the angle $\{B,f\}$ comes from a triangle $B,f,g$ with $x\in g$. The old edge $\{g,f\}$ was already present for $x,v$ in the same component. Thus only a leaf was appended. For a pair involving a fresh point the graph is a star if nonempty, and a new isolated component can give at most one edge. This proves the claim by induction. In triples these trees have maximum degree two.

Apply this to the exploration of $H_K$ itself. Restricting to these blocks preserves all member angles and adjacencies of $K$. With $B$ as above, the component descending from the initial angle gains precisely the angles of $B$ with the vertices of its nonempty $G_D(x,y)$. All other angles, even if they involve the same blocks, remain outside forever. If it gains $p$ triangles then it gains $p+1$ angles. In particular every member angle except the initial angle has a joining block earlier than its later arm.

At root $e$, project the neighbours $f$ of member angles $\{e,f\}$ to $f\setminus e$. Write $C$ for the total number of nonempty projection components over the roots, and
$$
 F=\sum_{e,z:t_{e,z}\ge3}\binom{t_{e,z}-1}{2},\qquad E=3L-2A,
$$
where $t_{e,z}$ is the projected degree at $z$. The projection at a newly inserted root is connected by the tree just proved. At every older root gaining a neighbour, it meets a previous neighbour outside the root by a joining triangle. Thus $C=m$. Summing the increments from one initial angle, and using $E=F-C$ from projectionfan, gives the identities
$$
 \boxed{L=A-m+1,\quad C=m,\quad Z=1,\quad F=L-m+2,\quad
 A=F+2m-3,\quad E=F-m=A-3m+3.}                                 \tag{1}
$$
Here $Z$ is the count of angles without an earlier join as in [flag density](flag-density.md). This replaces several one-sided bounds there. At $m=2$ the values are $A=1,L=F=0,C=2$. In tripartite triples $F=0$, recovering the earlier exact count.

## 2. Finite upper bounds in every uniformity

Take $U_{r,2}=1$. For $m\ge3$ let $i_0$ be the least integer with $\binom{i_0}2\ge m$. Then $A\le U_{r,m}$ where
$$
 U_{r,m}=\min\left\{
 \binom m2-(m-1-r)_+,\quad
 2m-3+\left\lfloor\frac{(r-1)(2m-3-i_0)}2\right\rfloor\right\}.       \tag{2}
$$
Each block is in a loose triangle and has at least two points of multiplicity at least two. Such pairs belong to distinct blocks, so projectionfan bounds $F$ by $(r-1)(2m-3-i_0)/2$. For the other bound, let $a,b$ count the vertices on the two sides of the last tree. There are $m-1-a-b$ missing member angles involving the last block and $(a-1)(b-1)$ missing across the sides. If both sides have size at least two the total is at least $m-4$. Otherwise the tree is a star, the larger side has size at most $r-1$ by linearity, and the total is at least $m-1-r$. In particular the full clique requires $m\le r+1$.

Let $s=k-1\ge3$. Set
$$
 \tau=\max_{2\le m\le s}3(1-(m-1)/U_{r,m}),\qquad
 b=\min_{2\le m\le s}m/U_{r,m}.
$$
For fixed $r,k$ with $o(n^3)$ unordered $k$-block sets spanning at most $(r-2)k+3$ points **and containing a loose triangle**, we have
$$
 \frac{r(r-1)|H|}{n^2}\le
 \min\left\{\frac{\min(1,(k-3)/(2(r-2)))+\tau/(r-1)}r,\quad
 \frac{2(r-1)}{r(2(r-2)+b)}\right\}+o(1).                         \tag{3}
$$
Indeed the first two-point insertion at an angle makes a loose triangle, so the exceptional angle and gluing arguments in many.tex still work. The distinguished angles there with at least $k-2$ joining blocks also produce this kind of witness. Use (1)–(2) for the mean in Theorem many and the incidence inequality (2) of flag-density.md for the other bound. A simpler estimate uses $U_{r,m}\le(r+1)m-3r$ for $m\ge3$, giving
$\tau\le\min(3-6/s,3-3(s-1)/((r+1)s-3r))$ and $b\ge\min(2,s/((r+1)s-3r))$.

The usual link averaging of Theorem many applies for a fixed number $c$ of colours if $c$ times the right side coefficient of (3) is strictly below one. For a partial $S(t,R,n)$ of sufficiently high coverage take $r=R-t+2$. The resulting $\Omega(n^{t+1})$ monochromatic sets span at most $(R-t)k+t+1$ points and have exactly $t-2$ common points. The loose triangle is in the link.

## 3. A stronger flag bound for triples via overlap of two members

Take $r=3$, $s=k-1$. Then
$$
 N_k^\triangle=o(n^3)\quad\Longrightarrow\quad
 \boxed{\frac{|H|}{n^2}\le\frac{2(3s-5)}{9(7s-10)}+o(1).}            \tag{4}
$$
This is a uniform formula. Take the minimum with earlier individual estimates, particularly [transfer §1](wp-transfer.md).

Use the clean clusters of [triangle charges §4](triangle-charges.md), deleting all clusters touched by discarded arrows. Only the original elementary lemmas of many.tex, flags.tex, forest.tex and clusters.tex are used there, independently of this section. All but $o(n^3)$ angles belong to clusters satisfying the following conditions.

There are $h\ge1$ full member components, in a sparse union $U$ on $u\le s$ blocks, $v(U)=u+3$. Sparsity means $v(B)\ge|B|+3$ for all $B\subseteq U$ with at least two blocks. Every outgoing arrow of a member with $E\ge-1$ stays in the cluster.

Write starred letters for sums over members, in particular $C_*=\sum_K m_K$. By [forest.tex](forest.tex), Corollary deficit, $t=-E_*\ge2$. By (1),
$$
       A_*=3C_*-3h-t,\qquad C_*=F_*+t.
$$
We prove $(3h+t)/C_*\ge5/s$. For $h=1$ this follows from $C_*\le s$. For $h\ge3$ each fan is counted at most once by uniqueness of the component using a flag. Applying the star estimate over all of $U$ gives $F_*\le2u-3$, so $s(3h+t)\ge5(2s-3+t)$ since $s\ge5$ and $t\ge2$. Indeed any arrow source needs at least eight blocks by the proof of Lemma cover in clusters.tex.

Suppose $h=2$ with arrow $K\to J$ and $E_K\ge-1$. Work entirely inside $U$. The intersection $B=H_K\cap C_J^{\rm cl}$ with the two-point closure of $J$ is tight by the intersection observation in forest.tex, since it contains the two witnessing arms. It has no member angle of $K$, since the closure of $J$ is strictly smaller than that of $K$ by Lemma closures. Each block of $H_K$ outside $B$ has at most one point of $V(B)$ by closedness. Put $d=|B|,\ l=m_K-d$, and write $d'(z)$ for the degree in $H_K\setminus B$.

We have $F_K\le 2l$. Indeed at $z\in V(B)$ every fan counted for $K$ has transversal outside $B$. Otherwise all three spokes meet the closure in at least two points and hence belong to $B$, giving a forbidden member angle. Start with $B$, append the $d'(z)$ outside spokes at $z$, then all these transversals. The spokes add at most two points each, the transversals none. Sparsity bounds their number by $d'(z)$. At any of the $l$ other points the usual star bound gives at most $\max(d'(z)-2,0)\le d'(z)-1$ fans. Sum over points to get $3l-l$. It follows that
$$
 m_K-1\le F_K\le2(m_K-d),\qquad C_*=u+|H_K\cap H_J|\le u+d\le(3s+1)/2.
$$
Thus $s(6+t)\ge5C_*$ as $s\ge5$. This proves $A_*\le(3-5/s)C_*$ in every case. The incidence argument (3) with $b=s/(3s-5)$ proves (4). In particular $k=12$ gives $56/603$ and the coefficient tends to $2/21$ from below. This argument does not assume all angles of $U$ are member angles.

## 4. Combining the tree estimate with integer rounding

This part extends the integer argument of [paper.tex](paper.tex), Lemmas row and defect and the proof of Theorem density. Keep $q=r-1$, $s=k-1$ and $\tau$ of §2. Define
$$
 \gamma=\min(1,(k-3)/(2(q-1))),\quad
 \beta=1+\tau/(q\gamma),\quad a=\lfloor\beta\rfloor,\quad
 w=\begin{cases}0&\gamma=1,\\ 2q-4&\gamma<1.\end{cases}
$$
In the regime of (3) any positive limiting density $d$ satisfies
$$
   \Phi(rd/\gamma)\le0,\qquad
   \Phi(x)=(2a+1-\beta)x-a(a+1)-w x(\beta-x).                     \tag{5}
$$
In particular $\Phi(r/(c\gamma))>0$ suffices for the $c$-colour conclusion of §2.

Indeed take $Y=P/\gamma$ for the symmetric step approximation of paper.tex and put $R=\mathbb E d_F(x)Y(x,z)(1-Y(x,z))$, using $F$ here for the shadow indicator. Write $R_*$ for the absolute-value version. When $\gamma<1$, the threshold in Lemma row is $(k-3)/2=(q-1)\gamma$ by many.tex. Thus in Lemma defect the scaled difference is exactly $(L(x,z_i)-(k-3)/2)/\gamma$. All remaining steps there apply and give $R\ge-o(1), R_*\le(2q-3)R+o(1)$. When $\gamma=1$, $Y\in[0,1]$ so $R_*=R\ge0$ directly.

Set $\mu=\mathbb E\sum_{x\in e}Y(x,z)$ for a uniform block and independent uniform point, $\Delta=rR/d$, and take limits along a subsequence. By §2 and the same moment expansion, the second moment is at most $\beta\mu-\Delta$, where $\mu\ge rd/\gamma$ and $0\le\Delta\le\mu(\beta-\mu)$. Independently round the $r$ summands to adjacent integers preserving each mean. Apply $(Z-a)(Z-a-1)\ge0$ to their rounded sum $Z$. Since the sum of expected conditional variances is at most $rR_*/d\le(w+1)\Delta$ in the limit, this yields
$$
             (2a+1-\beta)\mu-a(a+1)\le w\Delta.
$$
Hence $\Phi(\mu)\le0$. The polynomial has exactly one positive root since $a\ge1$ and the linear coefficient when $w=0$ is positive. This proves (5).

Here is a comparison **within the local methods**. The baseline uses the minimum of the two bounds in many.tex and the basic bound of flag-density.md, with (5) applied using $\tau_0=\min(3-6/s,3r/(r+1))$. The projection bound counts triangle-containing witnesses too, since the selected projected edges cannot all be disjoint. The rows display the sign test for the indicated number of colours.

| $r$ | $k$ | $c$ | $\tau_0$ | $\tau$ | $\Phi_0(r/(c\gamma))$ | $\Phi(r/(c\gamma))$ |
|---:|---:|---:|---:|---:|---:|---:|
|4|6|3|$9/5$|$9/5$|$22/405$|$22/405$|
|6|9|5|$9/4$|$20/9$|$6/25$|$218/675$|
|14|22|14|$19/7$|$46/17$|$5818/32851$|$16022/79781$|
|11|15|12|$18/7$|$228/89$|$-9/560$|$63/3560$|
|13|22|12|$19/7$|$549/203$|$-109/12996$|$6277/376884$|

Thus the first three rows need no new tree count once rounding is used. In each of the last two the comparison increases the sufficient colour count from 11 to 12. In particular every twelve-colouring of an almost complete partial $S(2,11,n)$ has $\Omega(n^3)$ monochromatic fifteen-block sets on at most 138 points, and the analogous $S(2,13,n)$ assertion is for 22 blocks on at most 245 points. The signs in (5) are sufficient tests only. No optimality or external priority is asserted.

[DATA] [check_cross_trees.py](check_cross_trees.py) checks (1)–(2), connectivity, nonmerger, the two-member overlap estimate and exact rational comparisons. It uses 168 deterministic histories in uniformities 3 through 9, the 1,237 cached systems through eight triples and an additional eleven-triple example. It checked 818,582 nonempty trees, 150,730 of them having more than one edge, 13,797 components, 6,568 old component transitions and 12 source-target intersections. Finite tests are independent checks of the local counting, not a proof of the limiting argument.
