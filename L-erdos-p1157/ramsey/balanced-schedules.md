# Optimizing schedules under ordinary cut control with independent point data

[Local proof with rational certificates, provisional.] Work on the binary-projective three-tag systems, $N=3(2^d-1)$, with the sign notation and ordinary discrepancy $\Delta_2$ of [sign schedule](sign-schedule.md). No condition on the number of sails. The quantity $B$ counts unordered monochromatic seven-point nonsails.

## 1. Precise scope

The following are upper constructions with $\Delta_2=o(1)$ and with high probability $B/N^2$ equal to the displayed coefficient up to $o(1)$. The randomization in each row is performed **after** the initial tables and roles are fixed.

| Randomization | Roles | Coefficient | Six times mean price per line |
|---|---|---:|---:|
| Uniform translations | Irrelevant | $31/1296$ | $31/4$ |
| Uniform permutation of one part | Any designation fixed before choosing the tables | $37/1296$ | $37/4$ |
| Uniform permutation of one part | Designations chosen with the tables | $5/192$ | $135/16$ |

All three improve the earlier examples in [sign schedule §§3–4](sign-schedule.md). In particular $37/1296<143/4536$. For each designation there are prescribed tables with ordinary cut control for which minimizing the sails precludes minimizing the quadratic count, by [designated prices](designated-prices.md). This last comparison uses the preceding stability theory. No such input is needed for the constructions themselves.

The prices in the last column are sharp **under the following sampling hypothesis**. A point name is $(a,s)$, with intrafibre colour $a\in\{0,1,2,3\}$ and chart bit $s$. Colours $2,3$ use a fixed transposition of the three letters at the points with $s=1$. The first two colours use the reference chart. In random order on a random line the three names have product law up to $o(1)$ in total variation, with any common distribution on the eight names. The owner is uniform on the four colours independently of the three names, again up to $o(1)$. In the second row this product and uniformity requirement holds when ordering the roles with the designated one last and the other two in random order. In the third row there is no such conditioning on the designation. The local signs need not be independent of the names or the owner. More generally the lower bounds hold on repaired rules with this law if the local-count transfer of fibre nonsails §3 applies. The sampling hypothesis is an extra restriction. We have no general implication from ordinary cuts to that law.

## 2. Admissible point rules and finite options

Encode $a$ by its two binary digits in $G=\mathbb F_2^2$. Choose independent uniform offsets $f(x)\in G$ at the points, independent of all names. Use $g_c(x)=f(x)+c$. The owner on a line is its offset sum $o$, since its test constant for $c$ is $o+c$. The transposition at a changed point exchanges letters 2 and 3, fixing 1. Its effect on the reading of a tag is a change by either zero or 1. For the two changed colours the same shift of the constant preserves their two-element set $\{o+2,o+3\}$. Thus the four rules partition every potential cube, regardless of the choice of chart bits. In each colour the actual transversal blocks have zero sum in injective labels $(x,v_{c,x}(t)+g_c(x))$ on the vertices, ruling out all transversal-only seven-point nonsails.

For each line, $e_i$ denotes the mean pair sign on the two positions other than $i$, in the reference charts. With translations the four options are sign triples of product one. With one uniform permutation the only nonzero coordinate is the one indexed by the designated position and can be either sign. There are two or six options according as that position is fixed or free. All options are physically realizable.

Let $C$ denote six times the shift-averaged local count, including averaging the relabelled sign when applicable. It is determined by the names, owner and option, by [sign schedule (2)](sign-schedule.md). Use the six pair types E through J of [chart prices §1](chart-prices.md). For types E,F,G,H,I take the sum of the corresponding pair signs in a vector $Z$ of five coordinates, with the following correction. For a pair of different chart bits in the same colour group use the sign in that group's chart, multiplying the reference sign by $-1$ for group $\{2,3\}$. Type J receives no coordinate. By ordinary cut control each coordinate of $Z$ has mean $o(1)$ on a random line. Indeed every indicator or correction in that sum depends only on the two ends of the pair, and every pair occurs exactly once. Reference chart signs can be absorbed at the ends too. Ignoring J in this lower test is legitimate. In the constructions we check the full endpoint constraints, including J.

