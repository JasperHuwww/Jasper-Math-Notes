# A polynomial bound for three actual pair owners at length fifteen

[PROOF, provisional hand proof] This argument quantifies the pinning obstruction. It uses no cut hypothesis and no assumption on the actual four-set count. We use $n$ on each part, the ordinary cube count $\mathcal N$ including repetitions, $R=1+\mathcal N/n^4$, $d=|T|/n^2$, and the count $U_{15}$ of [fifteen rank §1](fifteen-rank.md). All groups of letters are unpinned.

## 1. Statement

There is an absolute $c>0$ such that every nonempty partial Latin table satisfies
$$
    \boxed{\quad R^2(1/2-d)_+
             + R^7\left(\frac1n+\frac{U_{15}}{n^3}\right)
                      \ \ge\ c .\quad}                           \tag{1}
$$
In particular for $d\ge 1/2-c/(2R^2)$ and $R^7=o(n)$ we have $\Omega(n^3/R^7)$ distinct missing triples of cost at most fifteen with all three pair owners. Each such meeting triple determines a unique loose triangle, and the triangle determines it. The conclusion differs from [short triangles §1](short-triangles.md), which gives a larger count over a wider range at cost seventeen. The point of (1) is the shorter length without an assumed lower bound on the fourth-power defect or on an overlap. No effective value for $c$ is needed here.

Argue by contradiction along a sequence on which the left side tends to zero. Write $K=R-1$,
$$
       \Delta=(1/2-d)_+=o(R^{-2}),\qquad
       u=R(n^{-1}+U_{15}/n^3)=o(R^{-6}).
$$
Allow the $|T|\le n^2$ actual triples in the target set $\mathcal U$ in addition to the $U_{15}$ missing ones. Thus $|\mathcal U|\le un^3/R$. All $o$ estimates are along this sequence and allow bounded $R$.

## 2. A cutoff in the normalized experiment

Take the $X$ pages and notation $H_x(D),J_{xs}$ as in fifteen rank. Put $a_x=n^{-3}\sum_D H_x(D)$. Fix $\gamma>0$ small. Call $x$ active if $a_x\ge\gamma$. For uniform $D$ use
$$
        \lambda_D(x)=\frac{H_x(D)}{n a_x}1_{\{x\ {\rm active}\}},
         \qquad b_D=\sum_x\lambda_D(x),                            \tag{2}
$$
with zero on inactive vertices. Unlike the unweighted page law this has marginal exactly $1/n$ on the active set. Its total mass is at most $1/\gamma$. Write $\pi_D=\lambda_D/b_D$ where defined. In the uniform-output posterior experiment of [short triangles §3](short-triangles.md) the ordinary key probabilities are $b_D/n^3$ and the remaining keys are private. Define
$$
   W_{xs}=\frac1n\#\{(x,y,z)\in T:(s,y,z)\in\mathcal U\}.
$$
By Latin uniqueness, $\sum W_{xs}^2\le\sum W_{xs}\le|\mathcal U|/n$. The single-shift success mass $P_X$ of that posterior experiment off private keys is at most
$$
         \mathbb E_D\sum_{x,s}\lambda_D(x)\pi_D(s) W_{xs}
                            \le (1+\gamma^{-1})u^{1/3}.           \tag{3}
$$
Indeed any success costs at most nine. Discard $b_D<\tau$ at cost at most $\tau$. On the rest apply Cauchy in $x$ and then over $D,s$ with weights $\pi_D(s)$. The squared first factor is at most $\mathbb E_D\sum_x\lambda_D(x)^2\le K/(\gamma^2 n)$ by the ordinary cube identity. The squared second factor is at most $\sum W_{xs}^2/(\tau n)$ since $\mathbb E_D1_{b_D\ge\tau}\pi_D(s)\le1/(\tau n)$. The product of the two factors is at most $\sqrt{u/\tau}/\gamma$. Take $\tau=u^{1/3}$.

## 3. Absorbing the private rows

Write $P_X,P_Y,P_Z$ now including private keys and $P_*=\max P_i$ at the same fixed threshold. With $\pi$ the posterior law including private keys let $p(y)=\sum_x\pi(x)F(x,y)$ and $q(z)=\sum_x\pi(x)G(x,z)$. Direct expansion gives
$$
     \mathbb E_\pi(\|p-1/2\|_2^2+\|q-1/2\|_2^2)
                      \le P_X+1/2-d .                            \tag{4}
