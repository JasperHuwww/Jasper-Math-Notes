# Individual columns at small relative loss

[PROOF, provisional hand proof] A fixed-position refinement of [one-mark chains](one-mark-chains.md) gives a linear deletion cost, valid even when the weighted density tends to zero. This applies to general partial Latin rectangles. In [matching shadow](matching-shadow.md) it permits deletion of $O(\Gamma/d)$ column mass, which is sharp in order.

## 1. Statement

Use the weighted notation of [weighted shadow §§1–2](weighted-shadow.md). A uniform vertex $x$ is taken in the union of the two large parts, and $F_i(x)$ denotes activity on whichever side contains $x$. Write $x_i$ for the opposite vertex on its matching edge if active, $d_i=\mathbb E_x F_i(x)$ and $r=\sum_i\pi_iF_i$. All pair costs here are averaged over both sides. For fixed $i,j$ let
$$
 \begin{split}
 c_{ij}&=\mathbb E_x F_i(x)F_j(x),\\
 L_{ij}&=\mathbb E_x F_i(x)F_j(x)(F_j(x_i)+F_i(x_j)),\\
 Q_{ij}&=\mathbb E_x F_i(x)F_j(x)F_j(x_i)F_i(x_j).
 \end{split}
$$
Tests involving an undefined neighbour are set to zero. The first three moments of $r$ are $d,a,b$ with $d>0$. Define $P=\mathbb E_{i,j}Q_{ij}$ for independent indices of law $\pi$, and $\Gamma=9d/2-6a-b+4P$. Let $\gamma(i,j,k)$ be the same statistic on the list of three matchings with **distinct sample positions** in each average, even if some underlying matchings coincide. It is nonnegative by [one-mark chains (1)](one-mark-chains.md). Put $G_i=\mathbb E_{j,k}\gamma(i,j,k)$ so that $\mathbb E_i G_i=\Gamma$.

There is an absolute $c_*>0$ such that for every three distinct indices $i,j,k$,
$$
   \boxed{\quad \Gamma+G_i+G_j+G_k+L_{ij}+L_{ik}+Q_{jk}
                                         \ \ge\ c_*d .\quad}      \tag{1}
$$
No equation between the labels is required. The proof gives existence of the constant.

For example, consider a partial Latin table with zero nonrepeated hit count at the two large parts, so $Q_{jk}=0$ at distinct labels. Delete columns of total weight at most $8\Gamma/(c_*d)$. Among the rest the pairs with $L_{ij}<c_*d/8$ form a matching. Indeed if $\Gamma\ge c_*d/8$ one may delete all columns. Otherwise delete just those with $G_i\ge c_*d/8$ and apply (1). In the overlay of two distinct columns of a partial Latin table, each three-edge path contributes two to the sum defining $2n L_{ij}$, one at each interior vertex. Thus every retained pair apart from a matching has at least $c_*dn/8$ such paths. Under the assumed two-pivot avoidance each path of length three is a component, since a path of length four or a four-cycle gives a hit.

## 2. The size of the opposite list at one specified position

Fix a width $w\ge3$ and a deterministic list of that width. Designate position 1. Let $K$ be the number of active positions at $x$, $I$ the event that position 1 is active and $T$ the number of active positions at its opposite vertex on $I$. Let $d_1$ be its density, and let $\bar d$ be the mean density of the remaining $w-1$ positions. Put $e=d_1-\bar d$. Write $\Gamma_{\rm list}$ for the distinct-position statistic at width $w$. For $1\le a,b\le w$ we have
$$
 \Pr[I,K=a,T=b]
   = \frac{2(\bar d-e)}{w(w+1)}1_{\{a+b>w\}}
       +\frac{2e}w1_{\{a+b=w+1\}} + O_w(\Gamma_{\rm list}).        \tag{2}
$$
The main term is allowed to be signed. In particular at equality the full size-pair law at a specified position is forced.