## 3. Dual certificates

In the order of §1 choose respectively the following vectors $w$.
$$
 (-5,-3,-2,-2,-2),\qquad(-4,-2,1,1,1),\qquad(-3,-1,-2,0,-2).
$$
For each choice of names and owner minimize $C-w\cdot Z$ over the allowed options. In the fixed-designation case hold the designated position fixed in the minimization, then average the resulting values over its three possible labels by exchangeability of the product distribution. Average also over the four equally likely owners. The entries below are **six times** these averaged minima, so the scale in the last column of §1 requires division by six here.

| Pair types | Translations | Fixed position | Free position |
|---|---:|---:|---:|
| EEE | 105 | 111 | 108 |
| EFF | 105 | 107 | 99 |
| EGG | 51 | 61 | 57 |
| EHH | 51 | 61 | 51 |
| EII | 51 | 61 | 57 |
| EJJ | 51 | 59 | 54 |
| FGH | 51 | 61 | 54 |
| FIJ | 51 | 60 | 54 |
| GII | 36 | 48 | 39 |
| GJJ | 30 | 40 | 36 |
| HIJ | 30 | 40 | 36 |

The [checker](check_sign_balance.py) verifies the table for each ordered name triple. Each cost before minimization is checked using the actual local four-block enumeration. In total this covers 32,768 options including the choices of position. By the zero mean of $Z$ and the specified sampling hypothesis, the averaged prices (after dividing by six) give lower bounds on $\mathbb E C$.

## 4. Minimizing over all name probabilities

Let $p_i$ denote the mass of colour $i$ and $d_i$ its mass at chart bit zero minus its mass at bit one. For each of the two groups $h$ let $R_h,D_h$ be the corresponding sums of $p_i,d_i$. Write $h(i)$ for the group of colour $i$. Put
$$
     P=\sum p_i^2=1/4+v,\quad m=\sum p_i^3\ge1/16,\quad
     B_0=\sum_i p_i^2 R_{h(i)} .
$$
We have $1/8\le B_0\le1/8+3v/2$. Indeed with $R_0=1/2+h$ and $z_j$ half the squared difference of the two masses in group $j$,
$$
 B_0=1/8+3h^2/2+R_0 z_0+R_1 z_1,\qquad v=h^2+z_0+z_1 .
$$
Use $G_*$ for the probability of type GII. The following three identities follow by summing the table. As a cross-check they are polynomials of degree at most three on the simplex of eight names. The checker verifies them on the 120 grid points with denominator three, which determine such a polynomial by elementary simplex interpolation.

**Translations.** The lower bound is $5+(21/2)P+2m+G_*\ge31/4$.

**Fixed position.** It is
$$
 \frac{20}3+\frac{21}2P+\frac56 m-\frac{P-B_0}2
   +\frac12\sum_i p_i(d_i^2+d_i D_{1-h(i)})+\frac43 G_* .
$$
Completing squares bounds the signed term below by $-R_0R_1/8\ge-1/32$. Use $P-B_0\le1/8+v$. This gives at least $37/4$.

**Free position.** It is $6+9P+3m+3J/2$, where
$$
 4J=-3m+R_0R_1+\sum_i(3p_i-2R_{h(i)})d_i^2
             +\sum_h(1+R_h)D_h^2+2D_0D_1 .
$$
The last two terms sum to a nonnegative quantity. In the displayed sum over colours use $d_i^2\le p_i^2$ for a negative coefficient and zero for a positive one. For the partner $j$ of $i$,
$$
    (p_i-2p_j)_+p_i^2\le(p_i-p_j)^2 .
$$
Only one partner in each group can have positive coefficient. The discarded positive terms at $p_i^2$ thus total at most $2v$. We get
$$
    4J\ge R_0R_1-2B_0-2v\ge-6v.
