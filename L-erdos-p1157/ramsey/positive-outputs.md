# Positive outputs of a fixed outer triple

[JOINT PROOF, provisional hand proof] The inputs are [centre split (3)](../centre-split.md), [moving glue §§1,3](moving-glue.md) and the two-region common-input comparison of [overlay moments (8)](overlay-moments.md), also [variable tests (3)](../variable-tests.md). The new choice is the set of positive outputs, with the input region of the unequal type cut in half by an angle at the representing label. It gives a stronger test than the endpoint conditions in [hole profiles](hole-profiles.md) and [profile moments](profile-moments.md) when the four-edge count is quadratic.

## 1. Statement

Use the half regime, $N=o(n^3)$, $R=1+N/n^2$ and $K_\sigma^Y=o(1)$ for either one fixed sign $\sigma$. Write
$$
 \tau=((a,s,t),(r,b,t),(r,s,c)),\quad \omega=(a,b,c),\quad
      F(a,b)=G(a,c)=H(b,c)=0 .
$$
Let $m_\omega$ be the full number of representations, $A_b,B_b$ the domain and image of $P_b$ with inverse $T_b$. Put
$$
 \begin{split}
 W_\omega(p)&=g(p,c)g(a,P_b p),\qquad V_\omega=\{p\in A_b: W_\omega(p)=+1\},\\
 Q_\omega&=\tfrac2n\sum_{p\in A_b} W_\omega(p),\qquad Q_*=n^{-3}\sum_\tau Q_\omega,\\
 D&=d_{bs}=\tfrac2n\sum_{p\in A_b} f(p,s)h(s,P_b p),\qquad e_Y=\mathbb E_{b,s}d_{bs}^2,\\
 \psi(x)&=\frac{5x^2+6x-3}{21+6x-3x^2}\quad (-1\le x\le 1).
 \end{split}
$$
In limiting tests we clip $D$ to $[-1,1]$ at negligible absolute mean cost. We use the uniform law of actual occurrences unless noted.

**Quadratic conclusion.** If $N=O(n^2)$, then
$$
             \mathbb E_\tau [\psi(D)-Q_\omega]_+=o(1).             \tag{1}
$$
In particular, if also $Q_*=o(1)$, then
$$
 \boxed{\quad \mathbb E_{b,s}(|d_{bs}|-\beta)_+=o(1),\qquad
          e_Y\le\beta^2+o(1),\qquad
          \beta=\frac{2\sqrt6-3}{5}=0.37979589\ldots .\quad}        \tag{2}
$$
Here $\beta^2=0.14424492\ldots$. The nonvacuous sign with this extra hypothesis is $\sigma=-1$, since [centre split (1)](../centre-split.md) already excludes $K_+^Y+|Q_*|=o(1)$. No flatness or octahedron estimate is used. At the missing sign and $Q_*=o(1)$, (2) also gives
$$
     K_+^Y\ge(1-\beta^2)/128-o(1),\qquad
     \min(\pi_X,\pi_Z)\ge(1-3\beta^2)/4-o(1)                     \tag{3}
$$
by centre split (9) and [outer cycles (14)](outer-cycles.md). In particular the latter bound exceeds $.1418$ for large orders. This excludes the $e_Y\to1/3$ endpoint under the quadratic count hypothesis only.

**Multiplicity version.** With just the subcubic count, for every $\epsilon>0$,
$$
  \lim_{C\to\infty}\limsup_n
        \Pr_\tau\{Q_\omega<\psi(D)-\epsilon,\ m_\omega\ge CR\}=0 . \tag{4}
$$
We will actually use the multiplicity within a selected list. This does not exclude mass at growing multiplicity of order $R$ or smaller when $R$ is unbounded.

## 2. Forced records and bounded lists

