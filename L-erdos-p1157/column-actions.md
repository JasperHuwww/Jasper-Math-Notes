# Moving the columns of one internal Latin table

**Scope.** [Common pruning](common-pruning.md) removes the invariant good-set gap from the counting applications. [Partial profiles](partial-profiles.md) gives the corresponding partial-base hypotheses and normalization.

[PROOF, provisional, independent audit wanted] The step of averaging over the common internal letter can come **after** the weighted operator argument. This permits an arbitrary common internal Latin square, and even nontransitive permutation actions. Neither the order of this square nor the number of characters is charged for a commuting action.

## 1. Statement

Use the order-$m$ base $B$ of [separated weights §1](separated-weights.md), with good-set gap and doubled bounded discrepancy. Use **any** Latin square $L_0$ of order $r$, with internal letter matchings $K_t$. Choose a permutation $P_e$ of the internal column set $V$ for every base cell $e=(i,j)$, and use
$$
      L((i,x),(j,y))=(B(i,j), L_0(x,P_e^{-1}y)).
                                                                    \tag{1}
$$
Thus the forward matching in block $e$ is $P_e K_t$. On complex $L^2(V)$ in uniform probability suppose the pullbacks $D_e h=h\circ P_e$ have a common orthogonal block decomposition with block dimensions at most a fixed $b$. For instance every commuting family has such a decomposition with $b=1$. Fix orthonormal bases in the common blocks. For each within-block matrix entry $a(e)$ assume
$$
    \mathcal D(a-\mu\circ B)=o(1),\qquad \mu(s)=\mathbb E_i a(i,H_s i)
                                                                    \tag{2}
$$
uniformly over the entries and blocks. Here $\mathcal D$ is the three-vertex test of separated weights. Assume $L_0$ has dense box supersaturation in this orientation including repetitions, uniformly at every fixed positive density.

Then every fixed-density subset of (1) has $\Omega((mr)^3)$ ordered boxes on exactly seven vertices. There is no relative growth condition, and the same result holds for row permutations by transposition. Section 4 gives a different hypothesis permitting arbitrary $L_0$ without a count assumption.

## 2. Diagonal argument

At fixed $t$ identify each internal row with its column under $K_t$, on the source **and** target side of the rectangle. This is one common permutation on each row slot. In these coordinates the two forward moves are $P_e$ on their respective blocks and the backward moves are $P_e^{-1}$, so their pullbacks are $D_e$ and $D_e^*$. Distinct tensor products of four common blocks are orthogonal and map to distinct target products, up to the fixed swap. An entry within one product block uses four scalar weights in [separated weights (5)](separated-weights.md), with transpose conjugation for inverse moves.

Let $D_s^0=\mathbb E_i D_{(i,H_s i)}$. In the identified coordinates use the internal reference contraction
$$
     U^0=\mathbb E_s
       \big(D_s^0\otimes D_s^0\otimes (D_s^0)^*\otimes(D_s^0)^*\big)
           \,\Sigma
$$
where $\Sigma$ is the usual exchange of row and column slots. On the good set each operator entry differs from its reference entry times the base averaging projection by $o(1)$ in norm. The norm error on each whole product block is at most $b^4$ times the maximum entry error by the matrix row and column sums. Thus it is $o(1)$ on the direct sum. This estimate is independent of $t$. Undo the vertex identifications, then average the resulting contractions in $t$, obtaining $U$. In original coordinates this is the reference of [matching profiles §2](matching-profiles.md) with $M_{st}h=(D_s^0 h)\circ K_t$.

Consequently the good-set norm comparison holds with the base averaging projection times $U$. On unrestricted bounded test functions the discarded set costs $o(1)$, yielding matching profiles (2). The relative diagonal estimate follows from its §3. No property of $K_t$ other than common bijectivity was used here.

## 3. Row test

At a fixed internal row $x$, $w=K_t x$ is uniform when $t$ is uniform, and is independent of $s$. For the row test of [varying column model](varying-column-model.md) the square of the required bound is at most
$$
          \mathbb E_s
          \left\|\mathbb E_i u(i) D_{(i,H_s i)} v(H_s i,\cdot)
                                                    \right\|_2^2,  \tag{3}
$$
where $\mathbb E u=0$ and the inputs have modulus at most one. For each fixed within-block entry $a$, the operator on column functions
$$
       h\longmapsto
          \big(\mathbb E_i u(i)a(i,H_s i) h(H_s i)\big)_s
$$
has $L^2$ norm $o(1)$ uniformly, by the truncation in [letter profiles §3](letter-profiles.md). Indeed the first absolute moment on a unit input is at most $1/K+K(\mathcal D(a-\mu\circ B)+\theta)$, with $\theta$ the base (Q) error, and the sup norm is at most one. Hence each block has norm $o(1)$ with a factor at most $b$ and Parseval gives (3) equal to $o(1)$. The use of the **same** $P_e$ across all $t$ matters in (3).

Every block is an input relabelling of $L_0$. Apply varying column model. The number of base coincidences is negligible by the base gap, so the count is on exactly seven vertices.

## 4. Alternative for arbitrary internal squares

If the reference $U$ satisfies (3) of matching profiles, its §4 gives (H) on the full square irrespective of the internal count. One useful special case is an action fixing constants with all matrix entries on their orthogonal complement of discrepancy $o(1)$ **before** subtracting the profiles. Take zero profiles on this complement and the identity on constants. Then $U$ is projection onto constants.

For this special case we can vary the entire action, decomposition and the identifications **with** $t$. More precisely, start from actual Latin blocks, let $K_t^e$ be their matching permutations, and at each $t$ identify the common internal row and column sets separately with one set. Suppose in these coordinates the pullbacks of all $K_t^e$ admit the common block decomposition above for this $t$, taking the constants as a separate block. Require the uncentred $o(1)$ bounds on the other entries uniformly, allowing an exceptional $o(1)$ fraction of $t$. The norm proof of §2 works at each good $t$ and the constant projection is unchanged by undoing the identifications. The exceptions cost $o(1)$ by contraction. Thus (H) and the count follow. Only this diagonal argument is needed here, and (3) above is not asserted for varying actions.

For example with $V$ a finite abelian group and $P_e$ translation by $b(e)$, every $L_0$ works if $\sup_{\chi\ne1}\mathcal D(\chi(b))=o(1)$. For the twisted base one can set $V=\mathbb F_q$ and $b(i,j)=ij$ by the gap of [twisted translations](twisted-translations.md) and [letter profiles §4](letter-profiles.md). Thus even for arbitrary fixed input tables of order $q$ we get this deterministic construction. For arbitrary intermediate means as in letter profiles §6, the same translations of columns work whenever $L_0$ has the internal count bound. This includes arbitrary isotopes of additive tables, without requiring the labelling of the column group to respect that isotope.

## 5. A finite list of identifications

For the version of §§1–3 we may allow a bounded number of classes of internal letters, using different column actions $P_e^c$ in the different classes. Use any common bijections $K_t$ for which $t\mapsto K_t x$ has uniformly bounded multiplicity at each $x$, and require that the actual $P_e^c K_t$ form Latin tables with the uniform internal count bound. The diagonal comparison averages the per-class contractions, undoing the appropriate identifications at each $t$. In (3) the contribution of the letters in one class, with the original denominator, is at most the uniform expression for that class times the multiplicity bound. Summing a bounded number of classes proves the result. A separate common identification of the columns per class is absorbed into the bases of its common blocks.

The small-block assumption concerns the linear permutation actions. It is not a bound on the number of orbits. This proof gives no dimension-free statement for arbitrary noncommuting actions with unbounded irreducible degrees.
