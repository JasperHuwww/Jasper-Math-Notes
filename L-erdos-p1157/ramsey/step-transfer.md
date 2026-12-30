# From a subsequential minorant to the actual discrepancy array

[JOINT CONSEQUENCE, provisional hand proof] The inputs are p1157 [weighted descent §§2–5,7](../weighted-descent.md), [filtered descent §§3–5](../filtered-descent.md), the weighting in [two-path count §2](../two-path-count.md) and [moving glue](moving-glue.md). We work throughout at subcubic count. The idea is to select a set **in the row and inner label coordinates** from the signed error of a proposed approximation. It suffices to build one filter with positive mass on this set, after taking a further subsequence. We prove that a single angular step retains positive mass there. No uniformity of the minorant in a Frobenius budget is presumed.

## 1. Statement

Take a half-regime partial Latin square $E\subset X\times Y\times Z$ with $N=o(n^3)$ as in [Gram window](gram-window.md). Write $P_b p=z,\ M_z p=b$ for $(p,b,z)\in E$, $A_b=\operatorname{dom} P_b$. Use the actual shadows $F,G,H$ on $XY,XZ,YZ$, and put $g=2G-1$. Take any list of distinct triangles
$$
 \tau=((a,s,t),(x,b,t),(x,s,c)),\qquad F(a,b)=G(a,c)=H(b,c)=0.
$$
Write $h=(a,b)$ and $w_h(p)=g(a,P_b p)$ on $A_b$, extended by zero. Write $g_c(p)=g(p,c)$ and
$$
 U_\tau=\{p\in A_b:g_c(p)\ne w_h(p)\},\qquad J(p,\tau)=1_{U_\tau}(p).
$$
Assume
$$
      n^{-4}\sum_\tau\sum_{p\in U_\tau}(F(p,s)+H(s,P_b p))=o(1).
                                                                    \tag{1}
$$
This holds on the lists of [adaptive triangles §7](../adaptive-triangles.md), including a symmetric graph of label pairs with negligible total unsigned reversal mass. Use the maximum multiplicity at any $(a,b,c)$ **in this list**, bounded above by a given $M\to\infty$ with $M\le n$. Taking $M=n$ is always allowed.

Let $\Pi$ zero the entries $p\notin A_{b(\tau)}$, and $L^c$ denote the block of an array $L(p,\tau)$ at column output $c$, of at most $n^2$ columns. Define
$$
 \|L\|^2=n^{-4}\sum_{p,\tau}L(p,\tau)^2,\qquad
 \mathcal C_\nu(L)^2=n^{-1}\sum_c\|L^c/n^{3/2}\|_\nu^2 ,
$$
where $\nu$ is the ordinary operator, nuclear or Frobenius norm. We prove that there exist arrays $C$ with
$$
      \boxed{\quad\|J-\Pi C\|=o(1),\qquad
         \max_c\operatorname{rank}C^c,\ \mathcal C_*(C)
                                  \ \le M^{o(1)} .\quad}          \tag{2}
$$
The same holds for $w_h$ on the tested entries, by $w_h=g_c(1-2J)$ there. No low rank is asserted after the entry mask in (2), and the approximants need not be entrywise bounded.

In particular for arbitrary coefficients $|\theta_\tau|\le1$ and any $i(\tau)\in[n]$ injective given $b,c$, set
$$
      W_b(p,i)=n^{-1}\sum_{\tau:\ b,i\ \mathrm{fixed}}
                                      \theta_\tau J(p,\tau).
$$
Then for every fixed $\xi>0$
$$
           \boxed{\quad\mathbb E_b\sum_{j>\lceil M^\xi\rceil}
                               \sigma_j(W_b/n)^2=o(1).\quad}      \tag{3}
$$
This includes the original counts with $i=s$ and $\theta=1$. Both results also hold in the transposed orientation, with $p$ replaced by $z=P_b p$. Thus (3) supplies a simultaneous full-sequence array for [weighted descent (13)](../weighted-descent.md) whenever the discrepancy has positive mass. Delete the two exceptional events of (1) at negligible squared cost. No restriction on $M/(1+N/n^2)$ is used.

## 2. A step approximation and a return estimate

