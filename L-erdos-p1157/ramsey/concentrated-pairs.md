# Length three with growing numbers of correlated columns

[PROOF, joint inputs, provisional] This extends [three reversals §§2–5](../three-reversals.md) by allowing concentration in the two applications of the parity test. Use the same one-colour half hypotheses. All averages and operator norms use normalized measures. Set
$$
 \Delta_Y=n^{-3}\#\{(y,c,d):H(y,c)H(y,d)=1,\quad
                       g(T_y c,d)=g(T_y d,c)\},
$$
where $T_y c$ is the row at $y,c$. Include the diagonal. For any sign matrix $J$ write
$$
      D(J)=\mathbb E_{s,t}\langle J_s,J_t\rangle^2
                =\sum_i \sigma_i(J)^4
$$
for columns $J_s$ and normalized singular values $\sigma_i$. In particular $D(J)=D(J^\top)$. The half hypotheses imply $\Delta_Y,D(f),D(g),D(h)=o(1)$ but do not by themselves guarantee any particular rate.

## 1. Statement

Let $L=L_n\ge1$ satisfy
$$
                       L(\Delta_Y+D(g))=o(1).                     \tag{1}
$$
Under $K_3^Y=o(1)$ the multiplicity of the outer triple of a uniform triangle satisfies
$$
                          m(a,b,c)/L\to\infty
                    \quad\text{in probability}.                   \tag{2}
$$
In particular for any $\lambda_n\to0$, $\Pr_\tau(m(\Delta_Y+D(g))\le\lambda_n)=o(1)$. For this take $L=\max(1,\lambda_n/(\Delta_Y+D(g)))$.

Assume additionally that
$$
                              L D(h)=o(1),                         \tag{3}
$$
and for every fixed $\eta,\delta>0$ one may discard at most $\delta n$ columns of $f$ so that every retained column has at most $O_{\eta,\delta}(L)$ retained partners with normalized inner product at least $\eta$. Then
$$
                              \liminf_n K_3^Y>0.                   \tag{4}
$$
By duality we may interchange $f,h^\top$ in this criterion. A directly checkable sufficient condition for (4) is
$$
                   nD(f)(\Delta_Y+D(g)+D(h))=o(1),               \tag{5}
$$
since the number of ordered pairs above $\eta$ is at most $n^2D(f)/\eta^2$ and $nD(f)\ge1$. Delete the columns with more than $nD(f)/(\delta\eta^2)$ such partners and take $L=nD(f)$. For example, if all three fourth sums and the bad-angle fraction are $O(n^{-1/2-\epsilon})$ for some $\epsilon>0$, (4) follows. This is a sufficient condition and allows unbounded numbers of highly correlated partners.

## 2. A parity test with concentrated pair marginals

In [row relations §1](row-relations.md) take a list of four symbols $(c_1,\ldots,c_4)$, with the column product $+1$ up to vanishing mean error on a fixed set of rows $A$ of size $\Omega(n)$. Require single-position atoms at most $C/n$ and two-position atoms at most $CL/n^2$ for distinct formal positions. Then if $L\Delta_Y=o(1)$ the probability that a fresh uniform $y$ activates all four into $A$ is $o(1)$.

Indeed for list law $\pi$, glue two independent lists at their first position with weight $n$ on equal roots and zero otherwise. Each marginal is at most $C\pi$. For positions $i,j$ different from the root, one on each list, prescribed values $u,v$ have glued mass
$$
      n\sum_c \pi_{1i}(c,u)\pi_{1j}(c,v)
        \le n(CL/n^2)\sum_c\pi_{1j}(c,v)\le C^2L/n^2 .
$$
Only **one** factor of $L$ is needed. A pair involving the root obeys the same bound by the marginal estimate. At the independent $y$ all fifteen non-designated cross comparisons are skew on joint activity except for $O_C(L\Delta_Y)=o(1)$ mass. This includes accidental equalities. For either list evaluated at the matched row of any position of the other, the product is $+1$ except on negligible mass since $y\mapsto T_y c$ is injective wherever defined for fixed $c$, conditional on both lists. Thus the product of all sixteen comparisons is both positive and negative outside negligible joint active mass, using a square on the glued pair. The glued active mass dominates the square of the original active mass by Cauchy–Schwarz at each $y$ in the root variable and then in $y$. This proves the test.

## 3. Multiplicity lower tail

Suppose on a subsequence $\Pr_\tau(m\le C_0 L)$ stays positive for some fixed $C_0$. On this event
$$
             Q(a,b,c)=\frac2n\sum_{(p,b,z)\in E}g(p,c)g(a,z)
                  =o_{L^1}(1)                                    \tag{6}
