# Four local tests and two triple tests on the same shifts

Local inverse statement, 2026-12-27. Use [the shared-shift notation and hypotheses](three-prime-shifts.md), including $B\le N^{0.29}$, $s=cR^{-1/2}$ and $\tau=s^3$. This strengthens the shared-shift conclusion in one direction, with a tradeoff in another. The [small unit coefficient test](three-prime-tail.md) is used only for the global law $\nu$.

## 1. Statement

There are $\gg P^6/B$ ordered pairs of labelled triples with six distinct primes and all the following properties. Inside each triple two slots are marked, in increasing prime order, and the third is distinguished. The order can be sorted if the mark is retained.

* All six unit labels lie in the same dictionaries $w_{p,a}\ge s$ of size at most $s^{-2}$ per prime, so each satisfies $|b_\nu(a/p^2)|\ge s$. The two frequencies are distinct in one bin of width $1/(2N)$. The signs $\sigma_T,\sigma_U$ defined from the global local signs are equal.
* For each pair there is one set of nonzero shifts of $d$-mass $\gg 1/R$, numbering $\gg \rho M/R$ and satisfying $r_h\gg\rho M/R$. For every one of these shifts the following **six tests hold together**:
$$
 \begin{aligned}
 \operatorname{sgn}(b_\nu(a/p^2))\, b_{\nu_h}(a/p^2)&\gg s
      &&\text{for the four marked slots},\\
 \sigma_V b_{\nu_h}(\theta_V)&\gg s^3
      &&\text{for }V=T,U.
 \end{aligned} \tag{1}
$$
In each test $b_{\nu_h}$ is the signed two-endpoint expression (1) of the shift note. In particular these shifts stay away from the zero of the corresponding cosine by the stated order, simultaneously at four individual labels and two sums.
* At the four marked slots, multiplying by the fixed signs gives aligned individual and shift tests. Each triple sign is the negative product of the three global local signs. The two unmarked local slots need not pass the individual tests on $\nu_h$. The global **triple** tests on $\nu$ in the earlier result are not required here, since the mark selection depends on $h$.

## 2. Selecting two slots and keeping the third positive

Put $D=\sum_p D_p\ge P$ and let $G=\sum_p g_p$ be the full positive score on $A$ from the shift note. By the [tail test (3)](three-prime-tail.md),
$$
 \sum_h d_h \sum_p\mathbb E_{\nu_h}g_p^*\ge3D/4.
$$
For each $h,p$ retain in $g_p^*$ only those labels with
$\operatorname{sgn}(b_\nu(a/p^2)) b_{\nu_h}(a/p^2)\ge c_0 s$
for small absolute $c_0>0$. This is a reflection-invariant selection. Call the resulting real polynomial $f_{p,h}$, and write $F_h=\sum_p f_{p,h}$ (a score on the integers, distinct from the notation $F_\mu$ for a Fourier transform). Since $\sum_{w\ge s} w\le 1/s$ per prime, the upper bound on the loss in the last display is $c_0P$. Thus
$$
 \mathbb E_{h,n} F_h(n)\ge D/2,\qquad
 |f_{p,h}(n)|\le 1/s,
$$
where $(h,n)$ has law $d_h\nu_h(n)$. This uses the identity $\mathbb E_{\nu_h} f_{p,h}=\sum_{\rm retained} w_{p,a}\operatorname{sgn}(b_\nu(a/p^2)) b_{\nu_h}(a/p^2)$. There is no pointwise sign assumption on the new score.

The third slot remains untruncated for the next step. For each $p$ and each $n$ in the support of $\nu$, $g_p(n)=p^2\nu_p(n)/(2D_p)>0$, so that
$$
 \mathbb E_\nu{1\over g_p}
   ={2D_p\over p^2}|\operatorname{supp}\nu_p|\le D_p,\qquad
 \mathbb E_\nu{1\over G}\le {D\over P^2}.
$$
The second bound uses $(\sum g_p)(\sum 1/g_p)\ge P^2$. By weighted Cauchy–Schwarz and the common marginal $\nu$,
$$
 \mathbb E_{h,n}\big(F_h(n)^2G(n)\big)
 \ge {(\mathbb E_{h,n}F_h(n))^2\over \mathbb E_\nu(1/G)}
 \ge P^2D/4. \tag{2}
$$
Repeated bases among the three slots contribute in absolute value at most $3P s^{-2}G(n)$ pointwise. Equality of the marked bases costs at most $\sum_p f_{p,h}^2 G$ and equality with the distinguished base costs at most $(\sum_p |f_{p,h}|g_p)\sum_q|f_{q,h}|$ for each of the two marks. Since $\mathbb E_\nu G=D$ and $s^{-2}=O(R)=o(P)$, deleting all repeats preserves a lower bound $\gg P^2D$. Sorting the first two slots costs a factor two.

