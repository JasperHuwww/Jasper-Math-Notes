# Quantitative transfer of the entire four-slot experiment

[PROOF, provisional hand proof for independent audit] Use [short certificates §§4,6,8](short-certificates.md). Only the permanent lower bound is needed as an external enumeration input. We keep the training cost of approximating a maximum separate from the cost of testing each term of that maximum.

## 1. Statement

Let $L$ be uniform on Latin squares of order $n$. There are absolute $c,C>0$ with the following property for
$$
                     C n^{-1/4}\log(2n)\le t\le 1 .
$$
Except with probability at most $\exp(-c t^2n^2)$, **for every palette of size $q\le n^2$** the set of attainable four-slot vectors of [independent profiles §1](independent-profiles.md) in all three orientations is within Hausdorff distance $O(t)$ in maximum norm of the independent vertex model. We also obtain a kernel comparison on the original vertices in both directions. The assertion includes the colour densities. We can count either all descriptions or just those on seven distinct vertices, in the same full units.

For example, simultaneously for every mark of density $\delta$, each prescribed orientation has at least $(\delta^6-O(t))n^3$ ordered descriptions on seven vertices. The number of unordered four-sets on exactly seven vertices is at least
$$
                        (3\delta^6/2-O(t))n^3.                    \tag{1}
$$
This is effective at densities $\delta\gg n^{-1/24}\log^{1/6}(2n)$ with sufficiently large implied constant. See [sparse profile](sparse-profile.md) for a sharper density range using a different argument. The simultaneous conclusion concerns the random host. No independence is assumed for its colouring.

## 2. Bounded deterministic tests with small product mean

Use $\nu=n1_L$ and write $P$ for the uniform product on the three vertex sets, $P_L=\nu P$ for the cell law. For every deterministic $h$, $|h|\le2$, with $P|h|\le v$, we have
$$
 \Pr\{|(P_L-P)h|>a\}
      \le 2\exp(C_1 n^{3/2}-c_1 n^2\min(a^2/v,a)).                \tag{2}
$$
If $v=0$ the difference is identically zero. Otherwise condition on either one-sided event of positive probability. The resulting average cell law $\rho=\mathbb E[P_L\mid\text{event}]$ has relative entropy from $P$ equal to the sum of the $n^2$ position deficits divided by $n^2$. For the chosen sign $u=\pm h$, the difference $(\rho-P)u$ exceeds $a$. Nonnegativity of the relative entropy from the law proportional to $\exp(\lambda u)$ under $P$ gives
$$
   D(\rho\Vert P)\ge\lambda\rho u-\log P\exp(\lambda u)
                     \ge\lambda a-2\lambda^2 v\qquad(0\le\lambda\le1/2).
$$
Take $\lambda=\min(1/2,a/(4v))$. The entropy and permanent bounds of [short certificates §8](short-certificates.md) give (2). The bound pays for the **product** mean only. The empirical mean need not be known before taking a union bound.

## 3. Approximating all separating functions

For a fixed realized $L$ let $\mathcal D$ be the class of all the matched-root tests in [short certificates §4](short-certificates.md) on that table, including their dense-arm variants and all orientations. Add all products of three vertex signs. All functions are bounded by one. Let $Q=P+P_L$ and $t_j=2^{-j}$. At any scale $t_j\ge t/2$ each member $D$ has a deterministic list approximation $D_j$ with
$$
         Q|D-D_j|\le C_2 t_j,\qquad
         \log(\text{list size})\le C_3 n\log^4(2n)t_j^{-2}.       \tag{3}
$$
Use (8) there at comparable resolution and zero at level zero if desired. Set $D_{-1}=0$. The lists are fixed before $L$ is chosen. The selections may depend on $L$.

Take arbitrary functions $z_c$ given by finite linear combinations of members of $\mathcal D$ with sum of absolute coefficients at most one **over all colours**. Thus the vector $z$ is an expectation of a random atom $\pm e_c D$ or zero, with $e_c$ a coordinate unit vector. We approximate $H=\max_c z_c$ at scale $r=t_j$. In level $i$ use the random atom $\pm e_c(D_i-D_{i-1})$ coupled by the original choice of $D,c$ and sign. Its squared Euclidean norm integrated against $Q$ is $O(t_i)$ by (3), including at $i=0$. Independently at each $i\le j$ take the average of
$$
                      l_i=\lceil t_i^{3/2}r^{-5/2}\rceil
$$
independent draws at level $i$. The sum of the averages has expected integrated squared Euclidean error from its own mean at most
$$
                    C_4\sum_{i\le j}t_i/l_i=O(r^2).
