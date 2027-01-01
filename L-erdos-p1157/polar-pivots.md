# Testing an actual pivot by the two polar factors of a shadow

[PROOF, provisional hand proof] The measurement below uses a matching
on **one** label. It applies also when the number of proofs at a
punctured cube agrees with a dense prediction. We do not know that
the spectral hypotheses always hold.

## 1. Two different uses of the same matching

Let $T$ be partial Latin on three $n$-sets $X,Y,Z$, $n\ge3$. Write
$F,G,H$ for the $XY,XZ,YZ$ shadows, $M_z(x,y)=1_T(x,y,z)$ and
$f=(2F-1)/n$. Matrices have ordinary counting inner products and
$\|f\|_F=1$. Put
$$
 A b=\mathbb E_z M_z b^\top M_z,\qquad
 C V=\mathbb E_z M_z V M_z^\top .
$$
Both operators contract Frobenius, operator and nuclear norms. $A$
is self-adjoint on $XY$. $C$ takes $Y^2$ to $X^2$. Expanding its
fourth power gives
$$
 K=\|C\|_{S_4}^4=\mathbb E_{a,b,c,d}
       (\operatorname{tr} M_a M_b^\top M_c M_d^\top)^2
    =\mathcal N_T/n^4.                                             \tag{1}
$$
This is the ordinary ordered rectangle count. The fourth trace of
$A$ instead uses the transposed word, as in
[intercalate trace §1](intercalate-trace.md).

Put $d_z=|M_z|_1/n$, $\alpha=\mathbb E_z d_z^2$,
$p=\mathbb E_{x,y,z} F(x,y)G(x,z)H(y,z)$, and
$Q=\sum_{z,x,s,u,y}M_z(x,u)M_z(s,y)F(x,y)F(s,u)$, including repeats.
Then
$$
 -\langle f,A f\rangle=4p-\alpha-4Q/n^3.                           \tag{2}
$$
Both cross bits have integral $p$ on the ordered steps in $n^3$
units. Exactly $|T|$ steps repeat an arm. Every other double hit
has four distinct entries on at most seven physical letters and
each four-set accounts for at most twelve ordered choices.

## 2. A finite inequality

Write $f=U\Sigma V^\top$, $\Sigma=\operatorname{diag}(\sigma_j)$,
$R_X=U\Sigma U^\top,\ R_Y=V\Sigma V^\top$ and
$u=n^{-1/2}\operatorname{tr}\Sigma$. For $B_z=U^\top M_z V$ one has
$$
 \langle R_X,C R_Y\rangle+\langle f,A f\rangle
   =2\mathbb E_z\|\operatorname{Sym}(\sqrt\Sigma B_z\sqrt\Sigma)\|_F^2
   \ \ge\ 2\alpha/\operatorname{rank} f .                         \tag{3}
$$
Indeed the two terms are the squared norm and trace of the square
of the matrix inside the symmetrization, averaged over $z$.
Its trace is $\langle f,M_z\rangle=d_z$ since $F=1$ there.

On ordered *distinct* pairs let $P_X$ project off every sum of a
row and a column function and extend by zero on the diagonal.
Use $P_Y$ likewise. These are the projections of
[centred returns (3)](centred-returns.md). Put
$$
 \gamma=\|P_X C P_Y\|_{\rm op},\qquad
 \xi=\|f\|_{\rm op},\qquad \beta=1/4 .
$$
It suffices throughout to take the operator norm on real symmetric
matrices. We have
$$
 \boxed{\quad 4Q/n^3\ \ge\
  4p-\alpha+2\alpha/\operatorname{rank} f
             -u^2/2-\gamma(1-u^2)-O(\xi+n^{-1/2}).\quad}            \tag{4}
$$
For the verification $C$ separates diagonal from distinct pairs.
On the diagonal it is $F/n$, within operator norm $\xi/2$ of the
all-ones matrix divided by $2n$. Both diagonal vectors have
coordinate sum $\sqrt n\,u$ and squared length at least $u^2$.
Thus the diagonal pairing is $u^2/2+O(\xi)$.

