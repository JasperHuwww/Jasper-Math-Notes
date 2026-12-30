# Two boundary reductions for the two-section sum model

[Proof and open step, provisional] Use [reflection encoding §§1–6](../reflection-encoding.md). The first estimate below improves the order dependence of the directed coset bound there. The second removes all orders in the decoding, at the price of changing the boundary question. No general improvement at unbounded exponent is inferred from that change alone.

## 1. Weight by the individual orders

Let $z_1,\ldots,z_d$ be translations on a finite abelian group, $r_j$ their orders, $U$ their generated subgroup and $f$ Boolean. Write $E_j,E_U$ for averaging along the corresponding cyclic subgroups and $U$, and
$$
      D_j(v)=1_{\{f(v)=0,\ f(v+z_j)=1\}}.
$$
With uniform $v$,
$$
        \boxed{\quad\|f-E_U f\|_2^2
               \le \mathbb E_v\sqrt{\sum_j r_j^2D_j(v)}.\quad}     \tag{1}
$$
In particular the coefficient for orders at most $m$ can be reduced from $m\sqrt{2m}$ to $m$. Order $m$ in this coset inequality is necessary even for one generator, by a half interval on an even cycle. Its variance is $1/4$ and there is one rise in $m$ steps.

Put $T_t=\prod_j(tI+(1-t)E_j)$, $0<t<1$. The commuting projections give
$$
    \|f-E_U f\|_2^2=\int_0^1\sum_j
              \langle f,(I-E_j)T_t f\rangle\,dt/t .
$$
For each $v$ let $\sigma_j(v)$ be the uniform standard deviation of $T_t f$ on the $j$-coset through $v$. Then
$$
                    \sum_j\sigma_j(v)^2\le t^2/(1-t).
$$
Indeed, sample independent shifts $u_j$ with laws $\nu_j=t\delta_0+(1-t)U_j$, where $U_j$ is the uniform cyclic law. Let $g_j(a)$ be the conditional mean of $f(v+\sum u_i)$ given $u_j=a$. The centred conditional means are orthogonal with sum of variances at most one by projection. On the cyclic group $T_t f(v+a)=t g_j(a)+(1-t)\mathbb E_{U_j}g_j$. Since $\nu_j$ dominates $(1-t)U_j$, minimizing squared distance to constants gives $\operatorname{Var}_{\nu_j}g_j\ge(1-t)\operatorname{Var}_{U_j}g_j$. This proves the bound, avoiding a maximum over the atoms of $U_j$.

The average of $f(I-E_j)T_t f$ on this coset is at most $\sigma_j/2$ by Cauchy and vanishes if $f$ is constant there. On a nonconstant coset at least one of its $r_j$ points has $D_j=1$. The inner product is therefore at most $\mathbb E_v r_j \sigma_j(v)D_j(v)/2$. Apply pointwise Cauchy over $j$ and integrate using $\int_0^1(1-t)^{-1/2}\,dt=2$. This gives (1).

In a receiver row let $a_0$ be a fixed off-diagonal anchor, $a_j$ the other off-diagonal entries and $z_j=a_j-a_0$. With the notation $f=1_I$, $\rho=1/2-\epsilon$, $L(a)=\mathbb E_v f(v)f(a-v)$, $d(a)=2\epsilon+2L(a)$, the common double-absence set for $a_0$ has mass $2\epsilon+L(a_0)$. Off this set a rise at $j$ requires $f(v+z_j)f(a_0-v)=1$, of mass $L(a_j)$. Thus
$$
      \|f-E_U f\|_2^2\le
           (2\epsilon+L(a_0))\sqrt{\sum_j r_j^2}
                   +\sum_j r_j L(a_j).                          \tag{2}
$$
This is rowwise, with no independence of orders and errors. If $a_{hh}\in a_0+U$, then $d(a_{hh})\le d(a_0)+4\|f-E_U f\|_2^2$, by averaging the smaller colour mass in each coset. The same subgroup growth argument as in the peer note gives at most $s+1$ exceptions, where $s=\log_2(|W||B|)$ there. With $l=\lceil4(s+2)\rceil$ and all orders at most $m$, averaging and using the diagonal energy lower bound $1/2$ gives the explicit inequality
$$
      \tfrac14\ \le\ 2\epsilon+2p/\rho^2
                 +4m\left(\sqrt l(2\epsilon+p/\rho^2)
                                     +l\,p/\rho^2\right).          \tag{3}
