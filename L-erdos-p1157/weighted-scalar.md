# Removing the random assignment in scalar extensions

[PROOF, local draft, unrefereed] The ten-letter base has a useful extra property. It makes the randomization in [scalar extensions §6](scalar-extensions.md) unnecessary. The main additional estimate is a bound for one dilation character before averaging over the base.

**Update.** [Sparse slopes §4](sparse-slopes.md) allows $o(\sqrt q)$ large character blocks, and [linear cones](linear-cones.md) handles growing internal dimension.

## 1. Deterministic theorem

Use the full Latin table (1) of [scalar extensions](scalar-extensions.md), with growing base order $m$, growing internal field order $q$ and fixed internal dimension $d$. Take any nonzero slope assignment satisfying its (2), for some fixed convolution length $j$. Assume the base has an invariant good set $U$ of ordered rectangles of proportion $1-o(1)$ as in that note, with unweighted operator norm $o(1)$ on the mean-zero space of $U$. For a fixed integer $l\ge1$ put
$$
 N(w)=\#\{\text{rectangles in }U\text{ returned by word }w\},
     \qquad w\in [m]^{2l}.
$$
Here the letters are independent uniform with replacement. Assume the tail condition
$$
             \lim_{A\to\infty}\limsup_m\mathbb E_w
                         N(w)1_{\{N(w)>A\}}=0.                   \tag{1}
$$
Then the cubic supersaturation conclusion of that note holds for **every** such slope assignment. In particular one may take any fixed-exponent twisted base of [fixed exponents](fixed-exponents.md), subject to the geometric inputs there, and $l=5$. The internal field can differ in characteristic from the base field.

## 2. A single nontrivial scalar character sees little rectangle mass

On the base rectangles and internal differences let
$$
 K(i,I,j,J,u,v)=\mathbb E_{x,y}
 f(i,x,j,y) f(I,x+u,j,y) f(i,x,J,y+v) f(I,x+u,J,y+v)
$$
for real $|f|\le1$. Denote by $P_\theta$ projection to any nontrivial character of the action $D_h K(u,v)=K(hu,v/h)$ on differences. For every fixed base rectangle,
$$
                        \|P_\theta K\|_2^2\le\frac{\sqrt q}{q-1}. \tag{2}
$$
This has no dependence on the dimension of $V$ or the base order. It even allows four unrelated real unit-bounded internal arrays in the four positions.

To see this suppress the base rectangle and Fourier transform in $v$, with coefficients
$$
 C(u,\eta)=\mathbb E_x
  \left(\mathbb E_y f_1(x,y)f_2(x+u,y)\chi(\eta^{\mathsf T} y)\right)
  \left(\mathbb E_Y f_3(x,Y)f_4(x+u,Y)\overline{\chi(\eta^{\mathsf T}Y)}\right).
$$
Thus $K(u,v)=\sum_\eta C(u,\eta)\chi(\eta^{\mathsf T}v)$. By Cauchy and Parseval in $y,Y$ we have $\sum_\eta|C(u,\eta)|\le1$ for every $u$. The transform of $D_h K$ has coefficients $C(hu,h\eta)$.

For fixed $u,\eta$ the function on the **additive** field variable $z$ given by $C(zu,z\eta)$ is a matrix coefficient between two vectors of norm at most one for the unitary representation
$$
 R_z B(x,y,Y)=\chi(z\eta^{\mathsf T}(y-Y))B(x+zu,y,Y).
$$
Take the products of the first and third arrays, and the second and fourth arrays. Decomposing into orthogonal characters shows that its additive Fourier coefficients have sum of absolute values at most one. For a nontrivial multiplicative character $\theta$, the sum of $\theta(h)\chi(bh)$ over nonzero $h$ has modulus at most $\sqrt q$. Indeed it vanishes at $b=0$, and otherwise squaring the modulus and summing first with the ratio of the two inputs fixed gives $q$. Hence
$$
        \left|\mathbb E_{h\ne0}\theta(h) C(hu,h\eta)\right|
                           \le\sqrt q/(q-1).
$$
Pair with $\overline{C(u,\eta)}$, sum in $\eta$ and average in $u$ to prove (2). The bound remains true after averaging over any base restriction.

## 3. Only boundedly many large character blocks

