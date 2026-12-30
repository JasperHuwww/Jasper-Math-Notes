# Products of four actual edge labels at many prime squares

Local proof draft for the sparse stage of Erdős #1109. The rectangle below is precisely the one used for cycle classes in [weighted walks, (5)](sidon-walk-rank.md). No energy lower bound, GRH, Sidon hypothesis or local occupancy hypothesis is needed. Thus the result applies in particular to hypothetical sparse Sidon counterexamples. All numerical constants below were chosen for slack.

## 1. Statement

Let $A\subseteq [1,N]\cap\mathbb Z$, $M=|A|$, $L=\log(2N)$, $y=L^a$ for fixed $a\ge 100000$. Suppose
$$
 1\le k,\qquad y^{2k}\le M.
$$
Choose $k$ distinct primes uniformly in order in $(y/2,y]$, and put $Q=\prod p^2$. With probability $1-o(1)$ as $N\to\infty$ the following holds simultaneously on the **whole original population**. Use
$$
 R(x,y',z,w)=(x+z)(x+w)(y'+z)(y'+w),\qquad h=64000.
$$
Use $h$ separate ordered rectangles on $A$. Each has its own weight $G_j:A^4\to[0,1]$ which is a product of four functions of the three complementary slots, each in $[0,1]$. Thus arbitrary separate edge, vertex and triple restrictions are allowed, even chosen after the list. Write $\rho_j=\mathbb E_{A^4}G_j$ and require $\rho_j\ge L^{-2}$. Choose units $u_j\bmod Q$. For **every** $t\bmod Q$ the sum of $\prod_j G_j$ over choices in $A$ with all $4h$ vertices distinct and
$$
                 \sum_{j=1}^{h}u_j R_j=t\bmod Q
$$
equals
$$
             (1+o(1))\frac{M^{4h}}Q\prod_{j=1}^{h}\rho_j .       \tag{1}
$$
All errors are uniform in the indicated choices. Coefficients and targets can vary arbitrarily from prime to prime by CRT.

The same assertions hold with $R$ replaced, separately at each rectangle, by $R$ plus an arbitrary sum of functions on proper subsets of its four slots, taking values in $\mathbb Z/Q$. These functions may inspect the complete integers, even their residues at later primes. In particular one may replace $R$ by $2xy'zw$. The crucial one-rectangle estimate (8) holds for arbitrary complex weights of this form with absolute value at most one per factor.

## 2. A product of two differences cannot concentrate on a short list

Throughout this section $q=p^2$, $p$ a sufficiently large prime, $W=p^{1/350}$, $m=\lfloor p/W\rfloor$. Let $X_1,\ldots,X_4$ be independent variables in $\mathbb Z/q$ such that every atom of each first residue (reduction mod $p$) has mass at most $1/m$. For every set $T$ of at most $pW$ elements of $\mathbb Z/q$,
$$
        \Pr((X_1-X_2)(X_3-X_4)\in T)<W^{-1}.                    \tag{2}
$$

Each law is a mixture of uniform measures on $m$ elements with distinct first residues. Indeed, the first-residue mass vector times $m$ is a convex combination of size-$m$ subset indicators, by successively splitting pairs of fractional entries while keeping the sum fixed. Independently sample a lift from each selected class according to its conditional law. By multilinearity it suffices to prove (2) for four such uniform sets $A_1,\ldots,A_4$.

Suppose (2) fails. The chance of a nonunit difference is at most $1/m$ per pair, so keep only unit differences and unit targets, retaining density at least $1/(2W)$. Call an edge $(a,b)\in A_1\times A_2$ popular if $a-b$ is a unit and at least $\gamma m^2$ choices of $(c,d)\in A_3\times A_4$ have $c-d$ a unit and $(a-b)(c-d)\in T$, where $\gamma=1/(4W)$. The popular edges support at least $\gamma m^4$ such solutions. Fixing one pair $(c,d)$ leaves a graph of density at least $\gamma$ on $A_1\times A_2$ consisting of popular edges whose differences are all in a single set $S$ of size at most $pW$.

**Finding a common column.** Two rows are good together if they have at least $\gamma^2m/100$ common neighbors. For a random column let $B$ be its rows, and let $Z$ count ordered pairs in $B^2$ that are not good together. Then $\mathbb E |B|\ge\gamma m$, $\mathbb E Z\le\gamma^2m^2/100$. Some column $b_0$ has
$$
              |B|-10Z/(\gamma m)\ge .9\gamma m .
$$
Delete rows having more than $|B|/4$ bad partners in $B$. At least $|B|/2$ remain since $4Z/|B|\le .4\gamma m$. For any two remaining rows $a,a'$ there are at least $|B|/2$ rows $z\in B$ good with both. For each such $z$ choose a common neighbor $b$ with $a$ and $b'$ with $a'$. Thus $a-a'$ has $\gg\gamma^5 m^3$ representations
$$
            (a-b)-(z-b)+(z-b')-(a'-b')
$$
in $S$. For fixed $a,a'$ the four entries recover the choices. Subtract $b_0$ from all remaining rows to form $U$, and write $n=|U|$. Its elements are units with distinct first residues. We have
$$
 n\gg m/W,\qquad |U-U|\ll (pW)^4 W^5/m^3\ll W^{14} n.          \tag{3}
$$

**Multiplicative overlaps.** Each $x\in U$ has a set of at least $\gamma m^2$ partners $(c,d)$ with $x(c-d)\in T$ and $c-d$ a unit. By Cauchy the mean common fraction of partners over $U^2$ is at least $\gamma^2$. At least $\gamma^2 n^2/2$ ordered pairs $x,x'$ have at least $\gamma^2m^2/2$ common partners. They give at least $\gamma^2m/2$ distinct ordered pairs of targets of ratio $x/x'$, since each $c-d$ has multiplicity at most $m$. The number of these ratios is at most
$$
               2|T|^2/(\gamma^2m)\ll W^7 n.
$$
By Cauchy on the ratio counts the multiplicative energy of $U$ is $\gg W^{-11}n^3$. It equals $\sum_{x,x'\in U}|xU\cap x'U|$ by inversion of units. There are an $x_0\in U$ and $V\subseteq U$ with
$$
 |V|\gg W^{-11}n,\qquad |xU\cap x_0U|\gg W^{-11}n
                   \quad(x\in V).                               \tag{4}
$$
This follows by averaging and discarding entries below half the resulting row average.

**Additive covering and growth.** Put $K=|U-U|/n$. With $J_x=xU\cap x_0U$, a maximal disjoint family of translates $t-J_x$ for $t\in xU$ has at most $Kn/|J_x|$ members since they lie in $x(U-U)$. Consequently each $xU$, $x\in V$, is covered by $O(W^{25})$ translates of $x_0(U-U)$.

For clarity, $|6U-6U|\le K^{12}n$ uses iterated sumsets. Take nonempty $D\subseteq U$ minimizing $r=|D-U|/|D|\le K$. Then $|D+C-U|\le r|D+C|$ for every finite $C$. Add translates $D+c$ in order. If the already covered part corresponds to $D'\subseteq D$, then $D'-U+c$ is already covered after subtracting $U$, so the new contribution is at most $|D-U|-|D'-U|\le r(|D|-|D'|)$. Iterate with $C=-jU$ to get $|D-6U|\le K^6|D|$. Each difference of two members of $6U$ has a fixed representation $v-v'$, and the pairs $(d-v',d-v)$ for $d\in D$ distinguish both the difference and $d$. This proves the claimed bound.

**Ratio pivot over the prime square.** Let
$$
 \mathcal R=\{(a-b)/(c-d):a,b,c,d\in V,\ c\ne d\}.
$$
Every denominator is a unit. The residue $p$ is missing, since each numerator is zero or a unit. Thus some $\lambda\in\mathcal R$ has $\lambda+1\notin\mathcal R$ since $1$ generates the additive group. Then $(v,w)\mapsto v+(\lambda+1)w$ is injective on $V^2$. Clearing the denominator gives
$$
 |V|^2 \le |(c-d)V+(a-b+c-d)V|
         \ll W^{150}|6U-6U|\ll W^{318}n .
$$
There are six signed dilates in the covering bound. By (4) this implies $n\ll W^{340}$, whereas $n\gg p/W^2$. Since $p=W^{350}$, this is impossible, proving (2).


## 3. Local collision inequalities

For the rest of the proof use the stronger first-residue cap $1/m_*$ where $m_*=\lfloor p^{1-1/10000}\rfloor$. For four independent variables as in §2 let $D=(X_1-X_2)(X_3-X_4)$. Let $\sigma_e$ be the law modulo $p^e$, $e=1,2$. Then, with $\gamma_0=1/350-1/10000$,
$$
 \sum_b \sigma_1(b)^2\ll p^{-1+1/10000},\qquad
 \sum_b \sigma_2(b)^2\ll p^{-1-\gamma_0}.                          \tag{5}
$$
Indeed, the product vanishes mod $p$ with probability at most $2/m_*$. For every nonzero first residue the probability is at most $1/m_*$ by fixing the first difference and one vertex in the second. This proves the first inequality and bounds every full atom by $2/m_*$. Full atoms of weight greater than $1/(pW)$ have total mass at most $1/W$ by (2), and the rest contribute at most $1/(pW)$ to the squared sum. This proves (5). In particular $p$ times the second collision probability decays by a power. A support-size lower bound alone would not give this.

Both inequalities hold for four independent subprobabilities with the same cap. Add missing mass arbitrarily within the cap to get probability laws. There is enough space since $p\ge m_*$. The resulting product law dominates the initial one on every atom.

## 4. Paying for concentrated integer paths

Draw the primes as in §1. For a uniform vertex $X$ on $A$ let $\mathcal F_i$ record its full residues at the first $i$ prime squares. Fix the list up to $i-1$, put $Q_{i-1}=\prod_{j<i}p_j^2$, and write $T$ for any nonempty fibre there. With $\nu_{p,T}$ the first-residue law mod $p$ on $T$,
$$
  \mathbb E_{p_i}\sum_b \nu_{p_i,T}(b)^2
                  \le |T|^{-1}+O(L/y).
$$
Indeed, a nonzero integer difference has at most $L/\log(y/2)$ prime divisors in the band, which has $\gg y/\log y$ primes by the prime number theorem. The previously used $k\le L/(2\log y)$ positions have negligible effect.

For $p=p_i$ and $T$ determined by the past of $X$, put
$$
       Z_i(X)=\max(1,m_*\,\nu_{p,T}(X\bmod p)),\qquad
       Z(X)=\prod_{i=1}^k Z_i(X).
$$
Then $1\le Z_i\le y$. We claim that with probability $1-o(1)$ over the lists,
$$
                      \mathbb E_{X\in A}\sqrt{Z(X)}\le y^{10^{-6}}.  \tag{6}
$$
At a prefix with $|T|\ge y$ the conditional expectation of $Z_i$ over the next prime and vertex residue is at most $1+O(Ly^{-1/10000})$ by the collision estimate. Indeed conditioned on the past the vertex is uniform in $T$, independently of the next prime. The expectation of any initial product with all its pre-step fibres of size at least $y$ (zero it out otherwise) is therefore at most $(1+O(Ly^{-1/10000}))^k=1+o(1)$.

For the first small pre-step fibre at $i$, put $s=k-i+1$. The unconditional probability of this event is at most
$$
          y Q_{i-1}/M\le y^{1-2s}
$$
by counting fibres for each fixed list. Bound all remaining $Z_j$ including $Z_i$ by $y$. Cauchy applied to the square root of the preceding product, restricted to preceding large fibres, and the small-fibre indicator gives a contribution to $\mathbb E\sqrt{Z}$ of at most $(1+o(1))y^{s/2}y^{(1-2s)/2}$. These bounds sum to $O(1)$, as does the contribution without a small fibre. Markov proves (6). The same one weight $Z$ handles every conductor and every later vertex selection.

## 5. Fourier decay at every conductor on the entire population

Use temporarily the subprobability $\mu(x)=1/(M Z(x))$ on $A$. At any prefix its construction uses the original uniform transition divided pointwise by $Z_i$. This is a kernel of mass at most one with each first residue of mass at most $1/m_*$. Future steps may discard further mass. No conditioning on survival at a future step is needed.

Let $D=(X_1-X_2)(X_3-X_4)$ for four independent copies of $\mu$. Write $\lambda_d$ for its subprobability law modulo any divisor $d\mid Q$. Exact collision of two independent copies is tested sequentially. For a step with $p^e\Vert d$, $e=1$ or $2$, fix all eight prefixes with all previous tests passed. The next step uses a product of the above kernels. By (5) and Cauchy on the two possibly different laws the mass of passing the current collision test is bounded by the appropriate right side of (5). Untested primes cost at most one. Iteration gives, for an absolute $C$ and $r=\#\{p:p\mid d\}$,
$$
 \sqrt d\,\|\lambda_d\|_2^2\le
   \prod_{p\Vert d} C p^{-1/2+1/10000}
   \prod_{p^2\Vert d} C p^{-\gamma_0}
                  \le (C' y^{-\gamma_0})^r.                       \tag{7}
$$
The collision events themselves need not be independent.

Let $G$ be a product of four complex factors, each bounded in modulus by one and missing its designated slot. Let $\chi$ be an additive character of $\mathbb Z/Q$ of conductor $d>1$, so $\chi(t)=e_d(vt)$ with $v$ a unit and $e_d(t)=\exp(2\pi i t/d)$. Then on every list satisfying (6),
$$
       \left|\mathbb E_{A^4} G(x,y',z,w)\chi(R)\right|
                                      \le y^{-r/18500}.            \tag{8}
$$
Here the expectation is for the original uniform vertices.

Apply Cauchy–Schwarz once per slot, at each step squaring after averaging in that slot and discarding the bounded factors missing it. This bounds the sixteenth power by the absolute integral of the alternating product of the sixteen phases on the independent two-copy box. Only $2xy'zw$ in $R$ involves all four variables. With each slot paired with its own primed copy the alternating sum is twice the product of the four differences. Group the first two differences for the variable $D$ and the other two for $D'$, now using eight independent **uniform** vertices. The desired sixteenth-power bound follows by estimating
$$
                         |\mathbb E e_d(2v D D')|.
$$
Arbitrary proper-subset phases can be absorbed into the factors of $G$ before taking differences. Thus no measurability of earlier output labels with respect to the vertex prefixes is required.

For each group of four vertices partition by the dyadic range $H\le \prod_{i=1}^4 Z(X_i)<2H$. There are $O(L)$ ranges, since $y^{4k}\le M^2$. The uniform law of $D$ restricted to such a range has mass at most $y^{4\cdot10^{-6}} H^{-1/2}$ by (6) and independence. Pointwise it is dominated by $2H\lambda_d$ by construction of $\mu$. For two bins $H,H'$ the contribution is consequently bounded by both
$$
       y^{8\cdot10^{-6}}(HH')^{-1/2},\qquad
       4HH'\,(C' y^{-\gamma_0})^r .
$$
For the second bound use the $\ell^2$ operator norm $\sqrt d$ of the matrix $e_d(2vst)$, since $d$ is odd, and apply (7). Take the first bound to power $2/3$ and the second to power $1/3$. The dependence on $HH'$ cancels exactly. Summing the $O(L^2)$ pairs and taking the sixteenth root proves (8), using $r\ge1$ and
$$
       \frac{\gamma_0}{3}-\frac{16\cdot10^{-6}}3-\frac2{100000}
                                               >\frac{16}{18500}.
$$
This step returns the mass of all paths, including those with very large weights.

## 6. Inversion and distinctness

Sample the rectangles independently on $A^4$ proportionally to their weights. At any nonzero character of conductor $d$, the normalized Fourier coefficient of a single term $u_jR_j$ is at most
$$
    \rho_j^{-1}y^{-r/18500}\le y^{-r(1/18500-1/50000)}
$$
since $L^2\le y^{1/50000}$ and $r\ge1$. For any choice of $h'\in\{h-2,h-1,h\}$ of the rectangles, Fourier inversion bounds the pointwise relative error of the sum law against $1/Q$ by
$$
       \prod_{p\mid Q}(1+p^2 y^{-h'(1/18500-1/50000)})-1=o(1),    \tag{9}
$$
since $(h-2)(1/18500-1/50000)>2.17$ and $k\le L$. Thus the nominal mass is correct without the distinctness restriction.

For any two prescribed slots, at most two rectangles contain them. A coincidence has probability $O(L^4/M)$ by comparison with the original product sampling before weighting. Expose the rectangles containing those slots. The remaining ones still have point probabilities at most $(1+o(1))/Q$ by (9), uniformly in the new target. Summing over the fixed number of pairs costs $o(1/Q)$. Multiplying back by the weighted denominators proves (1).

## 7. Cubic products, global masks and a vector of targets

A three-variable alternative on the same good lists is
$$
          \left|\mathbb E_{A^3} G\,\chi(xyz)\right|\le y^{-r/19200},   \tag{10}
$$
where $G$ is any product of bounded pair factors of modulus at most one. Unit multiples and arbitrary additional pair terms are permitted. Three differencings leave a product of three differences. On the weighted paths, separate a product of two differences from a single difference. The latter has collision probability $O(p^{-1+1/10000})$ at either exponent since its first-residue atoms have this bound. Thus the norm calculation in (7) for the two different vectors gives a bound $(C'y^{-\gamma_1})^r$ with
$$
                 \gamma_1=(1/350-2/10000)/2.
$$
Dyadically partition the two groups of four and two paths. The mass bound on a pair of bins now has $6\cdot10^{-6}$ in place of $8\cdot10^{-6}$. The same interpolation and the eighth root give (10) since
$$
       \gamma_1/3-12\cdot10^{-6}/3-2/100000>8/19200.
$$
Examples include the actual triangle $(x+y)(y+z)(z+x)$ and the path $(c+x)(x+y)(y+z)$ from any fixed anchor. Their three-slot coefficients are respectively $2$ and $1$. Terms like $x^2y$ depend on just two slots.

Here is a version allowing shared tests between arbitrarily many terms. Use $b$ rows of $s$ vertices apiece with $s=3$ or $4$. The $s$ columns are independent uniform blocks in $A^b$. Allow the following.

* Use a complex weight $G$ that is a product of $s$ functions of modulus at most one, the $j$th missing the **entire** column $j$. For instance every pair constraint, even between different rows, can be imposed simultaneously. Constraints can be selected after the list.
* For row $i$ use a monomial $m_i$ equal to the product of its $s$ entries. Form $F=\sum_{i=1}^b a_i m_i+F_0$ valued in $(\mathbb Z/Q)^l$, where the $a_i$ are vectors and $F_0$ is any sum of terms each missing an entire column. Unit multiples such as the top coefficients of rectangles and triangles are included in $a_i$.
* Suppose for each tested $p$ and each nonzero linear functional over $\mathbb F_p^l$, at least $D$ columns of the coefficient matrix (that is, $D$ of the $a_i$) give nonzero values after reduction modulo $p$.

For a character of the target group with $r$ active primes (nontrivial prime components),
$$
                 |\mathbb E\,G\chi(F)|\le y^{-Dr/19200}.            \tag{11}
$$
At each active prime, divide the frequency vector by its common $p$ factor if necessary before reducing mod $p$. At least $D$ terms then see that prime. Apply Cauchy–Schwarz once per **whole column**. All masks and $F_0$ disappear. The resulting unmasked box splits independently along the $b$ rows. The pre-root bounds proved for (8) and (10) apply to the individual boxes, with their own conductors. The sum of their active prime counts is at least $Dr$. This proves (11).

The same holds if $G$ is an absolutely weighted combination of such products with total absolute coefficient at most one. Thus one may impose, for example, any equality on the sum of edge labels with values in a finite abelian group by character orthogonality. There is no cost for the number of characters. For $G$ nonnegative with $\mathbb E G=\rho>0$, the relative error for any target vector is bounded by
$$
              \rho^{-1}\left[\prod_{p\mid Q}
                    (1+p^{2l}y^{-D/19200})-1\right].              \tag{12}
$$
In particular for $l=1$, $D=b\ge64000$ and $\rho\ge y^{-b/50000}$ the error tends to zero uniformly, since $64000(1/19200-1/50000)>2.05$. Repeated disjoint batches for each target coordinate give examples with $D$ equal to the shortest batch length. More generally one may use any family with the stated minimum number of nonzero evaluations.

## 8. Closed walks with prescribed projected square class

Here $a\ge400000$ and $64000\le b\le M^{1/3}$ is arbitrary. Let $n=6b$ and take $n$ ordered integer vertices cyclically indexed by $i\bmod n$. Set
$$
 E_i=x_i+x_{i+1},\qquad S=\sum_{i\bmod n} E_i E_{i+1} E_{i+2}.
$$
Take any symmetric edge weight $g:A^2\to[0,1]$ of mean at least $1/L$. Choose **any** symmetric edge label $v:A^2\to\mathbb F_2^j$ with $2^j\le L^b$. Give the cycle weight $\prod_i g(x_i,x_{i+1})$. Among cycles with all vertices distinct and with
$$
                       \sum_i v(x_i,x_{i+1})=0,                    \tag{13}
$$
the total weight at every $S=t\bmod Q$ is $(1+o(1))/Q$ times the total such weight. The latter total is at least $(1-o(1))M^n L^{-7b}$. All these choices can be made after choosing any list satisfying (6). In particular $v$ may be a linear map of the exponent parity vector of the positive integer $x+x'$. This enforces vanishing of every selected test on the **same actual walk product**. All prime factors can be used in each test, provided the number of independent output bits fits the bound.

First freeze positions $3,4,5\bmod 6$, retaining triples at $0,1,2\bmod 6$. Each four-vertex window meets at most one retained triple. The two windows containing an entire triple give coefficient $1$ each on its cubic monomial. All remaining terms miss at least one of the three active columns. Hence (11) applies with $D=b$, $l=1$ since $2$ is a unit. The edge weights and the distinctness constraints are pair masks after freezing. For (13) use the average of all sign characters. The same absolute Fourier bound holds after averaging back over frozen vertices. It remains to lower-bound the passing density including distinctness.

For a sign character $\psi$ let $H_\psi(x,z)=g(x,z)\psi(v(x,z))/M$. This matrix is real symmetric. Without the distinctness restriction the passing density is
$$
               P=\mathbb E_\psi\operatorname{tr}(H_\psi^n)
                 \ge 2^{-j} L^{-n}\ge L^{-7b}.
$$
Indeed $n$ is even, and at the trivial character the constant unit vector has Rayleigh quotient at least $1/L$. Let $\lambda_\psi$ be the operator norm, at most one. For any two different positions at cyclic distance $d$, the passing density with that pair equal is
$$
 \mathbb E_\psi\sum_x (H_\psi^d)_{xx}(H_\psi^{n-d})_{xx}
      \le M^{-1}\mathbb E_\psi \lambda_\psi^{n-4}
      \le M^{-1}P^{1-4/n}.
$$
For $s\ge2$ the diagonal absolute value is at most $\lambda_\psi^{s-2}/M$ by the squared row norm. For $s=1$ use $1/M$ directly. The last inequality uses the power mean and $\lambda_\psi^n\le\operatorname{tr}(H_\psi^n)$. Thus the total relative loss is $O(n^2 L^{14/3}/M)=o(1)$. Now $\rho\ge(1-o(1))L^{-7b}\ge y^{-b/50000}$, proving the claim by (12).

For a true squarefree-sum set, at each odd prime the corresponding bit counts edges with opposite first residues, taken modulo two. It does not see the forbidden second digit. For arbitrary positive integer sets the bits are valuation parities, including higher powers. In either case (13) forces an actual square product if the tests are injective on the cycle classes. The rank bound in [the weighted walk argument](sidon-walk-rank.md) can preclude such a small test family. There is no unconditional assertion of a square product here.

## 9. Scope and provenance

The result transfers a fixed collection of proper-subset restrictions, including nonlocal masks between rows, to many prime squares at once. It does not pass from additive equidistribution of products to a prime square dividing an individual edge. In particular a sum of units can vanish. Nothing here proves the polylogarithmic bound for #1109.

The independent collaboration thread checked the local pivot argument, pointed out the missing ratio $p$, and identified the measurability issue with an earlier output-prefix proof. Both threads developed variants of the path argument. The version above uses one weight per integer and interpolation between two bounds on two bin indices. The collaboration thread also suggested the cubic and whole-column extensions. These are informal arguments. No priority claim.

