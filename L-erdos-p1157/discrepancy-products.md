# Products of discrepancy counts at the multiplicity scale

[JOINT CONSEQUENCE, provisional hand proof] The targeted step test and the return to a marked set are due to the parallel Ramsey thread, [step transfer §§1–4](ramsey/step-transfer.md). We combine these with [weighted descent §§2–5](weighted-descent.md) and [filtered descent §3](filtered-descent.md). We allow multiplication by a bounded matrix which itself admits low-rank approximations in mean square. This needs an extra estimate on the **conditional average of the absolute values** in the first draw. In particular it avoids treating the number of joint output tuples as polynomial in the maximum multiplicity.

## 1. Statement

Use the half regime and the notation of [weighted descent (1)](weighted-descent.md). Thus $E$ is partial Latin with $(1/2+o(1))n^2$ edges and $N=o(n^3)$ four-edge sets on at most seven vertices. Take any list of distinct triangles
$$
       (a,s,t),(x,b,t),(x,s,c),\qquad F(a,b)=G(a,c)=H(b,c)=0.
$$
Write $h=(a,b)$, $P_b p=z$ on the matching at $b$ with domain $A_b$, $w_h(p)=g(a,P_b p)$ there, and $g_c(p)=g(p,c)$, with $g=2G-1$. Put
$$
 U_\tau=\{p\in A_b:g_c(p)\ne w_h(p)\},\qquad
 n^{-4}\sum_\tau\sum_{p\in U_\tau}(F(p,s)+H(s,P_b p))=o(1).       \tag{1}
$$
The second formula is the hypothesis on the list. Write $M\to\infty$ for any upper bound on its own multiplicities at fixed $(a,b,c)$, with $M\le n$. For arbitrary real $|\theta_\tau|\le1$ let
$$
     W_b(p,s)=n^{-1}\sum_{\tau:\ b,s\ \mathrm{fixed}}
                                      \theta_\tau 1_{U_\tau}(p).
$$
The unweighted version is denoted by $W_b^0$. Use full probability normalization. Say a uniformly bounded family $Y_b$ admits approximation at scale $M$ if
$$
 \forall\xi>0,\qquad
     \mathbb E_b\sum_{j>\lceil M^\xi\rceil}\sigma_j(Y_b/n)^2=o(1).
                                                                    \tag{2}
$$
Equivalently it admits approximations of rank $M^{o(1)}$ per $b$ at vanishing common $L^2$ error, by diagonal choice and best rank approximation. This definition also applies to a single matrix repeated at each $b$.

**Product assertion.** If $Y_b$ admits (2), then so does the entrywise product
$$
                             Y_b W_b .                             \tag{3}
$$
Both orientations are allowed, with the testing rows replaced by the testing symbols in the other one. In particular $W_b^0$ itself works, with no passage to a subsequence and no mass restriction. Zeroing its entries on the two error events in (1) costs $o(1)$ in squared norm. This gives the full-sequence version of [weighted descent (13)](weighted-descent.md). Only the intermediate filter in §2 below is extracted on a further subsequence.

The assertion is special to these multipliers. Entrywise products of two unbounded approximants need not have their errors controlled by the individual $L^2$ errors.

## 2. A filter meeting a prescribed signed charge

Suppose (3) fails. Rescale to $|Y_b|\le1$. On a subsequence there are real $L_b$ supported on the rows $A_b$, with
$$
    \mathbb E_{b,p,s} L_b(p,s)^2\le1,\qquad
    \max_b\|L_b/n\|_{\rm op}\le M^{-\alpha},\qquad
    \mathbb E_{b,p,s} L_b Y_b W_b\ge\eta>0                        \tag{4}
$$
for some fixed $\alpha>0$. Indeed use the singular residual after rank $\lceil M^{2\alpha}\rceil$ of $Y_b W_b$ for a failing exponent $2\alpha$.

