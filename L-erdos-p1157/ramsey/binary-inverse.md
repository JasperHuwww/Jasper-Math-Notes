# A trilinear inverse for products of binary projective tables

[PROOF, provisional hand proof for independent audit] The purpose is to detect restrictions of the ambient operation to dense vertex classes, as used in [projective gap](projective-gap.md). No inverse statement for a four-cell count is used. Throughout, products, means and Hilbert norms have their probability normalization.

## 1. Inverse statement

Use the product $B$ of arbitrary binary projective Steiner tables, omitting singletons. Write all factors of order three together as a ternary vector space $V$, so their operation is $-x-y$. Each other coordinate has vertex alphabet $P_i=\mathbb F_2^{d_i}\setminus\{0\}$, of order $b_i\ge7$, with operation
$$
                     B_i(x,y)=\begin{cases}
                      x+y&x\ne y,\\ x&x=y .
                     \end{cases}
$$
This operation is symmetric in all three roles of a triple. On the common vertex space write
$$
                     T_f u(x)=\mathbb E_y f(B(x,y))u(y).
$$
Its Hilbert–Schmidt norm equals $\|f\|_2$ by Latin uniqueness.

For each $\eta>0$ there are $\kappa>0$ and $C<\infty$ as follows, uniformly in the product. If $\|f\|_2\le1$ and $\|T_f\|_{\rm op}\ge\eta$, one can find the following finite data.

* One ternary linear functional on $V$.
* A list of raw nonternary coordinates of product order at most $C$.
* One sign function
$$
              \chi(x)=(-1)^{\sum_{i\in S}\xi_i\cdot x_i},
              \quad \xi_i\ne0,\qquad
              \sum_{i\in S}1/b_i\le C .                           \tag{1}
$$
The dot products and their sum are binary. The number of positions in $S$ need not be bounded.

The conditional expectation of $f$ given these labels has $L^2$ norm at least $\kappa$. One can take labels with finitely many possible values bounded in terms of $\eta$ alone. The empty functional, list or product is allowed.

## 2. A two-copy operator at one coordinate

For order $b=2^d-1\ge7$ let $R_z x=B(x,z)$ be the involutive permutation of that alphabet. Put
$$
                M g(x,y)=\mathbb E_z g(R_z x,R_z y).
$$
It is a self-adjoint contraction. Let $P$ denote conditional expectation given the binary vector sum $x+y$ (including zero), and $J$ conditional expectation given just whether $x=y$. The two estimates needed are
$$
 \|(1-P)M\|_{\rm op}=\|M(1-P)\|_{\rm op}\le 3/b,\qquad
                       \|M(1-J)\|_{\rm op}\le 1-1/(2b).           \tag{2}
$$

The diagonal is an invariant block on which $M$ averages uniformly. Off it write $s=x+y$. As $z$ ranges over the nonzero vectors other than $x,y$, the simultaneous translate ranges over pairs of nonzero vectors of sum $s$ except the original pair. The two exceptional choices give $(x,s),(s,y)$. Hence
$$
 Mg=\frac{b-1}{b}Pg+\frac{Dg-g}{b},\qquad
                     Dg(x,y)=g(x,s)+g(s,y).
$$
The two terms of $D$ are involutive permutations, giving $\|D\|\le2$, and the first estimate follows. On the range of $P$ off the diagonal, $PDP$ acts by twice the average over the other $b-1$ nonzero sums. On its centred subspace the restriction of $PMP$ therefore equals $1-2/(b-1)$. For a centred off-diagonal function write $u,v$ for the norms of its $P$ and $(1-P)$ parts. The absolute quadratic form of $M$ is bounded above by
$$
 (1-2/(b-1))u^2+4uv/b+3v^2/b
             \ \le\ (1-1/(2b))(u^2+v^2),
$$
using $4uv\le3u^2/2+8v^2/3$ and $b\ge7$. This proves (2). Both the diagonal and off-diagonal constants are fixed by $M$.

## 3. Separating supports and bounding their cost

Expand in ternary characters, and at every nonternary coordinate use the orthogonal splitting into constant and mean-zero functions. The components of $f$ have the form $\zeta(x_V)f_S(x_S)$ where $f_S$ is centred in **each** of its coordinates, and $\zeta$ is a ternary character. The kernels $T_{\zeta f_S}$ have orthogonal input spaces for different $(\zeta,S)$ and orthogonal output spaces for different $(\zeta,S)$. Indeed integrating an input variable at one coordinate either projects onto the constant space or kills it and gives a centred output by Latin uniqueness. At the ternary variable the input character must be $\zeta$ and the output has character $\bar\zeta$. Thus one component has $\|T_{f_S}\|_{\rm op}\ge\eta$. Set $f_*=f_S$ and note that $\|f_*\|_2\le1$.

On those coordinates use $M_S=\bigotimes_{i\in S}M_i$. With $g=f_*\otimes\bar f_*$ the kernel of $T_{f_*}T_{f_*}^*$ is $M_Sg$, so
$$
                             \|M_S g\|_2\ge\eta^2.                \tag{3}
