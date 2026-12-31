# Tests on matrix spaces after changing the two input bases

[PROOF, provisional hand proof] Use [Latin tensor norms (1)](latin-tensor-norms.md) and its notation. The finite inequalities give sufficient conditions for the ordinary-octahedron input there. They allow complex changes of orthonormal bases, arbitrary phase choices on the actual cells, and errors measured on matrices before forming any products.

## 1. One projection on the input pair

For an operator $D$ on $\mathbb C^X\otimes\mathbb C^Y$ let
$$
      \mathcal R(D)_{xx',yy'}=D_{xy,x'y'} .
$$
This rearrangement preserves Hilbert-Schmidt inner products. Since $L=\mathcal R(WW^*)$, Schatten duality gives
$$
    |\operatorname{tr}(W^*DW)|\le (\nu n^5)^{1/4}
                       \|\mathcal R(D)\|_{4/3}.                    \tag{1}
$$
In particular let $P$ project onto a matrix space $\mathcal A$ of dimension $r$ in the input pair, and let $q=\operatorname{rank}\mathcal R(P)$. Then
$$
  \boxed{\quad {\|PW\|_F^2\over n^2}
       \le \nu^{1/4}{\|\mathcal R(P)\|_{4/3}\over n^{3/4}}
       \le \nu^{1/4}(r/n)^{1/2}(q/n)^{1/4}.\quad}                 \tag{2}
$$
Here $\|\mathcal R(P)\|_F=\sqrt r$. The rank $q$ is the least number of simple factors $D_i\otimes E_i$ needed to write $P$ as their sum. Changing either input by any unitary preserves all the singular values of $\mathcal R(P)$, since it acts by the corresponding unitary and conjugate on the two copies of that input.

For instance if $\mathcal A$ has an orthonormal basis of $r$ product vectors then $q\le r$. Thus even allowing the output coordinates of an approximant to be arbitrary, a constant captured energy forces $r\gg n\nu^{-1/3}$.

For all the tests here, an unrestricted array $S$ whose matrix slices lie in $\mathcal A$ gives a lower bound. If $\kappa=n^{-2}\sum_E|S|$ and $0<R=\|S\|_F/n$, choose phases in $T$ matching $S$ on $E$. Then
$$
                        \|PW\|_F^2/n^2\ge \kappa^2/R^2.            \tag{3}
$$
Alternatively, if a unit-modulus weighting of $E$ has total squared distance to the subspace at most $\rho^2|E|$, the lower bound is $(1-\rho^2)|E|/n^2$. No cancellation control on coordinates used to describe $\mathcal A$ is required.

## 2. Arbitrary product lists

Let $S=\sum_{i=1}^r u_i\otimes v_i\otimes z_i$ with $u_i,v_i$ unit and $z_i$ arbitrary. Define
$$
       B=n^{-2}\sum_i\|z_i\|^2,\qquad
       H=r^{-1}\sum_{i,j}|\langle u_i,u_j\rangle
                               \langle v_i,v_j\rangle|^2.
$$
For $r>0$ one has
$$
               \kappa^2\le B\sqrt H\,\nu^{1/4}(r/n)^{3/4}.         \tag{4}
$$
Indeed use $D=\sum_i p_i p_i^*$ where $p_i=u_i\otimes v_i$. Its Frobenius norm is $\sqrt{rH}$ and $\mathcal R(D)$ has rank at most $r$. Cauchy in $\langle T,S\rangle$ gives $\kappa^2n^4\le Bn^2\operatorname{tr}(W^*DW)$. Apply (1). Both $B$ and $H$ can grow for poorly conditioned decompositions.

## 3. Coupling internal coordinates

Take orthogonal blocks $X_i=A_i\otimes B_i$ inside the first input, $Y_i=B_i'\otimes C_i$ inside the second. They may leave leftovers. Use lower-case letters for dimensions. For any subspaces $D_i\le B_i\otimes B_i'$ of dimensions $\ell_i$, consider
$$
          \mathcal A=\bigoplus_i A_i\otimes D_i\otimes C_i,\qquad
          r=\sum_i a_i c_i\ell_i .
$$
Writing $\ell=\max_i\ell_i$, one gets
$$
       \boxed{\quad {\|PW\|_F^2\over n^2}
                     \le(\nu\,\ell\, r/n)^{1/4}.\quad}           \tag{5}
