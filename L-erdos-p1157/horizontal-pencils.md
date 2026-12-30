# Negative spectral pencils of the horizontal graph

[PROOF, provisional hand proof.] The graph calculation is independent of the analytic transfer in [horizontal squares](horizontal-squares.md). We improve the Hoffman bound there to
$$
          \lambda_p^\infty\ \le\
                \frac{1-1/(2+32p^8)}{p+1}.                        \tag{1}
$$
This is deliberately conservative. The reason for strictness is a cancellation in the third moment. For comparison see [quadratic planes](ramsey/quadratic-planes.md) for a different operator over the binary field.

## 1. Spectral decomposition and a small-plane estimate

Use the notation of horizontal squares §1, abbreviating $V=V_m$, $Z=\bigwedge^2 V$. Let $f$ be an indicator of a largest independent set, $x=\mathbb E f=\lambda_m$, $g=f-x$. Let $F$ be the orthogonal projection of $g$ to eigenvalue $-1/p$ for the horizontal walk including the zero step. All these functions are real. Put
$$
                u=\|F\|_2^2,\qquad w=\|g-F\|_2^2=x(1-x)-u.
$$
By the square of the frequency kernel in horizontal squares §7, the negative eigenspace used by $F$ occurs only on central characters $\xi$ of rank two. Write $F_\xi(r)$ for the corresponding normalized Fourier coefficient in $z$ (so reconstruction uses $e_p(\xi(z))$). It depends only on the two linear readings of $r$ in the support plane $L_\xi\le V^*$, the image of the associated alternating map. Other eigenvalues off this eigenspace have lower bound $-1/p^2$. Therefore
$$
                       px^2 \le u+w/p+pxp^{-m}.                    \tag{2}
$$

For a plane $L$ write $F[L]$ for the part with $L_\xi=L$, and $u_L=\|F[L]\|_2^2$. There are $p-1$ such central frequencies. Uniformly in $L$,
$$
       \|F[L]\|_\infty\le p\sqrt{p-1}\sqrt{u_L},
                      \qquad \max_L u_L=o(1).                      \tag{3}
$$
Indeed, project the group onto the chart with two coordinates given by a basis of $L$, including the corresponding one central coordinate. In each fibre $f$ has mean at most $\lambda_{m-2}$, by partition into left cosets of the horizontal group on the common kernel of the two coordinates. Since $x\to\lambda_p^\infty$, the conditional mean converges to $x$ in $L^2$, uniformly in the plane. The subspace giving $F[L]$ is measurable in this projection, proving the second assertion. The first is Cauchy over the frequencies and the $p^2$ possible readings of $r$.

## 2. A line and its pencil

For a projective line index $\ell$ (a one-dimensional subspace of $V^*$), put $F_\ell=\sum_{L\supset\ell}F[L]$. Choose $l$ spanning $\ell$, a vector $e$ with $l(e)=1$, and $H=\ker l$. Write $r=ae+X$ and $z=e\wedge Y+z_0$ with $X,Y\in H$ and $z_0\in\bigwedge^2 H$. The frequencies in the pencil are exactly the nonconstant $Y$ frequencies independent of $z_0$. Under a horizontal step to $be+X'$ the $Y$ coordinate becomes
$$
                       Y+aX'-bX.
$$

On this part of the central spectrum, at each $a$ take the mutually orthogonal subspaces of mean-zero functions of $Y-bX$, one for each $b$. On their direct sum the horizontal walk is transpose on the two scalar indices divided by $p$. Indeed, a summand at the new projected coordinate $b$ with parameter $c$ has argument $Y-bX+(a-c)X'$ and averages to zero unless $c=a$. The image of the entire pencil space under the walk lies in this sum by the same averaging, so the orthogonal complement is killed. Thus
$$
             F_\ell(a,X,Y)=\sum_{b\in\mathbb F_p} h_{ab}(Y-bX),
         \qquad h_{ab}=(d_{ab}-d_{ba})/2,                           \tag{4}
$$
where $d_{ab}(t)$ is the conditional mean of $f$ given $a,Y-bX=t$ minus the mean given $a$. In particular $h_{ab}=-h_{ba}$, each $h_{ab}$ is mean zero and bounded by one, and $\|F_\ell\|_\infty\le p$.

## 3. Vanishing third moment

For every fixed $\ell$, expand the cube in (4). The contributions with all three indices $b$ equal vanish **after averaging over $a$**, by antisymmetry. Terms with just two equal have zero expectation by pair independence of $Y-bX$ at distinct $b$. For distinct $b_1,b_2,b_3$ a contributing frequency triple must obey
$$
           \xi_1+\xi_2+\xi_3=0,\qquad
           b_1\xi_1+b_2\xi_2+b_3\xi_3=0
