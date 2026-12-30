# How many iterations remain after specifying a partition?

[PROOF, provisional hand proof] The error for one-sided predictions depends on the difference of two iterated logarithms. We use [quadratic refinement](quadratic-refinement.md). The last application is to the scores of actual triangles with their own multiplicities. It uses no assumption on a centre bit.

## 1. Partitions

Use $t=\log^*v$ with $v=n/(1+N/n^2)$ and base two, stopping at one. Use zero iterations on any input at most one. For $K\ge1$ put
$$
                        h(K)=(t-\log^* K)_+.
$$
For the partial Latin table of quadratic refinement with side sizes in $[n/5,n]$, let $\delta$ be the largest of the three deficits $(1/2-d_{ij})_+$ of shadow densities. For $1<p\le2$ fixed there are constants $C_p,c_p>0$ such that for every oriented shadow sign $f$ and every partition into at most $K$ classes in the first variable,
$$
      \mathbb E_{R,y} |\mathbb E_{x\in R} f(x,y)|^p
                   \le C_p\big(\delta+e^{-c_p h(K)}\big).          \tag{1}
$$
The classes have weights proportional to their sizes. All choices of the classes are allowed, including adaptive ones. A single rectangle of relative area $a$ therefore has normalized absolute discrepancy from half at most
$C_p a^{1-1/p}(\delta+e^{-c_p t})^{1/p}$.

Here are the changes in the proof. In §§1–6 of quadratic refinement replace $\log^*m_0=o(t)$ and $\log(1/\epsilon)=o(t)$ by
$$
            h(m_0)\to\infty,\qquad \log(1/\epsilon)=o(h(m_0)).
$$
The starting bound for $\log^*(100m/\epsilon)$ after the preliminary weak approximation and degree bins is $\log^*m_0+o(h(m_0))$. Indeed multiplying by $2^{O_p(\epsilon^{-C_p})}$ costs $O_p(1+\log^*(1/\epsilon))$ or less, by squaring the larger factor. Each of the $o(h(m_0))$ refinement steps costs at most a constant depending on $p$. This applies separately to the two runs, each started from the original partition. Hence even $\log^*(m/\epsilon^C)$ is at most $t-h(m_0)+o(h(m_0))$ for each fixed $C$. Its difference from $t$ diverges, giving $m/(\epsilon^C v)\to0$. This is all the size control needed.

To use just the lower density hypothesis in (1), first note that the largest absolute sign mean is $O(\delta+e^{-ct})$ for some absolute $c>0$. Otherwise take counterexamples with $c=1/j$ and multiplicative constant $j$. Their largest absolute mean $s$ is positive, $\delta=o(s)$, $t\to\infty$ and $\log(1/s)=o(t)$. The one-shadow qualitative estimate on rectangles of comparable sizes gives $s\to0$, since the large mean must be positive. Now quadratic refinement (3) at $\epsilon=s$ contradicts this. For the qualitative estimate one may also use [sampled angles §6](sampled-angles.md) after padding each part to size $n$ and testing the original rectangle.

If (1) fails in the same way, the left side $s$ satisfies $\delta=o(s)$ and $\log(1/s)=o(h(K))$ with $h(K)\to\infty$. It tends to zero by [sampled angles (8)](sampled-angles.md) applied to the positive-mean positions, with at most $K+1$ masks after padding. The negative mass is then small by the mean. Take $\epsilon=o(s)$ tending to zero sufficiently slowly relative to $s$ that it dominates the absolute sign means and $\log(1/\epsilon)=o(h(K))$. Quadratic refinement (15) with the changes just given contradicts the choice of $s$.

## 2. Arbitrary channels and a scope clarification

Let $X$ have atoms at most $D/|X_{\rm part}|$, and let $U$ be any message determined randomly from $X$ with at most $K$ possible values. The test vertex $y$ is fresh uniform. Then (1) multiplied by $D$ holds for $\mathbb E_{U,y}|\mathbb E[f(X,y)\mid U,y]|^p$, even for growing $D$. To see this, independently for each original vertex $x$, accept it with probability $|X_{\rm part}|\Pr(X=x)/D$ and on acceptance assign a single message from the conditional channel. Use the extra class of rejected vertices. For a uniform original vertex, given acceptance and averaged over this random partition, the law is the required joint law. Revealing the partition only increases the moment by Jensen. The acceptance probability is $1/D$, and replacing $K$ by $K+1$ costs a bounded factor.

In particular, under the half-regime assumption, $D=O(1)$ and $K=L_j^{o(1)}$ for **every** fixed $j$, the left side of [iterated masks (1)](iterated-masks.md) is zero for each fixed $e<1$. Indeed the binary iterated logarithm distance diverges. For every fixed $j$ eventually $K\le L_j\le\log_2^{(j)} v$. This qualitative observation already follows by the same thinning from sampled angles (8) and the sign mean. The tail profile there also has a fixed-depth version, where this argument need not give a vanishing bound.

## 3. Spectral heads

Now take equal parts $n$. Let $B_f(r)=\sum_{i\le r}\sigma_i(f/n)^2$ in decreasing singular order, extended constantly beyond $n$. Then
$$
          B_f(r)\le C\big(\delta+e^{-c h(r)}\big),\qquad r\ge1.      \tag{2}
