# Partial prime parity projections of actual squarefree sums

Local research note for Erdős #1109. The elementary counting and rank arguments in §§1–5 are self-contained. Section 6 also records how to use the weighted binary argument from [the companion note](sidon-multiplicative-cubes.md). All logarithms are natural unless a base is indicated.

## 1. Model and the corrected comparison

Let $A$ be a finite set of positive integers for which every $x+z$, including $2x$, is squarefree. Each $x$ is odd, and all are congruent modulo 4. Thus every sum has 2-adic valuation 1 and every nonzero difference has 2-adic valuation at least 2.

Let $E$ be the set of odd primes dividing at least one of the sums, let $P\subset E$ be the tested primes and $Q=E\setminus P$. Put
$$
 H=\sum_{p\in Q}\log p,\qquad
 v(x,z)=(1_{p\mid x+z})_{p\in P}.
$$
We can safely enlarge $H$ to the log weight of any known superset of the omissions. An edge bit is the actual valuation parity. The bit at 2 is constant and will be included for free in §4. Write $X,Z\subset A$ for row and column populations, each internally distinct. They may overlap. We say they are ordered if $\max X\le\min Z$ or $\max Z\le\min X$.

Suppose $|X|=|Z|=m\ge2$ and the populations are ordered. For each odd prime write $S_p$ for the number of ordered cross pairs with $p\mid x+z$, and $D_{X,p},D_{Z,p}$ for the two numbers of unordered internal pairs with equal residues modulo $p$. Set
$$
 B_p=(1-1/m)S_p-D_{X,p}-D_{Z,p}.
$$
Then
$$
                 \sum_{p\ {\rm odd}} B_p\log p>m(m-1)\log 2.       \tag{1}
$$
Indeed, for any bijection pairing $x_i$ with $z_i$ and for any two indices $i\ne j$,
$$
 (x_i+z_j)(x_j+z_i)> |x_i-x_j|\,|z_i-z_j|.
$$
When $X$ is the lower side, $|x_i-x_j|<\min(z_i,z_j)$ and $|z_i-z_j|<\max(z_i,z_j)$, proving this inequality. Reverse the roles if necessary. Sum the log inequalities over $i<j$. All cross entries other than the chosen matching occur exactly once. Discarding the factors at 2 increases the log surplus by at least $2\log 2$ per index pair. At odd primes the sums already have valuation at most 1, and replacing difference valuations by their indicators can only increase the surplus. Average over bijections to get (1).

**Correction to the provisional calculation.** Ordering matters in this termwise argument. With $(x_i,x_j,z_i,z_j)=(101,1,1,101)$ the claimed numerical comparison without ordering would read $404>10000$. This example only concerns the real inequality. For two arbitrary populations each of size at least $2m-1$, compare their medians on subsets of size $2m-1$. Take the lower $m$ elements from the side with smaller median and the upper $m$ from the other. The resulting populations are ordered. This extraction is used below.

## 2. The simultaneous zero obstruction

At a given $p$ let $a_r,b_r$ count $X,-Z$ respectively in residue $r$. Then
$$
 B_p=\sum_r\left(\frac{a_r+b_r-(a_r-b_r)^2}2-\frac{a_rb_r}{m}\right)
 \le (1-1/m)\sum_r\min(a_r,b_r)\le m-1.                            \tag{2}
$$
Use $k^2\ge |k|$ for an integer $k$ and $ab\ge\min(a,b)$ for nonnegative integers. If $Z$ is constant modulo $p$, with $k$ matching elements of $X$, then
$$
 B_p\le(m-1)k-\binom{k}{2}-\binom m2
      =-(m-k)(m-k-1)/2\le0.                                       \tag{3}
$$
The same holds if $X$ is constant. It also holds if no pair matches.

Suppose for every $x\in X$ the vector $v(x,z)$ is constant as $z$ ranges over $Z$. That vector is allowed to depend on $x$. Equivalently **every two-anchor projection** $v(x,a)+v(x,b)$ is zero on $X$ for every $a,b\in Z$, where addition is binary. At any tested prime either there are no matches or some row is matched to the entire column side. Thus (3) or its no-match variant applies. For ordered equal populations (1) and (2) give
$$
                             H>m\log2.                            \tag{4}