$$
In fact the mean of $F(x,y)(F(s,y)+G(s,z)-1)$ in the one-shift experiment is $\mathbb E_\pi(\int p^2+\int q^2)-d$, and its positive part before taking means costs $P_X$. All three global normalized degree deviations from half therefore have squared mean at most $P_*+\Delta$, by Jensen on the other axes.

First we show qualitative cut convergence. At any fixed $\gamma$ the private contribution on $X$ is at most $\gamma^{1/4}$. The table on those rows has at most $\gamma n^4$ ordered rectangles on $YZ$ by starting at their output, so its density is at most $\gamma^{1/4}$ by Cauchy twice. Thus (3) and (4), first with fixed threshold and then with threshold going to zero, give degree convergence and $d\to1/2$. For the cut assertion restrict the two draws at each key to a subset, without renormalizing. For the restricted law $\eta$ of mass $b$ use $p_\eta,q_\eta$ defined as above. Expanding yields
$$
 \mathbb E_\pi(\|p_\eta-b/2\|_2^2+\|q_\eta-b/2\|_2^2)
            \le P_X+\frac1n\sum_x|d_x/n-1/2|                     \tag{5}
$$
where $d_x$ is the actual degree. Indeed the correction to the same signed count is $b\sum_x\eta(x)(1/2-d_x/n)$. Taking the same arbitrary row set on all keys and using the uniform marginal bounds both shadow cuts by the square root of the right side. The two successive limits prove cut convergence on every axis. This qualitative conclusion, with no rates, would already follow under just $u=o(1)$ and $\Delta=o(1)$, even using only the nine-slot targets in this step.

Now fix $\alpha=1/100$ and $\gamma=\alpha/200$ for the rest of the proof. Every vertex of degree at least $\alpha n$ is active for all late terms. Indeed all but $o(n)$ partners on either other axis have degree at least $n/4$. For each of the at least $\alpha n-o(n)$ entries with both such partners, the number of rectangles completing that corner on the opposite shadow is at least $(1/32-o(1))n^2$. Apply cut convergence to the two neighbourhoods. This gives the claim. Consequently on any axis the private contribution to $P_i$ is at most
$$
            \frac{\alpha}{(1/2-\alpha)^2}(P_*+\Delta).
$$
The coefficient is below $1/2$. Absorbing it in (3) yields
$$
      P_*=o(R^{-2}),\qquad
      \frac1n\sum_x(d_x/n-1/2)^2=o(R^{-2})                        \tag{6}
$$
on every axis. Also in the posterior experiment with actual $z=T(x,y)$,
$$
      \mathbb E F(x,y)|f(s,y)+g(s,z)|=o(R^{-2}).                  \tag{7}
$$
Indeed the unscaled double-negative mass is at most $P_X+2\Delta$ by the signed count above and (4).

## 4. Costs of moving bounded subprobabilities

Henceforth use (2), always with **uniform** keys. Its pair matrix $A(x,s)=\mathbb E_D\lambda_D(x)\lambda_D(s)$ is $J_{xs}/(n^5 a_x a_s)$ on active vertices and zero elsewhere. Write $B$ for the matrix on $Y$. The row sums are at most $1/(\gamma n)$ and the traces at most $K/(\gamma^2 n)$. In particular the Frobenius norms are $O(\sqrt K/n)$ by positivity. For any one of these matrices transport the two endpoints by the same fresh matching, with zero outside its domain. Average over the fresh letter. Row sums, marginal bounds and Frobenius bounds persist by partial injectivity and convexity. This works also after a second transport.

For zero moves the expectation of the absolute signed degree under $\lambda_D$, on either incident axis with uniform second coordinate, is $o(R^{-1})$. Indeed by (4),(6) its square has mean $o(R^{-2})$ after passing from $\pi_D$ to $\lambda_D$ using $b_D^2\le b_D/\gamma$. The error in (7) for uniform keys and two draws from (2) is still $o(R^{-2})$ by the same domination.

For one or two moves, the mean squared signed degree is $o(R^{-1})$. To verify it, the weighted success bound corresponding to (3) is now $O(\sqrt u)$ by Frobenius Cauchy against $W$ on the new axis, since the cost is at most thirteen. The signed expansion of (5) for the transported law has correction at most $\gamma^{-1}$ times the mean absolute degree deviation, $o(R^{-1})$ by (6). The new marginal is bounded by $1/n$ pointwise. This proves the estimate.

