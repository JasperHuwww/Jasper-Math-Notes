# Deterministic additive translations of twisted tables

[PROOF, provisional, for independent audit] This returns to the ten-letter proof in [fixed exponents](fixed-exponents.md). The internal matching slopes are all one. The translations vary by base **cell**, so the intersection argument for identical tables at one base symbol does not apply directly. No randomization is used.

## 1. Statement

Use $F=\mathbb F_q$, $q=p^k\to\infty$ with fixed $p$ and fixed $P=p^i<Q=p^j$, $1\le i<j$. Use an admissible $c$ as in fixed exponents. Thus $P\ge3$ whenever such a table exists. At a base cell $(x,y)\in (F^\times)^2$ put
$$
       z=xy,\quad w=c x^{P-1}y^{Q-1},\quad \sigma=z(1-w).
$$
Let $g_1,\ldots,g_h$ be polynomials over $F$ of degree at most $d=o(q)$, allowing both $h$ and $d$ to vary. On $F^\times\times F^h$ take the Latin table
$$
 ((x,u),(y,v))\longmapsto
     \left(\sigma,\ v-u-z(g_1(w),\ldots,g_h(w))\right).          \tag{1}
$$
Every fixed positive density set has $\Omega(n^3)$ ordered boxes on exactly seven vertices, $n=(q-1)q^h$. If the polynomials are independent over $F$ modulo $F(1-W)$, where $W$ is the polynomial indeterminate, the rectangle operator even has gap estimate
$$
    \big\|\mathcal W\big|_{\mathbf 1^\perp,\ \mathcal U}\big\|
              \ll_{P,Q}\left(q^{-1/2}+(1+d)/q\right)^{1/10}.     \tag{2}
$$
Here $\mathcal U$ is the full inverse image of the good base rectangle set of fixed exponents §1. The gap estimate implies (H) for these lifted tables. The special case $h=1$, $g_1=1$ has norm $O_{P,Q}(q^{-1/20})$. Other examples take $1,W^2,W^3,\ldots,W^d$, including $d=\lfloor q/\log q\rfloor$. The estimates do not pay for the number of frequencies by summing their operator norms.

We use the existing geometric input for the ten-cycle with two R and two C tracks. In particular there is one top component of dimension ten, geometrically irreducible, with generic fibre the full product of ordered pairs of unrelated lifted sheets in the two orientations. All other contributions are of dimension at most nine. These statements, in the original coordinates up to purely inseparable changes, are [fixed exponents §2](fixed-exponents.md), [twisted pairs §§3–4](twisted-pairs.md) and [twisted exceptional §5](twisted-exceptional.md). All constants in this input are uniform in $c$.

## 2. A single-track test modulo functions of the word

Work over an algebraically closed constant field of characteristic $p$. At every edge write $z_e,w_e,\sigma_e$ as above with the appropriate row and column of the cycle. Put $\epsilon_e=(-1)^e$ in chronological order. For a polynomial $g$ we claim that
$$
      \Psi_g=\sum_{e=0}^9 \epsilon_e z_e g(w_e)
      \quad\text{belongs to the word field }k(\sigma_0,\ldots,\sigma_9)
      \quad\Longleftrightarrow\quad g\in k(1-W),                  \tag{3}
$$
where on the right $k(1-W)$ denotes the **one-dimensional vector space** of scalar multiples of $1-W$. We use $k$ in this section for the algebraically closed field, not the extension degree. Both orientations have this assertion.

Use the separable projective model of [single fold §1](single-fold.md), also in characteristic two. Its coordinates are $z_e$ with $\prod_+z_e=\prod_-z_e$, and $T=x_0^{P-Q}$. We have $\sigma_e=z_e-T\psi_e$ and $w_e=T\psi_e/z_e$ with $d\psi_e=0$. On the critical divisor $\sum\epsilon_e w_e=0$ a kernel tangent is
$$
             \dot T=T,\qquad \dot z_e=z_e w_e,\qquad
             \dot w_e=w_e(1-w_e).
