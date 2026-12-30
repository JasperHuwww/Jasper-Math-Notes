# Clipped means on both sides of a matching

[PROOF, provisional hand proof for independent audit] This gives the endpoint $p=1$ of [paired budget (3)](paired-budget.md). It uses the squared case of that note. The new ingredient is a family of convex energies at different clipping levels. All the levels use the same pairs of bins on each matching. Their **total** additive cost at one refinement is proportional to the density deficit. A finite averaging argument then bounds the first moment after just $O(\log(1/\epsilon))$ refinements.

## 1. Statement

Use parts $X,Y,Z$ of sizes $a,b,c$, with $n=\max(a,b,c)$, $b,c\ge n/5$. Let $F,G$ denote the pair shadows on $XY,XZ$ and $f=2F-1,g=2G-1$. Use $Q_Z,Q_Y$ including the repeated pairs of matched cells, as in paired budget. In a nonempty partial Latin table set
$$
 v=\frac{a^2\min(b,c)}{Q_Z+Q_Y},\qquad h=\log^*v-\log^*\max(K,n/a).
$$
Use binary iterated logarithms stopped at one. Assume
$$
 \begin{split}
       h\to\infty,\quad \epsilon\to0,\quad\log(1/\epsilon)=o(h),\\
                 \mathbb E f,\ \mathbb E g\ \ge -O(\epsilon).
 \end{split}                                                          \tag{1}
$$
For any partition of $X$ into at most $K$ classes, let $u_R(y)$ and $v_R(z)$ be the averages over $x\in R$ of $f(x,y)$ and $g(x,z)$ respectively. Use weights $r/a$ for $r=|R|$, and uniform probabilities on the other axes. Then
$$
 \boxed{\quad \mathbb E |u_R(y)|+\mathbb E |v_R(z)|=O(\epsilon),
       \qquad \mathbb E (u_R(y))_++\mathbb E(v_R(z))_+=o(\epsilon).\quad} \tag{2}
$$
The positive part here is **inside** the column average. The two partitions can also be chosen separately by applying the result twice. Section 6 gives the uniform coefficient versions. No count at $X$ is assumed.

## 2. A finite inequality for dyadic levels

For $0<s\le1$ let
$$
 T_s(t)=\max(-s,\min(s,t)),\qquad
 \phi_s(t)=t^2-(|t|-s)_+^2 .
$$
Thus $\phi_s'=2T_s$. Its convexity remainder satisfies
$$
 D_s(x,u)=\phi_s(x)-\phi_s(u)-2T_s(u)(x-u)
                    \ \ge\ |T_s(x)-T_s(u)|^2.                       \tag{3}
$$
Indeed their difference is $2(x-T_s(x))(T_s(x)-T_s(u))\ge0$. For fixed $x\in[-1,1]$ this remainder is $4$-Lipschitz in $u\in[-1,1]$, by differentiating on the three pieces. We will apply Jensen in $x$ **before** clipping.

Write $L=\lceil\log_2(1/\epsilon)\rceil$, $s_k=2^{-k}$ for $0\le k\le2L$. At a partition indexed by $j$ define
$$
 H_{j,k}=\frac{\mathbb E\phi_{s_k}(u)}{s_k}, \qquad
 A_{j,k}=\mathbb E T_{s_k}(u)^2 .
$$
Here $u=u_R(y)$, changing with $j$. For any $k>0$ and $s=s_k$,
$$
 0\le H_{j,k}-H_{j,k-1}\le A_{j,k}/s,\qquad
           2\mathbb E|u|-s\le H_{j,k}\le2\mathbb E|u|.              \tag{4}
$$
The difference at a single absolute value $x$ is $x^2/(2s)$ for $x\le s$, $2x-s-x^2/(2s)$ for $s\le x\le2s$, and $s$ above that. Refinement of the row partition increases every $H_{j,k}$.

We need the following implication, also for arrays unrelated to Latin tables. Suppose $H_{j,0}\le C_0\epsilon$, $0\le H_{j,k}\le2$, and a fixed $C\ge1$ gives for $1\le k\le2L$
$$
 H_{j,k}-H_{j,k-1}\le C(H_{j+1,k}-H_{j,k})+b_{j,k},
 \qquad b_{j,k}\ge0,\quad \sum_{k=1}^{2L}b_{j,k}\le C_0\epsilon .     \tag{5}