$$
Its mean differs from $z$ in integrated Euclidean distance by $O(r)$, by (3) and telescoping. Apply the maximum and clip to $[-1,1]$, both Lipschitz with constant one in the stated input norms. Some realization gives a function $H_j$ such that
$$
                  Q|H-H_j|\le C_5 t_j .
$$
The log size of a universal list of all the $H_j$ at this level, including the choices of colour and $q$, is at most
$$
      C_6 n\log^4(2n)\sum_{i\le j}l_i t_i^{-2}
                     \le C_7 n\log^4(2n)t_j^{-3}.                 \tag{4}
$$
Here $q\le n^2$, so the logarithmic colour costs are absorbed. This argument uses neither a common set of approximating samples for different $H$ nor any independence of $H$ from the host.

## 4. Paying by differences

Let $J$ be the first index with $t_J\le t$. At each $0\le j\le J$ apply (2) to differences of successive lists in (4), with the preceding list at zero taken to be the zero function. **Keep just differences with product absolute mean at most $C_8 t_j$.** This is a deterministic filter, and by the preceding estimates it keeps every successive pair chosen for the same $H$. For an appropriate absolute $C_9$ put
$$
   w_j=C_9\left(t^2+\frac{\log^4(2n)}{n\,t_j^3}\right).
$$
With probability of failure at most $\exp(-c t^2n^2)$ all these differences satisfy
$$
       |(P_L-P)(H_j-H_{j-1})|\le \sqrt{t_j w_j}+w_j .             \tag{5}
$$
Indeed $t^2 n^2$ absorbs $n^{3/2}$ and the cost of taking the union over levels. The other term of $w_j n^2$ pays for (4). Take $C_9$ large relative to all previous constants. The sum in (5) is at most a constant times
$$
        t+(J+1)t^2+
        \frac{\log^2(2n)}{\sqrt n\,t}+
        \frac{\log^4(2n)}{n\,t^3}=O(t)
$$
by the geometric sums and the lower bound on $t$. The last approximation costs $O(t)$ in the sum of the two measures. Consequently $|(P_L-P)H|\le C_{10}t$ for **every** separating maximum of §3. Only this last step uses the small product means of the differences. A direct union bound on the finest list would give a weaker power.

## 5. All slots on the same table

The convex separation argument of [compact profiles §3](compact-profiles.md), now with the preceding estimate on the exact maximum in place of its polynomial approximation, proves the following. Every splitting of $P_L$ into colour measures admits a splitting of $P$ matching the integrals of every test in $\mathcal D$ separately for each colour to $O(t)$. The reverse direction holds too. All measures are on the same finite vertex sets, so compactness for the intersection of the test constraints is immediate. The statement even concerns the class of tests chosen using the realized host.

As in [short certificates §7](short-certificates.md), first change the two matched measures, then the crossed pair marginals. The products of three unary tests give the needed rectangular control of each marginal. The total comparison error is $O(t)$, with an absolute constant. In the reverse direction a split on the table gives probability vectors at each actual cell. Round independently. Repeated positions have total weight $1/n$. Each actual cell affects at most $4n$ descriptions in a given orientation. For each statistic the martingale of its conditional expectations when revealing the colours has increments bounded by $4/n^2$ in normalized units. Exponentiating the bounded increments and taking a union over at most $q+3q^4$ statistics gives a rounding with error $O(\sqrt{\log(2n)}/n)$. If comparison in the same test integrals is also desired, apply the same bound to the tests (3) at scale $t_J$, with increment bound $2/n^2$ and error $O(t)$. This union costs $O(n\log^4(2n)t^{-2})=O(t^2 n^2)$ in log size. Approximation then handles the entire class.

It remains to justify the uniform assertion for models on arbitrary spaces. Sample the model types independently for the $3n$ vertices and use their kernel on the grid. In model sampling of the seven positions, coincidences within a part cost $O(1/n)$. Changing a single sampled type affects $O(1/n)$ of the mass in every statistic. The same martingale bound gives a sampled grid approximation to $O(\sqrt{\log(2n)/n})$ in the maximum norm, uniformly in the source model. Existence for each model suffices because the comparison already holds simultaneously for all kernels on the grid.

Finally (11) of [short certificates](short-certificates.md) bounds repeated crossed labels by $O(t)$, using the random-sign test there and $n^{-1/4}=O(t)$. This estimate is simultaneous in all orientations, so one can pass to injections at the same accuracy. Formula (1) follows from the geometric mean inequality and the multiplicity two of [independent profiles §4](independent-profiles.md). For the density comparison use that the sixth power is Lipschitz on $[0,1]$.