$$
In particular put
$$
 k=\max(2,\lfloor H/\log2\rfloor+1),\qquad h=2k-1.
$$
No such constant-row rectangle has both sides of size at least $h$. Ordered populations need only have both sides of size $k$. The choice of $P$ may be adversarial. There is no cost involving the heights of the tested primes. For instance, for all primes above $Y$ tested, one can take $H=\sum_{2<p\le Y}\log p$.

## 3. Simultaneous lists, near agreement and a finite prime sublist

Let $h$ be as above, or use $h=k$ for ordered sets. For each $x$ let $n_{x,\lambda}$ count the columns in $Z$ receiving the vector $\lambda$. With $s=|Z|\ge h$,
$$
       \sum_{x\in X}\sum_\lambda\binom{n_{x,\lambda}}{h}
            \le (h-1)\binom{s}{h}.                                \tag{5}
$$
Indeed every $h$-subset of columns admits at most $h-1$ rows on which that entire subset has a single label. This also proves the following statements.

* Except for at most $2(h-1)$ rows, no vector covers a fraction $\ge1-1/(2h)$ of the columns. For each exceptional row a uniform $h$-subset stays inside its largest class with probability at least $1/2$ by the union bound.
* Any $h$ distinct anchors distinguish the remaining candidates up to lists of size at most $h-1$ by their joint vector of responses. To see this, interchange the two sides in (5) or apply the rectangle obstruction directly. For $b\ge h$ fixed row anchors and an arbitrary externally prescribed response at each anchor, the number of columns agreeing on at least $j$ of them, $j\ge h$, is at most $(h-1)\binom bh/\binom jh$. A fixed $h$-subset of anchors can have at most $h-1$ columns agreeing with the prescription there.
* For these $b$ rows one common sublist of at most $b(s-1)$ **actual primes** preserves every individual row partition of $Z$. In each row start with one class and keep adding a tested coordinate separating two still-merged distinct words. Each addition increases the number of classes. Take the union over the $b$ rows. Thus the same list-size bounds work for arbitrary responses on that sublist. To preserve only the joint partition, $s-1$ primes suffice by the same refinement on the full response tuples. This does not say that an arbitrary sublist of this length works.

These bounds use only the common-label rectangle obstruction.

## 4. Vanishing four-edge projections and covered entries

Vanishing of the tested vector on every rectangle means
$$
 v(x,z)+v(x',z)+v(x,z')+v(x',z')=0.                               \tag{6}
$$
This is weaker than row constancy. If the hypothesis is only given on four distinct vertices take disjoint sides. The following log-matrix argument was supplied by an independent AI collaborator. It works for arbitrary positive row and column sets with squarefree cross sums. Include 2 among the tested primes when using this extension, and require (6) at 2 as well. In the original setting its matrix is constant.

By fixing a base row and column, each tested incidence matrix is a row bit XOR a column bit. Call a prime mixed when both bits vary. Write $j$ for the mixed count. A mixed prime has exactly two residues on each side, since each nonempty row-bit class is matched to an entire nonempty column-bit class, and conversely. For ordered sides of size $m$ and the hypotheses of §1, if the two classes have matching sizes $a,b$ and $m-a,m-b$ then
$$
 mB_p=a(m-a)+b(m-b)-(m-1)(a-b)^2\le m^2/2.
$$
Nonmixed tested primes obey (3) or its no-match variant. Hence
$$
           (m-1)H+\frac m2\sum_{p\ {\rm mixed}}\log p
               >m(m-1)\log2.                                    \tag{7}
$$
For arbitrary sides of sizes $m,n$ with $m\ge3$, the product of mixed primes divides the product of the three differences of any triple of distinct rows. More precisely, writing $V_X=\prod_{x<x'}(x'-x)$, we have
$$
 \left(\prod_{\rm mixed}p\right)^{\binom{\lfloor m/2\rfloor}2+
                       \binom{\lceil m/2\rceil}2}\mid V_X.        \tag{8}
$$
This follows by counting equal residues at each prime. The column version uses $n$.