At $p\in A_b$, write $z=P_b p$. Classify $p$ by the two bits $F(p,s),H(s,z)$ in that order. On $g(p,t)=\sigma$ the first bit being one forces $W_\omega(p)=+1$, and on $g(p,t)=-\sigma$ the second bit being one forces the same conclusion. These are the two tests of centre split (3), using $g(r,z)=-g(p,t)$ by the angle at $b$. There are $o(n^4)$ exceptions in all. Their combined domain has size $n/4+o(n)$ in absolute occurrence mean by the cuts on $F,H,G$. Thus $Q_\omega$ has vanishing mean negative part since
$$
                  |V_\omega|/n= |A_b|/(2n)+Q_\omega/4 .            \tag{5}
$$
In particular $Q_*=o(1)$ implies $\mathbb E_\tau |Q_\omega|=o(1)$.

For any selected occurrence list with $D\ge0$, bounded **own** multiplicity carries $o(n^3)$ occurrences. This also follows from the method of [column masks §7](../column-masks.md). Here is a short argument. Otherwise at fixed multiplicity bound retain one representation per root, losing only a constant factor. Choose $b$ with $\Omega(n^2)$ surviving entries, $o(n^3)$ forced-record exceptions and typical $|A_b|$, by averaging. These entries make a partial Latin table $(a,s)\mapsto c$: at fixed $s$ one recovers $r=T_s c,t=P_b r,a=T_s t$, and at fixed $a,c$ only one entry was kept. Every entry has $\Omega(n)$ tests of type $11$ apart from negligible entries, since the type counts at $b,s$ are $n(1+D)/8+o_{L^1(b,s)}(n)$ for $11$, $n(1-D)/8+o_{L^1(b,s)}(n)$ for $10$ by [reverse words §5](../reverse-words.md). Choose $b$ typical for this error too, noting there are at most $n$ occurrences per $b,s$. Split the $11$ tests by the sign of $g(a,P_b p)$, using masks on $(a,p),(s,p)$ with the membership of $p$ in $A_b$. At least one piece is dense. Moving glue on the displayed table with test $p$ inserts the opposite sign on $g(p,c)$ on positive mass. This contradicts the forced records.

## 3. Two parts of the input of the same matching

At a root $\omega$, take the actual matching $T_s: B_s\to A_s$ for its representation. Its output $p$ comes from the input $u=P_s p$. Keep just the following outputs in $V_\omega$:
$$
 \begin{array}{c|c|c}
 \text{type and additional test} & \text{input region} &
                 \text{retained number divided by }n\\ \hline
 10,\quad g(p,t)=\sigma & B_b\cap\{u:g(a,u)=-\sigma\}
                                     & w=(1-D)/16+o_{L^1}(1)\\
 11                          & Z\setminus B_b
                                     & y=(1+D)/8+o_{L^1}(1).
 \end{array}                                                       \tag{6}
$$
Discard failures of the indicated input or output conditions. The two region sizes divided by $n$ are $1/4+o_{L^1}(1),1/2+o_{L^1}(1)$, by the cut of $G$ at each $b$ and degrees, since each $a,b$ has at most $n$ representations on the full list.

Indeed the flip at $p$ between $b,s$ gives $H(b,u)=1-H(s,z)$. In the first line the flip at $s$ between $a,p$ gives $g(a,u)=-g(p,t)=-\sigma$. Each failed flip has at most $n$ extensions to the records, by the key $b,s,t$ and Latin uniqueness. The outputs in the two lines are forced by §2. Finally the $10$ set before its sign test is fixed by $b,s$. The cut of $G$ halves this size in absolute mean as $t$ varies injectively over the occurrences at $b,s$. This proves (6). In particular for the unequal type we do not use the whole input set $B_b$ after imposing the sign. We may ignore all other outputs even if they belong to $V_\omega$.


## 4. Two independent representations

Consider any positive-density sublist, restricted to roots of own multiplicity at least $l_n$ with $R/l_n\to0$. Sample $\omega$ in the sublist law and then draw $s,s'$ independently in the corresponding fibre. Each representing label occurs there once. The first marginal has atoms $O(1/n)$ by the key $a,b,s$ and the second conditional atoms are at most $1/l_n$. Hence the expected number of common inputs with both opposite crosses occupied in the original matchings, divided by $n$, is $o(1)$. Indeed repetitions cost at most $1/l_n$. For distinct labels the sum of these counts over all ordered pairs is $O(N)$ since each common symbol and its two occupied crosses give a four-edge set on at most seven vertices with a bounded number of orders. This gives the remaining cost $O(N/(n^2 l_n))$. This step uses no estimate on angles with both crosses missing.

