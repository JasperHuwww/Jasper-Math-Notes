# The third spectrum on a small-score list

[JOINT PROOF, provisional hand proof] This combines [central residuals (1)](central-residuals.md), [residual diamonds §§2–3](residual-diamonds.md), [common outputs §2](common-outputs.md) and [moving glue §§1,3](moving-glue.md). The insertion in §2 below keeps the tested column of the third sign fixed. This permits an arbitrary positive-density sublist in place of a global path-error requirement.

## 1. Statements

Use the half setting, $N=o(n^3)$, $K_\sigma^Y=o(1)$ for either one sign and $R_0=1+N/n^2$. A small-score list here is any list of distinct triangles with missing outer pairs, of size $\Omega(n^3)$, with $\mathbb E_{\rm list}(Q_\omega)_+=o(1)$. Write $m$ for multiplicity in the particular list. Use $A=A_n\to\infty$ arbitrarily slowly and $B_D$ as in central residuals §1. The consequences are:

1. If there is a small-score list with $m/R_0\to\infty$ in list probability, all three full signs have approximations of rank $o(n)$ and vanishing normalized squared error. At $N=O(n^2)$ this holds given **any** small-score list.
2. At just subcubic count suppose $B_f(r),B_h(q)\to1$. If there is a small-score list with $m\le U$, or one with $m\ge T$, the respective conclusions are
$$
           B_g(A(r+q)U)\to1,\qquad
           B_g(A\min(r,q)n/T)\to1.                               \tag{1}
$$
In the second formula only the approximated sign of smaller rank is needed.
3. Suppose there is a small-score list with $m\ge T$. Then
$$
       B_f(A n/T),\ B_h(A n/T),\ B_g(A(n/T)^2)\to1.              \tag{2}
$$
If in addition there is a possibly **different** small-score list with $m\le U$, then $B_g(A n U/T)\to1$ as well. Assertions about ranks reaching $n$ are automatic. In particular high multiplicities beyond $\sqrt n$ by a diverging factor, or two ranges with $T/U\to\infty$, give full sublinear approximation of $g$.

All statements allow arbitrary prior occurrence deletion, applying the stated tests to the survivors. The hypotheses neither require nor establish that a positive fraction of small-score triangles exists. The first claim extends [common outputs (1)](common-outputs.md) from global small path error at the missing sign to a list, with either sign. The second keeps the actual rank scales rather than only testing the bounded singular tail.

## 2. Inserting a residual entry on a dense list

Let $D$ be a separated leading projection of $g$ at rank $k$ with $\sqrt k\,\lambda_{k+1}(g)=o(1)$ and put $R=g-D$. If the residual energy is at least $\beta>0$, then for all but $o(n)$ columns $v$,
$$
     |\{p:|R(p,v)|>\beta/4\}|\ge (\beta/4)^2 n .
$$
Indeed $\mathbb E_p R(p,v)g(p,v)=\mathbb E_p R(p,v)^2\ge\beta/2$ apart from this exceptional set, by orthogonal projection and [one product (4)](one-product.md). The column has norm at most one, so Cauchy gives the claim.