$$
The anchor is chosen by sample position, independently of its values. This permits $\epsilon\le c/(m\sqrt l)$ for a sufficiently small absolute $c$ with $p\gg\rho^2/(ml)$.

## 2. Random subset sums in place of full subgroups

Use the $l$ encoded elements $w_j\in W\times B$ and receiver maps $\psi_h$ of the same note, with $a_{hj}=\psi_h(w_j)$. Fix every sample and every map. Let $C_j$ be independent uniform bits and put
$$
      T=\sum_j C_j(w_j,1)\in (W\times B)\times\mathbb Z .
$$
Write $T_{-h}$ for the sum without $h$. If $\delta_h$ is the total variation distance between $T_{-h}$ and $T_{-h}+(w_h,1)$, then
$$
   \frac1l\sum_h\delta_h
     \le\sqrt{\frac{2\log 2}{l}(s+\log_2(l+1))}.                 \tag{4}
$$
In fact the two laws are the conditional laws of $T$ at the two values of $C_h$. Their distances from the unconditional mixture are each $\delta_h/2$. Relative entropy in nats is at least twice squared total variation, by projecting to a maximizing event via the log-sum inequality and using the second derivative $1/(p(1-p))\ge4$ of binary divergence in its first argument. Hence $\delta_h^2/2\le I(C_h;T)$. Independence and subadditivity of conditional entropy give $\sum_h I(C_h;T)\le H(T)\le(s+\log_2(l+1))\log 2$. Cauchy proves (4).

Choose any anchor $a_0$ in receiver row $h$, set $z_j=a_{hj}-a_0$ including $z_h=a_{hh}-a_0$, and write
$$
          S_h=\sum_{j\ne h} C_j z_j,\qquad
          V_h=\mathbb E_v\operatorname{Var}_C f(v+S_h).
$$
The map $(w,n)\mapsto\psi_h(w)-n a_0$ gives total variation at most $\delta_h$ between $S_h$ and $S_h+z_h$. Consequently
$$
             d(a_{hh})\le d(a_0)+4V_h+\delta_h.                    \tag{5}
