# A capped charge at the occupied sign

[JOINT PROOF, provisional] In [median tilts](median-tilts.md) both branches pay the absolute bias bound. Use [occupied probes (1)](occupied-probes.md) to pay a capped portion of one branch. The remaining cost has a different minimizing shift at each probe. Two overlapping activation tests on its tails bound a first and second moment together. All bounds below concern the original unmarked host.

## 1. Statement

Use the half regime, $N=o(n^3)$, $v_*=n/(1+N/n^2)$ and $K_+=o(1)$ at output $Y$. Use the full uniform triangle law with the three outer holes, $0\le w_\tau\le1$, $m_w(a,b,c)=\sum_{\tau\mapsto(a,b,c)}w_\tau$, $p=\mathbb E w_\tau$, and $\theta=\mathbb E[w_\tau\log^+m_w]/\log v_*$. Then
$$
 \boxed{\quad \mathbb E w_\tau Q_\tau
       \le .2936+.66(1-p)+2.967\sqrt{p\theta}+o(1).\quad}         \tag{1}
$$
In particular for every fixed $C>0$ and $0\le\beta$ with $2.967\sqrt\beta<1/3-.2936$,
$$
  \frac{\sum_\omega(m(\omega)-C v_*^\beta)_+}{\#\{\tau\}}
     \ \ge\ \frac{1/3-.2936-2.967\sqrt\beta}
                    {1.66-2.967\sqrt\beta}-o(1).                 \tag{2}
$$
For fixed cap this is at least $149/6225-o(1)$. After arbitrary deletion of at most a $\delta$ fraction, a positive proportion has **remaining** multiplicity greater than $C v_*^\beta$ whenever
$$
      0\le\delta<149/6225,\quad
      0\le\beta<
       \left(\frac{1/3-.2936-1.66\delta}{2.967(1-\delta)}\right)^2 .
                                                                    \tag{3}
$$
Examples include
$$
 \begin{array}{c|c}
       \delta&\beta\\ \hline
       0 & 1/5600\\
       .01 & 1/16200\\
       .02 & 1/200000\\
       .023 & 1/3500000
 \end{array}
$$
Consequently $M=O(v_*^{1/5600})$ in [centre split §1](../centre-split.md) suffices for $\liminf K_+>0$ in this regime. These conclusions require no supplementary spectral or product hypothesis. They do not reach deletion of one quarter or the missing-centre sign.

## 2. A shift chosen using two unequal costs

Use the light posterior laws of [median tilts §2](median-tilts.md). A message $u$ gives a conditional row law with maximum atom uniformly $o(1/R)$, $R=1+N/n^2$, and the averaged row law has atoms $O(1/n)$. For an independent uniform probe $z$ let $L=g(a,z)$ and $\nu=\mathbb E[L\mid u,z]$. Thus $\mathbb E_u\nu=o_{L^1(z)}(1)$ by the cut of $g$. Put
$$
         T=56/269,\qquad P=70/269,\qquad Q_0=250/269 .
$$
Choose $\xi_z\in[-1,1]$ minimizing
$$
 V_z=\mathbb E_{u\mid z}\big[(\nu-\xi_z)_+
                      +(\xi_z-\nu-T(1+\nu))_+\big].              \tag{4}
$$
Here $V_z$ denotes the minimum. It lies in $[0,1]$ by testing zero. We claim with $m=\mathbb E V_z$, $h=\mathbb E V_z^2$ that
$$
 \begin{split}
  h+B_0m&\le A_0+o(1),\qquad
          B_0=127735/36584,\quad A_0=22552101/9841096,\\
       \mathbb E|\nu-\xi_z|&\le .66+o(1).
 \end{split}                                                     \tag{5}
$$
These $m,h$ are probe moments only.

In each column take a top and a bottom set of equal mass $r=r_z\le1/2$. The top consists of $\nu>\xi_z$ and possibly part of the tie. The bottom consists of $(1+T)\nu+T<\xi_z$ and possibly part of that tie. Such choices exist by the one-sided derivatives of the convex objective. Equivalently minimize on the real line first, where a minimizer in the prescribed interval always exists. At $\xi_z=-1$ a shared tie can be split disjointly since the mass strictly above it cannot exceed the tie mass. At other shifts the tie sets are disjoint. Use auxiliary randomness independent of the row given the message and probe. Write
$$
    a_z=\mathbb E_u 1_{\rm top}\nu,\quad
    b_z=-\mathbb E_u 1_{\rm bottom}\nu,\quad
           V_z=a_z+(1+T)b_z-Tr_z .
$$
In this section write $a,b,r$ for these three column quantities in formulas with a probe average. The mean integral of $\nu$ on the middle in a column is $b-a+o_{L^1(z)}(1)$. We keep the actual middle integral in the square error below.

### 2.1. Two activation tests

For an event $U$ on messages and probes the positive activation inequality of [hidden centres (6)](hidden-centres.md) is
$$
 \tfrac12\big(\mathbb E 1_U(1+\nu)\big)^2
            +\mathbb E1_U\nu^2\le\Pr(U)+o(1).
$$
Use it on the top and the complement of the bottom. Set
$$
    u_0=1/2,\qquad v_0=1/5,\qquad k=7/10,\qquad l=9/10.
$$
Define $R_z$ as $(P+Q_0)$ times the column integral of $(\nu-u_0)^2$ over the top, plus $Q_0$ times the column integral of $(\nu-v_0)^2$ over the middle. Bound the first half-square in the activation inequality below by its tangent at $k$ for the top, and at $l$ for the complement of the bottom. Expand $\nu^2$ on the two classes keeping the square errors. The two affine expressions on the left after moving the event probability to the left are
$$
 \begin{split}
    &(k+2u_0)a+(k-u_0^2-1)r-k^2/2,\\
    &(2u_0-2v_0)a+(l+2v_0)b+
           (1-l-u_0^2+2v_0^2)r-(1-l+l^2/2+v_0^2).
 \end{split}
$$
The second uses $\mathbb E_u\nu=o_{L^1(z)}(1)$ for its affine terms. Multiplying by $P,Q_0$ and adding under the probe average gives exactly
$$
         m+\mathbb E_z R_z\le m_0+o(1),\qquad m_0=767/1345.       \tag{6}
$$
Also $V_z\le a+r$ since $b\le r$. The gap between the absolute deviation and the integrand in (4) costs at most $T(1+\nu)$ off the top and is zero on the top. Thus
$$
   \mathbb E|\nu-\xi_z|
        \le m+T(1-\mathbb E(r+a))+o(1)
        \le (1-T)m_0+T+o(1)<.66+o(1).
$$

### 2.2. Retaining the square errors

Rewrite $V_z=(2+T)a+(1+T)(b-a)-Tr$. Replacing the two integrals by $u_0 r,v_0(1-2r)$ gives an affine function with maximum $D_0=241/538$ on $[0,1/2]$. Cauchy applied to the two errors yields
$$
 V_z\le D_0+\sqrt{J_0 R_z}+o_{L^1(z)}(1),\qquad
 J_0=\max_{0\le r\le1/2}
 \left(\frac{(2+T)^2r}{P+Q_0}+\frac{(1+T)^2(1-2r)}{Q_0}\right)
              =88209/43040 .
$$
The integrated error is from the actual middle integral. Multiply by $V_z$ and bound $V_z\sqrt{J_0 R_z}\le eV_z^2+J_0R_z/(4e)$ for $e=3/20$. With $L_0=J_0/(4e)$, (6) gives
$$
             (1-e)h+(L_0-D_0)m\le L_0 m_0+o(1).
$$
This is (5).


## 3. Averaging the row costs

Use $D_a,D'_z\in[0,1]$ from [hidden centres (3)](hidden-centres.md), and $B(a,z)$ from [occupied probes](occupied-probes.md). Define
$$
 \begin{split}
   R_a^+&=\mathbb E_z(1+g(a,z))[-B(a,z)]_+,\\
   C_a&=\max_v\ \mathbb E_z v(z)(D_a+D'_z)/2,\qquad
       0\le v\le1,\quad \mathbb E_z(v^2+B_0v)\le A_0 .
 \end{split}
$$
In this section $a$ always denotes the outer row. We have
$$
                \mathbb E_a(C_a+T R_a^+)\le .2936+o(1).          \tag{7}
$$
Indeed the $R_a^+$ average is at most $.05178+o(1)$ by occupied probes (1). Choose maximizing rows $v(a,z)$ and use $m,h$ for their global first two moments, so $h+B_0m\le A_0$. Apply [marked medians (7)](marked-medians.md) on each part using the mean weight at its first vertex, with second factor constant. Thus the average of $C_a$ is at most the maximum, over signs $\alpha(a),\beta(z)$ of means $b,d$, of
$$
   \tfrac14\mathbb E_{a,z} v(a,z)(2-b\alpha(a)-d\beta(z))+o(1).
$$
The axes are independent in this expression. The mean of $(2-b\alpha-d\beta)/2$ is $r=1-(b^2+d^2)/2$, and its variance is at most $r(1-r)/2$ by concavity of $x(1-x)$. Cauchy and maximization in $r$ bound the cost by
$$
      \tfrac12\left(mr+\sqrt{(h-m^2)r(1-r)/2}\right)
              \le \tfrac14\left(m+\sqrt{(m^2+h)/2}\right).
$$
For $d_0=4(.2936-.05178T)>1$ we have
$$
      2d_0^2-A_0-(B_0-4d_0)^2/4>.0009.
$$
Completing the square gives $2(d_0-m)^2\ge m^2+A_0-B_0m$ for all $m$. This proves (7). In particular we did not multiply a separate per-bin probe maximum by the global mean of $D_a$.

## 4. Paying only a bounded weight at the occupied sign

Take $p_a,S_a,\theta_a$ in the original row law as in [median tilts §1](median-tilts.md). We claim
$$
 \mathbb E_a\left[S_a-C_a-T R_a^+-.66(1-p_a)
                  -2.967\sqrt{p_a\theta_a}\right]_+=o(1).        \tag{8}
$$
Suppose a fixed positive mass of rows violates the pointwise upper bound by fixed $\epsilon>0$. Use the reduction of median tilts §4. Discard negligible small rows, then bin $p_a,\theta_a/p_a,D_a,C_a,R_a^+$ with small fixed mesh on the violating rows, where $p_a$ stays bounded below and $\theta_a/p_a$ bounded above. In some positive-mass bin
$$
 \frac{S_a}{p_a}>
  \frac{C^++T R^++ .66(1-p^-)}{p^-}
               +2.967\sqrt\Theta+\epsilon/2,                     \tag{9}
$$
where the superscripts are the corresponding bin endpoints and $\Theta$ is the upper endpoint of $\theta_a/p_a$. The notation $R^+$ in (9) is the upper endpoint of the row statistic $R_a^+$. The mesh may depend on the violation.

Under the law of occurrences in that bin proportional to $w_\tau$ the channel $a\to (b,c)$ has mutual information at most $\Theta\log v_*+O(1)$ by the weighted outer density as in median tilts §4. Apply [posterior probes (3)–(5)](../posterior-probes.md) with $0<\alpha<1$, threshold $v_*^\alpha$, penalty $\gamma>\Theta/\alpha$, heavy tolerance $\eta>0$ and bonus exceeding $\gamma\log(2)/\eta$. Condition on an unrewarded message and light row, an event of positive lower probability. The resulting law satisfies the atom hypotheses of §2. The conditional terminal and triangle laws at fixed row are unchanged by this conditioning. In particular (9) holds throughout. The original posterior at each unrewarded message has the entropy contraction factor $\gamma$ for every tilt.

Choose $\xi_z$ by (4) for this light law. Use $Y,L$ of occupied probes, and write $\bar y(a,z)$ for the mean of $Y$ under the **weighted conditional row**. With the full-list baseline $B$, the sign comparison and [median tilts (7)](median-tilts.md) before taking absolute values give
$$
        L\bar y(a,z)\ \ge\ \frac{B(a,z)-(1-p_a)}{p_a}
                          -\operatorname{err}(a,z).              \tag{10}
$$
The nonnegative error has vanishing integrated mean. In fact the removed baseline is bounded above by $\mathbb E[2\chi(1-w_\tau)\mid a,z]=1-p_a+o_{L^1}(1)$ by the cut of $H$ and the middle-label load. The sign comparison errors transfer by bounded domination. Also $\mathbb E\xi_zY=o(1)$ by the same cut at fixed $b$ as in median tilts §4, since the current $(b,c)$ atoms are $O(1/n^2)$.

Write $s=\operatorname{sign}(\nu-\xi_z)$ with positive tie, $p_-=(1-s\nu)/2$, $y_j=\mathbb E[Y\mid L=j,u,z]$. For $\min(p_-,1-p_-)\ge\lambda$ use
$$
 \mathbb E[(L-\xi_z)Y\mid u,z]=
  (\nu-\xi_z)y_{-s}+s(1-s\xi_z)(1-p_-)(y_s-y_{-s}).              \tag{11}
$$
In the first term (10) charges the omission by at most
$.66(1-p^-)/p^-+o(1)$ using (5). For $\nu\ge\xi_z$ bound the baseline cost using $|B|\le(D_a+D'_z)/2$ up to vanishing integrated error. For $\nu<\xi_z$ the opposite branch is $L=+1$. Charge the portion
$$
                  \min\{\xi_z-\nu,\ T(1+\nu)\}
$$
of its coefficient to $[-B]_+$. Since the branch probability is $(1+\nu)/2$, this costs in mean at most
$$
       \frac{2T}{p^-}\mathbb E 1_{\{L=+1\}}[-B(a,z)]_+
            \le T R^+/p^- .
$$
Here the probe is still uniform independent of the light row. Binning $R_a^+$ **before** the optimizer is essential for this estimate. Use the same absolute majorant for the remaining coefficient $(\xi_z-\nu-T(1+\nu))_+$. All the absolute charges thus have total at most
$$
           (p^-)^{-1}\mathbb E_z V_z(D^++D'_z)/2+o(1)
                \le (C^++O(\text{mesh}))/p^-+o(1).
$$
Indeed compare with any one row in the bin and shrink $V$ by a factor $1-o(1)$ if necessary for the moment constraint, using (5). The cutoff can be removed in all nonnegative upper bounds. The integrated conditional errors at fixed cutoff cost at most a constant times $1/\lambda$ before taking the order limit.

For the second term use the complementary tilt in [median tilts §§3–4](median-tilts.md). The same proof applies with the new shift. The only changed input for the scalar estimate is
$$
 k_*=(1-s\xi_z)(1+s\nu)/2,\qquad
 \mathbb E k_*=(1+\mathbb E|\nu-\xi_z|-\mathbb E\xi_z\nu)/2
                     \le .83+o(1).
$$
Indeed $s(\nu-\xi_z)\ge0$ ensures $(1-\nu^2)/2\le k_*\le1+|\nu|$, and $\mathbb E\xi_z\nu=o(1)$ by the column cut. The convex residual used there is unchanged. With $c_*<1.65727$ from that note, twice the new integral is bounded by
$$
      2(716681/500000+.03c_*)<2.967 .
$$
For clarity this argument changes only the branch chosen for the tilt, with the original posterior heavy mass fixed and the light branch probability changed to its complement, perturbed near a tie as there. The tilt density is at most $1/\lambda$ on the cutoff. The terminal activation remains $1/2+o_{L^1}(1)$ by the cut of $H$ and bounded middle-label atoms in every retained row. Output divergence pays the squared change of mean divided by four up to integrated error. Thus the integrated second term costs at most $2.967\sqrt{\gamma/(1-\eta)}$ in the iterated limit of that note. Outside the cutoff the left side in (11) costs at most $4(7\lambda+o(1))$ by [hidden centres (7)](hidden-centres.md). Sending $\lambda,\eta$ down to zero, $\gamma$ down to $\Theta/\alpha$ and $\alpha$ up to one contradicts (9) with mesh sufficiently small. This proves (8).

Combine (7) and (8) with Cauchy to obtain (1). For (2) put $w_\tau=\min(1,Cv_*^\beta/m(\omega))$. The occupied cycle lower bound gives $\mathbb E w_\tau Q_\tau\ge1/3-(1-p)-o(1)$ since $Q_\tau\le1+o(1)$ in mean positive excess. Now $\theta\le p(\beta+o(1))$, so rearranging (1) gives (2). Every deletion reduces the numerator there by at most one. This proves (3). For the second moment assertion, take an exponent strictly between $1/5600$ and the upper bound in (3) at $\delta=0$, and apply the positive tail on a hypothetical subsequence with $K_+\to0$.


## 5. Checks

[DATA] [Rational checks](check_asymmetric_shifts.py), seed 1157424, give scalar slack $47273618780567/52280822500000000$ in §3 and check all four entries of (3). The 368 column laws include all ordered five-tuples of ternary biases, 103 boundary shifts and 341 nonempty middles with both tails present. The code checks the shifted objective, the two tangent expansions with the column means retained, the residual charge, 2,619 branch terms and 4,816 pairs of cuts including 4,688 within the moment bound. An initial zero-cost column was evaluated with floating division. Explicit rational initialization and a type check correct that test. The posterior optimizer and asymptotic transfer remain hand arguments.

