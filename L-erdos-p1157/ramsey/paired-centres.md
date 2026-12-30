# Two crossed pivots as a single horizontal second moment

[PROOF, provisional hand proof.] The only analytic condition in §§1–4 is vanishing of the **crossed** counts of [ring charts §1](ring-charts.md). We use no box or inverse theorem for the two-pivot identity. The relation for a third pivot is different.

## 1. A finite invariant

Let $m>1$ be odd, $R=\mathbb Z/m$, $V_k=R^k$, $Z_k=\bigwedge^2_R V_k$ and $H_k=3Z_k$. Give $V_k\times Z_k$ the uniform law. Write $A_k$ for the horizontal walk
$$
                  (r,z)\longmapsto (s,z+r\wedge s)
$$
with $s$ independent uniform, and $P_k$ for the simple graph retaining just primitive steps, meaning that $s-r$ is nonzero modulo every prime dividing $m$. For a subset $U$ (also its indicator) put
$$
 h_U(r,\bar z)=\mathbb E_{\zeta\in H_k}U(r,z+\zeta),\qquad
 L_{m,k}=\max_{U\ \text{independent in }P_k}\mathbb E h_U^2.
$$
Here and below $\bar z=z+H_k$. Then
$$
 \boxed{\quad \Gamma_2(m)=L_m:=\lim_{k\to\infty}L_{m,k}
                    =\inf_{k\ge1} L_{m,k} .\quad}                    \tag{1}
$$
Equivalently one can maximize the limiting second moment with $\langle U,A_kU\rangle=o(1)$ as $k\to\infty$. This places all the optimizations on single horizontal graphs, also for composite $m$. We still do not know the numerical limit. In particular at $m=3^l$, $a=\chi_{3,l}$ and $\lambda=\chi_{3,1}$, the bounds include
$$
     \max(\lambda,a^2)\le L_m\le B_\lambda(a),
$$
with strict upper inequality when $a>\lambda$, by [ternary descent](ternary-descent.md). At $3\nmid m$ the independent centre copies of [horizontal copies §1](../horizontal-copies.md) give $L_m=\Lambda_m^2$. No equality $\Delta_2(m)=L_m$ for general $m$ is used here.

## 2. A normalization at all three pivots

Work first in a horizontal group $(i,u)(k,v)=(i+k,u+v+B(i,k))$ of odd order with alternating biadditive $B$. At pivot $C$ in $ABC=1$ the input pair $A,B^{-1}$ is $(i,u),(k,v)$. Use the coordinates $q=i+k$, $r=i-k$ and $z=2(u+v)$ of [ternary descent (5)](ternary-descent.md). With $q$ constant the crossed law is horizontal. At the rotated pivots the input pairs are $B,C^{-1}$ and $C,A^{-1}$. Before any normalization their coordinates are
$$
\begin{array}{c|ccc}
 & q_d & r_d & z_d^{\rm raw}\\ \hline
 C & q & r & 2(u+v)\\
 A & i-2k & -i & 2(u-2v-B(i,k))\\
 B & k-2i & k & 2(v-2u+B(i,k)).
\end{array}
$$
At $A$ left translate the horizontal point by $(-q_A,0)$, at $B$ by $(q_B,0)$. At both then apply $(r_0,z_0)\mapsto(-r_0/2,z_0/4)$. Each map at fixed $q_d$ preserves the horizontal walk by alternation and biadditivity. Both new rows are $r$, and the aligned readings are
$$
           z_C=2(u+v),\qquad z_A=(u-2v)/2,\qquad z_B=(v-2u)/2.       \tag{2}
$$
For instance the shift of the raw centre at $A$ is $B(-i+2k,-i)=2B(i,k)$. At $B$ the shift is $-2B(i,k)$.

