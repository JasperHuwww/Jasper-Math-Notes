# A five-entry binary turn and partially defined signs

[PROOF, provisional, priority independent review] We work in the setting of [tip signatures §1](tip-signatures.md). The degree limit is one half and the number $N$ of actual four-sets on at most seven physical points is $o(n^3)$. We use the three shadow cuts at half. The proof does not assume a rate for these errors.

## 1. The test

Write $P_x$ for the partial matching from $Y$ to $Z$ at $x$. Start with a genuine triangle at tips $i,b,v$ and take a turn with label $x$:
$$
   (i,j,t),\ (r,b,t),\ (r,j,v),\qquad (x,b,c),\ (x,l,v).
                                                                    \tag{1}
$$
This is a binary proof of $(i,l,c)$. Let $W(i,l,c)$ count the ordered choices including repetitions between the two pieces. Let $J_5$ count choices in units of $n^4$ passing
$$
                       F(i,l)G(i,c)H(l,c)=1.                       \tag{2}
$$
Use $D=n^{-3}\sum m^2$ for the genuine triangle multiplicities, $K=\mathcal N/n^4$ for the ordinary cube statistic with repetitions, and $B_Y,B_Z$ for the two genuine raw one-shift costs at length seven from [tip signatures](tip-signatures.md).

* If $B_Y+B_Z+J_5=o(1)$, then for every fixed $t_0\in(0,1/2)$ and every fixed integer $d$, all but $o(n)$ indices $i$ have **more than $d$ singular values above $t_0$** in $K_i(b,v)=4m(i,b,v)/n$. This holds even on the submatrix on the holes $B_i^\circ\times C_i^\circ$. There is no crossed seven-slot hypothesis in this statement.
* If $B_Y+B_Z=o(1)$ and the indicated singular count stays bounded on a positive fraction of the $i$, then $J_5$ stays bounded below. There are $\gg n^3/\min(D,K)$ distinct originally missing targets with three actual owners, each with $\gg n$ injective ordered binary five-proofs. For each fixed $\epsilon>0$ one deletion of at most $\epsilon n^2$ entries can give minimum binary cost **exactly five** at this scale with all three owners still present, with infinite integral and word costs simultaneously. There are $\gg n$ targets with vertex-disjoint six-point owner triangles.

The second conclusion about actual targets also follows just from $J_5$ bounded below and $D=o(n)$. Under $B_Y=o(1)$ the latter condition follows from the equal-letter term $B_Y\ge n^{-4}\sum_{i,b,v}m(i,b,v)^2 d_b$, with $d_b$ the normalized degree. Replacing $d_b$ by $1/2$ costs $o(1)$ by the line bounds. The pattern is different from the integral punctured grid of [five and seven](../five-seven.md).

## 2. Exact returns and second moments

On $Y\times Z$ let $V$ be the sum of the partial permutation matrices of the involutions $(b,v)\mapsto(P_x^{-1}v,P_xb)$. Write $T$ for the matrix of occupied entries with row $i$ and columns $(b,v)$, and $M$ for the corresponding genuine tip matrix. By pair uniqueness the only degenerate triangle choice is three copies of the same entry. Thus
$$
           TV=M+T,\qquad W=MV,\qquad
           \sum_{q\in T} W(q)=\sum_q m(q)^2+\sum_{q\in T}m(q).       \tag{3}
$$
The last equality uses symmetry of $V$. In particular $J_5\ge D/n$. The squared projection satisfies
$$
                  \sum_q W(q)^2\le n^5\min(D,K).                  \tag{4}
$$
Indeed $\|V\|_{\rm op}\le n$. For the other bound, $W\le TV^2$ entrywise, $\|T\|_{\rm op}\le\sqrt n$ by disjoint row supports, and $\|V^2\|_F^2\le\mathcal N$. Here $V^2$ is precisely the matrix $C$ in [prism pages §2](prism-pages.md) with indices $(j,u),(j',u')$. The two letters of the product share the intermediate grid position, and summing over its two coordinates gives the two brackets in that proof. Use the bound there, without assuming equality between ordinary and transposed counts.

## 3. What the failed test means