Write $\tau=((a,s,t),(i,b,t),(i,s,c))$, and let $\mathcal L$ be **any** list of $\Omega(n^3)$ such triangles. Choose $v=c$ throughout, or $v=t$ throughout. For either fixed $\epsilon,\epsilon'\in\{0,1\}$ we have
$$
  n^{-4}\sum_{\tau\in\mathcal L}
       \sum_{\substack{p\in A_b:\\F(p,s)=\epsilon,\ H(s,P_b p)=\epsilon'}}
                               R(p,v)^2=\Omega(1).                 \tag{3}
$$
In fact the following holds for any mask $J(p,v)$ with positive density in almost every column in the uniform lower-bound sense above.

For each $v$, let $\mathcal D_v$ contain the pairs $(b,s)$ from $\mathcal L$ with this coordinate. The key $b,s,v$ determines the entire triangle in both choices. Hence a positive fraction of the $v$ have $|\mathcal D_v|=\Omega(n^2)$ and a dense column $J(\cdot,v)$. At such a $v$ restrict the actual partial Latin table $(p,b)\mapsto P_b p$ to rows in this column. The joint mass of the masks $1_{\mathcal D_v}(b,s)$ and $1_{F(p,s)=\epsilon}$ is bounded below. Indeed if $P$ denotes the selected rows, the count is
$$
       \tfrac12\sum_b|P\cap A_b|\deg_{\mathcal D_v}(b)+o(n^3)
          = |P|\,|\mathcal D_v|/4+o(n^3).
$$
Use the cut of $F$ at each $b$ and then its row-set degree estimate over $b$. Both estimates are uniform for the choices of masks. Inserting the specified value of $H(s,P_b p)$ preserves a positive mass by moving glue. This lower bound is uniform at fixed positive input masses by the subsequence version in moving glue §3. Summing over $v$ proves the assertion, with $J=1_{\{|R|>\beta/4\}}$ yielding (3). No sampling from a rare conditional law is involved.

## 3. Either end of the multiplicity distribution

Denote $W=g(p,c)g(a,P_b p)$, $X=g(p,t)$, $f_s=f(p,s)$, $h_s=h(s,P_b p)$ on $p\in A_b$. Put $D_{bs}=\{p\in A_b:f_s=h_s\}$ and $M_{bs}=A_b\setminus D_{bs}$. On a small-score list the two baseline tests give
$$
               W=f_s\quad(D_{bs}),\qquad
               W=\sigma f_s X\quad(M_{bs})                       \tag{4}
$$
apart from $o(n^4)$ errors. All integrals below sum over the list and the matching probe with denominator $n^4$.

For either target rank scale $L=(r+q)U$ or $L=\min(r,q)n/T$ in (1), choose a separated $k$ between $\sqrt A L$ and $A L$ when $AL<n$. The projection $D$ and residual $R$ will be at this $k$. At fixed $b,s$ the distinct $c$ of the selected triangles index the list injectively, and so do the distinct $t$. Thus for $v=c$ or $v=t$ one may replace $R(p,v)g(p,v)$ by $R(p,v)^2$ in an integral restricted to a set of $p$ depending on $b,s$: the rectangle pairing of the residual with the restricted head costs at most $\sqrt k\,\lambda_{k+1}(g)$ per pair in units of $n^2$. Also any one residual has bounded integral of the square by this injectivity. This justifies Cauchy on the errors in (4).

* **List with $m\le U$.** At each $a,b$ use the array with rows $p$, columns the selected $s$, and entries $1_{A_b}(p)R(p,c)g(a,P_b p)$ where $c$ is determined by $a,b,s$. Its probability operator norm after zero padding is at most $\sqrt U\lambda_{k+1}(g)$ since each column of $R$ is repeated at most $U$ times. Its mean squared Frobenius norm in probability units is bounded by the previous paragraph. Pair with $1_{A_b}(p)(f_s+h_s)/2$. The latter has a rank-$(r+q)$ approximation of norm at most one with vanishing error by restricting and relabelling the two truncated signs. Thus the pairing is $o(1)$ by $\sqrt{(r+q)U}\lambda_{k+1}(g)=o(1)$. By (4) it equals $\int_{D_{bs}} R(p,c)g(p,c)+o(1)$. Replace by the square and use (3) on type $11$ with $v=c$.
* **List with $m\ge T$.** At $a,b$ the array $1_{A_b}(p)W$ on the selected columns $s$ has rank at most $n/T$ since each distinct $c$ uses at least $T$ of these columns. Multiply it entrywise by the smaller-rank sign among $f_s,h_s$, first replacing that sign by its leading approximation. The original array is bounded by one, so the approximation has vanishing error and norm at most one, and its rank is at most $\min(r,q)n/T$. Pair against $R(p,t)$ at $t=P_s a$, an injective reindexing at fixed $a$. The pairing is $o(1)$ by rank times operator control. In the exact product the contribution on $D_{bs}$ is the constant one times $R(p,t)$ and has negligible integral by the cut of $R$ at fixed $b,s$. On $M_{bs}$ the multiplier is $\sigma g(p,t)$ or $-\sigma g(p,t)$ by (4). Thus $\int_{M_{bs}}R(p,t)^2=o(1)$ after the same rectangle replacement. Use (3) on type $10$ with $v=t$.

In both cases the residual energy must tend to zero. This proves (1). To obtain (2) and the two-list claim, apply [central residuals (1)](central-residuals.md) on the high list with multiplier $A^{1/3}$ to both adjacent ranks, then (1) with multiplier $A^{1/3}$ on whichever list is required. The slack in the powers of $A$ absorbs factors two and rounding.

## 4. A list escaping the angular error scale

Assume a small-score list with $m/R_0\to\infty$ in probability. Retain all its tips with $m\ge l_n$ for a slowly diverging $l_n/R_0$. Full multiplicities are at least as large. For fixed $L$ let $U$ be the part of $g$ at ordinary singular values at most $L\sqrt n$. The table lemma [common outputs (2)](common-outputs.md) applies here with the chosen sign, the small path error (4), and columns of $U$ of probability norm at most one. It gives
$$
                        \int_{11} U(p,c)g(p,c)=o(1).              \tag{5}
$$
Indeed replace the last $g(p,c)$ by $g(a,P_b p)$ on $11$ by (4) and Cauchy. At pairs with $|I_{bs}|\ge\delta n$ for $I_{bs}$ the $11$ probe set, the resulting integral vanishes by that lemma. Smaller sets contribute at most $\sqrt\delta$ by the column norm bound. This uses no small path error outside the retained list.

If $g$ has a positive bounded-scale energy tail at some fixed $L_0$, take a subsequence and dyadic $L=L_n\to\infty$ sufficiently slowly that (5) still holds and $L^2 k(L)/n=o(1)$ for $k(L)$ counting the singular values above the ordinary threshold $L\sqrt n$. Such a choice follows by diagonal extraction from $\sum_{j\ge0}4^j k(2^j)/n\le4/3$. With $U$ the residual at this separated rank the same rectangle replacement as in §3 gives $\int_{11}U(p,c)^2=o(1)$, contradicting (3). Consequently $g$ has full sublinear approximation. The number of retained tips is $o(n^3)$, so both adjacent signs have full sublinear approximation by central residuals.

At $N=O(n^2)$, bounded own multiplicities carry negligible mass at either vanishing sign by [tip incidence §6](tip-incidence.md): there are $o(n^3)$ distinct tips even on the original list. Thus the hypothesis $m/R_0\to\infty$ holds on every dense list. Alternatively for a small-score list this follows by selecting one representation at each bounded tip and inserting a contradiction to the forced $11$ sign by moving glue as in [positive outputs §2](positive-outputs.md), discarding the negligible lower tail of $1+d_{bs}$ first.

## 5. A scored result after arbitrary deletion

Here is one consequence with no prescribed rate on the outer spectrum. Use the same half and vanishing-sign hypotheses. Assume that for some fixed $L$ one of the following holds, in ordinary singular values:
$$
 \begin{split}
 \liminf_n\ \sum_{D\in\{f,h\}}
       \sum_{\sigma_j(D)\le L\sqrt n}\sigma_j(D)^2/n^2 &>0,
       \quad\text{or}\\
 N=O(n^2)\quad\text{and}\quad
 \liminf_n\ \sum_{D\in\{f,g,h\}}
       \sum_{\sigma_j(D)\le L\sqrt n}\sigma_j(D)^2/n^2 &>0 .
 \end{split}                                                       \tag{6}
$$
This is a positive **amount** of energy on a bounded scale. It allows a large head. Then uniformly over arbitrary surviving lists,
$$
 \boxed{\quad\lim_{\eta\downarrow0}\limsup_n\sup_{\mathcal L}
 \frac1{M_0}\#\{\tau\in\mathcal L:
         Q_\omega\le\eta\ \text{or}\ B_g(m_\omega)\le\eta\}=0.\quad} \tag{7}
$$
Here $m_\omega$ always counts occurrences in $\mathcal L$. In particular, given any fixed $0\le\delta<1$ and $\epsilon>0$, there is $\eta>0$ such that after any deletion of at most $\delta M_0$, at least $(1-\delta-\epsilon)M_0$ occurrences have **both**
$$
       Q_\omega>\eta,\qquad
       m_{\rm remaining}>\max\{j:B_g(j)\le\eta\}
                         \quad\text{and hence}\quad
       m_{\rm remaining}>\eta^2/D_4(g).                            \tag{8}
$$
The maximum includes zero. The last implication uses $B_g(m)\le\sqrt{m D_4(g)}$. The tolerance can depend on the sequence, $\delta,\epsilon$. This strengthens the positive-mass intermediate comparisons of [common outputs §5](common-outputs.md) in the lower-tail direction under its bounded-scale alternative. It makes no claim about moving away from one in the opposite direction.

Indeed the first exceptional event in (7) having positive limiting mass at $\eta\to0$ gives a small-score list. In the first case of (6), the tip count is $o(n^3)$ by [tip incidence §6](tip-incidence.md), so central residuals (1) contradicts (6) by choosing $A$ sufficiently slowly. In the second case use §4. For the other event take a positive-mass contrary sublist and let $U$ be the largest surviving multiplicity among its occurrences. Then $B_g(U)=o(1)$. Choose $A\to\infty$ slowly with $B_g(AU)=o(1)$ by monotonicity of the singular values. By [tip incidence (16)](tip-incidence.md) this again gives a small-score list. The argument works along any subsequence, proving uniformity.

For a prescribed power, if $v_*=n/R_0$ and $B_g(\lceil C v_*^\gamma\rceil)=o(1)$ for some fixed $\gamma>0,C>0$, the same argument gives the conclusion at this multiplicity threshold under (6), even for any larger fixed prefactor. No polynomial decay follows from (6) alone.

In terms of the exact deletion cost [tip costs (4)](tip-costs.md), let $T_\eta=\max\{j:B_g(j)\le\eta\}$. With good tips defined by $Q>\eta$, the cost $C_{T_\eta}$ satisfies
$$
             \lim_{\eta\downarrow0}\liminf_n C_{T_\eta}/M_0=1 .
$$
Indeed at each tip keep $\min(m_\omega,T_\eta)$ entries using the original multiplicity. Applying (7) to this new list makes the total retained fraction negligible in the iterated limit. Apply (7) on the original list for the bad scores and use the exact cost formula. Thus the loss from the truncation is accounted for before invoking the adversarial budget.

## 6. The intermediate window in the subcubic case

Assume only $N=o(n^3)$, and suppose $g$ itself has a positive bounded-scale mass as in (6). On any small-score list let $d_n$ be a median of its own multiplicities in occurrence measure. Then
$$
  d_n\to\infty,\qquad
  d_n=O(\min(\sqrt n,R_0)),\qquad
  \lim_{C\to\infty}\limsup_n
        \Pr_{\rm list}\{m/d_n\notin[1/C,C]\}=0 .                  \tag{9}
$$
The first assertion is bounded-list escape. If $d_n/\sqrt n$ diverges on a subsequence, (2) on the upper half with slowly increasing $A$ contradicts the bounded-scale mass. Use §4 on that half for $d_n/R_0$. For the last assertion, a positive upper tail at factors $C\to\infty$ gives the high list at $T=C d_n$ and the low list at $U=d_n$. A positive lower tail gives $T=d_n$ and $U=d_n/C$. Whole tips are retained, so multiplicities do not change in either restriction. Apply §1 claim 3 in each case with $A=o(C)$. These statements remain conditional and allow $R_0\to\infty$ and a single intermediate multiplicity range.

[DATA] [Checks](check_outer_residuals.py) include 2,045 column estimates, 34,888 insertion records compared with independent enumeration in both coordinates, and 38,208 restricted head pairings. They also test [central residuals (11)](central-residuals.md) on 5,202 conditional score cases and 2,193 monotonicity points, and [tip incidence (19)](tip-incidence.md) on 15,625 scalar triples by exact rational arithmetic. The checks for §7 cover 3,528 surviving column loads and 690 marked product error bounds. The earlier common-output and residual-diamond checks were rerun. None of these tests replaces the asymptotic proof.

## 7. A rank-product scale for deletion without any score assumption

Keep $N=o(n^3)$ and either vanishing sign. Let $S\subseteq Y$ be a moving label set of density $\rho_n$ bounded below. Suppose the signs $f1_S,1_S h$, zero padded, have rank $r,q$ approximations with vanishing normalized squared errors, respectively. Take integers $1\le j\le n$ with $\liminf(1-B_g(j))>0$. Then
$$
 \boxed{\quad\lim_{\eta\downarrow0}\limsup_n\sup_{\mathcal L}
       M_0^{-1}\#\{\tau\in\mathcal L:\ s\in S,\
                       m_{\rm remaining}\le\eta j/(rq)\}=0.\quad} \tag{10}