To see this, put $A_a=\Pr[I,K=a]$ and $B_p=\Pr[I^c,K=p]$. The reference law in [one-mark chains (6), (9)](one-mark-chains.md) gives for $a,p\ge1$
$$
 A_a=\frac{2((\bar d-e)a+(w+1)e)}{w(w+1)}+O_w(\Gamma_{\rm list}),
 \qquad
 B_p=\frac{2(\bar d-e)(w-p)}{w(w+1)}+O_w(\Gamma_{\rm list}).        \tag{3}
$$
Indeed in a uniform $a$-set containing position 1 the expected sum of the densities is $a\bar d+e$. This computes $A_a$, and subtraction from the total mass on the layer gives $B_a$.

The crucial identity is, for $a+p>w$,
$$
     \Pr[I,K=a,T>p]=B_p+O_w(\Gamma_{\rm list}).                    \tag{4}
$$
Count directed edges with starting size $a$, terminal size $p$, first position active at the start and inactive at the end. Count all edge labels, with unit weight per label and normalization by the number of vertices. At an ideal start with $K=a$ the opposite lists have exactly the sizes $w-a+1,\ldots,w$, one of each. They are nested. At an active first position it belongs to its own opposite list and to every larger list, and is absent from every smaller one. Thus the count at ideal starts gives the left side. At an ideal end of size $p$ with the first position inactive, every opposite list contains that position and there is exactly one list of size $a$. Reversal gives the right side. By [one-mark chains (4)](one-mark-chains.md) the exceptional vertices have mass at most $\tfrac23(w)_3\Gamma_{\rm list}$, each costing at most $w$ in either count. This proves (4).

For $a+b\ge w+2$, difference (4) at $b-1,b$. For $a+b=w+1$, subtract (4) at $b$ from $A_a$, allowing the $O_w(\Gamma_{\rm list})$ mass at sizes below $w-a+1$. That mass is exceptional already by the ideal size list. Substituting (3) proves (2).

## 3. Two limiting measures

Consider a sequence with $\Gamma/d\to0$, allowing $d\to0$. For any index sequence $i$ with $G_i/d\to0$, sample position 1 as $i$ and use $w-1$ independent fresh positions with law $\pi$. The expected $\Gamma_{\rm list}$ is
$$
                      (3/w)G_i+(1-3/w)\Gamma .
$$
This follows by checking if the three sampled positions include position 1. In (2)–(3) the leading terms are linear in the densities, so after averaging replace $\bar d$ by $d$ and $e$ by $d_i-d$. Since $B_1\ge0$, at fixed width three we get $d_i/d\le2+o(1)$. Write $d_i/d\to1+u$ after a subsequence. Nonnegativity of the limiting boundary mass in (2) for every fixed $w$, followed by $w\to\infty$, gives $u\ge0$. Thus $0\le u\le1$.

Write $\Lambda$ for the uniform probability measure on the upper triangle $s+t\ge1$ in the unit square and $\Lambda_0$ for the law of $(s,1-s)$ with $s$ uniform on the interval. We have the weak limit of finite measures
$$
   \frac1d\,\mathbb E_x F_i(x)\delta_{(r(x),r(x_i))}
                 \ \longrightarrow\ (1-u)\Lambda+2u\Lambda_0.     \tag{5}
$$
In fact, for fixed $w$ the law of $(K/w,T/w)$ on $I$ in units of $d$ converges by (2) to the discrete mixture with weights $1-u,2u$ on the uniform triangular array and its first antidiagonal. Conditional on $x$ active, the two size proportions are the averages of one fixed one and $w-1$ independent pairs of bits with respective means $r(x),r(x_i)$. Thus their mean absolute errors are $O(1/\sqrt w)$ per coordinate. After normalization this is still $O(1/\sqrt w)$ for the integral against any fixed Lipschitz test because $d_i/d$ stays bounded. Let $w\to\infty$ after the sequence limit. The two arrays converge by Riemann sums. This proves (5). In particular the first marginal has density $2(s+u(1-s))$ in the same units.

