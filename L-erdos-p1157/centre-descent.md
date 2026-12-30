# Two baseline tests and rank reduction at an occupied centre

[PROOF, provisional hand proof for audit] This continues [centre split](centre-split.md) and [occupied diagonal](occupied-diagonal.md). The descent is the abstract argument of [ordered descent §§2–5](ordered-descent.md). Its old hypothesis about the **sum** of the two centre statistics is not used. We give the replacement list argument here. A second ingredient is the use of all occurrences at a fixed symbol in [two fibres](ramsey/two-fibres.md).

## 1. One sign and two ways to arrange its columns

Use the half regime, $N=O(n^2)$ and $K_+=o(1)$ for output part $Y$. The shadows on $XY,XZ,YZ$ are $F,G,H$ with signs $f,g,h$. At $b$ use the actual matching $P_b:A_b\to B_b$ with inverse $T_b$. A triangle $\tau$ has edges
$$
          (a,s,t),\quad(r,b,t),\quad(r,s,c)
$$
and three missing outer pairs at $a,b,c$. Use full multiplicity $m=m(a,b,c)$, projection $\Pi_b=1_{A_b}$ and
$$
  w_{ab}(p)=g(a,P_b p),\qquad W_\tau(p)=w_{ab}(p)g(p,c),\qquad
                  Q_\tau=\frac2n\sum_{p\in A_b}W_\tau(p).
$$
All norms on individual columns and all row sums denoted by integrals use probability measure on the full part of size $n$. On $A_b$ define
$$
 \begin{split}
   D_\tau(p)&=F(p,s)G(p,t)+H(s,P_b p)(1-G(p,t)),\\
   J_\tau(p)&=1-2D_\tau(p).
 \end{split}                                                     \tag{1}
$$
Extend $J_\tau$ by zero. The two summands in $D$ are disjoint by definition. Up to $o(n^4)$ errors in $\tau,p$,
$$
      D_\tau(p)=1\ \Longrightarrow\ W_\tau(p)=1,\qquad
      -J_\tau(p) W_\tau(p)=1-W_\tau(p)-J_\tau(p)
                                     \quad(p\in A_b).             \tag{2}
$$
Indeed use [centre split (3)](centre-split.md) and the angle $g(r,P_b p)=-g(p,t)$ at $b$. Each bad angle leaves at most $n$ choices of $s$. In particular the second equality uses just the value $J=1$ on disagreements. The dual sign, obtained by exchanging $X,Z$ and evaluating at $z=P_b p$, agrees with $J$ at the same accuracy.

For each $a,b$ let $J^{ab}$ consist of the columns $J_\tau$ for that pair, with at most $n$ columns. Similarly use $J^{bc}$ at fixed $b,c$. The columns can be indexed by $s$ in either case. For any of these matrices $R$ use singular values of $R/n$, putting the high part $R_{>\sigma}$ back in the original scaling. Write $h_R(\tau,\sigma)$ for the normalized norm of its high part on the indicated column.

Fix $0<\epsilon<1$ and any $M_n=o(n)$. On
$$
          \mathcal L=\{\tau:Q_\tau\ge\epsilon,\ m\le M_n\}
$$
the following holds. For **any** sequence $\gamma_n\downarrow0$ and every fixed $\alpha>0$, there is a constant $\eta=\eta(\epsilon)>0$ **independent of $\alpha,\gamma_n$** such that
$$
 \boxed{\quad
   \#\{\tau\in\mathcal L:h_{J^{ab}}(\tau,\gamma_n)\le\eta,\
                 h_{J^{bc}}(\tau,m^{-\alpha})\le\eta\}=o(n^3).
       \quad}                                                     \tag{3}
$$
One may exchange the roles of the blocks by duality, using the dual sign in both. The distinction between dual signs can also be removed as explained in §4.