$$
without renormalizing. Here is why the fourth sum suffices. Choose $\epsilon_n\downarrow0$ slowly enough that $L D(g)/\epsilon_n^2\to0$. Split $g=R+P$ at normalized singular value $\epsilon_n/\sqrt L$, keeping the small part in $R$. In normalized Frobenius norm
$$
      \|P\|_2^2\le L D(g)/\epsilon_n^2=o(1).
$$
Replace only $g(p,c)$ by $R(p,c)$ in (6). The mean absolute error is $o(1)$ because each $c$ has marginal $O(1/n)$ in the triangle law, and the sum over $p$ is bounded by the unrestricted sum of the absolute errors with weight $2/n$. For the resulting test $Q_R$ the fixed-$a,b$ operator estimate gives
$$
                   \mathbb E_c Q_R^2\le4\epsilon_n^2/L .
$$
Sum over $a,b,c$, using the multiplicity cap and the $(1/8+o(1))n^3$ triangles, to get mean square $O_{C_0}(\epsilon_n^2)$ on the restricted event. This proves (6).

As in [three reversals §3](../three-reversals.md), on this event $g(p,c)=f(p,s)g(a,z)$ on all but $o(n)$ actual $(p,b,z)$ in the mean, for the internal index $s$. Indeed $F(p,s)=1$ accounts for half the matching by the common-neighbour estimate in mean, and gives $g(p,c)=g(a,z)$ by [reverse words (6)](../reverse-words.md). The near-zero average (6) forces the other half. By trimming, for some $b$ with $A=\{p:F(p,b)=1\}$ of size $(1/2+o(1))n$, retain $\gg n^2$ records $(a,s,c)$ with that identity at a uniform vanishing tolerance. The indices $a,s$ determine $c$, and $s,c$ determine $a$, by decoding the triangle at fixed $b$. Now $a,c$ determine at most $C_0L$ possible $s$.

Use the $c$-labels of a uniform ordered rectangle in the dense graph on $a,s$, allowing repetitions. There are $\Omega(n^4)$ such rectangles by two Cauchy–Schwarz inequalities. A fixed $c$ occurs on at most $n$ edges and hence at one position in at most $n^3$ rectangles. Two labels in the same row occur in at most $n\cdot(C_0L)\cdot n\cdot(C_0 L)$ rectangles by a crude bound, but fixing the **first edge** cuts this to $n\cdot(C_0L)\cdot n$. In the same column the bound is $n^2$ by uniqueness given $s,c$, and at opposite positions it is $n^2$ by fixing both edges. Thus §2 applies. The product test holds on $A$ because each $f_s(p)$ and $g(a,z)$ occurs twice. For uniform $y$ a positive mean density of edges has active label into $A$ by cut discrepancy for $G$ at fixed $A$ and the label multiplicity bound. Convexity of the fourth power gives $\Omega(n^4)$ rectangles in mean in the active subgraph. This contradicts §2 and proves (2).

## 4. Agreement and a second pair test

Suppose along a subsequence $K_3^Y=o(1)$ and impose (3) and the stated partner condition. For a sampled outer triple let $S$ be its $m$ internal indices $s$, all distinct. If a fraction $q$ of them was discarded at $\eta,\delta$, then
$$
      \left\|\frac1m\sum_{s\in S} f_s\right\|_2^2
             \le 2q+\eta+\min(1,O_{\eta,\delta}(L)/m).
$$
Here $\mathbb E q=O(\delta)$ since a uniform internal $s$ has atoms $O(1/n)$. By (2), first taking the limit at fixed $\eta,\delta$ then decreasing both, the mean square vanishes. For a fresh $p$ with $F(p,b)=1$, the test $g(p,c)=g(a,L(p,b))$ holds with vanishing unconditioned error because it holds when $F(p,s)=1$ outside negligible mass, the latter condition has frequency $1/2+o_{L^1}(1)$ over $S$, and the equality is independent of the internal choice.

At a uniform hole $a,b$ with at least $n/8$ triangles independently resample $c,c'$ by two uniform triangles there. As in [five reversals §4](../five-reversals.md) the two samples have the triangle law up to vanishing total variation. Both $(b,c)$ and $(b,c')$ have atoms $O(n^{-2})$ directly by counting at most $n$ triangles with given outer pair. By that note's dispersion result there is a fixed $\rho>0$ with positive mass on $|D|\ge\rho n$, where $D=\{p:g(p,c)\ne g(p,c')\}$. By the active agreement just proved, trim to $|\{p\in D:F(p,b)=1\}|=o(n)$ uniformly there. Delete the exceptional $b$ at $\eta=\rho/8$ and $\delta$ sufficiently small, still retaining positive mass.

