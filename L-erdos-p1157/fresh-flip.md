# A fresh matching forces three-step reversals

**Later result.** [Weighted descent (12)](weighted-descent.md) extends the unsigned conclusion on dense squares to $N=O(n^2(\log n)^C)$ for every fixed $C$ in the half regime, using (5) here and [finite options (2)](finite-options.md).

[PROOF, provisional hand proof for audit] This argument uses [reverse words (6)](reverse-words.md), [three reversals §§2–3](three-reversals.md) and [active gap](active-gap.md). It bypasses the spectral restrictions and the rotation of three rows. The new observation is that many columns sharing a positive-density set of **missing** rows can be tested using a fresh matching. This turns the common missing set into a common occupied set, to which the common-input estimate of [multiplicity gap §2](multiplicity-gap.md) applies directly.

**Localization.** [Marked reversals](marked-reversals.md) allows an arbitrary dense set of middle edges and the starting row restricted to their row support.

## 1. Statement

Let $E\subset X\times Y\times Z$ be a partial Latin square with all parts of size $n$, $|E|=(1/2+o(1))n^2$, and $N=O(n^2)$ four-edge sets spanning at most seven points. For each of the three choices of output part,
$$
                         \liminf_n K_3^Y>0.                       \tag{1}
$$
In the displayed orientation $M_v:X\to Y$ is the actual partial matching with symbol $v\in Z$. The probability $K_3^Y$ uses independent uniform $x,v_1,v_2,v_3$ and asks for both
$$
      M_{v_3}M_{v_2}^{-1}M_{v_1}x,\qquad
      M_{v_1}M_{v_2}^{-1}M_{v_3}x
$$
to be defined. Their statuses in row $x$ are opposite except on $o(1)$ unconditional mass by [reverse words (1)](reverse-words.md). The bound may depend on the bound for $N/n^2$.

These are six-edge relations with a signed boundary. The relation by itself is not a four-edge configuration. The theorem does not show a strict density gap.

## 2. A common missing set cannot persist under diffuse resampling

Allow $N=o(n^3)$ for this lemma, and put $R=1+N/n^2$. The half regime gives cut discrepancy $o(1)$ from $1/2$ on all three shadows $F,G,H$ on $XY,XZ,YZ$, and the flip
$$
             F(p,s)+F(M_v^{-1}s,M_v p)=1                          \tag{2}
$$
except on $o(n^3)$ defined triples $v,p,s$. See [half cap §7](half-cap.md). For ordered distinct rows $x,x'$ put $e(x,x')$ equal to the number of common symbols $u$ such that both opposite cells $(x,M_u x')$ and $(x',M_u x)$ are occupied. Then
$$
                    \sum_{x\ne x'}e(x,x')\le12N                  \tag{3}
$$
because the ordered initial edges at $u$ in the actual box determine the record.

Let $\omega$ be any random parameter, with an associated set $U_\omega\subset X$ and a probability law $\pi_\omega$ on $Y$. Draw $s$ from this law. Assume for some fixed $C$ and some $l_n$ that
$$
   \Pr(s=y)\le C/n,\qquad \max_{\omega,y}\pi_\omega(y)\le1/l_n,
       \qquad R/l_n\to0.                                         \tag{4}
$$
Then
$$
 \mathbb E_{\omega,s}\frac1n\sum_{p\in U_\omega}F(p,s)=o(1)
                  \quad\Longrightarrow\quad
                    \mathbb E_\omega |U_\omega|/n=o(1).           \tag{5}
$$
The set may vary arbitrarily with $\omega$. In particular no condition of independence of the set from the conditional law is needed.

Draw $v$ uniformly and independently of everything above. Retain the subprobability where $H(s,v)=1$ and put $x=M_v^{-1}s$. Define
$$
          J_{\omega,v}=M_v(U_\omega\cap\operatorname{dom} M_v),
           \qquad d_{\omega,v}=|J_{\omega,v}|/n .
$$
By the cut bound on $G$, uniformly in the choice of $U_\omega$,
$$
          d_{\omega,v}=|U_\omega|/(2n)+o_{L^1(\omega,v)}(1).
                                                                    \tag{6}