$$
Only $j<J=\lceil 16(C+1)L\rceil$ is needed. By monotonicity in $j$, with $\theta=1/(C+1)$,
$$
 H_{j,k}\le (1-\theta)H_{j+1,k}+
            \theta H_{j+1,k-1}+\theta b_{j,k}.
$$
Start $k$ uniformly on $\{L+1,\ldots,2L\}$, and at each step independently decrease by one with probability $\theta$, stopping at zero. At each positive index the probability at any time is at most $1/L$, by conditioning on the total number of decrements of the unstopped walk. The expected total additive cost is at most $J\theta C_0\epsilon/L$. The chance of failing to reach zero is at most
$$
        \Pr(\operatorname{Bin}(J,\theta)<2L)
        \le 2^{2L}(1-\theta/2)^J\le 2^{2L} e^{-8L}\le\epsilon .
$$
Thus the average of $H_{0,k}$ over the starting interval is $O(\epsilon)$. Equation (4) gives $\mathbb E|u|=O(\epsilon)$. A bound of $O(\epsilon)$ on **each** $b_{j,k}$ separately would lose a logarithm in this argument.

## 3. A single refinement for all levels

Use $m$ for the current number of row classes. In this section and §4 all estimates will be uniform for the first $O(L)$ steps, with fixed implied constants in the number of steps. Starting from a partition in §1, a fixed number of further runs of $O(L)$ steps is also allowed.

Refine the rows until the new row means $f_0(x,y)$ at individual columns satisfy
$$
            \|f-f_0\|_\square\le \xi=\epsilon^{20} a/(m^2 n)
$$
in the normalized rectangle cut norm. A witnessing rectangle splits the current partition by its row set and increases the squared norm by at least $\xi^2$ by orthogonal projection. The new size is at most $m 2^{1+\xi^{-2}}$. We may take the common refinement by doing the same for $g$ and accepting cut error $2\xi$ on the first sign. Alternatively continue splitting on either failure until both pass, using at most $2/\xi^2$ splits. This increases the iterated logarithm of $100mn/(a\epsilon)$ by a bounded amount. In particular every encountered partition, including the last refinement, still has height at least $h-o(h)$ in (1), and $m/(\epsilon^C v)\to0$ for every fixed $C$.

We record the exact input needed from paired budget (2), (7)–(9). For any such current partition,
$$
 \mathbb E u^2+\mathbb E v_R(z)^2=O(\epsilon),\qquad
 \mathbb E_R\frac{Q_Z(R)+B_Z(R)}{br^2}=O(\epsilon).                    \tag{6}
$$
Here the two counts restrict both rows to $R$, and $B_Z$ counts both-absent angles. The same holds with the other pivot. In fact on classes $r\ge\epsilon^2 a/m$ the $Q_Z$ contribution is at most $m/(\epsilon^2v)$ and smaller classes have total weight at most $\epsilon^2$. The product term of paired budget (7) has absolute class mean $O(\epsilon)$ after replacing by the two refined means. To justify this, use the cut replacement of (8) there at the smaller $\xi$ above and the two degree bounds $r$ in (9) there. The two squared norms on the refinement are $O(\epsilon)$ by paired budget (2). The bound on $B_Z$ now follows by averaging (7) there and using (1). All constants can be taken uniformly, since any contrary choices of the step indices give partitions meeting the same height condition. In particular we are not summing a qualitative error from that result over levels.

For $R,z$ take the image $C_z$ of the restricted matching $P_z$ and let $\lambda_z=|C_z|/r$. Use the following measure on $R,z,y,d$ for $y,d\in C_z$,
$$
        \int W\,d\mu=\sum_R\frac ra\frac1{br^2}
                              \sum_z\sum_{y,d\in C_z} W(R,z,y,d).
$$
The first cross sign is $f(P_z^{-1}d,y)$ and the reverse is $f(P_z^{-1}y,d)$. The marginal on $(P_z^{-1}d,y)$ is dominated by uniform probability on $X\times Y$. At fixed $x\in R,y$ there are at most $r$ choices of $z$ with $y\in C_z$, by Latin injectivity. This also proves $\mu(1)\le1$.