Fix $i$ and draw $(b,v)$ with probability proportional to $m(i,b,v)$. Call this law $P_i$. The normalizer is $(1/8+o(1))n^2$ for almost every $i$, by [tip signatures (3)](tip-signatures.md). Independently sample a uniform $x$. Use the masks and signed answers
$$
 \begin{split}
   A(b,x)&=F(x,b),& R(b,x)&=A(b,x)g(i,P_x b),\\
   C(v,x)&=G(x,v),& S(v,x)&=-C(v,x)f(i,P_x^{-1}v).
 \end{split}                                                       \tag{5}
$$
An undefined answer is zero. We will also use a different experiment, the **pin**, in which the triangle is uniform at $i$ and $x=r$ in (1). For this experiment the $(b,v)$ law is still $P_i$. The two projections $(b,x),(v,x)$ are bounded by $O(1/n^2)$ per atom, since either pair at fixed $i$ determines the entire triangle when $x=r$. At this pin always $R=1,S=-1$.

Here are all the asymptotic inputs to the spectral argument. They hold along any typical choice of $i$ satisfying the estimates below. Write $B=B_i^\circ$ and $E=C_i^\circ$. Both have size $(1/2+o(1))n$. The marginals of $P_i$ are within $o(1)$ in variation of uniform on $B,E$ respectively. The mass outside $B\times E$ is negligible. All functions below may be extended by zero as needed.

For $B_Z=o(1)$, every subset $U\subset Z$ satisfies
$$
  \mathbb E_{b,x}\left|n^{-1}\sum_{v\in U} m(i,b,v)(C(v,x)-1/2)\right|=o(1)
                                                                    \tag{6}
$$
uniformly in $U$, where the average uses uniform $b,x$. Indeed restrict each raw law $\lambda_{ib}$ to $U$. Its one-shift cost can only decrease, by nonnegativity. The signed degree estimate [letter pin (3)](../letter-pin.md) bounds the mean square by twice the original mean cost at $i$ plus the mean over $b$ of $\sum_v\lambda_{ib}(v)|d_v-1/2|$. The latter is at most $w$ by the line sums, and the former is small for almost every $i$. The estimate for the $A$ mask follows from $B_Y=o(1)$. Consequently in expectations over $P_i$ and an independent uniform $x$, a factor $C$ can be replaced by $1/2$ against any bounded test of $(b,x)$ times a bounded function of $(v,x)$ constant in $v$ on a fixed bounded number of classes independent of $x$. Sum (6) over those classes after taking the absolute value. For $A$ exchange the sides. The estimates remain valid under an $o(1)$ variation change of $P_i$.

In the independent experiment, $\mathbb E R,\mathbb E S=o(1)$. For instance on uniform $B\times X$ the numerator for $R$ is $\sum_{b\in B,c} H(b,c)g(i,c)=o(n^2)$ by the cut of $H$ and the degree at $i$. Use (6) to obtain
$$
 \mathbb E AC=1/4+o(1),\qquad
 \mathbb E RC=\mathbb E AS+o(1)=o(1).
$$
All but a vanishing mass of the doubly defined tests have $H(l,c)=1$. Indeed the marginal of $(b,v,x)$ before conditioning on $i$ is dominated by a constant times uniform by the line sums in $i$ with the original $n^4$ denominator. Tips with $H(b,v)=1$ cost $O(Nn)$ choices by the covered-pair charge. For defined moves the involution interchanges the two positions, and both are occupied on only $O(N+n^2)$ moves by the double-positive four-set charge. The total defined mass in units $n^3$ is $1/4+o(1)$, and the mass with $H(b,v)=1$ is $1/8+o(1)$ by cut convergence. Symmetry gives the same single count at the other end, so double negatives have vanishing mass. These averaged exceptions transfer to almost every $i$.

Thus $J_5=o(1)$ implies that $R=1,S=-1$ has probability $o(1)$ for independent $x$. The opposite disagreement has the same probability up to $o(1)$ by the two signed means on $AC$. In particular
$$
       \mathbb E RS=1/4+o(1),\qquad
       \mathbb E R^2=\mathbb E S^2+o(1)=1/2+o(1).                  \tag{7}
$$
This argument keeps the masks. Filling every undefined position by a fixed sign before the comparison would not give (7).

## 4. A finite-dimensional obstruction with erasures

