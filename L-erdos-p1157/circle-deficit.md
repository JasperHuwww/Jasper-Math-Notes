# The approach to half in the cyclic-reading construction

[PROOF, provisional hand proof] We obtain simultaneous savings beyond every fixed logarithmic power at a smaller deficit from half than the product construction. The transition scale is sharp for interval marks with the bounded real lifting property in §5. We give both directions, including a construction with cyclic groups of order a power of three.

## 1. Statement

Suppose $0<\epsilon=\epsilon(n)\le1/4$ and
$$
                 \epsilon\sqrt{\log n/\log\log n}\ \to\infty .
                                                                   \tag{1}
$$
In a full Latin table of every sufficiently large order $n$ one can take two disjoint marks of size at least $(1/2-\epsilon)n^2$ **each**. The total number of four-sets on at most seven points within the two marks is at most
$$
                  n^3(\log n)^{-\omega(1)},                     \tag{2}
$$
and none of them is a Pasch. Here the saving in (2) exceeds every fixed power of $\log n$. In particular the uncoloured proportion can be as small as an arbitrarily slowly diverging multiple of $\sqrt{\log\log n/\log n}$.

For the converse take the direct tables (4) of [circle stars](circle-stars.md), with arbitrary linear forms, a single interval test of length $L$ in the reading, and $Q$ its ordered count at the chosen pivot. Allow either the prefix sections there or the digit sections below. The target $c$ may be arbitrary and even depend on the index $i$. With $q=2r+1$ and $\epsilon=1/2-L/q\ge0$, at $\epsilon=O(1/\sqrt q)$ we have
$$
                           Q/n^3\ge q^{-O(1)}                     \tag{3}
$$
for large $q$. Since $n\ge q^{6r+2}$, $\epsilon=O(\sqrt{\log\log n/\log n})$ suffices for a lower bound by a fixed inverse power of $\log n$. Bounded $q$ is harmless by §6. The same restriction applies to two interval marks of total density at least $1-2\epsilon$ with lengths at most $q/2$, using the larger one. No threshold for arbitrary Latin tables or arbitrary mark tests is asserted.

## 2. Lists of forms from quadratics

Take $q=3^N$, $H=\lfloor N/2\rfloor$ and $1\le k\le H/2$ integral. The base is $V=\mathbb F_3^d$ with $d=kH$. For each $0\le h<N$ take a block of $3^h$ ternary linear forms on $V$. Below $H$ we can use zero forms. For $h\ge H$, write $K_h=\mathbb F_{3^h}$ and inject $V$ linearly into $K_h^k$, with image of $u$ denoted by $(a_0,\ldots,a_{k-1})$. At $x\in K_h$ use the form
$$
             \ell_{h,x}(u)=\operatorname{Tr}_{K_h/\mathbb F_3}
                                   \sum_{j=0}^{k-1}a_j x^{3^j+1}.
$$
For each $u\ne0$ we have
$$
       \left|\sum_{x\in K_h}(3\,1_{\ell_{h,x}(u)=0}-1)\right|
                           \le 2\cdot 3^{k-1} 3^{h/2}.            \tag{4}
$$
Here is the calculation. The radical of the polar form of this quadratic in $x$ is given by
$$
              \sum_j(a_j x^{3^j}+(a_jx)^{3^{h-j}})=0 .
$$
This follows by invariance of the trace under Frobenius and its nondegenerate pairing. For the latter, the trace polynomial $\sum_{i<h}X^{3^i}$ is nonzero of degree less than $3^h$, and multiplication by any nonzero element is bijective. Raise the equation to the power $3^{k-1}$, reducing Frobenius indices modulo $h$. The first exponents have indices $k-1+j$ and the second $k-1-j$. The extreme indices at a largest nonzero $j>0$ do not cancel. When only $a_0$ is nonzero the coefficient includes the nonzero factor two. Hence the radical has size at most $3^{2k-2}$ by the polynomial root bound. For either nontrivial ternary character the squared modulus of its sum on the quadratic is bounded by $3^h$ times the radical size, by expanding as a sum over differences and applying orthogonality in the start. Adding the two character sums gives (4).

## 3. Digit sections

Use exactly $r=\sum_{h<N}3^h=(q-1)/2$ forms. Use the same formal $W$, transformations, potentials and full Latin completion as in [circle stars §§2–3](circle-stars.md). For $t\in\mathbb Z/q$ let $a\in[0,q-1]$ be the integer representing $(t-c_i(t))/2$ modulo $q$, and write $a=\sum_h a_h3^h$ in ternary digits. Put
$$
 R_i(t)(v)=c_i(t)+\sum_{h<N}a_h
       \sum_{x\text{ in block }h}(3\,1_{\ell_{h,x}(v)=\ell_{h,x}(i)}-1).
                                                                   \tag{5}