$$
If $\Psi_g$ descends, its derivative on this tangent vanishes generically on **each** critical component. Indeed each component maps dominantly to a divisor by [single fold §2](single-fold.md) or [the characteristic-two calculation §1](single-fold-char2.md). A rational function of the word with a pole on that divisor would have a pole at its generic preimage, impossible for $\Psi_g$. Thus the descended function is regular at the generic image and the chain rule applies, even when the residue extension is inseparable. This gives
$$
     \sum_e \epsilon_e z_e w_e
                \{g(w_e)+(1-w_e)g'(w_e)\}=0.                    \tag{4}
$$
Lift the identity to the original vertex coordinates. Multiply each row vertex independently by an element of $\mu_{P-1}$, and each column vertex independently by an element of $\mu_{Q-1}$. These transformations preserve the $w_e$ and the critical condition, possibly permuting components. The terms of (4) transform by distinct characters of this product of groups since both orders exceed one and each edge has its own pair of endpoints. The group order is prime to $p$. Projecting to a single character shows
$$
                         g(W)+(1-W)g'(W)=0
$$
as an identity since each $w_e$ is nonconstant at a generic critical point. This last assertion also follows from the equal-sums and equal-products variety in the single-fold proofs.

In characteristic $p$ the derivative test by itself is insufficient. We now have $g(W)=(1-W)h(W)^p$ for a rational function $h$, since the derivative of $g(W)/(1-W)$ vanishes. For instance expand in the basis $1,W,\ldots,W^{p-1}$ over $k(W^p)$. Then
$$
              d\Psi_g=\sum_e\epsilon_e h(w_e)^p\,d\sigma_e .
$$
The word differentials are a basis on the projective function field by generic separability. Descent would make each coefficient a function of the word and hence identical on two unrelated sheets.

For clarity, $w_e,w'_e$ on such a generic pair are algebraically independent. Otherwise adjoining the common $\sigma_e$ gives transcendence degree at most two and determines $z_e,z'_e$. These data determine the two endpoints in each walk up to finitely many choices by $w_e=c z_e^{Q-1}x^{P-Q}$. At the next edge through the same column choose the other row in the first walk freely. Its counterpart in the second walk satisfies a nonzero polynomial of degree $P$ by the common next letter. The other six row entries of the pair cost at most six further parameters. All remaining columns are algebraic by the invertible adjacent matrices in twisted pairs §§1,3. This would give at most $2+1+6=9$ parameters for a pair above ten independent letters. The argument works from any edge, taking the other incident edge at its column. Thus equality of $h(w_e)^p$ and $h(w'_e)^p$ forces $h$ constant. Conversely $z(1-w)=\sigma$ gives descent. This proves (3).

## 3. Four tracks and a uniform zero count

For the four tracks let $g^{(a)}$, $1\le a\le4$, be four polynomials of degree at most $d$. Take
$$
                        \Phi=\sum_a \pm\Psi_{g^{(a)}} .             \tag{5}
$$
If at least one polynomial is not a scalar multiple of $1-W$, this is nonzero on the top component. Otherwise, assuming an identically zero sum, fix the other three tracks on a geometric generic fibre. The remaining projective sheet can be any sheet except the one used by its same-orientation partner. In comparing two given sheets choose a third for that partner, possible since the projective degree is at least $Q\ge3$. The full product property in §1 makes the two values identical. Constancy on the geometric generic fibre of the separable projective cover implies descent to the word field, contradicting (3).

Consequently among the return tuples on the good base set there are
$$
                   O_{P,Q}((1+d)q^9)                              \tag{6}
$$
rational tuples with $\Phi=0$. Use the original torus coordinates. The equation has ordinary degree at most $2+(P+Q-2)d$ in a fixed-dimensional ambient space. The top component has bounded degree, and imposing this one nonidentical equation costs at most its degree times that bound by Bézout. All remaining components already have dimension at most nine and bounded total degree. One can count points on each irreducible component of dimension $a$ and degree $b$ by $bq^a$, even over a larger constant field, by slicing successively by a nonconstant coordinate and using the degree bound on proper hyperplane sections. Conditions of nonvanishing are handled by passing to the closure of the open locus first. In particular there is no growing-complexity Lang–Weil input in (6).

## 4. Cancellation by simultaneous scaling

On all four walks at once, scale every row by $\lambda^{Q-1}$ and every column by $\lambda^{1-P}$ for $\lambda\in F^\times$. The $w$'s are unchanged and $z,\sigma,\Phi$ are all multiplied by $\lambda^{Q-P}$. This permutes the actual good return tuples, allowing the word to change. For a fixed nontrivial additive character $\chi$ put
$$
                    A(b)=\mathbb E_{\lambda\ne0}
                                       \chi(b\lambda^{Q-P}).
$$
Writing $l=\gcd(Q-P,q-1)$, orthogonality gives $\sum_{b\in F}|A(b)|^2=ql/(q-1)$. The value is constant on multiplicative cosets of the power subgroup, of size $(q-1)/l$ off zero. Hence $|A(b)|\le l\sqrt q/(q-1)$ for $b\ne0$. Average over this scaling before estimating the character sum over return tuples. By (6) and the $O_{P,Q}(q^{10})$ total return bound,
$$
      \left|(q-1)^{-10}\sum_{\rm returns}\chi(\Phi)\right|
                    \ll_{P,Q} q^{-1/2}+(1+d)/q .                  \tag{7}
$$
This avoids a character-sum theorem on a growing-degree cover.

## 5. Fourier blocks of the lifted rectangle operator

Write $b(x,y)=z(g_1(w),\ldots,g_h(w))$. For the internal letter $t\in F^h$ the forward matching move adds $t+b(x,y)$ to the internal row coordinate and the backward move subtracts it from the internal column coordinate, using in each case the actual matched base edge. Expand in the four internal coordinates by characters $\chi(\sum_a \xi_a\cdot u_a)$, $\xi_a\in F^h$. A single move swaps row and column frequency pairs. Averaging $t$ kills the sector unless
$$
                              \xi_1+\xi_2=\xi_3+\xi_4 .
$$
On every surviving sector the tenth power preserves the sector. In a closed base walk the four original internal coordinates follow their own tracks, returning after ten moves with alternating signed sums of $t+b$ as increments. The two starting orientations use opposite signs, and the common $t$ terms cancel at each step. The ordinary trace on this sector is exactly the left-hand sum inside the absolute value in (7), with $g^{(a)}=\sum_j\xi_{a,j}g_j$ and signs according to starting orientation. There is no factor $q^{4h}$ since the internal part of a fixed sector is a single character.

If the $g_j$ are independent modulo $1-W$, a nonzero sector gives at least one polynomial as required in §3. Since the operator is self-adjoint its tenth power is positive semidefinite. The trace bound controls the norm on each nonzero sector of the tenth power. On the zero sector use [fixed exponents §3](fixed-exponents.md) off constants. The sectors form an orthogonal direct sum, proving (2). The relative measure excluded from $\mathcal U$ is $O_{P,Q}(1/q)$ as for the base. The same proof of (H) and one-part counting as for the base applies on the lift. The normalized count of coincident diagonal letters is at most that of the base by projection. That count is $o(1)$ by the one-cell estimate and independent random signs on the base letters as in [all scalar assignments §2](all-scalar-assignments.md).

## 6. Dependent polynomials

An invertible linear change of the $h$ coordinates on both inputs and the internal output puts a basis of the span modulo $1-W$ first. The remaining offsets are multiples of $\sigma$, removable by relabelling within each base letter. This gives the direct product of the preceding lift with an additive group table. Rank zero means that the first factor is the base itself. Use [extension counting §6](extension-counting.md) and the uniform abelian lower bound of [abelian steps §1](abelian-steps.md) to conclude, retaining exact seven vertices by projection to the original base. No (H) assertion is made for nontrivial dependent coordinates.

The same proof allows internal coordinates in $\mathbb F_p$ with offsets $\operatorname{Tr}_{F/\mathbb F_p}(z g_j(w))$. Use the standard trace character, take the frequency coefficients and the changes of coordinates over $\mathbb F_p$, and test independence over $\mathbb F_p$ modulo the space of **all** $F$-multiples of $1-W$. In the dependent part the removed offsets are $\mathbb F_p$-linear functions of $\sigma$. Mixed choices of traced coordinates therefore also permit a growing family of internal orders. This is a deterministic application of the geometric input for the twisted base. It gives no claim for arbitrary cellwise translations.