$$
For any sublist $D\subseteq S$ we have
$$
           \|(\prod_{i\in D}J_i)g\|_2^2
                         \le\prod_{i\in D}(b_i-1)^{-1}.            \tag{4}
$$
Here $J_i$ acts on the two copies of that coordinate only. To verify (4), freeze the other first and second coordinates separately. At a centred coordinate the diagonal average is the contraction of the two functions on that variable. The off-diagonal average is its negative divided by $b_i-1$. Thus the output is this contraction times the function taking values $1,-1/(b_i-1)$ on and off the diagonal, of squared norm $1/(b_i-1)$. Iterating gives the contraction over $D$ times the product of those functions. The remaining contraction has norm at most $\|f_*\|_2^2$ by Cauchy. The pointwise centring in each variable justifies the iteration even for a nonproduct $f_*$.

From (2), $M_i^2\preceq (1-c_i)I+c_iJ_i$ with $c_i=1/(2b_i)$. Tensor the positive operator bounds, expand and use (4). It follows that
$$
 \eta^4\le\|M_Sg\|_2^2
 \le\prod_{i\in S}\left(1-c_i+\frac{c_i}{b_i-1}\right)
 \le\exp\left(-\tfrac5{12}\sum_{i\in S}1/b_i\right).              \tag{5}
$$
In particular $\sum_{i\in S}1/b_i\le W$ for a constant $W=W(\eta)\ge1$.

## 4. Finding a character

Choose a threshold $B_0$ large in terms of $W,\eta$. Split $S=D\sqcup R$ at $b_i\le B_0$ and $b_i>B_0$. The product order of $D$ is at most $B_0^{WB_0}$. On the two copies define $P_R$ as the product of the $P_i$ on $R$, leaving the two $D$ variables intact. Since the projections commute, (2) gives
$$
       \|(1-P_R)M_S\|_{\rm op}^2\le9\sum_{i\in R}b_i^{-2}
                                     \le 9W/B_0 .
$$
By adjoints the same is true with the factors reversed. Thus (3) implies $\|P_Rg\|_2\ge\eta^2/2$ for large enough $B_0$.

Embed the remaining coordinates into the additive group $G=\prod_{i\in R}\mathbb F_2^{d_i}$, with allowed set $P_*=\prod P_i$ of relative size $p\ge e^{-W}$. For a prefix $u$ on $D$ let $h_u$ equal $f_*(u,\cdot)$ on $P_*$ and zero elsewhere. The density $w(t)$ of the sum of two independent uniform elements of $P_*$ relative to the uniform law on $G$ is a product of the factors $1+1/b_i$ at zero and $1-1/b_i^2$ otherwise. In particular $w\ge e^{-2W}$. For each pair of prefixes,
$$
 \mathbb E_{x\in G} h_u(x)\overline{h_v(x+t)}
                    =p^2 w(t)(P_Rg)(u,v,t).
$$
Square in modulus, average over the independent prefixes $u,v$ and uniform $t$, and apply Parseval. With normalized Fourier coefficients,
$$
    \sum_{\xi}\left(\mathbb E_u|\widehat h_u(\xi)|^2\right)^2
                  \ge e^{-6W}\eta^4/4 .
$$
The sum before squaring the individual terms is at most one by Parseval. There is a frequency giving $\|\widehat h_\cdot(\xi)\|_2\ge e^{-3W}\eta^2/2$. Its restriction to $P_*$ is a sign $\chi$ as in (1). When $R$ is nonempty all the corresponding local frequencies are nonzero by centring. Consequently there is a prefix function $a$ with norm one, centred at each coordinate of $D$, such that the inner product of $f_*$ with $a\chi$ has modulus at least $e^{-3W}\eta^2/2$. Indeed take the normalized coefficient function on the prefixes, accounting for the factor $p$ when passing back to $P_*$.

On $P_i$ each nonconstant sign has mean $-1/b_i$. Its product on $R$ differs from its fully centred projection in squared norm by
$$
                  1-\prod_{i\in R}(1-b_i^{-2})\le W/B_0 .
$$
Choose $B_0$ large enough that the square root is at most $e^{-3W}\eta^2/4$. The scalar product with the original $f$ against $\zeta\,a\chi$ differs from the component scalar product by at most this amount, by orthogonality and $\|f\|_2\le1$. This proves §1. In particular the error in centring is estimated **before** paying for any individually named prefix cell.

## 5. Exact checks

[DATA] [Finite checker](check_binary_inverse.py) checks the two-copy laws on all ordered pairs at orders $7,15,31$, the action of $PDP$, the rational quadratic coefficients, and 512 local character triples per order (exhaustive at seven). At 36 seeded, separately centred integer matrices on two factors it checks the one- and two-coordinate contractions, full additive correlation Parseval with three prefixes, and the sum weights on the tail. These tests are separate from the uniform bounds above.
