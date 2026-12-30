# A common outer cutoff and the switch between the two mixed types

[JOINT PROOF, provisional hand proof] We use [joint head charge §§1–3](joint-head-charge.md), [one mask §2](one-mask.md) and the actual switch used in [tip costs §7](tip-costs.md). The common cutoff lets us move a projected entry, together with the original sign, from one mixed type to the other. The overlap of the two rank tests with a second vector cancels. Tracking the error of this projection on the paired probes gives a further strict term.

## 1. Statement

Keep the half regime, subcubic count $N=o(n^3)$ and $K_\sigma^Y=o(1)$ for either sign. Use the notation of joint head charge, including the original denominator $M_0$, the surviving multiplicity $m$ after arbitrary deletion and the clipped positive score $q$. For **any** integer rank $1\le r\le n$ and **any** $A=A_n\to\infty$ put
$$
       w=(B_f(r)+B_h(r))/2,\qquad
       b_*=B_g\big(A r\max(m,n/m)\big),\qquad
       \alpha=(1+d_{bs})/2.
$$
Uniformly on survivors in mean positive deficit divided by $M_0$,
$$
  \boxed{\quad b_*\ge \frac{J_*(w,q)}{2-J_*(w,q)},\qquad
       J_*(w,q)=\big(\sqrt{w}(1-q)-\sqrt{(1-w)q(2-q)}\big)_+^2 .
       \quad}                                                     \tag{1}
$$
This can be combined with [joint head charge (2)](joint-head-charge.md), which keeps separate cutoffs and uses a different centering.

On **any** dense list of survivors with vanishing mean positive score one has the stronger bound, for every $0\le\lambda\le1$,
$$
 \boxed{\quad
   2 b_*\ge (1+\lambda)^2w-2\lambda^2+
             \frac{1-\alpha}{2}\min(\lambda^2,(1-\lambda)^2).
        \quad}                                                    \tag{2}
$$
It holds for the maximum over $\lambda$, by continuity and a finite mesh. The list may filter individual occurrences without changing $m$, or one can use the list itself as the surviving family. In particular with $a_0=w/(2-w)$,
$$
              b_*\ge a_0+\frac{1-\alpha}{4}
                                  \min(a_0^2,(1-a_0)^2).           \tag{3}
$$
Take $\lambda=a_0$ in (2). The correction uses the actual mixed-type mass, not an independence assumption. When $w=1$ the result forces full outer energy at this common cutoff. It does not force full energy at the smaller of the two cutoffs.

## 2. A transfer for the projected entry

At a fixed separated rank $l$ of $g$ let $G_l$ be the leading projection at entry scale, with $B=B_g(l)$. Use
$$
     K_c(p)=G_l(p,c)g(p,c),\qquad K_t(p)=G_l(p,t)g(p,t).
$$
Here $K_c,K_t$ are real probe functions distinct from the centre statistics. Use brackets for probability on the actual matching $p\in A_b$ at label $b$ and set $z=P_b p$. Classify probes by $(F(p,s),H(s,z))$. We will use the following in absolute occurrence mean with all errors in the full denominator:
$$
 \begin{split}
 \langle K_j^2\rangle&=\langle K_j\rangle+o(1)=B+o(1),\\
 \langle 1_{10}K_j\rangle&=\langle 1_{01}K_j\rangle+o(1),\\
 \langle 1_{10}K_c\rangle&=\langle 1_{01}K_t\rangle+o(1),
                                \qquad j=c,t.                     \tag{4}
 \end{split}
$$
We may discard atypical matching sizes first. On **every** mask on $p,b,s$ bounded by one, the bracket of $K_j^2-K_j$ vanishes in absolute occurrence mean. Indeed the columns $j$ are distinct at $b,s$, and the weighted rectangular pairing of a restricted head with its tail costs at most $\sqrt l\,\lambda_{l+1}(g)$. The total in (4) follows by [pivot transfer (2)](pivot-transfer.md). The second assertion follows since $1_{10}-1_{01}=F(p,s)-H(s,z)$, and each single-bit test on $K_j$ gives $B/2+o(1)$ by [one mask (3)](one-mask.md). For the $H$ test use the cut on $H(s,z)$ at fixed $b,j$ with the other vector pulled to $z$ by the matching. None of these replacements needs a uniform entry bound on $G_l$.

For the third assertion use the triangles
$$
               (a,s,t),\quad (i,b,t),\quad (i,s,c).
$$
For $p$ of type $10$ put $u=P_s p$ and $p'=T_b u$. By the flips at $p$ and $u$, $p'$ exists and has type $01$ outside $o(n^3)$ choices of $p,b,s$. Indeed $H(s,P_b p)=0$ forces $H(b,u)=1$ and then $F(p',s)=0$. This map is injective at fixed $b,s$, and misses only $o(n^3)$ targets in total by the type counts (or the inverse $p=T_s P_b p'$). The unmatched sets depend only on $b,s$, and their losses for the square weights are negligible by summing first over distinct $c$ or $t$ in a row of squared norm at most one.

