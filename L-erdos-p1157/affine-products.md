# Longer affine products remove the short trace restriction

[PROOF, local draft, unrefereed] In [affine lines §7](affine-lines.md) the condition $M=o(q^{13/4})$ can be deleted. In particular this supplies a four-edge theorem for some slope sets of density tending to zero.

**Extension.** [Sparse slopes](sparse-slopes.md) gives a sufficient collision bound even for multiplicative subgroups of growing index. The extension to vector spaces also uses [abelian steps](abelian-steps.md) and [linear cones](linear-cones.md).

## 1. Hypothesis and conclusion

Keep the positive fraction of letters and the linear overlaps in [affine lines §1](affine-lines.md). Take the distinct selected lines with the **probability** law uniform on them, writing their number as $m\asymp q$. With independent letters put
$$
                 p(h)=\Pr(a_1/a_2=h).
$$
Suppose for some fixed $j\ge1$ that
$$
       \lim_{A\to\infty}\limsup_q
               \sum_{h:p^{*j}(h)>A/q} p^{*j}(h)=0 .             \tag{1}
$$
Then the same conclusion holds, namely $\Omega(q^3)$ ordered nontrivial boxes on exactly seven vertices. It is also enough for the positive powers in the last condition of [affine lines §7](affine-lines.md) to tend to zero in the order specified there, using the probability normalization. The arguments below use only subprobabilities after trimming.

In the latter variant write $\epsilon_j$ for the inner iterated limit in (1). For each fixed $j$ the largest atom of $p^{*j}$ is at least the $2j$-th power of any slope atom. Thus the largest slope atom is $o(1)$ in either version. This suffices for the intercalate loss $q\sum_a m_a^2=o(q^3)$. As in that note, a pencil of size $\Omega(q)$ gives the result. Hence suppose the largest pencil is $o(q)$.

## 2. Composite maps and positive spectral powers

Use probability normalization also for $W$ of the affine note. Its $2j$-th power averages the pullbacks of
$$
        (x,y,u,v)\mapsto (h x+B,\ y/h+C,\ hu,\ v/h),             \tag{2}
$$
where each of the two vertex maps is a product of the original lines and their inverses in alternating order. The slope $h$ has law $p^{*j}$. Reversing the word inverts the transformation. Discard the words with $p^{*j}(h)>A/q$. The surviving operator $V$ is still self-adjoint by symmetry of the slope law and differs from $W^{2j}$ in norm by at most the discarded probability. For each fixed $j,A$ we prove
$$
                        \|V(1-\Pi)\|_{\rm op}=o(1).              \tag{3}
$$

For either vertex map in (2) its surviving distribution $\mu$ has mass at most one, is symmetric under inversion and has
$$
     \|\mu\|_\infty\le1/m,\qquad
                  \max_a\sum_{\pi L=a}\mu(L)\le A/q .
$$
For the first bound freeze all but the first letter. The alternating product is injective in this letter. Each product pencil, i.e. the event that the vertex map sends a prescribed point to a prescribed point, has probability $o(1)$ uniformly, for the same reason. With the other letters fixed it requires the original line to send one specified point to another, even for an inverse factor. Trimming can only reduce the probability.

We claim
$$
                              \mu^{*4}(1)=o(1/q) .                \tag{4}
$$
If the left side were at least $c/q$, discard all atoms lighter than $c/(8q)$ in every position. Each discarded position costs at most $c/(8q)$ because the other three factors determine it. The remaining support $X$ has $O_c(q)$ elements, bounded slope multiplicities and affine energy $\Omega_c(q^3)$, by the upper atom bound and inversion symmetry. The proof of [affine energy](affine-energy.md) applies with $O_c(q)$ in place of $q$ for the number of maps. Equivalently, if $|X|>q$, sample $q$ of its elements. Each energy tuple uses at most four distinct elements so has a probability bounded below of surviving. There is a subset of size at most $q$ with the same order of energy and with bounded slope multiplicities. That lemma gives a pencil of $\Omega_c(q)$ elements, of mass bounded below because of the lower atom cutoff. This contradicts the preceding uniform $o(1)$ and proves (4).

