# Cubic phases on groups of bounded odd torsion

[PROOF mod LIT, provisional hand proof.] For fixed odd $m>1$, if $mX=0$, $|f|\le1$ and $\|f\|_{U^4(X)}\ge\delta>0$, there is correlation $\gg_{m,\delta}1$ with a degree-at-most-three phase on $X$. Its values after normalization have order dividing $3m$. In cyclic coordinates its value can be recorded by boundedly many **ordinary polynomial readings** of degree at most three modulo the primary parts of $m$. This statement uses [Candela, González-Sánchez and Szegedy, Theorem 1.12](https://arxiv.org/pdf/2311.13899#page=5) for projected polynomials and [Milićević, Theorem 3](https://arxiv.org/pdf/1902.09830#page=2) for the field tensor step. The only change from [phase descent](phase-descent.md) is in characteristic three at degree three. No novelty claim.

## 1. Integrating a top derivative

Use the additive circle for polynomials. On an abelian 3-group of exponent dividing $3^s$, a symmetric trilinear form with values killed by $3^s$ integrates to a cubic. On a free module, use the standard basis $e_i$, numerator coefficients $T_{ijk}$ modulo $n=3^s$ and integer representatives for inputs and coefficients. One such primitive is
$$
   \sum_{i<j<k}\frac{T_{ijk}x_i x_j x_k}{n}
       +\sum_{i\ne j}\frac{(T_{iij}/2)x_i^2 x_j}{n}
       +\sum_i\frac{(T_{iii}/2)x_i^3}{3n}.                          \tag{1}
$$
Halves are taken modulo $n$. In the last term changing a representative by $n$ changes $x_i^3$ by a multiple of $3n$, since $3\mid n$. The third derivative is the prescribed form, including on the diagonal since $6/(3n)=2/n$. The same construction works for unequal cyclic lengths using for each monomial the least order of its coordinates in place of $n$, with the numerator of that tensor entry at that precision. In particular for the diagonal use its own coordinate order. The remaining polynomial after subtraction is quadratic by vanishing of the third derivative.

To read the diagonal contribution on a group of exponent $n$, write it with common denominator $3n$ as $\sum a_i x_i^3/(3n)$, with the appropriate factors $n/\operatorname{ord}(e_i)$ in $a_i$. Modulo three the numerator is congruent **coefficientwise** to $(\sum_i a_i x_i)^3$. Thus this contribution can be read from the single linear reading $\sum_i a_i x_i\bmod n$ and the ordinary cubic
$$
                \frac{\sum_i a_i x_i^3-(\sum_i a_i x_i)^3}{3}
                         \pmod n .
$$
The value of the latter is well-defined by the first congruence and the well-definedness of both cube numerators modulo $3n$. For example the coefficient $(a_i-a_i^3)/3$ need not be divisible by $n/\operatorname{ord}(e_i)$. Here periodicity uses the binomial expansion of a cube, and the difference-degree bound follows by pulling back to the free module. This argument also applies on all subgroups by composing with a free presentation.

## 2. Lowering the precision

Use the free cover $Y$ and kernel averaging of [phase descent §§2–3](phase-descent.md). Treat the 3-primary component, with free ambient modulus $3^L$, mapping onto coordinates of respective lengths $l_i$. The top derivative at a step has values killed by $3^s$, with $s\le L$. Work directly with its symmetric trilinear numerator $T$ at this precision. Let $U$ retain the coordinates with $l_i\ge s$, $S=1-U$. Remove the part $T(U\cdot,U\cdot,U\cdot)$ by integrating on those coordinates modulo $3^s$ using (1) and absorbing this phase on the original group. Continue to write $T$ for the remaining numerator. At $s=1$ the whole top part has been removed.

At $s>1$ take the kernel shifts $3^{s-1}Sy$. Equations (3)–(4) of phase descent require only the third derivative and give
$$
          \mathbb E_{y,v,w}e_3(\overline T(Sy,v,w))
                              \ \ge\ \epsilon^8 ,
$$
for the current positive correlation lower bound $\epsilon$, with the bar denoting field reduction. The bound is in the field variables. In particular no reduction of a cubic phase modulo three before differentiating it is used. Partition rank of this restricted tensor is bounded. Telescoping the three arguments from their $U$ projections to their full values and using symmetry gives bounded partition rank of $\overline T$ itself. At order three every partition term has a **linear** factor in one slot. Intersect the kernels of all these factors. There is a subspace of codimension $r=O_\epsilon(1)$ on whose third power $\overline T$ vanishes.

Choose a basis with this subspace as its final coordinate span and lift it to the free module (the determinant is a unit). This is only for decomposing the tensor. In these coordinates remove the full entries of $T$ involving at least one of the first $r$ coordinates. Their integrated phase by (1) is a bounded function of the following bounded list of lower-degree readings on $Y$:

* the first $r$ linear coordinates modulo $3^s$, also sufficient for the pure cubes there,
* at most $r$ ordinary quadratic polynomials modulo $3^s$, by assigning each non-pure monomial to one initial coordinate occurring in it and grouping the remaining two factors.

Fourier expansion on that finite list lets us retain one term with a positive lower bound on correlation depending only on the current parameters. It adds only a degree-at-most-two phase. The remaining third derivative has numerator divisible by three in every entry, also after returning to the **original** basis. Its precision is now at most $s-1$. There is no requirement that the lifted basis preserve the coordinate lengths. Subsequent kernel shifts use the original basis.

After at most $L$ steps the residual on this component is quadratic. Continue by the ordinary descent of phase descent at degrees two and one. Other primary components are treated as there since their primes exceed three. This proves the assertion. The use of a bounded list in (1) is for recording the resulting phases, not for estimating the tensor rank of a general cubic.