On the matched probes, the two projected flips read
$$
           G_l(p,c)\simeq-G_l(i,u)\simeq G_l(p',t).
$$
Use the flip in the matching at $s$ on $p,i$, then that at $b$ on $p',i$, as in [one product §2](one-product.md). The errors have vanishing integrated square in $n^4$ units. The first angle leaves at most $n$ choices of $b$, the second at most $n$ choices of $s$ by the inverse map. The original signs satisfy the same flips up to negligible errors. Cauchy now gives
$$
                  K_c(p)=K_t(p')+o_{L^1}(1)                       \tag{5}
$$
in the matching law integrated over occurrences. This proves (4). In particular
$$
                  \langle f_s h_s(K_c-K_t)\rangle=o_{L^1}(1)       \tag{6}
$$
where $f_s=f(p,s),h_s=h(s,z)$. Indeed both full means agree and the mass on the two mixed types combined agrees by (4).

## 3. Two projections in a direct sum

First take a common separated adjacent rank $k$ and use $w=(B_f(k)+B_h(k))/2$. We may take the same separated rank $l$ of $g$ in **both** replacements from [joint head charge §2](joint-head-charge.md) on any selection with $m\le U$ and $m\ge T$, provided $l\ge k\max(U,n/T)$, or if $l=n$. Write
$$
  P=(D(p,s)+L(s,z))/2,\quad R=(D(p,s)-L(s,z))/2,
  \qquad V=(f_s+h_s)/2,\quad Z=(f_s-h_s)/2,
  \qquad X=\sigma g(p,t),
$$
where $D,L$ are the adjacent heads. On the direct sum of two copies of the matching probability space put
$$
  C=(P,R),\qquad U_0=(G_l(p,c)g(a,z),\,\sigma G_l(p,t)W),
  \qquad N_0=(f_s h_s W,\,-f_s h_s XW).
$$
In this notation $\|C\|^2=w+o(1)$, $\|U_0\|^2=2B+o(1)$, $\|N_0\|^2=2$ and $\langle U_0,N_0\rangle=o(1)$ by (6). The replacements give
$$
        \langle C,U_0\rangle=\langle (P+XR)W\rangle+o(1),\qquad
        \langle C,N_0\rangle=\langle f_sh_s(P-XR)W\rangle .        \tag{7}
$$
Use direct sum inner products on the left and matching brackets on the right.

The two tests of $W$ on the right have squared norm at most $w+o(1)$ and correlation $w+o(1)$ with $W_0=V+XZ$ after simultaneous slow truncation of $P,R$. This uses the truncation in joint head charge §3. For the second test, $f_s h_s W_0=V-XZ$. Multiplying out gives the same main terms $PV+RZ$ for both tests, the terms with $X$ vanishing by cut. The truncation changes neither first-moment test by more than $o(1)$. Applying Cauchy after projecting off $W_0$ alone gives a common lower bound for both quantities in (7),
$$
              w(1-q)-\sqrt{w(1-w)q(2-q)}-o(1).
$$
Cauchy with $U_0+\lambda N_0$ at $\lambda\ge0$ yields
$2(B+\lambda^2)\ge (1+\lambda)^2J_*(w,q)-o(1)$.
The case $w=0$ in limiting tuples is immediate. Optimizing at $\lambda=J_* /(2-J_*)$ gives (1) at the working rank. Using a finite mesh is enough.

## 4. A square on a pair of mixed probes

On a small-score list both correlations in (7) are $w+o(1)$. Thus for
$$
                         E=U_0+\lambda N_0-(1+\lambda)C
$$
one has
$$
                 \|E\|^2=2B+2\lambda^2-(1+\lambda)^2w+o(1).         \tag{8}
$$
We lower bound the first component square on type $10$ plus the second on the paired type $01$. In the first square multiply through by $W(p)$, in the second by $X(p')W(p')$. Both multipliers are signs. By (5) these squares have the integrated form
$$
       (K-\lambda-a_1)^2+(K-\lambda-a_2)^2,\quad
       \begin{cases}
       K=K_c(p),\\
       a_1=(1+\lambda)P(p) X(p) Z(p),\\
       a_2=(1+\lambda)R(p') Z(p')-2\lambda.
       \end{cases}                                                \tag{9}
$$
Here one needs a **lower bound** only, with the truncation convention justified below. Indeed the first component uses $f_s h_s=-1$, the second its negative, and the baseline on both probes is $W=XZ$ up to negligible errors. The last constant in $a_2$ accounts for the opposite signs on $\lambda$.

First replace $P,R$ within these two squares by their truncations to zero above absolute value $M$. The squared test terms decrease. The loss from the linear terms is $O(1/M)$ in the full denominator, since at fixed $b,s,p$ the mean over selected $t$ of $|K_c(p)|$ with denominator $n$ is at most one by the row norm and injectivity of $c$. The same holds for $K_t(p')$ and for the constant terms. The $L^1$ tails of $P,R$ are $O(1/M)$ by their squared norms. We can now use (5) in the terms linear in $K$, and replace $W$ by $W_0$ there by Cauchy at fixed $M$. The pure squares $K_t(p')^2$ and $K_c(p)^2$ have equal integrated means up to $o(1)$ by (4) including its masked square assertion. This proves the claimed lower comparison with (9), without requiring absolute convergence of the difference of those unbounded squares.

For real $v,a_1,a_2$,
$$
       (v-a_1)^2+(v-a_2)^2=v^2-2a_1a_2+(v-a_1-a_2)^2.
$$
In (9) the product $a_1a_2$ averages to zero up to $o_M(1)$ by the cut of $g(p,t)$ at fixed $b,s$: the paired probe $p'$ depends on $b,s,p$ but not on $t$. All other factors are bounded at fixed $M$. Consequently the integrated lower bound from (9) is the bracket on type $10$ of $(K_c-\lambda)^2$, up to vanishing errors after $M\to\infty$. By (4) this is
$$
     (1-2\lambda)\langle 1_{10}K_c\rangle+
                   \lambda^2\langle 1_{10}\rangle+o(1)
      \ \ge\ \frac{1-\alpha}{2}\min(\lambda^2,(1-\lambda)^2)-o(1).
$$
For the inequality use $0\le\langle 1_{10}K_c\rangle\le\langle 1_{10}\rangle$ in the limit, from its equality to the second moment and Cauchy. Every step works with an arbitrary further occurrence selection, retaining the rank bounds from the original survivors. This yields the mean positive deficit form of (2) at the working rank using (8).

## 5. Passing to the stated ranks

Enlarge $r$ to a separated $k$ as in joint head charge §1. It suffices to prove a bound at that rank with multiplier $A^{1/3}$ since both right sides are nondecreasing in $w$. Bin the proposed outer head masses at $A^{1/3}k\max(m,n/m)$ into intervals of fixed width $\epsilon$. In a nonempty bin use $T,U$ the least and greatest surviving multiplicities represented there. The maximum argument there is $A^{1/3}k\max(U,n/T)$, attained at one of the two endpoints. Choose $l$ separated between $\lceil k\max(U,n/T)\rceil$ and the ceiling of that maximum argument, or take the full rank when the latter reaches $n$. Then $B$ is at most the top of the bin. Apply §§3–4 to that bin and let $\epsilon$ decrease after taking limits. For (2) the integrated errors are taken with the original denominator, so bins of vanishing mass do not need any conditional hypothesis. For the original $r$ the ceiling at $k$ is absorbed by the spare power of $A$.


## 6. A multiplicity interval

At quadratic count $N=O(n^2)$ a dense small-score list has $\alpha\le2/3+o(1)$ in mean excess. This follows by applying [mixed output charge §2](mixed-output-charge.md) on any contrary positive sublist with $\alpha>2/3+\epsilon$. Both signs allow the $11$ charge, and bounded own multiplicities cost negligible mass by [tip incidence §6](tip-incidence.md). Concretely, in the notation of (5) there, $z\to0$, $h_\tau\to1/4$. Cauchy gives $2y^2\le y-4y^2+o(1)$ at the tips with the selected law, whereas $y$ is the conditional mean of $\alpha/4>1/6+\epsilon/4$. This is a contradiction. It only uses the direction of the selected list.

Consequently $w\ge1/2-o(1)$ gives $b_*\ge11/32-o(1)$ in mean deficit on such lists: take $\lambda=3/8$ in (2), where $(1-\alpha)/2\ge1/6-o(1)$. For comparison, (3) without the mixed term gives $1/3$ and the sum test in joint head charge gives $1/4$. More explicitly, suppose $\liminf w\ge1/2$ and $\limsup B_g(j)<11/32$ at a moving integer $j$. Uniformly for the surviving lists,
$$
  \lim_{C\to\infty}\limsup_n\sup_{\mathcal L}M_0^{-1}
   \#\{\tau\in\mathcal L:Q\le1/C,\ Crn/j\le m\le j/(Cr)\}=0.       \tag{10}
$$
A contrary subsequence with $C\to\infty$ would give a dense small-score list at $A=C$ in (2). The interval can be empty, and there is no assertion that a large fraction must have multiplicity in it.

[DATA] [Checks](check_switched_heads.py), seed 565, verify 4,913 two-square identities, 1,681 scalar bounds, 900 sign-pair calculations and, over 114 boards, 18,096 forward/inverse mask comparisons, 6,500 matched transfers with their exact flip remainders including 174 original-sign defects, 11,562 single-mask comparisons and 53,578 direct-sum probe expansions. These checks retain the finite errors. None proves their asymptotic disappearance.

