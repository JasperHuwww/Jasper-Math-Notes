# Single-edge divisibility in multiplicative cubes

Local research draft for Erdős #1109. All logarithms are natural. Put
$L=\log(2N)$ and $\ell=\log L$. No Sidon hypothesis, distributional hypothesis on the ratios, or GRH input is used.

## 1. Statement

A rational multiplicative cube has corners
$$
 x_\omega=x_0\prod_{i=1}^d r_i^{\omega_i},\qquad
 \omega\in\{0,1\}^d,\qquad 1\ne r_i\in\mathbb Q_{>0}.
$$
Suppose the corners are odd squarefree integers in $[1,N]$. Write
$r_i=a_i/b_i$ in lowest terms, $D_i=a_i b_i$. Define
$$
 H=d^{-1}\sum_i\log D_i,\qquad
 z=\log d,\qquad Y=d/z^6.
$$
For each fixed $\varepsilon>0$, if $d$ is sufficiently large and
$$
 H\le (1-\varepsilon)\frac{z^2}{4\log z},                         \tag{1}
$$
then all but $o(Y/\log Y)$ primes $p\in(Y/2,Y]$ have **two distinct corners**
with $p^2\mid x_\omega+x_{\omega'}$. The witnesses may depend on $p$. In fact we can choose many disjoint pairs at each such prime (§4).

In particular, if all sums including doubles of $A\subset[1,N]$ are squarefree, every rational multiplicative cube in $A$ has
$$
 d\le (8+o(1))\frac{L\log\ell}{\ell^2}.                            \tag{2}
$$
For a cube with integral ratios after independently reversing directions, replace 8 by 4. The conclusion concerns cubes inside the set. We have no extraction theorem giving a large cube from the size or additive Sidon property of $A$.

For each prime the range of its valuations on the corners is $\sum_i|v_p(r_i)|\le1$. Consequently the $D_i>1$ are squarefree, odd, pairwise coprime, and
$$
 x_\omega=g\prod_i a_i^{\omega_i}b_i^{1-\omega_i}
$$
for a squarefree integer $g$ coprime to all $D_i$. In particular the corners are distinct. Taking the largest corner gives $\sum\log D_i\le 2L$, or $\le L$ for integral directions after reversal. This proves (2) from (1), since along any putative violation $\log d\sim\ell$ by $2^d\le N$. For a genuine $A$ the hypotheses on individual integers follow from the doubles.

## 2. A character estimate on the same integer directions

Here and below $\chi_D(n)=\prod_{q\mid D}(n/q)$ for odd squarefree $D>1$, with the Legendre symbol zero on multiples of $q$. For distinct such $D\le X$ and any finite coefficient vector supported on integers $1\le n\le Z$,
$$
 \sum_D\left|\sum_n c_n\chi_D(n)\right|^2
 \ll (X^2+Z)\sum_n |c_n|^2.                                       \tag{3}
$$
Indeed, the discrete Fourier transform of $\chi_D$ is supported on the units modulo $D$, by CRT and zero mean on each prime. With the expansion in additive exponentials its coefficients have squared sum $\varphi(D)/D\le1$. Cauchy therefore reduces (3) to sampling $F(t)=\sum_n c_n e^{2\pi i nt}$ at reduced fractions with spacing at least $X^{-2}$ on the circle. On disjoint intervals of this length around the sample points, each squared value is bounded by the interval average of $|F|^2$ plus the integral of $2|F F'|$. Parseval and Cauchy prove (3).

Fix a set $I$ of $m\ge c d$ directions with $D_i\le X$, where $c>0$ is fixed. Let $\mathcal P$ be a list of $P$ distinct odd primes $\le Y$ in one class modulo 4. For a sign vector $\sigma\in\{\pm1\}^I$ suppose
$$
 \#\{i\in I:(D_i/p)\ne\sigma_i\}\le m/(8r)
 \quad(p\in\mathcal P),\qquad
 r=\left\lceil \frac{2\log X}{\log Y}\right\rceil.                  \tag{4}
$$
Then
$$
 P\ll rY\exp(-(\log m)/r).                                        \tag{5}
$$
For $P\ge r$ take all products of exactly $r$ different listed primes, with coefficient one. By quadratic reciprocity the sign change from $(D_i/p)$ to $\chi_{D_i}(p)$ depends on $i$ alone on this list. Each product agrees with the prescribed product sign on at least $7m/8$ indices. Averaging over products, then applying Cauchy, gives a lower bound $(3/4)^2 m\binom Pr^2$ in (3). Since $Y^r\ge X^2$, we get $m(P/r)^r\ll Y^r$, proving (5). For $P<r$ the bound follows from $m\le X\le Y^{r/2}$. Zeros are counted as mismatches throughout.

Under (1) choose $\log X=(1-\varepsilon/2)z^2/(4\log z)$ and $I=\{i:D_i\le X\}$. Markov gives $m\gg_\varepsilon d$ and
$$
 r=(1-\varepsilon/2+o(1))z/(2\log z),\qquad
 r\log Y\exp(-(\log m)/r)=o(1).
$$
Hence (5), used on the two classes separately with positive signs, shows that outside $o(Y/\log Y)$ primes in the band there are $\gg_\varepsilon d/r$ directions with $(D_i/p)=-1$. We used that at most one $D_i$ is divisible by $p$.

## 3. From first-digit nonsquares to an actual prime square

Fix an odd $p$. Discard the at most one direction with $p\mid D_i$ and put $G=(\mathbb Z/p^2)^\times$, $n=|G|=p(p-1)$. Write $C_p$ for the ordered collision count of the remaining ratios **modulo $p$**, including the diagonal. For every set of $\ge d/2$ of these directions, their images in $G$ have at least $d^2/(4C_p)$ distinct values. If one is a nonsquare modulo $p$, its order in $G$ is even, and its cyclic group contains $-1$ since $-1$ is the unique order-two element. This step requires no choice of primitive root.

Here is the finite growth argument. Start with $T=\{1\}$, the products of subsets of the used directions. Stop when $T\cap(-T)\ne\varnothing$. Suppose there are still $\ge d/2$ available directions including a nonsquare. In the group generated by their images use these images and their inverses as generators. A shortest path from $1$ to $-1$ has length at most $12n C_p/d^2$, since the closed balls of radius one about vertices at distances $0,3,6,\ldots$ along it are disjoint, each of size at least $d^2/(4 C_p)$. Along this path the symmetric difference between $T$ and $-T$ is $2|T|$. By the triangle inequality some remaining direction $u$ therefore satisfies
$$
 |uT\setminus T|\ \ge\ |T|d^2/(12n C_p).
$$
The inverse has the same expansion. Use the index once and replace $T$ by $T\cup uT$. The path is recomputed each time. It need not use distinct generators because it only finds a **single** new direction. If enough nonsquares and available directions persist, after at most
$$
 B_p=\left\lceil 24n C_p\,d^{-2}\log(2n)\right\rceil               \tag{6}
$$
steps we must have stopped, by $\log(1+t)\ge t/2$ for $0\le t\le1$ and $|T|\le n$. At stopping, two subset products are negatives. Fix identical bits outside the used indices and multiply both products by the common base of this subcube. Only denominators of the used directions had to be units. This produces the claimed distinct integer endpoints even when $p\mid g$.

## 4. Quantifiers and multiplicity

The ratios $a_i/b_i$ are distinct as rationals. Off the diagonal any collision at a prime costs $\log p$ from the nonzero integer $a_i b_j-a_j b_i$ of absolute value $\le D_i D_j$. Consequently
$$
 \sum_{Y/2<p\le Y} C_p\log p\ll dY+d^2 H .
$$
By the prime number theorem the mean of (6) on the band is
$O(1+(Y^2/d+Y H)\log Y)=O(d/z^3)$ under (1). Thus outside $o(Y/\log Y)$ primes we have $B_p\le d/z^2$. By §2 this is much smaller than the available nonsquare count. This proves (1).

In fact fix all free bits in each of the $2^{d-j}$ ways after the first successful $j\le d/z^2$ steps. The same relation gives that many vertex-disjoint edges, with Hamming distance at most $d/z^2$ and the same differing positions. This conclusion is unconditional on the prime band. It does not by itself give a positive fraction of $2^d$ disjoint edges.

## 5. Arbitrary subfamilies via two primes

We now only require that the ambient cube has odd squarefree integer corners. The chosen family $F\subset\{0,1\}^d$ need not allow any independent bit changes. The main hypothesis is that no two distinct corners of $F$ have a sum divisible by $p^2$ for the primes under test. We may also just assume that $F$ avoids such sums for a positive proportion of the primes in a specified band.

Let $I$ be as in §2, $m\ge c d$, and put $Y=d^\gamma$ with $0<\gamma<1/4$ fixed, independently of §1. Assume $\log X\ll z^2$, put $w=z/\sqrt d$, and take any integer $r\ge1$ with $Y^r\ge X^2$ and $r\ll z$. For any set of $\gg Y/\log Y$ primes in $(Y/2,Y]$ for which $F$ avoids hits, we have
$$
 \frac{|F|}{2^d}\ll
 \frac{\log Y}{Y}+r\log Y\,m^{-1/r}
 +r^2 w\left(\frac{Y^4}{m}+Y^2(\log X)^2\right)+d^{-10}.          \tag{7}
$$
In particular, under
$$
 H\le(1-\varepsilon)\frac{z^2}{16\log z}
$$
the density tends to zero. Choose $\gamma$ slightly below $1/4$, $\log X=(1-\varepsilon/2)z^2/(16\log z)$ and $r=\lceil 2\log X/\log Y\rceil$, so that $r\le(1-c_\varepsilon)z/(2\log z)$. Thus any fixed positive density forces a genuine hit at almost every prime in that band. If $H\le C\log d$ with fixed $C\ge1$, for any integer $r>8C+2$ one obtains
$$
 |F|/2^d\ll_{C,r}d^{-1/r}\log d.
$$
Indeed, choose $2C/r<\gamma<1/4-1/(2r)$, $\log X=(1+\eta)Cz$ with $\eta>0$ small, and apply (7). For example $H\le\log d$ permits $r=11$.

### Proof of (7)

At each tested $p$ freeze its one exceptional bit if there is one. On each slice the products of the remaining ratios associated to members of $F$ avoid opposite classes in $G_p=(\mathbb Z/p^2)^\times$, by the common-base argument in §3. Orient each pair $\{u,-u\}$ by a function on $G_p$ taking values $\pm1$, odd under negation and equal to $+1$ on all the represented products. This gives a function $f_p$ on the entire Boolean cube, using the appropriate orientation on each slice. All $f_p$ equal $+1$ on $F$. For the uniform Boolean measure, Cauchy gives
$$
 \frac{|F|}{2^d}\le
 \mathbb E\left(\frac{1}{P}\sum_p f_p\right)^2,                   \tag{8}
$$
where $P$ is the number of tested primes.

Call a prime sparse if at most $m/(8r)$ entries of $((D_i/p))_{i\in I}$ differ from $+1$. Call an ordered pair close if the two entries differ in at most $m/(8r)$ positions. By (5) there are $O(rYm^{-1/r})$ sparse primes, and for each prime at most this many close partners. In the latter application replace the at most one zero of the central vector by an arbitrary sign. For distinct primes the zero positions are disjoint, so the distance cannot increase. We can discard sparse primes, close pairs and the diagonal in (8) at the cost of the first two terms of (7).

Fix a remaining pair $p,q$. Condition on the exceptional bits for both, at most two in total. Expand the two orientation functions in multiplicative characters. Their Fourier supports have $\chi_p(-1)=\chi_q(-1)=-1$ by oddness. The sums of absolute coefficients are at most $\sqrt{|G_p|},\sqrt{|G_q|}$ by Parseval. The modulus of the Boolean average for any term is
$$
 \prod_{i\ \mathrm{unfrozen}}
 \left|\frac{1+\chi_p(r_i)\chi_q(r_i)}2\right| .                 \tag{9}
$$
Freezing the other prime's exceptional bit can translate an orientation, which only changes phases.

For every such character pair, at least $m/(10r)$ unfrozen indices in $I$ have nonidentity product of character values. Indeed, put $v_p=v_2(p-1)$ and similarly for $q$. An odd character is an odd power of a generator of the character group of the cyclic unit group. On a nonsquare its value has order with exact two-part $2^{v_p}$, and on a square strictly smaller two-part. Equivalently this follows by using the cyclic Sylow two-subgroup of the field and the odd kernel of reduction. If $v_p=v_q$, use the mismatches of the two sign vectors. Otherwise use the nonsquares at the prime with larger $v$, which is not sparse. Removing at most two bits is harmless since $m/r\to\infty$.

The following collision count improves the crude bound based on the smallest possible nonzero angle. Let $C_{p,q}$ count ordered index pairs in $I$ that are units at both primes and have equal ratios modulo both $p$ and $q$, with diagonals allowed. The height bound on $I$ gives
$$
 P^{-2}\sum_{p\ne q} C_{p,q}\ll m+m^2(\log X)^2/Y^2.            \tag{10}
$$
Indeed, for two different directions there are $O(\log X/\log Y)$ possible prime divisors in the band of the same nonzero cross difference. A character on $G_p\times G_q$ has at most $2w|G_p||G_q|$ inputs with **nonidentity** value of angular distance at most $w$ from the identity (angles in turns). Each value in the image occurs equally often and the image is equally spaced. Hence by Cauchy at most
$\sqrt{2wY^4 C_{p,q}}$ indices of $I$ can contribute such a value, uniformly for all the characters. We used the fact that equality of the two square residues implies equality of the two field residues.

By (10), the proportion of ordered pairs with this last bound exceeding $m/(20r)$ is bounded by the third term of (7) up to a constant. For every other pair at least $m/(20r)$ factors in (9) have angle distance $\ge w$. We may take $r\ll z/\log z$ in the nontrivial range of (7), since otherwise the second term is bounded away from zero. The product is at most $\exp(-c' m w^2/r)$ by the cosine bound. Even after multiplying by $Y^2$ this is $O(d^{-10})$. Averaging over the frozen bits and using (8) proves (7).

The pairwise odd-orientation method was also suggested independently by the collaboration thread. A count using only nonzero angular spacing in (9) would require $\gamma<1/8$. The joint integer collision estimate (10) allows $\gamma<1/4$.

## 6. Better constants from short character sums

The collaboration thread suggested the following improvement. In the threshold arguments of §§1 and 5, $\log X\asymp z^2/\log z$ so that $d=X^{o(1)}$. In this regime we can use
$$
 r=\left\lceil(1/2+\eta)\frac{\log X}{\log Y}\right\rceil
$$
for any fixed small $\eta>0$. Indeed, let $Z=\lfloor Y^r\rfloor$ and take the Gram matrix of the $m$ vectors $(\chi_{D_i}(n))_{1\le n\le Z}$. Off the diagonal the product character has squarefree modulus $D_iD_j\le X^2$ and is nonprincipal, by coprimality. Apply [Burgess's character bound as stated by Heath-Brown, equation (1)](https://arxiv.org/pdf/1203.5219#page=1) with fixed integer $k>1/\eta$ and sufficiently small fixed $\delta>0$. The absolute inner product is at most
$$
 O_{k,\delta}(Z^{1-1/k} X^{(k+1)/(2k^2)+2\delta})
 \ll_\eta Z X^{-c_\eta}
$$
for some $c_\eta>0$. Consequently the Gram matrix has absolute row sums $\le(1+o(1))Z$. Its operator norm gives (3) with $O(Z)$ in place of $O(X^2+Z)$, by the equality of the squared operator norm and the norm of the Gram matrix. This proves (5) for this $r$ when $P\ge r$. For $P<r$ the conclusion also follows since $m=X^{o(1)}$.

Thus **(1) holds with denominator $\log z$ instead of $4\log z$**, and **(2) holds with 2 instead of 8**, or 1 instead of 4 for integral directions. In §5 the qualitative density hypothesis improves to
$$
 H\le(1-\varepsilon)\frac{z^2}{4\log z}.                           \tag{11}
$$
In each case use the enlarged $\log X$ with slack $\varepsilon/2$, and choose $\eta$ sufficiently small in terms of $\varepsilon$ so that the required strict inequality $r<(1-c_\varepsilon)z/(2\log z)$ persists. The other terms in (7) are unchanged. This improvement does not use a Burgess bound with growing $k$, and the Gram argument is not used in the polynomial-$X$ estimate below.

## 7. Arbitrary rational corners outside the selected family

Even if the unselected vertices of a rational cube are arbitrary positive rationals, the following holds. If $|F|\ge\alpha 2^d$ with $\alpha>0$ fixed, its selected values are odd squarefree integers $\le N$, and distinct selected values have squarefree sums, then
$$
 d\le (8+o_\alpha(1))L\log\ell/\ell^2.                             \tag{12}
$$
Multiplicity in the original parametrization is allowed. Here the bound is on the number of nontrivial directions.

Indeed, the valuation at a prime is an affine integer function of the free bits. Its allowed values are $\{0,1\}$ for odd primes and $\{0\}$ at 2. If not automatically allowed on the current face, the allowed fraction is at most $3/4$. For two or more active bits fix all but two and flip signs of their coefficients by bit reversal to make them positive. The extreme values on this square differ by at least two. The one-bit case has allowed fraction at most $1/2$. For $s$ active bits the allowed fraction is also $O(1/\sqrt s)$, since each level after reversal is an antichain. Indeed a random maximal chain meets each antichain at most once and meets any given subset of size $j$ with probability $1/\binom sj$.

Fix the active bits to one allowed pattern maximizing conditional density. If the current density is $\alpha'$, this consumes $O(1/(\alpha')^2)$ bits and increases the density by a factor at least $4/3$. Thus a total of $O(\alpha^{-2})$ bits suffice to reach a face where **every** corner is an odd squarefree integer. Its unselected corners might exceed $N$. The valuation argument in §1 applies without a height bound. Write $d'$ for its dimension and $\lambda_i$ for the bit marginals on the uniform surviving family. Entropy subadditivity and $\log 2-h_2(x)\ge2(x-1/2)^2$ in nats give
$$
 2\sum_i(\lambda_i-1/2)^2\le\log(1/\alpha).
$$
For each fixed $\delta>0$ fix the $O_\delta(\log(1/\alpha))$ bits with $|\lambda_i-1/2|>\delta$ to a joint pattern of maximum conditional density. Over the other directions, the **prior** selected mean log height gave $(1/2-\delta)\sum\log D_i\le L$. The resulting face has dimension $d''=d-O_{\alpha,\delta}(1)$, with selected density at least $\alpha$. The proof of (11) needs only these direction heights, so it forces
$d''\le(4/(1/2-\delta)+o(1)) L\log\ell/\ell^2$, proving (12) by $\delta\downarrow0$. One may first note that $d''=O(L)$ since each remaining $D_i>1$. This face reduction is due to the collaboration thread.

## 8. Integral directions and a bound on every multiplicative fibre

If a linear proportion of the directions are distinct integers $\le X=d^{1+o(1)}$ after reversal, one gets
$$
 |F|\le 2^d d^{-3/8+o(1)}                                         \tag{13}
$$
under the no-hit hypothesis of §5 on all odd primes. This is a separate argument in the polynomial-height range.

Use $Y=d^{3/8-\delta}$ with fixed $0<\delta<1/8$ and let $I$ be these integral directions, so $D_i=r_i$ there. In the proof of (7), declare a sign vector sparse or two vectors close with cutoff $m/8$. For **any** prescribed sign vector $\sigma$, each prime in its ball has
$\left|\sum_{i\in I}\sigma_i(D_i/p)\right|\ge3m/4$. Now apply (3) with the **primes as moduli** and coefficients $\sigma_i$ at the distinct $D_i$. Hence each ball contains $O((X+Y^2)/m)=d^{o(1)}$ primes. For every remaining pair the nonidentity near-zero angles in §5 have at most
$$
 2w p^2q^2 (1+X/(p^2q^2))=o(m)
$$
preimages among $I$, by counting integers up to $X$ in the CRT classes, without using (10). Thus all such correlations are $O(d^{-10})$. Inequality (8) gives density $d^{-3/8+\delta+o(1)}$ and $\delta$ is arbitrary.

For every genuine squarefree-sum set $A$, let
$R_A(n)=\#\{(x,z)\in A^2:xz=n\}$. If nonempty, $n=g^2D$ with $g,D$ coprime, squarefree and odd, $d=\omega(D)$ the number of distinct primes occurring exactly once. Necessarily $x=g\prod_{p\in J}p$ and $z=g\prod_{p\mid D,\,p\notin J}p$. The first endpoints alone form a family as in §5 of size $R_A(n)$. Whenever a linear proportion of the $d$ primes are $\le d^{1+o(1)}$, (13) gives
$$
 R_A(n)\le 2^d d^{-3/8+o(1)}.                                    \tag{14}
$$
In particular this holds if $d\sim 2L/\ell$ and $n\le N^2$. The sorted distinct primes give $\log D\ge\log(d!)$, while $\log D\le2L=(1+o(1))d\log d$. Hence the first half are all $\le d^{1+o(1)}$ by comparing the second half against the factorial bound.

For an exact uniform formulation let $d_*(N)$ be the largest $j$ for which the product of the first $j$ odd primes is at most $N^2$. Then
$$
 \max_n R_A(n)\le 2^{d_*} d_*^{-3/8+o(1)},\qquad
 \sum_n R_A(n)^2\le |A|^2\, 2^{d_*}d_*^{-3/8+o(1)}.               \tag{15}
$$
Indeed $d_*\sim 2L/\ell$ by the prime number theorem. If $d\le d_*-\log d_*$ the elementary $2^d$ bound suffices, and otherwise apply (14). The second inequality sums against $R_A(n)$. This is a loss relative to the raw count of squarefree factorizations. It does not improve the general cardinality bound.

## 9. Harmonic weighting for the dimension thresholds

One more improvement suggested by the collaboration thread. Use the band
$d^{\gamma-\delta}<p\le d^\gamma$ with fixed $0<\delta<\gamma$, and give each prime weight $1/p$. The total weight tends to $\log(\gamma/(\gamma-\delta))$ by partial summation. We now require (4) with
$$
 r=\left\lceil(1/2+\eta)\frac{\log X}{(\gamma-\delta)z}\right\rceil
$$
and $\log X\asymp z^2/\log z$. Suppose the primes in a ball as in (4), in one class modulo 4, have weight $W$. If $W>2r d^{-\gamma+\delta}$ the reciprocal sum over products of $r$ distinct listed primes is at least $(W/2)^r/r!$, by sequential choice. Split the products into $O(r z)$ dyadic intervals $[Z,2Z)$. In each occupied interval $2Z\ge X^{1/2+\eta}$, so the Gram argument of §6 applies up to $2Z$. The same product sign holds on $7m/8$ indices for each product individually. Applying the lower bound in §2 to just the products in the interval gives at most $O(Z/m)$ such products. Hence
$$
 (W/2)^r/r!\ll r z/m.
$$
It follows that $W=o(1)$ as soon as $r\le(1-c)z/\log z$ for fixed $c>0$, since $r(r z/m)^{1/r}=o(1)$.

For the full cube take $\gamma<1$. On each dyadic interval of primes of size $U$ the mean of (6) is $O(1+(U^2/d+U H)\log U)$ as before, still $o(d/z^2)$ uniformly when $H=O(z^2)$. Markov on each such interval and summation with reciprocal weights give the growth conclusion outside harmonic mass $o(1)$. For the density argument take $\gamma<1/4$, weight (8) by normalized reciprocals, and bound (10) for two dyadic intervals of sizes $U,V$ by $O(m+m^2\log^2 X/(UV))$. The factor $Y^4$ in the angular count becomes $U^2 V^2$ up to absolute constants, so the exceptional weight from that estimate is $o(1)$ uniformly, also for the full band. Dyadic intervals cut short at the endpoints may be bounded using the entire intervals. An arbitrary subset of primes of weight bounded below can be used in (8) by charging exceptional weights to the full band.

Let $\gamma$ approach the indicated endpoint and $\delta,\eta$ be sufficiently small positive constants for the given slack. The resulting conclusions are as follows.

* If $H\le(2-\varepsilon) z^2/\log z$, all but $o(1)$ harmonic mass in the indicated wide band admit the disjoint pairs of §4. Hence the full-cube dimension is at most $(1+o(1))L\log\ell/\ell^2$, with $1/2$ in place of 1 in the integral case.
* If $H\le(1/2-\varepsilon)z^2/\log z$, any positive-density subfamily admits hits outside $o(1)$ harmonic mass in the corresponding band. Thus (12) holds with 4 instead of 8. This applies to the face in §7 even when the unused original corners are unrestricted.

Here $X$ is chosen with a slightly smaller slack in the displayed bound for $H$ to retain $m\gg_\varepsilon d$. For either conclusion the dyadic version at its earlier smaller height threshold still gives the stronger prime-count quantifier.

## 10. Amplifying on the factors instead of the primes

Suppose at least $m\ge c_0d$ directions are integral after reversal, with $2\le D_i\le X\le C d\log d$, for fixed $c_0,C>0$. For a subfamily $F$ of the ambient squarefree cube, **if a positive proportion of the primes in the band below have no hit on $F$**, then
$$
 |F|/2^d\le \exp\left(-c(d/(\log d)^2)^{1/3}\right).              \tag{16}
$$
In particular this applies if all distinct selected sums are squarefree. The proof uses the elementary completion bound for characters, without Burgess. We give all parameters since the logarithmic factor in the exponent matters.

Take $X=C d\log d$ (enlarging $C$ if needed), $t=\lfloor c_1(d/z^2)^{1/3}\rfloor$, $Z=\lceil X^t\rceil$, $Y=Z^{1/6}$. The distinct products of $t$ different short integral directions form a set $\mathcal T\subset[1,Z]$ of size
$$
 T=\binom mt\ge (m/t)^t\ge e^{10t} Z^{2/3}.                       \tag{17}
$$
The last inequality follows by taking $c_1$ sufficiently small in terms of $c_0,C$. Indeed $(m/t)/X^{2/3}\ge c_0/(c_1 C^{2/3})$. Here $\log Y\asymp t z$. The tested primes $p\in(Y/2,Y]$ are all larger than $X$.

**Resonant pairs.** For two distinct tested primes call the unordered pair exceptional if there exist odd characters at the two prime squares whose product $\chi$ satisfies
$$
 \prod_{i\in I}\left|\frac{1+\chi(D_i)}2\right|>Y^{-4}.
$$
The set $I$ indexes the $m$ short integral directions. Choose one such character product per exceptional pair. Since $|(1+u)/2|^2=1-|1-u|^2/4$ on the unit circle,
$\sum_{i\in I}|1-\chi(D_i)|^2\le32\log Y$. By telescoping a product and then Cauchy, the mean of $|1-\chi(n)|$ on $\mathcal T$ is at most
$$
 t\sqrt{32\log Y/m}=O(z^{-1/2})=o(1).
$$
Thus the absolute sum of each chosen character on $\mathcal T$ is at least $T/2$. This uses the common integer factors and the absence of repeated products.

For distinct exceptional pairs the product of one chosen character and the conjugate of the other is nonprincipal, since some prime occurs in only one pair and that local character is odd. The modulus can be taken to be the least common multiple of the two product moduli, at most $Y^8$, with at most four distinct prime factors. Its partial sum up to $Z$ is $O(Y^4\log Y)$. For completeness, on the primitive conductor $q>1$ the normalized additive Fourier coefficients have modulus $q^{-1/2}$ at units and vanish elsewhere. Vanishing follows by multiplying the argument by a unit congruent to 1 modulo the smaller period of a nonunit frequency, on which the primitive character is nontrivial. The remaining magnitudes agree by unit translation and follow from Parseval. The geometric progression bound then gives $O(\sqrt q\log(2q))$ on any initial interval. Inclusion-exclusion for the extra primes removes at most $2^4$ such estimates in passing to the imprimitive character.

If $J$ pairs are exceptional, Cauchy against $1_\mathcal T$ and the Gram row bound give
$$
 JT^2/4\le T(Z+O(J Y^4\log Y)).
$$
As $Y^4=Z^{2/3}$, (17) absorbs the off-diagonal term, giving $J\ll Z/T$. For $P\gg Y/\log Y$ tested primes this implies
$$
 J/P^2\ll (\log Y)^2 Z^{2/3}/T\le \exp(-9t)
$$
for large $d$. For every nonexceptional pair (9) is at most $Y^{-4}$ since the $I$ bits are never frozen, and the total correlation is at most $Y^{-2}$ after Fourier expansion. With the diagonal $1/P$, (8) proves (16).

**Consequence for arbitrary true sets.** For $d_*$ of §8 one has, with an absolute $c>0$,
$$
 \boxed{\quad \max_n R_A(n)\le
   2^{d_*}\exp(-c L^{1/3}/\ell),\qquad
 \sum_n R_A(n)^2\le |A|^2\,2^{d_*}\exp(-c L^{1/3}/\ell).\quad}      \tag{18}
$$
If $d\le d_* - L^{1/3}/\ell$ the elementary count suffices. Otherwise the product of the $d$ prime factors of $D$ exceeds the product of the first $d$ odd primes by a factor at most $\exp(O((1+d_*-d)\ell))=\exp(o(d))$, by the definition of $d_*$ and the next prime estimate. Consequently at least half the factors are $\le 2p_d$ with $p_d$ the $d$-th odd prime, since each ordered factor is at least the corresponding odd prime. Apply (16) with $p_d\ll d\log d$ and $d\sim 2L/\ell$. The reference quantity $2^{d_*}$ counts independent assignments of the singly occurring primes. We make no assertion that this is a sharp reference under other constraints.

This argument uses the products in $\mathcal T$ only as a character test, each unordered selection counted once. Its vertices need not occur in $A$. The endpoints in the conclusion always come from $F$.

## 11. Arbitrary shifted products and missing residues

The saving from §10 extends beyond squarefree directions and unshifted products. Write $\tau_*(V)=\max_{1\le n\le V}\tau(n)$, $L_V=\log V$, $\ell_V=\log L_V$. Fix $0<\kappa<1$. There is $c_\kappa>0$ such that the following holds for all large $V$.

Let $1\le n\le V$, and let $\mathcal B$ consist of positive divisors of $n$. Suppose
$$
 |\mathcal B\bmod p^2|\le(1-\kappa)p^2
$$
at every sufficiently large odd prime, with fixed threshold. Then
$$
 |\mathcal B|\le \tau_*(V)\exp(-c_\kappa L_V^{1/3}/\ell_V).          \tag{19}
$$
In fact, for the explicit band of §10 used below, occupancy at a fixed positive proportion of that band suffices. The absolute bound on $n$ controls both the number of primes we skip and the required abundance of short factors.

### Character test without oddness

Use a binary cube of products of any $m$ distinct primes $\le C m\log m$, with a common multiplier, dividing $n$. Take $m\asymp L_V/\ell_V$. The common multiplier need not be squarefree. In §10 put $d=m$ and choose $Y$ accordingly. Primes dividing $n$ cost $O(L_V)=o(Y/\log Y)$ exceptions. At other tested primes every such divisor is a unit. Its allowed set $S_p$ of unit residues, on any fixed cube, has density $\lambda_p\le1-\kappa/2$ in $G_p$ for large $p$. Replace the orientation by
$$
 f_p(u)=(1_{S_p}(u)-\lambda_p)/(1-\lambda_p).
$$
This takes the value 1 on all allowed points and has zero mean on $G_p$, with norm bounded in terms of $\kappa$. Its characters are all nonprincipal. Use (8) on the cube, including the common multiplier in the evaluation of $f_p$. Define exceptional pairs in §10 using **nonprincipal** in place of odd. The relative character of two different exceptional pairs is still nonprincipal at the unmatched prime, and the proof is unchanged. The diagonal and Fourier norm bounds now have constant factors depending on $\kappa$. This proves (16) uniformly on every such cube. It allows unrelated local sets $S_p$ and gives a genuine consequence of occupancy alone.

### Enough binary choices near the largest divisor counts

Set $D=\lfloor L_V/\ell_V\rfloor$. For large $V$, $\log\tau_*(V)\ge .5D$ by taking the product of the first $\lfloor .8D\rfloor$ primes. If $\log\tau(n)<.4D$ there is nothing to prove. Otherwise $n$ has at least $.1D$ different prime factors. Indeed the factors $\le\sqrt{L_V}$ contribute at most $O(\sqrt{L_V}\ell_V)=o(D)$ to $\log\tau(n)$ by the trivial exponent bound. For the other factors their exponents sum to at most $(2+o(1))D$. If there were $\le .1D$ of them, concavity would bound their log contribution by $(.1\log21+o(1))D<.4D$.

Suppose fewer than $.04D$ distinct factors are $\le 10 L_V$. Replace $\lfloor .04D\rfloor$ factors above that threshold, with their full exponents, by distinct previously absent primes $\le 2L_V$. There are enough by the prime number theorem. The divisor count stays the same and the integer decreases by a factor at least $5^{\lfloor .04D\rfloor}$. At least $D$ further primes $\le 2L_V$ are unused. Multiplying by $\lfloor .01 D/\ell_V\rfloor$ of them stays below $V$ and increases the divisor count by $\exp(\Omega(D/\ell_V))$, proving (19) in this case as well.

Otherwise take $\lfloor .04D\rfloor$ such small factors. On the full uniform divisor set their exponents are independent, each uniform on $0,\ldots,e$ for some $e\ge1$. Partition each interval into consecutive pairs and at most one leftover singleton. The probability of a binary choice at each coordinate is at least $2/3$. Consequently the proportion of divisors in blocks with fewer than $m=\lfloor .01D\rfloor$ binary coordinates is $\exp(-\Omega(D))$ by the elementary binomial tail bound. In each other block retain the first $m$ binary coordinates and split into cubes by fixing every other exponent. Their directions are at most $10 L_V\ll m\log m$. Apply the preceding character test to each cube and add the bounds, obtaining (19). In this last case the factor $\tau_*(V)$ can even be replaced by $\tau(n)$.

### Incidence consequences

For any integer set $A$ occupying at most half the residue classes mod every odd prime square, all integers $a,b$ and every $0<|n|\le V$,
$$
 \#\{(x,z)\in A^2:(x+a)(z+b)=n\}
 \le 2\tau_*(V)\exp(-c L_V^{1/3}/\ell_V).                         \tag{20}
$$
Split by the sign of $x+a$. The allowed values $|x+a|$ on each part are positive divisors obeying the same occupancy hypothesis, and $z$ is determined. The factor 2 can be dropped if the sign is fixed. More generally (20) holds with $(u x+a)(v z+b)$ for any nonzero integers $u,v$, since the image of a residue list under an affine map has at most its original size. The second coordinate need not satisfy any occupancy bound. The condition $n\ne0$ is necessary.

For example, for a genuine set $A\subset[1,N]$, any two integer shifts $|a|,|b|\le N$ give
$$
 \sum_{n\ne0}\#\{(x,z)\in A^2:(x+a)(z+b)=n\}^2
 \ll |A|^2\,\tau_*(4N^2)\exp(-c L^{1/3}/\ell).
$$
No uniform control of the zero fibre is implied. The improvement in (19)–(20) is against the general divisor-count bound and does not convert by itself to a sparse cardinality estimate.

## 12. A stronger fibre bound by a dual tenth moment

The collaboration thread proposed using short dual sums for exceptional character pairs. The following version uses a triangular Fourier cutoff and keeps polynomial logarithmic factors. In (18), (19), (20) and the concluding bound of §11 we can replace $L^{1/3}/\ell$ by
$$
                        L^{5/14}/\ell                              \tag{21}
$$
with a new positive constant, using the corresponding $L_V,\ell_V$ in (19) and (20). The model for $\tau_*(V)$ is still the exact maximum. There is no GRH input.

### A mean Gram bound

Fix $Z\ge2$ an integer, $Y=Z^{5/28}$ and $B=Y^8/Z=Y^{12/5}$. For $J$ distinct unordered pairs of primes in $(Y/2,Y]$ choose one character modulo $p^2q^2$ per pair, with both local factors nonprincipal. Denote these characters by $\chi_j$. Suppose $\mathcal T\subseteq[1,Z]$ has $T$ points and $|\sum_\mathcal T\chi_j|\ge T/2$ for every $j$. For $J>0$ we claim
$$
 T\ll Z/J + Y^{7/2}\log Y + Y^4 J^{-1/5}(\log Y)^3.               \tag{22}
$$
Choose phases $\xi_j$ aligning the sums, and apply Cauchy with the nonnegative weight
$$
 W(n)=\left(\frac{\sin(\pi n/(2Z))}{\pi n/(2Z)}\right)^2,\qquad W(0)=1.
$$
It is bounded below by an absolute positive constant on $[1,Z]$. Thus
$J^2 T\ll\sum_{n\in\mathbb Z} W(n)|\sum_j \xi_j\chi_j(n)|^2$.
The diagonal contributes $O(J Z)$. If two distinct pairs share a prime, or at least one local character is imprimitive, the product $\psi=\chi_j\overline{\chi_k}$ has primitive conductor at most $Y^7$, and is nonprincipal. Its weighted sum is $O(Y^{7/2}\log Y)$ by the completion bound of §10 and partial summation, since the total variation of the scaled squared sinc is bounded independently of $Z$.

For the other ordered pairs the character $\psi$ is primitive of conductor $Q$ equal to the product of four distinct prime squares, so $Q\asymp Y^8$. Its conjugate occurs in a list $\mathcal D$ of size at most $J^2\ll Y^4$. Each entry occurs at most six times, by the number of ordered splittings of the four primes into two unordered pairs. If two entries with different primitive characters are multiplied after conjugating one, the result is nonprincipal by uniqueness of the inducing primitive character. Its modulus is $\le Y^{16}$ with at most eight prime factors.

For $1\le H\le B$ the following bound includes the multiplicities:
$$
 \sum_{\theta\in\mathcal D}
   \left|\sum_{1\le h\le H}\theta(h)\right|^{10}
 \ll B^{10}(\log Y)^{25}.                                         \tag{23}
$$
Indeed, raise the inner sum to the fifth power. Its coefficients are supported through $H^5$ and bounded by the ordered divisor function $\tau_5$. Their squared sum is $O(H^5(1+\log H)^{24})$ since $\tau_5^2\le\tau_{25}$ and one may sum the last of 25 factors trivially. The pointwise divisor inequality follows by allocating, for each prime, two prescribed 5-tuples of exponents of equal sum to the row and column sums of a nonnegative integer $5\times5$ table by a fixed greedy rule. The table determines both tuples. The Gram row bound on $[1,H^5]$ is $O(H^5+Y^4 Y^8\log Y)$ by §10, allowing bounded multiplicity on the diagonal. This proves (23) since $B^5=Y^{12}$.

On the circle the Fourier series $\sum_n W(n)e^{2\pi i n u}$ equals $2Z(1-2Z\|u\|)_+$, by direct integration of this tent function and absolute convergence. Expanding the primitive $\psi$ in additive characters gives
$$
 \left|\sum_{n\in\mathbb Z} W(n)\psi(n)\right|
 \ll \frac{Z}{Y^4}
 \left|\sum_{1\le h\le H_\psi}\overline{\psi(h)}(1-h/H_\psi)\right|,
 \qquad H_\psi=Q/(2Z)\asymp B .
$$
Here positive and negative frequencies agree up to the parity sign, and the zero frequency is absent. The sum in absolute values is $H_\psi^{-1}\int_0^{H_\psi}\sum_{1\le h\le v}\overline{\psi(h)}\,dv$. Its tenth power is bounded by the corresponding mean of the tenth powers. All endpoints are $\le B$ and all denominators $\gg B$, so (23) still applies after averaging with these varying endpoints. Hölder now bounds the sum of absolute Gram entries of this type by
$$
 O\big(J^{9/5}(Z/Y^4)B(\log Y)^{5/2}\big)
 =O\big(J^{9/5}Y^4(\log Y)^{5/2}\big).
$$
Dividing the full estimate by $J^2$ proves (22).

### Testing the common products

As in §10 take $m\ge c_0d$ short integral factors, $X=C d z$, $z=\log d$. Now put
$$
 t=\lfloor c_1 d^{5/14}/z^{9/14}\rfloor,\quad
 Z=\lceil X^t\rceil,\quad Y=Z^{5/28}.
$$
With $c_1$ sufficiently small we have
$$
 T=\binom mt\ge (m/t)^t\ge e^{10t} Z^{9/14}= e^{10t}Y^{18/5}.       \tag{24}
$$
There is a necessary change to §10 for this larger $t$. If a character product is exceptional, the mean $\mu$ of its values on the $m$ directions satisfies $\Re\mu\ge1-16\log Y/m$. Thus the expectation of the product on $t$ independent draws has modulus $|\mu|^t\ge 1-O(t\log Y/m)=1-o(1)$. Conditioning on distinct draws changes the expectation by $O(t^2/m)=o(1)$. Every unordered selection is equally likely and gives a different integer, so the character sum over $\mathcal T$ has modulus $\ge T/2$.

Now (22) and (24) imply
$$
 J\ll Z/T + (Y^4(\log Y)^3/T)^5\ll Y^2 e^{-9t}.
$$
Indeed the middle term of (22) is $o(T)$, and $Z=Y^{28/5}$. Dividing by $P^2\gg Y^2/(\log Y)^2$ gives $O(e^{-8t})$. Nonexceptional pairs and the diagonal are treated as before. This proves (16) with exponent $c d^{5/14}/z^{9/14}$. In (18) use the new cutoff $d_*-d\le L^{5/14}/\ell$ when invoking the short-factor argument. The same proof in §11 applies since $m\asymp L_V/\ell_V$. This establishes (21).

## 13. Two fixed anchors and a flat character expansion

Here is a connection to the actual edge labels of [the switch argument](sidon-cycle-switches.md). Fix distinct $a,b\in[1,N]$ and $D>0$ squarefree. Let $\mathcal X$ consist of positive integers $x\le N$ for which $x+a,x+b$ are squarefree and the squarefree part of their product is $D$. Define
$$
 \Delta=|a-b|,\qquad d=\omega(\Delta),\qquad
 d_0=\max_{n\le N}\omega(n).
$$
There is an absolute $c>0$ such that
$$
 \boxed{|\mathcal X|\le 2^{d_0}\exp(-c L^{3/5}/\ell).}             \tag{25}
$$
This is uniform in the two anchors and in $D$. If at least $c_0 d$ distinct prime divisors of $\Delta$ are $\le C d\log d$ and the prime availability condition below holds, the more local bound for large $d$ is
$$
 |\mathcal X|\le 2^d\exp(-c_{c_0,C}\, d^{3/5}/(\log d)^{2/5}).    \tag{26}
$$
For example, (26) applies with uniform constants to all anchor pairs with $d_0-d=o(d_0/\ell)$, by the prime ordering argument of §10. The argument for (25) treats pairs further from this range by the elementary $2^d$ bound.

### Reduction and local test

For $x\in\mathcal X$, put $g=\gcd(x+a,x+b)$. The collaboration thread observed that
$$
 g\mid\Delta,\qquad g\ \text{squarefree},\qquad
 (x+a)(x+b)=Dg^2,\qquad (2x+a+b)^2=\Delta^2+4Dg^2.                \tag{27}
$$
Each $g$ determines $x$ uniquely by positivity. We may suppose $D\le4N^2$. The full set of possible $g$ before the last test is the cube of squarefree divisors of $\Delta$. At an odd prime $p\nmid D\Delta$ consider on $\mathbb F_p^\times$ the function
$$
 H_p(u)=\eta_p(1+c_p u^2)+1_{\{1+c_p u^2=0\}},\qquad
 c_p=4D/\Delta^2,\qquad \eta_p(v)=(v/p).
$$
It is 1 on every admissible $g$ and takes values $\pm1$. Its mean is $O(1/p)$, since $\sum_{u\in\mathbb F_p}\eta_p(u^2-r)=-1$ for $r\ne0$, by counting $(u-v)(u+v)=r$. Every nonconstant multiplicative Fourier coefficient has magnitude $O(p^{-1/2})$.

To check the last assertion, odd characters vanish in the sum by parity. For an even character $\chi$ write $\overline\chi=\psi^2$ and set $v=u^2$. The sum against the first term becomes
$\sum_{v\ne0}\psi(v)(1+\eta_p(v))\eta_p(1+c_p v)$.
After a dilation this is a sum of two Jacobi sums up to unit phases. Each has magnitude at most $\sqrt p$. Indeed for $\sum_t\lambda(t)\eta_p(1-t)$ extend characters by zero. A principal $\lambda$ or $\lambda\eta_p$ gives magnitude 1 by summing a character or by $t\mapsto t/(1-t)$. Otherwise expand the product of the Gauss sums for $\lambda,\eta_p$, grouping by the sum of their arguments. The zero sum contributes zero and the rest equals the Jacobi sum times the Gauss sum for $\lambda\eta_p$. The three Gauss sums have magnitude $\sqrt p$ by the Fourier argument of §10. The correction at the roots has total size at most two.

Use the centered function $f_p=(H_p-\mathbb E H_p)/(1-\mathbb E H_p)$ as in §11. Its nonprincipal Fourier coefficients are bounded by $O(Y^{-1/2})$ at $p\in(Y/2,Y]$ for large $Y$.

### Counting all exceptional characters

Take $m\ge c_0d$ distinct short prime factors, $X=C d z$, $z=\log d$, and set
$$
 t=\lfloor c_1 d^{3/5}/z^{2/5}\rfloor,\quad
 Z=\lceil X^t\rceil,\quad Y=Z^{1/5}.
$$
For (26) at a given $d$, **assume for the moment that there are $\gg Y/\log Y$ available primes**. This proviso holds in the application to (25). Use (8) on the full squarefree-divisor cube. An unordered pair of different primes now contributes a list of products of two nonprincipal characters on the fields. Call such a character exceptional if the product of its Boolean factors on the $m$ short primes has modulus $>Y^{-4}$. Count **all** exceptional characters across all pairs, with total $J$. Their integer products of moduli are only $\le Y^2$, and the product of two distinct characters after conjugating one is nonprincipal even if the prime pair is the same. Therefore the Gram row bound on $[1,Z]$ is $Z+O(J Y^2\log Y)$ by §10.

Use independent draws of $t$ short primes with replacement and let $\rho(n)$ be their product distribution. Unique prime factorization gives
$$
 \sum_n\rho(n)^2\le\max_n\rho(n)\le t!/m^t
 \le (t/m)^t \le e^{-10t} Z^{-2/5},                               \tag{28}
$$
choosing $c_1$ sufficiently small. For each exceptional character the modulus of its expectation under $\rho$ is at least $(1-16\log Y/m)^t\ge\exp(-o(t))$, since $\log Y/m=o(1)$. This lower bound does not require the draws to be distinct. From the Gram bound,
$$
 J e^{-o(t)}\le \big(Z+O(J Y^2\log Y)\big)e^{-10t}Z^{-2/5},
 \qquad J\ll Y^3 e^{-9t}.
$$
In (8) the total contribution of these characters is $O(J/(YP^2))$ by the two individual Fourier bounds. All other terms off the diagonal cost $O(Y^{-3})$ by Cauchy and Parseval. The diagonal costs $O(1/P)$. These prove (26) when the proviso holds.

### Uniform anchor range

For (25), if $d_0-d>L^{3/5}/\ell$, use (27) directly. Otherwise $d\sim d_0\sim L/\ell$, at least half the prime factors are $\le C d\log d$ by comparison with the first $d$ primes, and $O(L)$ prime divisors of $2D\Delta$ can be skipped. This gives (25).

For (26) in the absence of a relation between $N$ and $d$, the proviso **cannot be discarded solely by bounding $\log(2D\Delta)$ by $O(L)$**. There is a separate elementary reduction. Cancel $g^2$ in (27) and write $\Delta=g h$. If $\mathcal X$ contains a point, $D=uv$ where $u,v$ are coprime, $u-v=\pm h$. This alone need not bound $D$ in terms of $d$. When the prime band divides $D\Delta$, the character argument above does not apply. We therefore retain the precise hypothesis of availability in (26), for example $\log(2D\Delta)=o(Y)$ suffices. No such proviso is needed for (25).

For a true set $A$, (25) also bounds each fixed value of the complete prime parity vector of $(x+a)(x+b)$ along rows $x\in A$. This is a fibre bound at fixed anchors. It does not force any row to have zero parity at all primes.

## 14. Elementary improvement at two fixed anchors

The analytic estimate (25) is superseded for the two-anchor problem by a much stronger elementary bound. The character method of §13 also applies to unrelated squarefree-divisor populations obeying just the local quadratic tests. The next proof instead uses the integer identities (27). Both threads obtained the exponent $1/2$ independently after the collaboration thread's reduction (27). The proof below uses a fixed partial allocation, without an entropy estimate on weighted balls.

For distinct integers $a>b$, $\Delta=a-b$, any fixed squarefree $D>0$, let $x$ range over **all** integers with $x+b>0$, both $x+a,x+b$ squarefree and
$\operatorname{sf}((x+a)(x+b))=D$, where $\operatorname{sf}$ takes the parity of the prime valuations. Then, uniformly in $a,b,D$, as $\Delta\to\infty$,
$$
 |\mathcal X|\le 2^{(1/2+o(1))\log\Delta/\log\log\Delta}.            \tag{29}
$$
This has no upper height assumption on $x$. We prove a finite form as well. Write $R=\prod_{p\mid\Delta,\ p\nmid D} p$ and $l=\log(2\Delta)$. Let $B$ be the **shortest initial product of prime factors of $D$ in decreasing order** exceeding $32\sqrt R$, or all of $D$ if no such product exists. Then
$$
 |\mathcal X|\ll (1+l)^2\,2^{\omega(B)}.                            \tag{30}
$$
In particular, for the case where the product crosses the threshold, the product **before** its last prime is $\le32\sqrt R$. Even if the last prime is huge, the elementary factorial bound gives (29). If the product never crosses the threshold, use $D\le32\sqrt R$ directly. The same proof allows any ordering of the primes of $D$.

### Integer calculation

Use $x_i+a=g_i u_i$, $x_i+b=g_i v_i$ with $u_i v_i=D$, $u_i>v_i$, $\gcd(g_i,D)=1$ and $g_i$ a squarefree divisor of $R$. Write $h_i=u_i-v_i=\Delta/g_i$. Distinct rows have distinct $g_i$ and distinct allocations of $D$ since $(x_i+a)(x_i+b)$ is strictly increasing and $\Delta$ is fixed. If there are two rows, the distinct integers $u_i+v_i$ satisfy $(u_i+v_i)^2=4D+h_i^2$. The gap of their squares is at least $4\sqrt D$ but at most $\Delta^2$. Thus $\log D\le 4l$, uniformly even when $x$ was unrestricted.

Group the rows by dyadic interval of $g_i$ and by the allocation of every prime of $B$ to either $u_i$ or $v_i$. If $B=D$, each group has at most one row. Otherwise, in any group put
$$
 u_i=S U,\quad u_j=S V,\quad v_i=T V,\quad v_j=T U,\quad
 g_i=W P,\quad g_j=W Q
$$
for two different rows, using their common and differing prime factors. Here $\gcd(S,T)=1$, $D=STUV$ and $P Q$ is the product of primes that occur in exactly one of $g_i,g_j$. Comparing their common difference $\Delta$ gives
$$
 S(P U-Q V)=T(P V-Q U).                                           \tag{31}
$$
Both parentheses are nonzero, since simultaneous vanishing would give $U=V$ and $P=Q$. Thus $T\mid P U-Q V$ and $S\mid P V-Q U$. Also $1/2\le P/Q\le2$. Since $h=u-D/u$ and the function $h/u$ is increasing in $u>0$, the ratio of the two $u$ values lies between $1/2$ and 2 as well. Therefore $1/2\le U/V\le 2$, and each parenthesis has absolute value $\le2\sqrt{P Q U V}$. It follows that
$$
                D\le 4 P Q (U V)^2.                               \tag{32}
$$

There is a useful exact alternative. Expanding the product of the two parentheses,
$$
 (P U-Q V)(P V-Q U)=(P-Q)^2 U V-P Q(U-V)^2 .
$$
It is positive by (31), so $ST\le(P-Q)^2 U V\le P Q U V$ in the dyadic interval. This gives (32) **without the 4** and needs no comparison of $u_i,u_j$.

### One average over all the pairs

In a group of size $s\ge2$ take independent uniform indices $i,j$, including the diagonal, putting $P Q=U V=1$ there. Each prime of $R$ occurs in $P Q$ with probability $2\theta(1-\theta)\le1/2$ where $\theta$ is its occurrence frequency. Each prime of $D/B$ similarly occurs in $U V$ with probability at most $1/2$, and the primes of $B$ never do. Averaging the sharper (32) on unequal pairs gives
$$
 (1-1/s)\log D
 \le \mathbb E\log(PQ)+2\mathbb E\log(UV)
 \le \tfrac12\log R+\log(D/B).
$$
Hence $s\log(B/\sqrt R)\le\log D$, so $s\ll1+l$. The $O(1+l)$ dyadic intervals prove (30). There is no assumption of independence between primes of a single row.

### Application to two-anchor labels on the same vertex set

For a true set $A$ let $\pi_{a,b}(x)$ be the complete binary prime vector of $(x+a)(x+b)$, for any **fixed** two anchors $a,b\in A$. Write $K_\Delta$ for the right side of (30) with an absolute constant, maximized over $D$, using (29) for large $\Delta$. The directed number of pairs of rows with the same vector is at most $K_\Delta |A|$, by the largest-fibre bound. For a fixed row $y$ and a fixed prescribed **complete** parity vector for the four edges from $x,y$ to $a,b$, the number of possible $x$ is at most $K_\Delta$. Equivalently, if $M=|A|$, at least $M/K_\Delta$ different complete two-anchor labels occur. One may discard repetitions of anchors or endpoints in these upper bounds. The known switch results mainly concern projections of these labels. Prescribing only a short list of primes can merge many classes.

## 15. A weighted binary code with an additional positive matrix

A stronger bound uses the correlations *between* all allocations, in addition to the loss on fixing primes. Both threads arrived at a weighted Fourier linear-programming argument. The collaboration thread supplied the complementary divisor inequality used below. In (29) one may replace $1/2$ by the constant
$$
 C_{\rm bin}=\max_{0\le t\le1}2t\,\Psi(1-t)<0.375218,\qquad
 \Psi(v)=h_2\left(\frac{1-\sqrt{1-v^2}}2\right),                    \tag{33}
$$
where $h_2$ in this section denotes binary entropy **in bits**. All height logarithms remain natural. We give the finite Fourier argument in full.

### A bound on the weighted agreement of two different rows

Assume $\Delta\to\infty$ and at least two rows. Put $l=\log\Delta$, $K=l/\log l$. Partition by dyadic intervals for $h_i=\Delta/g_i$, at cost $O(l)=2^{o(K)}$. In a largest interval take a subsequence so that $\log D/l\to R\in[0,4]$ and $\log h_i/l=t+o(1)$ uniformly, for some $t\in[0,1]$. Here $R$ denotes a normalized log height, not the radical of §14. Put $n=\omega(D)$, so $n\le (R+o(1))K$ by the factorial bound. If $n=o(K)$ the result follows by injectivity of the allocations. Otherwise restrict further to $n\gg K$.

Represent $u_i$ by its binary vector $s_i$ in the prime coordinates of $D$. On the binary group put
$$
 W(x)=\sum_{p\mid D}\frac{\log p}{l}(-1)^{x_p}.
$$
With $U,V,S,T$ as in §14, $W(s_i+s_j)=\log D/l-2\log(UV)/l$. Let $z_i$ be the vector on prime powers $p^a\mid\Delta$, $a\ge1$, with entries
$\sqrt{\log p/l}\,(1_{p^a\mid h_i}-t)$. Then
$$
 \log\gcd(h_i,h_j)/l=t^2+\langle z_i,z_j\rangle+o(1).
$$
For distinct rows this gcd divides $U^2-V^2$: indeed $U h_i-V h_j=S(U^2-V^2)$ and $\gcd(S,h_i)=1$ since $h_i=u_i-v_i$ with coprime terms. Also $U\ne V$ by injectivity. Since $h=u-D/u$, we have $|u_i-u_j|\le |h_i-h_j|$ and $u_i\ge\sqrt D$. Thus
$$
 \frac{|U^2-V^2|}{UV}
 =|u_i-u_j|(1/u_i+1/u_j)
 \le 2\max(h_i,h_j)/\sqrt D.
$$
This ratio is also $O(1)$ by the dyadic interval comparison in §14. Consequently, with $M=t^2+\max(0,R/2-t)$,
$$
 W(s_i+s_j)\le R-2M-2\langle z_i,z_j\rangle+o(1)\quad(i\ne j).    \tag{34}
$$
The error is uniform and $\|z_i\|\le1$. In particular (34) is stronger for the argument below than just an estimate on the average distance of one family.

### The spectral test

Fix $0<b<1/2$ with $2\sqrt{b(1-b)}R>R-2M$, and choose a constant $\lambda$ strictly between these numbers. On the ordinary Hamming ball of radius $\lfloor b n\rfloor$ about zero take the adjacency operator $A$ which flips coordinate $p$ with weight $\log p/l$, dropping neighbors outside. Its top eigenvalue $\nu$ satisfies
$$
 \nu\ge (2\sqrt{b(1-b)}-o(1))R.
$$
Indeed, test a function of unit norm giving equal squared mass on the last $\lfloor\sqrt n\rfloor$ layers of the ball, constant and nonnegative on each layer. Between unit normalized consecutive layers $j,j+1$ the unweighted adjacency pairing is $\sqrt{(j+1)(n-j)}$ by counting the edges, and each coordinate contributes equally. Weighting multiplies this by $(\log D/l)/n$. Sum in both orders. This proves the estimate even when the weights themselves are very uneven.

By maximizing the Rayleigh quotient and taking absolute values, take a nonnegative top eigenvector $f$ of counting norm one. Extend by zero to the full group. Then $\widehat W*f\ge\nu f$ pointwise, with normalized Fourier coefficients and ordinary convolution. Write $G(x)=\sum_y f(y)(-1)^{x\cdot y}$. The function
$$
                   (W-\lambda)G^2
$$
has nonnegative Fourier coefficients, since they are $(\widehat W*f-\lambda f)*f$, and its constant coefficient is at least $\nu-\lambda$. Also the matrix $K_{ij}=G(s_i+s_j)^2$ is entrywise nonnegative and positive semidefinite, as its kernel has Fourier coefficients $f*f\ge0$. If there are $s$ rows in the interval, summing over **all ordered pairs** therefore gives
$$
 (\nu-\lambda)s^2
 \le \sum_{ij}(W(s_i+s_j)-\lambda)K_{ij}
 \le O(s)G(0)^2 .
$$
For the last inequality use (34) off the diagonal, absorb the error into the strict gap in $\lambda$, and add the diagonal with bounded cost. The remaining term $-2\sum_{ij}\langle z_i,z_j\rangle K_{ij}$ is nonpositive by positive semidefiniteness, coordinate by coordinate. No pointwise sign of $\langle z_i,z_j\rangle$ was assumed. Cauchy bounds $G(0)^2$ by the volume of the ball, at most $2^{n h_2(b)}$ by the binomial theorem.

Let $v=\max(0,1-2M/R)$. Here $R>0$ and $M>0$. Letting $b$ decrease to $(1-\sqrt{1-v^2})/2$ proves
$$
 \limsup K^{-1}\log_2|\mathcal X|\le R\,\Psi(v)                    \tag{35}
$$
on the selected subsequence. All prior restrictions can be made from a subsequence realizing the initial limsup.

### Optimization and certificate

For $0<v<1$ put $u=\sqrt{1-v^2}$. Direct differentiation gives
$$
 \Psi'(v)=\frac{v\operatorname{atanh}(u)}{u\log 2},\qquad
 \Psi''(v)=\frac{\operatorname{atanh}(u)-u}{u^3\log 2}>0 .
$$
For $R\le2t$ the right side of (35) is nondecreasing in $R$. For $R\ge2t$ it is $R\Psi(2t(1-t)/R)$, nonincreasing by convexity and $\Psi(0)=0$. This also handles $t=0$ directly. The maximum is therefore at $R=2t$, proving the expression in (33).

Write $F(t)=2t\Psi(1-t)$. For $t\ge1/2$ it is nonincreasing since $\Psi(v)\le v\Psi'(v)$. On $0<t<1/2$ one has $\Psi''(v)\le\Psi'(v)/v$ because $(1-u^2)\operatorname{atanh}(u)\le u$ by integration. Hence
$F''(t)\le-2\Psi'(1-t)\le-1$. At $t_0=39683/100000$, rational interval arithmetic gives
$$
 F(t_0)<0.37521711,\qquad |F'(t_0)|<0.00002 .
$$
Thus the maximum is at most $F(t_0)+F'(t_0)^2/2<0.375218$. The accompanying code uses integer square roots and the positive series for $\operatorname{atanh}$ with a geometric remainder. Neither a numerical search for the maximum nor an asymptotic coding theorem is needed.

In particular, uniformly for $a,b\in A$ with $a\ne b$, each fixed complete four-edge parity vector with the other row fixed has at most $2^{(C_{\rm bin}+o(1))L/\ell}$ possible rows. This uniform version follows also when $\Delta$ is small by (27). The use of all prime coordinates in this implication is essential.

## 16. Localization to any block of small factors of the gap

The previous bound has a local version. Unlike the argument in §13, it does not depend on the availability of any testing primes. For $d=\omega(\Delta)$ choose **any** $m\ge c_0d$ distinct prime divisors of $\Delta$ at most $C d\log d$, and let $K$ be their product. Uniformly as $d\to\infty$,
$$
 |\mathcal X|\le 2^{\,d-m+(C_{\rm bin}+o(1))m}.                    \tag{36}
$$
In fact, fixing all choices of $g_i$ on the other $d-m$ primes leaves at most $2^{(C_{\rm bin}+o(1))m}$ possibilities. This supersedes (26) with no height or availability proviso. The large common-divisor argument below is due to the collaboration thread.

On a fixed fibre write $g_i=g_* b_i$, $b_i\mid K$, $H=\Delta/(g_*K)$ and $h_i=H K/b_i$. Thus $H$ is an integer, possibly sharing primes with $K$. Write $k=\log K\sim m\log m$ by the bounds on the selected primes. The number of dyadic bins of the $h_i$ on the fibre is $O(1+k)$ even if $H$ is arbitrarily large. For two or more rows the square gap argument gives $\log D\le 4\log(H K)$.

**Large common part.** Suppose $w=\log H>100d\log(2K)$. At each full prime power $p^a\Vert H$, the residues $u_i$ are unit square roots of $D$ since $h_i=u_i-v_i$ is divisible by $H$. There are at most two such roots at an odd prime power and at most four at 2. Indeed the ratio is a unit with square 1, and its two neighbors differ by 2. At an odd prime power one neighbor must vanish, and at 2 one is divisible by at least $2^{a-1}$ when $a\ge2$.

In any dyadic bin freeze the root at 2 if present and at a full prime power of $H$ of maximal log weight. This costs a factor at most 8. For two independent rows of one resulting group of size $s$, let $E_{ij}$ be the product of those full powers of $H$ on which the roots agree. Its mean logarithm is at least $(1/2+1/(2d))w$ by Cauchy on the two possible roots at each unfrozen coordinate. For distinct rows $E_{ij}\mid U-V$ since $u_i-u_j=S(U-V)$ and $\gcd(S,H)=1$. Moreover $h_i-h_j=(S+T)(U-V)$, $S+T\ge2\sqrt{D/(UV)}$, and $U/V$ lies between $1/2$ and 2. Therefore
$$
 \log E_{ij}\le \tfrac12\log(UV)+\min(0,w+k-\tfrac12\log D).
$$
On the diagonal use $E_{ii}=H$. Since $\mathbb E\log(UV)\le\frac12\log D$ and $\log D\le4(w+k)$, the overall upper bound is
$$
 \tfrac14\log D+\min(0,w+k-\tfrac12\log D)+2(w+k)/s
 \le (w+k)/2+2(w+k)/s.
$$
Thus $s=O(d)$. All these bins together have only polynomially many rows.

**Remaining heights.** Suppose $w\le100d\log(2K)$. Write $R=(\log D)/k=O(d)$, $a=w/k$ and in a dyadic bin put $\log(K/b_i)/k=t+o(1)$ with $0\le t\le1$. Work along subsequences with limits when the parameters are bounded. As before put $n=\omega(D)$.

If $R$ stays bounded, then $a$ stays bounded as well since $H\le h_i\le D$. In §15 use $k$ as the normalizing log height and center the prime indicators of $K/b_i$ by $t$. The common divisor identity is **exactly**
$\gcd(h_i,h_j)=H\gcd(K/b_i,K/b_j)$, also if $H$ and $K$ share primes. Thus (34) now holds with
$$
 M=a+t^2+\max(0,R/2-a-t).
$$
As $n\le (R+o(1))m$, the argument of §15 gives the exponent per $m$ at most
$$
 2(a+t)\,\Psi\left(\frac{t(1-t)}{a+t}\right)
 \le 2t\,\Psi(1-t)\le C_{\rm bin}.
$$
The first expression is interpreted as zero at $a+t=0$. The optimization in $R$ is at $2(a+t)$ as before, and the inequality follows by convexity with $\Psi(0)=0$.

If $R\to\infty$ use the sharper (32) in one dyadic bin. The factors $P,Q$ are formed only from the prime choices in $K$, since the part $g_*$ cancels. In the normalization by $k$, $W(s_i+s_j)=R-2\log(UV)/k\le\log(PQ)/k\le1$ for different rows. Here $W$ has the definition of §15 with $l$ replaced by $k$. We have $n=O(Rm)$ by the factorial bound, splitting off the trivial case $n<m$. We can assume $n\to\infty$. Take the ordinary ball of radius
$j=\max(1,\lceil n/R^{3/2}\rceil)$. The two outer layers alone give adjacency eigenvalue at least
$$
 R\sqrt{j(n-j+1)}/n\gg R^{1/4}.
$$
Use $\lambda=2$ in the same Fourier argument. The diagonal now costs $O(R)$ per row, whose logarithm is $o(m)$. The log volume of the ball is $o(m)$: for $j=1$ it is $O(\log(2n))$, and otherwise it is $O(n R^{-3/2}\log R)=o(m)$. This proves (36) in all cases.

The estimate is for a **complete parity label** and conditions on the omitted *gcd factors*. It is not a bound for an arbitrary partial parity label.

## 17. A bound in terms of just the number of primes in the gap

Here is a complementary uniform estimate, suggested by the collaboration thread. With $d=\omega(\Delta)$,
$$
                       |\mathcal X|\le 2^{(.553+o(1))d}.           \tag{37}
$$
This has no upper bound on the sizes or exponents of these $d$ primes. It can be combined with (33) and (36) by taking the smallest applicable upper bound.

Put $H=\Delta/\operatorname{rad}(\Delta)$, $w=\log H$ and $h_i=H k_i$ where $k_i$ is squarefree and divides $\operatorname{rad}(\Delta)$. There is at most one $k_i=1$. Partition the other rows by the largest prime $p$ of $k_i$, then by intervals of ratio $1+1/d$ for $T_i=\log k_i\in[\log p,d\log p]$. This uses only polynomially many groups even for arbitrarily large prime gaps. In a group write $T\le T_i\le(1+1/d)T$. Freeze the exponent of 2 in $h_i$ and its actual root $u_i$ modulo that power of 2, at cost at most eight. We can assume there are at least two rows, so $\log D\le 4(w+2T)$ as in §16.

### The two root coordinates

For each common prime-power level dividing $h_i,h_j$ count $\log p$ when the roots $u_i,u_j$ agree at that level. Denote the sum of these weights by $\log E_{ij}$. Agreement is nested at each prime, so $E_{ij}\mid U-V$ off the diagonal, by the same coprimality as in §16. The levels through $H$ contribute $w/2+B_{ij}$ for a positive semidefinite matrix $B$. Indeed at each odd level there are at most two roots and the equality indicator is $(1+\sigma_i\sigma_j)/2$ for binary signs. At 2 all baseline roots agree. The additional top level at each prime of $\Delta$ is present on row $i$ just when $p\mid k_i$. Give it two orthogonal unit vectors for the two possible roots (a single fixed one suffices at 2). In these $2d$ coordinates let $y_i$ be zero at absent primes and the corresponding root vector times $\sqrt{\log p/T}$ at present primes. Thus
$$
 \log E_{ij}=w/2+B_{ij}+T\langle y_i,y_j\rangle,\qquad
 \|y_i\|^2=T_i/T=1+O(1/d).
$$
For distinct rows, $\log(U/V)=O(T/d)$ by the ratio comparison for $u_i,u_j$. The two estimates of §16 give
$$
 \log E_{ij}
 \le \tfrac12\log(UV)+\min(0,w+T-\tfrac12\log D)+O(T/d)
 \le (w+T)/2-W_{ij}/4+O(T/d),
$$
where $W_{ij}=\log D-2\log(UV)$ is the positive semidefinite matrix of weighted binary agreements minus disagreements in §15, now without normalization. Indeed $\tfrac14\log D+\min(0,w+T-\tfrac12\log D)\le(w+T)/2$.

If $w>100d T$, freeze also the root of a largest full power in $H$. This forces a mean baseline contribution of at least $w/2+w/(2d)$ within each resulting group. The mean upper bound just obtained, allowing the diagonal cost $O((w+T)/s)$ in a group of $s$ rows and using $\sum W_{ij}\ge0$, forces $s=O(d)$. Henceforth $w\le100dT$ and we have
$$
 \langle y_i,y_j\rangle\le\tfrac12-C_{ij}+O(1/d)\quad(i\ne j),
 \qquad C=(B+W/4)/T\succeq0,\quad C_{ii}=O(d).                   \tag{38}
$$

### Removing rare coordinates and centering

Fix $\alpha=.3183$. If an available prime belongs to fewer than $\alpha$ of the current rows as a fraction, retain only the rows omitting it and discard that coordinate. Repeat until each of the $r$ remaining primes occurs with frequency at least $\alpha$. Every omission retains a fraction at least $1-\alpha$. No $T_i$ changes. If $r=o(d)$ the remaining rows number at most $2^r$ by injectivity of $k_i$. Otherwise take $r\gg d$. Put $Q=\sum_{\rm remaining}\log p$. Then $T/Q\ge\alpha-O(1/d)$ by averaging, and $T/Q\le1$.

Project off the unit vector with both coordinates $\sqrt{\log p/(2Q)}$ at each available prime. Each squared projection length is $b+O(1/d)$ with $b=T/(2Q)$. The resulting vectors have squared norms $1-b+O(1/d)\ge1/2-O(1/d)$. Normalize them to unit vectors $v_i$ in dimension $n=2r$. From (38),
$$
 \langle v_i,v_j\rangle\le v-C'_{ij}+O(1/d),\qquad
 v=\frac{1-\alpha}{2-\alpha},\quad C'\succeq0,\quad C'_{ii}=O(d). \tag{39}
$$
Here divide $C_{ij}$ by the **actual** product of the two new norms, a positive diagonal congruence. Approximate only the bounded scalar term by $(1/2-b)/(1-b)$.

### The spherical estimate with a positive semidefinite correction

Use the orthonormal Gegenbauer polynomials $p_j$ for the inner product of independent uniform points on the unit sphere in $\mathbb R^n$. We use positivity of their zonal kernels, nonnegative linearization, and the recurrence and normalization in [Barg–Nogin, §§2 and 3.3](https://arxiv.org/pdf/cs/0512025#page=8). In particular $p_0=1$, $x p_j=a_jp_{j+1}+a_{j-1}p_{j-1}$, with
$$
 a_j^2=\frac{(n+j-2)(j+1)}{(n+2j)(n+2j-2)},\qquad
 p_j(1)^2=\frac{n+2j-2}{n-2}\binom{n+j-3}{j}.
$$
We do not apply a code theorem assuming a pairwise inner product bound of $v$. The correction in (39) requires a kernel argument.

Take $\rho>1/(2\sqrt{1-v^2})-1/2$ and restrict multiplication by $x$ to degrees $0,\ldots,\lfloor\rho n\rfloor$. Its top eigenvalue $\nu$ is at least $2\sqrt{\rho(1+\rho)}/(1+2\rho)-o(1)>v$ by testing equal mass on the last $\lfloor\sqrt n\rfloor$ coordinates. Choose a fixed $\lambda$ strictly between $v$ and this limiting lower bound. Let $G$ have coefficient vector a nonnegative unit top eigenvector. The coefficients of $(x-\lambda)G$ are nonnegative, also at the extra degree, so the same holds for $(x-\lambda)G^2$, whose constant coefficient is $\nu-\lambda$. The kernel $G(\langle v_i,v_j\rangle)^2$ is both positive semidefinite and entrywise nonnegative. As in §15 sum this inequality over ordered pairs using (39), paying $O(d)$ per diagonal, to obtain
$$
 (\nu-\lambda)s^2\ll d\,s\,G(1)^2,\qquad
 G(1)^2\le\sum_{j\le\rho n}p_j(1)^2.
$$
The log base 2 of the last sum is at most $n((1+\rho)\log_2(1+\rho)-\rho\log_2\rho+o(1))$. One can use the fixed value $\rho=.046953$. Direct evaluation gives
$$
 4\rho(1+\rho)>v^2(1+2\rho)^2,\qquad
 2((1+\rho)\log_2(1+\rho)-\rho\log_2\rho)<.553,\qquad
 -\log_2(1-\alpha)<.553 .
$$
The first inequality is rational. The last two can be checked by the same positive logarithm series as in §15. This pays less than $.553$ bits per remaining or discarded coordinate and proves (37).

## 18. What still works on a partial prime list

The complete vector at two anchors is the parity vector of $(x+a)(x+b)$ on **all** primes. Here is a different bound for a prescribed projection. In a true set let anchor rows $x$ range over an interval of diameter at most $X$, $X\to\infty$. Let $\mathcal P$ be any tested list, and prescribe the vector on that list. Put $D_0$ equal to the product of the primes with **prescribed odd parity**, assumed finite. Suppose $\log D_0/\log X\to R$ with $1<R\le2$. For the number $s$ of matching rows,
$$
 \log_2\max(1,s)\le \left(R\Psi(2/R-1)+o(1)\right)
                      \frac{\log X}{\log\log X}.                  \tag{40}
$$
For fixed $R>2$ the number is bounded. Both bounds also hold for any two integer shifts and any rows for which every $p\mid D_0$ divides exactly one of the two shifted integers, without reference to untested primes.

Indeed, record just the allocations of $D_0$ to the two factors. At a shared allocation the prime divides $x_i-x_j$, so for distinct rows
$$
 \frac1{\log X}\sum_{p\mid D_0}(\log p)(-1)^{s_{i,p}+s_{j,p}}
 \le 2-\frac{\log D_0}{\log X}.
$$
The allocations are injective for $D_0>X$. Apply the proof of §15 with the zero correction matrix and threshold $2-R$, obtaining (40). For $R>2$ sum the inequality over all pairs and use that the left kernel is positive semidefinite. For $R=2$ the rate in (40) is zero, with no assertion of bounded cardinality at equality. For $R\le1$ the elementary estimate $2^{\omega(D_0)}(1+X/D_0)$ still holds by CRT.

For a prescribed projected four-edge parity vector and a fixed second row, first XOR the given vector with the projected vector of that row. The relevant $D_0$ comes from the resulting **two-edge** prescription. In particular (40) need not apply to a four-edge zero prescription on a short list. For full labels the stronger uniform estimates of §§15–17 hold without a lower bound on $D_0$.

### Check status and a failed optimization

[SidonMultiplicativeCubes.lean](SidonMultiplicativeCubes.lean) checks finite translate growth and [SidonAnchorFibres.lean](SidonAnchorFibres.lean) checks arithmetic identities, a dyadic comparison, the Gram sign and a parabola inequality. [The finite regression](code/check_sidon_cubes.py) includes the certificates in §§15 and 17. These do not verify the full theorems.

A suggested further recursion from the tenth moment to a $4/11$ saving exponent has not been justified. In the proposed notation $2sA\ge\min(j,sb-2j+\delta)$, inserting $(j,b,s,\delta)=(16,20,2,0)$ supplies only $A\ge2$ whereas the next step used 4. At $(8,6,2,4)$ the formula itself supplies zero, not 2. Thus no $4/11$ claim is made. The direct bound (22) is independent of this route.

## 19. Two spherical factors

The collaboration thread observed that retaining the distinction between root sign and root presence improves (37) to
$$
                          |\mathcal X|\le 2^{(.540+o(1))d}.         \tag{41}
$$
Restart the pruning in §17 at $\alpha=.312$. On a subsequence put $t=T/Q$ tending to $t_0\in[.312,1]$. At each of the $r$ remaining primes let $b_{ip}=1_{p\mid k_i}$ and $\sigma_{ip}=\pm1$ encode the actual top root when present. Define two vectors in $\mathbb R^r$ by
$$
 A_{ip}=\sigma_{ip}b_{ip}\sqrt{\log p/T},\qquad
 B_{ip}=(b_{ip}-t)\sqrt{\log p/T}.
$$
Their squared norms are respectively $1+O(1/d)$ and $1-t+O(1/d)$. The sign identity at every common top level gives
$$
 \langle A_i,A_j\rangle+\langle B_i,B_j\rangle
 =2\langle y_i,y_j\rangle-t+O(1/d)
 \le 1-t-2C_{ij}+O(1/d)
$$
off the diagonal. Thus, writing $x_{ij},y'_{ij}$ for the two unit inner products after normalization, and $\beta=1-t_0$, we have
$x_{ij}+\beta y'_{ij}\le\beta-2C_{ij}+o(1)$. If $\beta=0$ discard the second term by Cauchy. The normalization changes only the bounded left side, uniformly.

Use the product of two spherical polynomials of §17 in ambient dimension $r$ with degree parameters
$\rho_1=.06858,\ \rho_2=.02555$. Multiplication by $x+\beta y$ has compressed eigenvalue $\nu_1+\beta\nu_2$ on the tensor product of the two eigenvectors. The extension to the extra degrees still has nonnegative coefficients. For $V(\rho)=2\sqrt{\rho(1+\rho)}/(1+2\rho)$,
$$
 V(\rho_1)+.688V(\rho_2)>.688
$$
by the rational lower bounds $.47611,.30800$ respectively. This implies $V(\rho_1)+\beta V(\rho_2)>\beta$ throughout the required interval. Use the same proof with a fixed intermediate $\lambda$ and the kernel $G_1(x)^2G_2(y)^2$. Products of the two positive semidefinite kernels are positive semidefinite by the tensor product of their Gram vectors. Nonnegative linearization holds in each variable and the diagonal bound is now the product of the two previous diagonal bounds. Thus the rate per remaining prime is at most
$$
 \sum_{j=1}^2\big((1+\rho_j)\log_2(1+\rho_j)-\rho_j\log_2\rho_j\big)
 <.540,
$$
while the omission rate is $-\log_2(.688)<.540$. This proves (41).