A sequence of matrices on $X\times Y$ will be called approximable by steps if for every fixed tolerance it can be approximated in normalized $L^2$ by block constants on a bounded number of row and column classes. The bound may depend on the tolerance. A uniformly bounded sequence permits uniformly bounded approximants, by clipping. The approximants may always be taken to be the means on the blocks of the chosen partition. We use the cut norm with indicator rectangles and full probability normalization.

For any $B$ of bounded $L^2$ norm we can, on a further subsequence, choose $P_B$ approximable by steps with
$$
              \|B-P_B\|_\square=o(1),\qquad \|P_B\|_2\le\|B\|_2.
                                                                    \tag{4}
$$
It can be taken in $[0,1]$ if $B$ is. Indeed build nested partitions with cut tolerances $1/j$ by refining against any offending rectangle. Each refinement at that tolerance increases squared projection norm by at least $1/j^2$. Take limits of the energies at each fixed depth, then take the depth growing sufficiently slowly that its energy tends to the limit of these limits. Use the actual means at that depth. The squared distance to any fixed earlier projection equals the difference of the two energies. This proves (4). A bounded-$L^2$ cut-small sequence pairs negligibly against a **uniformly bounded** sequence approximable by steps. The same holds for a uniformly bounded cut-small sequence and a step-approximable test of bounded $L^2$ norm. For the first assertion take bounded step approximants. For the second, fix the depth of approximation. On blocks with both sides of measure at least $\eta$ the mean has absolute value $O(1/\eta)$. Smaller sides cost $O(\sqrt{\eta})$ at fixed depth by Cauchy. Send $\eta$ to zero and then improve the approximation. We do not use this with both factors unbounded.

Use the positive self-adjoint operator
$$
      (A B)(p,s)=\mathbb E_t B(M_t^{-1}s,M_t p)
$$
with undefined terms set to zero. Here positive means preserving nonnegative entries. Each summand is restriction and relabelling of a transpose, so $A$ contracts cut norm, $L^2$ and the normalized matrix nuclear norm.

**Return estimate.** Suppose $R$ is a set approximable by steps through its indicator, with $\liminf |R|/n^2>0$. Then
$$
                       \liminf \langle 1_R,A1_R\rangle>0 .         \tag{5}
$$
Mark all real cells with positions in $R$. Their density is bounded below by some $\delta>0$ by the cut of $F$ and step approximation. Fix a $0,1$ step set $R^0$ differing from $R$ in measure less than $\delta^2/16$, by thresholding an approximation. At each symbol $t$ and each row class $C$ of this partition, take two ordered marked cells $(p,y,t),(x,s,t)$ with $p,x\in C$, giving the pair weight $n/|C|$. The total weight divided by $n^3$ is at least $\delta^2$ by Cauchy, since $\sum_{t,C}|C|/n=n$.

Each of the four position marginals in this measure has density at most one. For the first actual position the symbol is fixed and one can choose $x$ in at most $|C|$ ways. For the cross $(p,s)$ choose $x$ in the same class, determining $t$ from $(x,s)$ and then $y$. Interchange the two positions for the other bounds. Drop pairs where any of these positions sees $R\ne R^0$. Both crosses are then in $R$, since swapping the two rows preserves $R^0$. The total weight on classes smaller than $\eta n$ is at most the sum of their densities. Choose fixed $\eta$ small enough to lose less than $\delta^2/4$. All remaining weights are at most $1/\eta$ and $(p,s,t)$ recovers the pair. This proves (5).

**Transfer of support.** Suppose $0\le T\le1$ and $D_0$ is any set approximable by steps with $\liminf\langle1_{D_0},T\rangle>0$. Then
$$
                 \liminf \langle1_{D_0},A T\rangle>0.             \tag{6}
$$
On a contrary subsequence use (4) for $T$. Replacing $T$ by $P_T$ costs $o(1)$ both before and after applying $A$, by cut contraction. Choose a fixed $\gamma>0$ so $R=D_0\cap\{P_T>\gamma\}$ has positive lower density and is approximable by steps after extraction. For this choose a point of continuity of a weak limit of the value laws. Thresholded step approximations then have arbitrarily small symmetric difference by the $L^2$ estimate away from the threshold. Nonnegativity gives $\langle1_{D_0},A P_T\rangle\ge\gamma\langle1_R,A1_R\rangle$, contradicting (5). This is only a return to the same set. There is no mixing claim for two unrelated sets.

## 3. A minorant tested on a prescribed set