$$
Project every row, regarded as a vector in uniform column norm, onto the first $r$ right singular directions. The mean squared norm is $B_f(r)$ and individual norms are at most one. Partition by nearest points of an $\epsilon$-net on this ball of size at most $(1+2/\epsilon)^r$ by packing disjoint balls of radius $\epsilon/2$. Mean squared loss on taking class averages of the projections is at most $\epsilon^2$. The full conditional means have at least the projected energy. Take $\epsilon=e^{-h(r)}$. Then $\log^* K\le\log^* r+O(1+\log^*(2+h(r)))$, so $h(K)\ge h(r)/2$ for all sufficiently large $h(r)$. Use (1). Bounded distances are absorbed by the constant.

## 4. A finite score bound before taking limits

Write $g$ for the sign on $XZ$ and $P_b$ for the matching at $b\in Y$, with matrix $U_b$ having rows in $Z$, columns in $X$ and a one at $(P_b p,p)$ on each matched pair. For the [score of timed probes](timed-probes.md),
$$
      Q(a,b,c)=\frac2n\sum_{p\in\operatorname{dom}P_b}
                      g(a,P_b p)g(p,c)
              =2n (D U_b D)_{ac},\qquad D=g/n.
$$
The following finite estimate applies to **any** nonnegative array $m(a,b,c)$ with both $\sum_a m(a,b,c)\le n$ and $\sum_c m(a,b,c)\le n$. Put $M=n^{-3}\sum m^2$. For every integer $j\ge1$,
$$
 \boxed{\quad n^{-3}\sum m |Q|
      \le 2 B_g(j)+2\sqrt{M\sum_{i>j}\sigma_i(D)^4}
      \le 2 B_g(j)+2\sqrt{M/(j+1)} .\quad}                       \tag{3}
$$
For each $b$ use the testing matrix $W_{ac}=m(a,b,c)\operatorname{sgn} Q(a,b,c)/n$. Its operator norm is at most one by the absolute row and column sums. The left side is twice the uniform average over $b$ of the ordinary trace pairing $\langle W,D U_b D\rangle$. Write $D=L\Sigma R^t$ and put $A=L^t W R$, $H=R^t U_b L$. Both are contractions and $\|A\|_{\rm HS}=\|W\|_{\rm HS}$ with counting normalization. Using $2\sigma_i\sigma_k\le\sigma_i^2+\sigma_k^2$ bounds the pairing by
$$
 \frac12\sum_i\sigma_i^2\sum_k
                   \big(|A_{ik}H_{ik}|+|A_{ki}H_{ki}|\big).
$$
For $i\le j$ the inner sum is at most two. On the tail, Cauchy in $k$ first bounds the two terms by row and column norms of $A$ respectively. Cauchy in $i$ and then $b$ gives (3) since $\mathbb E_b\|W\|_{\rm HS}^2=M$. The last bound uses $\sum_i\sigma_i^2=1$. No spectral separation or density hypothesis enters (3), and any contractions can replace $U_b$. This integrated estimate serves a different purpose from the unit-coefficient comparison of [tip incidence (16)](ramsey/tip-incidence.md).

It follows that
$$
         n^{-3}\sum m |Q|\le C\big(\delta+e^{-c h(\max(1,M))}\big). \tag{4}
$$
Take $j=\lceil(1+M)\exp(2h(\max(1,M)))\rceil$. Its iterated logarithm distance loses at most $O(1+\log^*(2+h(\max(1,M))))$ as in §3.

For any weighted list of loose triangles $(a,s,t),(r,b,t),(r,s,c)$, with weights in $[0,1]$, take its own total occurrence weight $m$ at $(a,b,c)$. The two required marginal caps follow by specifying $s$ at either fixed pair, even without requiring the three outer pairs to be absent. At any threshold $T\ge1$, restrict to tips with $m\le T$. The new $M$ is at most $T$ since $\sum m\le n^3$. Thus the original mass of occurrences with $m\le T$ and $|Q|>\xi$ divided by $n^3$ is at most
$$
                     (C/\xi)\big(\delta+e^{-c h(T)}\big).          \tag{5}
$$
The same estimate holds in all three orientations with any prior deletion. No existence of high scores is inferred. At bounded distance the exponential rate here can give a trivial bound, so the fixed-level calculations retain their separate scope.

## 5. Coefficient form for the score

For any fixed $\eta>0$ the right side of (4) can be taken to be
$$
          2(1+\eta)(1-2|E|/n^2)_+
                 +C_\eta\exp(-c_\eta h(\max(1,M))).                      \tag{6}
$$
This follows directly from (3) and [paired budget (12)](paired-budget.md), using the two pivots incident to the sign at a common endpoint. In fact (6) also holds when $t$ is computed from $n^3$ divided by just the sum of those two ordered counts, on nonempty equal-sided tables. The possibly unrelated $U_b$ need only be contractions in (3).

[DATA] [Local checks](code/check_codex_quadratic_refinement.py) include 2,106 assignments for the thinning comparison and 283 numerical spectral inequalities on weighted lists with 1,179 distinct tips in total. The latter use floating point Jacobi rotations on the Gram matrices, with a second check of their first two trace moments. These calculations are separate from the proof.
