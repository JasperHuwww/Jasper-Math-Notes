# A single unweighted matching test on a partial base

[PROOF, provisional, independent audit wanted] No embedding in a complete Latin base is needed. The test allows variable matching sizes. The normalization is always by the full part sizes.

## 1. Statement

Let $B$ be an arbitrary partial Latin square with parts of size $m\to\infty$ and partial matchings $H_s$ of normalized sizes $d_s$. Use the four-coordinate move $\tau_s$ of [separated weights](separated-weights.md), defined when all its inputs are in the appropriate domains. In the following test the integrand is zero if either move is undefined. Assume
$$
 \eta=\sup_{|U|,|V|\le1}\left|
 \mathbb E_{s,z,z'}U(z,z')V(\tau_s z,\tau_s z')-
       (\mathbb E_s d_s^8)\,\mathbb E U\,\mathbb E V
                           \right|=o(1).                           \tag{1}
$$
This compares eight simultaneous **individual** matched vertices with independent tuples. The two tuples $z,z'$ are independent unconditionally. Write
$$
    \mathcal D(a)=\sup_{|u|,|v|,|w|\le1}
       m^{-2}\left|\sum_{e=(i,j)\ {\rm occupied}}
                      a(e)u(i)v(j)w(B(e))\right|.
$$

With this convention the counting conclusions of the following notes hold, on the full internal blocks over the occupied base cells only.

* [Letter profiles §1](letter-profiles.md), including arbitrary additive translations satisfying the single-edge test (1) there.
* [Column actions §§1,4,5](column-actions.md), with its matrix entry tests. For the uncentred variant in §4 there, take zero profiles on the complement of the constants.
* [Matching profiles §§1–3](matching-profiles.md), with its quantitative errors and the $\theta$ defined in §2 below. Its §4 also works with the modified reference specified in §3 below.

Specifically, any mark of at least $\kappa (mr)^2$ of the actual cells gives $\Omega((mr)^3)$ ordered boxes on exactly seven vertices. There is no lower bound on each individual $d_s$. When normalizing the profiles by their matching size take the empirical mean over the matching, choosing any value of modulus at most one at $d_s=0$.

## 2. Weighted estimates

For a single matched coordinate put $c_s=\mathbb E_i u(i)v(H_s i)$ with zero extension, $c=\mathbb E u\,\mathbb E v$. By (1),
$$
      \mathbb E_s d_s^6 |c_s-d_s c|^2\le4\eta .
$$
Use two forward slots and put constants on the remaining six. Expand the centred product, using one slot or no slots for the linear and constant terms. Therefore $\theta=\sup_{u,v}\mathbb E_s|c_s-d_s c|=o(1)$ for unit-bounded inputs, by discarding $d_s$ below a small cutoff at a cost of twice the cutoff. Likewise for unit-bounded $F,G$ on four coordinates,
$$
  \mathbb E_s\left|\mathbb E_z F(z)G(\tau_s z)
                   - d_s^4\mathbb E F\,\mathbb E G\right|^2\le4\eta .
                                                                    \tag{2}
$$
Here no extra factor $d_s$ is needed.

Formula (2) of separated weights still holds with the present $\eta$ and $\mathcal D$. At a fixed $s$ insert the domain indicators in the product being tested. The box of the moved test is then zero unless both complete tuples are in the domains, since the four arguments of the box use each of their coordinates. The independent main term is multiplied by $\mathbb E_s d_s^8\le1$. In the head-head term the averaged product on the other coordinates is bounded by one by partial injectivity. Thus the same proof works. Telescoping the four weights into letter profiles and using (2) above gives, in bounded pairings, the constant projection times
$$
                      \mathbb E_s d_s^4\prod_\nu\mu_\nu(s)          \tag{3}
$$
for the four slotted profiles. As above, each unrestricted mean in (2) is on the full tuple space. When an extra letter weight is used include it inside (3).

For simultaneous operator bounds in letter profiles and column actions apply [common pruning](common-pruning.md) to all entry errors, dominated by the unweighted partial matching average plus the constant kernel. Its marginal densities are at most two and (2) gives the upper discrepancy (1) of that note. Thus one may first restrict the base rectangle spaces on both sides, use the direct sum comparison in norm, then restore the omitted states only in bounded pairings. No invariance under the individual partial moves is used.

## 3. Modified reference and row estimates

The internal reference in each case includes $d_s^4$ **inside** the average over $s,t$ before the fixed coordinate swap. It is still a contraction, being an average of contractions with weights at most one. For example, with uniform one-point transitions it is projection onto constants times $\mathbb E_s d_s^4$. Thus the relative diagonal argument is unchanged. For the alternative (H) hypothesis on the reference, matching profiles §4 works with this operator. Its consequence for the actual counting argument follows by the same box Cauchy inequalities with zero extension at undefined moves. More explicitly, on the full grid put $h_f=\Box f$ as in [one-step signs](one-step-signs.md). For $b(f)\to0$ we have $\|W h_f\|_2=o(1)$, so $\langle h_f,W h_k\rangle=o(1)$ by self-adjointness. This is the average box fourth power needed to bound a diagonal-slot pairing with the other inputs arbitrary. Thus [one part counting](one-part-counting.md) applies, with all original marks zero on holes. For bounded $r$ the bounded-order argument of matching profiles §4 works unchanged.

For the row test use the partial $c_s$ in §2. In [column actions (3)](column-actions.md) a column function of norm one gives absolute pairing at most one at each $s$ by partial injectivity. Its tail beyond $K$ costs at most $1/K$, since the integral on the domain is not renormalized. The bounded part costs at most $K$ times the sum of the entry error and $\theta$ for a centred row test. This also covers letter profiles, taking the internal table to be the additive difference table. In matching profiles the price is at most $h(\delta+\theta)$ exactly as there.

## 4. Checking the partial counting argument

In the box law of [varying column model](varying-column-model.md) choose all starting variables uniformly before requiring the two matched edges to be defined, using mass zero on failures. The ambient cell arrays still have the full product measure. The row partition and prediction in [relative row counting §§2–3](relative-row-counting.md) are taken on the zero-extended mark. A diagonal cell and a second full row admit **at most** one completion since the second row paired with the first column specifies the pivot if present. This upper bound suffices for the replacement cost. The relative diagonal estimate is on the subprobability box law, and no diagonal occupancy indicator should be inserted after the replacement by the predictor.

In varying column model (2) set $W(j)=d_X(j)=0$ whenever $H_s^{-1}j$ is undefined, using $d$ there for the size of the selected row part. The upper bound on the mean of $W$ still holds by partial injectivity. The two sums in the product run independently over columns in the range of $H_s$ with denominator $m$, since they are changes of variables from the two independent base rows. In (5) there take the integrand to be zero off this range. The polynomial argument now uses precisely the row estimate of §3 with zero extension. Its absolute multiplier cost remains at most $2+o(1)$.

Take the new weight $A^{sj}$ to be zero for missing $s,j$ positions. On actual blocks the substitution $t\mapsto K_t^{sj}x$ is bijective. Each actual base cell is visited once by $(s,j)$ and the defined inverse matching, so in the original probability normalization $\mathbb E W=\mathbb E G/d$ still holds. In the common-block Jensen inequality put both factors equal to zero at missing positions. Consequently the positive density threshold and the lower bound in varying column model §4 are valid. This proves the claimed transfer with internal count assumptions.

Finally take a random independent sign for each base symbol and the resulting cell function, zero at missing cells. Test the crossing of a single base cell with this function on both sides. As in §2, (1) gives a squared discrepancy with weight $d_s^4$ for the two slots, relative to $d_s^2$ times the product of means. Indeed duplicate those two slots, leaving four dummy slots. Removing the weight for small $d_s$ costs at most twice the squared cutoff. The expected squared mean of the cell function is $\sum_s(d_s/m)^2\le1/m$. Thus the mass of boxes with both diagonals occupied and carrying the same letter is $o(1)$. Their possible lifts cost $o((mr)^3)$ even before imposing the internal marks. This gives exactly seven vertices.

## 5. A way to obtain (1) after thinning

On an original full base having the **sixteen**-coordinate bounded discrepancy with eight initial rows and eight initial columns, let $E$ be any retained subset of its cells with
$$
        \mathcal D_{\rm full}(1_E-d_{B(e)})=o(1).
$$
Use the scalar estimate of [separated weights §2](separated-weights.md) with eight slots. Telescope the eight copies of $1_E$ into the common profile $d_s$, using its doubled discrepancy and then (3) there for the weighted unmarked term. This gives (1) for the new partial square. In particular this works on the twisted base by many tracks at length 34. Any subset of whole matchings can also be retained under the original eight-coordinate test if the required weighted eight-coordinate estimate is known. The proof here uses sixteen for a uniform sufficient hypothesis.

The conclusion requires (1) or some independent verification of the transfer estimates. Arbitrary dense partial tables are not known to satisfy this hypothesis, even if a particular shadow is close to uniform.
