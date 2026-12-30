# Optimizing the covered fraction with a fixed palette

[JOINT PROOF mod LIT, provisional hand proof.] The one-mark candidate in [three four](three-four.md) has a simultaneous palette version. We keep the original hypotheses on the group family and allow **any fixed odd** derived exponent bound $m>1$. The upper bound for genuine four slots uses the same analytic inputs as there. The crossed game identification does not use them.

## 1. Statement

Fix $q\ge1$ colours, with optional blanks, and nonnegative rewards $w_c\le1$ per coloured cell. At a pivot $d$ take a symmetric conflict relation $E_d$ on colours, loops allowed. Take any list of forbidden ordered four-tuples, matched slots first. Require

* every forbidden tuple has its crossed pair in $E_d$,
* for every $(c,c')\in E_d$ there is some forbidden tuple $(a,b,c,c')$ with $a,b\in\{c,c'\}$.

An untested pivot has both lists empty. Blanks have reward zero and trigger no conflict. Define $\Delta(w)$ as the supremum of limiting normalized reward on growing group tables in this class with vanishing normalized counts of every forbidden tuple in its orientation. Define $\Gamma(w)$ similarly for vanishing crossed conflict counts. Use independent uniform starts and step as in [ring charts §1](ring-charts.md). We propose
$$
          \boxed{\quad\Delta(w)=\Gamma(w)=\inf_{k,B\ge1} g_{k,B}(w).\quad} \tag{1}
$$
Here $g_{k,B}(w)$ is the maximum mean reward over partial colourings of the finite integer graph of [tagged pivots §7](tagged-pivots.md) avoiding the specified conflicts along every edge of that pivot. For $E_d$ the diagonal at each tested pivot and forbidden tuples precisely the monochromatic ones, $w_c=1$, this is the optimal simultaneous fraction of the table covered by a partial $q$-colouring of subcubic monochromatic count. Thus the relevant finite problem is maximum size of a $q$-colourable induced subgraph. It can be bounded by $q$ times the maximum independent size, which need not give the same finite optimization. No strict improvement in the limiting number is assumed.

Use also the periodic game $G_{k,n}(w)$. At each tag and each horizontal vertex choose a **subset of colours**, with no forbidden crossed pair across any primitive horizontal edge at that tag. Score a tested vertex by the largest reward in the intersection of its three subsets, with empty score zero. This description also gives exactly $g_{k,B}(w)$ for integer tags. Indeed one can project a conflict-free colouring to its colour supports at every tag. Conversely any choices from the intersections remain conflict-free.

## 2. Crossed optimization and uniform edge mass

The proof of tagged pivots applies also for $3\nmid m$. In §2 there one may still take projected modulus $3n$ even when $3$ is absent from $m$. Conditioning on the common residue of the projected sums modulo three occurs in that projected group. The centre has $3Z=Z$, so the shared residue constraint there is vacuous. In the upper bound use the same odd primary cover at primes of $m$ and the remaining abelian factor. Nothing else requires $3\mid m$.

For the periodic lower examples take the best available single colour at each vertex with fixed tie rule. Conflicts can occur only on nonprimitive increments. For the upper bound replace the scalar conditional mean at each pivot by one for each colour. For each horizontal edge and each ordered conflict delete the lower-weight **colour at its endpoint**. The weight used here is the conditional probability of that colour, before multiplying by reward. Each deletion event at the tested point remains determined by its image state after fixing the source data and map. The total expected reward lost tends to zero at fixed dimension by (6) there and Cauchy, summing over at most $q^2$ conflicts per orientation. Otherwise the chosen colour survives all three lists. Hence $\Gamma(w)=\lim_k\sup_s G_{k,m^s}(w)$ by the same upper and lower bounds.

For the precision and integer box steps write the reward at a vertex as the sum over distinct positive reward levels of consecutive reward gaps times the indicator of at least one common colour at that level or higher. By inclusion-exclusion this is a sum of products of three lookup indicators, one per tag, for membership of a fixed subset of colours, with total absolute coefficient sum at most $2^q$. In tagged pivots §5 include the final lookups for all these subsets in the Fourier list and divide the error budget by $2^q$. Use the same offsets in every term. The padding proof of §7 and the inclusion proof of §9 now give the infimum in (1) for $\Gamma(w)$. In particular no compactness of the strategy space across dimensions is presumed.

We need the uniform bound of tagged pivots §8 in the following form. For fixed $\eta>0$ take $k$ sufficiently large and then $B$ sufficiently large. With the same kernels $P_d$, if an assignment of allowed colour sets to the vertices has mean best reward at least $\Gamma(w)+\eta$, its indicators $F_c$ satisfy
$$
             \tfrac13\sum_d\sum_{(c,c')\in E_d}
                         \langle F_c,P_d F_{c'}\rangle\ge c_0>0 .   \tag{2}
$$
Indeed select a best colour at every vertex, leaving blanks at empty sets. The proof of tagged pivots §8 on a fixed small integer test uses the same deletion by individual colours as above. Each conflict between two assigned colours costs at most twice the square root of its corresponding kernel mass plus the nonprimitive and boundary errors **inside** the square root, plus the total variation error. Sum over the fixed test edges and colours. This proves (2) first for single choices and then for the larger sets by positivity. It is important that $c_0$ is independent of the large base dimension.

## 3. Weighted sparse graph

Use [word stencil](word-stencil.md) with $\gamma=\Gamma(w)$. In property 2 of its §2 use arbitrary colour subsets assigned to each $(d,S,x)$ and the best reward of the intersection of the three subsets at the sampled vertex. The number of choices is at most $2^{3qL|X|}$ and the concentration still holds. Consider any partial colouring of the index set with reward at least $\gamma+3\eta$. In each class retain each colour with conditional frequency at least $t=\eta/(6q)$. At most $3qtM$ samples lose their assigned colour, so the common intersections have expected best reward at least $\gamma+2\eta$. For a fraction at least $\eta$ of words apply (2) on $X$. Enlarge from the intersections to each individual tag's colour sets. The same multiplicity calculation in word stencil §2 gives
$$
                   \tfrac13\sum_d\sum_{(c,c')\in E_d}
                     \langle 1_c,K_d1_{c'}\rangle\ge t^2\eta c_0/8
$$
for the original colouring. Symmetry of each conflict relation allows the same Poisson sampling with $C_0$ now chosen to beat $\log(q+1)+1$ in the union bound. The remaining star and collision estimates are unchanged. Deleting vertices costs at most the same normalization factor, since a partial colouring extends by blanks. Thus there is a graph with all geometric properties required by three four and with optimum reward $\sigma\le\Gamma(w)+5\eta$.

## 4. Actual slots

Take $f_c$ to be the indicator of colour $c$, or more generally nonnegative functions with sum at most one, and use the multilinear count for each tuple. Use the matched means $M_{d,c}$ and lists $L_d$ from three four §5 directly on these functions. Take
$$
     F_c=f_c\prod_d 1_{\{c\in L_d\}},\qquad F=\sum_c w_c F_c .
$$
We lose at most $3q\rho$ in mean reward. Use (4) there with $\sum_c w_c f_c$ in place of $f$. Perform the two energy arguments only for the scalar $F$. This gives (8) there at the weighted optimum $\sigma$, with a common triple of lists on all slots. For a graph edge of colour $d$, on the all-$H$ event any conflict $(c,c')$ with positive $F_{l,c}F_{l',c'}$ has both colours in the common $L_d$. The second rule in §1 gives matched colours in that same list. Hence the edge charge in three four §6 bounds the expectation on that event of the **sum over conflicts** by $q^2\rho^{-2}(2\xi+o(1))+o(1)$.

Independently assign colour $c$ with probability $F_{l,c}$ at vertex $l$ and blank otherwise. Remove an endpoint of each conflicting edge at cost at most one per edge. Taking the expectation gives the pointwise inequality
$$
        \sum_l F_l-\sum_{ll'\in E(J)}\sum_{(c,c')\in E_{d(ll')}}
                      F_{l,c} F_{l',c'}\le n\sigma .
$$
This suffices for precisely the contradiction of three four §6. The first rule in §1 gives the reverse inequality by keeping the crossed tests only. This proves (1) with the indicated dependencies.

In the monochromatic case one may also allow a bounded type refinement for each colour and pivot separately satisfying [horizontal incidences (1)](../horizontal-incidences.md). Use one list per colour and pivot, remove from each colour the total excess over its retained type sums as in three four §5, and pigeonhole the whole fixed list array. Lists of unused colours may be empty. On an edge of positive retained mass in that colour its list at this pivot is nonempty at both ends, and the original type argument applies. The constants use the total number of refined types per pivot. The contribution for genuine monochromatic four-sets then has the same incidence qualifications as in that note.

The near-complete arbitrary fixed palette conclusion on nilpotent groups already follows from [nilpotent palettes](nilpotent-palettes.md). The additional conclusion here is the simultaneous extremal optimization at arbitrary partial coverage in the specified class-two family. The formulas give no estimate uniform as the derived exponent grows.

## 5. A simpler case and finite checks

For one pivot let $a_{m,k}(q)$ be the maximum fraction of the primitive horizontal graph $P_k$ covered by $q$ disjoint independent sets. Then (1) with monochromatic forbidden tuples at that pivot equals $\inf_k a_{m,k}(q)$. For the periodic upper bound, given the tag at this pivot the tested horizontal vertex is uniform. Choose any one colour from each nonempty lookup there, proving the bound $a_{m,k}(q)$. For the converse use an optimal partial colouring independent of the tag, leaving every other pivot unrestricted. When $m=3$ this same answer holds also for any two or all three tested pivots. Indeed $3Z=0$ and all three centre labels are identical, so one can repeat the colouring at every pivot. The reasoning also works for general common rewards and identical symmetric conflicts at the tested pivots, with the corresponding weighted single-graph maximum.

[Finite checker](check_three_palette.py), seed 11571179. For $m=3$ in dimension two it found the independent-set counts $1,27,243,945,1728,1512,504$ at sizes zero through six and none larger, and maximum coverage $6,12,18,24,27$ of the 27 vertices for one through five colours. These small examples attain the elementary capped sum bound, so they give no strict palette improvement. The five-colour coverage at this dimension does not persist in the limit by the single-colour bound in [horizontal match (24)](horizontal-match.md). On the nine-vertex integer test with $m=3,k=1,B=3$, 23 labelled edges, the checker verified list enlargement, intersection, reward inclusion-exclusion and conflict avoidance for 13,422 legal partial colourings in twelve two-colour rule systems.

## 6. A product consequence with the BES session

[COROLLARY, conditional on both local arguments.] Take the family of direct products of a growing base group table as in §1 and a growing full Latin fibre satisfying [tagged products §2](../tagged-products.md). In particular the other session's proposed examples are the admissible fixed-exponent twisted fields there. Use the same orientation conventions on both factors. With no aspect ratio condition the two suprema over this product family equal the same infimum in (1). The claim uses any available growing sequence of such fibres, independent of the choice of base sequence.

For the upper bound apply tagged products §§3–5 to the forbidden **four-slot** lists and the bounded objective $w$. The chosen common trace tag is shared over the table in the quotient model. The projected deterministic colouring retains the objective up to $o(1)$ and has subcubic counts on the group base. Apply (1). Conversely take near-optimal crossed examples on the base and colour the product constantly over each fibre block. With repetitions every ordered base box has exactly $r^3$ lifts for a full Latin fibre of order $r$, also for the crossed conflict test that ignores the matched colours. This proves the matching crossed lower bound. Between the two use the first rule of §1. In particular there is **no** need to project an arbitrary crossed model through a repeated pivot vertex of an intercalate. For a prescribed base sequence the product projection preserves its own four-slot optimum, which may be lower than the family supremum. The deduction does not audit the spectral and geometric inputs for the fibre examples.
