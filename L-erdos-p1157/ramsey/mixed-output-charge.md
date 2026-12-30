# Keeping the unequal-type discrepancy in the two matching orientations

[JOINT PROOF, provisional hand proof] We refine [positive outputs §§4,6](positive-outputs.md). Work at half density with $N=O(n^2)$ and $K_-^Y=o(1)$ unless indicated. Use the same triangle $\tau=((a,s,t),(r,b,t),(r,s,c))$ with missing outer pairs and tip $\omega=(a,b,c)$. All expectations on occurrences use the full unmarked list. A probe $p\in A_b$ has bits $I=F(p,s),J=H(s,P_b p)$ and sign $W=g(p,c)g(a,P_b p)$. Define
$$
 \begin{split}
 z_\tau&=n^{-1}|\{p\in A_b: W=+1,\ I=J=0\}|,\\
 r_\tau&=n^{-1}|\{p\in A_b: W=-1,\ I\ne J\}|,\qquad
 h_\tau=n^{-1}|\{p\in A_b:W=+1\}|,\\
 D&=d_{bs},\quad y(x)=(1+x)/8,\quad e_Y=\mathbb E_{b,s}d_{bs}^2,\\
 a_0&=(4\sqrt2-5)/9,\qquad b_0=1/4-a_0.
 \end{split}
$$
In the estimates replace $d$ by the clipping of $(d-d^\top)/2$ in $[-1,1]$. This changes all bounded continuous tests in absolute mean by $o(1)$ under both the product and occurrence laws. It is convenient for pairing the two orders even at ties.

## 1. Results

With $\bar\pi=(\pi_X+\pi_Z)/2$ and $\bar Q=\mathbb E_\tau Q_\omega=(8+o(1))Q_*$, we have
$$
 \boxed{\quad \bar\pi\ \ge\ \frac{3a_0}4(1-e_Y)+96 b_0 K_+^Y-o(1).\quad} \tag{1}
$$
The second term retains part of the cost discarded in positive outputs (8). Equivalently,
$$
        \bar Q +64(3/4+a_0)K_+^Y
                  \ \ge\ 1/3+\tfrac12a_0(1-e_Y)-o(1).             \tag{2}
$$
Consequently
$$
                  \bar Q\ge (9e_Y-1)/24-o(1).                      \tag{3}
$$
For the special regime $Q_*=o(1)$ we get the sharper local conclusion
$$
 \boxed{\quad \mathbb E_{b,s}(|d_{bs}|-1/3)_+=o(1),\qquad
             e_Y\le 1/9+o(1),\qquad
             \min(\pi_X,\pi_Z)\ge 1/6-o(1).\quad}                  \tag{4}
$$
Also $K_+^Y\ge1/144-o(1)$ there. Thus (4) supersedes the constants in positive outputs (2)–(3). No flatness, ordinary octahedron estimate or group criterion is used.

## 2. A moving affine test

At a root on a sublist of growing own multiplicity, let $\eta,\rho$ denote conditional probabilities of $11,00$ on $V_\omega=\{W=+1\}$, with $\int$ using the full denominator $n$. Use $x,z,r'$ for the conditional means of $D,z_\tau,r_\tau$. The proof of positive outputs (11)–(12) gives
$$
 \begin{split}
 \int\eta &=y(x)+o_{L^1}(1),\qquad \int\rho=z,\\
 h_\tau &= 1/2-y(x)+z-r'+o_{L^1}(1),\\
 2y(x)^2 &\le\int\eta(1-\eta+\rho)+o(1)
 \end{split}                                                       \tag{5}
$$
with the last error in mean positive excess. For the middle equality, the integral of $I+J$ on the entire matching is $1/2+o(1)$ in mean. On its negative part only unequal types contribute up to the negligible $11$ failures. On $V_\omega$ the integral is $h_\tau+\int\eta-z$. This equality holds also before conditioning with $y(D),z_\tau,r_\tau$ in place of their root versions. We also have
$$
             0\le r_\tau\le (1-D)/8+o(1),\qquad
        0\le z_\tau\le Q_\omega/4+o(1)                             \tag{6}
$$
in mean positive excess. Each unequal type is half forced by the missing test and the cut of $G$. For the last bound use $h_\tau=(1+Q_\omega)/4+o_{L^1}(1)$ and the preceding equality.

For any $q\in[0,1]$ set $k(q)=1-2(\sqrt2-1)(1-q)$, $p(q)=q^2+k(q)$. The inequality
$$
            \eta(1-\eta+\rho)\le(1-2q)\eta+q^2+k(q)\rho
$$
holds throughout $0\le\eta,\rho$, $\eta+\rho\le1$. Indeed the slack at $\rho=0$ is $(\eta-q)^2$. At $\rho=1-\eta$ it is $2(\eta-1+(1-q)/\sqrt2)^2$. The slack is affine in $\rho$.

