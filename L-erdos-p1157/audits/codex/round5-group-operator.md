# A dimension-free estimate for the mixed product on group tables

**Update.** The [full matching argument](round5-transport.md) gives the sharper \(6\alpha_X+2\sqrt{2\beta}\) bound on the squared norm and extends beyond groups. The independent computation below is kept as a cross-check on handedness.

**New local deduction during the audit.** In [averaged flips §3, (5)](../../ramsey/averaged-flips.md) one can use \(4e^{1/4}\) in place of \(6e^{1/5}\) under the same two incident-shadow and one flip hypotheses. More precisely, the square of the norm is at most \(10\alpha+2\sqrt{2\beta}\). The proof below needs no small-degree trace estimate or degree cutoff. This is a finite estimate for the signed operator. It gives no explicit absolute density threshold for the group theorem, whose two-colour input is separate.

## 1. Conventions

Let \(L\) be a finite group, \(u,y\) a row and column, \(s=uy\), and \(F(u,y)\in\{0,1\}\). Write \(f=2F-1\), \(H(y,s)=F(sy^{-1},y)\), \(G(u,s)=F(u,u^{-1}s)\). All averages and base-space \(L^2\) norms are uniform. Put

\[
 \alpha=\max(\|H-1/2\|_{\rm op},\|G-1/2\|_{\rm op}),\qquad
 \beta=\mathbb E_{s,y,z} H(y,s)H(z,s)
          |f(sz^{-1},y)+f(sy^{-1},z)|,\qquad e=\alpha+\beta .
\]

In fact only the \(H\) norm enters this orientation. Take an irreducible unitary representation \(\pi\) of dimension \(r\). From row fields to column fields set

\[
 T(y,u)=\pi(u)\pi(y),\qquad D(y,u)=f(u,y)T(y,u),\qquad R=(T+D)/2.
\]

Each kernel acts by averaging over its input. Adjoint order matters throughout.

## 2. The mixed product

**Claim.** \(\|DT^*\|_{\rm op}\le 2\|H-1/2\|_{\rm op}\) for every \(r\).

For a column field \(a\), define a linear map on matrices with the ordinary unnormalized Hilbert–Schmidt norm,

\[
 W_a(M)=\mathbb E_z\,\pi(z)^*M a(z).
\]

Write \(E_{ij}\) for the matrix units. Bessel on the orthonormal family \(\sqrt r\,\pi_{ik}\) gives

\[
 \|W_a\|_{\rm HS}^2
 =\sum_{i,j}\|W_a(E_{ij})\|^2
 =\sum_{i,j,k}\left|\mathbb E_z\overline{\pi_{ik}(z)}a_j(z)\right|^2
 \le r^{-1}\|a\|_2^2 .
\]

For a fixed output \(y\) change \(u\) to \(s=uy\), so \(u=sy^{-1}\). The matrix in the product equals

\[
 \pi(uy)\pi(uz)^*=\pi(s)\pi(z)^*\pi(y)\pi(s)^* .
\]

In particular there is no exchange of \(y\) and \(z^{-1}\). Define maps \(B_s\) and \(C_y\) on the same matrix space by

\[
 B_s(M)=\pi(s)W_a(M\pi(s)^*),\qquad
 C_y=\mathbb E_s (2H(y,s)-1)B_s.
\]

Left multiplication on the output and right multiplication on the argument are unitary in their respective norms. Thus \(\|B_s\|_{\rm HS}=\|W_a\|_{\rm HS}\). The entire input \(B_s\) is independent of \(y\). Applying the scalar operator on each coordinate of the Hilbert space of maps gives

\[
  \mathbb E_y\|C_y\|_{\rm HS}^2
     \le 4\|H-1/2\|_{\rm op}^2\,\|W_a\|_{\rm HS}^2 .
\]

Now \(DT^*a(y)=C_y(\pi(y))\). Evaluation costs \(\|\pi(y)\|_{\rm HS}=\sqrt r\), canceling exactly the Bessel gain. This proves the claim without any dependence on dimension or on the number of irreducibles.

## 3. Averaging the active matching

For completeness this is a direct check of the needed version of [averaged flips §1](../../ramsey/averaged-flips.md). Let \(M_s b(y)=H(y,s)\pi(s)b(sy^{-1})\) with no averaging factor, and \(P_s=M_s M_s^*\), multiplication by \(H(\cdot,s)\). Then \(\mathbb E_s M_s=R\). For \(J=T,D\) put \(L_J=\mathbb E_s P_s J M_s^*\). For unit fields \(a,b\),

\[
 \mathbb E_s\|J^*(P_s-1/2)a\|_2^2\le\alpha^2,\qquad
 \mathbb E_s\|M_s^*b\|_2^2\le1.
\]

The first follows at each \(u\) by applying the scalar shadow estimate to the field \(J(y,u)^*a(y)\) in \(y\), fixed before \(s\) varies. Therefore \(\|L_J-JR^*/2\|\le\alpha\).

On columns \(y,z\) the unsigned matrix of the active product, apart from two indicators, is \(\pi(sz^{-1}y)\pi(s)^*\). Its reversed block is its adjoint. Hence \(L_T=L_T^*\) and \(\|L_D+L_D^*\|\le\sqrt{2\beta}\), the latter by scalar Hilbert–Schmidt domination of the block norm error, bounded by two and of mean at most \(\beta\). For \(A=DR^*, B=TR^*\) this yields

\[
 \|A+A^*\|\le4\alpha+2\sqrt{2\beta},\qquad
 \|B-B^*\|\le4\alpha .
\]

Since \(A+B=2RR^*\) is self-adjoint, \(\|A\|\le4\alpha+\sqrt{2\beta}\). Using §2,

\[
 \boxed{\quad\|D\|^2=\|2DR^*-DT^*\|\le10\alpha+2\sqrt{2\beta}.\quad}
\]

For \(0\le e\le1\) this gives \(\|D\|\le\sqrt{10+2\sqrt2}\,e^{1/4}<4e^{1/4}\) when \(e>0\), with zero at \(e=0\). For \(e>1\) use the trivial contraction. Decompose the right regular representation \(R_s h(t)=h(ts)\) orthogonally into irreducibles, and restore the fixed output inversion to obtain \(h(x^{-1}s)\). The direct-sum norm takes a maximum. Consequently

\[
 \left|\mathbb E_{u,y,x} f(u,y)h(u,x^{-1}uy)\overline{k(x,y)}\right|
 \le \sqrt{10\alpha+2\sqrt{2\beta}}\ \|h\|_2\|k\|_2 .
\]

This direct argument applies to full group tables with an arbitrary mark, including empty lines. The change to \(s=uy\) and the orthogonality of matrix coefficients are essential for the estimate proved here. No analogous estimate for an arbitrary Latin host is asserted.
