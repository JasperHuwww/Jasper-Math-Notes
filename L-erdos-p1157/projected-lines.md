# Four edges for vector affine pieces with scalar slopes

[PROOF, local draft, unrefereed] Combine [affine products](affine-products.md) with the matrix phases of [scalar extensions](scalar-extensions.md). Here the letters can be arbitrary scalar affine maps and there is no given quotient table.

## 1. Statement

Take $n=q^d$ with $d\ge2$ arbitrary and $q\to\infty$ a prime power. Suppose an order-$n$ partial Latin table contains $\Omega(n)$ letters each agreeing on $\Omega(n)$ rows with maps
$$
                     y=a_s x+b_s,\qquad
       x,y,b_s\in V=\mathbb F_q^d,\qquad a_s\in\mathbb F_q^\times ,
$$
in one common pair of coordinates. Retain the pieces, and thin to distinct maps. Assume the distribution of slopes satisfies [affine products (1)](affine-products.md) at some fixed convolution length, with independent uniform selected letters. For instance this holds if each slope is used $O(q^{d-1})$ times. The condition persists after thinning by any fixed positive proportion, by domination. Define
$$
 \gamma=\max_{\substack{\ell:V\to\mathbb F_q\ {\rm linear},\ \ell\ne0\\
                          u,v\in\mathbb F_q}}
        \Pr_s\{\ell(b_s)+u a_s=v\}.
$$
There are $\Omega(n^3)$ ordered boxes on exactly seven vertices, uniformly in $d$. When $\gamma=o(1)$ the spectral argument in §2 works using [linear cones](linear-cones.md). On a subsequence where $\gamma$ stays positive a positive-density piece identifies with a subset of a group table of the form
$$
                   \mathbb F_q^{d-1}\rtimes\mathbb F_q^\times
$$
with scalar action. In that case [abelian steps §2](abelian-steps.md) gives the same order of count. These cases suffice by passing to a limit of the projected pencil maximum.

## 2. Projection of the nonconstant frequencies

Suppose $\gamma=o(1)$. Use the rectangles, operator $W$ and centre average $\Pi$ of [affine products](affine-products.md), now on $V$. Fix the same word length $2j$ and slope cutoff $A/q$. A retained word acts by
$$
              (x,y,u,v)\mapsto(h x+B,y/h+C,hu,v/h)
$$
with vector translations $B,C$. The retained operator is self-adjoint. For any one-dimensional linear projection $\ell\ne0$, its first-vertex word projects to the scalar affine map $t\mapsto ht+\ell(B)$, and likewise at the other vertex with reciprocal slope. This respects composition and inversion. The projected measure has slope masses at most $A/q$, hence also point masses at most $A/q$. Its mass at any prescribed pencil is at most $\gamma$, by freezing all but one letter in the alternating product of the projected maps. In particular we do not need projections of different letters to be distinct. The proof of [affine products (4)](affine-products.md) uses only an $O_A(1/q)$ upper atom bound and gives $o(1/q)$ uniformly in the projection.

For clarity fix an orbit of a nonzero frequency pair $(r,t)\in V^2$ under $(r,t)\mapsto(hr,t/h)$. Write its elements as $(z r,t/z)$ for $z\ne0$. At index $z$ use auxiliary coordinates $(zu,v/z)$. Under pullback these are carried to the coordinates at index $hz$. Thus the scalar fourth trace on this orbit, for four retained words with total scaling one, uses the sum
$$
              \sum_{z\ne0}\chi(z r^{\mathsf T}B'+t^{\mathsf T}C'/z)
$$
for the resulting translations. For $r\ne0$ the exceptional event $r^{\mathsf T}B'=0$ together with scaling one is a projected affine return of probability $o(1/q)$ by the preceding paragraph. For $r=0$ use the other projection. All other terms are bounded in modulus by $O(q^{3/4})$ and cost $O(Aq^{-1/4})$ in total. The trace argument and untrimming give $\|W(1-\Pi)\|=o(1)$.

For the difference coordinates use [scalar extensions §5](scalar-extensions.md) with the base a singleton, truncating the convolution density in the final Cauchy estimate or just bounding it by $A$ off a set of small mass. The nonnegative dilation correlations have vanishing uniform mean by (7) there, using [linear cones §§1–5](linear-cones.md) for arbitrary dimension. The diagonal tests and transpose tags now apply exactly as in that proof. The intercalate cost is $o(n^3)$ because fixing the two distinct rows determines opposite slopes if both opposite pairs repeat. The largest slope mass tends to zero by the convolution test.

## 3. A projected pencil

On a subsequence with $\gamma$ bounded below keep the positive fraction of letters realizing one pencil. Use a common vector basis with first coordinate $\ell$ and translate origins so that the retained equations read
$$
                  z=a_s r,\qquad Y=a_s X+B_s
$$
with $r,z\in\mathbb F_q$ and $X,Y,B_s\in\mathbb F_q^{d-1}$. Removing $r=0$ costs at most $n^2/q$ cells. In the group with product $(a,B)(r,X)=(ar,B+aX)$ we have
$$
                 (z,Y)=(a_s,B_s)(r,X).
$$
The letters $(a_s,B_s)$ are distinct by the thinning. This proves the asserted identification with a positive-density subtable, after the usual inversion or permutation of parts.

Partition the retained board by $(r,z)$, $r,z\ne0$. A positive fraction of the $(q-1)^2$ blocks have density bounded below. At fixed $(r,z)$ the slope is fixed, and the remaining labels $B_s=Y-a_sX$ are an abelian difference table after scaling one input. Each dense block has $\Omega((q^{d-1})^3)$ nontrivial boxes by the finite abelian square count in [neighbour octahedra §4](neighbour-octahedra.md). Summing gives $\Omega(q^{3d-1})$. In characteristic two these within-block boxes can be intercalates.

For the stronger conclusion use the abelian subgroups fixing the individual points of $\mathbb F_q^{d-1}$, as in [abelian steps §2](abelian-steps.md). They have order $q-1$, meet only at the identity and each has at most two elements squaring to the identity. Adding their counts yields $\Omega(n^3)$ boxes on exactly seven vertices.

## 4. A limitation of the projection step

The projected-pencil maximum must allow the functional to depend on the host. Even with each slope used exactly $q^{d-1}$ times, one can take every intercept on a fixed hyperplane, obtaining the entire group example in §3 on the nonzero first-coordinate part. The scalar projection then has deterministic zero intercept. With a fixed nonzero frequency in that dual direction, the resulting block before trimming has a constant vector in its scalar orbit, so the off-centre norm need not decay. This is a limitation of the analytic estimate. It does not show that the group example has few boxes.
