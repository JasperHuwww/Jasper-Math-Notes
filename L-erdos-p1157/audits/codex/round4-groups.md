# A1–A2. Product steps and the nilpotent colouring argument

Independent hand review on 2026-12-29 of [product steps](../../ramsey/product-steps.md) and [nilpotent palettes](../../ramsey/nilpotent-palettes.md). I found no gap in the stated implications in the versions reviewed. Two different starting hypotheses are essential. The direct products accept arbitrary fixed positive density. The nilpotent argument requires a fixed palette covering all but a sufficiently small fraction, depending on the class, palette and requested sizes. Both conclusions are uniform within the indicated families. No assertion here about priority or arbitrary finite groups.

## 1. Replacement, including the direction of the inequality

Write $Q$ for the four tests at $(xg^i,yg^{-j})$. Suppose a fixed step $t$ works with probability at least $\delta$. The good base points after the change $x=pt^{-1}$ are the set
$$
 D'=\bigcap_{i,j=0,1}\{(p,q):(pt^{i-1},qt^{-j})\in A_{ij}\}.
$$
If the four points $(ph^i,qh^{-j})$ lie in $D'$, select test $(i,j)$ at point $(i,j)$. The row choices are $pt^{-1},ph$ and the columns $q,qh^{-1}t^{-1}$. These are exactly the requested tests at step $th$, starting at $(pt^{-1},q)$. This substitution is a bijection on three independent uniform coordinates. A direct uncorrected translation at $p$ would generally leave the wrong order in the inverse. The argument bounds the count **before** replacement from below by a function of success **after** replacement.

For an outside multiplier on each side, write the step as $uhv$ with $h\in H$. On cosets $xu=x_0p$ and $yv^{-1}=y_0q$, the shifted pair becomes $(x_0phv,y_0qh^{-1}u^{-1})$. Thus all multipliers are absorbed into fixed tests. The outside data cannot be chosen after observing $p,q$. For conditional success of mean at least $\delta$, mass at least $\delta/2$ has conditional success at least $\delta/2$. Consequently each comparison costs only the fixed function $\Phi_c(\delta)=(\delta/2)c(\delta/2)$. Mixtures absolutely continuous with a uniformly integrable density transfer vanishing by truncation, provided the step remains independent of the uniform starts.