All three readings agree modulo $H=3Z$. Any two are independent uniform on the shared coset conditional on that coset and the projected inputs. For example $z_A=z_C/4-3v/2$ with $v$ still uniform given $z_C$. For $A,B$ use the same elimination, or use that the first entry of each defining row is a unit and each pair determinant is three times a unit. The joint law of all three has the additional constraint
$$
                         z_C+4z_A+4z_B=0.                          \tag{3}
$$
Conversely (3) and the shared coset determine the support, with the uniform measure, since each pair determines the third. The common row is independent of these readings.

Take the free horizontal group at dimension $k$. Use a maximizing $U$ in §1 and mark a table cell precisely when $U(r,z_C)U(r,z_A)=1$. By (2) its mean is $\mathbb E h_U^2$. The crossed probability at each tested pivot is at most $\langle U,A_kU\rangle$, since that pivot alone supplies an upper bound and its normalization preserves the walk. This is at most $\sum_{p\mid m}p^{-k}$. Thus $\Gamma_2(m)\ge\limsup_k L_{m,k}$. This works for any specified pair, and with any sequence of scarce $U$.

## 3. Pulling back a fibre moment

Let $V,Z$ be finite abelian groups, $mZ=0$, with alternating biadditive $B:V\times V\to Z$. Take an indicator $U$ of horizontal count $\epsilon$ and second moment $M$ after averaging in $3Z$ at fixed row. We claim, for every fixed $k$,
$$
                     M\le L_{m,k}+|E(P_k)|\epsilon .               \tag{4}
$$
The domain group $V$ can contain arbitrary other primes. In particular its exponent need not divide $m$.

Put $V_0=V/mV$. The pairing factors through $V_0$ in both entries. Sample a map $L:V_k\to V_0$ with independent uniform basis images, an independent uniform $d\in V_0$ and $c\in Z$. Use the induced map $D:Z_k\to Z$ given by $D(r\wedge s)=B(Lr,Ls)$. Independently lift each $d+Lr$ uniformly to $x_r\in V$, once per **source row**. Pull back $U$ by
$$
         (r,z)\longmapsto (x_r,c+B(d,Lr)+Dz).                     \tag{5}
$$
On every primitive edge the increment in $V_0$ is uniform by the unit ideal condition, independently of the starting row there by $d$. The distinct source rows use independent lifts, hence give two independent uniform rows in $V$. The starting centre is independent uniform by $c$. The change of centre is $B(x_r,x_s)$, giving the desired full walk law. Therefore with probability at least $1-|E(P_k)|\epsilon$ the pullback is independent in $P_k$.

For a fixed source low vertex, condition on $L,d$, the lifted rows and $c\bmod3Z$. The pullback fibre mean averages over a translate of $D(3Z_k)\subseteq3Z$. Averaging also over the unused part of $c$ gives the target fibre mean at $x_r$ and the induced residue. Jensen shows the expected **square** can only increase. After removing the conditioning the target row and residue are independent uniform. Thus the expected second moment is at least $M$, proving (4) by using the upper bound one on the failure event. No surjectivity of $D$ is needed.

For $l\ge k$ and a maximum independent set for the moment in dimension $l$, use the coordinate inclusion $V_k\hookrightarrow V_l$ in (5) with uniform $d,c$. It sends primitive increments to primitive increments, so there is no failure term. The same Jensen argument gives $L_{m,l}\le L_{m,k}$. In (4) taking a sequence of scarce indicators, first at fixed $k$ and then $k\to\infty$, proves the assertion of §1 about vanishing counts.

Finally take any sequence from the definition of $\Gamma_2(m)$. The cover and saturation of [ternary descent §§2,5](ternary-descent.md) give two indicators $U_d$ with vanishing horizontal counts averaged over $q_d$. Even abelian factors can be included by their sum and first coordinate. We need the normalization of §2 here only for the lower example. At every pivot, the projection used in the upper bound is the one in its own chart. Apply (4) on each $q_d$ slice and average at fixed $k$. Both squared moments in ternary descent (4) are at most $L_{m,k}+o(1)$. Send $k\to\infty$. This gives the other direction of (1).

## 4. A graph with two centre labels