$$
This strengthens the marked multiplicity test of [residual diamonds (18)–(19)](residual-diamonds.md) to a lower-tail conclusion for **any** surviving list. Only the representing label $s$ needs the approximation, and $b$ is unrestricted.

Indeed a contrary list of positive mass with $s\in S$ and $m\le U=o(j/(rq))$ inherits this upper bound on its own multiplicities, even when only some occurrences of a tip are selected. Apply the argument of residual diamonds (17) to this list at a separated rank $k\le j$ with $rqU=o(k)$. At fixed $a,b$ the tested matrix on $p,s$ is
$$
             1_{A_b}(p) F(p,s) H(s,P_b p)1_S(s).
$$
Replace the indicators by the leading sign approximations plus the marked constant terms, each divided by two. They have column probability norms at most one. For clarity if $A(p,s)$ and $C(z,s)$ denote the new factors, the error is the sum of the first factor error times the bounded second indicator and $A$ times the second factor error. In the latter square, summing over $b,p$ with $p\in A_b$ is bounded by the unrestricted sum over $p,z$: the cell $(p,z)$ has at most one label. Thus after averaging in $s$ the column norm of $A$ gives a vanishing bound. This proves an approximation of mean squared error $o(1)$ and mean squared norm $O(1)$ at rank at most $(r+1)(q+1)$. No uniform bound on the entries of the approximants is used.