$$
in $H^*$. Hence the three nonzero frequencies are proportional. In the original central spectrum they all have the same support plane. For a single plane inside a pencil (4) retains antisymmetry after projecting each $h$ onto that one line of nonconstant frequencies in $H^*$. This gives the identity
$$
              \mathbb E F_\ell^3=\sum_{L\supset\ell}\mathbb E F[L]^3.
$$
On the other hand a contributing triple of rank-two central frequencies is either supported on one plane, or its planes have exactly one common line. Indeed disjoint planes give rank four on adding two frequencies, and for two distinct intersecting planes the sum has their common factor. Summing the pencil identities counts the single-plane terms $p+1$ times and the other terms once. Thus
$$
              \mathbb E F^3=\sum_L\mathbb E F[L]^3=o(1),             \tag{5}
$$
using (3) and $\sum u_L=u$.

## 4. A fourth moment bound

Set $U(r)=\sum_\xi |F_\xi(r)|^2$. Since each coefficient depends on at most two readings, $U\le p^2u$ and $\mathbb E U=u$. In $F^2$ the constant central frequency contributes at most $p^2u^2$ to the squared norm. At a rank-four frequency all representations are by two planes spanning its four-space, so there are at most $p^6$ ordered representations by choosing the first alternating form on that support. Cauchy and Parseval bound this contribution by $p^6\mathbb E U^2\le p^8 u^2$.

Let $\Pi_2$ retain rank-two central frequencies. Then
$$
             \Pi_2 F^2=\sum_\ell\Pi_2 F_\ell^2
                                    -p\sum_L \Pi_2 (F[L]^2).
$$
A rank-two frequency on the first sum occurs at most $p+1$ times, and in the second sum at most once. Apply Cauchy and use (3), (4) and $\sum_\ell\|F_\ell\|_2^2=(p+1)u$. The squared norm is at most
$$
                2p^2(p+1)^2u+2p^4(p-1)u^2 .
$$
No other ranks occur. These estimates give $\mathbb E F^4\le2p^8u$ for $p\ge3$ since $u\le1$.

## 5. The loss

If $\lambda_p^\infty=0$ there is nothing to show. Otherwise take a subsequential limit of $u,w$ and retain their names, with $x=\lambda_p^\infty\le1/(p+1)$. Since $g^2=(1-2x)g+x(1-x)$ in finite size with the corresponding finite $x$, (5) and Cauchy give in the limit
$$
     \tfrac12u\le (1-2x)u
          \le\sqrt w(\sqrt u+\sqrt{2p^8u})\le2p^4\sqrt{wu}.
$$
Hence $w\ge u/(16p^8)$ including $u=0$. Insert $w\ge x(1-x)/(1+16p^8)$ into (2) to get
$$
               (p+1)x\le 1-\frac{(1-1/p)(1-x)}{1+16p^8}.
$$
The numerator of the loss is at least $1/2$. This proves (1).

## 6. Exact third moment at three

For $p=3$ there is an extra identity. For every input in every dimension, the projection $F$ has
$$
                          \mathbb E F^3=0 .                         \tag{6}
$$
This uses no independence or maximality assumption. By the exact decomposition in §3 it suffices to check a single support plane. Only triples of three equal nonzero frequencies on that plane sum to zero. At a fixed such frequency we work on the two-dimensional quotient with symplectic determinant $[\, ,\,]$. The negative eigenspace is spanned by the columns
$$
             k_i(t)=3\,1_{t=i}-\chi([t,i]),
$$
where $\chi$ is the corresponding nontrivial character, since the normalized symplectic transform is an involution. Expand $\sum_t k_i(t)k_j(t)k_l(t)$ to obtain
$$
  27\,1_{i=j=l}-9\sum_{\rm cyc}1_{i=j}\chi([i,l])
      +3\sum_{\rm cyc}\chi([i,j+l])-9\,1_{i+j+l=0}.
$$
For all equal indices the terms cancel. With exactly two equal, say $i=j$, all three phases of the second cyclic sum are $\chi([i,l])$. With three distinct collinear indices the sum of indices vanishes and all three phases are one. Finally with three noncollinear indices the exponents are distinct since $[i,j+l]-[j,l+i]=-[j-i,l-i]$ in characteristic three. Thus the expression always vanishes. This proves (6).

In this case §5 therefore gives a finite bound on **every** independent fraction $x$,
$$
            4x\le 1+3^{1-m}-
                     \frac{(2/3)(1-x)}{1+16\cdot3^8}
$$
when $x\le1/4$. For larger finite $x$ use $w\ge(1-2x)^2u/(4\cdot3^8)$ in (2) with the finite step term retained.

[Finite checker](code/check_codex_horizontal_pencils.py). Over the three-dimensional ternary space with 729 group elements it compares the pencil expression to a direct integer walk projection in 56,862 evaluations and checks 84 cubic identities. The originally expected nonzero residual cube did not occur at three. The resulting formula above passes all 729 contractions. A separate order-125 example at five has nonzero unnormalized cube $-38700$ for the scaled projection. These tests are separate from the asymptotic argument at larger primes.