For clarity fix the root. Let $w,y$ now denote conditional means of the retained densities of (6), $v=w+y$, $h=|V_\omega|/n$, and $k_1,k_0$ the two normalized region sizes. The conditional mean error in the preceding paragraph is denoted by $e_\omega'$. Then
$$
          \frac{w^2}{k_1}+\frac{y^2}{k_0}
           \ \le\ 2(v-v^2/h)+e_\omega' .                          \tag{7}
$$
Use zero on empty sets. The left side lower bounds the expected normalized common input count of the two restricted matchings by Cauchy on each region. Except for the charged failures, a common input must have a missing opposite cross in the original matchings. In particular at least one of its two outputs is unused in the other restricted matching. For either order drop the common-input requirement and count all outputs retained by the first matching and unused by the second. Its conditional expectation in units of $n$ is $n^{-1}\sum_{p\in V_\omega}\theta_p(1-\theta_p)$ by independence, where $\theta_p$ is the retention probability. Cauchy bounds this by $v-v^2/h$. This proves (7) for the thinned matchings, including cases where thinning depends on the entire representation.

Suppose a positive-density list violates the asserted test by fixed slack $\epsilon>0$. We may take $D\ge0$, since $\psi\le0$ on $[-1,0]$ and the negative part of $Q$ is negligible. In the quadratic case §2 permits a slow cutoff $l_n\to\infty$ in the own multiplicity. For (4), a contrary diagonal sequence has full multiplicity at least $C_n R$ with $C_n\to\infty$. The fraction of the full triangle law represented by violating entries in roots with fewer than $\sqrt{C_n}R$ such entries is at most $1/\sqrt{C_n}$. Keep the other roots with all their violating entries. In both cases the retained list meets the hypothesis for (7).

On this list put $x=\mathbb E[D\mid\omega]$. The linearity of the two counts in (6) gives $w=(1-x)/16+o_{L^1}(1)$ and $y=(1+x)/8+o_{L^1}(1)$ **on the retained list**. Also $h=(1+Q_\omega)/4+o_{L^1}(1)$. The function $\psi$ is increasing on $[0,1]$ since its derivative has numerator $48x^2+192x+144$ over the squared denominator. Thus the violation $Q_\omega\le\psi(x)-\epsilon$ persists at each retained root by taking the smallest retained $D$ there. Using (7) gives, up to vanishing mean positive excess,
$$
 2w^2+y^2+v^2/h\le v,\qquad
 4(3+x)^2\le(1+Q_\omega)\big(16(3+x)-2(1-x)^2-4(1+x)^2\big).
$$
For the replacement use typical region sizes and $h$ bounded below outside negligible mass, or multiply out (7) first. The last parenthesis is $42+12x-6x^2$. Rearrangement gives $Q_\omega\ge\psi(x)$ in mean deficit, a contradiction. This proves (1) and (4).

Finally, if $Q_*=o(1)$, the actual occurrence density on $b,s$ relative to the product is $1+d_{bs}+o_{L^1}(1)$. Thus for every fixed $\eta>0$ the set $d_{bs}>\beta+\eta$ has vanishing product measure since $\psi(\beta)=0$ and $\mathbb E_\tau|Q_\omega|=o(1)$. Use $d_{bs}+d_{sb}=o_{L^1}(1)$ for the other sign. Boundedness gives (2). The locality of the argument is important: it gives a constraint on positive label bias without assuming a lower bound for each individual pair.

## 5. Scope

This bound does not force $Q_*=o(1)$ from a vanishing missing-centre statistic. Nor does it rule out smaller values of $e_Y$ in that regime. The ordinary octahedron estimate in [ordinary scarcity](../ordinary-scarcity.md) motivated a check of the conditional pair counts but is not needed in (1)–(4).


