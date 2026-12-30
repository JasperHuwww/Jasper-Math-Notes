# Three simultaneous sign tests on the same set of representations

[PROOF, conditional, provisional] This continues [centre split §§8–10](../centre-split.md) and [fresh flip §2 and (12)](../fresh-flip.md) of the other local thread. The two ingredients imported from the former are the comparison (3) and the marked intermediate-correlation result (13) with the second moment (3a). The extra conclusions below are a simultaneous pattern assertion even at sublinear multiplicity and a test at the middle label with its actual column biases removed. None of these necessary conditions yet rules out the hypothesis.

## 1. Conditional setting

Let $E\subset X\times Y\times Z$ be a partial Latin square with equal part sizes $n$, density $1/2+o(1)$ relative to $n^2$, and $N=O(n^2)$ sets of four triples spanning at most seven points. Use the zero-one shadows $F,G,H$ of $XY,XZ,YZ$, and the signs $f,g,h$ obtained by doubling and subtracting one. At $b\in Y$ let $P_b:A_b\to Z$ be its actual matching on its row domain. Use the occupied-centre statistic $K_+$ of centre split §1. Assume $K_+=o(1)$ and write $D_4=\sum_i\sigma_i(g/n)^4=o(1)$, the latter by the half-regime cut bound.

For any fixed $\delta>0$ take $D\subseteq E$ of size at least $\delta n^2$. A representation of the outer triple $\omega=(a,b,c)$ consists of
$$
          (a,s,t),(r,b,t)\in D,\quad(r,s,c)\in E,
                 \qquad F(a,b)=G(a,c)=H(b,c)=0.
$$
Write $S=S_\omega$ for its set of representing labels $s$, $m=|S|$, $t_s=P_s a$, $r_s=P_b^{-1}t_s$. All three lists $s,t_s,r_s$ are injective. For $p\in A_b$ write $z_p=P_b p$. Put
$$
 Q=\frac2n\sum_{p\in A_b}g(p,c)g(a,z_p),\qquad
 B=\{p\in A_b:g(p,c)\ne g(a,z_p)\}.
$$

There are constants $\alpha,\epsilon>0$ such that a set of outer triples of total weight $\sum m\ge\alpha n^3$ satisfies
$$
 m\ge\alpha/D_4,\qquad \epsilon\le Q\le1-\epsilon,\qquad
 |B_\pm|\ge\alpha n,\quad
 B_\pm=\{p\in B:g(p,c)=\pm1\}.                                  \tag{1}
$$
Indeed use centre split (13) with the two marks, discarding $m<u/D_4$ at cost at most $4u n^3/\epsilon^2$ by (3a). The ordinary degree at $b$ is $n/2+o(n)$ in representation mean. The two positive counts of $G(p,c)$ and $G(a,z_p)$ over $p\in A_b$ are each $n/4+o(n)$ in that mean. For the first use the cut estimate on $G$ at $A_b$ as $c$ varies, and for the second use its transposed estimate at $P_b A_b$ as $a$ varies. Each pair $(b,c)$ or $(a,b)$ occurs in at most $n$ representations: for the former fix $s$ and recover $r,t,a$, for the latter fix $s$ and recover $t,r,c$. The difference of the counts equals $|B_+|-|B_-|$, whereas $|B|=|A_b|/2-nQ/4$. Decrease $\alpha$ to obtain (1).

## 2. Two robust colours

On $B\times S$ use
$$
 I=F(p,s),\quad L=H(s,z_p),\quad X_0=g(p,t_s),\quad X_1=g(r_s,z_p).
$$
Except for $o(nm)$ cells on each retained triple after discarding $o(n^3)$ representation weight,
$$
 X_1=-X_0,\qquad
 I=1\ \Longrightarrow\ X_0=-1,\qquad
 L=1\ \Longrightarrow\ X_0=+1.                                  \tag{2}
$$
These are exactly the angle flip at $b$ and the two comparisons (3) of centre split, since $W=-1$ on $B$. We only restrict nonnegative error counts to marked representations, with the second comparison applied before restriction. Markov's inequality uses the measure weighted by $m$. In particular $I L=0$ apart from the stated errors.