Unconditionally the law of $r$ in units of $d$, restricted to any interval $[t,1]$ with $t>0$, converges to $2\,ds$ there. Indeed [triangle coupling (2)](triangle-coupling.md) gives the limiting law $2s\,ds$ when biased by $r/d$, since $\delta\le\Gamma$. Divide by $s$ on the interval. No unweighted assertion at zero is needed.

## 4. A nearly absent path forces ordinary column densities

Suppose also $G_j/d\to0$ and $L_{ij}/d\to0$. Pass to limits $u_i,u_j$ as in §3. Averaging the two pair equations in [weighted shadow (1)](weighted-shadow.md) yields
$$
       4c_{ij}\le d_i+d_j+L_{ij},\qquad 3c_{ij}\le d_i+d_j+Q_{ij}. \tag{6}
$$
For $u=u_i+u_j$ we claim $u=0$. Otherwise, for any fixed $t>0$, use $F_iF_j\ge F_i+F_j-1$ on $r\ge t$. The marginal limits yield
$$
  \frac{2+u}{4}\ \ge\ \limsup c_{ij}/d
                  \ \ge\ 2\int_t^1 (2s-1+u(1-s))\,ds .            \tag{7}
$$
At $t=1/2$ the integral with its factor two equals $(2+u)/4$ exactly. The integrand at $1/2$ is strictly positive if $u>0$, so taking $t$ slightly smaller contradicts (7). This proves the claim. It is important here to allow the pinned column to have a different limiting density **before** imposing the pair hypothesis.

## 5. The common predictor and the path bound

If (1) failed, there would be a sequence with every summand on the left $o(d)$. Apply §§3–4 to both arms to have $u_i=u_j=u_k=0$. Set $s=r(x)$, $t=r(x_i)$, $J=1_{\{s\ge1/2\}}$ and $C_{ij}=\mathbb E_x sJ(1-F_i)(1-F_j)$. Changing ends on $i$ gives
$$
 \begin{split}
 \mathbb E_x F_i F_j(s-t)
  &\ge 2\mathbb E_x sF_iF_j-\mathbb E_x sF_i-L_{ij}\\
  &\ge 2\mathbb E_x sJ(F_i+F_j-1)+2 C_{ij}-\mathbb E_x sF_i-L_{ij}\\
  &=(1/6+o(1))d+2C_{ij} .
 \end{split}                                                     \tag{8}
$$
Indeed $F_j(x_i)\le1-F_j(x)+F_j(x)F_j(x_i)$ on active $i$, and the overlap costs at most $L_{ij}$. The first expectation in the second line, before doubling, divided by $d$ tends to $2\int_{1/2}^1s(2s-1)\,ds=5/12$. The last vertex moment divided by $d$ tends to $2/3$.

By (5), $\mathbb E F_i(s-t)_+=(1/6+o(1))d$. Hence $C_{ij}=o(d)$ and
$$
            \mathbb E F_i\,|s-t|\,|F_j-1_{\{s>t\}}|=o(d).
$$
The limiting triangle has zero diagonal mass, so the factor $|s-t|$ can be dropped by first restricting to $|s-t|\ge\epsilon$ and then taking $\epsilon\downarrow0$. At an inactive $i$ on the high half, failure of $F_j=1$ costs at least $1/2$ in $C_{ij}$. We conclude that
$$
           \mathbb E J|F_j-(1-F_i+F_i1_{\{s>t\}})|=o(d).
$$
Exactly the same predictor works for $k$. Consequently
$$
          c_{jk}\ge \mathbb E JF_j-\mathbb E J|F_j-F_k|
                       =(3/4+o(1))d.
$$
This contradicts the second inequality of (6), which gives at most $(2/3+o(1))d$ by $Q_{jk}=o(d)$. Thus a positive absolute constant in (1) exists.

