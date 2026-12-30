# Descending simultaneous endpoint attainment to the ternary field

[PROOF, provisional hand proof.] The crossed estimates use the elementary graph part of [horizontal rings](horizontal-rings.md) and [soft products](soft-products.md). They do not use the box inverse. The four-position consequence uses [ring charts](ring-charts.md), [mixed four](mixed-four.md) and the earlier analytic inputs. No positivity or ordering between different horizontal thresholds is assumed beyond monotonicity under reduction for one prime.

## 1. Statements

Put $\lambda=\lambda_3^\infty$, the limiting maximum independent fraction of the finite ternary horizontal graphs. We use $0\le\lambda\le2/9$ from the plane bound in §6. Define the strictly increasing function
$$
      B_\lambda(x)=x-\frac{(x-\lambda)_+}{2(1-2\lambda)} .             \tag{1}
$$
Both slopes are positive. In particular $B_\lambda(x)\le x$ and $B_\lambda(x)<x$ for $x>\lambda$.

Consider a family of finite odd-order groups of class at most two with one-pivot crossed threshold $a$. If $j\ge2$ of the crossed tests vanish on the same mark, then
$$
             \limsup\mathbb E f\le B_\lambda(a).
                                                                         \tag{2}
$$
If $a>\lambda$, the supremum of such limiting means is **strictly below** $B_\lambda(a)$. These statements include unbounded commutator exponent and a varying set of odd primes. For a finite fixed odd bound on the derived exponent, additional abelian factors of even order can be included (§5). At $a=\lambda$ there is extra information: every simultaneous extremizer is close in mean to an indicator depending only on the projected cell and the ternary residue of its central sum (with the appropriate affine offsets).

The statement for four **actual** positions is as follows. In the notation of mixed four, for fixed $l\ge1$ put $a=\chi_{3,l}$ and let $b=\Lambda_D$ for $D>1$ coprime to six. For the pure ternary family take $b=0$ and omit $D$. If $2\le j\le3$, then
$$
 \boxed{\quad
     \Delta_j(3^lD)=\max\{a,b^j\}
      \quad\Longleftrightarrow\quad
      a=\lambda\ \text{ or }\ a\le b^j .\quad}                       \tag{3}
$$
The equivalence also holds for $\Gamma_j$. In particular at the pure prime power, the one-pivot threshold is attainable simultaneously if and only if it equals the field threshold. In the remaining regime $a>\max(\lambda,b^j)$ we show strict loss for four positions, without identifying the new optimum. The numerical size of a gap for four positions does not follow from (1) without a quantitative transfer.

## 2. Saturate at each pivot and retain one common residue

Pull back to the redundant cover $V\times Z$ with $V$ the untwisted abelian group, $Z=G'$ and alternating cocycle the half commutator, as in horizontal rings §2. Its values generate $Z$. At each pivot use inputs $(i,u),(k,v)$ and the crossed law $(x,y)\mapsto(xg,yg^{-1})$. All three versions are on the same table $ABC=1$. The projected pairs $s=(i,k)$ are bijective recodings. The extra sums $w_d$ in one chart are
$$
           u+v,\quad u-2v-B(i,k),\quad v-2u+B(i,k) .
$$
Here $B(i,k)$ denotes the cocycle, unrelated to the scalar function in (1). Choose the first tested pivot as the initial chart. Subtract the indicated offsets. The three resulting sums agree modulo $H=3Z$, and **any two** are independent uniform on their respective cosets given $s$ and the common residue. Indeed the pair map has one unit entry and determinant $\pm3$. Equivalently after fixing the first sum, the second is a translate of three times an independent uniform variable. The changes between charts permute this assertion. No independence of three lifts is needed.

At pivot $d$ take
$$
        U_d=1_{\{\mathbb E(f\mid s,w_d)>\tau\}}
$$
for $\tau$ tending to zero sufficiently slowly. In one crossed step the two unused central coordinates conditional on projected data and both sums are independent uniform since a free central start and a free central step remain. Thus the crossed count for $U_d$ is at most that for $f$ divided by $\tau^2$, hence vanishes. We lose at most $\tau$ of the original mass per test. The definition of $a$ applies directly to such indicators if we are working over a family closed under these covers. In general they descend to the original group: the conditional mean is the average of $f(xz,yz^{-1})$ over $z\in G'$ at the given original inputs. The central shifts of the two cover variables with fixed sum are precisely these shifts after applying the cover map. Hence $\mu_d=\mathbb E U_d\le a+o(1)$.

