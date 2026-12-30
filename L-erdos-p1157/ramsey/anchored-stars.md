# Arbitrary strength with a fixed common set

[Proof, provisional, priority independent review] Fix $2\le t<r$. There exist constants $c=c(t,r)$ and $\gamma=\gamma(t,r)>0$ such that for every sufficiently large admissible $N$ there exists a full $S(t,r,N)$ and a colouring in $c$ colours having
$$
          O_{t,r}\left(N^{t+1}(\log N)^{-\gamma}\right)
\tag{1}
$$
monochromatic four-block sets with span at most $4(r-t)+t+1$ **and exactly $t-2$ common points**. For $t=2$ this covers every target. For $t>2$ it limits the strong common-set version of the Ramsey assertion. The total count without that hypothesis is a different question.

The external input is [Keevash, The existence of designs, Definition 1.3 and Theorem 1.4](https://arxiv.org/pdf/1401.3665#page=2), including its complete-host case. The finite pair-design construction is in [design stars](design-stars.md). Sections 4–5 below concern completion and are independent of the particular algebraic tables.

## 1. Transversal skeleton

Take a full base $S(t,r,M)$. For now use $M$ equal fibres of size $b$. Each base block $B$ has one actual point in each of its $r$ fibres in every lifted block. We will obtain an index-one transversal design inside $B$, meaning that any specified $t$ points in different fibres of $B$ extend to a unique lifted block there. All $t$-sets projecting injectively are therefore covered once.

Use a field $\mathbb F_q$ of fixed prime order $q>r$. Unless otherwise specified the entries of a test are evaluations of a polynomial of degree less than $t$ at $r$ distinct assigned field roles. This test extends uniquely from any $t$ inputs. Write $l=r-t+1$ and fix a prime $Q\ge l$ for indexing matchings. A point above $p$ has lists towards each other base point $u$ with
$$
          K=K_s+(t-1)\binom{r-1}{t-1}(Q-1),
          \qquad K_s=r\binom r{t-2}.
\tag{2}
$$
field entries. The first $K_s$ are for the sail tests. The others have indices $(i,a)$, where $i$ ranks a pair $(A,z)$ with $|A|=t-1$ and $z\in A$ among the $r-1$ other positions in a sorted block, and $a\in\mathbb F_Q^\times$.

Use the $(r-1)K$ entries towards the other points in the current $B$, in sorted order, as separate tests across all $r$ points. The colour $C$ is their list of polynomials. Thus $c=q^{t(r-1)K}$ suffices. For each $(t-1)$-set $A$ in $B$ an analogous rank will always be relative to $B$ with the point holding the slot omitted.

For $t>2$ an ordered pair does **not** by itself determine a base block. However a hit in a proposed anchored configuration specifies a base $(t-2)$-set $H$ and a pair $p,u$ outside it. Then $H\cup\{p,u\}$ determines the base block and hence the selected entry for the ordered pair in the indicated slot at colour $C$. A complication is that at a common point of the anchor different hit blocks might prescribe different entries towards $u$. The next two sections specify which predictions are used.

## 2. Sail tests with the anchor named

Address each of the $K_s$ slots by the rank of an anchor $H\subset B$ of size $t-2$ and a point $w\in B$ in the sorted block. At a fixed $B$ and external $u$, run one test per address $(H,w)$. The slot number is read in $B$ at every point for this test, regardless of its interpretation in other blocks.

At $p\in B\setminus H$ subtract the value predicted in the base block determined by $H,p,u$, for this numerical slot at $p$ towards $u$. At $p\in H$ and $w\notin H$ subtract the analogous prediction in the block determined by $H,w,u$, again for $p$ towards $u$. When $w\in H$ use any fixed offset at those anchor positions. Require the translated entries to be values of a monic polynomial of degree $t$, which again interpolates uniquely from $t$ points.

In the link of an actual $(t-2)$-set, a sail has three spokes and a transversal. Write $B$ for the projected transversal including the anchor and $u$ for the projected centre. If the centre belongs to $B$, every spoke shares $t$ base points with $B$ (the anchor, centre and hit), so has the same projection. Centre and hit are distinct by transversality. Otherwise choose $w$ to be any one of the three hits. Success of the three spokes at the given colour forces zero on their three hits and also on the $t-2$ anchor positions, using the spoke to $w$ at all those positions. This gives $t+1$ distinct roots, impossible. The address uses a bounded number of slots even when $M$ grows.


## 3. Opposite readings at a common $(t-1)$-set

The nonsail slot $i$ naming $(A,z)$ determines the intended anchor $H=A\setminus\{z\}$.

Fix $A,z$ and two base blocks $B_0<B_1$ through $A$. Their leaves outside $A$ are disjoint by the base design. As in [design stars §4](design-stars.md), inject each set of $l$ leaves into $\mathbb F_Q$ and use all matchings from the earlier side to the later side given by $v\mapsto av+h$ with $a\ne0$. At each test assign the same roles to each point of $A$ on both sides, and the same role to both ends of each matched pair. Complete the assignments to injections on the two blocks arbitrarily.

For a matched leaf $p$ towards $u$ on side $\epsilon$, use the slot $(i,a)$ in the current block $B_\epsilon$ with $i$ naming $(A,z)$. Subtract the entry at this numerical slot predicted in the base block determined by $H,p,u$. For each unmatched leaf use a fresh filler. At each $y\in A$ take a shared linear reading $R_y$ of the actual point over $y$, indexed by $(A,z,B_0,B_1,a,h)$, the same for both sides. Use the value
$$
                    (-1)^\epsilon R_y+\epsilon [y=z].
$$
The resulting $r$ entries on each side must pass the ordinary polynomial test of §1. If the two original blocks share all the actual points of $A$ and have two successful disjoint crosses in the link of the actual $H$, some matching contains those two pairs. The sum of the two test polynomials vanishes at the two matched roles and the $t-2$ roles of $H$, and is one at $z$. This contradicts degree less than $t$.

Here are the coordinate and rank details.

* At a fixed $p\in B$, the external leaf slots are used exactly once. Given $u\notin B$, the address gives $A,z$. The other block is specified by $A\cup\{u\}$ and the slope uniquely specifies the intercept matching $p,u$ in the required order. For each $(A,z)$ excluding $p$ the number of opposite blocks is $d-1$, where $d=(M-t+1)/l$ is the number of blocks through $A$. For each slope exactly $Q-l$ intercepts fail to match $p$. Hence the number of fillers is the same at every $p,B$, namely
$$
      (t-1)\binom{r-1}{t-1}(d-1)(Q-1)(Q-l).
$$
Choose a bijection from those coordinates to the required positions separately for each $p,B$.
* For a given $y,B$ the number of shared readings required is
$$
                 m=(t-1)\binom{r-1}{t-2}(d-1)(Q-1)Q .
$$
For a fixed base point $y$ form a multigraph with vertices the base blocks containing $y$. Each required shared reading at $y$ is an edge between its two blocks. This graph has degree $m$ and no loops. Give the point a vector in $\mathbb F_q^m$. Process the edges in any order, assigning a linear form to each. Require independence at each vertex so far. At the two endpoints the previously assigned incident forms each span a proper subspace of the dual because an edge is still pending. The union of two proper subspaces cannot fill a vector space, even over the binary field. Indeed in the incomparable case sum a vector from each difference. Choose any form outside the union. At the end the incident readings are a basis at every block. The case $m=0$ requires no forms.
* The total number $D$ of field coordinates per point is $(M-1)K$ plus the filler count plus $m$, hence $\Theta_{t,r}(M)$. Given any $t$ actual points their selected entries determine all the polynomials in $C$. All predictions are then constants. All remaining entries form a bijective presentation at each point, and every test interpolates uniquely from these $t$ points. This proves unique completion.

With $b=q^D$ the result so far is a partial design. An additional factor of size $u$ with a transversal design of the same strength and block size can be inserted independently in each table without reading it in the colour. This changes $b$ to $q^Du$.

For an actual anchor of size $t-2$ in this skeleton, its link is a linear $s$-uniform system with $s=r-t+2$. Subtracting the anchor from the allowed span gives $4s-5$. In [design stars §1](design-stars.md) the two cases are exactly the sail and the disjoint pair treated above. Thus every monochromatic target in an anchor link contains an intersecting pair of link blocks over the same base block. The number of base blocks through a fixed projected anchor is $O(M^2)$. In each such table and at an actual pivot, at most $b$ blocks contain the pivot in this link, by specifying one further point in a fixed other role. Thus there are $O_r(b^3)$ such angles per table and $O_r(1)$ extensions per angle. Anchors with repeated base points have empty link in the skeleton. In total the cost is $O_{t,r}(N^{t+1}/M)$ when $Mb\le N$.


## 4. Repair near a partition by overlaying a permuted design

Suppose $N$ is large and admissible. Use $M\asymp\log N$ equal fibres of size $b$ with $N-Mb\le N^{2/3}$ unused points. Call a set good if it avoids the unused points and meets each fibre at most once. Suppose a partial system $\mathcal P$ covers exactly the good $t$-sets, with all its blocks good. We first make a packing $\mathcal P'$ covering almost every extension of **each** $(t-1)$-set.

Take any full auxiliary $S(t,r,N)$, relabel it by a uniform permutation, and keep all nongood blocks of this copy. There are $O(N^t/M)$ of these, since each includes a nongood $t$-set and those sets are covered uniquely. Remove every block of $\mathcal P$ sharing a $t$-set with one of the retained auxiliary blocks, and keep the remainder together with the retained auxiliary blocks. This costs $O(N^t/M)$ deletions by uniqueness in $\mathcal P$. The union is a packing. At a nongood $(t-1)$-set all extensions are covered already. At a good $(t-1)$-set $R$ we claim the number of lost blocks through $R$ can be made $O(N/M)$ simultaneously.

Fix $R$. Blocks $E$ of $\mathcal P$ through it are disjoint outside $R$, and number at most $N$. A lost block has a witness $T_E\subseteq E$ of size $t$ whose covering auxiliary block $D_E$ is nongood. Choose one witness for each lost block. Form a graph by joining two distinct lost blocks if one of $D_E,D_F$ meets the other block outside $R$. The directed version has outdegree at most $r$ by the disjointness. Every induced subgraph has average degree at most $2r$, so a set of $s$ lost blocks yields an independent list of size at least $s/(2r+1)$.

For any prescribed $k$ distinct blocks and prescribed witnesses, bound the probability that all witnesses work and this list is independent. Work with the relabelling bijection between the actual ground set and the fixed auxiliary design. Expose the images of $R$ first. At a step expose the images of the current witness and the preimages of its completing auxiliary block. Test nongoodness and stop with failure if the block meets a future listed block outside $R$. These tests refer only to revealed points. Thus at each live step the bijection on unrevealed points is still uniform. All current witness points outside $R$ are fresh and there is at least one.

Expose all but one fresh point of the current witness. The last image is uniform among at least $N-O_r(k)$ possibilities. The auxiliary blocks through the $t-1$ now fixed images partition the other auxiliary points into sets of size $r-t+1$. Hence the chance that the completing block has a previously exposed image outside the witness is $O_r(k/N)$, by the number of previously exposed points times the part size. Otherwise the extra $r-t$ preimages are a uniform sample without replacement from the remaining actual points. The witness itself is good. The chance of hitting an unused point or a repeated fibre during this sample is $O_r((N^{2/3}+b)/N)=O_r(1/M)$ for $k=O(N/M)$. In total, for $k\le N/M$, the probability of the specified event is at most $(C/M)^k$ with a constant depending only on the parameters.

To avoid requiring an unspecified large constant in $k\le N/M$, use **counting of sublists**. Set $k=\lceil (\log N)^2\rceil$. The expected number of independent witnessed $k$-subsets is at most
$$
              \binom Nk\left(\binom rt C/M\right)^k .
$$
If at least $(2r+1)A N/M$ blocks are lost there are at least $\binom{\lfloor AN/M\rfloor}{k}$ such subsets, by the independent list above. The ratio is at most $(2\binom rt C/A)^k$ for large $N$. Choose fixed $A>4\binom rt C$. A union bound over all $R$ proves the claim. Each lost block accounts for only $r-t+1$ possible missing extensions. Fix a resulting $\mathcal P'$ with maximum missing $(t-1)$-degree $O(N/M)$.

## 5. Typical remainder and order adjustment

Use Theorem 1.4 of Keevash as cited at the start, with clique size $r$ and uniformity $t$. Write $h,c_0,\alpha$ for its constants. Independently delete each block of $\mathcal P'$ with probability $\delta=M^{-\gamma}$, where $0<\gamma<1/(h^2+h+1)$. Write $G$ for the remaining uncovered $t$-graph. It is divisible since $N$ is admissible and only entire cliques were packed.

For any family of $1\le j\le h$ different $(t-1)$-sets $S_i$, consider points $x$ outside their union. Except for $O(N/M)$ points, every $S_i+x$ was covered in $\mathcal P'$. Except for $O(1)$ further points these covered sets have distinct covering blocks. Indeed a coincidence would contain $S_i\cup S_{i'}$ of size at least $t$, specifying at most one block and hence at most $r$ candidates for $x$. Therefore the expectation of the size of the common neighbourhood in $G$ is $N(\delta^j+O(1/M))$. At most $hN$ independent deletion bits affect the count, each changing it by at most $hr$. Bounded differences gives simultaneous error $O(N/M)$ with high probability by a union bound over at most $O_h(N^{(t-1)h})$ families. The single-set count also gives $d(G)=\delta+O(1/M)$ by averaging. Consequently
$$
      |\cap_i G(S_i)|=N d(G)^j\big(1+O(1/(M\delta^h))\big).