Let $L(x,z)=\sum_{p\ {\rm tested}}1_{p\mid x+z}\log p$, including 2 as above. Write $r$ for its real rank after subtracting the base row and column and adding the base corner. Then $r\le j$ because $\alpha\operatorname{\,XOR\,}\beta=\alpha+\beta-2\alpha\beta$ for bits. Decompose
$$
 L(x,z)=f(x)+g(z)+\sum_{\nu=1}^r U_\nu(x)V_\nu(z).
$$
Call a pair covered if every prime divisor of its sum is tested. At every such pair $L(x,z)=\log(x+z)$. Put $t=r+2$, or use the weaker $t=j+2$. The covered graph has no complete $t$ by $t$ rectangle. Indeed on any $t$ rows $x_i$, take nonzero real coefficients $c_i$ annihilating the constant and all $U_\nu$. Every common covered column is a zero of
$$
       F(z)=\sum_i c_i(\log(x_i+z)-f(x_i)).
$$
The derivative $\sum_i c_i/(x_i+z)$ is not identically zero by its distinct poles, and its numerator has degree $\le t-2$ because $\sum_i c_i=0$. Rolle's theorem gives at most $t-1$ distinct positive zeros of $F$.

Consequently, if $d_z$ are the covered column degrees,
$$
 \sum_z\binom{d_z}{t}\le(t-1)\binom mt.
$$
For $m,n\ge t$, the fraction of edges carrying an omitted prime is at least
$$
 (1-(t-1)/m)\big(1-((t-1)/n)^{1/t}\big),                          \tag{9}
$$
and also the bound with $m,n$ interchanged. Use
$\binom{d_z}t/\binom mt\ge ((d_z-t+1)_+/(m-t+1))^t$ and Jensen. This gives a lower bound on the number of edges carrying omitted primes.

The same Rolle argument with every entry covered shows the doubly differenced **full log matrix** has rank $\min(m,n)-1$ (the upper bound follows from the zero base row and column). The doubly differenced incidence matrix of an omitted $p$ has rank at most $p-1$, since each entry is the dot product of two differences of residue indicator vectors in the sum-zero hyperplane of $\mathbb R^p$. Thus (6) also implies
$$
                  \min(m,n)-1\le j+\sum_{p\in Q}(p-1).            \tag{10}
$$
In particular for $m,n\ge3$, diameter at most $N$ and all primes above $Y$ tested together with 2, the smaller side is $O(1+\log(2N)/\log\log(3N)+Y^2/\log(2Y))$ for $Y\ge2$ by (8), the factorial bound and the prime number theorem.

## 5. A single fixed pair with zero projection

Here the column set has just two elements $a>b$ and the rows are all $x$ for which $v(x,a)=v(x,b)$. Put $\Delta=a-b$, $G=\sum_{p\mid\Delta}\log p$ and $C=\sum_{p\in Q,\,p\nmid\Delta}\log p$. For any $s\ge2$ of these rows of diameter at most $X$, put
$$
 B=s^{-1}\sum_x\log((x+a)(x+b)),\qquad
 D=s^{-1}\sum_x\log\operatorname{lcm}(x+a,x+b).
$$
Then
$$
         B^2\le (4G+2C)\left((1-1/s)\log X+D/s\right).             \tag{11}
$$
Indeed every prime dividing either sum lies in $\Delta$ or $Q$, since a tested prime away from $\Delta$ could divide only one sum. A prime of $\Delta$ contributes a single coordinate for both factors, and a prime of $Q$ away from $\Delta$ contributes a separate coordinate per factor. For each row the coordinates are divisibility indicators multiplied by $\sqrt{\log p}$. The linear functional with entries $2\sqrt{\log p}$ on the first group and $\sqrt{\log p}$ on the second recovers the log product exactly. The squared row norm is the log lcm. Each common coordinate at distinct rows divides their difference, and no prime is counted twice in that inner product. Apply Cauchy to the mean vector.

For instance if $A\subset[1,N]$, both sums are $\ge cN$ with $c>0$ fixed and $G+C/2\le(1-\varepsilon)\log N$, there are $O_\varepsilon(1)$ such rows for all sufficiently large $N$ depending on $c,\varepsilon$, by (11) with $X=N$. This is a genuine zero-projection result for one pair, with a restriction on the gap and omitted primes. It gives no unconditional small bound when $G$ is close to $\log N$.