## 6. Both orientations charge the same positive outputs of type 00

[JOINT PROOF, provisional hand proof] The following consequence uses $N=O(n^2)$ and $K_-^Y=o(1)$ but **no** assumption on $Q_*$. Write
$$
 z_\tau=\frac1n\#\{p\in V_\omega:F(p,s)=H(s,P_b p)=0\},\qquad
 \bar\pi=(\pi_X+\pi_Z)/2.
$$
We will show
$$
 \boxed{\quad\bar\pi\ge\frac{4\sqrt2-5}{12}(1-e_Y)-o(1)
                          \ge \frac{4\sqrt2-5}{48}-o(1).\quad}     \tag{8}
$$
In particular $\bar\pi>.01368$ at all sufficiently large orders. The last step uses [cycle overlaps (1)](../cycle-overlaps.md) on the full label set. With only [reverse words (12)](../reverse-words.md) it gives $(4\sqrt2-5)/54-o(1)$ instead. These are averages of two monochrome cycle frequencies on the original list.

**Cycle bookkeeping.** The relevant probes at a distinguished triangle are those with
$$
       (G(p,t)=1,\ F(p,s)=0)\quad\text{or}\quad
       (G(r,P_b p)=1,\ H(s,P_b p)=0).
$$
They give respectively the cyclic completions at $t$ and at $r$, up to $o(n^4)$ exceptions, as in [cycle bias §2.1](cycle-bias.md). This identification is independent of the vanishing sign. They are disjoint by the flip at $b$. On each, agreement of the two consecutive signs is exactly $W_\omega(p)=+1$. The first class includes the forced positives of type $01$ with $G(p,t)=1$. The second includes the forced positives of type $10$ with $G(p,t)=0$ up to the flip errors. These two types together contribute $n(1-D)/8+o_{L^1}(n)$ by the cuts. All other positive agreements in the two classes come from $00$ and every such positive is counted exactly once, since one of the two centre tests is occupied. Consequently
$$
 \tfrac12(q_X(\tau)+q_Z(\tau))=(1-D)/2+4z_\tau+o_{L^1}(1),
 \qquad
       \bar\pi=(1-3e_Y)/4+6\mathbb E_\tau z_\tau+o(1).             \tag{9}
$$
Here each class has $n/8+o(n)$ completions in absolute occurrence mean, and a cycle has one agreement plus two more if monochromatic. The identity includes any additional agreements beyond the missing baseline.

**Two charges on the same pair of matching laws.** Define the polynomial
$$
                 L(x)=\frac{2x^2+(21-8\sqrt2)x-17+8\sqrt2}{72}.
$$
We claim
$$
                       \mathbb E_\tau (L(D)-z_\tau)_+=o(1).        \tag{10}
$$
Only $D>0$ needs consideration. If a positive list violated (10) with fixed slack, first bin $D$ in intervals so short that the oscillation of $L$ in each is less than half that slack. Keep a positive list in one bin, and trim its own multiplicities as in §§2,4. The violation with half the slack then persists at the conditional means $x=\mathbb E[D\mid\omega]$ and $z=\mathbb E[z_\tau\mid\omega]$.

At one retained root, for $p\in V_\omega$ put $I=F(p,s),J=H(s,P_b p)$ for a uniform representing $s$ on the retained list. Use
$$
 \eta(p)=\Pr(I=J=1),\quad \rho(p)=\Pr(I=J=0),\quad
 \theta(p)=\Pr(I=1),\quad\theta'(p)=\Pr(J=1).
$$
Use $\int$ for the sum over $V_\omega$ divided by $n$. Thus $\int 1=h$, $\int\rho=z$ and $\theta+\theta'=1+\eta-\rho$. By the forced $11$ records, typical degrees and the common-neighbour counts,
$$
 y=\int\eta=(1+x)/8+o_{L^1}(1),\qquad
 h\le 1/2-y+z+o_{L^1}(1).                                        \tag{11}
