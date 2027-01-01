# An explicit finite threshold for the deterministic four-colour minimum

[Provisional hand proof, conditional on the earlier finite certificates. This refines [shifted planes](shifted-planes.md).] For $d\ge15$, $n=2^d$, $q=n/16$, the finite problem of [four-palette (7)](four-palette.md) satisfies
$$
          s_d=33+\frac{12(q-1)(q-2)(106q-4)}{(n-1)(n-2)(n-4)}.      \tag{1}
$$
In this note $n$ includes the origin. This is a sufficient dimension threshold. It is not a threshold for the random host theorem. We retain all notation for the costs and plane events from shifted planes. The [rational check](check_finite_planes.py) uses the worst endpoint $n=32768$ for the monotone error bounds below.

## 1. An exact shared-line projection

For any real statistic $F$ of three-spaces, centre by its mean on uniform three-spaces. Let $G(x,y,z)$ be this centred statistic on full-rank triples and zero on the others. The Fourier orbit proof of [palette variance §2](palette-variance.md) gives
$$
  \mathbb E[G(x,y,z)G(x,y,z')]\le\tfrac37\mathbb E G^2
$$
for independent uniform draws. Condition the left side on full rank of $x,y,z$, cancelling the same probability on both sides. Four choices of $z'$ in the shared line give zero. Four more in the same three-space give the same centred value. All others give a uniform distinct pair through the shared line. Thus for that distinct pair the covariance is at most $(3n/7-4)/(n-8)$ times the variance. In particular
$$
 \tfrac12\mathbb E (F(W)-F(W'))^2
           \ge\tfrac47\,\frac{n-7}{n-8}\operatorname{Var}F .       \tag{2}
$$
The weaker coefficient $4/7$ in shifted planes (4) therefore holds exactly. By the unshifted price of palette variance and the individual $J_c$ tests, $v\le a$ also holds exactly.

Suppose $a\le .311$ and every $p_c\le .30$. By [one column (3)](one-column.md),
$$
      p\ge1/2-5a/9-7/(n-4)>.327,\qquad .70p\le v\le a,
$$
so $p<1/2$. The repeated-extension probability through a line is $\eta=4/(n-4)$. With $P_L,Q_L$ as in shifted planes,
$$
      \mathbb E P_L^2\le p-(1-\eta)\tfrac47 v,\qquad
      \frac{\mathbb E(h-g)}{210}
       =\frac{\mathbb E[Q_L^2-P_L Q_L-\eta Q_L]}{1-\eta}.
$$
Indeed in the repeated case the product of the two marks is the single mark and the indicator times the mark vanishes. Complete the square at $(P_L+\eta)/2$. The extra loss in (6) of shifted planes, including its factor 210, is at most $210(3p\eta+\eta^2)/(4(1-\eta))$. After applying the price and dividing by $637/8$ the loss in the lower bound for $a$ is at most
$$
                 \frac{210\cdot83\cdot8}{4\cdot320\cdot637}
                      \frac{3\eta/2+\eta^2}{1-\eta}<.000032 .
$$
This fits the smaller endpoint margin in shifted planes §4. Hence there exists a colour with $p_c>.30$.

## 2. Finite repair with the original sampling law

Use [plane repair](plane-repair.md). Where that note bounds the probability of a linear restriction from above, count only the event of a **full-rank** triple with a linear restriction, in the independent uniform law. Its probability is
$$
                p'_c\ge p_c-7/n>.2995 .
$$
For lower bounds on the cost use the event of full rank and the specified cost, with no division by the probability of full rank. This can only reduce the nonnegative mean cost. Here are the details to preserve the conditional laws.

* In (5) there, the fourth moment of a bit on the full law is at least $(8p_c-1)/7-14/n\ge1/5-14/n>349/1750$, because the excluded product has absolute value one. The Fourier alternatives are unchanged. The negative character test and character consistency test use the independent law for the upper bounds on pairs or independent triples of positions. On full rank each position corresponds to its usual nonzero argument. Dropping full rank from each upper bound gives the exact independent probabilities.
* In the quadratic case condition first on the projected pattern of the three generators. Require full rank for the success event. The estimates on errors in specified distinct positions in §4 hold exactly as upper bounds before imposing full rank. In the negative case a single mismatch in a full-rank projecting plane must be at its kernel position. For the other cases use the unconditional pair count, giving the same upper bound for $p'_c$. In the positive case let $b_2$ include full rank as well. Take $\eta_i$ to count every failure, including dependence, conditional on projected rank one with image $i$. Testing one line with generator projections $0,i$ then gives failure at most $\eta_i$. This is an exact bound on the same pair test under projected rank two using generators with projections $0,i,j$, with $j$ independent of $i$. The pairs use independent uniform draws in their respective cosets, by changing the basis of the three formal arguments before sampling. The full-rank failure probability conditional on projected rank two is $4/n$, since the kernel generator must be nonzero. Thus (8) there becomes
$$
  a\ge2\big[(42/64)(1-4/n)-6(11/32-p'_c)-7b_2\big]>.311,
  \qquad b_2\le (42/64)(4D)^2,\quad D=.05655.
$$
* After the character repair, the bound (2) there is valid with the full-law costs. For a single error, requiring a quotient line free of holes excludes dependence because zero is a hole. For a pair of like errors with clean sum, insist on two distinct nonzero arguments. Since the origin is clean, the pair charge needs the correction below. Conditional on an eligible pair, requiring the four outside values to be clean excludes a dependent third generator. The compression argument in (3) bounds the probability of a clean full-rank triple by the same upper bound on the initial segment. The two counts of independent triples in (4) are exact upper bounds in the independent law, giving (4) for $p'_c$.

**Pair correction.** The full probability of equal nonzero values with the two arguments equal is $e/n$. The subtracted three-error term $\lambda$ does not pay for this. Accordingly (2) there is valid for $a+42e(1-4e)/n$ when $e\le1/4$. The correction is at most $21/(8n)$. To retain the stated threshold, use the same polynomial checks with the cost cap in §1 and the first comparison of §5 there increased to $.3111$. The Fourier and quadratic tests still use $.311$. The adjusted comparisons give the same conclusion $e<.133$. The companion script reruns those polynomial checks with this larger cap.


## 3. Seed budget

Suppose no column has a spanning seed. In [matrix seeds §1](matrix-seeds.md) the exact mean charge is
$$
  7e\frac{n}{n-1}
       +21\frac{n^2(-2e^2+s_2)+ne}{(n-1)(n-2)} .
$$
Here $s_2$ is the sum of the three squared nonzero error masses. This uses a distinct nonzero pair on a uniform plane. Substituting $s_2\ge e^2/3$ gives at least $7e-35e^2$, since $21ne\ge35e^2(3n-2)$ for $e\le.133$. Thus that charge needs no loss.

For $e\le.067$ the signed seed comparison (3) there is finite. Given a clean matrix seed, the conditional mean number of errors in its extension is $16e/(1-16/n)$ rather than $16e$, and the special fraction in each column is at most $1/2$. Allowing all 31 hyperplanes as seeds and using $b\le45/4$, the extra loss after division by 155 is at most
$$
  \frac{31\cdot45}{4\cdot155}\frac25
                \,16\cdot .067\,\frac{16}{n-16}<16/n .
$$
For $e\le.027$ replace the successive coset factors $1-2^i e$ by $1-2^i e/(1-2^i/n)$ for $0\le i\le4$. They are all positive here. The product loss is bounded by the sum of the factor losses, at most $.027\sum_{i=0}^4 4^i/(n-16)<10/n$. After the factor at most $72/155$ this costs less than $5/n$. For $.027\le e\le.067$ the linear minorants instead use mean $31en/(n-1)$, costing at most $11\cdot31\cdot .067/(155(n-1))<1/n$. The two corrections are alternatives. The scalar minimum of matrix seeds §4 now gives
$$
                    a\ge62377/200000-21/n>.311 .
$$
This contradiction proves that all low-cost pairs have a spanning seed already at $d\ge15$. The spanning comparison uses actual finite rank probabilities. By [field offsets (3)](field-offsets.md) it gives (1), and the example has excess at most $(12\cdot106/4096)/(1-7/n)<.311$ by ignoring the conditioning in the numerator. The equality and linear stability claims in the deterministic problem use [spanning columns](spanning-columns.md) as before.

## 4. A shorter transfer for just the numerical minimum

There is no need to invoke induced arithmetic removal to transfer the *value* of the optimum. After the joint comparison and Pasch gluing in [four-palette §§1–3](four-palette.md), the point charts and omissions give exact partitions on all but $o(1)$ of the lines. Fix $d_0\ge15$ and sample a uniform $d_0$-subspace. With probability $1-o(1)$ it contains no bad line by a fixed union bound. Apply the chart alignment of four-palette §§4,8 to that subspace, starting directly at its exact partitions. Simultaneously changing a colour's coordinates and applying a linear shear do not change its number of avoiding linear maps on any constituent plane. The subspace mean is at least $s_{d_0}$. Its unconditional expected plane mean equals the ambient mean by uniform incidence. Let the ambient dimension grow first, then let $d_0$ grow in (1). The field construction gives the reverse inequality.

For the stronger conclusion in [kernel charts](kernel-charts.md) one still needs coherent global data. The existing proof uses [Fox, Tidor and Zhao, Example 1.11 and Theorem 1.14](https://arxiv.org/pdf/1911.03427#page=5) for the finite palette of point tuples. The row $(1,1,1)$ has three nonzero entries over the binary field, and patterns involving the origin cost $O(1/n)$ before imposing the theorem's nonzero-domain conclusion. The local restriction argument in this section does not synchronize the different subspace choices.