For the abelian input the four additive face tests at $(p+ih,q-jh)$ omit $s_{ij}$ for $p=-s_{10}-s_{11},q=s_{01}+s_{11},h=\sum s_{ij}$. Each triple has exactly $|G|$ preimages. The zero-step face-disjoint family has density at least $\delta$ in units of $|G|^3$. The version of [Tao, Corollary 1.14, p. 6](https://arxiv.org/pdf/math/0503572#page=6) with normalized face deletions suffices directly.

## 2. Arbitrarily many factors

In a coordinate of order at most $b$, a generator removed earlier from a distinct cyclic subgroup cannot belong to the current subgroup, since the current order is no larger. All the generators now removed still have their original masses. The identity only gains mass. In particular the current law majorizes $|H|U_H/|G_\ell|$. Selecting this component by an independent flag and otherwise using the residual law realizes the current law exactly. Map just the selected generators to one. The total mass removed at each original nonidentity element over all rounds is its initial mass, once.

For a fixed round condition on the flags and unselected steps. The selected subgroup product is abelian even if the underlying factors are nonabelian. Its original step is uniform. The new law is supported on that very subgroup. Fresh uniform starts remain uniform on the chosen cosets, independently of the flag experiment. This gives one comparison per round, including an empty selection. There is no cost involving the probability of simultaneous selection or the number of coordinates. At most $b$ rounds suffice. The same conditioning proves the claim with a separate outside table. At the end one must average the outside density over the fixed inner starting points and use the outside count only on the positive fraction with sufficient conditional density.

## 3. Large representation degree

In product-table coordinates $T_s(a,c)=(sc^{-1},a^{-1}s)$ is involutive. The first Cauchy step doubles the letter. At fixed letters the remaining two factors depend separately on $a,c$, so the box Cauchy inequality and Jensen give $|\mathcal R|^8\le\|W\Box k\|_2^2$. Direct composition gives
$$
 T_{s'}T_s(a,c)=(za,cw^{-1}zw),\qquad z=s's^{-1},\quad w=s.
$$
This verifies the order in both coordinates. Use the inverse left regular representation on the arguments of the two row variables and the right regular representation on the column arguments. Averaging the conjugated action over $w$ gives $\chi_\sigma(z)/d_\sigma$. The remaining average is central on the row type $\pi$, with scalar
$$
 \frac{E_z\,\overline{\chi_\pi(z)}\chi_\sigma(z)}{d_\pi d_\sigma}.
$$
Orthogonality gives zero off matching types and at most $D^{-2}$ except for the joint invariant component. Multiplicities do not enter this operator norm.

For fixed row difference $r$ the invariant component is the average autocorrelation of $c\mapsto k(a,c)k(ar,c)$. Hence its Fourier matrices are positive and the sum of their dimension-weighted traces is at most one. Every nontrivial eigenvalue is at most $1/D$. Plancherel bounds the nonconstant squared mass by $1/D$. The square of the constant term is bounded by the constant term itself, which averages to $U(k)$ over $r$. This proves (6).

In the positivity step the weak regularity increment is at least the squared cut tolerance, since the witnessing rectangle is in the new projection space and has normalized norm at most one. The starting partition has bounded complexity when $\delta$ is fixed. The three exceptional classes of parts cost at most $\delta/4+\delta/2+\delta/8$ in marked mass. Restrict both rows to a surviving part of measure $\alpha$. Each specified diagonal cell then has multiplicity proportional to $\alpha$, irrespective of its column. The two replacements together cost at most
$$
 2(\omega+\eta)+\alpha^2 b_0^4/4\le\alpha^2 b_0^4/2
$$
with the draft's choices. The remaining square is at least $\alpha^2 b_0^4$ by Jensen. The threshold on $D$ depends only on the original density parameter.

A nonidentity element of minimum operator distance $r<1/2$ in a faithful unitary image of a nonabelian simple group has pairwise commuting conjugates, since the commutator distance is at most $2r^2$. This contradicts simplicity. Compactness in each fixed dimension therefore bounds the order. The restriction of any nontrivial representation of a finite product to at least one factor is nontrivial. Thus all the large simple factors may be treated together. Choose their threshold at density $\delta/2$ before removing the small factors. On the final identity slice, averaging over starts leaves a fraction at least $\delta/2$ of sufficiently dense large-product tests. The backward losses are now a fixed finite number. This order of choices resolves the apparent circularity.

The identity step costs $1/n$. At any other step there are four distinct cells, two rows and two columns, and the two outside symbols coincide exactly for $g^2=1$. The upper span is seven. Exact seven needs the additional involution condition used in the draft. The link multiplication uses at most $\binom r{t-2}$ descriptions per output because a root is contained in every original block.

## 4. Nilpotent palettes

I checked [Bergelson–Leibman, Theorem 0.22, p. 5](https://people.math.osu.edu/bergelson.1/NilGPHJ.pdf#page=5) in the source. It allows a fixed infinite nilpotent group, a finite family of free-group words, ordered products on a nonempty common index set and a common left translate. Applying it on the fixed countably generated free nilpotent group squared is legitimate. In particular the theorem does not require the two sequences of increments in the two different coordinates to be algebraically independent.

For the fixed finite list of increments, the open cylinder cover of colourings has a finite subcover. Sample the generator images used by this finite set of translators *as well as* by the increments. For each fixed translator and index set, the fresh starts wash out all biases conditional on the homomorphism, and the evaluated generator products are independent uniform since their generator lists are disjoint and nonempty. The union bound therefore gives a fixed positive probability. Selecting a successful translator before identifying the distribution would be invalid. A hole at any one position has probability at most $\eta$ by the independent starts, so the union bound is sound.

The upper central series bound follows from the map $z\mapsto zaz^{-1}$ on $Z_j$, whose image is in $aZ_{j-1}$ with fibres at most the size of the centralizer. Iterating in subgroups preserves the class bound. The common centralizer after each step contains the previously chosen commuting subgroup. If this subgroup has fewer than $s$ elements, the prescribed initial size guarantees another element outside it. Prefix products of complete cosets and a remainder of length $r$ use at most $2b|A|+2r-1$ elements when $r>0$, and $(2b-1)|A|$ otherwise. The diagonal extraction of eventual equalities of words preserves all finite tests, including nonidentity and distinctness. It supplies a uniform finite word length without an effective numerical estimate.

Finally retain a single colour on a positive fraction of successful draws with distinct nonidentity generators. Projecting to $(x,y,g_1)$ retains a positive fraction of all triples. The two designated cells recover the triple with bounded multiplicity. For the two-row count a final incomplete cyclic coset creates just one extra symbol, removed with the last second-row cell at odd size. For the square count use $2t-1$ symbols and $2t$ input vertices. Independent extra cells use at most three new vertices each and cost only bounded multiplicity for fixed sizes. No connectedness follows from that augmentation.

## 5. Scope and finite check

[Finite checks](round4-finite.py) verified the pullback identities and the squared move on all 1,296 tuples in $S_3$, including 648 with noncommuting steps. The hand proof uses standard finite representation theory and the two external results above. I checked the statements used, not their proofs. No removal theorem for arbitrary moving sparse densities, measurable nilpotent recurrence, or density theorem for arbitrary nilpotent groups follows from this audit.

## 6. The asymmetric factor extension

I also checked the new [product steps §7](../../ramsey/product-steps.md). For $G=HK$, if $h_0k_0=g$, all representations are $(h_0z,z^{-1}k_0)$ for $z\in H\cap K$. Thus independent uniform draws on the subgroups give the correct uniform product, without normality. First evaluate the experiment with step $k$ alone. The starts lie in a pair of left cosets of $K$. Sum the success probabilities over the fixed palette **before** averaging over the cosets and choose one colour with a uniform lower bound on that average. For this single colour apply the §2 conditional comparison with $u=1,v=k$ and the replacement law on $H$ concentrated at the identity. Conditioning includes $k$ and the pair of $H$-cosets of the shifted starts. This gives a positive uniform lower bound with step $hk$. For $KH$ take $u=k,v=1$. The inverse convention for the step in the nilpotent application preserves uniformity. Each slot is uniform, so filling a proportion $\eta$ of holes costs at most $4\eta$ for a fixed colour. This extension preserves the fixed-palette statement. A density theorem on $K$ would need a separate input.