Write $h_d$ for the mean of $U_d$ on each such coset at fixed projected cell. For any two of the tested pivots,
$$
      \mathbb E f\le \mathbb E h_1h_2+2\tau
                 \le \tfrac12\big(\mathbb E h_1^2+\mathbb E h_2^2\big)+2\tau .
                                                                         \tag{4}
$$
The rest of the estimate uses one pivot at a time. At $a=\lambda$ equality of the limiting density forces $\mu_d\to a$ and $\mathbb E h_d(1-h_d)\to0$ for each such pivot by (4). In fact $f$ is close in $L^1$ to $U_d$ by the mass bound and equality of the means. Rounding $h_d$ at $1/2$ costs at most $2\mathbb E h_d(1-h_d)$ in distance from $U_d$. This proves the claimed description even at the zero endpoint.

## 3. A fractional profile bound on the field walk

Suppress the pivot index. The walk on $s,w$ is a uniform horizontal step in
$$
        q=i+k,\quad r=i-k,\quad z=2w,\qquad
        (q,r,z)\longmapsto(q,r+d,z+B(r,d)),                         \tag{5}
$$
where $q,r,z,d$ start independent uniform. Write $v=(q,r,z\bmod H)$ for a low vertex and $v'$ for its neighbour. For each low edge the lifts in $H$ are related by a translation once a section of $Z/H$ is fixed. Each is uniform. As $U$ is an indicator with vanishing edge product, its fibre mean $h$ satisfies
$$
                     \mathbb E (h(v)+h(v')-1)_+=o(1).              \tag{6}
$$

Every $[0,1]$ function on the low graph with vanishing count has limiting upper mean at most $\lambda$, also after taking a product with any free ternary horizontal graph with the uniform step (zero allowed). To see this, fix $q$ by averaging. Average the projected row over each fibre of $V\to V/3V$. The two row lifts are independent given their residues, since $r,r+d$ were independent and the reduced cocycle sees only the residues. Thus the count is unchanged. For the product combine the two field row spaces and the two alternating pairings by direct sum. This is now a field walk with any alternating pairing. Pull back a mark to a fixed-dimensional free field graph by a uniformly random linear map, its induced alternating map on the centre and an independent uniform left translate. Each vertex is uniform and every nonloop edge of the source has the target walk law, since its nonzero difference samples a uniform step. Threshold a fractional mark at a slowly decreasing level. Vanishing count and the fixed finite union bound force the limiting mean to be at most the free graph's independent fraction. Send the fixed dimension to infinity. The argument for varying $q$ follows by selecting a slice with excess and vanishing count.

For almost every $t\in(1/2,1)$ put
$$
        I_t=\{h>t\},\qquad M_t=\{1-t\le h\le t\}.
$$
Along a subsequence take a weak limit of the law of $h$. Avoid atoms at $t,1-t$. Then (6) makes $I_t$ scarce internally and against $M_t$. Indeed first use $h>t+\epsilon$ on the first endpoint, then send $\epsilon$ to zero at continuity points. On the auxiliary product graph use $I_t$ on the original side, augmented on $M_t$ by an independent maximum indicator on the free ternary graph of growing dimension. The latter has vanishing count since the zero step has probability tending to zero. The low cap yields, in the limiting law,
$$
                 \Pr(h>t)+\lambda\Pr(1-t\le h\le t)\le\lambda .
$$
Integrate with $2\,dt$ to get, writing $\mu=\lim\mathbb E h$ and $m(h)=\min(h,1-h)$,
$$
          \mathbb E(2h-1)_++2\lambda\mathbb E m(h)\le\lambda ,
       \qquad  \mathbb E m(h)\ge\frac{(\mu-\lambda)_+}{1-2\lambda}.
                                                                         \tag{7}
$$
Here $h=(2h-1)_++m(h)$. Since $h(1-h)=m(h)/2+m(h)(1/2-m(h))$, this proves the useful estimate
$$
      \mathbb E h^2\le B_\lambda(\mu)-\mathbb E m(h)(1/2-m(h)).        \tag{8}
$$
This is a limiting inequality along every convergent subsequence. It uses no bound on $H$. Equality at $B_\lambda(\mu)$ requires support on $\{0,1/2,1\}$.
## 4. Odd order precludes the half-density obstruction

Suppose equality in the second moment bound of (8), and $\mu>\lambda$. Write $I=\{h>3/4\}$ and $S=\{1/4\le h\le3/4\}$. In the original sequence $h$ tends in mean absolute error to $1_I+1_S/2$. By (6), edges from $I$ into $I\cup S$ have probability $o(1)$. Write $F_v(\zeta)=2U(v,\zeta)-1$ on $H$, using the section in §3. Every $F_v$ has squared norm one. For each low edge $v,v'$ let $\tau$ translate the second lift to the first coordinate system. Then
$$
     \mathbb E_{v,v'}1_S(v)1_S(v')\|F_v+\tau F_{v'}\|_2^2=o(1).      \tag{9}
$$
Indeed conditional on the edge the square is four times the probability that the two indicators agree. That probability equals $1-h(v)-h(v')+2\mathbb E(UU'\mid v,v')$. This uses the actual lifted count.

When $H$ has exponent dividing a fixed odd $m$, map each Fourier coefficient $z$ of $F_v$ to
$$
                \Phi_m(z)=|z|(z/|z|)^m,\qquad \Phi_m(0)=0.
$$
This map is odd, norm preserving, and invariant under multiplication by $m$th roots of unity. Its Lipschitz constant is at most $m$: in the squared distance separate the squared difference of radii and $2rs(1-\cos\theta)$, and use $|\sin(m\theta/2)|\le m|\sin(\theta/2)|$. Parseval and (9) give real unit vectors (split real and imaginary parts) such that the integral over edges inside $S$ of the squared norm of the **sum** of the two assigned vectors tends to zero. The translation has disappeared.

For unbounded exponents the same conclusion needs one truncation. Here are details, also proving the bound $\lambda\le1/4$. Denote the full walk (5) by $A$. At a central character $\xi$ on $Z$ it has kernel $\xi(B(r,s))$ on rows with averaging measure. Its square is the projection onto functions constant on radical cosets divided by the order of the quotient by that radical. If $\xi$ has order $k$, the quotient has order at least $k^2$. The values of $B$ generate $Z$, so the alternating bicharacter has order $k$. Its radical quotient has exponent $k$ by nondegeneracy and the finite abelian structure theorem. An element of order $k$ pairs with some other element to a primitive $k$th root, and the two generate a subgroup of order $k^2$. The norm at this character is at most $1/k$. The trivial character gives a nonnegative projection. In the ternary field this proves the lower spectral bound $-1/3$, giving $0\ge\lambda^2-\lambda(1-\lambda)/3$ by using independent indicators and the negligible zero step.

For fixed $K$ take $m$ the least common multiple of the odd integers at most $K$. Retain vertical characters on $H$ of order dividing $m$, discarding the rest. The orthogonal projection onto the discarded part of the full function $1_S F$ has walk norm at most $1/K$ in the sense that the operator restricted there has this norm bound. Indeed each such vertical sector expands only in central characters on $Z$ restricting to that character of $H$, all of order $>K$. Multiplication by $1_S(v)$ commutes with the fibre projection. Denote the discarded component on a fibre by $F_v^>$. By projecting (9) and expanding its square,
$$
        \mathbb E_{v,v'} 1_S(v)1_S(v')\|F_v^>\|_2^2
                         \le 1/K+o(1).                              \tag{10}
$$
The mixed term is exactly the full walk correlation of $1_S F^>$. Take $K\to\infty$ sufficiently slowly that $m^2$ times the error in (9) still tends to zero. The retained vectors after $\Phi_m$ have squared norms $1-\|F_v^>\|_2^2$. Normalize them to unit length, using a fixed unit vector on zero fibres. The squared cost per vertex is at most $\|F_v^>\|_2^2$. Equation (10) shows the required edge-averaged error still vanishes. No uniformity of (10) on isolated vertices is needed.

Now choose a common random Gaussian hyperplane through zero and retain the positive side in $S$. A vertex is retained with probability $1/2$. For two unit vectors with angle $\theta$, both are retained with probability $(\pi-\theta)/(2\pi)$ by planar rotation invariance, bounded by one fourth of the length of their sum. Thus the expected edge count inside this half of $S$ is $o(1)$ by Cauchy. Include $I$ as well. A choice has count $o(1)$ and mean at least $\mu-o(1)$, by discarding hyperplanes with count above the square root of the expectation (or none if zero). This contradicts the low cap at $\lambda$.

Consequently equality at $B_\lambda(\mu)$ is impossible when $\mu>\lambda$. By (4) and strict monotonicity of $B_\lambda$ on $[0,1]$ this proves (2) and the strict assertion: equality at $B_\lambda(a)$ would require $\mu_d\to a$ and equality in (8) at each tested pivot. If a supremum were equal, choose a diagonal sequence approaching it with vanishing counts. This argument proves strictness without specifying the size of the strict gap.

## 5. Even abelian factors and four positions

For a fixed odd bound on the derived exponent the Sylow 2-subgroup is abelian. Include any abelian direct factor as extra projected data. For that component use the sum of its two inputs as $q$ and the first input as $r$. In (5) take its row increment uniform and extend the cocycle by zero on that component. Thus the full walk and low graph argument remain valid, including the spectral truncation. The single-pivot crossed threshold is unchanged by taking products with abelian groups: the abelian crossed walk is a positive averaging projection, so its threshold is zero and [soft products (3)](soft-products.md) applies.

At the pure ternary exponent bound $3^l$, the one-pivot crossed threshold is $a=\chi_{3,l}$. If $a>\lambda$, (2) gives $\Gamma_j(3^l)<B_\lambda(a)<a$ for $j\ge2$. Hence $\Delta_j(3^l)<a$ as well: otherwise the linear crossed loss of [horizontal factorization §1](../horizontal-factorization.md) at the one-pivot relative bound makes all tested crossed counts vanish on a sequence attaining $a$. Conversely if $a=\lambda$ the exponent-three lower example works for all $j$. For $a>b^j$ use [mixed four (13)](mixed-four.md), and for $a\le b^j$ use the nonternary lower example, proving (3).

For the entire family of odd-order groups, put $a_*=\sup_{p\ \mathrm{odd}}\chi_p$ as in soft products §3. The same proof gives a dichotomy for the simultaneous crossed problem without an exponent bound. If $a_*=\lambda$ the exponent-three example attains it. Otherwise its threshold is strictly below $B_\lambda(a_*)$. This uses the unbounded-order part of §4. There is no comparable unbounded-exponent claim about four marked slots here.


## 6. A plane bound and checks

To justify strict monotonicity even without any earlier scalar estimates, the finite ternary plane gives $\lambda\le6/27$. Use the field pullback of §3 with dimension two. In the plane graph, if a row holds three points then all others are empty. If it holds two, left translate that row to zero. Every other occupied row has the same remaining label. Two such rows must be linearly independent to avoid an edge, so at most four more points occur. Otherwise all occupied rows are singletons. Translate a marked point to the origin. All other labels are $+1$ or $-1$. If both nonzero vectors on a line are occupied they must have opposite labels. Two such full lines are impossible. Choose their $+1$ vectors $a,b$. The pairs $(a,-b)$ and $(b,-a)$ have opposite nonzero determinants and the same required difference $-2=1$ in the field. Exactly one is an edge. Thus among the four lines at most one has two occupied nonzero vectors, giving at most six points in total. The bound is attained by keeping two labels at zero and the remaining label on one nonzero vector per line.

[Checker](check_ternary_descent.py), seed 11571165, verified 5,151 rational grid points of the integrated scalar identities and 2,700 numerical tests of the odd phase invariance and Lipschitz bound, in addition to the chart checks in [paired centres §6](paired-centres.md). The spectral cutoff and limiting hyperplane argument are hand deductions. See also the stronger three-pivot estimate of [three centres](three-centres.md) and the finite penalties of [finite crossed loss](finite-crossed-loss.md).