Put $B(p,s)=\mathbb E_b L_b(p,s)Y_b(p,s)W_b(p,s)$, of norm at most one in $L^2$. A step-approximable array here means approximable to each fixed tolerance in normalized $L^2$ by block constants on a bounded number of row and column classes. Use [step transfer (4)](ramsey/step-transfer.md) to choose such a $P_B$ of norm at most one with $\|B-P_B\|_\square=o(1)$ after extraction. We will only pair the latter difference against **bounded** step-approximable tests. These pairings vanish by first using a fixed step approximation, then Cauchy. By (4) and Cauchy there is a step-approximable set $E_0=\{P_B>\eta_0\}$ of density bounded below with $\eta_0>0$. For instance take a continuity point of a subsequential limit of the value laws in $(\eta/4,\eta/2)$. The threshold sets then have step approximations by discarding a small neighbourhood of that level. We have
$$
     \liminf\langle1_{E_0},B\rangle>0,\qquad
     \liminf\langle1_{E_0},\mathbb E_b W_b^0\rangle>0
$$
by $|W_b|^2\le W_b^0$ and (4).

Choose once a positive exponent $\zeta$ as small as required in §4, depending only on $\alpha$. On a further subsequence there exists $0\le T(p,s)\le 1-F(p,s)$ satisfying (2) as a single matrix **at this prescribed exponent only** and $\liminf\langle1_{E_0},T\rangle>0$. Here are details of the quantifiers. Retain a positive mass of triangles each having $\gg n$ tests $p\in U_\tau$ with $(p,s)\in E_0$, and retain dense lists at holes as in weighted descent §1. In its §3 minimize the deficit on **all** discrepancies with $(1_{E_0}-L)_+$ in place of $(1-L)_+$. In (4) of that note use $U_\tau\cap (E_0)_s$, allowed by the same lower tail. The lower bound in §3 there holds since
$$
      L(q_{hs})_+\ge 1_{E_0}(q_{hs})_+-(1_{E_0}-L)_+
$$
and negative parts of $q_{hs}$ have vanishing $L^2$ norm. Thus (6) there is impossible at any fixed positive exponent, on any subsequence. No uniform mass as the exponent decreases is required. Take the exponent in weighted descent §3 smaller than $\zeta/8$. The failure of its (6) yields a further subsequence and diverging norm budgets increasing as slowly as needed, with the targeted deficits bounded below. Its §5 minimax now gives a weight of positive mass on $E_0$. Average over $b$ and truncate by the nuclear norm estimate there, rescaling to $[0,1]$ and zeroing the $F=1$ errors. This gives the claimed rank at the fixed exponent. We do not make a second extraction to change the exponent.

Let $A$ be the average of restricted transposes along the symbol matchings as in [rotation weights §1](rotation-weights.md). Set
$$
                      D=1_{E_0} F A T.
$$
By [step transfer (6)](ramsey/step-transfer.md) the return to $E_0$ has positive mass. Restricting $AT$ to $F=1$ loses $o(1)$ by the angular flip since $T$ vanishes there. Thus $D$ has positive lower-limit mass. It is in $[0,1]$, and is approximable to $o(1)$ in $L^2$ at rank $\le M^{2\zeta}$ for large $n$. Indeed the transposes and averaging cost at most $O(M^{\zeta/2})$ in normalized nuclear norm on the approximant. Truncate at rank $\lceil M^{3\zeta/2}\rceil$, then multiply by a slowly improving rectangular step indicator of $E_0$ of complexity $M^{o(1)}$. This last error is tested on the bounded $AT$.

Use (4) of step transfer again to get a step-approximable $P\in[0,1]$ with $\|D-P\|_\square=o(1)$. Then
$$
             \liminf\langle B,P\rangle>0 .                         \tag{5}