By [centre split (13)](centre-split.md) and [occupied diagonal (13)](occupied-diagonal.md) some $\epsilon$ and a slow choice of $M_n=o(n)$ give $\Omega(n^3)$ such triangles. The same holds with the two edges meeting at $t$ in arbitrary dense marks, with constants adjusted to the density. Thus (3) forces nonvanishing energy in subpolynomial rank in at least one of the two arrangements. Section 5 gives a version in terms of other matrices.

## 2. Selecting lists and centring

Suppose the contrary family in (3) has positive mass in $n^{-3}$ units along a subsequence. We may trim to $m\ge m_0\to\infty$ by [centre split (3a)](centre-split.md). Indeed the sum of $Q^2$ over outer triples divided by $n^3$ is at most $4D_4=o(1)$, where $D_4=\sum_i\sigma_i(g/n)^4$. On any fixed bounded multiplicity range the claimed trimming follows at once.

Retain holes $H_0=(a,b)$ with a positive constant times $n$ remaining occurrences, losing at most half the mass by choosing that constant small enough. Draw a uniform retained hole, then a uniform occurrence there. The following argument allows any further fixed positive fraction of the list at each hole and any fixed positive fraction of the holes. Constants multiplying vanishing errors may depend on those fractions. Single occurrences have atoms $O(n^{-3})$. At fixed $a,b$ each $c$ has conditional mass $O(m/n)$ and hence $o(1)$. Write
$$
    q(p)=\mathbb E(W_\tau(p)\mid H_0),\qquad
    j_0(p)=\mathbb E(J_\tau(p)\mid H_0).
$$
At each retained hole $\|j_0\|_2\le\eta+o(1)$. In fact the high part of $J^{ab}$ costs at most $\eta$ on every retained column. On the low part a list of size $d$ costs at most $\gamma_n\sqrt{n/d}$ by the operator bound. Thus by (2),
$$
       \mathbb E\int_{A_b} q_-\le\eta+o(1).                       \tag{4}
$$
Here $q_-=\max(0,-q)$, since $W_\tau\ge -J_\tau$ on active rows apart from the comparison errors.

We need a uniform positive lower bound on the integral of $q(1-q)$. On $A^+=\{p\in A_b:w_{ab}(p)=1\}$ we have
$$
    \mathbb E\int_{A^+}q=\tfrac14\mathbb E Q_\tau+o(1)
                                \ge\epsilon/4-o(1).
$$
Indeed the remaining term uses $\int_{A_b}g(p,c)=o(1)$ in mean by cut discrepancy at fixed $b$ and the $O(n^{-2})$ atoms of $(b,c)$. Put $D=\{p\in A^+:q(p)\ge\epsilon/8\}$. Its expected measure is at least $\epsilon/8-o(1)$. Write $\theta(p)=\Pr(G(p,c)=1\mid H_0)$ and $v=\int_D\theta$. On $D$ we have $\theta=(1+q)/2$, hence $\mathbb E v\ge\epsilon/16-o(1)$.

Use the activation argument of [activation cap §1](ramsey/activation-cap.md) on this same set. A fresh uniform label $y$ takes a sampled $c$ into $D$ by $T_y$ with probability $v$ given the hole. Two independent draws at that hole succeed at the same label with probability at least $v^2$. Coincidence costs $o(1)$. The joint atoms of $c,c'$ are $O(M_n/n^2)$, so distinct symbols with both crosses occupied cost $O(M_n N/n^3)=o(1)$ after averaging. For a missing cross drop the activity requirement on the other symbol and use injectivity in $y$ to bound each direction by $\int_D\theta(1-\theta)$. Thus
$$
      \mathbb E\int_D\theta(1-\theta)\ge\epsilon^2/512-o(1).
$$
On $D$, $q(1-q)\ge(\epsilon/4)\theta(1-\theta)$. Off $D$ its negative part is at most $2q_-$. We have shown
$$
       \mathbb E\int_{A_b}q(1-q)\ge \epsilon^3/2048-2\eta-o(1).   \tag{5}
$$
No lower bound on the fraction kept enters this main term.


