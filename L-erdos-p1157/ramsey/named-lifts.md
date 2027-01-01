# Ordinary counts near the support bound on full lifts

[Provisional hand proof.] These examples concern [eight endpoints (11)](eight-endpoints.md) before imposing any BES count restriction. In particular the abelian examples at limiting density $1/2$ cannot have the three subcubic counts by [crossed name trace](crossed-name-trace.md).

## 1. Independent relabellings in each cell

Let $G$ have order $m$. Let $B$ be any full Latin square of order $h$. Replace each group cell by a copy of $B$ with three independent uniform bijections from the corresponding physical fibres onto the three parts of $B$. Use new bijections independently at each base cell. This gives a full Latin square $T$ of order $n=mh$. Its expected ordered ordinary count satisfies
$$
      \mathbb E\mathcal N(T)
        \le m n^4 + C n^4 + m^2\mathcal N(B)                     \tag{1}
$$
for an absolute constant $C$.

Represent the ordinary diagram as the eight corners of a cube. The physical points are its twelve edges, one part for each direction. At each corner the three incident edges prescribe an entry. Thus it consists of two rectangles with the same four letters. For any partial table at most $18n^4$ counted diagrams repeat a physical point within a part. Indeed the four row and column coordinates of one rectangle and one row of the other determine the diagram if it exists. For two common letters in different slots to agree, fixing three of the first four inputs determines the fourth by Latin uniqueness. The three directions can be permuted in the cube. Use a union bound over the six pairs in each part.

For the projected group diagram, the first rectangle and one row of the second always suffice, giving $m^5$ possibilities. To check this in a nonabelian group, writing its entries as $i j,i j',u j,u j'$, another first row $r$ forces columns $r^{-1}i j,r^{-1}i j'$ and second row $u i^{-1}r$. At most $28m^4$ projections have two corners in the same base cell. For corners in different slots the two corresponding letters of the first rectangle coincide, costing one free input. At the same slot in different rectangles equality of a cell forces $r=i$. Exactly $m^2$ projections lie entirely in one base cell. These last ones contribute $m^2\mathcal N(B)$ even before imposing physical distinctness.

For distinct physical points and eight distinct base cells there are at most $h^{12}$ assignments above a fixed projection. The probability of all the required entries is $h^{-8}$. For a repeated-cell projection not entirely in one cell, the same probability upper bound holds up to an absolute factor. Here are the details.

* In one base cell let $S$ be its nonempty proper subset of the eight corners and $v$ the number of incident cube edges. Some corner of $S$ has an edge to its complement by connectedness. Its incident variable on that edge occurs just once in the current constraints. Peel off the corner, reserving this variable. Repeat for the remaining set. Reversing the elimination, every reserved variable is determined by the other two at its corner. Thus at most $h^{v-|S|}$ unconstrained assignments of the $v$ inner images satisfy the entries.
* For an injective physical diagram the images within each of the three parts of this cell are sampled without replacement. At most four images per part are requested. For $h\ge4$ the number of possible assignments is at least $(h/4)^v$. This bounds the probability by $4^v h^{-|S|}$. Independence over base cells gives at most $4^{24}h^{-8}$ since the sum of the incident variable counts over the cells is at most 24. For $h<4$ increase the absolute factor or simply use probability at most one.

Summing gives (1). The argument uses no estimates for a uniformly random Latin square.

## 2. Iteration and fixed-density marks

For every dyadic order $h=2^l$ there exists a full square with $\mathcal N(B)=O(h^4)$. Start at one and use (1) with $m=2$, choosing an outcome no larger than the mean. The bound for the count divided by the fourth power of the order satisfies the recurrence $c_{l+1}\le 2+C+c_l/4$, so is uniformly bounded. This is an existence argument.

Consequently for any orders $m\to\infty$ of finite groups and dyadic $h\to\infty$ with no relative growth requirement, there exist full lifts with
$$
             mn^4\le\mathcal N(T)\le(m+O(1))n^4 .                 \tag{2}