$$
In fact the mean absolute deviation over $v$ for each fixed set is bounded by twice the normalized cut discrepancy. If the hypothesis on the left of (5) holds, then
$$
 \mathbb E_{\omega,v,s}
  1_{\{H(s,v)=1\}}\frac1n
       \#\{y\in J_{\omega,v}:F(x,y)=0\}=o(1).                    \tag{7}
$$
Each missing $y=M_v p$ costs either an original $F(p,s)=1$ with $p\in U_\omega$ or a failure of (2). The first charge is bounded by (5). For the second drop the restriction to $U_\omega$. The pair $v,s$ has atoms at most $C/n^2$ and the extra $p$ has counting weight $1/n$. This is where the use of an independent matching matters.

Condition on $\omega,v$ and let $\rho$ be the resulting subprobability on $x$, of total mass $b=\sum_s\pi_\omega(s)H(s,v)$. Let
$$
          a=\sum_x\rho(x)\,\frac1n\#\{y\in J_{\omega,v}:F(x,y)=1\}.
$$
By (7), $\mathbb E(bd-a)=o(1)$. Now draw two rows independently from this subprobability, without dividing by $b$. Each row $x$ gives a partial matching $u\mapsto M_u x$ from $Z$ to $Y$. Retain only outputs in $J_{\omega,v}$. The expected fraction of common inputs $u$ is at least $a^2$ by Cauchy–Schwarz. If one opposite cell is missing, its output in $J_{\omega,v}$ is missed by that row. This costs at most $bd-a$ in each direction since the other row uses each output at most once and has sampling mass at most one. Therefore
$$
      \mathbb E a^2\le
        2\mathbb E(bd-a)+\mathbb E\sum_x\rho(x)^2+
         \frac1n\sum_{x\ne x'}e(x,x')\mathbb E[\rho(x)\rho(x')]. \tag{8}
$$

The repeated-row cost is at most $1/l_n$ by (4) and the injection at $v$. The unconditional row atoms are at most $1/n$, since for each fixed $s,x$ there is at most one $v$ with $M_v x=s$. In particular
$$
            \mathbb E[\rho(x)\rho(x')]\le 1/(n l_n).              \tag{9}
$$
By (3) the last term of (8) is at most $12N/(n^2 l_n)=o(1)$. Thus $\mathbb E bd=o(1)$.

Finally $\mathbb E_v b=1/2+o_{L^1(\omega)}(1)$ by the degree bound on $H$ and the marginal assumption on $s$. This is an assertion on the average in $v$, and we have not assumed $b$ concentrates at fixed $\omega,v$. By (6) and $0\le b\le1$,
$$
                      \mathbb E bd=\tfrac14\mathbb E|U_\omega|/n+o(1).
$$
This proves (5).

## 3. Application to the outer triple

Suppose along a subsequence $K_3^Y=o(1)$. Take uniform triangles of the form
$$
                 (a,s,t),\quad(r,b,t),\quad(r,s,c)
$$
with all outer pairs at $\omega=(a,b,c)$ missing. Their count is $(1/8+o(1))n^3$. Write $A_b=\{p:F(p,b)=1\}$ and $P_b p$ for the actual symbol at $(p,b)$. At this parameter use the **full** discrepancy set
$$
           U_\omega=\{p\in A_b:g(p,c)\ne g(a,P_b p)\},
                  \qquad g=2G-1 .                                \tag{10}
$$
It is essential that $U_\omega$ is defined before selecting a representation. In particular we have not intersected it with the event $F(p,s)=0$.

By [reverse words (6)](reverse-words.md) the number of records $(\tau,p)$ with $p\in U_\omega$ and $F(p,s)=1$ is $o(n^4)$. If $m=m(\omega)$ denotes the full number of representations, the law of $s$ given $\omega$ has all atoms at most $1/m$, since $a,b,s$ determine the triangle. Its marginal has atoms $O(1/n)$ since each $s$ occurs at most $n^2$ times.

Consequently, for general subcubic $N$ we already have
$$
     \lim_{T\to\infty}\limsup_n
        \mathbb E_\tau\left[\frac{|U_\omega|}{n}
                                    1_{\{m\ge TR\}}\right]=0.     \tag{11}
$$
Otherwise take $T_n\to\infty$ slowly along a contrary subsequence and restrict to $m\ge T_n R$ of positive mass. This restriction is a condition on $\omega$ only. The atom conditions of (4) hold with $l_n=T_n R$, and the comparison estimate gives (5) on the restricted law. This proves (11).

Now use $N=O(n^2)$. By [three reversals §§2–3](three-reversals.md), $m\to\infty$ in triangle probability. Thus (11) gives $\mathbb E_\tau |U_\omega|/n=o(1)$. This contradicts [active gap (2)](active-gap.md), which requires $\Omega(n^4)$ such records. Hence (1) holds. The bounded-multiplicity argument used here needs only the shared-row parity test of four symbols, and the active gap proof uses the angle estimates and a finite list of assignments. There is no appeal to any conclusion derived from the new three-step assertion.

## 4. Consequences and limits

By [odd extension §5](odd-extension.md) there are $\Omega(n^4)$ distinct simple six-edge supports of the three-step type, with $\Omega(n^2)$ pairwise edge-disjoint choices. At every fixed odd length at least five the corresponding positive reversal probability was already available at the weaker assumption $N=o(n^3)$ in [five reversals](five-reversals.md).

For $N=o(n^3)$ alone, [nested rectangles (1)](nested-rectangles.md) supplies $m/R\to\infty$ in probability if $R(D(g)+N/n^3)=o(1)$. Here $D(g)$ denotes the sum of fourth powers of the singular values of $g/n$. Then (11) still forces active agreement. The bounded-option argument in [active gap §2](active-gap.md) uses $N=O(n^2)$. Removing that restriction needs a separate step.


## 5. A quantitative form without a reversal hypothesis

Under $N=o(n^3)$ define for the law of §2
$$
     D_\omega=|U_\omega|/n,\qquad
     q_\omega=\mathbb E_{s\mid\omega} n^{-1}\sum_{p\in U_\omega}F(p,s).
$$
Allow an arbitrary atom denominator $l>0$ in (4), keeping the marginal bound. Then
$$
   \mathbb E(D_\omega-q_\omega)^2
            \le 8\mathbb E q_\omega+
                         \frac{16(1+12N/n^2)}{l}+o(1).            \tag{12}
$$
In fact $\mathbb E_v(bd-a)=q_\omega/4+o_{L^1(\omega)}(1)$. By (2) we can replace the missing indicator in (7) by $F(p,s)$ at vanishing cost. Each such pair requires $H(s,v)G(p,v)=1$, of frequency $1/4+o_{L^1(p,s)}(1)$ over $v$ by cut discrepancy and degrees. The weighted $(p,s)$ marginal is dominated by $C$ times uniform after dropping $U_\omega$. Thus the replacement holds even with the absolute error taken after conditioning on $\omega$. Likewise $\mathbb E_v bd=D_\omega/4+o_{L^1(\omega)}(1)$ by (6) and the degree calculation. Apply Jensen in $v$ on the left of (8), keeping the error terms from (9), to get (12).

For triangles take $D_\omega,q_\omega$ from (10) with uniform conditional representations. Use zero subprobability on $m<l$, so the marginal bound holds uniformly in $l$. The same proof restricts the left and the first term on the right of (12) to $m\ge l$. By [reverse words (6)](reverse-words.md) and the mean degree at $b$ we have $\mathbb E_\tau q_\omega=8K_3^Y+o(1)$. Consequently
$$
   \mathbb E_\tau\big[D_\omega 1_{\{m\ge l\}}\big]
        \le 8K_3^Y+
          \sqrt{64K_3^Y+16(1+12N/n^2)/l}+o(1).                   \tag{13}
$$
This gives (11) directly. It also measures how much discrepancy can be hidden at large multiplicity when the three-step statistic is positive.