## 6. Retaining the omitted factors in a nonzero fibre

The following elimination argument was supplied by the same collaborator. For a fixed two-anchor prescription write $D_0$ for the product of the tested primes where the prescribed parity bit is 1. For each consistent row write
$$
 x_i+a=g_i s_i A_i,\qquad x_i+b=g_i t_i B_i,\qquad
 g_i=\gcd(x_i+a,x_i+b),\qquad s_it_i=D_0,\qquad W_i=A_iB_i ,
$$
where $A_i,B_i$ are the omitted factors after removing the gcd. Put $h_i=\Delta/g_i=s_i A_i-t_i B_i$. For two rows set $s_i=SU,s_j=SV,t_i=TV,t_j=TU$. Then
$$
 J=U^2 A_i B_j-V^2 A_j B_i\ne0 \quad(i\ne j),\qquad
 \gcd(h_i,h_j)\gcd(A_i,A_j)\gcd(B_i,B_j)\mid J.                    \tag{12}
$$
The ratio $(x+a)/(x+b)$ is injective, giving the first assertion. The identity $U B_j h_i -V B_i h_j= S J$ and coprimality with $S$ give the first gcd, and the two other gcds divide both terms and are pairwise coprime to the other factors. With $z_i=\operatorname{arsinh}(h_i/(2\sqrt{D_0W_i}))$, one has exactly
$$
                 J/(UV\sqrt{W_iW_j})=2\sinh(z_i-z_j).
$$

For the optional asymptotic consequence put $L=\log(2N)$, $\ell=\log L$, and restrict to a bin where $\log h_i/L=t+o(1)$ and $\log W_i/L=w+o(1)$ uniformly, with $\log D_0/L\to R>0$ and $\log\Delta/L\to q>0$. Use dyadic bins and subsequences if needed. If $t>(R+w)/2$, the individual $z_i$ have the same leading linear term, so their differences are $o(L)$. At equality, $z_i=o(L)$ by $\operatorname{arsinh}u\le\log(1+2u)$ for $u\ge0$. For $t<(R+w)/2$, use $\operatorname{arsinh}u\le u$ for $u\ge0$. In all three cases
$$
 \log|J|/L\le\log(UV)/L+w-\max(0,(R+w)/2-t)+o(1).
$$
Center the prime-power indicators of $h_i$ in the levels of $\Delta$ by $t/q$ and weight by $\sqrt{\log p/L}$. Their inner products recover $\log\gcd(h_i,h_j)/L-t^2/q+o(1)$. Append the two weighted indicator vectors of the prime divisors of $A_i$ and $B_i$ without centering. Their total Gram matrix $C$ has bounded diagonal. If
$$
                 M=t^2/q+\max(0,(R+w)/2-t)-w>0,
$$
the tested binary agreement kernel $K_{ij}=\log D_0/L-2\log(UV)/L$ obeys
$K_{ij}\le R-2M-2C_{ij}+o(1)$ off the diagonal by (12). Apply the spectral argument in §15 of the preceding cube note to obtain
$$
 \log_2\max(1,\#\text{rows in the bin})\le
 (R\Psi(\max(0,1-2M/R))+o(1))L/\ell,\quad
 \Psi(v)=h_2((1-\sqrt{1-v^2})/2),                                 \tag{13}
$$
where $h_2$ is binary entropy in bits. Repeated tested words are allowed: all the pairwise kernel and diagonal estimates hold with row multiplicities. If $\omega(D_0)=o(L/\ell)$, the same ball-volume argument gives the zero normalized rate when $\omega(D_0)\to\infty$. If $\omega(D_0)$ is bounded, use the whole Fourier cube (top eigenvalue $\log D_0/L$), giving bounded size for fixed positive $M$. This criterion may apply with $R\le1$. The zero-label case uses (11) separately.

The finite checks are in SidonPartialProjections.lean and code/check_sidon_projections.py. They do not prove the asymptotic estimates.