## 3. Fourth traces of the trimmed operator

Use the frequency coordinates of [affine lines §3](affine-lines.md). On a block $rt=k\ne0$, a map (2) moves frequency $(r,t)$ to $(hr,t/h)$ with multiplier $\chi(rB+t C)$. The auxiliary variables $(ru,tv)$ are carried unchanged in the corresponding coordinates. On the first axis use $(ru,v/r)$ and on the second $(tv,u/t)$, again unchanged. Thus we need only the scalar matrices on the nonzero frequency indices. They are self-adjoint.

The fourth trace of such a matrix is the integral over four independent retained words of the trace for their composed transformation. It vanishes unless the product slope is one, an event of mass at most $A/q$ by freezing the other three words. When it is one, write $B',C'$ for the two resulting translations. In a block with $k\ne0$ the trace is
$$
                         \sum_{r\ne0}\chi(rB'+k C'/r).
$$
On an axis it is the ordinary nonzero-frequency sum for its translation. Unless the relevant translation vanishes (use $B'$ in the nonzero-product case), the trace is $O(q^{3/4})$ by the elementary fourth moment in the affine note. The exceptional contribution is at most $q\mu^{*4}(1)=o(1)$ by (4) for that vertex. Hence every scalar fourth trace is $o(1)+O(Aq^{-1/4})$ uniformly in the block. This proves (3). The multiplicity of the auxiliary copy is irrelevant to the operator norm.

For fixed $j$, let $q$ and then $A$ tend to infinity. Self-adjointness gives $\limsup\|W(1-\Pi)\|\le\epsilon_j^{1/(2j)}$. Under either hypothesis the bound can be made arbitrarily small. For the zero frequencies use [affine lines §§4,7](affine-lines.md) with the same slope hypothesis. This finishes the proof.

## 4. A sparse example

Let $r=\lceil q^\alpha\rceil$ with fixed $0<\alpha<3/4$. There are choices of $r$ distinct slopes such that using $\lfloor q/r\rfloor$ lines of each slope satisfies (1). These examples need not satisfy the short restriction of [affine lines §7](affine-lines.md).

Indeed sample $r$ independent uniform nonzero slopes, initially allowing repetition. For a fixed integer $j$ with $\alpha(2j)>1$, the expected squared norm of $p^{*j}$ is the probability that a product of $2j$ samples from this list equals a second independent product of $2j$ samples, averaged over the list. With any index used exactly once the conditional probability is $1/(q-1)$ by deferred exposure. Otherwise there are at most $2j$ distinct indices, at cost $O_j(r^{-2j})$. The expected squared norm is $O(1/q)$. With positive probability the same bound holds and there are at least $r/2$ distinct slopes (the expected number of equal index pairs at distinct positions is $O(r^2/q)$). Keep one occurrence per distinct slope. The resulting probabilities are dominated by twice the old ones, so the fixed convolution bound persists. This proves the assertion with between $r/2$ and $r$ slopes. To have exactly $r$ distinct slopes, start with $2r$ samples and keep $r$ distinct values, with the same estimates.

For example at $\alpha<3/8$ the fourth tuple count satisfies $M\ge(\sum_a m_a^2)^2\gg q^4/r^2\gg q^{13/4}$. The theorem genuinely allows a sparse set of slopes. To realize dense pieces, use arbitrary distinct intercepts at each selected slope. There are $m q$ incidences of the $m\sim q$ lines with points. The sum of squared point degrees is at most $m q+m(m-1)$ since any two lines meet at most once. Thus at least a constant times $q^2$ points are covered. Assign each covered point to one incident line. This gives a partial Latin table. Retain the lines of degree at least a sufficiently small fixed multiple of $q$. A positive fraction of lines remains, so their probability law is dominated by a constant times the old one and the fixed convolution test persists. The same thinning works for every fixed positive-density subset.