$$
Move the constants into the constant term of $W$ as usual. The value at $v=i$ is exactly $t$. At $v\ne i$ the distance from $c_i(t)$ in circle units is at most
$$
            \eta=\frac{3^{k+1}}{\sqrt q}.                         \tag{6}
$$
Indeed the unnormalized contribution below $H$ is less than $2\cdot 3^H$. By (4) the remaining contribution is at most $4\cdot 3^{k-1}\sqrt q/(\sqrt3-1)$. Their sum is bounded by $3^{k+1}\sqrt q$ for $k\ge1$. There is no need to use the incomplete sums of a single ordered list.

Use constant $c_i(t)=\lfloor q/4\rceil$ and intervals centered as closely as possible at zero and half a period. If $\epsilon\sqrt q\to\infty$, choose
$$
       k=\min\left(\lfloor H/2\rfloor,\
                      \lfloor\log_3(\epsilon\sqrt q/48)\rfloor\right)
$$
for sufficiently large $q$. Then $k\to\infty$ and $\eta\le\epsilon/16$. For $L=\lfloor(1/2-\epsilon/2)q\rfloor$ both crosses over different base cells cannot lie in the same interval, by (6)–(7) of circle stars. In particular (9)–(10) of that note apply unchanged. The reciprocal saving is $M=3^{kH}$ at the direct orders.

## 4. Fitting the target order

For target $n$ use the largest power of three $q$ below $10^{-2}\log n/\log\log n$. This is $\Theta(\log n/\log\log n)$, so (1) gives the required divergence. Since $d=O((\log q)^2)$, the initial order $n_0=3^d q^{6r+2}$ is at most $n^{1/4}$ for large $n$. Use the odd cyclic padding and transversal prolongation in [circle stars §6](circle-stars.md), leaving the new entries unmarked. The density loss from rounding and prolongation is $O(1/q+n^{-3/4})=o(\epsilon)$. The number of witnesses is $O(n^3/M)$, which proves (2) since $H=\Theta(\log\log n)$ and $k\to\infty$. The odd-order argument in circle stars excludes all Pasches within either mark.

One may alternatively use the random prefix argument of circle stars. With $q$ as here, $\eta=\epsilon/16$ and $d=\lfloor c\epsilon^2 q\rfloor$ for small absolute $c>0$, the union bound there suffices when $\epsilon^2 q/\log q$ is large. It gives the better exponent of the saving at fixed deficit. The quadratic argument reaches the transition (1).

## 5. A bounded real lifting property

For the order $Q$ comparison we only need the crossed sum formula from circle stars, with independent uniform matched readings and independent uniform first cross conditional on the base matched pair. This follows by sampling the actual pivot and the two rows as in [circle rank §5](circle-rank.md). Suppose that for each $i$ we can partition the readings into at most $b$ classes, and choose real representatives $r_{i,t}(k)$ of $R_i(t)(k)/q$ modulo one with the following properties.

* For any $t,u$ in the same class at $i$, the vector $(r_{i,t}(k)-r_{i,u}(k))_k$ belongs to a common real space of dimension at most $D$ and has supremum norm at most $1/2$.
* The diagonal values of the sections are the readings themselves, as in (1) of circle rank.

This holds with $D=q$ and $b=256$ for both constructions. All representatives before reduction are sums of a constant and single-form functions. Over the reals this space has dimension at most $1+2r=q$. Represent $c_i(t)$ in $[0,q)$ and split into 16 equal bins there. In the prefix case also split the signed integer $a\in[-r,r]$ into 16 equal bins in $[-q/2,q/2)$. The signed prefix changes by at most $2|a-a'|$ in raw units, even across a sign change. In the digit case require equality of the two highest digits (nine classes). The raw difference from the other digits has magnitude at most $4\sum_{h<N-2}3^h\le 2q/9$. Both give the required supremum estimate.

## 6. Extracting a nearly diagonal matrix

Let $\mu=Q/n^3$. For large $q$ take a cyclic interval $I$ of length $q/3\le L\le q/2$. Let $\gamma>0$ be a tolerance. For $i,k$ and matched readings $t,w$ put
$$
      D_{ik}(t,w)=\frac{1}{q}
         |\{v\in I:R_i(t)(k)+R_k(w)(i)-v\in I\}|.
