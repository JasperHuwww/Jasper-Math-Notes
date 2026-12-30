# A necessary negative quadratic form in every dense obstruction

**Update.** [Pattern compression](pattern-compression.md) gives a matching-by-matching cut identity on average and tensor consequences.

[PROOF, local draft] 2026-12-27. This refines [one-part counting](one-part-counting.md) and works **directly on partial Latin squares**. No completion or ambient host hypothesis enters the obstruction.

## 1. Operator and elementary identities

Let $\mathcal E\subset R\times C\times S$ have no repeated vertex pair, with each part of size $n$ (pad by isolated vertices). Put $F(a,c)=1$ if the row-column pair occurs and zero otherwise. Let $M_s$ be its row-column matching matrix of symbol $s$. Define on real $n$ by $n$ matrices
$$
A Z=\frac1n\sum_s M_s Z^t M_s,\qquad
B(Y,Z)=n\langle Y,A Z\rangle
=\sum_{(a,d,s),(b,c,s)\in\mathcal E}Y(a,c)Z(b,d).
$$
Counting measure is used. This is self-adjoint with norm at most one by the matching property or the triangle inequality. $B(F,F)$ counts the ordered boxes, including $|\mathcal E|$ trivial ones. If the hypergraph has no four edges on at most seven points, only trivial ones are present.

For a row set $X$ put $r=|X|$, $F_X=1_X F$,
$p(c)=r^{-1}\sum_{a\in X}F(a,c)$ and $P(a,c)=1_X(a)p(c)$. Then
$$
B(P,P)=\sum_s\left(\sum_{(a,d,s)\in\mathcal E,\ a\in X}p(d)\right)^2
 \ge \left(\frac{\sum F_X}{rn}\right)^4 r^2 n .
$$
For any $Z$ supported on $X$,
$$
|B(Z,P)|\le n\|Z\|_{\rm cut}.
$$
Indeed, fixing $s$ gives a test of $Z(a,c)$ against the product of the function $p(d)$ when $(a,d,s)$ exists (zero otherwise), and the indicator that $(b,c,s)$ exists for some $b\in X$. The two functions are in $[0,1]$ and both are well defined by linearity. Sum the layer-cake cut bounds over $s$. This is specific to the mixed term, and is not an estimate of $B(Z,Z)$.

## 2. A one-sided sufficient condition

Suppose along a sequence, for every sequence of real matrices $Z$ bounded by one, with column sums zero and $\|Z\|_{\rm cut}=o(n^2)$, one has
$$
\liminf n^{-3} B(Z,Z)\ge0. \tag{N}
$$
Then at every fixed positive density $B(F,F)=\Omega(n^3)$. This assertion applies to the partial squares themselves, i.e. (N) is tested on their actual matching matrices. It suffices that just one of the three orientations satisfy (N).

To prove the assertion, the sequential hypothesis gives a common increasing error modulus $\omega(t)\to0$ and errors $\eta_n\to0$ with $B(Z,Z)\ge -n^3(\omega(\|Z\|_{\rm cut}/n^2)+\eta_n)$ for all the indicated unit-bounded centred matrices. For instance at threshold $1/j$ choose decreasing cut tolerances $t_j\downarrow0$ and increasing $n_j$ so that the loss is at most $1/j$ whenever $n\ge n_j$ and the cut fraction is at most $t_j$. Use the step function taking value $1/j$ on $(t_{j+1},t_j]$, value one above $t_1$, and the error $1/\max\{j:n_j\le n\}$ for large $n$.

Apply the nested row partition construction of [one-part counting](one-part-counting.md) with $b=\kappa/2$ and $\delta=\kappa b^4/64$, choosing $\epsilon(m)$ so that
$$
2\epsilon(m)+\omega(\epsilon(m))\le (b^4/8)(\kappa/(4m))^2.
$$
On its selected part $X$ use the fine row average $P'$ masked to $X$, and put $Z=F_X-P'$. Then $Z$ has zero column sums, $\|Z\|_{\rm cut}\le\epsilon(m)n^2$, and the coarse average is $P$. Replacing $F_X$ by $P+Z$ in both slots costs at most $3r\|P'-P\|_1\le 3b^4r^2n/8$, by $|P+Z|\le2$ and at most $r$ partners per diagonal cell on the restricted rows. Expand $B(P+Z,P+Z)$, use the two bounds in §1 and apply (N) to the last term. For sufficiently large $n$, $\eta_n\le (b^4/8)(\kappa/(4M))^2$ where $M$ bounds $m$. The result is at least $3b^4r^2n/8$ after all losses. Nonnegativity gives $B(F,F)\ge B(F_X,F_X)$. This proves the claim.

Thus one only needs a **lower** bound on the centred quadratic form, even with no independent tests in the other slots. The hypothesis is sufficient, not necessary. It should not be assumed for every Latin table.

## 3. Quantified obstruction and spectral mass

More precisely fix $\kappa>0$ and an arbitrary decreasing positive function $\epsilon(m)$ satisfying $2\epsilon(m)\le(b^4/8)(\kappa/(4m))^2$. For every sufficiently large partial square of density at least $\kappa$ with $B(F,F)=o(n^3)$ the same construction (without (N)) gives $m\le M(\kappa,\epsilon)$, $r\ge\kappa n/(4m)$, and a residual $Z=F_X-P'$ with
$$
\|Z\|_{\rm cut}\le\epsilon(m)n^2,\qquad
 B(Z,Z)\le -\tfrac38 b^4 r^2 n.
$$
Indeed the whole count is eventually below $b^4 r^2 n/8$. The statement holds separately in all orientations for a hypothetical dense (7,4)-free sequence.

On matrices supported on $X$ use $A_X=(n/r)1_X A1_X$ with masks understood as projections. It has norm at most one by symmetry, nonnegative entries and row sums at most one. For $\alpha=3b^4/8$, the projection of $Z$ onto eigenvalues $\le-\alpha/2$ has squared norm at least $\alpha rn/2$, by the last inequality and $\|Z\|_2^2\le rn$. The negative sign matters. A large positive eigenvalue by itself says nothing about cancellation of the main term.

## 4. A limitation


Here is an unconditional counterexample to **universal** (N). Let $G=\mathbb Z/3\times\mathbb F_2^{2d}$, take $s=a+c$, and retain all triples with first symbol coordinate zero. This partial square has density $1/3$. For $a=(i,u), c=(j,v)$ put
$$
Z(a,c)=h(i+j)(-1)^{q(u+v)},\qquad
h(0)=0,\ h(1)=1,\ h(2)=-1,\qquad
q(w)=\sum_{t=1}^d w_t w_{d+t}.
$$
Column sums vanish by the sum of $h$. The sign matrix on the vector factor has orthogonal rows because $q$ has nondegenerate polar form. Its spectral norm is $2^d$, so the cut norm of $Z$ is at most $3n2^d=o(n^2)$. Every retained symbol applies $(a,c)\mapsto(s-c,s-a)$, negating the first-coordinate sum and preserving $u+v$. Thus $AZ=-Z/3$ and $B(Z,Z)=-2n^3/9$. Yet the supported row-column mask is independent of the vector factor and $Z$ vanishes on the mask. This highlights the extra force in §3: the negative test must be the **actual residual** on the rows selected from the same partial square. In this example refining rows by their first coordinate makes that residual identically zero.
