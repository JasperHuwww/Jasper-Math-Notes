# One bounded weight for all large subsets of the disagreements

[PROOF, joint line, provisional hand proof for audit] We combine the uniform spectral obstruction of [masked tests §6](masked-tests.md), the pointwise lower-tail argument of [variable tests](../variable-tests.md) and [marked pivots](marked-pivots.md). The main point is to choose a **single** nonnegative weight before the subset of disagreements is specified.

## 1. Statement

Use the half regime, $N=O(n^2)$ and $K_3^Y=o(1)$ as in [marked pivots §1](marked-pivots.md). We use the uniform triangle law on
$$
          \tau=((a,s,t),(r,b,t),(r,s,c))
$$
with all three outer pairs missing. Write $m=m(a,b,c)$, $A_b=\{p:F(p,b)=1\}$, $P_b p$ for the actual symbol at $p,b$, and
$$
     u_\tau(p)=g(p,c)g(a,P_b p),\qquad
     B_\tau=\{p\in A_b:u_\tau(p)=-1,\ F(p,s)=H(s,P_b p)=0\}.
$$
Intersecting with the two missing-pair conditions loses $o(1)$ in mean normalized size by [reverse words (6)](../reverse-words.md).

Let $\mathcal T$ be **any** family of such triangles with $m\le M_n=o(n)$. We can choose real weights $h_\tau(p)\in[0,1]$ supported on $p\in B_\tau$ for $\tau\in\mathcal T$, with the following simultaneous properties. Use zero outside the family.
$$
 \begin{split}
 \Delta_\tau&=\max_{E\subseteq B_\tau}
    \left\{\frac1{16}\left(\frac{|E|}n\right)^2
                              -\frac1n\sum_{p\in E}h_\tau(p)\right\},\\
                 n^{-3}\sum_{\tau\in\mathcal T}\Delta_\tau&=o(1). \tag{1}
 \end{split}
$$
In particular at almost every retained triangle in the unnormalized sense, every positive fraction of the rows of disagreement carries positive weight. Simultaneously, set
$$
 T_b(p,s)=\frac1n\sum_{\substack{\tau\in\mathcal T\\
                        b(\tau)=b,\ s(\tau)=s}}h_\tau(p).
$$
There are real matrices $P_b^*$ of ranks at most $k_n=n^{o(1)}$ with
$$
 0\le T_b\le1,\qquad
 n^{-3}\sum_{b,p,s}|T_b(p,s)-P_b^*(p,s)|^2=o(1).                  \tag{2}
$$
The rank rate is not prescribed. We require no boundedness of the approximating matrices. Each $T_b$ vanishes unless $p\in A_b$ and **both** $F(p,s),H(s,P_b p)$ are zero. The bound by one follows since $b,s,a$ determine a triangle. This is stronger than an isolated low-rank correlation with the two missing-pair tests. Full recovery of their indicators is not asserted.

## 2. A weighted hinge inequality

For $0\le v_\tau(p)\le1$ on $B_\tau$, chosen arbitrarily and allowed to depend on the whole triangle, put
$$
 d_\tau(x)=n^{-1}\#\{p\in B_\tau:v_\tau(p)\ge x\},\qquad
 \Phi_\tau(v)=\int_0^1 d_\tau(x)^2\,dx
         =n^{-2}\sum_{p,p'\in B_\tau}\min(v_\tau(p),v_\tau(p')).
$$
In particular $\Phi_\tau$ is concave. Use normalized matrix norms $\|L_b\|_{\rm F}^2=n^{-2}\sum_{p,s} L_b(p,s)^2$. Take any fixed $C\ge1$ and $\alpha>0$. For any matrices $L_b$ supported on $A_b\times Y$ with
$$
       \|L_b\|_{\rm F}\le C,\qquad \|L_b/n\|_{\rm op}\le n^{-\alpha},
$$
we claim, uniformly over all these choices and all weights, that
$$
 e_\tau=n^{-1}\sum_{p\in B_\tau}(v_\tau(p)-L_b(p,s))_+,\qquad
 n^{-3}\sum_{\mathcal T}\big(\Phi_\tau(v)/16-e_\tau\big)_+=o(1).
                                                                    \tag{3}