Partition each $C_z$ according to $u_R(y)$ in intervals of length at most $\beta=\epsilon^5$. Use the **same bins at every level**. On a product of two nonempty bins let $p$ be the average first cross sign, $p^*$ the average reverse sign and $q$ the fraction with both signs equal. Use $p_0,p_0^*$ for the averages with $f_0$. All five functions are constant on each of these products. We have
$$
  |p+p^*|\le2q,\qquad \int q\,d\mu=O(\epsilon),\qquad
                   \int |p-p_0|\,d\mu=O(\epsilon^2).               \tag{7}
$$
For the last estimate we will use $O(\epsilon^8)$ on retained classes $r\ge\epsilon^2 a/m$. Indeed at fixed $R,z$ each product is a rectangle in the original row-column coordinates. Summing its absolute error before normalization costs at most $ab\xi$. There are $O(\beta^{-2})$ products. Thus on the retained classes the normalized error is at most
$$
    O\left(\frac{\xi c m^2}{\beta^2\epsilon^2 a}\right)=O(\epsilon^8).
$$
Smaller classes cost $O(\epsilon^2)$ in mass. The estimates for the reverse are identical.

## 4. Paying once for all exceptional angles

Use $s=s_k$ and temporarily suppress $j,k$. The gain in unnormalized energy is
$$
        D=\mathbb E D_s(f_0,u)=s(H_{j+1,k}-H_{j,k}).
$$
The linear term vanishes by conditional expectation within each old class. We claim
$$
           \int |T_s(u_R(y))-T_s(p_0)|^2\,d\mu
                             \le 2 D+O(\beta).                     \tag{8}
