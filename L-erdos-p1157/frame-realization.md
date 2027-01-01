# Realization and the density cost of a finite equality system

[PROOF, provisional hand proof] The finite systems of [shadow frames](shadow-frames.md) give an exact optimization for the density of regular tables saturating the **signed** bound, including in the subcubic regime. There is no corresponding realization here with zero four-entry sets.

## 1. Input and two capacities

Take a finite system on three parts. Use distinct vectors modulo overall sign within each part, positive probability masses $p_i,q_j,r_k$ and second moments $I/4$. Prescribe the pair laws by (5) of the frame note, and assume these are the projections of a probability on triples each reorientable to sum to zero with pairwise negative inner products. Let
$$
      D=\max_{\text{cross pairs }u,v} 2|\langle u,v\rangle|.
$$
Every occupied pair of classes belongs to just one triple of classes, since the dot product determines the relative sign and hence the vector of the third class. Write $\pi_{ijk}$ for the triple weights. The ratio $\pi_{ijk}/(p_iq_j)$ is the unsigned kernel on that pair and similarly in the other orders.

There are asymptotically regular partial Latin tables realizing these class proportions, projected kernels in cut norm and signed equality at **every** fixed density $0<d\le1/D$. If we additionally require $o(n^3)$ four-entry sets on at most seven letters, every $0<d\le1/(2D)$ is possible. Both ranges are sharp. In the first case this follows from the trivial bound on each physical class rectangle, in the second from [half cap §1](half-cap.md). For necessity, realization with projected kernels means the shadow indicator on each class rectangle has limiting cut density $d$ times that kernel.

## 2. A finite filling and a large array of independent copies

Fix $d\le1/D$. First use an integer $b$ tending to infinity to round the three class lists to positive integer sizes $a_i,b_j,c_k$ each summing to $b$, with proportions converging to the required ones. On a triple of classes of positive mass select
$$
        m_{ijk}=\min\{\lfloor db^2\pi_{ijk}\rfloor,\,
                             a_ib_j,b_jc_k,c_ka_i\}.
$$
Then $m_{ijk}/b^2\to d\pi_{ijk}$ even at the boundary. That many entries fit in the block. Indeed order the three class sizes by $A\le B\le C$. On $[A]\times[B]$ use the sum table modulo $C$, and retain any $m_{ijk}$ entries. The class triple support is partial Latin, so there is no pair conflict between blocks.

Append a tag in a group of order $N$ on each vertex, with a full Latin equation for the tags. For each supported class triple and compatible tag triple separately, use the fixed block filling after independent uniform permutations of its three vertex sets. All block randomizations are independent. Class and tag completions force pair uniqueness. The order is $n=bN$.

For fixed $b$, each pair rectangle now has the constant expected density $m_{ijk}/(a_ib_j)$ or its corresponding rotation, and zero where no class triple exists. The count on any fixed cut is a sum of $O_b(N^2)$ independent variables bounded by $b^2$. The bounded-variable exponential inequality at error $N^{7/4}$, followed by a union bound over $2^{2bN}$ cuts and the three pairs, gives the projected cut claim with probability tending to one. For each individual letter the degree is a sum of $O_b(N)$ independent variables bounded by $b$. At error $N^{3/4}$ the same argument works uniformly on $3bN$ letters. For instance the mean degree on the first class $i$ divided by $n$ is
$$
                     \sum_{jk}\frac{m_{ijk}}{a_i b}\ \to\ d .
$$
Choose a diagonal with $b$ increasing sufficiently slowly and $N$ large at each step. This produces deterministic examples with uniform degree errors $o(n)$.

Put minus the sign of each representative dot product on the corresponding occupied shadow pairs. Reorientation gives product one on actual entries. The normalized unsigned matrices then have the class-kernel approximations of (3) in the frame note by regularity and the cut-to-operator argument in [frame examples §3](frame-examples.md). The same holds for the signed matrices by the fixed class signs. Their limiting signed kernels are minus twice the pairwise dot products, so they have all nonzero singular values $1/2$ and trace of the triple product $-r/8$ by the second moments, where $r$ is the dimension. The unsigned squared costs are each $r/4$. This proves saturation.

For the second range realize density $2d$ first and take a direct product with one colour of a growing [three stars](three-stars.md) system as in [frame examples §4](frame-examples.md). The class proportions, signed equality and projected kernels survive with the new density $d$. Every ordered square count is subcubic.

## 3. One finite optimization

**Update, 2027-01-01.** [Frame exclusion §§1–6](frame-exclusion.md) gives $D_*=2$ by ruling out every nonconstant system with $D<2$. Thus the exact regular density maxima are $1/2$ in general and $1/4$ under subcubic counts. The earlier bounds and compactness argument follow.

Let $D_*$ be the infimum of $D$ over finite systems with at least one nonconstant unsigned kernel. Constancy on all three pairs is equivalent to rank four by the second moments and marginal equations. Then
$$
           3/2 < D_* \le 2,\qquad
           1/4\le\frac{1}{2D_*}<1/3 .
$$
The strict lower bound is [frame gap §7](frame-gap.md). The upper bound follows from [frame examples §1](frame-examples.md), or from any of the three exceptional rows in [four profile components §3](four-profile-components.md). If one requires a four-element unsigned type, the infimum is exactly two by the latter note. Any better example must have all unsigned types of size one or two by [four per profile §4](four-per-profile.md).

The infimum is attained. Along a minimizing sequence with $D\le2$, take fixed $5\le r\le8$ and weak limits on the bounded balls, using $\|x\|^2\le D$. Retain the joint law of oriented representatives and the relative signs giving their sum relation. The pair laws pass by continuity on products. The scalar products on actual triples stay nonzero almost surely in the limit since (5) assigns zero mass to orthogonal pairs. Thus the strict sign requirements hold almost surely, and the finite support proof of the frame note applies. The maximum over support pairs is at most the liminf along this sequence. The rank has stayed above four, so the limiting system attains $D_*$. The argument of [shadow frames §5](shadow-frames.md) bounds the total list sizes by an absolute constant when $D\le2$, since it needs only the indicated bounds on rank and vector norms. We give no effective value for this constant.

Consequently $1/(2D_*)$ is the **maximum limiting density** of asymptotically regular subcubic sequences saturating the energy bound with at least one shadow bounded away from its constant density in cut norm. Use the same minimum-degree or regular-core convention as in the gap note. Necessity follows by taking a finite system from the equality result and testing its class rectangles. Conversely the attaining system gives the required sequence by §2. This optimizes an auxiliary diagnostic. The general BES count remains open.