$$
Then $\mathbb E_{i,k,t,w}1_I(t)1_I(w)D_{ik}(t,w)=\mu$, using full denominators. For $D_{ik}(t,w)\le\gamma$ the sum of the two sections, divided by $q$, must lie on an arc of length at most $2\epsilon+2\gamma$. Indeed the number of ordered representations by the interval is the triangular sequence $1,\ldots,L,\ldots,1$ on $2L-1$ consecutive residues, and zero elsewhere. The arc of zero counts has endpoint distance $(q-2L)/q$ when measured along that arc. Allowing counts up to $\lfloor\gamma q\rfloor$ adds at most $2\gamma$ to its length. Here we may take $\gamma<1/4$.

For each $i$ take a largest class in $I$ under §5. Choose $t_i,u_i$ independently in the first and last quarters of its elements in interval order, rounding the sizes down. For $q$ sufficiently large in terms of $b$, each set has size at least $a q$ and the readings are separated in cyclic distance by at least $a q$, where $a=1/(20b)$. For uniform $w\in I$ the expected fraction of ordered pairs on which
$$
                     D_{ik}(t_i,w)>\gamma
                \quad\text{or}\quad D_{ik}(u_i,w)>\gamma
$$
is at most $6\mu/(a\gamma)$, by the density ratios above. Fix choices with at most this exceptional fraction, using the same $w$ in both tests. Form the real matrix $B_{ik}=r_{i,t_i}(k)-r_{i,u_i}(k)$, flipping whole rows if needed to make the diagonal positive. It has rank at most $D$, entries bounded by $1/2$ and diagonal at least $a$. Off the exceptional fraction both sums belong to the same short arc. The term $R_k(w)(i)$ cancels on subtraction. Since $|B_{ik}|\le1/2$, the cyclic distance bound is also an ordinary real bound
$$
                         |B_{ik}|\le \tau=2\epsilon+2\gamma .       \tag{7}
$$
This avoids imposing equality of the two matched readings and keeps a tolerance independent of the number of residues.

## 7. A tensor power comparison

Assume $\tau\le a/4$. For each integer $h\ge1$ the entrywise power $B^{\circ h}$ has rank at most $R_h=\binom{D+h-1}h$ by expansion of the rank representation. Its trace is at least $M a^h$. Its squared Frobenius norm is at most $M^2(\tau^{2h}+6\mu/(a\gamma))$. Bounding the trace by the Frobenius norm times the square root of the rank gives
$$
                  a^{2h}\le R_h(\tau^{2h}+6\mu/(a\gamma)).
$$
With $h=\lceil 16D\tau^2/a^2\rceil$ (and $D\ge1$), the elementary bound $R_h\le(e(D+h)/h)^h$ gives $R_h\tau^{2h}\le a^{2h}/2$. Consequently
$$
     \mu\ge \frac{a\gamma\,a^{2h}}{12R_h}
           \ge\gamma\exp\left(-C_b(1+D\tau^2)\log(2/\tau)\right).
                                                                   \tag{8}
$$
For the last inequality use $D/h\le a^2/(16\tau^2)$. The parameters may tend to zero independently of $M$.

Take $D=q,\gamma=1/\sqrt q$ at large $q$. If $\epsilon\to0$, then
$$
  \log(1/\mu)\ \le\ C\left(\log q+
                  q\epsilon^2 \log\frac{2}{\epsilon+q^{-1/2}}\right).
                                                                   \tag{9}
$$
This proves (3). For any bounded range of $q$, (3) in the sense of a positive constant for nonempty intervals also follows by the following direct argument for these two constructions. There are at most $3^r$ vectors of linear form readings on the base. Two independent base rows have the same vector with probability at least $3^{-r}$. On such a pair both sections evaluate at the other point to their own reading. Thus the probability of four successes is at least $3^{-r}(L/q)^4$ by (9) of circle stars or by Cauchy. These lower bounds include repetitions, which cost at most $1/n$ in probability. They apply at every pivot. The inverse power lower bound also survives the odd cyclic product and the specific near-complete prolongation of §4, since the total loss there is $O(n^{-3/4})$ in cubic units.

## 8. Finite checks

[DATA] [Checker](code/check_codex_circle_deficit.py) tested (4) on 11380 nonzero coefficient tuples in ternary field degrees two through seven, using direct evaluation of the trace with a searched primitive polynomial. It also checked 59040 choices of the real representative in the diameter calculation of §5 and 3639 triangular interval tests including the zero-count endpoints. This does not constitute a formal verification.