$$

Indeed if (3) fails on a subsequence, some fixed $\epsilon>0$ has $\Omega(n^3)$ occurrences with deficit at least $\epsilon$. The summands are bounded above. Trim to $\|(L_b)_s\|_2\le C'$ at a sufficiently large fixed $C'$, losing at most $(C/C')^2 n^3$ occurrences by the bound on occurrences per $b,s$. Partition the remaining family into a bounded number of classes such that in each class any two functions $d_\tau$ are within $\epsilon$ in $L^1[0,1]$. This follows by recording rounded values on a sufficiently fine fixed grid, using monotonicity and the bound by one. Keep one class of size $\Omega(n^3)$.

Form dense lists at $\Omega(n^2)$ holes $a,b$ as in [masked tests §2](masked-tests.md), starting only with the kept class. Take any fixed positive fraction of these holes and at each such hole any fixed positive fraction of its list. Sample a uniform remaining hole, then a uniform occurrence there. The law has atoms $O(n^{-3})$. At that hole write $q(p)=\mathbb E_s u_\tau(p)$ on $A_b$, and set $\bar d(x)=\mathbb E d_\tau(x)$ over the full sampled law. By [variable tests (4)](../variable-tests.md), for $y\ge0$ fixed,
$$
      \mathbb E\,n^{-1}\#\{p\in A_b:q(p)\le y\}\le4y+o(1).
$$
The negative part of $q$ is negligible in mean and mean square by the same bound at zero. The displayed estimate holds with a uniform additive $o(1)$ for $0\le y\le1$, by monotonicity and finite grids. Thus for every $x$,
$$
 \mathbb E\,n^{-1}\sum_{p\in B_\tau,\ v_\tau(p)\ge x} q_+(p)
           \ \ge\ \int_0^{\bar d(x)/4}(\bar d(x)-4y)\,dy-o(1)
           \ =\ \bar d(x)^2/8-o(1).
$$
This drops the restriction to the level set when charging low values of $q$. It needs no independence of that set from the triangle. Integrate in $x$. Since all the functions are in one class,
$$
      \int_0^1\bar d^2\ \ge\ \mathbb E\Phi_\tau(v)-\epsilon
$$
by the variance identity and the $L^1$ diameter bound.

Use $U_s=-g_c(L_b)_s/C'$ with pointwise multiplication and $g_{c'}$ from a fresh draw at the hole. The mean of $(L_b)_s$ at each hole has norm $o(1)$ by the operator bound and bounded density of the conditional $s$ law. For $p\in A_b$ expand
$$
      -L_b(p,s)u_\tau(p)=-L_b(p,s)+2\,1_{\{u_\tau(p)=-1\}}L_b(p,s).
$$
Multiply by $q$ and take means. We may replace the indicator by $1_{B_\tau}$ at cost $o(1)$ by Cauchy–Schwarz, the trimmed column bound and the two comparison errors. Replacing $q$ by $q_+$ in that term also costs $o(1)$. Therefore
$$
 \begin{aligned}
 C'\mathbb E\langle U_s,g_{c'}\rangle
 &\ge 2\left((\mathbb E\Phi_\tau(v)-\epsilon)/8
                              -\mathbb E e_\tau\right)-o(1)\\
 &\ge 2\left(\mathbb E\Phi_\tau(v)/16+7\epsilon/8\right)-o(1).
 \end{aligned}