At each $k$ use vertices $(r,z_1,z_2)$ with $\bar z_1=\bar z_2$. To take a step choose $s$ uniformly and an index $a\in\{1,2\}$ uniformly. Set $z'_a=z_a+r\wedge s$, then sample the remaining label uniformly on the same residue as $z'_a$. Retain only primitive steps for the simple graph $J_k$. We have the finite equality
$$
                         \alpha(J_k)/|J_k|=L_{m,k}.                \tag{6}
$$
In fact project an independent set to $(r,z_1)$ and $(r,z_2)$ separately. Each projection is independent in $P_k$, since any two filling labels could occur on that edge. The original density is at most the mean product of the two fibre means. Cauchy bounds this by $L_{m,k}$, and the product of two copies of a maximizing indicator attains it.

The vanishing threshold of the full labelled walk as $k\to\infty$ is $L_m$ as well. At each index its pair count is the horizontal count of the corresponding conditional mean given $(r,z_a)$. Threshold each at a slowly decreasing level. This loses $o(1)$ in covering the mark and preserves scarcity in each projected walk. Apply (4) and Cauchy as before. The converse follows by (6) and the excluded step mass. It would be insufficient to push an arbitrary fixed labelled edge forward by a random exterior map and presume that the discrepancy on its unused coordinate becomes a uniform element of $3Z$.

Consequently for any $\eta>0$ there is a finite simple graph with independence ratio at most $L_m+\eta$. It has labels as in $J_k$ and one valid index at every edge. At every vertex the differences of its neighbours' rows from its own are linearly independent modulo each prime dividing $m$. Indeed apply the thinning of [ring charts §2](ring-charts.md) to the labelled walk. Its marginals are uniform and symmetric, and the incident row increment is uniform even given the index, conditioned only on primitivity. Bounded expected degree, the uniform supersaturation at fixed excess given by the vanishing threshold and the finite union bound are exactly the inputs there. If the desired excess exceeds one minus the threshold, one can decrease it. This supplies a candidate graph for an actual four-position comparison. The issue is the simultaneous control of the two records when their centre labels differ by an element of $3Z$.

## 5. A lower example and a necessary distinction for three pivots

For any three scarce indicators $U_C,U_A,U_B$ on the same free horizontal walk one can take the mark $\prod_d U_d(r,z_d)$ using (2). There is no independent choice of the third lift. With $w$ a representative of the common residue, write $z_d=w+t_d$. For $t_C,t_A$ independent uniform in $H_k$, take
$$
                    t_B=-(9w+t_C+4t_A)/4 .
$$
This defines a lower example for $\Gamma_3(m)$ with mean given by the corresponding triple product. The crossed tests are each bounded by the individual horizontal counts. In particular at $m=9$, $4$ acts as the identity on $H_k$ and $t_C+t_A+t_B=0$. If all three fibre sets are one common coset of an index-three subgroup of $H_k$, the conditional product has mean $1/9$ while the product of the three means is $1/27$. This checks the conditional law only. Filling all fibres in this way need not give a scarce indicator. In a general upper bound $U_d$ can also depend on $q_d$. These three projected parameters need not coincide.

## 6. Checks and subsequent transfer

[Finite checker](check_ternary_descent.py), seed 11571165. Across nine moduli it checked 13,500 horizontal transitions, 10,329 triples of aligned readings, 11,727 pair atoms and 1,800 exterior maps with fibre Jensen tests. The incorrect alternative $4z_C+z_A+z_B=0$ failed 8,912 times. Two enumerations found independence number 6 on 27 points in the ternary field graph of dimension two. In a separate line test over $\mathbb Z/9$ retaining a central coordinate from an ambient plane, the one-set and two-label maxima at one residue both gave 9 on the three row classes before normalization.

The subsequent [paired four](paired-four.md) gives a provisional four-slot transfer under the local analytic inputs, without identifying the numerical limit. The decreasing weighted version is [weighted pivots §4](weighted-pivots.md).