Suppose along a subsequence one can take typical indices $i$ where $K_i|_{B\times E}$ has at most $d$ singular values above $t_0<1/2$. Such a choice is possible if the conclusion of §1 fails, by taking the errors in §3 to zero sufficiently slowly. We replace $P_i$ in the independent experiment by a law $P$ on $B\times E$ with exactly uniform marginals at $o(1)$ variation cost. We need some control on its singular values.

By [tip signatures (3)](tip-signatures.md), on these sets the mean absolute deviation of row and column sums of $K_i$ from one tends to zero. Remove the rows and columns above $1+\xi$ in sum, setting them to zero, with $\xi\to0$ sufficiently slowly that the total loss is $o(n)$. Divide the remaining matrix by $(1+\xi)\max(|B|,|E|)$. Its marginals are bounded by the desired ones and its mass is $1-o(1)$. Add the product of the two deficits divided by their common mass if positive. This gives $P$ as claimed. The conditional averaging operator $L$ from $E$ to $B$ has matrix $|B|P$ in function coordinates and $\sqrt{|B||E|}P$ in orthonormal coordinates for the uniform laws. It is a contraction. By the rank-one addition and restriction, at most $d+1$ singular values exceed $t_0$.

All subsequent norms use uniform probability on the corresponding side and on $x$. Pairings across sides use $P$ and independent $x$. For example, $\langle R,LS\rangle=\mathbb E_{P,x} RS$. Denote by $p,q$ the conditional means of $R,S$ on partitions of $B,E$, keeping the full $x$ coordinate. There are choices of partitions, of size growing sufficiently slowly, such that (6) may be used for bounded tests constant on their classes on the indicated side and
$$
 \begin{split}
   |\langle R-p,Lq\rangle|+|\langle p,L(S-q)\rangle|&=o(1),\\
   R'=R-2Ap,\qquad S'=S-2Cq
 \end{split}                                                       \tag{8}
$$
have $o(1)$ projection in norm on the left and right singular spaces above $t_0$, respectively, with $x$ retained.

