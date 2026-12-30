# Independent Latin blocks without uniform relabellings

[PROOF, provisional] This applies [varying column model](varying-column-model.md). It uses the block moment comparison in [block moments §1](block-moments.md). The distribution of a matched column conditional on the internal row and letter may be highly nonuniform or have a deterministic factor.

**Other sufficient tests.** [Averaged matching Grams](averaged-matching-grams.md) allows block-specific partial Latin laws under a local Gram hypothesis on a base satisfying the diagonal cut test. [Diffuse blocks](diffuse-blocks.md) only needs a count on the quotient for uniformly integrable triple densities.

## 1. Statement

Use a Latin base $B$ of order $m\to\infty$ of either kind in [all scalar assignments §1](all-scalar-assignments.md). For now keep only the invariant set and unweighted gap in the second kind. Take $\log r=o(m^2)$. In each base cell of symbol $s$ and column $j$ independently draw a Latin table $L_{sj}$ of order $r$. The full letter in that block is $(s,L_{sj}(x,y))$.

Assume that for each fixed $\rho>0$ the individual internal tables have a common positive lower bound at density $\rho$ for their normalized ordered box count including repetitions, except on events of probability $o(1)$ averaged over the blocks. Also assume that for each internal letter $t$ the expected matching pullback is
$$
      M_{st}v(x)=\mathbb E_{L_{sj}} v(K_t^{sj}x)
$$
independent of $j$. No common law beyond these one-point marginals is required. On the internal rectangle put
$$
      V_s=\mathbb E_t (M_{st}\otimes M_{st}\otimes M_{st}^*
                                      \otimes M_{st}^*)\,S,         \tag{1}
$$
where $S$ exchanges the two row and two column coordinates in the argument. Equivalently, for a test on the target rectangle the new rows are sampled independently by the inverse matching kernels from the two old columns, and the new columns independently by the forward kernels from the two old rows, at common $t$.

Each of the following conditions suffices.

* $V_s$ is independent of $s$. In particular the blocks may be independent samples of **any one** law satisfying the internal count hypothesis, with no restriction on its support size.
* The $V_s$ have representation (1) of [letter-dependent tables](letter-dependent-tables.md), up to a remainder of mean norm $o(1)$. For bases of the second kind impose also the uniform integrability of returns there.
* A list of letter laws is first assigned to the base letters by a uniform permutation, with $\log r=o(m)$ in this case. Conditional on it draw the independent blocks as above. The hypothesis on exceptions is imposed on the list.

Then for every fixed $\kappa>0$, with probability tending to one **every** subset of density at least $\kappa$ in the full square has $\Omega((mr)^3)$ ordered boxes on exactly seven vertices. The same proof works for a fixed order of the list in the last case whenever the centred operator estimate of [permuted internal tables §2](permuted-internal-tables.md) holds with the $V_s$.

## 2. Row discrepancy

Fix an internal $x$ and base weights $|u(i)|\le 1$. The map
$$
    v\mapsto \mathbb E_j u(H_s^{-1}j)
                 \{v(j,K_t^{sj}x)-[M_{st}v(j,\cdot)](x)\}
$$
has output indices $s,t$ and input indices $j,y$. In the $s,j$ block it is $1/m$ times a centred permutation matrix with the weight $u(H_s^{-1}j)$, since $t\mapsto K_t^{sj}x$ is bijective. These blocks are independent. After scaling by $1/2$ apply [block moments (2)–(4)](block-moments.md) with dimension $mr$. At any fixed tolerance the probability of exceeding it in norm is at most $\exp(-c m^2+O(\log(mr)))$. Take a union bound over $r$ rows and $2^m$ sign vectors. By convexity the estimate holds for every $u$, simultaneously. For the subtracted part with mean-zero $u$, use
$$
  \mathbb E_{s,t}
  \left|\mathbb E_j u(H_s^{-1}j)[M_{st} v(j,\cdot)](x)\right|
    \le \mathbb E_{s,y}
          \left|\mathbb E_j u(H_s^{-1}j)v(j,y)\right| =o(1).
$$
Here $M_{st}$ is independent of $j$ and its row at $x$ averaged over $t$ is uniform. The last bound is base (Q), given by [all scalar assignments §2](all-scalar-assignments.md). This proves [varying column model (1)](varying-column-model.md) in probability.

## 3. The four-coordinate walk

Take the rectangle pullback on ordered pairs of full cells averaged over the common full letter $(s,t)$. On states with unequal base rows and unequal base columns delete moves that use any block twice among the four matched coordinates. Each row or column of this matrix loses total mass at most $4/m$. Indeed an equality between a row block and a column block fixes $s$, and distinctness within the two sides already holds. The state restriction is invariant and the repeated-block exclusion is reversible. On all other moves the four matching operators use independent samples, so their expected tensor at fixed $t$ is exactly the product in (1). In particular the reference walk on all states is
$$
                       \mathcal V=\mathbb E_s T_s\otimes V_s .      \tag{2}
