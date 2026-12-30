# Rank and the frequency of a matching slope

[PROOF, provisional] Let $V=\mathbb F_q^d$ have order $n$, $q\to\infty$, and take $m\gg n$ distinct affine maps $X\mapsto a_s X+b_s$ with $a_s\ne0$. Let $p_a$ be their slope probabilities and $k_a=1/p_a$ on the support. Assume $\max_a p_a=o(1)$. Write $e(B)$ for the exponential of a biadditive form $B:V\times V\to\mathbb R/\mathbb Z$. The rank parameter $R(B)$ is the cardinality of the image of $Y\mapsto B(\cdot,Y)$ in the additive dual. The first-argument version has the same size, by ordinary matrix rank over the prime field. In particular $R(B+C)\le R(B)R(C)$. Cut norm against products of bounded functions of the two vertices is at most $R(B)^{-1/2}$ by orthogonality.

## 1. High rank on the unmarked maps

For any sequence of forms $B$ of rank parameter $R\to\infty$ and any $|U|,|V_0|\le1$,
$$
 \frac1m\sum_{s:k_{a_s}\le R^{1/4}}
     \left|\mathbb E_x U(x)V_0(a_s x+b_s)e(B(x,a_s x+b_s))\right|
                                  =o(1).                          \tag{1}
$$
In particular this is uniform in arbitrary further slope restrictions, in the original denominator.

To prove this fix $a$. On $L^2(V)$ with uniform measure let
$$
     \Gamma_a(b)V_0(y)=e(B(y/a,b))V_0(y+b),\qquad
     P_a=\mathbb E_b |\Gamma_a(b)V_0\rangle\langle\Gamma_a(b)V_0|,
$$
where $b$ ranges over all $V$. The $\Gamma_a$ are unitary and multiply up to scalar phases, so $P_a$ commutes with them and has trace at most one. For $a\ne c$,
$$
                        \operatorname{tr}(P_a P_c)\le 1/R .       \tag{2}
$$
Indeed at $(y,y-v)$ the kernel with probability normalization is $e(-B(v/a,y))$ times a function of $v$ bounded by one, by changing variables from $b$ to $y+b$. Pairing the kernels and summing over $y$ leaves only the fraction $1/R$ of $v$ with $B((1/a-1/c)v,\cdot)=0$.

If (1) fails, there are fixed $\delta,\rho>0$ such that a set of slopes of total probability bounded below each has at least $\rho n R^{-1/4}$ different intercepts with absolute test at least $\delta$. This follows by averaging inside slopes, using distinctness of the maps. At slope $a$ the test is a matrix coefficient of $\Gamma_a(b)V_0$ against a single vector of norm at most one, by taking $y=ax$ and putting $U(y/a)e(B(y/a,y))$ on the test side. Let $E_a$ be the spectral projection of $P_a$ on eigenvalues above $\tau=\rho\delta^2 R^{-1/4}/8$. The mean squared coefficient of the complementary part over all $b$ is at most $\tau$ by commutation. Thus $\|E_a V_0\|_2\ge\delta/2$, since otherwise every good intercept would require a complementary coefficient of size at least $\delta/2$. Yet for $a\ne c$,
$$
        \|E_a E_c\|_{\rm op}^2\le\operatorname{tr}(E_a E_c)
                         \le 1/(R\tau^2)=o(1)
$$
by (2) and positivity. For any fixed $l$ such projections the sum of their squared norms on $V_0$ is at most $1+o_l(1)$ by the block Gram matrix of their inclusions. Choose $l>4/\delta^2$, possible by $\max p_a=o(1)$. This proves (1).

## 2. Bounded-rank crossing relations require high individual ranks

Suppose now that each map is used by a distinct letter on $\Omega(n)$ actual cells and the table has $o(n^3)$ boxes on exactly seven vertices. For any two forms $B,C$ with $R=R(B)\to\infty$, fixed $D\ge1$ and fixed $\epsilon>0$, the following slopes have total probability $o(1)$:
$$
     k_a\ge R^\epsilon,\qquad
     R\big(B(x,aX)+C(X,ax)\big)\le D,                             \tag{3}