## 6. Consequences on one set and sharpness of the deletion order

In the setting of [matching shadow](matching-shadow.md), $Q_{jk}=0$ at distinct labels under zero count, and $L_{ij}=0$ whenever $ij$ is covered. Thus the induced shadow has maximum degree one after deletion of mass $O(\Gamma/d)$. Given a random path of two edges in the shadow, with $\Pr[v\text{ is used}]\le C\pi_v$ at each $v$, averaging (1) gives directly
$$
                       \Gamma\ge c_*d/(1+C).                      \tag{9}
$$
The same statement holds on partial Latin tables if the path edges have no three-edge components and distinct columns have zero reciprocal count at both large parts. The zero-count hypothesis lets one compute $\Gamma$ with just the diagonal term $P$.

To check the order of deletion, take the signed matching construction of [matching shadow §5](matching-shadow.md) and add a single isolated three-point block on fresh points. Give these three points total mass $p$ split equally and multiply the original weights by $1-p$. Choose $p\to0$, $m\ge1/p$. The disjoint union still has zero count. Indeed any three distinct linear triples cover at least six vertices. Its weighted density tends to $1/2$ and $\Gamma=O(1/m+p)=O(p)$ since the new three-point sampling event costs $O(p)$ in a three-position sample and the ambient mass change is $O(1/b_m)$. Reducing the induced shadow to maximum degree one requires deleting at least $p/3$ on those three points and this suffices. Hence the order $\Gamma/d$ cannot be replaced by $o(\Gamma/d)$ uniformly. The zero-count examples remain sparse on the whole ground set.

## 7. A finite constant

Here is a separate finite proof of (1) from §2. One may take
$$
                              c_*=10^{-30}.