## 3. Projection and descent

The following version makes the two uses of the mask separate. Instead of the two small high parts in (3), it suffices on a contrary positive mass to have the bound $\|j_0\|_2\le\eta+o(1)$ in mean for the lists of §2 and vectors $L_\tau$ with
$$
 \|L_\tau\|_2\le 4,\qquad
 \mathbb E\|L_\tau-J_\tau\|_2\le 4\eta+o(1),                       \tag{6}
$$
where the last estimate must persist under every fixed positive fraction selection as in §2. Use $j=2^{\lceil\log_2 m\rceil}$ and $U_\tau=-L_\tau g_c/4$, with coordinatewise multiplication. The needed projection bound is the following for some fixed $\Delta=1/r_0>0$, $r_0$ a positive integer. For each $c,j$ prescribe $O_\Delta(1+\log j)$ projections on the rows, each of rank at most $\lceil j^{3\Delta}\rceil$. Then even if $B$ is chosen from the corresponding list after seeing the occurrence, require
$$
                        \mathbb E\|B U_\tau\|_2^2=o(1).           \tag{7}
$$
The zero projection may always be included. Again require this on all fixed fraction selections.

For (3) take $L_\tau$ to be the column of $J^{bc}$ restricted to singular values at most $j^{-\alpha/2}$. Its norm is at most one by orthogonal projection. The error is at most $\eta$ on the selected occurrences since $j\le m^2$ for $m\ge2$. For fixed $b,c,j,B$, the sum over $s$ of squared projected norms, divided by $n$, is at most $\lceil j^{3\Delta}\rceil j^{-\alpha}$ by the covariance bound and orthogonality of multiplication by $g_c$. Each $b,c,s$ determines at most one triangle. Thus (7) follows by the atom bound and summation over dyadic $j\ge m_0$, taking $3\Delta<\alpha$.

