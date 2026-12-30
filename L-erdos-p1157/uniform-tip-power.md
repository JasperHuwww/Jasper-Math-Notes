# A uniform power for tips from one active test

**Later estimate.** [Relative activation](relative-activation.md) raises the multiplicity exponent to $6\cdot10^{-20}$ and gives the reversal range $N=O(n^{2+2^{-64}})$.

[PROOF, provisional hand proof] This combines the fresh-probe product of [tip innovations](ramsey/tip-innovations.md) with a quantitative version of [nested rectangles](nested-rectangles.md). Two normalizations matter. First restrict the second rectangle graph by **relative** activation before counting its rectangles. Then choose the predictor using the row marginal of the retained list, mixed with uniform measure. The former gives a fixed gap for the signed comparison and the latter keeps the gain independent of list mass. Only the double-positive angle count needs a rate.

## 1. Statement

Use a partial Latin square $E\subset X\times Y\times Z$ of order $n$, $|E|=(1/2+o(1))n^2$, with $N=o(n^3)$ four-edge sets on at most seven points. Set $R=1+N/n^2$ and $v=n/R$. Use the three cut and angle conclusions of [half cap §7](half-cap.md). Write $A_b,B_b$ for the domain and image of the matching $P_b$ of label $b$ with inverse $T_b$. Use the projection indicators $F,G,H$ on $XY,XZ,YZ$, and $g=2G-1$, $h=2H-1$.

Take any list of distinct triangles
$$
          (a,s,t),\quad (x,b,t),\quad(x,s,c)
$$
and let $m(a,b,c)$ count the representations on this list. Put $W(z)=g(a,z)g(T_b z,c)$ on $z\in B_b$. We only need
$$
      n^{-4}\sum_\tau\sum_{z\in B_b} H(s,z)1_{W(z)=-1}=o(1).          \tag{1}