$$
The resulting lower bound is at least $135/16$. In all three rows equality requires balanced intrafibre colours.

## 5. Realizing the upper examples

Use uniform intrafibre colours. For translations and free position put $s=a\bmod2$. For fixed position put $s=\lfloor a/2\rfloor$. Use independent point draws with the offsets in §2. The following finite recipe gives the needed distributions of options, including the designation in the free case.

Group the ordered triples of names and owners according to the sorted list, with multiplicities, of vectors $(C,Z)$ for their possible options. The weight of a group is its number of occurrences. Use the [rational solver](sign_balance_lp.py), function pricing, for the group masses subject to zero total $Z$, minimizing total $C$. Its input for this application is the multiset in the function primal of [the checker](check_sign_balance.py). At a given triple and owner take the returned distribution on vectors for its group, and split each vector's probability equally among all the options giving it. The finite computations are reproducible using only rational numbers. The solver is used to find feasible probabilities. Optimality already follows from the dual certificates above.

The checker verifies nonnegativity, normalization and the exact objective directly on the chosen probabilities. Crucially, for each of the three pairs and every ordered pair of endpoint names in the support, the mean pair sign over the other name and the uniform owner is zero. This last assertion is checked at **all** 48 keys per construction and is stronger than the five balance constraints used in the solver. Given the two endpoint offsets as well, the third offset is still uniform, so this is also centering conditional on the complete endpoint data. For a fixed preassigned role, put it last when running the recipe. No symmetry assumption on the designation across different lines is needed.

Select options with independent line seeds given the point data. The ordinary discrepancy tends to zero by the four-corner argument of sign schedule §3. Changing one point type affects only $O(n)$ lines and one line seed affects only one, so the expected local price concentrates. Fix the point data and schedule before the final randomness. The product and owner laws hold in the required empirical sense by the same concentration. The actual count for the witness rule concentrates under the independent translations or uniform permutations. Together with the injective label argument this gives the coefficients in §1. The proof does not identify a minimum over all systems with small ordinary cuts.

## 6. Strict improvements by dependent offsets

Drop the independent uniform owner assumption. Keep the four independent equiprobable intrafibre colours at different points, with chart bit $s=\lfloor a/2\rfloor$. Use the following functions of the colour for the offset in §2.

| Randomization | Offset list in order $0,1,2,3$ | $B/N^2$ up to $o(1)$ |
|---|---|---:|
| Translations | $(0,0,2,3)$ | $29/1296$ |
| Permutation, arbitrary preassigned designation | $(0,2,0,3)$ | $73/2592$ |
| Permutation, free designation | $(1,0,3,2)$ | $2/81$ |

Here is the complete finite recipe, implemented in [the checker](check_quotient_schedules.py), using [correlated schedule](correlated_schedule.py) to generate the options. Take all 64 ordered colour triples. In the preassigned case put the designated position last. Evaluate $C$ at the owner given by the offset sum. In place of $Z$ use ten coordinates, indexed by unordered pairs of colours with repetitions allowed. Sum the reference sign on each pair of positions into its colour-pair coordinate. Perform the grouping and rational choice of §5 on these vectors. Split duplicate vectors equally as there.

The checker evaluates the resulting unconditional law of triples and options with the local four-block enumeration. In the preassigned case it symmetrizes by the three cyclic role permutations, so that one can use the law conditional on the actual designation. Each role has probability $1/3$ given **every** colour triple, and conditioning on it multiplies the corresponding pair equation by three. Since the three point specifications are determined by the three colours, the full endpoint equations follow from the checks on ordered colour pairs. These properties and the objective are checked directly. The search over further choices of offsets is unnecessary to certify the three examples. Their optimality is open.

As in §5 the schedules have ordinary cut discrepancy tending to zero. The transversal rules always partition the cube, including lines with repeated point data. In particular these are strict improvements in all three rows and show that the extra ownership assumption in §1 cannot be deduced for optimizing schedules. For a finite optimization imposing only ordinary cut control, see [quotient schedules](quotient-schedules.md).