$$
This is $(c',h)$-typical with $c'=o(d(G)^{h^2})$, and $d(G)>N^{-\alpha}$. Thus the theorem gives an exact decomposition of $G$. In the final design all but $O(\delta N^t)$ blocks come from $\mathcal P$ because the retained auxiliary part has size $O(N^t/M)$ and the new decomposition has size $O(\delta N^t)$. Colour the exceptional blocks arbitrarily from the given palette. A fixed block has only $\binom r{t-2}$ possible anchors and $O_r(N)$ incident targets for each by the fixed-angle bound in the linear link. Thus these exceptions cost $O(\delta N^{t+1})$ even without any colour test.

Finally take $M\asymp c_*\log N$ with $c_*>0$ sufficiently small that $q^D\le N^{1/2}$ in §3. Choose it congruent to $r$ modulo $t!\prod_{i=0}^{t-1}\binom{r-i}{t-i}$, ensuring divisibility by the binomial polynomial formula. The complete-host case of the same theorem supplies a base system. Choose $u\le N/(Mq^D)$ largest congruent to one modulo the product of primes at most $r$. Its prime factors are all larger than $r$. Polynomial evaluation at $r$ roles of degree below $t$ over each such prime field, repeated with multiplicity and taken in product, gives the required transversal design of order $u$. Then $b=q^D u$ and $N-Mb=O_r(Mq^D)\le N^{2/3}$. Applying §§1–5 proves (1).

In particular for $t=2$ one can instead use the smaller transversal palettes of [Steiner stars §8](steiner-stars.md) or [design stars §§6–7](design-stars.md) throughout this completion step. For these affine or projective bases take the largest available base order below the specified small constant times $\log N$, still comparable to $\log N$. No parity condition on the fibre exponent is needed in this application. The resulting order-uniform bound has the exponent $\gamma$ from this section, not necessarily one.


## 6. Pair designs at every admissible order with the full logarithmic saving

[Proof modulo the same design theorem] When $t=2$ the factor $(\log N)^{-\gamma}$ can be improved to $1/\log N$ on every sufficiently large admissible order, keeping the smaller palettes. Use $M\asymp\log N$, chosen as in §5, and write $b_0=q^D\le N^{1/2}$ for the lifted transversal fibre size before padding (use $q=2$ for the projective construction). Let $P$ be the product of primes at most $r$. Fix a multiple $A$ of $r(r-1)$ supported on those primes such that each of its prime-power factors is at least $r$. Take
$$
      b=b_0 A u,\qquad s=N-Mb,
$$
where $u\equiv1\bmod P$ is the largest such integer with $M b_0 A u\le N-N^{2/3}$. Thus $N^{2/3}\le s\le 2N^{2/3}=o(b)$ eventually. Every prime-power factor of $Au$ is at least $r$, so the extra independent transversal table exists by affine interpolation in each field. The padding need not preserve exact counts inside a single table. The exception bound by angles suffices.

On the $s$ remaining points put one common $S(2,r,s)$, which exists since $s\equiv N\bmod r(r-1)$. For each ordinary fibre decompose $K_{b+s}$ minus this same $K_s$ into copies of $K_r$. This graph has minimum degree $b=(1-o(1))(b+s)$ and is divisible. Its two degree values are $b$ and $b+s-1$, multiples of $r-1$, and both complete graphs have the necessary edge counts. Thus the same theorem applies. These decompositions, the common system counted once and the transversal tables cover all pairs once. All blocks outside the transversal tables cost only $O_r(Mb^2 N)=O_r(N^3/M)$ targets. This establishes the every-order claim, in particular with 16 colours for triples and $5^{14}$ colours for five-sets.

## 7. A warning about removing the common-set condition

For $t=3,r=4$, one fixed base table from §§1–3, without the extra padding factor, has $b^3$ blocks. Within each fixed colour the selected entries at each role are fixed. On the other coordinates, after the colour-dependent translations and separate invertible changes of coordinates, every test is a single affine constraint with all four coefficients nonzero by interpolation. The resulting subtable is therefore the four-part zero-sum relation in an abelian group of order $b'=b/q^{3K}$. Within it take two different ordered-role pairs on parts 1 and 2 summing to $a$ and two on parts 3 and 4 summing to $-a$. The four products are four distinct blocks on eight points with empty common intersection. This gives
$$
                       b'\binom{b'}2^2