$$

Here is the norm estimate for the difference after both restrictions. Telescope the four factors, replacing one by its expectation at a time. In each summand the designated factor is a permutation minus its expectation, and the three others use their prescribed random or deterministic contractions. Colour each base cell independently and uniformly with one of four colours. Keep transitions where the four block colours in order are $1,2,3,4$. The original summand is $4^4$ times the colour average. For fixed colours condition on all random blocks except those of the designated colour.

As in [block moments §2](block-moments.md), group the states on the two sides of the matrix by the base source and target of this one coordinate, exchanging roles for the inverse move when appropriate. For these two specified indices at most one base letter contributes. The block of the matrix then uses just one remaining random cell, different for every pair of indices. It is centred and has norm at most $2/m$. For the norm bound use the partial permutation of the other base indices at fixed $s$ and contraction before averaging in $t$. All internal factors for other colours are now fixed. This is precisely an independent mean-zero block matrix after conditioning. The moment comparison and Jensen in the colouring therefore give, for each fixed tolerance, the same exponential estimate as in §2 with dimension $(mr)^4$ and altered absolute constants. There is no assumption of independence of the various internal letters of any one block.

It follows that in pairings of uniformly bounded rectangle functions the replacement of the full walk by (2) costs $o(1)$ in probability, uniformly over the inputs. The omitted states have measure at most $2/m$ and the repeated transitions cost at most $4/m$ for each walk. We have not made an operator claim on the removed states.

## 4. The relative diagonal estimate

Take real bounded cell arrays $f,k$ of modulus at most one and $\Delta(f)\to0$. For $X=\Box f$, $Y=\Box k$, the independent pairing
$$
        \langle X,(\mathbb E_s T_s)\otimes (\mathbb E_a V_a)Y\rangle
$$
is $o(1)$ by [letter-dependent tables §2](letter-dependent-tables.md). This uses only the contraction of the internal operator and the mean estimate on $X$. For the first alternative this is exactly the desired pairing in (2). For the third, (1) is self-adjoint by the swap, so the permutation estimate applies.

For the second alternative the covariance transfer in the good-set case needs positivity of $\langle X,(T_s\otimes V_a)Y\rangle$ for arbitrary $s,a$. Fix the internal $t$. For each of the two full rows sample a target column and for each of the two full columns sample a target row according to (1), independently even when the source values agree. The two augmented row variables are independent with the same law, and likewise the two augmented columns. Thus the product of the four $f$ factors and the four switched $k$ factors has nonnegative mean by the ordinary box inequality on the augmented variables. Average in $t$. This verifies the only additional sign requirement of that proof. For group bases the weighted norm argument needs no positivity.

Consequently (2) pairs $X,Y$ to $o(1)$. The original full walk now does too by §3. Apply the box inequality at each **actual** letter $(s,t)$ and Hölder as in letter-dependent tables §2. This gives hypothesis 3 of varying column model. The number of internal count exceptions at each fixed density is negligible in probability by Markov. Fixing a sequence of tolerances tending to zero sufficiently slowly and the first slowly growing number of rational density thresholds gives deterministic good events of probability tending to one. Any sequence on these events satisfies that counting theorem. The base has $o(m^3)$ coincident-diagonal boxes by all scalar assignments §2. This proves §1.

## 5. Examples

1. Take any common law on isotopes of finite abelian groups of order $r$. The groups need not be the same and all three labellings may depend on the sampled table. The count input is [abelian steps §1](abelian-steps.md). This includes a uniform draw among arbitrary lists of output permutations with entirely nonuniform one-point marginals. A bounded list would be easy by retaining a popular table. For growing lists this argument uses no lower bound on the largest atom.
2. Take a fixed abelian group and commuting automorphisms $a_s$ assigned in any order. Start with $y-a_s x$ in letter $s$. Independently in every block change its row and column coordinates by independent permutations with arbitrary fixed laws common across blocks. Then $M_{st}$ is the original matching pullback composed on both sides with fixed contractions. Hence $V_s$ is the operator of [letter-dependent tables §3](letter-dependent-tables.md) with fixed tensor contractions on either side, as in the second alternative. There need not be a common output-preserving relabelling that works on a positive proportion of the base cells.
3. For an example with no near-uniform one-point marginal, split an even cyclic internal group into two equal classes by parity. Independently at each block relabel the symbol by a permutation preserving the parity classes, with any common distribution. At each fixed $x,t$ the matched column is confined to half of the internal alphabet. The conclusion still holds. The same holds for any number of preserved classes.

The proof does not give a deterministic count for arbitrary prescribed blocks. In particular replacing independent sampling by agreement of the marginal averages of an adversarial assignment has not been justified.