$$
To check this, compare $f(v+S_h)$ with $f(v+S_h+z_h)$ via $f(v+S_h')$ using an independent copy. The first mismatch averages to $2V_h$ and the second to at most $2V_h+\delta_h$. Averaging over uniform $v$ on the left gives the translation disagreement for $z_h$, which bounds the change in the reflection test. The additional count coordinate in $T$ is essential for the row-dependent subtraction.

In particular $l=\lceil 1024(s+2)\rceil$ makes the right side of (4) less than $1/8$. Indeed $\log_2(l+1)\le11+\log_2(s+2)\le12+s$ for $s\ge0$. This proof of decoding is independent of every group exponent.

## 3. A proposed boundary statement, refuted in §5

[Superseded by §5] To use (5) with the common holes in (2), a sufficient estimate would be
$$
       \mathbb E_v\operatorname{Var}_{C} f(v+\sum_j C_j z_j)
                   \le K\,\mathbb E_v\sqrt{\sum_j D_j(v)}          \tag{6}
$$
with an absolute $K$, or any dimension-free modulus tending to zero with the right-hand expectation. This is a question about the variance on a **random subset sum**, not uniform variance on the whole subgroup. The one-generator example in §1 does not refute (6). The usual cube estimate in [word gradient §2](word-gradient.md) counts both positive and negative translates starting at a zero. The double-absence argument bounds the positive directions. For the other directions it uses different reflection centres $2a_0-a_{hj}$, which have no off-diagonal error bound as given.

There is an immediate unconditional special case. For any row, abbreviate $a_j=a_{hj}$ for $j\ne h$. The ordinary cube estimate applied to $1-f(v+S_h)$, followed by averaging over $v$, gives
$$
       V_h \le \frac\pi2\left(
          \sqrt{2l}(2\epsilon+L(a_0))+
              \sum_{j\ne h}\big(L(a_j)+L(2a_0-a_j)\big)\right).
                                                                  \tag{7}
$$
Indeed at the uniformly translated point a flip uses one of the two signs of $z_j$. Both have the same double-absence set and the indicated two error terms. In particular with a fixed-position off-diagonal anchor, if the mean reflected error over all off-diagonal positions and samples is at most $K_0p/\rho^2$ for a fixed $K_0$, (4)–(5) and the diagonal energy give $p\gg_{K_0}\rho^2/l$ for $\epsilon\le c/\sqrt l$. This includes exponent two, but the stated extra hypothesis has not been proved for arbitrary sections.


## 4. Finite tests

[Data] [check_directed_sums.py](check_directed_sums.py) tested (1) on 64,540 cyclic cases through order nine with one to three nonzero generators, repetitions allowed, and all nonempty marks avoiding zero. The sampled reflection charges in (2) and (7) passed 4,348 checks. The subset count variable and (4)–(5) were tested in 300 random cyclic experiments with 3,325 receivers. The largest ratio in the proposed (6) on these small cycles was about 0.574525. This last number is exploratory only.


## 5. Even a vanishing modulus fails with zero reflected errors

[Counterexample, provisional, priority independent review] Amplify the one-wrap obstruction of [character decoding §4](../character-decoding.md) by recursive majority of independent blocks using the **same random subset** in every block. There are arbitrarily large even $l$, a finite abelian group, an indicator $f$ of density $1/2-\epsilon$, and $l$ translations with
$$
 \begin{split}
      & L(a_0)=L(a_0+z_j)=0\quad(1\le j\le l),\qquad \epsilon=O(1/l),\\
      &\mathbb E_v\sqrt{\sum_jD_j(v)}
              \le 2\epsilon\sqrt l=o(1),\qquad
       \mathbb E_v\operatorname{Var}_{C}f(v+\sum_j C_jz_j)\ge c>0 .
 \end{split}                                                     \tag{8}
$$
This disproves (6) even with an arbitrary dimension-free modulus vanishing at zero. The order $1/l$ of the common hole in (8) cannot be reduced to $o(1/l)$ with constant variance and zero errors, by telescoping the total disagreement along a path. This is a counterexample for a row of translations. It does not construct an encoding with these rows or contradict the special case (7).

### The base block

Take $q=8l$ and $U=(\mathbb Z/q)^l$. Use representatives $0,\ldots,q-1$ and put
$$
      X(v)=\sum_i v_i-l(q-1)/2,\qquad
      g(v)=1_{\{X(v)>0\}},\qquad a=(q-1,\ldots,q-1).
$$
The reflection at $a$ negates $X$, and adding one basis vector increases it by at most one. Since $X$ is integral, $g(v)$ and $g(a+e_j-v)$ are never both one, also with $e_j$ omitted.

The tie probability $\theta=\Pr\{X=0\}$ is $O(1/(q\sqrt l))$. To see this, expose the residues of the first $l-1$ inputs modulo $q/2$. The number of their high bits is binomial with parameters $l-1,1/2$. The last input can complete the sum for at most two values of that count, each of probability $O(1/\sqrt l)$ by the central binomial estimate, and for each only one last letter works.

For **each** pair of binary words $C,C'$ differing in at least $l/4$ positions,
$$
              \Pr_v\{g(v+C)\ne g(v+C')\}\ge c_0/\sqrt l.          \tag{9}
$$
Indeed, the probability of one coordinate equal to $q-1$, in the difference set, with every other coordinate at most $q-2$, is at least $(l/(4q))(1-1/q)^{l-1}$. Conditional on its position the sum of the others has symmetric unimodal law, as convolution with an interval preserves this property by taking differences of consecutive window sums. Chebyshev gives at least half the mass within $q\sqrt l$ of the mean. Hence at least $c'/\sqrt l$ lies within $q/8$ by comparison of the two centered interval sizes. On this event $X(v)$ is within $q/8$ of $(q-l)/2$. The word not incrementing the maximum gives a positive result, while incrementing the maximum loses $q$ against at most $l$ unit gains, giving a negative result. This proves (9).

### Amplification

Choose the least $k$ with $(3/2)^k\ge\sqrt l$, and set $r=3^k$. Work on $U^r$ with $a_0=(a,\ldots,a)$ and $z_j=(e_j,\ldots,e_j)$. Use the complete depth-$k$ tree of majority of three, with the $r$ values of $g$ on the separate blocks as leaves. Its output $f$ is monotone and self-dual. Two vectors of leaf values disjoint coordinatewise therefore cannot both give one, proving the zero errors. On independent inputs of mean $u$ the mean map is $3u^2-2u^3$, with derivative at most $3/2$. Thus
$$
      0\le\epsilon\le (3/2)^k\theta/2=O(1/l).
$$
All rises start in the double-absence set at $a_0$, proving the small directed boundary in (8).

For the variance, condition on two words $C,C'$ as in (9). The $r$ paired leaf outcomes are independent between blocks even after using those same two words everywhere. Make each side balanced by tossing independent fair coins on ties. The expected change in **each final output** is at most $(3/2)^k\theta/2$ in disagreement probability, by monotonicity of the coupling and the mean map. The balanced leaves disagree with probability $\delta_0\ge c_0/\sqrt l$, since (9) was proved on strict opposite signs. The balanced disagreement after one majority gate is
$$
               \delta'=\tfrac32\delta-\tfrac32\delta^2+\delta^3 .
$$
For instance, on signs the majority is $(x+y+z-xyz)/2$, so the correlation becomes $(3\rho+\rho^3)/4$ for input correlation $\rho=1-2\delta$. Since $(1+2\delta)(1-\delta+2\delta^2/3)\ge1$ on $[0,1]$,
$$
            \delta_k^{-1}\le(2/3)^k\delta_0^{-1}+4\le 1/c_0+4 .
$$
Undoing both tie changes costs $O(1/l)$, so disagreement is still bounded below. Two independent uniform words have the required Hamming distance with probability tending to one. Half the mean disagreement is the claimed variance.

Lastly under the zero-error hypotheses, $\Pr_v[f(v)\ne f(v+z_j)]$ is twice the rise probability and hence at most $4\epsilon$. Telescoping between two subsets costs at most $4l\epsilon$ in mean disagreement, proving the claimed order obstruction. The many repeated copies of the shifts in this construction do not create more than $l$ independent generators. In fact restricting $v$ to a suitable coset of the diagonal subgroup already retains high conditional variance, although that restriction need not preserve the reflection constraints.


### Counting check

[Data] [check_channel_gradient.py](check_channel_gradient.py) computes the central level and the one-wrap event using inclusion-exclusion for bounded compositions. It checks the majority disagreement polynomial on 101 correlations by all three-input patterns. With $l=512$ the tree has 6,561 independent leaves sharing 512 shifts. The calculated $l\epsilon$ is about 0.09780 and the conservative variance lower estimate about 0.00511. These are floating-point evaluations after the integer counts. The asymptotic result uses the argument in §5.


## 6. Cyclic alphabet and independent random directions

[Stronger counterexample, provisional, priority independent review] Even on a cyclic group of order $2(16l+1)^l$ there are marks with deficit $O(1/l)$, zero double occupancy at all proposed reflections, and subset variance bounded below **in mean over independent off-diagonal samples**. The reference reflection can itself be another independent sample from the same distribution. Thus neither passing to a cyclic alphabet nor simply requiring conditional independent sampling within a row supplies the missing modulus.

Take $q=16l+1$, $U=\mathbb Z/q^l$, and $e_i=q^i$ for $0\le i<l$. Define $X$ using the $l$ digits of a residue in base $q$, centred by $l(q-1)/2$, and $g=1_{\{X>0\}}$. The reflection at $a=q^l-1$ complements every digit. Addition of $e_i$ increases the digit sum by at most one, since each carry only decreases the sum relative to that bound, including overflow at the last digit. Therefore $g$ has zero double occupancy at $a$ and each $a+e_i$. Its tie probability is still $O(1/(q\sqrt l))$. Indeed, among the first $l-1$ digits first expose which equal $q-1$. Except with probability at most $2^{l-1} q^{-(l-1)/2}$ at least half the digits under consideration remain uniform in $[0,q-2]$. Split each remaining digit into an independent high bit of weight $(q-1)/2$ and a uniform low part. At most three binomial counts can allow the last digit to finish the sum, each of probability $O(1/\sqrt l)$ and then costing $1/q$ on the last digit.

Draw $J_1,\ldots,J_l$ independently uniformly from $\{0,\ldots,l-1\}$. As anchor use $e_*=0$ or $e_*=e_{J_0}$ for an additional independent draw. Set $z_j=e_{J_j}-e_*$. For independent fair coin lists $C,C'$ the difference between the two shifts is $\sum_i d_i e_i$, with integers $d_i$ of total absolute value at most $2l$. With probability at least an absolute positive constant, at least $c l$ of the $d_i$ equal $1$ or $-1$. In fact count coordinates appearing exactly once with different coins and remove the possible anchor coordinate. The expected count before removal is $l(1-1/l)^{l-1}/2$ and the count is at most $l$. This also works for a fixed anchor or for a permutation of all the directions.

Fix any such difference vector. By translation invariance compare $g(v)$ and $g(v+\sum d_i e_i)$ at uniform $v$. For any $i$ with $d_i=\pm1$ impose the following event.

* The $i$th digit equals $q-1$ for $+1$ and zero for $-1$. It wraps or borrows, respectively.
* On every other digit $j$, require that the signed increment
$$
                         d_j+[j=i+1]d_i
$$
  causes no overflow or underflow. There is no extra increment if $i=l-1$.
* The sum of the other digits lies within $l$ of its conditional mean.

The second requirement costs probability at least $1-(2l+1)/q$, since the allowed sets are intervals. Conditional on it the remaining digits are independent uniforms on intervals, and the sum is symmetric unimodal about a mean shifted from $(l-1)(q-1)/2$ by at most $(2l+1)/2$. The final requirement therefore has probability at least $c'/\sqrt l$ by the Chebyshev and unimodality argument of §5. The original signed distance from the middle has sign $d_i$ and magnitude between $8l-(2l+1)/2-l$ and $8l+(2l+1)/2+l$. The net change is $-q d_i$ plus a signed correction of magnitude at most $2l+1$. Thus the signs are strictly opposite, for either a carry or a borrow. The events for different $i$ are disjoint by uniqueness of the position with a carry or borrow in the signed digit addition. Summation gives disagreement at least $c''/\sqrt l$ as in (9).

Use the same recursive majority with $r=3^k$ blocks and shared shifts to obtain $F$ on $U^r$. Conditional on both index and coin lists, the difference just analyzed is fixed and is repeated on independent uniform blocks. The proof of §5 gives mean subset variance bounded below, with mean taken also over the sampled indices. All zero-error reflection tests still hold on $U^r$.

Finally let $\Delta:U\to U^r$ be diagonal inclusion and write $\mathbf a=\Delta a$. For a fixed $v\in U^r$ define on $U\times\mathbb Z/2$
$$
                f_v(x,0)=F(v+\Delta x),\qquad
                f_v(x,1)=F(\mathbf a-v+\Delta x).
$$
This group is cyclic by oddness of $q$. Every reflection at $(e,1)$ for $e=0,e_0,\ldots,e_{l-1}$ pairs values whose two arguments sum to $\mathbf a+\Delta e$. Hence every such reflection has zero error for **every** $v$. The required translations are $(e_{J_j}-e_*,0)$. Averaging over uniform $v$ gives precisely the mean subset variance of $F$, and also its mean deficit. Every folded deficit is nonnegative by the reflection test. If the mean variance is at least $c>0$, then choosing a sufficiently large absolute $K$ gives probability at most $c$ of deficit above $K/l$, by Markov. Since variance is at most $1/4$, a fixed $v$ has deficit at most $K/l$ and mean variance at least $c/2$. This proves the claimed cyclic example. It also implies a positive proportion of sampled lists with variance bounded below.

There remains a gap between such a row law and the law in a genuine system of sections. For instance the cyclic example has a character constant on all its proposed reflection centres, namely the sign of the bit factor. Thus a test of character concentration of the **directions** can distinguish it, even without a large Fourier coefficient of the mark.


### Signed digit and folding checks

[Data] [check_cyclic_obstruction.py](check_cyclic_obstruction.py), seed 11571068, verified the single signed carry or borrow on 4,653 samples including 412 at the last digit, in dimensions 4 through 64. On 25 folds with $q=33,l=2,k=1$ the exhaustive check of every reflection input gave 163,350 tests. Another 116,640 tests used $q=9,l=3,k=2$ outside the asymptotic parameter choice, for the folding identity only. The sampled lists and coins in the variance were integrated out by exact convolution on these small cyclic groups.