$$
For the second assertion, on $V_\omega$ the integral of $\theta+\theta'$ is $h+y-z$. On all of $A_b$ the corresponding two integrals are each $1/4+o(1)$ in root mean, since the original $b,s$ load is bounded relative to product measure.

Keep only the $11$ outputs in $V_\omega$ in the matching $T_s$. Their input region is outside $B_b$ up to negligible errors. At the common-input comparison with a second independent $s'$ charge a missing opposite cross in the **original** matching, so the charge on the first output is $\eta(p)(1-\theta(p))$. By (7)'s proof this gives
$$
                   2y^2\le2\int\eta(1-\theta)+o(1)
$$
in mean positive excess. We can discard failed input flips before the comparison, at a cost bounded by the conditional expected number of failed flips divided by $n$, negligible in mean. The transpose uses the same $11$ outputs indexed by $P_b p$, in the same $V_\omega$ coordinates. The input region is now outside $A_b$ by the flip at $P_b p$. It gives $2y^2\le2\int\eta(1-\theta')+o(1)$ with the other orientation of the common-input error, again negligible by §4. Averaging gives
$$
                      2y^2\le\int\eta(1-\eta+\rho)+o(1).            \tag{12}
$$
No independence of $I,J$ at one draw is used.

Put $q=1-\sqrt2/4$ and $k=1/\sqrt2$. For $0\le\eta,\rho$ with $\eta+\rho\le1$ one has
$$
         \eta(1-\eta+\rho)\le (1-2q)\eta+q^2+k\rho .
$$
The difference is affine in $\rho$ and equals $(\eta-q)^2$ at zero and $2(\eta-3/4)^2$ at $1-\eta$. By (11)–(12) and $q^2+k=9/8$,
$$
             2y^2\le (1-2q)y+q^2(1/2-y)+(9/8)z+o(1).
$$
Substitute $y=(1+x)/8$ to get $z\ge L(x)$ in mean deficit. This contradicts the retained violation and proves (10).

**Removing the tilt.** Let $u=|d_{bs}|$ under the uniform pair law, clipped at one. Approximate skew and the occurrence density $1+d_{bs}$ give
$$
               \mathbb E_\tau z_\tau
                 \ \ge\ \tfrac12\mathbb E_{b,s}(1+u)L(u)_+-o(1).
$$
For $1/2\le u\le1$ the following holds, with the quotient at one interpreted by continuity:
$$
 \frac{1/3-u^2+4(1+u)L(u)}{1-u^2}
       =\frac{8\sqrt2-2u-5-6/(1+u)}{18}
       \ge\frac{4\sqrt2-5}{9}.
$$
Indeed the right expression before the inequality is concave in $u$ and has equal endpoint values. For $0\le u\le1/2$, $(1/3-u^2)/(1-u^2)\ge1/9$ suffices. Apply these inequalities to (9) to obtain (8). This does not control the smaller of the two frequencies without an extra hypothesis.


## 7. A gap in the occupied accounting and finite checks

In the setting of §6, even if $Q_*$ is unknown, [opposite cuts §4](opposite-cuts.md) gives
$$
      \mathbb E_\tau Q_\omega+64K_+^Y
         =1/3+2\bar\pi/3+o(1)
         \ \ge\ 1/3+(4\sqrt2-5)/72-o(1).
$$
The expectation here uses the actual occurrence denominator. This is a joint lower bound at a vanishing missing bit. The count used in §6 cannot give the same estimate with $\min(\pi_X,\pi_Z)$ in place of $\bar\pi$ without controlling how the positive $00$ probes are split by $G(p,t)$.

[DATA] [Checks](check_positive_outputs.py) used 650 partial Latin tables and both forced signs. There were 13,547 roots including 2,585 multiple roots, 27,094 overlay inequalities and 2,490 common inputs for distinct representations after the indicated filters. The two-orientation check retained 27,889 occurrences of $11$ outputs satisfying both input restrictions and checked the cyclic partition on 58,636 probes passing the centre flip. The algebra checks include the two endpoint squares and the last quotient in $\mathbb Q(\sqrt2)$. These finite tests account for errors explicitly. They do not prove their asymptotic smallness.