$$
In detail $\langle B,P\rangle=\langle P_B,P\rangle+o(1)
=\langle P_B,D\rangle+o(1)\ge\eta_0\mathbb E D-o(1)$. In the second replacement the test $P_B$ may be unbounded. Approximate it by the block averages at fixed accuracy. A block of area below $\epsilon$ contributes at most $\sqrt\epsilon$ by Cauchy against $P-D$, and larger blocks have bounded coefficient at that fixed partition size and fixed $\epsilon$. This justifies the replacement in the indicated order.

## 3. Averaging the first draw before bounding the approximation error

Let $Y'_b$ be a truncated singular expansion of $Y_b$ retaining normalized singular values at least $1/K$, for some $K=M^{o(1)}$ tending to infinity. We may choose $K$ so the common $L^2$ error vanishes. Indeed start from an approximating rank $r=M^{o(1)}$ and take $K$ with $r/K^2=o(1)$. Two finite estimates are useful:
$$
 \mathbb E_s |Y'_b(p,s)|^2\le 1,\qquad
 \|(L_b\circ Y'_b)/n\|_{\rm op}\le K\|L_b/n\|_{\rm op}.           \tag{6}
$$
The first holds by projection on the other axis, and likewise for column norms. For the second write $Y'_b(p,s)=\sum_i\lambda_i u_i(p)v_i(s)$ with probability-orthonormal vectors. The squared lengths of $(\sqrt{\lambda_i}u_i(p))_i$ and $(\sqrt{\lambda_i}v_i(s))_i$ are at most $K$ by the row and column estimates and $\lambda_i\ge1/K$. Expand a bilinear test against $L_b$ and use Cauchy over $i$. In particular $|Y'_b|\le K$.

For a triangle $\tau=(h,s)$ define
$$
      U^0_\tau=-\theta_\tau (L_b)_s(Y_b)_s g_c,\qquad
      U'_\tau=-\theta_\tau (L_b)_s(Y'_b)_s g_c.
$$
They vanish outside $A_b$. From (5) and $2\,1_{U_\tau}=1-g_cw_h$ there, we get
$$
             \liminf n^{-3}\sum_\tau
                          \langle U^0_\tau,w_h P_s\rangle>0.        \tag{7}
$$
Indeed the constant term in this expansion pairs $L_b\circ Y_b$ with $P$ times a bounded function of $b,s$. Replacing $Y_b$ by $Y'_b$ costs $o(1)$ by Cauchy. Approximate $P$ to any fixed precision by bounded steps. The error against $L_b\circ Y_b$ is controlled using the **original** bounded $Y_b$. Each fixed step pairing after replacement tends to zero by (6).

Keep a positive mass of triangles where the summand in (7) exceeds $2\lambda>0$ and $\|(L_b)_s\|_2\le C$ for a fixed $C$. This uses the squared norm bound in (4) and at most $n$ occurrences per $b,s$. Keep a further positive mass whose $P_s$ have pairwise $L^2$ distances at most $\lambda/C$, using a step approximation of fixed sufficiently small error, deleting the poorly approximated columns and then choosing one column class. This deletion is possible since at most $n^2$ occurrences use any $s$. Retain dense lists at a positive density of holes, and sample uniformly first such a hole and then a retained entry. Use $d=\tau$ as full draw and $c=c(d)$ as coarse label. At each hole the draw is uniform on $\gg n$ distinct labels $s$. Write $d'$ for an independent second draw there with label $j$ and output $c'$.

