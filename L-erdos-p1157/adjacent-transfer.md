# Replacing steps for an adjacent-product equation

**Update, 2026-12-30.** [Universal adjacent §§1–2](universal-adjacent.md) now gives the absolute property (L) for every finite group by seven switches. The older constructions below remain separate sufficient arguments.

[PROOF, provisional hand proof] The positive-density square theorem (D) is a sufficient input for [four primes](four-primes.md). Here we replace it throughout the one-pivot application by a comparison for an equation involving two three-cell functions. The new comparison holds on every group of class at most two by [seven cycle](seven-cycle.md). The argument allows arbitrary tests at the four positions. Neither a splitting hypothesis on the group nor a bound on the number of ambient representations in a fixed degree is required.

## 1. The comparison

Use independent uniform $x,y$ in a finite group $G$. Independently choose $g$ of law $\mu$. Label the positions
$$
          A=(x,y),\quad B=(xg,yg),\quad D=(x,yg),\quad D'=(xg,y).
$$
The matching convention is $xy^{-1}$. On each position use a separate field $a,b,d,d'$ on $G^2$ taking values in a fixed separable metric space $K$. Write
$$
  L(g;x,y)= P(a(A),b(B),d(D)) + R(a(A),b(B),d'(D')),             \tag{1}
$$
where $P,R$ are fixed bounded uniformly continuous real functions of three arguments in $K$. We use the sum metric on products. Say a family has property (L) if along any sequence with the four uniform one-cell laws **uniformly tight** in $K$,
$$
            \mathbb E_{U_G}|L|=o(1)
                   \quad\Longrightarrow\quad
            \sup_\mu\mathbb E_\mu |L|=o(1).                      \tag{2}
$$
Only $g$ changes law. The supremum permits arbitrary fixed steps. Testing the identity step alone on the right suffices. For a prescribed $g_0$, evaluate (1) at $g=h g_0$, absorbing right multiplication by $g_0$ into exactly the shifted coordinates of the four fields. They still have the same individual laws. A uniform $h$ gives the left side, and $h=1$ gives the desired step. The property is sequential, so all multiples of the family parameters in an application are fixed before the limit.

Any family with (D) has (L). Indeed, a positive absolute value at the identity on a fixed positive mass persists when the four readings vary by at most a fixed tolerance. By tightness discard a small exceptional mass and partition the remaining joint readings at one cell into boundedly many bins of that diameter. Apply (D) to a bin inside the violating event. This argument also applies with finite $K$.

## 2. A comparison from the seven squares