For either symmetric factor $R$ the cost in Frobenius norm of
projecting its off-diagonal part by $P$ is
$O(\xi+n^{-1/2})$. In fact the vector of off-diagonal row sums
has length at most $\sqrt n\,\xi+1$. The map
$v\mapsto(v_i+v_j)_{i\ne j}$ has least singular value
$\sqrt{2(n-2)}$ and its adjoint on symmetric arrays is twice
the row-sum map. The antisymmetric summands are orthogonal already.
This proves the claim and (4) by contraction. The same projection
estimate holds after retaining arbitrary weights in $[0,1]$ on
the singular directions, without normalizing the remainder.

## 3. Spectral tails and real edges

Suppose the three shadows are cut-close to $1/2$. This includes
the case of density at least $1/2-o(1)$ and $o(n^3)$ four-sets
on at most seven letters, by [pivot loads (1)](pivot-loads.md)
in all orientations. Then $\xi=o(1)$ by the rectangle bound for
a bounded cut-small matrix. Also $\alpha=\beta+o(1)$,
$p=1/8+o(1)$ and the step load
$w(x,y)=\mathbb E_z G(x,z) H(y,z)$ is $\beta+o_{L^2}(1)$ by the
operator bound on either centered factor and the degree bounds on
the other. If $Q=o(n^3)$, then
$$
                         \|Af+\beta f\|_F=o(1).                   \tag{5}
$$
Indeed the equal-bit steps have mass
$\alpha-2p+2Q/n^3=o(1)$. Jensen gives
$\|Af+w\circ f\|_F^2\le4(\alpha-2p+2Q/n^3)$, where $\circ$ denotes
coordinatewise product. This argument also applies between two
different blocks with the same pivot fibre, as made explicit in
[polar fibres](polar-fibres.md).

For $0\le \rho_j\le\sigma_j$, use the corresponding $f_\rho$,
$R_{X,\rho}, R_{Y,\rho}$ and $u_\rho=n^{-1/2}\sum_j\rho_j$.
Cauchy in the two indices and the physical label gives
$$
 |\langle f_\rho,A f\rangle| \le
 \sqrt{\langle R_{X,\rho},C R_Y\rangle
                 \langle R_X,C R_{Y,\rho}\rangle}.
$$
Each factor is a sum of squares. Each is at most
$u_\rho u/2+\gamma\|\rho\|_2+O(\xi+n^{-1/2})$ by §2.
Take $\rho_j=(\sigma_j-2u/\sqrt n)_+$. Subtract the diagonal
term from $\beta\sum_j \rho_j\sigma_j$ using (5). This proves
$$
        \left(\frac1n\sum_j(\sqrt n\,\sigma_j-2u)_+^2\right)^{1/2}
                        \le 4\gamma+o(1).                         \tag{6}
$$
The estimate is on the *energy* in the tail and allows individual
outliers. At $\gamma=o(1)$ the sign matrix is within $o(1)$ in
Frobenius norm of a matrix of operator norm at most $2u/\sqrt n$.
Also $u^2\ge1/2-o(1)$ by (4), hence $\operatorname{rank} f\ge
(1/2-o(1))n$. If $u^2\to1/2$ then the empirical law of
$\sqrt n\,\sigma_j$ tends to equal atoms at $0,\sqrt2$ with
convergence of second moments. Indeed (6) gives the support and
uniform integrability of the squares, and the limit integrates
$t(\sqrt2-t)$ to zero.

With the cut hypotheses alone, a fixed violation of (6), or of
$1/4\le u^2/2+\gamma(1-u^2)+o(1)$, forces $\Omega(n^3)$ actual
four-sets at this pivot by the subsequence argument. Without the
cuts the finite estimate (4) still holds with its measured $p$ and
$\alpha$. No estimate of $\gamma$ from a small count is assumed.