## 3. Converting the mixed score into incidences

Expand (2) after removing repeats. With the signs and weights from the shift note the resulting lower bound is
$$
 \sum_h d_h\sum_{T\text{ with both marks passing at }h}
       u_T\sigma_T b_{\nu_h}(\theta_T)\gg P^2D. \tag{3}
$$
The third slot is still unrestricted. An unordered labelled triple has at most three choices of distinguished slot. To apply separation or bin estimates, split according to its rank in the sorted triple. Within each of these three classes each frequency occurs once.

Delete triples with an imprimitive third slot by internal spacing and Cauchy–Schwarz. This costs $O((BP^3)^{1/2})$ after averaging, because $\sum_h d_h N\|\nu_h\|_2^2\le B$. For a unit third slot of weight below $s$, the squared bin-weight sum for the deletion is $O(P^3+s^2P^2Q^{12}/N)=O(P^3)$ as in the two-small-slot argument in [§3 of the shift note](three-prime-shifts.md). For an upper bound we may ignore the dependence of the marked choices on $h$ and include all such triples. Thus this second deletion has the same cost. Both errors are small relative to $P^2D\ge P^3$ for large $C$.

Every surviving $u_T\ge s^3$, with squared sum at most $3P^3$ even including all choices of marks. Discard $\sigma_T b_{\nu_h}(\theta_T)<c_1s^3$ with loss at most $3c_1P^3$ by the same one-sided argument as before. In the retained sum partition by the rank of the distinguished slot as well as bin and sign. Cauchy–Schwarz in these indices and $h$, followed by the bin supremum estimate, shows that the sum of squared group weights averaged with $d$ is $\gg P^4D^2/B\ge P^6/B$. Equal triples cost at most $3P^3$ and can be removed. Distinct triples in the same group have six different bases. The sum of product weights over all possible pairs without the shift conditions is $O(RP^3)$ by completion, with only a constant factor from the three ranks.

The final deletion from [§4 of the shift note](three-prime-shifts.md) now applies unchanged. Discard pairs of common good-shift mass below a small constant times $1/R$, then the zero shift and shifts of size below a smaller constant times $\rho M/R$. All six inequalities in (1) were imposed before grouping. They persist together on the retained shifts.

## 4. Remaining issue

The reciprocal estimate in (2) requires the full positive third score. Restricting this score by the shift signs as well can destroy its positivity. The proof gives no joint assertion for the last two local slots. A second question is whether the marked four suffice for a separate arithmetic upper bound via the small signed integer $\Delta$ common to the entire pair.


## 5. All six individual tests with a common restriction on endpoint pairs

The separate audit session supplied the following complementary variant. Retain all six signed individual tests on the **original** $\nu_h$. For both triple tests replace $\nu_h$ by a single subprobability $\nu'_h$ selected before choosing any triple. In detail let
$$
 J_h=\{x\in A_h:F_h(x)+F_h(x+h)\ge0\},\qquad
 \nu'_h={1\over 2r_h}\sum_{x\in J_h}(\delta_x+\delta_{x+h}).
$$
Use the original distribution $d$ on shifts. The conclusions on the number, mass, spacing, dictionaries and signs in §1 persist. Each passing shift has $|J_h|\gg s^3r_h$. Both tests retain the original factor $\cos(\pi h\theta_V)$, and the sum over starts is now over $J_h$, still divided by $r_h$.

To prove this, use $F_h$ from §2. For $a+b\ge0$,
$$
 (a^3+b^3)/2-((a+b)/2)^3=3(a+b)(a-b)^2/8\ge0.
$$
Apply this to each pair of endpoints, take the cube of the positive part of their average and use Jensen. This gives
$$
 \sum_h d_h\int F_h^3\,d\nu'_h
 \ge\left(\sum_h d_h\mathbb E_{\nu_h}F_h\right)^3
 \ge P^3/8.
$$
Repeated bases cost at most $3P^2/s^3=o(P^3)$, since
$$
 {R^{3/2}\over P}
 \ll_C {1\over P}+{B^{31/6}\log^{18}(2N)\over N^{3/2}}
 =o(1)