The simultaneous patterns of $(f(p,s),h(s,z_p),g(p,t_s),g(r_s,z_p))$ of interest are
$$
                (+,-,-,+)\quad\text{and}\quad(-,+,+,-).         \tag{3}
$$
Fix $\lambda>0$. After discarding an arbitrarily small fixed amount of the weight in (1), there is $\kappa_\lambda>0$ such that in every rectangle $U\times V\subset B\times S$ with $|U|\ge\lambda n,\ |V|\ge\lambda m$, each of (3) has density at least $\kappa_\lambda$.

For a proof by contradiction, assume that on a subsequence some such rectangles with first-pattern density tending to zero can be selected on outer triples of weight at least $\xi n^3$, $\xi>0$. By (2) their $I$-density tends to zero as well. Choose $\omega$ with probability proportional to $m$ on this family, then $s$ uniformly in its chosen $V$. The largest conditional atom is at most $D_4/(\lambda\alpha)=o(1)$. The marginal atom of any $s$ is at most $1/(\xi\lambda n)$ because there are at most $n^2$ representations using $s$ (choose the two edges touching $s$). Apply the common missing set lemma of fresh flip §2 to $U$ with this law. Since $1+N/n^2$ is bounded, the expected fraction $|U|/n$ tends to zero, impossible. For the second pattern apply the same result after exchanging $X$ and $Z$, with the set $P_b U$ and the same law on $s$. This argument allows the bad rectangle to depend on all of $\omega$. It also gives the explicit choice $\kappa_\lambda=\lambda^2/100$ after a loss of $o(n^3)$ weight at fixed $\lambda$. Indeed on the contrary set of positive weight the left side of fresh flip (12) is at least $(\lambda-\lambda^2/100-o(1))^2$ and the right side is at most $8\lambda^2/100+o(1)$.

When $m\ge c_0 n$ for fixed $c_0>0$, the cut estimates and injectivity instead give densities $1/2+o(1)$ for both patterns uniformly on these rectangles. On smaller $m$ we only assert positive densities. The third possibility $I=L=0$ has not been excluded there.

## 3. Arbitrary fixed simultaneous patterns

Let $W$ be any fixed $i\times j$ binary matrix. For $\Omega(n^3)$ retained representations there are $\Omega(n^i m^j)$ ordered choices of distinct rows $p_1,\ldots,p_i$ of $B$ and distinct labels $s_1,\ldots,s_j$ of $S$ that give exactly the first pattern of (3) for a one and the second for a zero. The rows may be prescribed to lie individually in $B_+$ or $B_-$. The sign prescription does not mark the test edge $(p,b,z_p)$.

For details take $d_0=1$, and $d_{\ell+1}=d_\ell\kappa_{\lambda_\ell}/2$ with $\lambda_\ell=\min(d_\ell,\alpha/(4j))$ for $0\le\ell<i$. Use §2 for this finite list of thresholds. Maintain one candidate column set of size at least $d_\ell m$ for each of the $j$ positions. For the next row and each given position, fewer than $\lambda_\ell n$ rows of the prescribed class can have fewer than $\kappa_{\lambda_\ell}/2$ times the current candidate set in the required pattern. Otherwise those rows and that set violate §2. There are at least $\alpha n/2$ choices for a new row avoiding all the bad sets and the earlier choices. Intersect the column sets with its required neighbours. Finally there are at least $(d_i m/2)^j$ ordered distinct column choices for large $n$, since $m\to\infty$. This proves the claimed count.

In particular the signs at the **same cell** satisfy $f=-h=-g(p,t_s)=g(r_s,z_p)$ on any desired fixed pattern. This gives no independence of signs chosen from different matchings.

## 4. A column-centred test at $b$

For $p\in A_b$ and $s\in Y$ define
$$
 C_b(p,s)=F(p,s)H(s,P_b p),\qquad
 \rho_b(s)=|A_b|^{-1}\sum_{p\in A_b}C_b(p,s),\qquad
 L_b(p,s)=C_b(p,s)-\rho_b(s).
$$
Use zero means at empty domains. Define $\ell_b=\|L_b/n\|_{\rm op}$ with ordinary matrix norms. A necessary condition for $K_+=o(1)$ is
$$
              n D_4\,\ell_b^2\ \text{stays away from zero in probability over }b.    \tag{4}