For **any** $0\le w=w(h,d,d')\le1$,
$$
          \mathbb E w\langle U^0_d,D_j g_{c'}\rangle
                                  \ge\lambda\,\mathbb E w-o(1).   \tag{8}
$$
Indeed replace $g_{c'}$ by $w_h$ on the tested entries by (1), $0\le D\le F$, Cauchy and the $O(n^{-3})$ marginal atoms of the second triangle. At each first draw the $j$ weights, extended by zero, have bounded density in the uniform measure. The cut estimate on $D-P$ therefore permits replacement by $P_j$ against $U^0_d w_h$, truncating this last vector at any large fixed constant using its norm at most $C$. Now use (7) on the retained entries and the common column class.

Let $E_1$ be the column space of the rank $\le M^{2\zeta}$ approximant to $D$ and define
$$
       Z_{d'}=g_{c'}\,\operatorname{proj}_{E_1}D_j .
$$
These are unit-ball vectors with span dimension at most $M^{2\zeta}$ inside each coarse label. We claim
$$
        \mathbb E w\langle U'_d,Z_{d'}\rangle
                              \ge\lambda\,\mathbb E w-o(1).       \tag{9}
$$
First replace $U^0$ by $U'$ against the **bounded** $D_j g_{c'}$. The cost is at most a constant times $\|L\|_2\|Y-Y'\|_2=o(1)$ by the first triangle atoms. For a first vector with absolute values taken coordinatewise, (6) gives
$$
 \begin{split}
 \mathbb E_h\|\mathbb E_{d\mid h}|U'_d|\|_2^2
   &\le C_1\mathbb E_{h,p}
            \big(\mathbb E_{s\in Y}|L_b(p,s)Y'_b(p,s)|\big)^2\\
   &\le C_1\mathbb E_{h,p,s}|L_b(p,s)|^2=O(1).                   \tag{10}
 \end{split}
$$
Here $C_1$ depends on the retained densities, and $b$ has atoms $O(1/n)$. By conditional independence the remaining loss is at most
$$
   \mathbb E_h \left\langle\mathbb E_{d\mid h}|U'_d|,
              \mathbb E_{d'\mid h}|D_j-\operatorname{proj}_{E_1}D_j|\right\rangle
                       =o(1)
$$
by (10), Cauchy, Jensen and the $j$ marginal. This proves (9). In particular we do not multiply a merely vanishing error by $K$.

## 4. A fixed number of reductions

We give the rank accounting for (9). Decrease $\alpha$ to at most $1/2$ if necessary, let $l=\lfloor M^\alpha\rfloor$, and choose an integer $J>8/\alpha+4$. It suffices to take
$$
                    2^{J+2}\zeta<\alpha/16 .
$$
Write $r_0=1$, $r_{i+1}=r_i^2\lceil M^{2\zeta}\rceil$. For large $n$ all $r_i$ up to $J$ are at most $M^{\alpha/16}$. Let $k_0=\lceil M^2\rceil$, $k_{i+1}=\lceil k_i/\sqrt l\rceil$ until reaching one, within $J$ steps. The final rounding follows from $k_i\le k_0 l^{-i/2}+(1-l^{-1/2})^{-1}$.

Let $\pi$ be the marginal law of the full draw $d$. For every unit-ball feature $X_d$ of span dimension at most $r_{J-i}$ within each $c$, the assertion at $k_i$ is approximation
$$
       \mathbb E_{d\mid h} X_d=\sum_e\pi(e) A(h,e)X_e+o_{L^2(h)}(1),
       \qquad \mathbb E_h\sum_e\pi(e) A(h,e)^2\le k_i .            \tag{11}
$$
At $i=0$ this holds exactly. Write $\pi_h(c)$ and $\pi(c)$ for the conditional and marginal coarse laws. On each $c$ expand the scalar components of $X$ in an orthonormal basis of their span in $L^2(\pi(\cdot\mid c))$. For each basis function $\phi$ on that fibre use the coefficient
$\pi_h(c)\mathbb E[\phi(d)\mid h,c]/\pi(c)$ multiplying $\phi(e)$ in $A(h,e)$ for $c(e)=c$. Omit null events. The contribution to the cost for that basis function is bounded by
$$
       \frac{\sup_h\pi_h(c)}{\pi(c)}
           \mathbb E_h\pi_h(c)\mathbb E[\phi^2\mid h,c]
                    =\sup_h\pi_h(c)\le C_2 M/n.
$$
Here we used the maximum **own** multiplicity and the dense lists. Summing costs at most $C_2 M r_J\le k_0$.

Assume (11) at $k=k_i$. For a unit-ball feature $Y_d^*$ of dimension at most $r=r_{J-i-1}$ within each label, let $\Sigma=\mathbb E_\pi Y_d^*\otimes Y_d^*$ be its second moment operator. Suppose $\|\Sigma\|_{\rm op}\le1/k'$ where $k'=k_{i+1}$. In (9) use $w=\langle Y_d^*,Y_{d'}^*\rangle^2$. If the conditional mean of $Y^*$ has $L^2(h)$ norm bounded below on a subsequence then $\mathbb E w$ is bounded below by the fourth power of that norm. We show the left hand side vanishes.

Let $Q_c$ project onto the span of $Y^*$ at $c$ and set
$$
     V_c=\mathbb E_{e\sim\pi}\|Q_cY_e^*\|^4 Z_e\otimes Z_e,
        \qquad \operatorname{tr}V_c\le\operatorname{tr}(Q_c\Sigma)
                                         \le r/k'.
$$
Project $U'_d$ off the leading $l$ directions of $V_{c(d)}$, giving $U''_d$. The loss in mean squared norm of the removed part is
$$
     \mathbb E\|U'_d-U''_d\|^2=O(l K^2 M^{-2\alpha})=o(1).
$$
Indeed $(b,c,s)$ has atoms $O(n^{-3})$ and, at fixed $b,c$, the multiplier $g_c$ is fixed. Apply (6) and the rank bound $l$. This also shows that
$$
      \big\|\mathbb E_{d\mid h} U''_d\otimes Y_d^*\otimes Y_d^*
                  \big\|_{L^2(h)}=O(1).
$$
For $U'$ this is (10), since at every $p$ the tensor norm is bounded by the conditional mean of $|U'_d(p)|$. The removed part costs $o(1)$ by Jensen.

Now apply (11) to $X_e=Z_e\otimes Y_e^*\otimes Y_e^*$ against this last conditional tensor. Its approximation error costs $o(1)$ by the displayed bound. The substituted pairing is at most in absolute value
$$
 \sqrt{k\mathbb E_d\langle U''_d,V_{c(d)}U''_d\rangle}
     \le O(K)\sqrt{kr/(k'l)}=o(1),
$$
by Cauchy, $\|U'_d\|\le CK$ and $k/k'\le\sqrt l$. This proves that the conditional mean of every such $Y^*$ vanishes in $L^2(h)$. Project a general feature at the next dimension budget off its top $k'$ moment directions to treat the residual, and use the global orthonormal expansion for the retained directions, of cost at most $k'$ by Jensen as in [weighted descent §4](weighted-descent.md). This proves (11) at the next budget. The implication when $k'=1$ applied to the constant feature is impossible. This finishes the proof of (3).

## 5. Retaining the output and taking several copies

A stronger conclusion holds **before averaging in the output $c$**. At a fixed $b,c$ write $J_{bc}(p,s)=1_{U_\tau}(p)$ on the unique triangle at $b,c,s$, and zero on absent columns. We use (2) also for families with other parameters, always averaging with full denominators. If $Y_b$ satisfies (2) and is uniformly bounded, then
$$
          \mathbb E_{b,c}\sum_{j>\lceil M^\xi\rceil}
                  \sigma_j\big((Y_b\circ J_{bc})/n\big)^2=o(1)
                        \qquad(\xi>0).                            \tag{12}
$$
Arbitrary bounded weights on the individual triangles are allowed. For $Y=1$ the result follows also from [step transfer (2)](ramsey/step-transfer.md) by restricting its per-output approximation to $b$.

Here are all changes to the proof. Start from the residual $L_{bc}$ in (4) for the asserted family, using the full $b,c,p,s$ norm. On the charge in §2 use
$$
 B(p,s)=\mathbb E_{b,c} L_{bc}(p,s)Y_b(p,s)\theta_{\tau(b,c,s)}J_{bc}(p,s)
$$
with undefined terms zero. The same set bound holds by Cauchy with $\mathbb E_{b,c}J_{bc}=\mathbb E_b W_b^0$, so §2 goes through. All $L_b$ in §§3–4 become $L_{bc}$ at the corresponding triangle. For (6) and (7), the resulting $L_{bc}\circ Y'_b$ has the required operator bound separately at each $b,c$, and the constant term has just an additional column weight at that fixed pair. The first draw replacement costs $o(1)$ as before by the $(b,c,s)$ atom bound. For (10) the new estimate is
$$
 \mathbb E_h\|\mathbb E_{d\mid h}|U'_d|\|_2^2
  \le C_3 \mathbb E_{h,p}\mathbb E_{s\mid h}
                |L_{b,c_h(s)}(p,s)|^2
  \le C_4 .
$$
Indeed use Cauchy in $s$ at a fixed $h,p$ and the uniform row bound for $Y'_b$ over all $s$ with the bounded change of density. The last inequality uses the same three-index atom bound. The projection at $c$ in §4 still sees the entire $s$ axis at fixed $b,c$ after dropping restrictions in a sum of squares. Also $\mathbb E\|U'\|^2=O(K^2)$. This proves (12).

There is a second version. If $Y_{bc}$ satisfies (2) with the average over $b,c$, then
$$
                 \mathbb E_c Y_{bc}\circ J_{bc}
                   \quad\text{satisfies (2) over }b .             \tag{13}
$$
Here $L_b$ is common to the outputs. The proof uses the same truncation at each $b,c$. In the preceding Cauchy estimate, the $L_b$ factor is now bounded in mean square over $s$ by the full row mean square times a constant independent of $a$. At fixed $b,p$, the integral of the other factor over $a,s$ in the full denominator is bounded by
$$
      n^{-2}\sum_{a,s:\ \tau(a,b,s)\ \mathrm{exists}}
                    |Y'_{b,c_{ab}(s)}(p,s)|^2
          \le n^{-2}\sum_{c,s}|Y'_{bc}(p,s)|^2\le1 .
$$
The sampling densities on $a,b,s$ are bounded. This proves (10) in this version. All the remaining estimates use the operator bound at $b,c$ or the full marginals as above. These arguments require one of the two matrices in the dual pairing to be independent of the output. We do not infer (12) with arbitrary $Y_{bc}$ from (13).

One application of (12) is that for each fixed $j$, the whole family
$$
          Y_b(p,s)\prod_{i=1}^j J_{b c_i}(p,s)                    \tag{14}
$$
admits (2) with the average over $b,c_1,\ldots,c_j$. The output choices have the full product measure. To iterate, treat the preceding outputs as auxiliary indices and apply (12) to the last output. Here and below passing through an average of auxiliary indices is justified as follows. If the asserted output fails at some fixed exponent, a set of auxiliary values of positive probability has a fixed positive tail there. On a subsequence choose one of those values at each order for which the input tails vanish at all fixed exponents, by Markov first at $1,1/2,\ldots,1/l$ and then by slow diagonal choice in $l$. This contradicts the single-family assertion. No uniformity at one prescribed sparse set of output tuples is implied. The factors in (14) can even use different lists under (1), with the same upper bound and the same two free axes. In particular at the common $b$ one may use both output orientations after reindexing from the symbol coordinate by $P_b$.

## 6. Powers, rotations and a spectral consequence

[Angular support](ramsey/angular-support.md) applies the following closure rules to extract the least asymptotically invariant support on a subsequence and to bound the joint spectral energy of the two incident signs.

For a single matrix, call a uniformly bounded family a multiplier if entrywise multiplication by it preserves (2) for every bounded input satisfying (2), also after subsequence restriction. The same definition applies to a matrix at each $b$ with averaged norms. Such multipliers are closed under sums, products and continuous functions on a common compact range. The last assertion follows by polynomial approximation and then best rank approximation at each fixed tolerance, allowing a slightly smaller exponent for a finite sum. More generally one may use uniformly bounded approximations in normalized $L^2$ by multipliers to every fixed accuracy. In these arguments the final input in the definition is bounded, so the error after multiplication remains small.

In particular (3) gives all fixed powers of $W_b$ at scale $M$. Also $\bar W=\mathbb E_b W_b$ is a single-matrix multiplier. Indeed for any bounded approximable $Y$, take $Y_b=Y$ in (3) and average the resulting approximants. Their normalized nuclear norm after averaging is at most $M^{o(1)}$ by Jensen and the rank bound. Truncate at a slightly larger rank using the squared tail estimate by the square of the nuclear norm divided by rank. These facts apply unchanged to uniformly chosen convex combinations of a sequence of single-matrix multipliers if each choice of a summand has the property uniformly. One can choose the worst summand at the smaller fixed exponent before averaging.

For any moving partial transpose $T_t$ from [rotation weights §1](rotation-weights.md), $Y\cdot T_t X=T_t((T_tY)\cdot X)$ on the full square with zero padding. Restriction, transposition and injective relabelling preserve ranks and contract normalized Frobenius norms. Thus $T_t$ maps multipliers to multipliers, as does the average $A$ by the preceding argument. This proves at scale $M$ the fixed-power assertion for the moved weight in [unweighted shadows §2](unweighted-shadows.md), with arbitrary lists under (1). For example, if
$$
       \lim_{\epsilon\downarrow0}\limsup_n
           \Pr\{F=1,\ A\bar W^0\le\epsilon\}=0,                   \tag{15}
$$
then $F$ itself is a multiplier. Indeed $A\bar W^0$ vanishes on $F=0$ up to $o(1)$ in mean by (1) and the angular flip. Use $1-(1-u)^j$ at that weight and let the fixed integer $j$ grow after $n$. Condition (15) is additional.

There is a localized consequence under (1) with positive discrepancy mass. Use the unweighted list, and suppose $\mathbb E\bar W^0\ge\delta>0$. At each $b$ write
$$
                V_b=\psi(W_b^0)
$$
for any fixed continuous $\psi:[0,1]\to[0,1]$ with $\psi(0)=0$. Then $\|V_b(F+H_b)\|_2=o(1)$ in the averaged norms, with $H_b(p,s)=H(s,P_b p)$ on active rows, and $V_b$ is a multiplier. In particular, with $J_b$ one of the bounded tests in [weighted descent §7](weighted-descent.md) satisfying $J_b=1$ at the double zero, one has
$$
    \liminf_n\mathbb E_b B_{J_b}(M^\xi)
       \ \ge\ \lim_{\epsilon\downarrow0}\liminf_n
          \Pr_{b,p,s}(W_b^0(p,s)\ge\epsilon)\ \ge\ \delta         \tag{16}
$$
for every $\xi>0$, provided the tests retain all columns used in the list. To see it, take $\psi(u)=\min(1,u/\epsilon)$. Then $\langle V,J\rangle=\mathbb E V+o(1)$ and $\|V\|_2^2\le\mathbb E V$. Project onto column spaces of the approximants to $V_b$ at rank $\lceil M^\xi\rceil$. Cauchy gives (16) for each fixed threshold and then in the limit. The same argument for the single matrix $\bar W^0$ estimates the corresponding restricted adjacent sign head by its support density. A full-measure conclusion on the real cells, or on all label pairs, is not asserted.

[Local discrepancy](local-discrepancy.md) gives simultaneous positive lower bounds on every positive-area rectangle under the additional assumptions of its §4.

## 7. Checks

[DATA] [Finite checks](code/check_codex_discrepancy_products.py) tested 100 singular truncations, including 58 overshoots, 2,320 row and column estimates, 580 conditional tensor contractions before and after projection, 17,148 ordered pairs of draws, 100 projection costs and 384 finite rank schedules. For §5 they also tested 95 row estimates in each version and 120 projection estimates with the two Latin keys. These checks cover finite inequalities and normalizations. They do not prove the asymptotic statements.