Substitution into (5) gives the following local inequality on $D\ge0$, in occurrence mean positive deficit:
$$
 \boxed{\quad p(q)z_\tau\ge
    2y(D)^2+(2q-1)y(D)-q^2(1/2-y(D)-r_\tau).\quad}                  \tag{7}
$$
It holds for any choice of $q$ by occurrence. Indeed on a contrary positive list with fixed slack bin $D,q$ in sufficiently short fixed intervals. Keep one positive bin. By positive outputs §2 its own multiplicity diverges in occurrence probability, so delete whole roots below a slow diverging cutoff. Apply the two comparisons in (5), using the conditional law on this very list, and a common $q$ in the bin. All terms except functions of $D,q$ are linear in $z_\tau,r_\tau$ with bounded coefficients. Uniform continuity ensures that replacing $D$ by its conditional mean and $q$ by the common value retains half the fixed slack. This contradicts (5). This localization makes no uniform-in-root cut assumption. The same proof of (5)–(7) works at a vanishing occupied sign, interchanging which halves of the unequal types are forced.

For a short proof of (4), if $Q_*=o(1)$ then $\mathbb E_\tau|Q_\omega|=o(1)$ by the baseline. Thus $z_\tau=o_{L^1}(1)$ and $h_\tau=1/4+o_{L^1}(1)$. In (7) take $q=4y(D)$, which lies in $[0,1]$. The right side becomes $6y(D)^2-y(D)+o_{L^1}(1)$, since $1/2-y(D)-r_\tau=h_\tau-z_\tau+o_{L^1}(1)$. Hence $y(D)\le1/6$ in mean excess on $D\ge0$. Use the pair tilt $1+D$ and skew to obtain the first two claims in (4). The other claims follow from [outer cycles (14)](outer-cycles.md) and [centre split (9)](../centre-split.md). Equivalently one can use (5) directly on a contrary sublist with $D>1/3+\epsilon$, since $\int\eta^2\ge y(x)^2/h_\tau-o(1)$ in mean.

Without small $Q_*$, taking $q=2/3$ and using (6) in $2y^2\le(1-2q)y+q^2 h_\tau+k(q)z_\tau$ gives the separate local constraint
$$
      Q_\omega\ge\frac{9D^2+30D-11}{8(19-6\sqrt2)}                 \tag{8}
$$
in mean deficit. On negative $D$ the numerator is negative. This is most useful near $D=1/3$.


## 3. Paying for the unequal types

For $0\le x\le1$ let $T=1-x^2$, $v=8(1+x)r'$ and $y=y(x)$. Suppose $0\le v\le T$, $z\ge0$ and (7) holds with $(D,z_\tau,r_\tau)=(x,z,r')$. We claim
$$
                  1/3-x^2+4(1+x)z\ge a_0T+b_0v.                  \tag{9}
$$
This suffices up to vanishing occurrence mean deficit on $D\ge0$, by compactness, (6) and (7). Only two choices of $q$ are needed. Write $B(q)=q^2/(2p(q))$. This function is increasing on $[0,1]$ since $2k(q)-qk'(q)>0$ for $q\ge0$.

* On $0\le x\le1/3$, $1/3-x^2\ge T/4$.
* On $1/3\le x\le1/2$, choose $q=1-2y=(3-x)/4$. The right side in (7) vanishes when $r'=1/2-y-y/(1-2y)$. Set $v_0=8(1+x)(1/2-y-y/(1-2y))$. Thus
$$
                4(1+x)z\ge B(q)(v-v_0)_+.
$$
We have $B(q)\ge B(5/8)>b_0$. To verify the middle bound in (9) it suffices to check $1/3-x^2\ge a_0T+b_0v_0$. Now
$$
        T-v_0=2(1+x)(3x-1)/(3-x),\quad
        1/3-x^2-T/4=-(3x-1)(1+3x)/12 .
$$
It suffices that $b_0\ge (1+3x)(3-x)/(24(1+x))$. Indeed $b_0>7/40$, and
$24(1+x)(7/40)-(1+3x)(3-x)=3(x-3/5)(x-2/3)\ge0$ here.
* On $1/2\le x\le1$, choose $q=1-\sqrt2/4$. Then $B(q)\ge B(5/8)>b_0$ and (7) gives
$$
            4(1+x)z\ge4(1+x)L(x)+B(q)v
$$
with $L$ from positive outputs (10). There $1/3-x^2+4(1+x)L(x)\ge a_0T$ by the explicit quotient. This proves (9).

To integrate the $v$ term, it matters that negative unequal probes come in opposite pairs. Write $R_{bs}$ for the conditional mean of $r_\tau$ at each ordered pair of labels, with zero at empty pairs. Then
$$
        (1+d_{bs})R_{bs}=(1-d_{bs})R_{sb}+o_{L^1(b,s)}(1),
        \qquad \mathbb E_\tau r_\tau=16 K_+^Y+o(1).               \tag{10}