Test against $R(p,c)g(a,P_b p)$ as in the small-multiplicity argument of §3. Since $k$ dominates $rqU$, the signed pairing vanishes. On $11$ we have $W=1$ off negligible errors directly from the two baseline tests, even if $Q$ is large. Replace $R(p,c)g(p,c)$ by $R(p,c)^2$ by separation. The resulting vanishing square contradicts (3) at $v=c$ on type $11$. This proves (10).

**Combination with the score.** Under (6) as well, for any fixed $0\le\delta<\liminf\rho_n$ and $\epsilon>0$ there is $\eta>0$ such that after arbitrary deletion of at most $\delta M_0$ occurrences at least $(\rho_n-\delta-\epsilon)M_0$ survivors have
$$
           s\in S,\qquad Q_\omega>\eta,\qquad
           m_{\rm remaining}>\max\{\eta j/(rq),\eta^2/D_4(g)\}.     \tag{11}
$$
Use (7), (10) and the original $s$ marginal. The latter is uniform up to $o(1)$ total variation by the pair tilt, since $\mathbb E_b d_{bs}=2\mathbb E_{p,z}G(p,z)f(p,s)h(s,z)=o_{L^1(s)}(1)$ by the cut of $g$ and the degrees of the two adjacent shadows. Clipping and skew symmetrization preserve this estimate.

For instance if $N=O(n^2)$ and $g$ has a positive bounded-scale tail as in (6), one may take $j=\lfloor c n\rfloor$ with sufficiently small fixed $c>0$: the head takes at most $c L^2$ of the bounded-scale mass. Thus $rq=O(n^{1-\gamma})$ with $\gamma>0$ and $\liminf\rho_n>1/4$ suffice for the simultaneous score and power conclusion after arbitrary quarter deletion, with threshold a small constant times $n^\gamma$ or any fixed multiple of a strictly smaller power. This conditional implication does not show that the rank approximations hold in the general problem.