$$
The value is deliberately conservative. Suppose the left side in (1) is at most $c_*d$. Use $w=20001=2m+1$ and draw **one common list** of $w-1$ fresh positions. Put $s(x)=(1+\#\text{active fresh positions at }x)/(w+1)$. Write $J=1_{\{s\ge1/2\}}$ and $t=s(x_i)$ at an active $i$. Use units of $d$ throughout this section, writing $\langle f\rangle=\mathbb E f/d$ with the expectation over the uniform vertex and the fresh list.

For $h=i,j,k$ put $u_h=d_h/d-1$. The following three reference rules have error at most $\zeta=10^{-9}$ each in total absolute mass. Write $a=(w+1)s\in[1,w]$ for the grid index.

* The mass $\langle 1_{\{(w+1)s=a\}}\rangle$ at each $a\ge2$ is modeled by $2/w$. We make no assertion at $a=1$.
* With factor $F_h$ the mass at $a$ is modeled by $A_a(u_h)=2(s+u_h(1-s))/w$ on the whole grid.
* With factor $F_h$ the joint mass at $(a,b)$ for $s(x),s(x_h)$ is modeled by (2) divided by $d$, with $\bar d/d=1$ and $e/d=u_h$.

Indeed for a deterministic list let $E$ be the mean number of edits in [one-mark chains (4)](one-mark-chains.md). The reference law has total absolute error at most $4E$, and the nonideal vertices have mass at most $E$. In (4) above, summing the absolute errors over $(a,p)$ costs at most $4wE$ before replacing $B_p$ by its reference value. Each exceptional start or end contributes at most $w$ to both the list count and its comparison, summed over all bins. Replacing $B_p$ costs at most $4wE$ more. Differencing the tails charges each error at most twice, the $A_a$ terms cost at most $4E$, and all the subdiagonal mass together with its boundary correction costs at most $2E$. Hence the total absolute error in (2) is at most $(16w+6)E\le 20w^4\Gamma_{\rm list}$. Use §3 to average, and for the first rule use the list of $w-1$ positions without any pin. The three errors in units of $d$ are bounded by $20w^4 c_*<\zeta$ as claimed.

The second rule at $a=1$ gives $u_h\ge-0.001$. On either arm $ih$ with $h=j,k$ put $u=u_i+u_h$. Use the enlarged band $a\ge m+1-R$ with $R=200$. By (6), and $F_iF_h\ge F_i+F_h-1$ on this band,
$$
 \frac{(m+1+R)(m-R)}{w(m+1)}
 +\frac{(m+1+R)(m+2+R)}{2w(m+1)}u
                 \ \le\ \frac{2+u}{4}+4\zeta .
$$
Here the left side sums $A_a(u_i)+A_a(u_h)-2/w$ over the band. The coefficient of $u$ on the left exceeds $1/4$, and substitution gives $u<0.03$. Thus all three $u_h$ lie between $-0.001$ and $0.031$.

Define for each retained column $h$ the quantity
$$
 Z_h=\left\langle F_h(s-s(x_h))_+ +sF_h-4sJF_h+2sJ\right\rangle .
$$
Its reference value is affine in $u_h$. At $u_h=0,1$ respectively the values are
$$
                 \frac{3/4-1/(2(w+1))}{w},\qquad -\frac1w .
$$
For clarity, these values follow by summing over $a=1,\ldots,w$ the terms
$$
 \frac{(1-u_h)v(v+1)}{w(w+1)^2}
     +\frac{2u_h v}{w(w+1)}
     +\frac{a}{w+1}\left((1-4J)A_a(u_h)+4J/w\right),
 \qquad v=(2a-w-1)_+ .
$$
The first two terms sum the positive difference along the triangle and its boundary. The last term uses $J=1_{\{a\ge m+1\}}$. The error is at most $8\zeta$, giving $Z_h<0.000038$.

For an arm $ih$, use
$$
 V_{ih}=\langle F_i|s-t|\,|F_h-1_{\{s>t\}}|\rangle,\qquad
 C_{ih}=\langle sJ(1-F_i)(1-F_h)\rangle .
$$
Apply the first two lines of (8) in both directions, charging the two directed overlaps separately so their sum is $L_{ih}/d$. Subtraction from the positive parts gives
$$
        V_{ih}+V_{hi}+4C_{ih}\le Z_i+Z_h+L_{ih}/d<0.000077 .
$$
On $J=1$ where $F_i=0$, a disagreement of $F_j,F_k$ costs at least $1/2$ in $C_{ij}+C_{ik}$. Where $F_i=1$ it costs at least $|s-t|$ in $V_{ij}+V_{ik}$. Consequently for $\epsilon=0.01$,
$$
 \epsilon\langle J|F_j-F_k|\rangle
       \le 0.000154+\langle F_i(\epsilon-|s-t|)_+\rangle
       < 0.000154+0.00042 .
$$
The last estimate bounds the integrand by $\epsilon$ on $|a-b|<\epsilon(w+1)$. The upper bound on the mass there is
$$
 \frac{2(1.001)}{w+1}(2\epsilon(w+1)+1)
       +\frac{2(0.031)}w(\epsilon(w+1)+1)+\zeta <0.042 .
$$
For the second term we used the number of grid points in that strip on the antidiagonal. Each of $\langle JF_j\rangle,\langle JF_k\rangle$ exceeds $0.749$ by summing the second rule. The identity $2F_jF_k=F_j+F_k-|F_j-F_k|$ now yields $c_{jk}/d>0.72$, whereas (6) gives $c_{jk}/d\le (2.062+c_*)/3$. This proves the claimed finite version.

[DATA] [Local checker](code/check_codex_pinned_columns.py) verified (2) and (4) at 4032 bins on both sides of distinguished-column examples of widths three through nine. The script separately sums the certificate in §7 over all 20001 rank values with integer denominators and verifies its scalar bounds by rational arithmetic. It does not enumerate tables of that width or certify the hand argument.
