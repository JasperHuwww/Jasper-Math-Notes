# A collision test allowing multiplicative subgroups of growing index

[PROOF, local draft, unrefereed] This strengthens the slope hypothesis of [affine products](affine-products.md) and [projected lines](projected-lines.md), and also gives a weaker requirement on the scalar assignments in [scalar extensions](scalar-extensions.md).

## 1. Statement

Use $K=\mathbb F_q$, $V=K^d$, $n=q^d$, with $q\to\infty$ and arbitrary $d\ge1$. Suppose $\Omega(n)$ letters of a partial Latin table each have $\Omega(n)$ cells on distinct scalar affine maps $x\mapsto a_s x+b_s$ in common coordinates on $V$. Let $p$ be the law of $a_s/a_t$ for independent uniform selected letters. A sufficient condition for $\Omega(n^3)$ ordered boxes on exactly seven vertices is
$$
                          p^{*j}(1)=o(q^{-3/4})                  \tag{1}
$$
for some fixed $j\ge1$. The left side is the collision probability of the products of $j$ independent slopes. It is nonincreasing in $j$, as is clear by multiplicative Fourier transform. This includes in particular any multiplicative subgroup of size $\omega(q^{3/4})$ with slope probabilities bounded by a constant times uniform on that subgroup. There is no requirement that any convolution be uniformly integrable on the full group. A fixed positive thinning preserves (1) by domination.

For the scalar extensions of group bases in [scalar extensions §1](scalar-extensions.md), bases passing the centred weighted test (10) there and having the indicated gap, or the integrable-return bases in [weighted scalar estimates](weighted-scalar.md), it suffices that
$$
                          p^{*j}(1)=o(q^{-1/2}).                 \tag{2}
$$
This second statement uses the scalar assignment law on the base, and the order of the resulting full table is $m q^d$. Section 4 supplies the change in the deterministic weighted-trace argument under (2).

## 2. Difference coordinates

In the notation of [scalar extensions §5](scalar-extensions.md) let $K_f$ be the averaged box on the two differences. This includes the case with a singleton base. For any nontrivial multiplicative character $\theta$, [weighted scalar estimates (2)](weighted-scalar.md) and Jensen give
$$
               \|P_\theta K_f\|_2^2\le\sqrt q/(q-1).
$$
For the trivial character the squared norm equals the uniform mean of the dilation correlations. When the matrix-twisted cut test $\Delta(f)$ tends to zero this is $o(1)$ by [linear cones](linear-cones.md) and (7) of the scalar note, using the transpose for the dilation as there. Now $W_0^2$ is the average dilation with law $p$. All its character eigenvalues $\widehat p(\theta)$ are nonnegative, being squared moduli. Thus
$$
 \|W_0^jK_f\|_2^2
  \le o(1)+\frac{\sqrt q}{q-1}\sum_\theta\widehat p(\theta)^j
  =o(1)+\sqrt q\,p^{*j}(1).
$$
Under (2) this gives $\|W_0 K_f\|_2=o(1)$ by spectral Hölder. Also the largest slope atom is $o(1)$, by the event of $2j$ identical draws. This proves the claimed extension for the indicated bases since (2) of the scalar note was used only for the difference coordinates and the largest atom.

## 3. Nonconstant frequencies in the affine problem

For (1) take the $2j$-th power without any trimming in [projected lines §2](projected-lines.md), using the same projected pencil maximum $\gamma$ also in dimension one. If it stays positive, [abelian steps §2](abelian-steps.md) applies, including the trivial internal additive group in dimension one. Suppose $\gamma=o(1)$. For any fixed nonzero linear functional $\ell$, each prescribed projected map of a single letter allows at most $q^{d-1}$ choices of its intercept, by distinctness of the vector maps. Thus a projected atom costs $O(1/q)$. This bound persists for either vertex map of a word by freezing all but one factor. Each projected pencil still has mass at most $\gamma$.

Let $\mu$ be the probability law of one of these projected $2j$-step affine maps. Its slope law is $p^{*j}$ and $\mu$ is symmetric. We again have $\mu^{*4}(1)=o(1/q)$. Indeed otherwise taking atoms $\ge c/(8q)$ as in [affine products §2](affine-products.md) yields $O_c(q)$ maps with energy $\Omega_c(q^3)$. Their slope quotient count is at most
$$
                 (8q/c)^4\,p^{*4j}(1)=o_c(q^{13/4}).
$$
Use [affine energy](affine-energy.md), thinning to at most $q$ maps as there if necessary. A pencil of positive probability contradicts $\gamma=o(1)$. This proof is uniform in the projection.

The scalar fourth trace at each nonzero orbit of frequencies is therefore bounded in modulus by
$$
            o(1)+O(q^{3/4}p^{*4j}(1))=o(1),
$$
since the four-word product has slope one with this probability and all nonexceptional sums cost $O(q^{3/4})$ by [affine lines §3](affine-lines.md). Thus the nonconstant-frequency operator norm tends to zero. Section 2 finishes the estimate, and the tag and collision arguments are unchanged.

The exponent $3/4$ here is from the elementary fourth moment only. More precisely the proof works under (2) together with $p^{*4j}(1)\max_{(A,B)\ne(0,0)}|\sum_{x\ne0}\chi(Ax+B/x)|=o(1)$. In this formulation the slope quotient count above is $o(q^{7/2})$, still sufficient for the pencil lemma.

## 4. Deterministic assignments also work under (2)

In fact the integrable-return argument of [weighted scalar estimates §§3–4](weighted-scalar.md) extends to (2) directly. For fixed $\epsilon>0$ truncate its $2l$-step trace to $N(w)\le A$ so that the tail costs less than $\epsilon^{2l}/2$. Write $b\ge1$ for a fixed integer with $2bl\ge j$. The sum of the $2b$-th powers of the absolute truncated character sums is bounded by
$$
          (q-1)A^{2b}\sum_h(p^{*bl}(h))^2
             =(q-1)A^{2b}p^{*2bl}(1)=o(\sqrt q).
$$
Hence only $o_\epsilon(\sqrt q)$ blocks have operator norm at least $\epsilon$. Every nontrivial one of them costs at most $\sqrt q/(q-1)$ by the single-character estimate on both rectangle inputs. Their **total** is $o_\epsilon(1)$ as required. Thus (2) suffices for arbitrary assignments with these bases too, in particular the fixed-exponent twisted bases. The enlargement here requires both the return input and the matrix-coefficient estimate.