$$
such sets in just one colour and table. The count survives a dense restriction up to constant factors by the elementary bipartite four-cycle bound inside the sum classes. In detail, dense retention gives a positive proportion of $a$ with positive density. At each such $a$, summing the binomial coefficient of row degree over one side gives $\Omega((b')^3)$ paths of length two, then summing the binomial coefficient of common degrees over endpoint pairs gives $\Omega((b')^4)$ cycles. For the unpadded construction along $M\asymp\log N$ and a full completion retaining almost all transversal blocks this is already superquartic for a typical surviving cell. One can choose admissible $N=Mq^D$ by taking admissible $M$, $q>4$ prime and even $D$ after bounded affine padding, since $q^2\equiv1\bmod 6$. Here the initial full base and auxiliary designs exist by the complete-host theorem. Thus the distinction in (1) is substantive.


## 8. Every logarithmic power at every order for $t=2$

[Proof, provisional] For each fixed $r\ge3$ and fixed $a>0$, there is a fixed palette giving full $S(2,r,N)$ with $O_{r,a}(N^3/(\log N)^a)$ monochromatic targets at **every sufficiently large admissible order**. The first ingredient is a transversal version of the pair construction.

Take an $r$-partite transversal design with $m$ points per part as base, using affine evaluation over a field of order $m\ge r$. Apply [design stars §§2–5](design-stars.md) to this base with the following changes. Replace $M$ by $rm$, $d$ by $m$. If the prediction on a pair in the same part is undefined, give it any value. Each actual hit in a transversal block still has the prescribed value. For each fixed $B,p$ an external slot towards $u$ with pivot $z$ in the same part as $u$ is now unused by the star tests. These are precisely $(r-1)(m-1)(Q-1)$ extra entries at each point, since each $z\in B\setminus\{p\}$ has $m-1$ external points in its part. Use them in ordinary affine tests under an arbitrary fixed bijection per point. All other slots and fillers obey the old count, and any two inputs in distinct parts still complete uniquely. Thus the enlarged table is transversal of order $m q^{D'}$, with $D'=O_r(m)$. The image of two different base blocks at a common pivot still excludes two disjoint successful crosses. Also a sail with three differently placed hits and a centre outside its base transversal is excluded. If the centre lies in its base transversal then the three spokes use that same base block.

An ordered universal-pair test in a transversal table fixes the pivot part, two further distinct parts on each side and a disjoint crossing between them respecting different parts at a cross. Draw the pivot point and two independent uniform incident blocks. Test that the two blocks and the completions at both crossed pairs have one common colour. This includes degenerate projections. In the enlarged table the probability is at most $1/m$ since the two incident blocks must lie over the same base block, and those projected blocks are conditionally uniform and independent. For a sail test draw a uniform transversal block and independently a uniform centre in a fixed part, prescribing three distinct hits in parts other than the centre part. Its probability is at most $1/m$ since the projected centre must equal the corresponding projected point of the chosen block. These tests are valid even if the projected hits happen to have other coincidences. In a product of transversal tables the samples factor exactly, so the probabilities multiply under tuple colouring. All four-sets in a cell with maximum degree two are accounted for by a bounded number of universal-pair tests by §1 of the pair note. All sails are accounted for by the bounded list of sail tests. Each test has $b^3$ ordered samples in a table of order $b$.

Now at a node on $n$ points take $M\asymp\log n$ and the ordinary base and first fibre of §6. Add $j$ independent transversal factors just constructed with $m\asymp\log n$ a power of two. Take the small constants in $M,m$ sufficiently small depending on fixed $j,r$ that the product $b_0$ of the first fibre size and the $j$ factor orders is at most $n^{1/2}$. Add $Au$ as in §6, ignoring its colour. Read the tuple of colours, the first one from the ordinary base lift. Every successful test on the whole node's transversal blocks is confined by that first colour to one base block. For maximum degree two the two universal blocks must be over one base block, and the two completing blocks then have their projections there as well, since the crossings have distinct projections by transversality. For the sail this was seen directly. We get a total of
$$
             O_{r,j}(M^2 b^3 m^{-j})=O_{r,j}(n^3/(\log n)^{1+j})
$$
within the transversal layer. An arbitrary extra factor such as $Au$ does not change this upper estimate.

To complete the recursion, allow a prescribed common subsystem on $s_{\rm in}$ points at a node, with $s_{\rm in}=0$ at the root and otherwise of admissible order. Use the following schedule for fixed recursion depth $d_0$. At depth $i<d_0$ choose cutoff $n^{e_i}$ with $e_i=2/3+i/(6d_0)$. At nonroot nodes the actual invariant is $s_{\rm in}=o(n^{e_i})$, since each step reduces order only by a logarithmic factor and the exponents strictly increase. Thus $s_{\rm in}=o(s)$ and $s=o(b)$. Extend the incoming system to the new common set by decomposing $K_s$ minus the incoming clique, using the same near-complete theorem and divisibility. Carry the **same coloured system** on this new set into all children on $b+s$ points. At depth $d_0$ use the same near-complete theorem outside the incoming clique. Colour all common subsystem additions and all terminal blocks with one reserved colour, disjoint from separate transversal palettes at each depth. 

The gluing fact of [Steiner stars §10](steiner-stars.md) holds also at block size $r$. A block not in the common subsystem uses at least $r-1$ private points. If only one block comes from one child's private part, the others span at least $3r-3$ and the total is at least $4r-4$. In a two-plus-two split the two unions span at least $2r-1$ each and intersect in at most two points. Hence any monochromatic target outside the current transversal layer lies in a single child. Over the children the sum of cubes is $O(n^3/(\log n)^2)$. All node logarithms are comparable to $\log N$ at fixed depth. Take $d_0=\lceil a/2\rceil$ and for instance $j=\lceil a\rceil$ at every nonterminal node. The bounds for the transversal layers and the final sum of cubes prove the result.

For triples one may use the much cheaper two-colour Latin factors of [Steiner stars §11](steiner-stars.md) at each depth. Extra ignored padding may introduce seven-point witnesses, but the ordered tests still give (7) of that note for the **at-most** count at every sufficiently large admissible order.


## 9. Finite tests

[Data] [Checker](check_anchored_stars.py) uses seed 11571050. It built the binary $S(3,4,8)$, a cyclic $S(4,5,11)$ by exact cover of orbits and an inversive $S(3,5,17)$ by projective closure, then verified unique base coverage directly. With role field of order seven it checked every shared-reading assignment at both endpoints by elimination, all leaf addresses, the coverage of all two-cross partial matchings, the selected prediction lookups on every anchor sail, and local interpolation. The forms are assigned sparsely by testing two nonpivot basis vectors and their sum. The two pivots need not be the same coordinate at the two ends.

| $(t,r,M)$ | $Q$ | Tests | Forms | Two-term forms | Cross pairs | Sail lookups by triple | Fillers per point |
|---|---:|---:|---:|---:|---:|---:|---:|
| $(3,4,8)$ | 2 | 336 | 672 | 284 | 336 | 224 | 0 |
| $(3,4,8)$ | 3 | 1008 | 2016 | 852 | 336 | 224 | 24 |
| $(4,5,11)$ | 2 | 5940 | 17820 | 5928 | 5940 | 3960 | 0 |
| $(3,5,17)$ | 3 | 16320 | 32640 | 14352 | 48960 | 16320 | 0 |
| $(3,5,17)$ | 5 | 54400 | 108800 | 47840 | 48960 | 16320 | 384 |

These checks concern §§1–3. The permutation and decomposition arguments use separate asymptotic proofs.