$$
In each bin product fix a representative old mean in the first bin. Change $u_R(y)$ to that value in the remainder at cost at most $4\beta$. Average the first variable of $D_s$ by convexity, giving the remainder at $p_0$. Apply (3) and change back in the clipped square using $|T_s(u)-T_s(u')|\le\beta$. Finally use the marginal bound on the nonnegative remainder. This argument does not commute a nonlinear clipping operation through an average.

The clipped error between $p_0$ and $p$ has integrated square $O(\epsilon^8+\epsilon^2 s^2)$ by (7), using $|T_s(p_0)-T_s(p)|^2\le2|p_0-p|$ on retained classes and $4s^2$ elsewhere. Oddness and contraction give $|T_s(p)+T_s(p^*)|\le 2\min(s,q)$. Applying (8) to both coordinates and using the squared triangle inequality gives
$$
   \int \big(T_s(u_R(y))+T_s(u_R(d))\big)^2\,d\mu
        \le C_1\left(D+\beta+\epsilon^8+\epsilon^2 s^2
                                    +\int\min(s,q)^2\,d\mu\right).   \tag{9}
$$
The constants here and below are absolute apart from the two lower bounds in (1).

At a fixed matching the two columns are drawn independently with replacement. Therefore the left side controls the single clipped square, with a factor $2\lambda_z^2$ in the denominator convention $1/b$ on the sum over $z$. To make the conversion explicit put $w_y=T_s(u_R(y))^2$. By counting occurrences,
$$
     \frac1b\sum_z\lambda_z\,\mathbb E_{y\in C_z} w_y
                    =\mathbb E_y\frac{1+u_R(y)}2 w_y .
$$
Take empty-set averages to be zero. The right side differs downwards from at least $\frac14\mathbb E_y w_y$ by at most $s^2\Pr_y(u_R(y)<-1/2)/4$. For $\lambda_z\ge1/4$ use $\lambda_z\le4\lambda_z^2$. On the rest $v_R(z)=2\lambda_z-1<-1/2$. By (6), both discarded costs are $O(\epsilon s^2)$ in class mean. Thus
$$
 A_{j,k}\le C_2\left(D+\beta+\epsilon^8+\epsilon s^2+
                                     \int\min(s,q)^2\,d\mu\right).
$$
Divide by $s$ and apply (4). The errors on the right, after division, have sum $O(\epsilon)$ over $1\le k\le2L$. Indeed $s_{2L}\ge\epsilon^2/4$, and for each $q\ge0$,
$$
                 \sum_{k=1}^{2L}\frac{\min(s_k,q)^2}{s_k}\le4q.     \tag{10}
$$
Split at $s_k=q$ and sum the two geometric series. This proves (5), using (6) at $k=0$. The finite argument in §2 proves the first assertion of (2) for $u$, and transposition gives it for $v_R$.

## 5. The positive part is smaller at first order

Now run the first-moment increment of [paired refinement §§2–4,6](paired-refinement.md). Here is the accounting to handle also $a<n/5$. Suppose at the starting partition the sum $M$ of the two positive masses is at least $\rho\epsilon$ for a fixed $\rho>0$. This persists on all refinements. At each of $O_\rho(L)$ steps the first assertion of (2) just proved gives a uniform $O(\epsilon)$ bound on the total absolute mass. This uniform bound can be taken independent of the fixed multiplier of $L$, by using all partitions with remaining height at least $h/2$. Hence the Cauchy denominator in paired refinement (3)–(4) is $O(\epsilon)$ and the numerator before squaring is at least $M/10$. The conversion ratios $b/c,c/b$ are in $[1/5,5]$. Consequently the two symmetric tests in that argument have total value at least $c_\rho\epsilon$.

Discard $r<\epsilon^2 a/m$ and use $\lceil10mn/(a\epsilon^2)\rceil$ draws with the padded alphabet as in paired budget §2. The discarded mass and the summed first-hit error $O(m/(\epsilon^2 v))$ are $o(\epsilon)$. Thus some common refinement has total absolute change in the two predictions at least $c'_\rho\epsilon$. It adds bounded iterated logarithm height. On $[-1,1]$ use
$$
       \psi(t)=(|t|+\epsilon)\log(1+|t|/\epsilon)-|t|.
$$
Its second derivative is $1/(|t|+\epsilon)$. The linear terms vanish on each old class. By Cauchy the summed gain in the two expectations of $\psi$ is at least the squared total change divided by $2(2\epsilon+\sum\mathbb E(|u|+|u'|))$, with the sum over both orientations. Hence it is at least $c''_\rho\epsilon$. The two expectations together are always $O(\epsilon L)$. A sufficiently large fixed multiple of $L$ steps is a contradiction. This proves (2).

## 6. Consequences

For $D=\max(0,-\mathbb E f,-\mathbb E g)$ and every fixed $\eta>0$, there exist $c_\eta,C_\eta>0$ such that
$$
           \mathbb E (u_R(y))_++\mathbb E(v_R(z))_+
                       \le\eta D+C_\eta e^{-c_\eta h}.               \tag{11}
$$
On a contrary sequence with $C_\eta=j,c_\eta=1/j$ the left side $s$ dominates $\eta D$ and has $\log(1/s)=o(h)$. It tends to zero by [sampled angles (8)](sampled-angles.md), padding to order $n$ and testing the mask of positive conditional means when the sides are comparable. For $a$ possibly small use [one shadow splits §3](one-shadow-splits.md) instead. At fixed excess there are boundedly many stages since $b,c$ are comparable. Start with $K$ classes, pad the pivot alphabet to $\max(a,b,c)$ and use the same first-hit calculation, so the final size bound has iterated logarithm at most $\log^*\max(K,n/a)+O_s(1)$. The normalization is $a^2 b$ or $a^2 c$ as required. This contradicts diverging height if $s$ stays bounded below. Apply (2) at $\epsilon=s$ to finish.

In particular in signs the full absolute error for $f$ is at most $-\mathbb E f+2\eta D+2C_\eta e^{-c_\eta h}$. The excess over half against **any** zero-one mask with at most $K$ distinct rows is at most half the right side of (11) in normalized units. A partition by identical rows of the mask suffices. The two-pivot proof gives no assertion for unrestricted masks.

For the dependence on height at varying deficit see [positive cost](positive-cost.md). Its (9) gives the cut bound for general linear triple systems.

[DATA] [Finite checks](code/check_codex_dyadic_angles.py) include 5,445 scalar tests, 8,064 walk steps, 812 ordered products of bins and 560 clipped comparisons across 80 orientations. These test finite inequalities only.