Write $A_\theta=m^{-1}\sum_s\theta(a_s)T_s$ restricted to the base good set. For each fixed $\epsilon>0$ the number of characters with $\|A_\theta\|\ge\epsilon$ is $O_\epsilon(1)$ along the sequence. In fact
$$
 \|A_\theta\|^{2l}\le\operatorname{tr}((A_\theta A_\theta^*)^l)
       =\mathbb E_w \theta(H(w))N(w),\qquad
 H(w)=\prod_{i=1}^{l} a_{w_{2i-1}}/a_{w_{2i}} .                  \tag{3}
$$
The adjoint reverses a base involution and conjugates its weight. No signed fixed-point count is used. Truncate at a fixed $A$ by (1), with loss less than $\epsilon^{2l}/2$ for all large orders. Let $p$ be the slope ratio law in (2) of the scalar note. The masses of $H$ have law $p^{*l}$. If $l\ge j$, then
$$
   \sum_h (p^{*l}(h))^2 \le \sum_h (p^{*j}(h))^2=O(1/q).
$$
Consequently the sum over characters of squared moduli of the truncated traces is bounded by $O(A^2)$ by Parseval. This proves the assertion in that case.

For any $j$ the same conclusion follows without increasing the word length. Choose a fixed integer $b$ with $bl\ge j$. Take the $b$-th power of the **truncated** character sum. It is the Fourier transform of a convolution of nonnegative masses dominated by $A^b p^{*bl}$. Thus the sum of $2b$-th powers of the absolute values is $O(A^{2b})$. This is enough for the asserted bounded number. It is also possible to use the uniform integrability version of the slope hypothesis in [affine lines §7](affine-lines.md) for a fixed $j$, by truncating the convolution density once more at a sufficiently large constant before Parseval.

## 4. Combining the estimates

Use [scalar extensions (3)–(4)](scalar-extensions.md) on the averaged full rectangle product. The bad base set costs $o(1)$ for bounded inputs. On $U$ project to constants in the base variables. The constant component gives the scalar difference form (6) of that note up to $o(1)$, since the base subset is invariant and its relative complement tends to zero. This term tends to zero when $\Delta(f)\to0$ by the matrix-phase test (7) there.

On the base mean-zero complement, the trivial dilation character costs $o(1)$ by the base gap. The blocks with norm below $\epsilon$ together cost at most $\epsilon$ by orthogonality. Each of the remaining boundedly many nontrivial character blocks costs at most $\sqrt q/(q-1)$ by (2) on both inputs and contraction. The fixed swap exchanges inverse characters, so both projections are nontrivial. Let $q,m\to\infty$ and then $\epsilon\downarrow0$. This proves the diagonal estimate and [scalar extensions §5](scalar-extensions.md) finishes the proof. In particular this argument does not assert (9) or (10) of that note.

## 5. The twisted input

For the order $m=p^k-1$ twisted base use the good set specified in [fixed exponents §1](fixed-exponents.md). At length ten, outside words having a positive-dimensional one-track torus fibre in either orientation, the number of geometric points in each one-track fibre is bounded by a constant depending only on the fixed exponents. Indeed the original variables have a fixed number of polynomial equations of bounded degrees, with nonzero conditions encodable by an inverse variable. Zero-dimensional fibres have bounded size by Bézout. Thus the four-track count $N$ is bounded as well. The exceptional word set is contained in a bounded-complexity variety of dimension at most five by [twisted exceptional](twisted-exceptional.md). It contains $O(m^5)$ rational words. Even counting all $m^4$ initial rectangles per word, the total exceptional contribution to $\mathbb E N$ is $O(m^{-1})$. This verifies (1) with room. The unweighted gap uses the full ten-letter input, including the dominant component, as explained in [fixed exponents §§2–3](fixed-exponents.md).

As one example, take any such twisted base and the internal field of order $m+1$ with $d=2$. Assign the $m$ nonzero slopes by **any permutation** of the base letters. Then $n=m(m+1)^2$, (H) fails in the sense of the rectangle test in [scalar extensions §2](scalar-extensions.md), yet every dense subset has $\Omega(n^3)$ boxes. This includes the assignment equal to the original field value of each letter, with no equidistribution assumption concerning its actual ten-letter returns.