All groups of class at most two have (L). Suppose the expectation at identity stays bounded below and the uniform expectation tends to zero. On a positive fraction of cells the absolute value at identity exceeds some fixed $\alpha>0$. Use tightness and uniform continuity to take one subset $E$ of density bounded below on which the first two fields are near two values $a_*,b_*$. In either term in (1), replacing the readings of the first two fields on $E$ by these values costs at most $\alpha/100$, **uniformly in the remaining input**. Write on all cells
$$
         U(z)=P(a_*,b_*,d(z)),\qquad V(z)=R(a_*,b_*,d'(z)).
$$
Thus $|U+V|\ge 0.98\alpha$ on $E$.

Use [seven cycle (1)–(2)](seven-cycle.md) with $E$. With probability bounded below the initial cell $D_0$ and all matched positions lie in $E$. For each of the seven edges use **both** orders of the two matched ends. Each order has the uniform law in §1. With probability tending to one all fourteen absolute values in (1) are at most $\alpha/100$. On the intersection, for each edge,
$$
      |U(D_i)+V(D_{i+1})|,\quad |U(D_{i+1})+V(D_i)|
                                      \le 3\alpha/100.
$$
Add the two expressions, then take the alternating sum around the circuit. This bounds $2|(U+V)(D_0)|$ by $42\alpha/100$, a contradiction. This step is why the two remaining readings need to occur in separate terms. There is no comparison proved here for a general four-variable function.

## 3. Conditioning and subgroup products

The conclusion of (2) also holds when one first draws outside parameters and conditional on them uses (1) on an arbitrary member of the family, with fields depending on those parameters. Only unconditional tightness of the four readings is required. The functions $P,R$ remain fixed. To prove this, if the new mean absolute value is bounded below, on an outside event of probability at least $\zeta>0$ its conditional value is bounded below too. Pick compact sets $K_j$ so that the unconditional probability of any reading outside $K_j$ is at most $\zeta\,2^{-2j-3}$ for $j\ge1$. With loss below $\zeta/2$ the conditional probabilities are all at most $2^{-j}$ by Markov. We can also require the original conditional mean absolute value to tend to zero. Selecting a deterministic outside value at each stage now contradicts (2). The same proof permits groups and fields of bounded order.

In particular, at one stage of a replacement let $g=u h v$ for fixed outside values $u,v$ and $h$ uniform in a subgroup $H$ with (L). Condition on the left cosets $x u=x_0 H,\ y u=y_0 H$ and write $x=x_0 p u^{-1},y=y_0 q u^{-1}$. The shifted inputs are $x_0 ph v,y_0 qh v$. This is precisely (1) on $H$, after composing the four separate fields with the indicated maps. Uniform independent starts in the original group give conditional independent uniform $p,q$. Thus $h$ can be changed to **any** law on $H$ independent of these inputs. At each step the unconditional single readings for the next comparison retain their uniform marginals.

It follows that any bounded product of independent uniform subgroup steps with (L) can be replaced by the identity. If the product law is uniform, this proves (L) for the group. The same holds for mixtures with uniformly integrable densities relative to uniform, since bounded tests of vanishing uniform absolute mean still vanish in that mixture. All subgroup families used must have the uniform assertion, as they do for a common class-two bound. Also (L) descends along quotients by pullback. To apply a sufficient hypothesis just on a bounded-index subgroup, restriction to its left cosets proves the **identity** comparison there since the cost of conditioning the step is bounded.

## 4. The four-prime reduction

Apply [four primes §§2–4](four-primes.md) with (L) throughout. We spell out the logical changes.

1. For a bounded series normal in the ambient group with abelian or bounded-order direct-product factors, assume uniform (L) for all nilpotent subgroups. With $N$ penultimate, induction gives (L) on $N$. Any intermediate group with abelian image modulo $N$ is $N U$ for a nilpotent minimal supplement $U$, as proved there. Independent uniform draws in $N,U$ give its uniform law. Thus §3 applies.
2. With a bounded-order direct-product top factor, peel generators of its cyclic subgroups in parallel as in [product steps §3](ramsey/product-steps.md), retaining uniform fibres. In each round the old selected law is uniform on a translate of the preimage of a product of cyclic subgroups. That subgroup has (L) by step 1. The new selected law lies in the same translate, so the conditional comparison in §3 applies. The step after all rounds is uniform on $N$. Compare to identity there. The number of rounds is bounded, so the argument is sequential with no need for a rate in (2).
3. The normal series of [four primes §3](four-primes.md) exists for the simultaneous image through any bounded degree $d$. For a nilpotent subgroup, its Sylow factors at primes above $d$ together give one abelian group. The remaining factors require only the finitely many prime-power comparisons. Thus (L) on all $p$-subgroups of the image for $p\le d$ suffices. Equivalently for the universal family use (L) on the finitely many sequences $T_r$ there because of quotient descent, the monomial representation argument and the fact that the models themselves belong to the family.

In particular at $d=7$ only $2,3,5,7$ occur. Even bounded products of subgroups of class at most two are now permitted for each prime independently. One may impose this on the Sylow subgroups of the original groups if it is **hereditary for their subgroups**. For example nilpotency class at most two is hereditary. Alternatively it suffices to have a bounded-index subgroup of class at most two in each of the four Sylow subgroups. Intersect with any subgroup and take images for quotients, retaining the bound on the index. The hypothesis need not hold on the same bounded-index subgroup of the whole group.

## 5. From tight fields to arbitrary full lifts

Let a sequence of full Latin lifts of $G$ have $p_L=o(1)$ as in [seven cycle §5](seven-cycle.md). If $G$ has (L) uniformly, then (9) there holds. There is a compactness issue because unconditional tightness for the **norm** topology is not automatic for the covariance coordinates.

Pass to a subsequence on which the mean squared norms of each fixed coordinate of $v,w$ in those bases converge. Write $c_j$ for the sum of the two limits at $j$, so $\sum c_j\le2$. Pick $k_n\to\infty$ slowly enough that the sum of absolute errors through $k_n$ tends to zero. Truncate both vectors to their first $k_n$ coordinates. The laws of the truncated pairs are uniformly tight in the Hilbert norm on the product of two unit balls in $\ell^2$. Indeed tails beyond $J$ have expected squared norm bounded by $\sum_{j>J} c_j+o(1)$, which tends uniformly to zero after including the finitely many initial finite-dimensional laws. Choose increasing cutoffs for which each tail norm is at most $2^{-h}$ off an exceptional set of mass $\epsilon 2^{-h}$. The intersection of these closed bounds in the two balls is compact by finite-dimensional approximation.

On the uniform square the four inner products in [seven cycle (10)](seven-cycle.md) after truncation still have sum tending to zero in absolute mean, since the total error is at most $4/\sqrt{k_n+1}$. Take (1) with these same truncated fields on all four positions and the two terms
$$
  P=\langle v_A,v_D\rangle+\langle w_B,w_D\rangle,\qquad
  R=\langle v_B,v_{D'}\rangle+\langle w_A,w_{D'}\rangle.
$$
Here $D=(x,yg)$ as in §1. These are bounded uniformly continuous functions on the stated product of balls. At identity their sum is twice the combined squared norm of the truncated vectors, so that mean tends to zero by (2). This eliminates the leading eigenvalues and proves (9) as in seven cycle §5. No approximation by truncated vectors was needed on any nonuniform step law.

Combining §4 and [quotient vectors §4](quotient-vectors.md) gives the one-pivot strict half gap and the two-colour cubic theorem for the family of all finite groups in which the four specified Sylow subgroups are of class at most two up to bounded index. The conclusion also follows under any of the sufficient (L) hypotheses in §4 on the joint image through degree seven. These are uniform assertions with constants allowed to depend on the index bounds. The four unrestricted (L) tests on $T_r$ remain open here.

## 6. Finite tests

[Checks](code/check_codex_adjacent_transfer.py) verified the alternating-sum equation for the two orders on 279936 arrays of two kinds of values and the four coordinate transformations of §3 on 32256 samples using a nonnormal subgroup of order eight in $S_4$. The tests use every element of each of the two left cosets, checking the absence of both omissions and duplicate samples. They do not address convergence or prove the unrestricted comparison (2).
