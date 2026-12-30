# Two sets and quantitative occupancy

2026-12-27. The separate p1109 audit session supplied the standardized-indicator argument and the product inequality below. This note records that argument and an asymmetric variant. It uses [the three-prime bound](upper-eight-eleven.md). It makes no priority claim.

Let $A,B\subseteq [1,N]$ be nonempty and suppose all elements of $A+B$ are squarefree. At every prime $p$, the occupied fractions $\lambda_{A,p},\lambda_{B,p}$ modulo $p^2$ satisfy $\lambda_{A,p}+\lambda_{B,p}\le1$ by reflection. For $S=A,B$ write $R_{S,p}=S\bmod p^2$ and
$$
 t_{S,p}=\sqrt{(1-\lambda_{S,p})/\lambda_{S,p}},\qquad
 \phi_{S,p}(n)=
 {1_{R_{S,p}}(n)-\lambda_{S,p}\over
       \sqrt{\lambda_{S,p}(1-\lambda_{S,p})}}.
$$
Both denominators are positive. Each test has mean zero and normalized squared Fourier mass one. It equals $t_{S,p}$ everywhere on $S$. No pointwise bound on the test outside $S$ enters the majorant or the completion estimate. For $Q^{11}\le N$ and a band of $P$ odd primes as in the original proof this gives
$$
 |S|\left(\sum_{p<q<r}t_{S,p}t_{S,q}t_{S,r}\right)^2
 \ll NP^3+P^2 Q^{12}. \tag{1}
$$
This inequality in fact needs only $0<\lambda_{S,p}<1$ on that band. Each $t_{A,p}t_{B,p}\ge1$, so by Cauchy–Schwarz the two sums inside parentheses have product at least $\binom P3^2$. Multiplying (1) for the two sets and choosing $Q=\lfloor (N/\log N)^{1/11}\rfloor$ yields
$$
 \boxed{|A||B|\ll N^{16/11}(\log(2N))^{72/11}.}
$$
No second set is needed to interpret (1) as an occupancy bound. If a positive proportion of primes in the chosen band have $\lambda_{S,p}\le \lambda<1$, their triples give $|S|\ll(\lambda/(1-\lambda))^3N^{8/11}(\log(2N))^{36/11}$ with a constant depending on that proportion.

## Different ambient lengths

Suppose $A,B$ are in integer intervals of lengths $N_A,N_B$, with $N_0=\min(N_A,N_B)$ large. The proof of (1) can be run on each translated interval using the same band $Q^{11}\le N_0$. A translation of a local test changes only Fourier phases. Occupancy fractions do not change, and their inequality was imposed before translation. Thus
$$
 |A||B|\ll (N_A/P^3+Q^{12}/P^4)(N_B/P^3+Q^{12}/P^4).
$$
Taking $Q=\lfloor (N_0/\log N_0)^{1/11}\rfloor$ gives the bound
$N_A N_B N_0^{-6/11}(\log(2N_0))^{72/11}$ up to an absolute factor. The same proof applies to arithmetic progressions with no prime from the chosen band dividing either step, since both affine changes then preserve the two occupancy fractions.


## Unequal sizes in the same ambient length

The separate audit session also proposed the following strengthening. Put $a=\max(|A|,|B|)$, $b=\min(|A|,|B|)$. Then
$$
 \boxed{a^6 b^5\ll N^8(\log(2N))^{36}.}
$$
This implies the product bound since $(ab)^{11/2}\le a^6 b^5$.

Relabel so $|A|=a$. If $b/a<N^{-3/5}$ use $a^6b^5=a^{11}(b/a)^5\le N^8$. Otherwise let $t=(b/a)^{1/12}\le1$, $\alpha=1/(1+t^2)$ and $Q=\lfloor (N/(t^2\log(2N)))^{1/11}\rfloor$. Since $t^2\ge N^{-1/10}$ we have $Q^{10}\le N$. At each prime of this band either $\lambda_{A,p}\le\alpha$ or $\lambda_{B,p}\le1-\alpha$. One alternative holds on at least half the primes. Use that subband and write $S$ for the corresponding set and $\lambda$ for the corresponding threshold.

On each of its prime squares extend $1_{R_{S,p}}$ to a function $h$ equal to one on the occupied classes and constant in $[0,1]$ elsewhere with mean $\lambda$. Standardize $\phi=(h-\lambda)/\sqrt{\lambda(1-\lambda)}$. Its squared norm is at most one since $h^2\le h$. The nonzero Fourier coefficients of $h$ have modulus at most $\min(\lambda,1-\lambda)$ by using $h$ and $1-h$. Thus those of $\phi$ have modulus at most $t$, and their cubic sum is at most $t$. On $S$ the test is $t$ in the first case, $1/t$ in the second.

Split the triple expansion before squaring into imprimitive-containing triples and unit triples, using $|x+y|^2\le2(|x|^2+|y|^2)$. The first family is internally spaced at least $1/N$ and the second uses the same weighted completion bound with the improved cubic mass. The resulting estimate in either case is
$$
 \sqrt{ab}=at^6=b/t^6\ll N/P^3+t^2Q^{12}/P^4
 \ll N^{8/11}(b/a)^{1/22}(\log(2N))^{36/11}.
$$
Here $P$ denotes the subband count, still $\gg Q/\log(2N)$. Raising to the eleventh power and collecting factors gives the claim.