$$
The lower bound is the group support bound of eight endpoints §3. Every physical fibre has size $h$.

Moreover, for fixed $0<\delta\le1$ one may take exactly $\lfloor\delta n^2\rfloor$ entries in such a lift with
$$
                   \mathcal N=(\delta^8 m+O(1))n^4 .              \tag{3}
$$
Choose a uniform subset of that size. The diagrams with repeated physical vertices cost $O(n^4)$ regardless of selection. The others use eight distinct entries, so survive with probability at most $\delta^8$. Use the mean and again apply the support lower bound at the actual density, noting $m\le n$. This verifies realizability of the near-saturation hypothesis of eight endpoints §6 in the general class. The construction does not control how many of the four-entry BES witnesses survive.


## 3. Arbitrary fibre orders and the additive correction

[PROOF modulo a literature input.] Instead fill each group cell by an independent **uniform Latin square** of order $h$. Then take a uniform submark of exactly $\lfloor\delta n^2\rfloor$ entries. As $h\to\infty$ with no condition on $m\ge1$,
$$
             \mathbb E\mathcal N/n^4
                    = \delta^8 m + 3\delta^4 + o(1).              \tag{4}
$$
In particular this supplies the examples in (3) for arbitrary growing fibre orders. This is a mean over both choices. It is not a uniform assertion about adversarial marks.

Use [Kopfová, Kwan, Montgomery and Petrova, Theorem 1.1](https://arxiv.org/pdf/2611.24564v2#page=1) on at most eight entries per base cell. We checked the statement and use it as an external input. For any consistent specification with $e$ distinct physical entries projecting to allowed cells, the probability of realization before marking is $(1+o(1))h^{-e}$, uniformly by the finitely many local equality patterns and independence. For eight distinct base cells it is **exactly** $h^{-8}$. The marking probability for $e$ entries is $\delta^e+O(n^{-2})$.

There are $15^3$ ways to prescribe the within-part equality partitions of the twelve variables. For directions $X,Y,Z$ assign labels to the four indices of each, using $X_{ij},Y_{il},Z_{jl}$ at corner $(i,j,l)\in\{0,1\}^3$. Reject a partition if the resulting set of distinct triples has a repeated pair. The [finite check](check_named_lifts.py) gives 31 surviving patterns. With $v$ variables after identifications, all have $v-e\le3$ except for the following.

* One pattern has $v=12,e=8$, with all points distinct in their parts.
* Three have $v=8,e=4$. These are the ordinary rectangle on any two parts with four distinct points on the other part. Their projection count is $m^4$ each since the two inputs in each of two parts are unrestricted and all four remaining names are then forced.

Here is the accounting including uniformity in $m$. Let $B$ be the number of projected cubes with a repeated base cell, so $B\le28m^4$. On the other $m^5-B$ projections every physical assignment is consistent with eight distinct entries. Its contribution summed over the assignments is exactly $h^4$ per projection before marking, including possible point coincidences. On each of the $B$ projections the all-distinct pattern has $h^{12}(1+O(1/h))$ assignments and contributes $(1+o(1))h^4$. Each of the three exceptional four-entry patterns necessarily projects to repeated base cells and has $h^8(1+O(1/h))$ assignments on each compatible projection. All remaining patterns on the $B$ projections contribute $O(m^4 h^3)$ altogether. This counts any pattern with eight distinct entries on the first group of projections only once. The $o(1)$ relative error on individual multi-entry probabilities therefore multiplies only $O(m^4 h^4)$, and the marking error costs $O(m/n^2)$ in units of $n^4$. This proves (4).

For comparison [Taranenko, Theorem 4](https://arxiv.org/pdf/2511.17082#page=6) gives $3n^4+n^3-9n^2+6n$ as a lower bound for full Latin squares under the ordered convention. At $m=\delta=1$ the mean here has leading coefficient four. We do not settle the minimum. The independent random law used for (4) differs from the relabelled copies in §1. The checker also tests all 254 nonempty proper corner sets for peeling and 51,721 projected cubes.