$$
In block bases the nonzero singular values of $\mathcal R(P)$ are the union over $i$ of those of $\mathcal R(P_{D_i})$ scaled by $\sqrt{a_i c_i}$. This follows by vectorizing the two outer identities, which have squared lengths $a_i,c_i$. Distinct blocks use orthogonal row and column supports. The inner realignment has squared Frobenius norm $\ell_i$ and rank at most $\min(b_i^2,(b_i')^2)\le b_i b_i'$. Hence
$$
 \begin{split}
 \|\mathcal R(P)\|_{4/3}^{4/3}
 &\le\sum_i(a_i c_i\ell_i)^{2/3}(b_i b_i')^{1/3}\\
 &\le \ell^{1/3}
       \left(\sum_i a_i b_i\right)^{1/3}
       \left(\sum_i b_i' c_i\right)^{1/3}
       \left(\sum_i a_i c_i\ell_i\right)^{1/3}
 \le (\ell n^2 r)^{1/3}.
 \end{split}
$$
Substitute in (2). The bound does not require bounded internal dimensions $b_i,b_i'$ or a bound on the matrix ranks of vectors in $D_i$.

With $b_i=b_i'$ and $D_i$ spanned by the identity, the matrices have arbitrary coefficients on the outer pair and a repeated diagonal on the inner pair. This includes an arbitrary map on the output of a direct sum of rectangular matrix multiplications, in arbitrary orthonormal input coordinates. With $a_i=c_i$ it includes any space obtained by separate left and right unitaries from the block matrix algebra
$$
                     \bigoplus_i\operatorname{Mat}_{a_i}(\mathbb C)
                                                   \otimes I_{b_i}.
$$
For exact inclusion of the actual weighted slices at density $\delta$, (5) gives $\nu\ge\delta^4 n/r$ when $\ell=1$. For a dense mark in a host whose weighted slices are included exactly, (3) gives $\nu\ge\delta^8 n/r$ by taking the host for $S$. At $r=O(n)$ both give the BES application. For partial orthogonal projections one can use (2) or (5) directly, without estimating errors in products. Compare [product space §§1–3](latin-product-space.md) for a different assumption allowing certain arbitrary invertible changes.

## 4. Sharp scale in the algebra dimension

For integers $b\ge m\ge2$ let $n=mb$ and construct a full Latin table with row $(i,u)$, column $(j,v)$ and symbol
$$
         (i+j,\ u+v+\xi_{ij})\in\mathbb Z_m\times\mathbb Z_b .
$$
Choose the $m^2$ offsets independently uniformly in $\mathbb Z_b$. Reflect the inner column coordinate. Every symbol matrix is then in the space of $m$ by $m$ blocks of circulant matrices of order $b$. The Fourier basis on the inner coordinate exhibits this space as $b$ copies of $\operatorname{Mat}_m$, of total dimension $r=m^2 b=mn$. Thus $\nu\ge1/m$ deterministically.

For the converse choose a first ordered rectangle and a second first row, independently uniformly, giving the $n^5$ trials for $\nu$. For initial base rows $i,i'$ and columns $j,j'$ and shift $d$ to the second first base row, the second base rectangle has rows $i+d,i'+d$ and columns $j-d,j'-d$. If $i\ne i'$, $j\ne j'$ and $d\notin\{0,i-i',i'-i\}$, all eight base cells are distinct. The failure probability of these conditions is at most $5/m$. Conditional on the base trial satisfying them, the last inner equation holds with probability $1/b$. Indeed the first three labels determine the second rectangle's two inner columns and remaining inner row, and its last offset is still uniform. Thus $\mathbb E\nu\le5/m+1/b$. Some instance has $\nu\le6/m$. This bounds the possible improvement in the dependence on $r/n$ in a uniform inequality for $\nu$. It says nothing about optimal four-set counts in those examples.

### 4.1. Exact optimum within the additive offset family

There is also a deterministic sharp case. For any offsets in this family the last equation is equality of the two rectangular differences of the offsets at the base rectangles. It is automatic for $i=i'$, $j=j'$ or $d=0$. Hence
$$
                          \nu\ge 1-(1-1/m)^3 .                    \tag{6}
$$
This strengthens the dimension-only lower bound within this family. At $b=m=p$ an odd prime take $\xi_{ij}=i^2j$ in $\mathbb F_p$. The second rectangular difference minus the first is $2d(i-i')(j-j')$. Its zeros are exactly the three events just listed, proving equality in (6). The same proof works with both cyclic groups replaced by the additive group of one finite field of odd characteristic. The characteristic restriction matters for this formula.