Let $\bar W(p,s)=n^{-2}\sum_{\tau:s}J(p,\tau)$. It takes values in $[0,1]$ by the Latin keys. For **any** sets $D_0\subset X\times Y$ with $\liminf\langle 1_{D_0},\bar W\rangle>0$, and any fixed $\zeta>0$, pass to a further subsequence. There is a matrix $T$ with
$$
       0\le T\le 1-F,\qquad \liminf\langle 1_{D_0},T\rangle>0,
       \qquad \sum_{j>\lceil M^\zeta\rceil}\sigma_j(T/n)^2=o(1). \tag{7}
$$
In particular there is no condition on how $D_0$ was chosen. The assertion concerns mass on $D_0$, without requiring the support to lie there.

Here are the changes to [weighted descent §§2–5,7](../weighted-descent.md). Keep $\Omega(n^3)$ occurrences with $|U_\tau\cap D_0(:,s)|\ge\delta n$ for fixed $\delta>0$. Discard holes $h=(a,b)$ with fewer than $\delta' n$ remaining choices for a sufficiently small fixed $\delta'>0$. Draw a uniform retained hole and a uniform $s$ on its list $S_h$. There are $\Omega(n^2)$ such holes, and the atoms on both $(a,b,s)$ and $(b,c,s)$ are $O(n^{-3})$. At that hole $c=c_h(s)$ has maximum atom at most $M/(\delta' n)$.

Use $\alpha_0=\min(\zeta/8,1/8)$ in (5) of that note. Thus $L_b$ is supported on the active rows, $\|L_b/n\|_{\rm op}\le M^{-\alpha_0}$ and $\mathbb E_{b,p,s} L_b^2\le D^2$. Replace its objective by
$$
  b_n(D)=\inf_L \mathbb E_{h,s,p}
       J(p,\tau)(1_{D_0}(p,s)-L_b(p,s))_+ .
$$
Crucially keep the **original** discrepancy sets in the sign identities. For independent choices $s,j$ given $h$, take any unit-ball features $Y_c$ and put
$$
 u(h,s,j)=\langle Y_{c_h(s)},Y_{c_h(j)}\rangle^2,\qquad
 q_{hs}(p)=\mathbb E_{j\mid h} u(h,s,j)g_{c_h(j)}(p)w_h(p).
$$
If $\liminf\mathbb E u>0$, (3) of weighted descent gives
$$
    \mathbb E(q_{hs})_-=o(1),\qquad
    \liminf\mathbb E J(p,\tau)1_{D_0}(p,s)(q_{hs}(p))_+>0 .
$$
Indeed on positive mass of first choices the weight has conditional mean bounded below. For every such choice the intersection has density at least $\delta$, so the lower tail estimate applies without any independence of $D_0$ and $q$. The tested scalar is still
$$
 \mathbb E\,u\langle -L_b(:,s)g_{c_h(s)},g_{c_h(j)}\rangle
       =\mathbb E[-L_b q_{hs}+2 L_b J q_{hs}].
$$
The first term is $o(1)$ by the operator bound at fixed $h,j$, including the bounded change $n/|S_h|$. The second at a minimizer is at least
$2\mathbb E J1_{D_0}(q_{hs})_+-2b_n(D)-o_D(1)$ by Cauchy and the negative-part estimate. Hence $\lim_{D\to\infty}\limsup_n b_n(D)=0$ would imply (7) of weighted descent whenever $\|\mathbb E(Y_{c_h(s)}\mid h)\|_2$ stays positive, by conditional Jensen. The reduction in its §4 applies unchanged. It uses only this assertion, the two atom bounds, and the fixed law of the draws. In particular its starting budget $M^2$ dominates the cost $O(M)$ irrespective of the size of $M$ relative to $n$. The contradiction at the constant feature excludes that limit on every subsequence.

Thus take a further subsequence with $D_n\to\infty$ arbitrarily slowly and $b_n(D_n)\ge\beta>0$. In the uniform law of $b,p,s$ let $V_b$ be the density obtained from the law of $h,s,p$ weighted by $J$. Then $0\le V_b\le C$ for a fixed constant by the atom bounds. Finite-dimensional minimax on $\langle T_b,1_{D_0}-L_b\rangle$ gives $0\le T_b\le V_b$ with $\mathbb E T_b1_{D_0}\ge\beta$ and $\sup_L\mathbb E T_b L_b\le C$. The part $T_b^{\rm low}$ with singular values of $T_b/n$ at most $C M^{-\alpha_0}/D_n$ gives a feasible $L_b=D_n T_b^{\rm low}/C$. Thus its mean squared norm is at most $C^2/D_n$. The rest has rank at most $D_n^2 M^{2\alpha_0}$ at each $b$. Its average in $b$ has normalized nuclear norm at most $C D_n M^{\alpha_0}$. Truncate the average at rank $\lceil M^\zeta\rceil$ with vanishing squared error, using $\sum_{j>r}\sigma_j^2\le(\sum_j\sigma_j)^2/r$. Take $T=(1-F)\mathbb E_b T_b/C$. The deletion costs $o(1)$ in squared norm by (1) and boundedness, giving (7).

## 4. A filter adapted to a signed test

Suppose $\|B\|_2\le1$ on $X\times Y$, $\mathbb E B\ge\delta>0$ and
$$
          |\langle B,1_R\rangle|\le
                    \langle\bar W,1_R\rangle^{1/2}
               \quad\text{for every }R\subset X\times Y .
$$
For each fixed $\kappa>0$ there is, on a further subsequence, a pair $D,P$ with
$$
 \begin{split}
 &0\le D\le F,\qquad 0\le P\le1,\qquad
     \sum_{j>\lceil M^\kappa\rceil}\sigma_j(D/n)^2=o(1),\\
 &P\ \text{approximable by steps},\qquad
       \|D-P\|_\square=o(1),\qquad \liminf\langle B,P\rangle>0 .
 \end{split}                                                       \tag{8}
$$

Use (4) for $B$. As in §2 choose $\gamma\in(0,\delta/3)$ a continuity point of a limiting value law of $P_B$, which exists by the second moment bound. The set $D_0=\{P_B>\gamma\}$ is approximable by steps. The projection preserves the mean, so
$\langle B,1_{D_0}\rangle=\langle P_B,1_{D_0}\rangle+o(1)\ge\delta-\gamma-o(1)$.
Apply (7) with $\zeta=\kappa/3$ and then (6). Set
$$
                           D=1_{D_0} F\, A T .
$$
The factor $F$ costs $o(1)$ in mean and in squared norm. Indeed $T$ is supported on holes and the two crosses of a pair of edges of common symbol have opposite signs outside $o(n^3)$ ordered steps, including repetitions, by [reverse words §§1–2](../reverse-words.md). Thus $\liminf\mathbb E D>0$.

The average $A$ maps a rank $\lceil M^{\kappa/3}\rceil$ approximant of $T$ with bounded normalized Frobenius norm to a matrix of normalized nuclear norm $O(M^{\kappa/6})$. Truncation at $\lceil M^{2\kappa/3}\rceil$ approximates $AT$ to vanishing normalized squared error. Approximate $1_{D_0}$ by a bounded step matrix of rank $M^{o(1)}$ to vanishing error by a slow diagonal choice. In the product first replace the indicator using $0\le AT\le1$, then replace $AT$ using the bounded step matrix. The ranks multiply at most, by expanding in rank-one matrices. This gives the rank assertion of (8) even though the approximant of $AT$ may be unbounded.

Finally apply (4) to $D$ to obtain $P$. The two forms of cut testing in §2 give
$$
 \langle B,P\rangle=\langle P_B,P\rangle+o(1)
      =\langle P_B,D\rangle+o(1)\ge\gamma\mathbb E D+o(1).
$$
This proves (8). No lower bound uniform in $\kappa$ or in the chosen subsequence is used.

## 5. Descent at the scale of a coarse atom bound

The following version of [filtered descent §3](../filtered-descent.md) has two modifications. The initial budget depends on a conditional atom bound on the coarse labels alone. Testing against every bounded weight removes the need to select a small covariance subset and permits a small fixed power of the scale in the dimension bound.

Fix $0<\alpha\le1$, put $l=\lfloor M^\alpha\rfloor$ and let $M\to\infty$. Draw a random root $h$ and a finite-valued $d$ conditionally on $h$, with marginal $\pi$. The coarse label $c(d)\in[n]$ satisfies
$$
             p_h(c)=\Pr(c(d)=c\mid h)\le C M/n                       \tag{9}
$$
for fixed $C$. Let $U=U(h,d)$ and $Z_d$ belong to a real Hilbert unit ball. Write $e$ for a conditionally independent second draw with the same conditional law. For sufficiently small fixed $\kappa>0$ depending only on $\alpha$, the following are incompatible.
$$
 \begin{split}
 & \max_c\dim\operatorname{span}\{Z_d:c(d)=c\}\le M^\kappa,\\
 & \sup_{Q_c}\mathbb E\|Q_{c(d)}U\|^2=o(1),\\
 & \mathbb E u(h,d,e)\langle U,Z_e\rangle
                    \ge\lambda\,\mathbb E u(h,d,e)-o(1)
      \qquad(0\le u\le1)
 \end{split}                                                       \tag{10}
$$
Here the projections are orthogonal of rank at most $l$, chosen separately at each label. The inequality is uniform over the indicated weights for some fixed $\lambda>0$, however small. There is no bound on the number of fine indices per label.

Set $k_0=\lceil M^2\rceil$, $k_{i+1}=\lceil k_i/\sqrt l\rceil$. For large $M$ we reach $1$ within $J_0=\lceil10/\alpha\rceil+4$ steps. Indeed $k_i\le k_0 l^{-i/2}+(1-l^{-1/2})^{-1}$. Set $r_{J_0}=1$, $r_i=M^\kappa r_{i+1}^2$ and choose $\kappa 2^{J_0+1}<\alpha/4$, so $r_i\le M^{\alpha/4}$. Use integer dimensions at most these real bounds.

For $\mathcal P X=\mathbb E[X_d\mid h]$ we prove at each step that every unit-ball feature $X_d$ of span dimension at most $r_i$ **within each coarse label** admits coefficients $L$ with
$$
      \mathbb E_h\sum_d\pi(d)L(h,d)^2\le k_i,\qquad
      \left\|\mathcal P X-\sum_d\pi(d)L(\cdot,d)X_d\right\|_2=o(1).
                                                                    \tag{11}
$$
Initially write $p(c)=\mathbb E_h p_h(c)$. On the fibre at $c$ take an orthonormal basis $\phi_{cj}$ for the scalar coordinate functions of $X$ in $L^2(\pi\mid c)$. The number of terms is at most $r_0$. With $c=c(d)$ set
$$
       L(h,d)=\frac{p_h(c)}{p(c)}
                 \sum_j\mathbb E[\phi_{cj}(d)\mid h,c]\,\phi_{cj}(d)
$$
where terms of zero mass are set to zero. This represents the conditional mean exactly by orthogonal expansion on each fibre. The cost at each $c,j$ is
$$
 \mathbb E_h\frac{p_h(c)^2}{p(c)}
               |\mathbb E[\phi_{cj}\mid h,c]|^2
       \le \frac{CM}{n p(c)}\mathbb E_h p_h(c)
                 \mathbb E[\phi_{cj}^2\mid h,c]
       = CM/n .
$$
Thus total cost is at most $CM r_0\le k_0$ eventually. The ratio of conditional to marginal probabilities of a **fine** index need not have this bound.

Suppose (11) holds at $k=k_i$. Put $k'=k_{i+1}$ and $r=r_{i+1}$. For any unit-ball feature $Y_d$ of fibre dimension at most $r$ with $\|\Sigma\|_{\rm op}\le1/k'$, $\Sigma=\sum_e\pi(e)Y_e\otimes Y_e$, we claim $\|\mathcal P Y\|_2=o(1)$. In fact take $u=\langle Y_d,Y_e\rangle^2$. By (10), Jensen and conditional independence,
$$
 I=\mathbb E u\langle U,Z_e\rangle\ge\lambda\|\mathcal P Y\|_2^4-o(1).
$$
Project onto the span of $Y$ at $c$ by $R_c$ and put
$$
        W_c^*=\sum_e\pi(e)\|R_cY_e\|^4 Z_e\otimes Z_e,\qquad
        \operatorname{tr}W_c^*\le\operatorname{tr}(R_c\Sigma)\le r/k' .
$$
Here the tensor of two identical vectors denotes an outer product. Remove the first $l$ directions of $W_{c(d)}^*$ from $U$, giving $U'$ at cost $o(1)$ in $I$ by (10). Apply (11) to $X_e=Z_e\otimes Y_e\otimes Y_e$ against $U'\otimes Y_d\otimes Y_d$. Its fibre dimension is at most $M^\kappa r^2=r_i$ and the substitution costs $o(1)$ by conditional independence. Cauchy in the coefficients and $|\langle Y_d,Y_e\rangle|\le\|R_{c(d)}Y_e\|$ give
$$
     |I|\le\sqrt{k\mathbb E\langle U',W_{c(d)}^*U'\rangle}+o(1)
         \le\sqrt{kr/(k'l)}+o(1)=o(1).
$$
In the last step $k/k'\le\sqrt l$ and $r/\sqrt l=o(1)$. This proves the claim.

For an arbitrary next feature remove the leading $k'$ directions of its second moment. The residual satisfies the claim by the trace bound and linearity of the projection on each fibre. For the removed directions take scalar coordinates divided by the square roots of their positive eigenvalues, orthonormal in $L^2(\pi)$. Writing these as $\phi_j$, the coefficients $\sum_j(\mathcal P\phi_j)(h)\phi_j(d)$ recover that projected mean with cost at most $k'$ by Jensen. This proves (11) at the next step. At the step with $k'=1$ the claim already contradicts $Y_d=1$. The argument uses a fixed finite number of limits for fixed $\alpha$. The parameter $\lambda$ enters only after $\kappa$ is chosen.


## 6. The actual tests and duality

Fix $0<\alpha\le1$. We show uniformly that
$$
     \Pi L=L,\quad\|L\|\le1,\quad \mathcal C_{\rm op}(L)\le M^{-\alpha}
                \quad\Longrightarrow\quad |\langle L,J\rangle|=o(1).
                                                                    \tag{12}
$$
Otherwise change sign if necessary so $\langle L,J\rangle\ge\delta>0$ on a subsequence. Set
$$
              B(p,s)=n^{-2}\sum_{\tau:s}L(p,\tau)J(p,\tau).
$$
The hypotheses of §4 follow from Cauchy, using at most $n^2$ occurrences per $s$. Take (8) with $\kappa$ from §5, using $\kappa/2$ in (8) to absorb rounding. On this further subsequence $\langle B,P\rangle\ge\epsilon>0$. In contrast the pairing without $J$ satisfies
$$
                    n^{-4}\sum_{p,\tau}L(p,\tau)P(p,s)=o(1).
$$
Indeed approximate $P$ by a fixed-complexity bounded step matrix. Repeating each column along occurrences with that $s$ costs at most the original normalized $L^2$ error. For a fixed number of classes the new array has bounded $\mathcal C_*$ by rank times the squared Frobenius estimate on each block. Use the block operator bound and then improve the approximation.

On active rows $2J=1-g_c w_h$. Therefore with $V_\tau=-L(:,\tau)g_c$ we have
$$
          n^{-3}\sum_\tau \langle V_\tau,P(:,s)w_h\rangle_X
                                             \ge 2\epsilon-o(1).
$$
All row norms and pairings here use $n^{-1}\sum_p$. The column norms of $V$ have second moment at most one with denominator $n^3$. Delete the columns with norm above a large fixed $C_1$ at cost at most $1/C_1$. There are $\Omega(n^3)$ remaining columns of pairing at least $\epsilon$. Choose a bounded step approximation of $P$ to sufficiently small fixed error that deleting $s$ with column error above $\epsilon/(4C_1)$ retains $\Omega(n^3)$ of these columns, using the $n^2$ occurrence bound at each $s$. Keep one column class still of positive mass, then trim holes to retain $\Omega(n^2)$ holes each with $|S_h|\ge\delta' n$ for fixed $\delta'>0$. For any two choices $s,j$ at such a hole we now have
$$
            \langle U,P(:,j)w_h\rangle_X\ge\lambda,\qquad
            U=V_{h,s}/C_1,\qquad\lambda=\epsilon/(2C_1)>0.       \tag{13}
$$

Use a uniform retained hole and a uniform choice in $S_h$, writing $d$ for the full first occurrence and $e$ for the second at $j$. Their coarse labels are their outputs $c,c'$ and (9) holds. Put $\widetilde Z_e=D(:,j)g_{c'}$. On $A_b$ this equals $D(:,j)w_h$ except on negligible mean squared mass, since $D\le F$, by the first test of (1) and the occurrence atom bound. The first vector $U$ is supported on $A_b$. For any weights $0\le u(h,d,e)\le1$,
$$
        \mathbb E u\langle U,\widetilde Z_e\rangle_X
           =\mathbb E u\langle U,P(:,j)w_h\rangle_X+o(1).
$$
For the replacement of $D$ by $P$, fix $h,s$ and use the cut estimate on $(p,j)$ with the column weight $u1_{S_h}$ and row vector $Uw_h$, paying $n/|S_h|=O(1)$. Truncating the row vector at height $T$ costs at most $1/T$ by its unit $L^2$ bound, and the bounded test costs $O(T)\|D-P\|_\square$. This is uniform in the weights. The previous comparison on $A_b$ was used in mean by Cauchy, without asserting a uniform error per hole.

Let $E_0$ be the column space of a rank $\lceil M^{\kappa/2}\rceil$ approximant of $D$ from (8). Project $\widetilde Z_e$ onto $\operatorname{diag}(g_{c'})E_0$ to define $Z_e$. This costs $o(1)$ in mean squared norm, since $j$ has marginal atoms $O(1/n)$. Thus (13) gives the last condition of (10), and the fibre dimension condition holds. For any projections $Q_c$ in (10),
$$
       \mathbb E\|Q_c U\|_X^2
       \le O(1)n^{-4}\sum_c\|Q_c\operatorname{diag}(g_c)L^c\|_{\rm Frob}^2
       \le O(1)l\,\mathcal C_{\rm op}(L)^2=o(1).
$$
Here the Frobenius norm is unnormalized. We used the occurrence atom bound, and the row multiplier is fixed on each block. This proves the remaining condition, contradicting §5 and establishing (12).

In the active subspace the support function of the convex hull of
$\{\Pi C:\mathcal C_*(C)\le M^\alpha\}$ and $\{\Pi L:\|L\|\le1\}$ is
$\max(M^\alpha\mathcal C_{\rm op}(L),\|L\|)$ at the test $L$, by singular-value duality and Cauchy across the blocks. Hence (12) and finite-dimensional separation give
$\|J-\Pi C\|\le\epsilon_n$ with $\mathcal C_*(C)\le\epsilon_n M^\alpha$, $\epsilon_n\to0$. Truncate each block at rank $\lceil M^{2\alpha}\rceil$ with cost at most $\epsilon_n$ before masking. Let $\alpha$ decrease sufficiently slowly to yield (2). The active array $w_h$ follows by multiplying by the fixed sign at each $c$ and adding a rank-one term per block.

For (3) the stated averaging contracts the normalized $L^2$ norm by Cauchy and at most $n$ occurrences per $b,i$. Let $C^{bc}$ denote the subblock indexed by $b$ at $c$. The projected array from $\Pi C$, after division by $n$ as a matrix at each $b$, has squared nuclear norm averaged over $b$ at most
$$
                  n^{-4}\sum_{b,c}\|C^{bc}\|_*^2
                 \le n^{-4}\sum_c\|C^c\|_*^2=\mathcal C_*(C)^2.
$$
The first bound uses Jensen over $c$ after row restriction, column injection and bounded column weights. For the second, expand $C^c$ in unit singular vectors. The restrictions of each right vector to the disjoint column blocks have squared norms summing to one, so use the triangle inequality in $\ell^2(b)$. Truncate at rank $\lceil M^\xi\rceil$ as in §3. These bounds are simultaneous over all the choices in (3). Interchanging $X,Z$ interchanges $a,c$ and keeps $b,s$ and both tests, giving the transposed assertion.


## 7. Coordinates and checks

[DATA] [Finite accounting checks](check_step_transfer.py) use the 192 boards of [local completion checks](check_local_completion.py), seeds 1157303 for the boards and 1157330 for the marks and tests. The checks include all four position marginals on 12,943 ordered marked pairs with inverse class weights, 68,778 defined moves, 768 Cauchy tests, 3,970 triangles and 116,750 signed pairings. A separate exact rational test on private fine indices checked 2,479 conditional coordinate expansions and 360 coarse costs for a two-coordinate feature with possibly singular covariance. The test verifies finite identities and bounds only. In particular it does not simulate the assumed positive-density asymptotic sequence or prove the removal and limiting steps.

[RELATED] p1157 [discrepancy products](../discrepancy-products.md) independently develops the coefficient descent here with an additional first-draw estimate. It obtains a product assertion for the projected matrices at $i=s$. That assertion and the unprojected block assertion (2) have different strengths. The next [support argument](angular-support.md) uses the product assertion.