$$
This means that the upper limiting fraction below $\eta$ tends to zero as $\eta\downarrow0$. This test removes the actual column biases, which need not approach $1/4$. The analogue also holds with the other input part.

In fact for each marked set of §1, a positive fraction of its representations satisfy
$$
                    \alpha/D_4\le m\le C n\ell_b^2              \tag{5}
$$
with constants depending on the marked density lower bound and the underlying sequence. The number of representations at $b,s$ is at most $|A_b|\rho_b(s)$ since the central row $r$ must have $C_b(r,s)=1$ and determines all three edges. Therefore those with $\rho_b(s)<\theta$ have weight at most $\theta n^3$. Choose $\theta<\alpha/4$. After losing at most $2\theta n^3$ weight, at least half the columns of each retained $S$ have $\rho_b(s)\ge\theta$. By (2), $\sum_{B\times S}C_b=o(nm)$. Consequently
$$
      \theta |B|m/3 \le \left|\sum_{B\times S}L_b\right|
                     \le n\ell_b\sqrt{|B|m}.
$$
This proves (5) with $C=9/(\theta^2\alpha)$. For (4), a positive-density contrary set of $b$ with $nD_4\ell_b^2\to0$ would support a positive-density mark set by taking all actual edges with those labels. The second marked edge has its label in that set, contradicting (5). In particular $nD_4\ell_b^2\to0$ on even a fixed positive fraction of labels suffices for $\liminf K_+>0$ under the other assumptions.

This conclusion also holds after subtracting the row means of $L_b$. Indeed for fixed $p,z$ the row average of $F(p,s)H(s,z)$ is $1/4+o(1)$ except on $o(n^2)$ pairs, by the cut discrepancy and degrees. The actual edges project injectively to $(p,z)$, so after discarding $o(n)$ labels the mean absolute deviation of the row averages from $1/4$ is $o(1)$ at each remaining $b$. The row-mean correction on $B\times S$ is then $o(nm)$ uniformly. The rectangular proof still applies verbatim, without a rate on this row-mean error relative to $\ell_b$.

## 5. More edges forced by the first pattern

A useful extra constraint is obtained by changing the outer triple. For $p\in B_-$ and the first pattern of (3), put $u=P_s p$. Away from $o(n^4)$ exceptional test records, $H(b,u)=G(a,u)=1$ by the angle flips at $p$ and $s$, since $H(s,z_p)=G(p,t_s)=0$. Write $q=P_b^{-1}u$. Then
$$
                  G(q,c)=1,\qquad G(a,P_b q)=1.                 \tag{6}
$$
Indeed $G(r_s,u)=1$ by the angle at $s$ and $G(p,c)=0$. Thus $G(q,t_s)=0$ by the angle at $b$. In the second comparison for the **original** outer triple take the test row $q$ with $z_q=u$. The test has $L=1$ via $(p,s,u)$ and $X_1=g(r_s,u)=1$. Hence its two signs agree, proving (6). The new test record recovers $p$ from $s,u$, so its exceptional count still costs $o(n^4)$. Each angle exception in this argument likewise costs $o(n^4)$, since the two incident edges and at most one remaining free vertex determine the record. For example, at $b$ use $(q,b,u),(r_s,b,t_s)$ and $s$. Repeated edges in this argument can be discarded within the same bound. The dual statement uses $B_+$ and the second pattern, interchanging $X,Z$ and $a,c$ and replacing the parameter $p$ by $z_p$.

For a fixed outer triple the $q$ values in (6) are distinct along each row and along each column of this partial array of first-pattern cells, by the Latin property. They lie in the same fixed set $\{q\in A_b:G(q,c)=G(a,P_b q)=1\}$. This holds jointly with the pattern conclusion after including the $o(nm)$ local errors in §2. There is no reason yet why these auxiliary rows must be outside the representation rows $\{r_s\}$, or why a pair of different cells in different rows and columns should have distinct auxiliary rows.

[DATA] [check_shared_tests.py](check_shared_tests.py) tested both orientations in 240 marked partial squares. It checked 19,158 outer triples (313 with multiple representations), 95,853 cells, 11,537 opposite-pattern cells and 213 auxiliary-row recoveries, with 220 failures charged at the second comparison after the preceding tests. Arbitrary finite systems can fail the baseline tests. These computations check the exact bookkeeping including errors.