As in [fifteen rank §3](fifteen-rank.md), let $P_D$ be the open three-step matching. Write $m_{DE}=\sum_{y\in\operatorname{dom}P_D}\lambda_E(y)$ with $E$ the independent $Y$ key. The three successive half-mass comparisons give
$$
                      \mathbb E(m_{DE}-b_E/8)^2=o(R^{-1}).       \tag{8}
$$
No small key is divided out.

## 5. The two signed tests with a rate

Use uniform independent $D,E$ and weights $\lambda_D(s)\lambda_E(y)\lambda_E(t)$ on the path $z=P_Dy$. The mass of a three-owner success at $(s,t,z)$ is $O(\sqrt u)$. Indeed its cost is at most fifteen, and the weight array for these targets at fixed $z$ is
$$
           V_z(s,t)=\sum_y \frac{G_7(s,y,z)}{n^4 a_s}
                              1_{\{s\ {\rm active}\}} B(y,t).
$$
The matrix preceding $B$ has operator norm at most $1/(\gamma n)$ since either sum over one target coordinate of $G_7$ is bounded by $n^3$ as in fifteen rank (10). Thus $\sum_z\|V_z\|_{\rm Frob}^2=O(K/n^3)$, proving the bound by Cauchy.

The weighted mass of failures of
$$
                        f(s,t)g(s,z)h(t,z)=-1                    \tag{9}
$$
is $o(R^{-1})$. Expand the success as in fifteen rank §3. Every nonconstant moment of degree below three is bounded by a constant times one of the zero-move mean absolute signed degrees from §4. In detail the $f,fg,fh$ terms use an independent average in $s$ or $t$, followed by dropping the path condition in the absolute bound. For $g$ or $h$ the path endpoint given the key on its averaging side has marginal at most $1/n$ or $1/(\gamma n)$, respectively, by injectivity or the fresh last step. For $gh$ bound the other factor by its total mass. This proves (9) in the claimed error sense.

For fixed $D,E$ let $\epsilon_{DE}$ be the least mass of product-sign errors for $f$ in the measure $\lambda_D\times\lambda_E$. Then $\mathbb E m_{DE}\epsilon_{DE}=o(R^{-1})$. Four-corner errors in the measure with both draws doubled are at most $4b_D b_E\epsilon_{DE}$. On $b_E\le16m_{DE}$ use the preceding estimate. On the complement bound instead by $b_D^2 b_E^2\le 256\gamma^{-2}(m_{DE}-b_E/8)^2$. Thus the total four-corner error is $o(R^{-1})$ by (8). Replacing $f(s,y), f(x,t)$ on $F(x,y)=1$ by (7), using the row-sum bounds on the other pair matrix, gives
$$
                        f(s,t)g(s,z)h(t,z)=+1                    \tag{10}
$$
except at weight $o(R^{-1})$ under $A(x,s)B(y,t)$ with $z=T(x,y)$.

## 6. Overlap without a uniform diagonal bound

Restrict (9) to $H(y,z)=1$ and denote the owner by $x$. At this same quadruple $(x,y,s,t)$, the two weights from (9),(10) are
$$
        P=\frac{G_7(s,y,z)}{n^4 a_s}1_{\{s\ {\rm active}\}} B(y,t),
             \qquad Q=A(x,s)B(y,t).                              \tag{11}
$$
Their common mass $\sum\min(P,Q)$ is $o(R^{-1})$ since the required signs are opposite.

We prove a lower bound of order $1/R$. Consider first the weights $G_7(s,y,z)/n^5$ on $(x,y,s)$ with $H(y,z)=1$. They have total at least $d^8$ by summing the squares of the page counts at each key and using the shadow rectangle lower bound. Their $x,s$ marginal is $J_{xs}/n^5$. Each single-vertex marginal is at most $1/n$, since an entry at a specified page corner fixes two inputs, leaving at most $n^2$ choices for that page and $n$ for its partner. Discard inactive $x,s$ at cost $o(1)$.

Write $w_y=n\sum_t B(y,t)$. For the active $y$ with $w_y<\eta$, making up a set $U$, we have
$$
        (|U|/n)^2=(\mathbb E_E\lambda_E(U))^2
             \le\mathbb E_E b_E\lambda_E(U)\le\eta |U|/n.
$$
Thus the loss on $w_y<\eta$ is at most $\eta+o(1)$. The loss on $J_{xs}<\eta n^3$ is at most $\eta$. The loss on $G_7(s,y,z)>C R n^2$ is at most $1/C$ by $\sum G_7^2\le K n^7$ from [five and seven (2)](five-seven.md). Fix $\eta>0$ sufficiently small and $C$ sufficiently large. A fixed positive mass remains. On this set summing $P$ in $t$ multiplies the initial weight by $w_y/a_s\ge\eta$, and pointwise $P\le (CR/\eta)Q$ by (11), since $a_x\le1$. This contradicts the upper bound on the common mass and proves (1).