Here are details of this choice. First work at fixed accuracy $\delta>0$. Resolve each of the at most $d+1$ unit singular functions on each side to within $2\delta$ in $L^1$ by a bounded step function, by truncating at $1/\delta$ then rounding in mesh $\delta$. Start with the common partition on each side. Refine them as follows. If $|\langle R-p,Lq\rangle|>\delta$, write $Lq=\sum_j (L1_{V_j})(b)q_j(x)$ with $V_j$ the current classes on $E$. Subdivide $B$ by rounded values of these conditional probabilities, with mesh at most $\delta/(2\#\{V_j\})$. This approximates $Lq$ uniformly within $\delta/2$, and the new mean of $R$ differs in norm from $p$ by at least $\delta/4$ by Cauchy. The analogous refinement on $E$ addresses the other term. The sum of the two squared norms increases by at least $\delta^2/16$ per refinement and never exceeds two. Thus the sizes at termination are bounded solely in terms of $\delta,d$.

For a resolved left singular function $u$ use its bounded step approximation $u_0$. The inner product in $b$ of $R-p$ with $u_0$ is zero for each $x$. For the term $(1-2A)p$ the integral over $x$ of the absolute inner product is $o(1)$ by the mask replacement for $A$, using an arbitrary sign in $x$ and the fixed bounded partition. These inner products are bounded uniformly for fixed $\delta$, so their mean squares tend to zero. Passing from $u_0$ to $u$ costs at most $6\delta$ pointwise in $x$ because $|R'|\le3$. The same proof applies to $S'$. Now decrease $\delta$ to zero sufficiently slowly. All bounds just used, and the finitely many replacements below, are uniform at each fixed accuracy. This proves (8) and the projection assertion without any delocalization assumption.

Put $a=\|p\|^2$, $b_0=\|q\|^2$, $c_0=\langle p,Lq\rangle$. Since $AR=R$ and $CS=S$, mask replacement gives
$$
 \|R'\|^2=\tfrac12-2a+o(1),\qquad \|S'\|^2=\tfrac12-2b_0+o(1).
$$
In the cross term replace $C$ against $R q$, $A$ against $p S$, and both masks successively against $p q$. Each uses the indicated class restriction on just one side. This gives by (7) and (8)
$$
 \langle R',LS'\rangle
    =\tfrac14-\langle R,Lq\rangle-\langle p,LS\rangle+c_0+o(1)
    =\tfrac14-c_0+o(1).
$$
Since $c_0\le(a+b_0)/2$ the spectral bound now gives
$$
 \tfrac12(\tfrac12-a-b_0)
       \le \tfrac14-c_0
       \le t_0(\tfrac12-a-b_0)+o(1).
$$
The strict inequality $t_0<1/2$ forces $a,b_0,c_0\to1/4$. Thus $U=2p,V_0=2q$ satisfy
$$
 \|R-AU\|+\|S-CV_0\|=o(1),\qquad
             \mathbb E_{P,x}|U(b,x)-V_0(v,x)|^2=o(1).             \tag{9}
$$

## 5. Returning to the very same pin

The last assertion of (9) holds also for $P_i$ by variation and boundedness, extending by zero outside the sets. Its independent $x$ cannot simply be replaced by the pin $r$. We give the additional argument.

First $U$ is within $o(1)$ in norm of its projection on the at most $d+1$ leading left singular functions in the $b$ variable. Indeed $\|U\|\to1,\|V_0\|\to1$ and $\langle U,LV_0\rangle\to1$ imply $\|L^*U\|\to1$, while all other singular values are at most $t_0$. Similarly for $V_0$. These two low-rank approximations use a common space $\mathcal H$ of **functions of $x$** of dimension at most $2(d+1)$, by taking the span of their coefficient functions. Write $\Pi$ for the orthogonal projection on that space under uniform $x$. Then
$$
            \|U-\Pi U\|+\|V_0-\Pi V_0\|=o(1).
$$
On the pin, restrict to $b\in B,v\in E$, losing $o(1)$. Both projection errors and the two prediction errors in (9) cost $o(1)$ in mean absolute value there by the endpoint-query bounds in §3. Yet for an orthonormal basis $\phi_j$ of $\mathcal H$,
$$
  |(\Pi U)(b,r)-(\Pi V_0)(v,r)|
   \le \|U(b,\cdot)-V_0(v,\cdot)\|_{L^2_x}
                  \left(\sum_j|\phi_j(r)|^2\right)^{1/2}.
$$
By Cauchy the expectation on the pin is $o(1)$. The first factor has vanishing second moment by the **actual** $(b,v)$ marginal, and the second has bounded second moment by the $O(1/n)$ pin marginal and fixed dimension. This contradicts $A=C=1,R=1,S=-1$ on every pin. In particular no bounded count above a fixed threshold below one half is possible in the small-test regime.

## 6. Injective records and the cost separation

Assume $J_5$ bounded below and $D=o(n)$. By (3) the actual targets cost $o(n^4)$ choices. The five slots in (1) use nine names. The three extra owners are
$$
                    (i,l,w),\qquad(i,p_0,c),\qquad(a_0,l,c).
$$
They should supply three new names. Remove first triangles with any occupied tip pair, at cost $O(Nn)=o(n^4)$. For a fixed first triangle, varying $x$ makes $c,l$ individually injective. Collisions of $x,c,l$ with any earlier names on their axes therefore cost $O(n^3)$ choices. Missingness excludes $w=c,p_0=l,a_0=i$. The holes give $w\ne v,p_0\ne b$. Also $w=t$ or $p_0=j$ would force $l=j$ or $c=t$, already excluded. We have $a_0\ne x$ since $b\ne l$. Finally $a_0=r$ costs only $O(n^3)$ choices. Fix the second triangle $(a_0,l,c),(x,b,c),(x,l,v)$. It gives $b,v$ and fixes the first pivot $r$ in this collision, hence determines the first triangle. These are all the exclusions.

The finite pattern on the twelve distinct names has binary minimum five and no integral proof of the target. Each extra owner has a private name, so its coefficient must vanish. The first three slots must have equal binary coefficients by their internal triangle. The two remaining slots are linked to them at $b,v$, and the target forces all five coefficients to be one. Over the integers alternation around the triangle forces zero, impossible at $i$. Abelianization rules out a word proof. As in [prism pages §4](prism-pages.md), independently mark each vertex by a name on its axis with a small fixed probability per name and otherwise leave it blank. Retain the eight types and the all-blank entries. With positive probability a fixed fraction of the injective assignments survives as prescribed and at most $\epsilon n^2$ entries are deleted. Indeed the count is bounded by $n^4$, its expectation is a fixed positive fraction of that scale, and the total number of nonblank vertices is at most $\epsilon n$ with probability tending to one. Projection onto names proves the same minimum and impossibilities throughout this one subtable.

In either table discard targets with fewer than $\gamma n$ prescribed certificates at cost at most $\gamma n^4$. Owners are uniquely specified by the target. Use (4) and Cauchy on the remaining mass to obtain $\gg n^3/\min(D,K)$ targets. Each specified pair of target vertices has at most $n^2$ assignments. For example $i,l,x$ fix $v$ and leave at most $n$ choices on the first tip line. At fixed $l,c,x$ one knows $b,v$, again with at most $n$ choices. This bounds the number at any root or owner tip by $n^3$ by pair uniqueness. Greedy selection therefore gives $\gg n$ disjoint six-point supports. This does not produce a fourth entry on any of them.

## 7. Quantitative version by projecting on the query coordinate

[PROOF, provisional, priority independent review] A different argument gives a power bound and avoids the iterated partitions in §4 entirely. We state a finite abstract version to specify the conditioning.

Let $P$ be any joint probability on two finite sets and $L$ its conditional averaging operator from the second side to the first, using their marginal probability norms. Take an independent query $x$ of law $\nu$. Use real answers $R(b,x),S(v,x)$ in $\{0,1,-1\}$ with masks $A=R^2,C=S^2$. In this section the norms in the side variables always use the marginals of $P$. Let
$$
 \begin{split}
 \chi&=|\mathbb E RS-1/4|+|\mathbb E A-1/2|+|\mathbb E C-1/2|,\\
 \mu_A&=\sup_{|a(b)|\le1}\|L^*((2A-1)a)\|_{L^2(v,x)},\\
 \mu_C&=\sup_{|a(v)|\le1}\|L((2C-1)a)\|_{L^2(b,x)},\qquad \mu=\mu_A+\mu_C .
 \end{split}
$$
Inside each supremum the test $a$ does **not** depend on $x$. Suppose a subprobability $\mathcal W$ on $(b,v,x)$ has mass at least $\kappa>0$, lies on $R=1,S=-1$, and has the two side-query projections bounded by $M$ times the respective marginal products with $\nu$. Suppose its $(b,v)$ projection is dominated by $P$ plus a nonnegative measure of mass $\omega$.

For $0<t_0<1/2$, let $d\ge1$ bound the number of singular values of $L$ above $t_0$. Then
$$
        \boxed{\quad 1\ll_{\kappa,M,t_0}
                  d(\chi+\omega)+d^{5/2}\mu .\quad}                \tag{10}
$$
This is a finite test on the true variables, with no sampling of auxiliary response words.

**Proof.** Let $U_j,V_j$ be the top left and right singular functions, one pair for each singular value above $t_0$. On $L^2(\nu)$ take the positive operator which is the sum of the outer squares of the at most $2d$ functions
$$
          x\mapsto \langle U_j,R_x\rangle_b,\qquad
          x\mapsto \langle V_j,S_x\rangle_v.
$$
Its kernel diagonal is at most two by Bessel. For $0<\lambda\le1$, project in $x$ onto its eigenspaces of eigenvalue at least $\lambda$, using an orthonormal basis $\phi_1,\ldots,\phi_m$. Write $p=\Pi R,q=\Pi S$, and expand them in this basis with coefficient functions $p_j(b),q_j(v)$. We have
$$
 m\le2d,\qquad \sum_j\phi_j(x)^2\le2/\lambda,\qquad
 \sum_j p_j(b)^2,\ \sum_j q_j(v)^2\le1 .
$$
The sum of squared norms of the leading left and right projections of $R-p,S-q$ is at most $2d\lambda$ by the discarded trace. In addition $\langle R-p,Lq\rangle=\langle p,L(S-q)\rangle=0$ exactly since $L$ acts only on the side variables.

Set $z=\sqrt{d/\lambda}\,\mu$. We record the needed mask estimates. With $A_0=2A-1$ and $C_0=2C-1$,
$$
          \|L^*(A_0p)\|_2+\|L(C_0q)\|_2\ll z,\qquad
          |\mathbb E A_0p^2|+|\mathbb E C_0q^2|\ll z.             \tag{11}
$$
For the first bound apply Cauchy to the basis expansion at each $(v,x)$ and then the definition of $\mu_A$ to the $m$ functions $p_j$. For the second, put $h_{jk}(x)=\mathbb E_b A_0 p_j p_k$. A direct bound by $m^2$ tests individually would lose a factor. Instead, for each fixed $j$, the map
$$
        (\alpha_k)_k\ \mapsto\ \sum_k\alpha_k h_{jk}
$$
has operator norm at most $\mu_A$ from Euclidean space to $L^2(\nu)$, by the pointwise coefficient bound and marginal averaging. To obtain the required **summed** bound, one can use the following elementary vector extension. For any linear map $T_0$ from bounded functions on a finite set to a real Hilbert space with norm $u$ from the supremum norm, and real functions $a_s$ with $\sum_s a_s^2\le1$ pointwise,
$$
                    \sum_s\|T_0a_s\|^2\le(\pi/2)u^2.              \tag{12}
$$
Indeed complete the vector of function values at each point to a unit vector by a private orthogonal coordinate. Round the unit vectors by signs against one standard Gaussian vector. Two rounded signs have expected product $2\arcsin(t)/\pi$ at original inner product $t$, by the uniform angle in their plane, with the endpoint cases by continuity. The matrix of these correlations dominates $2/\pi$ times the original Gram matrix in positive semidefinite order. This follows by the nonnegative Taylor coefficients of $\arcsin(t)-t$, the Gram representation of entrywise powers by tensor products, and the added nonnegative diagonal. Pair with the Gram matrix of the images of point indicators. The rounded function has norm at most one, proving (12).

Apply (12) directly to the whole list $p_jp_k$, with $T_0 a=\mathbb E_b A_0 a$. This gives $\sum_{jk}\|h_{jk}\|^2\ll\mu_A^2$. The other factor from Cauchy is $(\mathbb E_x(\sum_j\phi_j^2)^2)^{1/2}\le\sqrt{2m/\lambda}$. This proves (11). The vector extension also improves the first bound in (11), though that improvement is not needed.

As in §4 put $R'=R-2Ap,S'=S-2Cq$ and $a=\|p\|^2,b_0=\|q\|^2,c_0=\langle p,Lq\rangle$. Here $p,q$ need not be bounded pointwise by one, but their norms are at most one. From (11),
$$
 \begin{split}
  \|R'\|^2&=1/2-2a+O(\chi+z),\qquad
  \|S'\|^2=1/2-2b_0+O(\chi+z),\\
  \langle R',LS'\rangle&=1/4-c_0+O(\chi+z).
 \end{split}
$$
For the last identity expand $R'=(R-p)-A_0 p$ and its counterpart. Every error term uses one of the first bounds in (11). The squared projections of $R',S'$ on the leading spaces sum to $O_{t_0}(d\lambda+z^2)$ by the discarded trace and (11), since $L^*$ or $L$ on the respective leading spaces has all singular values above $t_0$. Therefore
$$
  \langle R',LS'\rangle\le
     t_0(\|R'\|^2+\|S'\|^2)/2+O_{t_0}(d\lambda+z^2).
$$
We can assume $z\le1$. Using $2c_0\le a+b_0$ as in §4 gives
$$
  \|R'\|^2+\|S'\|^2+\mathbb E_{P,x}|p(b,x)-q(v,x)|^2
                         \ll_{t_0}\chi+z+d\lambda .                \tag{13}
$$

Under $\mathcal W$, the predictions $2p,2q$ must differ by two up to the two errors $R',S'$. These errors cost $O_M(\sqrt{\chi+z+d\lambda})$ in mean absolute value, with dependence on $t_0$ understood. By Cauchy in the basis, then in the pin law, the mean absolute value of $p-q$ at the pin is at most
$$
  \left(\mathbb E_{P,x}|p-q|^2+4\omega\right)^{1/2}\sqrt{Mm}.
$$
The coefficient vectors on the two sides each have norm at most one, explaining $4\omega$. Thus $1\ll_{\kappa,M,t_0}d(\chi+\omega+z+d\lambda)$. Choose $\lambda=c/d^2$ for a sufficiently small fixed $c>0$ to absorb $d^2\lambda$. If $z>1$ the result holds directly with this choice. This proves (10).

**Back to the tip law.** Use the exact uniform-marginal repair $P$ of §4, with $\omega$ its variation distance from $P_i$. Restrict the true pin to $B\times E$, obtaining bounded $M$ and mass $1-o(1)$. Equation (7) gives $\chi=o(1)$ for $P$. To check $\mu_A=o(1)$ for the repaired law, first allow arbitrary functions bounded by one in (6) by integrating thresholds of positive and negative parts. The resulting signed measure on $(v,x)$ before repair has total variation norm $o(1)$ uniformly, and changing the joint law costs $O(\omega)$. Its conditional expectation after repair is bounded by one, so its mean square is $o(1)$. The same holds for $\mu_C$. Thus (10) supplies another proof of §1, and gives a quantitative bound in terms of **measured** errors on an individual repaired matrix. For the unmodified submatrix subtract at most one from the guaranteed singular count. No assertion here bounds these local errors solely by a power of $N/n^3$.

## 8. Sharp spectral threshold in the abstract model

[EXAMPLE, not a Latin realization] The cutoff in §7 cannot include $t_0=1/2$. Let both sides be length-$k$ words over $0,+1,-1$ with product marginals $(1/2,1/4,1/4)$. On a single coordinate independently decide availability on each side by a fair bit. Give both sides the same fair sign when available, recording zero otherwise. Form a joint law $P$ by drawing a uniform special coordinate $j$ and using independent copies of this coupling except that the second sign is reversed at $j$. For an independent uniform coordinate $x$ use $R=b_x,S=v_x$. The pin submeasure uses $x=j$ restricted to $b_j=1,v_j=-1$. Its mass is $1/8$, its side-query laws are dominated by the marginal products, and $\omega=0$. We have $\chi=1/(2k)$.

On one coordinate the orthonormal basis is $1$, the normalized sign $\sqrt2 b$, and the mask $2b^2-1$. The ordinary coupling has eigenvalues $1,1/2,0$ in this basis, and the reversed one has $1,-1/2,0$. Thus the full operator kills every tensor containing a mask. On tensors with $s$ sign factors and all other factors constant, it has eigenvalue
$$
                     (1-2s/k)\,2^{-s}.
$$
For $k\ge5$ the largest nonconstant singular value is $1/2-1/k$, and this level has multiplicity $k$. For example, all degrees $s\ge2$ give at most $1/4$. For the mask test expand any bounded $a$ in this same orthonormal basis. After multiplying by the mask at $x$, two kinds of terms can survive the conditional averaging. The first has exactly one mask, at $x$. The second has no masks and a sign at $x$, since multiplying the sign by the mask preserves the sign. On averaging over $x$ a degree-$s$ sign term of this second kind incurs a squared multiplier at most $s4^{-s}/k$. The first kind has multiplier at most $1/k$. For each $x$ the two kinds have orthogonal images since only the second has a sign at $x$. Hence $\mu_A,\mu_C\le1/\sqrt{k}$ by Parseval, with equality by taking a single mask. In particular all the errors in (10) vanish, with only the constant direction at or above $1/2$. The example imposes neither physical tip realizability nor simultaneous Latin constraints in the other two orientations.

## 9. Checks and comparison

[DATA] [The physical checker](check_tip_turns.py) used 544 tables in three rotations plus twelve embedded-pattern tests, 1,644 cases in all. It checked the two reflection formulas, 12,820 pins, 56,683 records with 18,280 returns and 27,048 missing hits, 58 final pivot collisions, 100 fully retained injective occurrences and 20,242 rational centering identities before dropping error terms. The eight-slot template has 256 subsets, with only the first five slots giving the binary target, and adjoining the target increases rational rank from eight to nine. [The abstract checker](check_masked_pin.py) checked 7,380 tensor evaluations on the explicit first four couplings, 29,523 mask eigenvalue tests up to nine coordinates and the cutoff through 256 coordinates. These computations do not certify the limit or projection arguments.

[LITERATURE] The vector bound (12) is the standard positive semidefinite Grothendieck rounding bound in operator notation. Compare [Frostig and Wang, equations (13)–(17)](https://arxiv.org/pdf/1408.2270#page=6) for the sign identity and a stronger dimension-dependent comparison. The proof here uses only the elementary dimension-independent version. This reference does not establish (10) or the transfer to tip counts.