$$
by $B\le N^{0.29}$ and $0.29\cdot31/6=899/600<3/2$. The remaining expansion, sorted with a factor $3!$, already has three marked unit slots per triple. Each uses the **unfiltered** individual tests from §2. Discard terms with $\sigma_T b_{\nu'_h}(\theta_T)<c_1s^3$ as in §3. Since $0\le \nu'_h\le\nu_h$, the squared sampling cost remains $O(B)$ and the rest of the same-bin argument applies unchanged. In particular a passing triple requires $|J_h|/r_h\ge |b_{\nu'_h}(\theta_T)|\gg s^3$. The choice of $J_h$ is fixed once per shift for the entire argument.

The proof does not transfer the triple tests back to the full $\nu_h$: the excluded starts could contribute with opposite signs.


## 6. A common submeasure for all eight tests

The separate audit session further observed that the same restriction of starts can serve the six local and both triple tests, with the six unfiltered local tests also retained. The next argument replaces the definition of $J_h$ in §5. It makes no efficient selection claim.

Write $\mathcal E_h$ for the reflection-invariant set of all locally passing labels in §2, across all primes. For $J\subset A_h$ put $\nu_{h,J}=(2r_h)^{-1}\sum_{x\in J}(\delta_x+\delta_{x+h})$. For each $h$ maximize over these $J$ and symmetric $I\subseteq\mathcal E_h$ the quantity
$$
 \sum_{i\in I}w_i\big(\operatorname{sgn}(b_\nu(\theta_i))b_{\nu_{h,J}}(\theta_i)-c_2 s\big),
 \qquad \theta_i=a/p^2\quad(i=(p,a)).
$$
The choice $J=A_h$, $I=\mathcal E_h$ gives average at least $D/2-c_2P\gg P$ for sufficiently small absolute $c_2$, since $\sum_{i\in\mathcal E_h}w_i\le P/s$. At a maximum each retained label contributes nonnegatively, since a reflection pair has identical summands and may be deleted. In particular every retained label passes its signed local test at level $c_2s$ on the submeasure as well as its original test on $\nu_h$.

With $F_{h,I}$ the score $F_h$ restricted to $I$, the objective is $\int F_{h,I}\,d\nu_{h,J}-c_2 s\sum_{i\in I}w_i$. Every retained start satisfies $F_{h,I}(x)+F_{h,I}(x+h)\ge0$, since otherwise deleting it for this same $I$ increases the objective. Apply the pair cube inequality of §5 to these starts, taking zero on the others, and then Jensen over all shifts and starts. The average of the resulting cubes is $\gg P^3$. All remaining estimates of §5 apply since the new scores are subsums with the same coefficient and pointwise bounds.

Consequently, with the choices of $J$ and $I$ fixed once per shift before the bin step, every passing pair has all eight tests on $\nu_{h,J}$ and the six original local tests on $\nu_h$. Also $|J|/r_h\gg s$ from just one of the local tests. The two unfiltered triple tests still belong to the separate four-marked conclusion of §1.


## 7. Keeping many shifts and all three-slot projections at once

A pruning argument suggested by the audit session applies to the incidences in §6. Reflect the last three labels of each ordered pair. This is a fixed bijection on those slots, preserving $w_i$. In the resulting sextuple $e$ the sum of all six frequencies has distance **strictly** less than $1/(2N)$ from an integer by the common half-open bin. The local sign tests are invariant under reflection of both the global and shift coefficient. The original signed triple tests are retained in the original two groups.

Write $u_J=\prod_{i\in J}w_i$ for a labelled projection. The incidences $(e,h)$ have total weight $\sum d_h\prod_{i=1}^6 w_i\gg P^6/B$. First delete the zero shift and all $r_h<c_3\rho M/R$. Their cost is $O((c_3/R+1/(\rho M))RP^3)$ by the global completion estimate. Apply the following deletions repeatedly until stable.

1. Delete a sextuple whose remaining shifts have $d$-mass below $c_4/R$. This costs $O(c_4 P^3)$ over the entire process by the same global estimate.
2. For any one of the twenty three-slot choices $J$, a fixed assignment to them and a fixed $h$, delete all its remaining incidences if $\sum_{\rm completions}u_{J^c}<L u_J$, with $L=c_5P^3/B$. Each such specification is charged at most once and costs at most $d_h L u_J^2$. The sum of $u_J^2$ over all assignments is at most $P^3$ since the local squared weights sum to one per prime. Total cost is at most $20LP^3$.

All constants $c_3,c_4,c_5$ may be taken sufficiently small, independently of sufficiently large fixed $C$. The process is finite and retains weight $\gg P^6/B$ with both properties. At any remaining shift choose an incident sextuple maximizing the product of its weights. In each of the ten unordered splittings into triples, fix the half with greater or equal weight. No completion has greater complementary weight than the present one. Consequently at least $L$ ordered completions occur. Up to permutation of the three complementary slots these give at least $L/6$ distinct complementary triples. For fixed half their frequencies have pairwise distance strictly less than $1/N$. Distinct triples sharing a prime have separation at least $Q^{-10}\ge1/N$, so these complementary triples have mutually disjoint bases. $L$ can be made arbitrarily large as a constant by choosing $C$ large.

All completions retain the original individual tests and original two group tests on the same restricted pairs at $h$. No new signed triple test is asserted at a regrouped frequency. The disjointness applies within the alternatives for each fixed half.