The $1/n$ term includes actual targets. The argument does not remove that term when $R$ is large. It also does not assert that a short loose triangle has an occupied pair of tips.

## 7. Separate the true diagonal

The following two improvements supersede (1). Use
$$
     \Delta_{\rm loc}=\max_{\text{three parts}}
              \frac1n\sum_x(1/2-d_x/n)_+.
$$
With absolute positive constants (possibly different), one has
$$
 \begin{split}
 R^2\Delta+R^5/n+R^7 U_{15}/n^3&\ \ge\ c_1,\\
 R^2\Delta_{\rm loc}+R^3/n+R^5 U_{15}/n^3&\ \ge\ c_2 .             \tag{12}
 \end{split}
$$
In the second line the average of the positive deficits is important. For example on a regular half table with $R^3=o(n)$ the lower bound is $\Omega(n^3/R^5)$.

For the first line suppose the left side tends to zero. Set $u_0=RU_{15}/n^3=o(R^{-6})$. In (3) use $u_0$ for the missing part only, with zero charge if that set is empty. The ordinary-key diagonal costs at most
$$
                 \mathbb E_D\sum_x\lambda_D(x)\pi_D(x)
                      \le (\mathbb E_D\|\lambda_D\|_2^2)^{1/2}
                      \le \sqrt{K/n}/\gamma=o(R^{-2})
$$
by the first size condition. No off-diagonal shift of an actual entry gives another actual entry. This proves the required estimate in §3. Every later use of $\sqrt u$ requires only $o(R^{-1})$, which holds for $u=u_0+R/n$. The rest of the proof applies.

For the second line assume instead its left side tends to zero, so $\sqrt{u_0}=o(R^{-2})$ and $K/n=o(R^{-2})$. The qualitative argument in §3 still applies and we use the same fixed $\gamma$. In §§4–6 replace (2) by
$$
                     \lambda_D(x)=H_x(D)/n
$$
for **all** vertices. This removes every $a_x,a_s$ divisor and every active-set condition in those sections. The mass cap is one and the marginal is bounded by $1/n$, which suffices. For zero moves the success against missing targets is at most $\sqrt{u_0}$ by Frobenius Cauchy, and against actual targets at most $\operatorname{tr} A=K/n$. In the signed expansion of (5) with this law the correction from above is at most $\Delta_{\rm loc}$. The sum of the two squared signed degrees is therefore $o(R^{-2})$, and the negative error in the count is at most the positive error plus $\Delta_{\rm loc}$. This gives the raw version of (7) at the same rate. For the later estimates $\sqrt u=o(R^{-1})$ suffices as before. In §6 for $w_y<\eta$ restrict the estimate to $U$ consisting of those $y$ with $a_y\ge\gamma$. Now $\mathbb E_E\lambda_E(U)\ge\gamma |U|/n$, giving $|U|/n\le\eta/\gamma^2$. The remaining $y$ are $o(n)$ by the qualitative cut calculation. This proves the second line.

There is also a direct check on the repeated targets in §5. In the raw laws the mass of $(s,t,z)\in T$ is
$$
       \frac1{n^9}\sum_{y,t} (J^Y_{yt})^2\le K/n ,
$$
where $J^Y$ is the Gram matrix at the $Y$ output. Indeed $\sum_{s,z}G_7(s,y,z)T(s,t,z)=J^Y_{yt}$ by closing the $Y$ page, and the raw pair matrix is $J^Y/n^5$. Use the operator norm bound $n^4$ and trace $K n^4$. This identity does not require distinct labels.

## 8. Scope of the asymptotic alternatives

The qualitative part of §3 with $u=o(1)$ proves the cut assumption of [fifteen rank](fifteen-rank.md) directly from $K=o(n)$, $\liminf d\ge1/2$ and $U_9=o(n^3/K)$. It gives $d\to1/2$. Here $K$ stays bounded below by the shadow rectangle density. In particular every result of that note, [fifteen pins](fifteen-pins.md) and [fifteen labels](fifteen-labels.md) applies with just $\liminf d\ge1/2$, $K=o(n)$ and $U_{15}=o(n^3/K)$, retaining the separate four-set assumption where it is used. Section 3 uses only the page identities, without the rank-one conclusion.