$$
The first equality uses the switch of [tip costs §7](tip-costs.md). In detail, against the opposite occurrence $((k,b,u),(i,s,u),(i,b,w))$ the tests at $i,k$ correspond to tests at $a,r$ in reverse order of the labels. The equalities $g(i,c)=g(k,t)$ and $g(a,u)=g(r,w)$ give equality of the two products at the corresponding tests. The inverse recovers all but $o(n^4)$ tests by the type counts and Latin keys. Summing with an arbitrary bounded pair weight and using the tilt gives the first equality. For the second, each negative $10$ at the vanishing missing bit is an occupied test except for negligible exceptions, and so is each negative $01$ after exchange of inputs. Conversely the two negative occupied tests have these respective types since negative $11$ is negligible. Each has $K_+^Y n^4+o(n^4)$ records by centre split (3). Divide by the occurrence count times $n$.

At each unordered pair use the order with nonnegative bias $x=|d_{bs}|$, breaking ties arbitrarily. Denote the corresponding conditional mean by $R^+$. By (10), $\mathbb E_{b,s}(1+x)R^+=16K_+^Y+o(1)$ in the full pair denominator. Apply (9) to this order, dropping only the nonnegative contribution of $z_\tau$ in the other order. As in positive outputs (9),
$$
 \begin{split}
 \bar\pi
  &=\tfrac34(1/3-e_Y+8\mathbb E_\tau z_\tau)+o(1)\\
  &\ge\tfrac34\big(a_0(1-e_Y)+8b_0\mathbb E_{b,s}(1+x)R^+\big)-o(1).
 \end{split}
$$
This is (1). Identity $\bar Q+64K_+^Y=1/3+2\bar\pi/3+o(1)$ of [opposite cuts §4](opposite-cuts.md) gives (2). Finally (6) and (10) imply $128K_+^Y\le1-e_Y+o(1)$. Substituting this upper bound in (2) gives (3).

All claims concern the original unmarked occurrence measure. Estimate (1) is for the average frequency. Only the small-score specialization (4) gives the displayed lower bound on both orientations separately.


## 4. A fixed-pair identity

The balancing calculation can be localized *without* assuming signed balance on a prescribed graph. Use [pair centres §1](pair-centres.md) for $K_3(b,s)$ and its two components. Write $Z_{bs},Q_{bs}$ for the conditional means of $z_\tau,Q_\omega$, with the convention in (10). For $N=o(n^3)$ and either $K_\sigma^Y=o(1)$ we get
$$
 \begin{split}
       16K_3(b,s)&=(1+d_{bs})R_{bs}+o_{L^1}(1),\\
       (1+d_{bs}) Q_{bs}
         &= (1-d_{bs}^2)/2 -64K_3(b,s)+4(1+d_{bs})Z_{bs}
                                      +o_{L^1}(1),\\
       128K_3(b,s)&\le 1-d_{bs}^2+o(1).
 \end{split}                                                       \tag{11}
$$
The inequality uses product-pair mean positive excess. In the first two equations the unsigned quantity can be replaced by the surviving component. This replacement is an $L^1$ statement because the omitted count is nonnegative.

Indeed, at fixed $b,s$ count $p\in A_b\cap A_s,t\in B_b\cap B_s$ with
$g(T_b t,P_s p)=g(T_s t,P_b p)$. Their number divided by $n^2$ is $2K_3(b,s)+o(1)$ uniformly, since the two single crosses have rectangle discrepancy $o(1)$ after injective relabelling. Except for negligible errors in pair mean, each $t$ gives exactly one orientation of the triangle, by the flip at $t$ and the other outer holes. In the order $b,s$, the first cross equals $-g(p,c)$ by the flip at $s$, and the second is $g(a,P_b p)$. Thus this counts $I=1,W=-1$ summed over **both** orders with denominator $n^2$. The error is $o(n^4)$ before normalization, since a failed flip has at most $n$ extensions. Interchanging $X,Z$ counts $J=1,W=-1$ with the same answer, because the two crosses swap under this exchange. Negative $11$ is negligible by the vanishing sign, so adding counts all negative unequal tests. Consequently
$$
 ((1+d_{bs})R_{bs}+(1-d_{bs})R_{sb})/8=4K_3(b,s)+o_{L^1}(1).
$$
Use the switch in (10), which does not depend on the choice of sign. The identity before conditioning in (5) and (6) now prove the remaining claims.

At $Q_*=o(1)$ this gives $128K_3(b,s)=1-d_{bs}^2+o_{L^1}(1)$. In particular under (4) at quadratic count,
$$
          \mathbb E_{b,s}(1/144-K_+(b,s))_+=o(1).                  \tag{12}
$$
This strengthens the unsigned constant of [ordinary scarcity (4)](../ordinary-scarcity.md) only under the extra missing-sign and score hypotheses. Neither (11) nor (12) asserts signed balance after an arbitrary occurrence deletion.

[DATA] [Checks](check_mixed_output_charge.py) use 4,563 exact algebra cases, 1,500 finite column identities with the negative $11$ failure term restored, and all 16 four-sign assignments in a planted pair of opposite triangles. The local count in (11) is checked separately in [the saturation tests](check_saturated_outputs.py).