$$
where the last rank concerns the pair $(x,X)$. To prove it suppose the mass stays positive. There are $\gg R^\epsilon$ different such slopes. View the additive dual of $V$ as a $K=\mathbb F_q$ vector space by precomposing with scalars. Let $U$ be the image of $X\mapsto B(\cdot,X)$ and $W$ the image of $X\mapsto C(X,\cdot)$. Condition (3) implies
$$
               |U+aW|\le D|U|,\qquad |U+aW|\le D|W|
$$
by inserting the image of the sum of the two maps. Fix one such $a_0$. Thus $|U+hU|\ll_D R$ for each ratio $h=a/a_0$, by the sumset triangle inequality.

We spell out the growth argument since $R$ can be much smaller than $q$. Every scalar made from the ratios in bounded depth has $|U+hU|\ll R$ by [field growth §2](field-growth.md), with constants depending on the depth. At any fixed depth there are only $O(R)$ such scalars. Each gives $\gg R^3$ collisions in $U+hU$, of which only $R^2$ have equal second inputs. All other tuples determine at most one scalar. Start from the ratios and zero and one and iterate the squaring construction of field growth §1. It must reach a subfield $F$ containing the ratios in bounded depth depending on $\epsilon$, since otherwise the number produced would exceed $O(R)$. Hence $|F|\ll R$ and $|F|\to\infty$. The slopes of (3) are in $a_0F^\times$ and their largest probability after restriction is $O(R^{-\epsilon})$. This contradicts [polynomial slopes §1](polynomial-slopes.md) over $F$ after rescaling. The same argument applies to the second form by transposition.

## 3. The nested low-rank groups

Consider a countable group of phase coordinates $\Gamma$ with every fixed nonzero element represented by forms $B_\gamma$ of rank parameter $R_\gamma\to\infty$. Use compatible representatives for fixed finite sums, allowing equalities to hold eventually. Pass to limits for all ratios
$$
          \frac{\log R_\gamma}{\log R_\eta},\qquad
          \frac{\log R_\gamma}{\log k_{a_s}}\quad(\gamma,\eta\ne0).      \tag{4}
$$
The first ratios converge deterministically in the extended half-line. The second converge in joint distribution for a uniform letter, together with all the integer ranks in (3) for fixed pairs of coordinates, compactified by infinity. Let $\omega$ be this limiting type. Put
$$
 \begin{split}
 L_\omega&=\{0\}\cup\{\gamma\ne0:\text{the second ratio in (4) is finite}\},\\
 \Lambda_\omega&=\{(\gamma,\eta):
   R(B_\gamma(x,a_s X)+B_\eta(X,a_s x))\text{ has finite limiting value}\}.
 \end{split}
$$
Almost surely these are groups by submultiplicativity of rank parameters. The first is a downward cut for the deterministic preorder of bounded first ratio in (4). It is an increasing union of principal lower sets (including the zero group), a countable chain of subgroups. The second is symmetric under interchange, with no nonzero one-sided member since a nonzero individual rank diverges. It is the graph of an involution up to sign on its projection $H_\omega$. By (3), $H_\omega\cap L_\omega=0$ almost surely. These implications can be read on bounded ranges for each finite relation and then by countable unions.

Sample an unmarked edge by choosing a uniform letter $s$ and a uniform row $x$, putting $y=a_s x+b_s$. Record any countable lists of vertex bits at $x,y$ and the phase values $t_\gamma=B_\gamma(x,y)$. In any joint limit the phase law conditional on the vertex bits, $\omega$ and $t_{L_\omega}$ is Haar on the corresponding fibre. Indeed for any nonzero $\gamma$ with limiting second ratio infinite, (1) kills its character against products of vertex cylinder tests and any continuous function of the type supported on the second ratio $>4$. By continuous cutoffs and uniqueness of measures, the conditional coefficient given bits and type is zero almost surely where this ratio is infinite. This holds simultaneously for the countable list. Thus the Fourier support conditional on bits and type is in $L_\omega$, giving exactly the stated invariance. The type must be a letter variable for this argument. No conditional uniformity of the marked row within a fixed letter is asserted.