$$
The bound is positive independently of the fixed fraction selected. As in [masked tests §4](masked-tests.md), simultaneous covariance selection gives a fixed positive lower threshold outside any prescribed fixed bad-pair tolerance. The mean squared projection of $U_s$ on any space of dimension $\lfloor n^{\alpha'}\rfloor$ depending only on $c$ is $o(1)$ for $0<\alpha'<\min(2\alpha,1)$, by the $(b,s,c)$ atom bound and $n^{\alpha'-2\alpha}=o(1)$ at each $b,c$. The contradiction of [tensor descent §§3–5](../tensor-descent.md) applies, proving (3). All selections used only a fixed number of classes for each fixed contrary tolerance.

## 3. Simultaneous minimization

For fixed $C,\alpha$ minimize over the admissible $L,v$ and maximize over weights $0\le h_\tau\le1_{B_\tau}$ the payoff
$$
 n^{-3}\sum_{\tau\in\mathcal T}
 \left(\frac1n\sum_{p\in B_\tau}
     (v_\tau(p)-L_b(p,s))h_\tau(p)-\Phi_\tau(v)/16\right).
$$
All domains are compact convex sets in finite dimensions and the payoff is continuous, convex in the minimizing variables and linear in the maximizing variables. The maximum at fixed $L,v$ is the expression in (3) with the deficit sign reversed and **without** the positive part. Thus the minimum of the maximum is at least $-o(1)$. By convex minimax a single $h$ attains this bound against all $L,v$. For a direct justification, take a finite net of maximizing strategies controlling the payoff uniformly. The upper set of their payoff vectors, ranging over minimizing strategies and adding the nonnegative orthant, is closed and convex by compactness and convexity. Separate it from the open orthant below the net game value in every coordinate. The normal can be taken nonnegative with sum one, yielding a mixture of net strategies attaining that value against every minimizing strategy. Shrink the net error to zero and use compactness and linearity.

First choose $L=0$ and take $v_\tau=1_E$ separately at a maximizing subset in (1). This proves (1) with an error depending on fixed $C,\alpha$. Second choose $v=0$. Then
$$
                   n^{-1}\sum_b \langle L_b,T_b\rangle_{\rm F}
                                \le o(1)                          \tag{4}
$$
for all admissible $L$. The pairing uses the normalized matrix measure. Take $C=1$ throughout and use the singular tail of $T_b$ at values of $T_b/n$ at most $n^{-\alpha}$, restored to original scaling, as $L_b$. This is feasible because $0\le T_b\le1$ and nonzero singular directions are supported on the active rows. The left side of (4) is exactly the average squared norm of that tail. At most $n^{2\alpha}$ directions remain per matrix. For each fixed $\alpha$ we have both errors tending to zero, with the **same** coefficient $1/16$ in (1). Choose $\alpha\downarrow0$ sufficiently slowly by diagonal selection to get (1)–(2).

For instance, letting $W_b(p,s)=n^{-1}\#\{\tau\in\mathcal T:b(\tau)=b,s(\tau)=s,p\in B_\tau\}$, every family of sets $J_b\subseteq X\times Y$ satisfies
$$
 \mathbb E_{b,p,s} 1_{J_b}T_b \ \ge\
       \frac1{16}\left(\mathbb E_{b,p,s}1_{J_b}W_b\right)^2-o(1).
$$
Use $E=\{p\in B_\tau:(p,s)\in J_b\}$ and Cauchy–Schwarz with $|\mathcal T|\le n^3$. By $0\le T_b\le W_b$, the two sequences of weights thus have vanishing mass on exactly the same families of sets.


## 4. Every dense rectangle in either incident shadow

Let $U\subseteq X$ and $S\subseteq Y$ each have at least $\delta n$ elements for fixed $\delta>0$. For each bit $\iota=0,1$ there is an array $0\le T\le 1_{U\times S}1_{\{F=\iota\}}$ of mean $\Omega_\delta(1)$ along the given sequence, approximable to $o(1)$ normalized $L^2$ error by matrices of rank $n^{o(1)}$. The same statement holds on $YZ$ for $H$. This is a necessary condition under the hypotheses of §1, not a construction of a square satisfying them.

First we record a localized upper bound dual in spirit to [variable tests (1)](../variable-tests.md). For any $D_b\subseteq A_b$, put $d_b=|D_b|/n$. On all but $o(1)$ triangle mass with $m\le M_n=o(n)$ we have
$$
          |B_\tau\cap D_b|/n\ \ge\ d_b^2/(4+d_b)-o(1).            \tag{5}
$$
In detail, if a fixed deficit occurs on positive mass, use these triangles to form dense lists at dense holes $a,b$ as in §2. Write $D^+=\{p\in D_b:g(a,P_b p)=1\}$. By the cut bound on $G$ at $P_b D_b$ and $D_b$ and the $(a,b),(b,c)$ atom bounds, $|D^+|/n=d_b/2+o_{L^1}(1)$ and $n^{-1}\sum_{p\in D_b} g(p,c)=o_{L^1}(1)$. Thus for a fresh draw at the hole, the mean normalized number $v$ of rows of $D^+$ present at $c$ satisfies
$$
          v=(d_b-\mathbb E_s|B_\tau\cap D_b|/n)/2+o_{L^1}(1).
$$
The extra two missing-pair requirements cost $o_{L^1}(1)$ as before. Two independent draws at each hole have mean normalized common-input count with two positive crosses (including repetitions as errors) tending to zero, since their joint symbol atoms are $O(M_n/n^2)$ and $N=O(n^2)$. At each hole the activation estimate of [activation cap §1](activation-cap.md) gives
$$
      v^2\le 2(v-v^2/(|D^+|/n))+\mathrm{err}_{a,b},
$$
where the nonnegative errors have mean $o(1)$ and the quotient is zero at empty $D^+$. In particular $v\le 2d_b/(4+d_b)+o(1)$ in the sense of mean positive excess. For example, multiply through by $|D^+|/n$ and use the positive root bound, with an additive square-root error. This contradicts the retained deficit. Taking fixed deficits down to zero proves (5).

For $\iota=0$, use (1)–(2) on all triangles up to the single cutoff in [marked pivots §1](marked-pivots.md). A positive fraction have $s\in S$, by marking all edges with label in $S$. Use (5) with $D_b=U\cap A_b$. Here $d_b=|U|/(2n)+o_{L^1}(1)$ by the cut bound on $F$ and diffuseness of $b$. Thus $\mathbb E_b T_b$ restricted to $U\times S$ has positive mean bounded away from zero by (1). Its support is contained in $F=0$. To see the rank approximation, sample $\lceil\log n\rceil$ independent uniform indices $b$ and average $P_b^*$ there. The expected squared error relative to $\mathbb E_b P_b^*$ is $O(1/\log n)$ since their mean squared norm is bounded by (2). The systematic error to $\mathbb E_b T_b$ is $o(1)$ in norm by convexity. Some realization works and has rank at most $k_n\lceil\log n\rceil$. Restriction to a rectangle cannot increase rank or error.

For $\iota=1$, choose a typical symbol $t$ with actual matching $M_t:X_t\to Y_t$ such that $|X_t\cap U|,|Y_t\cap S|\ge\delta n/3$ and the angle identity
$$
         F(p,M_t x)+F(x,M_t p)=1
$$
fails for only $o(n^2)$ ordered pairs of rows in $X_t$. Such a $t$ exists by cut discrepancy of $G,H$ and the ordinary angle bound. Use the already proved hole result on the rectangle
$$
             M_t^{-1}(S\cap Y_t)\ \times\ M_t(U\cap X_t).
$$
Send $(p,M_t x)$ to $(x,M_t p)$ by transposition and the two partial bijections, extending by zero elsewhere. The exact weight is bounded and lies in the desired rectangle. Set it to zero on any remaining $F=0$ pairs, losing $o(1)$ in normalized $L^2$ and mean by the angle estimate. Apply only the transpose and relabellings to the low-rank approximation. This preserves the rank bound and gives the result. Exchange $X,Z$ for $H$.

## 5. Spectral mass on almost every internal label

Let $c_0=10^{-3}/2048$. For every fixed $\alpha>0$,
$$
  n^{-1}\#\left\{s:\min\big(\|(f_{>n^{-\alpha}})_s\|_2,
                          \|(h_{>n^{-\alpha}})^s\|_2\big)<c_0\right\}
                                                          =o(1).
$$
Here singular values are for the matrix divided by $n$ and singular components restored to original scaling. Otherwise mark all edges with label in this exceptional set on a positive-mass subsequence. By [marked pivots §1](marked-pivots.md) a positive mass of sublinear triangles has $s$ in the set. Since $m\le n$, this contradicts [masked tests (11)](masked-tests.md) and its full-matrix version, or [ordered descent (11)](../ordered-descent.md). Diagonal selection gives the same conclusion for some sequence of exponents decreasing to zero. This argument uses the identification of the **internal** label and does not follow from a result about middle edges alone.