For each fixed $c,c'$ the number of possible retained $b$ is $O_\rho(L)$, with dependence on the chosen $\delta$ understood. Indeed the mean of any $l$ such columns of $f$ has squared norm at least $\rho/4$ by Cauchy–Schwarz on $D$ where each column has mean at most $-1/2$. Its squared norm is at most $\rho/8+O_{\rho,\delta}(L)/l$. Thus in the retained normalized law $\nu$ of $(b,c,c')$ the pair $c,c'$ has atoms $O(L/n^2)$. This gives
$$
     \mathbb E_\nu\langle g_c,g_{c'}\rangle^2=O(LD(g))=o(1),
     \qquad
     \mathbb E_\nu\langle h^c,h^{c'}\rangle^2=O(LD(h))=o(1),
$$
where $h^c=h(\cdot,c)$. Hence $|D|/n\to1/2$ in mean absolute error. As the $F$-active set at $b$ has density $1/2+o_{L^1}(1)$ and avoids $D$ up to vanishing errors, $g_cg_{c'}$ approaches $f_b$ in mean normalized Hamming distance.

Pair two independent records of $\nu$ at equal $b$ with weight $n$ and normalize. The total mass before normalization is between one and a fixed constant. Each within-record pair has atoms $O(L/n^2)$ and pairs across records have atoms $O(1/n^2)$ by the two diffuse marginals with $b$. Each singleton has atoms $O(1/n)$. The product of all four $g$ columns is near one. With $A=X$, a fresh $y$ activates both entries of one record with mean probability $1/4+o(1)$ by the $h$ estimate and degree concentration at each singleton. Consequently the paired law has positive joint active probability by Cauchy–Schwarz in $b,y$. This contradicts §2 again, proving (4).

The proof only needs $L\Delta_Y=o(1)$ in the parity test. A large number of failures on a sparse set of pairs could defeat this particular argument. Neither (1) nor (3) is taken for granted when $L$ diverges.

## 5. Choosing the side at each output index

This extension uses the dispersion equivalence [three reversals §7.2](../three-reversals.md). Allow separate scales $L_F,L_H\ge1$ with
$$
     L_F(\Delta_Y+D(g)+D(h))=o(1),\qquad
     L_H(\Delta_Y+D(g)+D(f))=o(1).                                \tag{7}
$$
For each fixed $\eta,\delta>0$ discard at most $\delta n$ indices, and partition the rest into $J_F,J_H$ so that within $J_F$ the $f$-column bound of §1 holds with $O_{\eta,\delta}(L_F)$ partners, and within $J_H$ the $h$-row version holds with $O_{\eta,\delta}(L_H)$. The choice may depend on the parameters. Then (4) still holds.

Suppose otherwise. With $L=\max(L_F,L_H)$, (1) holds and (2) follows. The active agreement in §4 is still valid. Indeed otherwise on positive mass of outer triples a set $U$ of at least $\rho n$ rows $p$ active at $b$ violates $g(p,c)=g(a,L(p,b))$. Let $V$ be the set of their matched symbols at $b$. By both parts of [reverse words (6)](../reverse-words.md), a uniform internal $s$ then has $o(n)$ activations on $U$ in $F$ and $V$ in $H$ up to negligible mass. Fix $\eta=\rho/8$ and choose $\delta$ sufficiently small. The Cauchy–Schwarz argument on $D$ in §4 with $U$ or $V$ bounds the number of such retained indices by $O_{\eta,\delta}(L_F+L_H)$ for each outer triple. This is a vanishing fraction in probability by (2), and the discarded indices have marginal mass $O(\delta)$, a contradiction.

By [three reversals (11) and §7.2](../three-reversals.md), on a linear set of $b$ both dispersions are bounded below by the same $\kappa>0$ along a subsequence. Use a new partition at $\eta=\kappa/16$ and $\delta$ smaller than half the density of this set. On a further subsequence some one side contains linearly many such $b$. If this is $J_F$, restrict the sampling in the second paragraph of §4 to those $b$ and take $\rho=\kappa/2$. Only the partner bound within $J_F$ and the estimates with $L_F$ in (7) are needed for that argument, giving the contradiction. On $J_H$ use the dual argument. The first active-agreement step did not require a fixed partition shared by these two applications.