Draw $\tau,\tau'$ independently given the hole. By (2), (5) and (6),
$$
 \begin{split}
  4\,\mathbb E\langle U_\tau,g_{c'}\rangle
       &=\mathbb E\int_{A_b}(1-q-j_0)q+O_{\rm err}\\
       &\ge\epsilon^3/2048-7\eta-o(1),
               \qquad |O_{\rm err}|\le4\eta+o(1).                \tag{8}
 \end{split}
$$
The first equality uses the exact sign $J$ after paying the error, so any part of $L_\tau$ outside $A_b$ is also covered. Choose, for example, $\eta=\epsilon^3/65536$ and $\lambda=\epsilon^3/65536$. This gives a mixed mean greater than $3\lambda$ even on any fixed positive fraction of the holes. Thus on all but a vanishing fraction the conditional mean exceeds $2\lambda$.

For any fixed $\xi>0$, before applying this last estimate select at each hole a fixed positive fraction so that both $U_\tau,g_c$ have centred covariance operator norm at most $\omega$ in the selected law. To verify the selection, whenever one projection has variance above $\omega$, split at the mean along it. Each side has mass at least $\omega/8$ by the bound two on the centred projection and the equality of its positive and negative means. The average increment in the sum of squared mean norms is at least $\omega^2/4$ by Cauchy–Schwarz and the lower bound $\omega/2$ on the absolute first moment of that centred projection. Choose a child attaining at least this increment and iterate, at most $8/\omega^2$ times. For two independent samples the variance of the mixed scalar product is at most $2\omega$ by conditioning on the first. With $\omega$ sufficiently small we get
$$
                  \Pr(\langle U_\tau,g_{c'}\rangle<\lambda)
                                      \le\xi+o(1).               \tag{9}
$$

Now apply precisely the implication of [ordered descent §§3–5](ordered-descent.md). Its inputs are (7), (9), unit-ball vectors, conditional independence and $\Pr(c\mid H_0)=O_\xi(m/n)$ with $m$ a function of $H_0,c$. To specify why these are sufficient, at exponent $\beta=1$ the prefix of any feature mean on $j\le D$ has exact density coefficients of expected maximal squared cost after weighting by $D^{-1-\Delta}$ bounded by a constant, by the conditional atom bound. From exponent $\beta$ to $\beta-\Delta$ use the squared inner product of projected features and restrict to $j'\le j\le D$, retaining at least half the symmetric weight. The projections of (7) discard the leading directions of the weighted second moment of $g_{c'}$ with weights the fourth powers of the feature scalar products. The residual operator is at most $j^{-\beta-2\Delta}$ by the trace bound there. Only $O_\Delta(1+\log j)$ projections occur, since the zero projection already suffices for $D^{\beta-\Delta}\ge j^{\beta+2\Delta}$ and at exponent zero the feature is unchanged. The coefficient error therefore obeys exactly the recursion there,
$$
      e_0=0,\qquad e_{i+1}=
         \left(2((1+\lambda)\xi+e_i)/\lambda\right)^{1/4}
$$
up to a vanishing error at each fixed step. Choose $\xi$ before selection to have $e_{r_0}<1/2$. The full mean of the constant feature one at the last step has norm one, a contradiction. This proves (3) and the version (6)–(7).

## 4. Consequences for the two arrangements

For the dual implication use exactly $J_\tau$ pulled back to $B_b$ by $T_b$. The only properties in §§2–3 are that the sign vanishes off the test domain, has magnitude one on it and satisfies (2) except on negligible mass. All of these hold after transport since $W_\tau$ is unchanged. For fixed $b$ the pullback is an isometry on the active coordinates. It preserves all singular values and all high column norms. Thus (3) holds for the **same arrays** with $ab$ and $bc$ exchanged. Both versions use the full multiplicity which is unchanged on exchange of the inputs.

For each fixed $\alpha>0$ the two high norms at threshold $m^{-\alpha}$ cannot both be small on positive mass in $\mathcal L$. In fact if they were, restrict as in §2 to $m\ge m_0\to\infty$ and take $\gamma_n=m_0^{-\alpha}$. A slow diagonal in $\alpha\downarrow0$ now gives the assertion at the end of §1, since at most $n^{2\alpha}$ directions per block can exceed that threshold. In particular with $M_n$ and $\epsilon$ giving positive mass, for some $k_n=n^{o(1)}$,
$$
   \liminf_n\frac{1}{n^2}\left(
   \sum_{a,b}\sum_{l\le k_n}\sigma_l(J^{ab}/n)^2+
   \sum_{b,c}\sum_{l\le k_n}\sigma_l(J^{bc}/n)^2\right)>0.          \tag{10}
$$
Each squared norm summed on columns is divided by $n$ here. In particular decay of both mean squared operator norms at **any fixed polynomial rate** implies $\liminf K_+>0$ under the half and quadratic count hypotheses.

More is true if one arrangement has vanishing operator norm in probability over its pairs. On any positive mass of $\mathcal L$ one may discard negligible mass and choose $\gamma_n\downarrow0$ so that the first high part is zero. Then the opposite block must have the stated lower bound at every fixed exponent on almost every such occurrence. If both operator norms vanish without known rates, both arrangements must carry this energy. Convergence of bounded kernels to zero in normalized cut norm suffices for convergence in operator norm. For example the normalized fourth singular sum is bounded by four times the cut norm by testing one factor in its four-cycle against the other two incident factors with the opposite endpoints fixed.


## 5. Removing a mixed term from the projection requirement

Define the two matching products, padding with zero where an edge is undefined,
$$
    U_i(p,b)=1_{A_b}(i) f(p,b)g(p,P_b i),\qquad
    U'_c(z,s)=1_{B_s}(c) h(s,z)g(T_s c,z).
$$
These are the two versions of [arm symmetry §1](arm-symmetry.md), on full grids. The following replacement for the second smallness condition of (3) works on the same triangles. In place of $h_{J^{bc}}(\tau,m^{-\alpha})\le\eta$, impose **all four** small column bounds
$$
 \max\left\{
   \|(f_{>\sigma})_s\|_2,\ \|((h^\top)_{>\sigma})_s\|_2,\
   \|((U_r)_{>\sigma})_b\|_2,\ \|((U'_c)_{>\sigma})_s\|_2
     \right\}\le\eta,\qquad \sigma=m^{-\alpha}.                   \tag{11}
$$
The conclusion is again $o(n^3)$ occurrences with the first smallness condition and (11). The term at $r$ uses the **inner** row and the label $b$.

Indeed with $P_b^*v(p)=1_{A_b}(p)v(P_b p)$ the comparison at $b$ and expansion of (1) give
$$
 \begin{split}
     -2J_\tau
       &=\Pi_b f_s + P_b^* h(s,\cdot) + \Pi_b f_s g_t
                                   + P_b^* U'_c(\cdot,s),\\
       \Pi_b f_s g_t&=\tfrac12 f_s g_t+\tfrac12 f_s U_r(\cdot,b).
 \end{split}                                                     \tag{12}
$$
The first line has $o(1)$ error in normalized column norm in mean by $g(p,t)=-g(r,P_b p)$ on active rows, and the second is exact since $t=P_b r$. In particular the term involving $f_s U_r$ on the right is on the full row part.

Use these right sides for $-2L_\tau$ with low projections at $j^{-\alpha/2}$. Project $f_s$ in its first occurrence and in $f_s g_t$. In $f_s U_r$ project **only** the $U_r$ column. Project the displayed $h$ and $U'_c$ columns separately. All these column norms are at most one by contraction. Thus (6) holds, including after any further fixed positive fraction selection, by (11) and the negligible angle errors.

To verify (7) for any prescribed projection at $c,j$, absorb $g_c$ and all fixed sign multipliers into the test. For each of $\Pi_b f_s$, $P_b^* h(s,\cdot)$ and $P_b^*U'_c(\cdot,s)$, fix $b,c$ and sum over $s$. For $f_s g_t$ fix $c,t$ and sum over $s$, since $c,t,s$ recover $r=T_s c$, $b=M_t r$ and $a=T_s t$. For $f_s U_r(\cdot,b)$ fix $c,s$, hence $r=T_s c$, and sum over $b$. Each resulting test is by a contraction of rank at most $\lceil j^{3\Delta}\rceil$ against columns of a single low matrix. Each fixed pair and summed index recovers the occurrence. Therefore the cost for each term is bounded by the same dyadic series as in §3. Summing the five bounds using Cauchy–Schwarz proves (7). No test on the singular values of $g$ is used in this projection step.

The full dual version of (11) follows on exchanging $X,Z$. In particular one may use the expansion (12) in its own orientation in each application.

## 6. A necessary correlation of two three-variable arrays

There is a way to control the centring step without using the occurrence table. Write
$$
  V_{ab}(p,s)=1_{A_b}(p)1_{A_s}(a)g(p,P_s a)h(s,P_b p).
$$
This uses only the two actual pairs $(a,s)$ and $(p,b)$. At fixed $a,b$ the exact expansion of (1) on its occurrence columns is
$$
   -2J^{ab}=\Pi_b f+P_b^*h^\top+\Pi_b U_a-V_{ab},                 \tag{13}
$$
with all four matrices restricted to those columns. Thus if $U_a/n$ and $V_{ab}/n$ have vanishing operator norm in probability on their respective indices, the centring bound in §2 holds on any fixed positive mass of occurrences. Indeed $f/n,h^\top/n$ already have vanishing operator norm by the individual cut bounds. Column restrictions and row contractions only decrease the norm.

For a three-variable bounded array $L(p,s,d)$ use the nonnegative octahedral average
$$
   \mathcal O(L)=\mathbb E_{p,p',s,s'}
       \left(\mathbb E_d L(p,s,d)L(p',s,d)L(p,s',d)L(p',s',d)\right)^2 .
$$
All indices here are independent and uniform. Define
$$
       \mathcal G(p,s,a)=1_{A_s}(a) g(p,P_s a),\qquad
       \mathcal H(p,s,b)=1_{A_b}(p) h(s,P_b p).
$$
For an $n$ by $n$ real matrix write $D(R)=\sum_l\sigma_l(R/n)^4$. Then
$$
 \begin{split}
     \mathbb E_{a,b}D(V_{ab})
        &\le\sqrt{\mathcal O(\mathcal G)\mathcal O(\mathcal H)},\\
     \mathbb E_a D(U_a)&\le\sqrt{\mathcal O(\mathcal G)} .
 \end{split}                                                     \tag{14}
$$
To prove the first bound expand the rectangular product giving the fourth sum and average over independent $a,b$ at fixed $p,p',s,s'$. Each average is the corresponding inner four-factor average in $\mathcal O$. Apply Cauchy–Schwarz over the remaining indices. For the second bound replace the second array by $f(p,s)$, independent of the last index. The first calculation uses the full matrix $V_{ab}$ before any selection of triangles.

Here is a consequence without an assumption about the spectrum of the input shadow $g$. Consider the four matrices or families
$$
                         f,\quad h^\top,\quad (U_i)_i,\quad (U'_c)_c.
$$
Assume that for every $k_n=n^{o(1)}$ the energy in the first $k_n$ singular directions tends to zero for each, in mean over the index for a family. Use the normalization $R/n$ as before. If $K_+=o(1)$, **both** $\mathcal O(\mathcal G)$ and $\mathcal O(\mathcal H)$ have strictly positive lower limit. The two averages obtained by interchanging $X,Z$ must also have strictly positive lower limit. In fact $\mathbb E_{a,b}D(V_{ab})$ and its dual both have strictly positive lower limit.

For if $\mathbb E_{a,b}D(V_{ab})\to0$ on a subsequence, (13) gives the centring condition, since $\mathbb E_a\|U_a/n\|_{\rm op}^2\to0$. Use the positive mass of §1 and take $\gamma_n\downarrow0$ sufficiently slowly. For each fixed $\alpha>0$, (11) must fail on almost all of that mass, at one threshold $\eta$ independent of $\alpha$. Every sampled column index, including $(r,b)$ and $(c,s)$, has bounded density relative to uniform on its index set since each real edge occurs in at most $n$ triangles in a specified position. The high space has rank at most $n^{2\alpha}$. Taking $\alpha\downarrow0$ slowly gives a positive sum of the four mean energies at subpolynomial rank, a contradiction. Equation (14) now gives the two octahedral bounds, and the dual proof is identical.

In the opposite direction this gives a sufficient criterion for $\liminf K_+>0$. It suffices to have the four energy assumptions and vanishing of **any one** of the four octahedral averages, by taking a subsequence with $K_+\to0$ if the conclusion fails. A fixed polynomial bound on all four mean squared operator norms implies the energy assumptions. The criterion is different from uniform integrability of the singular energies of $g$ in [occupied diagonal §9](occupied-diagonal.md). No independence of the criteria on actual half-regime examples is asserted.

## 7. Remaining issue

The two baseline tests have joint density one half at the level of a typical triangle, but their conditional mean over a selected list at a hole need not be one half by that calculation. The subpolynomial alternative (10) retains this distinction. Neither the concentration of energy nor the alternative in (14) has been contradicted here. These are restrictions on vanishing **occupied** three-step mass. They do not prove a strict gap at half density or arbitrary-density BES.


[DATA] [check_codex_centre_descent.py](code/check_codex_centre_descent.py) tested 11,993 systems, including every partial Latin square of orders one through three. It checked the indexing on 7,823 triangles, 35,749 full row expansions and 18,613 active cells. The 2,539 failed comparisons and 13,769 angle exceptions were included in the exact identities. The octahedral expansion and inequalities passed on 11,831 systems. The checks concern finite accounting only.