$$
With the other active test $F(T_b z,s)$ interchange $X,Z$. Then
$$
       \boxed{\quad
       n^{-3}\#\{\tau:m(a,b,c)\le v^{\,2^{-105}}\}=o(1).\quad}       \tag{2}
$$
The exponent is absolute. Both the choice of sublist and the host may vary. We use only the two keys $(a,b,s),(b,c,s)$ for triangles. The conclusions therefore apply to abstract lists of $(a,b,c,s)$ with these two keys as well.

For $K(S)$ as in [tip innovations (3)](ramsey/tip-innovations.md), a consequence is
$$
 \boxed{\quad N=O(n^{2+2^{-106}})
        \quad\Longrightarrow\quad
     \liminf_n\inf_{|S|\ge\rho n}K(S)>0
                     \quad\text{for every fixed }0<\rho\le1 .\quad}   \tag{3}
$$
The positive lower bound may depend on $\rho$. This is an unsigned six-edge conclusion at half density. It does not bound the host density away from one half.

## 2. A fixed separation in a table with row repetitions

Let $A\subseteq X$ have size $(1/2+o(1))n$. In an $n$ by $n$ partial table $C(a,i)\in Z$, suppose each symbol occurs at most once in any column and at most $M=o(v)$ times in any row. Let $u_a(p),v_i(p)$ be arbitrary signs on $A$. Put
$$
                           \sigma=2^{-44}.
$$
Only $o(n^2)$ occupied positions satisfy
$$
       \#\{p\in A:g(p,C(a,i))\ne u_a(p)v_i(p)\}\le\sigma n .        \tag{4}
$$
All estimates are uniform by taking contrary sequences. We detail the argument because a direct one-cycle test would multiply the error in the angle with two missing crosses by a growing factor.

Suppose the contrary and keep a positive density of positions satisfying (4). At a fresh uniform $y\in Y$ call $c$ active if $T_y c$ is defined in $A$. All but $o(n)$ symbols have activation probability at least $a_0=249/1000$, by the cut of $G$ on $A$. Delete exceptions, losing at most $n$ positions per symbol.

### 2.1. Relative activation in the second rectangle graph

The first rectangle has entries
$$
 \begin{pmatrix}q&c\\r&t\end{pmatrix}
  =\begin{pmatrix} C(a,i)&C(a,j)\\ C(w,i)&C(w,j)\end{pmatrix} .
$$
Here $q,i$ recover $a$. All rectangles are ordered, with repetitions allowed. Write $B_q(i,j)\in[0,1]$ for the fraction of $w$ giving this rectangle at $q,i,j$, zero if the top row does not exist. Then $\mathbb E_{q,i,j}B_q(i,j)$ is the normalized rectangle count of the retained table and stays positive. For $y,q$ keep only fully active rectangles and among these retain a largest class of the two colours
$$
                    J_y(q,c)=g(T_y q,c)g(T_y c,q).
$$
Write $B_{yq}(i,j)$ for the resulting fractions of $w$. We have
$$
           \mathbb E_{y,q,i,j} B_{yq}(i,j)
                 \ge (a_0^4/2)\mathbb E_{q,i,j} B_q(i,j).          \tag{5}
$$
Indeed the normalized four-cycle count of a bipartite graph matrix $B$ is $\mathcal C(B)=n^{-4}\operatorname{tr}((BB^*)^2)$, convex by the Schatten norm and monotone entrywise on nonnegative matrices. Before the colour selection the activation subgraph of the retained table has mean matrix at least $a_0$ times its matrix. Apply Jensen then lose at most a factor two.

Let $\zeta=1/560<a_0^4/2$. Keep only indices $q,i,j$ for which
$\mathbb E_y B_{yq}(i,j)\ge\zeta B_q(i,j)$, setting the other entries of both arrays to zero. Call the resulting arrays $D_q,D_{yq}$. The unrestricted mass $\mathbb E D_q$ is bounded below by (5), since $B_{yq}\le B_q$. Now
$$
    \mathbb E_{y,q}\mathcal C(D_{yq})
          \ge\zeta^4\mathbb E_q\mathcal C(D_q),\qquad
           \mathcal R:=\mathbb E_q\mathcal C(D_q)
                     \ge(\mathbb E D_q)^4\gg1 .                   \tag{6}
$$
This second Jensen is at fixed $q$. In particular the loss in (6) is relative to the **same restriction** before activation. Its density need not be bounded below by an absolute constant.

### 2.2. The parity cost

Expand $\mathcal R$ on the nine independent indices
$q,i_0,i_1,j_0,j_1,w_{00},w_{01},w_{10},w_{11}$. This gives four first rectangles indexed by $\alpha,\beta\in\{0,1\}$ with top row $a_\alpha$ determined by $q,i_\alpha$ and companion $c_{\alpha\beta}=C(a_\alpha,j_\beta)$. These choices are made before drawing $y$. For the left side of (6) also impose activation and the common colour at $q,y$.

Compare the rectangle at $00$ with each of the other three. In each comparison multiply $J_y(u,u')$ over the sixteen cross pairs of slots. The product is one if the 32 evaluations in (4) are correct, by cancelling the two row and two column factors at each testing argument. Each evaluation costs at most $\sigma$ in probability over $y$ for a fixed base choice, by injectivity of $y\mapsto T_y u$ on its domain. The root-root factor is one. The two root-companion factors cancel by the colour.

All twelve factors involving at least one bottom slot equal $-1$ up to $o(1)$ full mass. Indeed the bottom row in that rectangle is fresh relative to the opposite rectangle, and in a specified column the displayed symbol costs at most $1/n$. Any single symbol on the opposite side has mass at most $1/n$ even before imposing restrictions, since at fixed top column indices a prescribed top companion determines $a_\alpha$ and then $q$. These two-symbol atoms are therefore at most $1/n^2$, with $y$ fresh, so both types of failed angle and all coincidences here have negligible cost.

Thus $J_y(c_{00},c_{\alpha\beta})=1$ for the other three companions. For **these** pairs their prior atoms are at most $M/n^2$. Indeed for $01$ vary $j_1$ after fixing the top row. For $10$ fix $q,i_0,j_0$ and use the column $j_0$ to recover $a_1$ from the target, leaving at most $M$ choices of $i_1$ at $q$. For $11$ also fix $j_1$ before $i_1$. Hence collisions and two occupied crosses have total cost $O(M/n+MN/n^3)=o(1)$, by the angle charge in [fresh flip (3)](fresh-flip.md). We do not charge two missing crosses here. Rather, the signs must **both be negative**.

At $p=T_y c_{00}$ the four companion signs now have product $-1$, whereas (4) used four times on the rectangle of companions gives product $+1$. The total cost in (6) is at most
$$
                     (3\cdot32+4)\sigma\mathcal R+o(1).
$$
This contradicts $\zeta^4>100\sigma$, proving (4)'s scarcity.

### 2.3. Consequence for one active test

Suppose (2) fails. Restrict to the indicated low multiplicities along a subsequence and let $\mathcal L$ be that list of mass at least some fixed $\delta>0$ in units $n^3$. Its maximum multiplicity is $o(v)$. At fixed $b$ use the table on $(a,s)$ with entry $c$ and signs
$$
           u_a(p)=g(a,P_b p),\qquad v_s(p)=h(s,P_b p),\quad p\in A_b .
$$
The two keys give exactly the table hypotheses and $|A_b|=(1/2+o(1))n$ outside negligible exceptions. Hence for uniform $\tau\in\mathcal L$ and uniform independent $z\in Z$,
$$
          \Pr[z\in B_b,\ H(s,z)=0,\ W(z)=1]\ge\sigma-o(1).        \tag{7}
$$
Indeed the mismatch in (4) is $W(z)\ne h(s,z)$, and (1) charges the other mismatch. The list density has disappeared from the main term in (7).

## 3. A quantitative prediction tail

Let a random parameter specify a law on $a\in X$ with marginal atoms $O(1/n)$ and conditional atoms at most $1/l$, $R/l=o(1)$. Write $\theta(z)$ for the conditional probability of $G(a,z)=1$ and $q(z)=\min(\theta(z),1-\theta(z))$. For each fixed $0<\lambda\le1/64$ we have, over the parameter and a uniform $z$,
$$
                        \Pr[q(z)\le\lambda]\le64\lambda+o(1).      \tag{8}
$$

For the set $U$ where $\theta\ge1-\lambda$ put $D=\mathbb E |U|/n$. Draw two rows independently from the law at a fixed parameter. At a fresh label keep the two outputs when they both fall in $U$. The probability is at least $(1-\lambda)^2D^2$ by Jensen and the matching property. The two missing opposite crosses cost at most $\lambda D$ each by dropping the other activation and using injectivity. Coincidences and two positive crosses cost $O(1/l+N/(n^2l))=o(1)$ by the pair atoms. Hence $D\le3\lambda+o(1)$.

For the set $U$ where $\theta\le\lambda$ use [fresh flip (6)–(9)](fresh-flip.md) with the parts permuted. Here are the details with the error retained. Draw a fresh label $y$. Push the active row law forward to symbols by $P_y$, retaining its mass $b_y$. Test those symbols on $T_y(U\cap B_y)$ of relative size $d_y$. Let $a_y$ be the mass of positive $G$ entries there under the pushed law and the full row denominator. With $D=\mathbb E |U|/n$ for this set, the cuts give $\mathbb E b_y d_y=D/4+o(1)$, since $d_y-|U|/(2n)=o_{L^1}(1)$ and the mean of $b_y$ over $y$ is $1/2+o_{L^1}(1)$ over parameters. The angular flip gives $\mathbb E(b_y d_y-a_y)\le\lambda D+o(1)$, using the original row marginal for the angular errors. Two draws of the pushed law and a second fresh label give
$$
     \mathbb E a_y^2\le2\mathbb E(b_y d_y-a_y)+o(1).
$$
Indeed the pushed atoms are at most $1/l$ and their unconditional means at most $1/n$ by injectivity as $y$ varies. Again the missing opposite cells cost the deficit in either order. Thus $(1/4-\lambda)^2D^2\le2\lambda D+o(1)$ and $D\le40\lambda+o(1)$. This proves (8).

## 4. Conditional prediction under the retained row law

Write $\mu$ for the marginal law of $a$ on the uniform list $\mathcal L$ of §2.3. Use
$$
           \pi=\tfrac12\mu+\tfrac12{\rm Unif}(X)
$$
to define the predictors. Its atoms are at most $O_\delta(1/n)$ by the first key. Set $m_0=\lfloor\log v\rfloor$ with natural logarithm, and draw independent uniform symbols $z_1,\ldots,z_{m_0}$. Put $X_j=g(a,z_j)$ and let $\nu_j$ be its conditional mean under $\pi$ given all probe symbols and the preceding signs. Put
$$
 q_j=(1-|\nu_j|)/2,\qquad
 \lambda=2^{-54},\qquad
 b_j=\frac{X_j-\nu_j}{2\max(q_j,\lambda)},\qquad
 Y_j=H(b,z_j)g(T_b z_j,c)
$$
with zero on undefined evaluations of $Y_j$. We have $|b_j|\le1/\lambda$, $b_j X_j\ge0$, and $b_j X_j\ge1$ if $q_j\ge\lambda$. The normalization is measurable with respect to the past and the probes. The conditional mean of $b_j$ is zero and its conditional second moment is at most $1/\max(q_j,\lambda)$.

For any fixed prefix of probe symbols there are at most $2^{m_0}\le v^{\log 2}$ sign histories. Delete histories of $\pi$-mass below $v^{-4/5}$, losing $o(1)$ mass. Conditional on the remaining histories the marginal row atoms are still $O_\delta(1/n)$ after normalizing the overall law, and the maximum atom within a history is $O_\delta(v^{4/5}/n)=o(1/R)$. Thus (8) applies to $q_j$ averaged over the history and the current uniform independent symbol. The assertion is uniform over the index and prefix by taking contrary sequences. Restoring deleted histories costs $o(1)$ since $\lambda$ is fixed. For thresholds above $1/64$ the right side of (8) is already at least one. Hence
$$
 \mathbb E_{\pi,\mathbf z} b_j^2
   \le 1+\sum_{a'=1}^{54}2^{a'}\Pr_{\pi,\mathbf z}
                          [q_j\le 2^{1-a'}]
   \le 1+54\cdot128+o(1).
$$
Since $\mu\le2\pi$, under the actual uniform list and independent probes
$$
       \Pr[q_j<\lambda]\le128\lambda+o(1),\qquad
                   \mathbb E b_j^2\le2^{14}                       \tag{9}
$$
for all large orders. The use of a law dominating the restricted row marginal makes both leading constants independent of $\delta$.

## 5. The product and the exponent

On $z\in B_b$ let $E_+$ denote $H(s,z)=0,\ W(z)=1$, and $E_-$ denote $H(s,z)=1,\ W(z)=-1$. We have exactly $W=h(s,z)+2\,1_{E_+}-2\,1_{E_-}$. Therefore
$$
 \mathbb E_{\mathcal L,\mathbf z} b_jY_j
   \ge 2(\sigma-128\lambda)-o(1)\ge\sigma .                       \tag{10}
$$
Indeed multiply by $b_j X_j\ge0$ at the current symbol. The signed term has mean $o(1)$ by the cut of $H$ at fixed $a,b$ and fixed earlier probes. At these fixed values the list is a set of $s$ by the first key and $H(b,z)b_j X_j$ is bounded independently of $s$. The loss on $E_-$ is $o(1)$ by (1). Use (7) and (9) on $E_+$. No product of predictions is replaced by a product of correct signs.

Take $t'=2^{-59}=\sigma/2^{15}$. Since $t'/\lambda=1/32$, log Jensen and $\log(1+u)\ge u-u^2$ for $|u|\le1/2$ give
$$
       \mathbb E_{\mathcal L,\mathbf z}\prod_{j=1}^{m_0}(1+t'b_jY_j)
         \ge \exp\{m_0(t'\sigma-2^{14} t'^2)\}
         =\exp(2^{-104}m_0).                                     \tag{11}
$$
At each fixed $b,c,\mathbf z$ the same product has integral exactly one over $a\sim\pi$. Remove the last factor by conditional centering and work backwards. All factors are positive and $\pi$ dominates half the uniform law. Thus the left side in (11) is at most $2\max m/\delta$ in the full denominator, by summing first over $a$ with $b,c$ fixed. This contradicts $\max m\le v^{2^{-105}}$ for large orders. It proves (2).

## 6. Consequences

For $R=o(v^{2^{-105}})$ condition on the tip of a uniform occurrence on the list after deleting whole tips under the threshold. On any contrary positive-mass list the inner labels have marginal atoms $O(1/n)$ and conditional atoms at most $v^{-2^{-105}}$. Apply [fresh flip (5)](fresh-flip.md) to the discrepancy set in $B_b$ using (1). This gives
$$
       n^{-4}\sum_\tau \#\{z\in B_b:W(z)=-1\}=o(1).                \tag{12}
$$
In particular (12) applies whenever $N=O(n^{2+2^{-106}})$, since $2^{-106}<(1-2^{-106})2^{-105}$. The first active test suffices throughout, with $X,Z$ interchanged when needed. For actual triangle lists (12) in turn excludes positive mass at $m=o(v)$ by the two-draw argument of [adaptive triangles §7](adaptive-triangles.md). Equivalently $v/m$ is tight in occurrence mass in this range.

On any graph of label pairs having negligible unsigned reversal mass, both tests hold on its actual triangles by [adaptive triangles §7](adaptive-triangles.md), symmetrizing first. In the case of a dense square, (12) contradicts [three-input paths (1)](ramsey/three-input-paths.md). This proves (3). The last contradiction uses the square hypothesis. It has not been proved for an arbitrary graph by this argument.

## 7. Checks and comparisons

[DATA] [Finite checks](code/check_codex_uniform_tip_power.py) verified the rational margins, 196 relative Jensen tests with 48,568,565 prior and 15,203,978 activated records, 2,626 conditional moment checks, 86,800 signed identities, 4,890 exact mixed-law normalizations and 235 multiplicity bounds. [Earlier nested checks](code/check_codex_nested.py) and [fresh flip checks](code/check_codex_fresh.py) also passed. The first test uses auxiliary tables and synthetic activations with a threshold adapted to the minimum activation on each small table. Its prediction examples use a larger clipping parameter to exercise both branches. The parameter inequalities for the proof are checked separately at the stated constants. These tests do not establish any limiting count.

The starting point is [tip innovations](ramsey/tip-innovations.md), which gives a density-dependent exponent for two tests and a density-independent exponent on one extra strip. The parallel [one-test argument](ramsey/one-test-powers.md) uses uncertain history classes and an additional angular defect in the base of its power. Here (4) is applied on the original table before revealing histories. This is what permits the unquantified errors on two missing crosses. The second activation inequality in [flipped activation (2)](ramsey/flipped-activation.md) has the same purpose as the complement estimate in §3. Only the hypotheses in §3 here are used.

For powers relative to the effective input rank under both tests see [tip innovations §7](ramsey/tip-innovations.md) and [return powers §6](return-powers.md).
