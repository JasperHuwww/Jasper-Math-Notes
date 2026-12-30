# Averaging over the outer labels in one-test returns

[PROOF, provisional hand proof] This continues [one-test powers §§4–6](one-test-powers.md) and [shared probes §3](shared-probes.md). A positive operator comparison moves a Hilbert–Schmidt lower bound for products with specified outer labels to the ordinary spectrum. The loss of path mass from this passage needs separate attention.

## 1. A finite comparison

Let $A$ be a random positive semidefinite contraction on a finite-dimensional Hilbert space, and put $P=\mathbb E A$, $S=\mathbb E A^2$. For every integer $h\ge1$ and independent copies $A_1,\ldots,A_h$,
$$
  \boxed{\quad \mathbb E\|A_h\cdots A_1\|_{\rm HS}^2
               \le \operatorname{tr} S^h
               \le \operatorname{tr} P^h .\quad}                       \tag{1}
$$
Traces here are ordinary, even if the kernel entries are expressed with probability normalizations. This proof is independent of the Latin system. No commutation of different samples is used. It is an elementary derivation, with no assertion of novelty for the matrix inequality.

Write $\mathcal K(B)=\mathbb E A B A$, and $C_i=\mathcal K^i(I)$. The left side is $\operatorname{tr} C_h$. Choose an orthonormal eigenbasis $u_{i,x}$ of each $C_i$ separately and let $c_i(x)$ be the corresponding eigenvalues. With
$$
     B_i(x,y)=\mathbb E|\langle u_{i,x},A u_{i-1,y}\rangle|^2,
          \qquad d_i(x)=\langle u_{i,x},S u_{i,x}\rangle
$$
we have $c_0=\mathbf 1$ and $c_i=B_i c_{i-1}$ in ordinary matrix notation. The row and column sums of $B_i$ are $d_i$ and $d_{i-1}$ by Parseval. In particular all these degree vectors have the same total $D=\operatorname{tr} S$.

If $D=0$ the comparison is trivial. Otherwise start $X_0$ with law $d_0/D$, and from $y$ at step $i-1$ choose $x$ with probability $B_i(x,y)/d_{i-1}(y)$, defining unused zero-degree transitions arbitrarily. Then $X_i$ has law $d_i/D$. Expanding over paths gives
$$
       \operatorname{tr} C_h
           =D\,\mathbb E\prod_{i=1}^{h-1} d_i(X_i).
$$
For $h=1$ the product is empty. For $h\ge2$ apply Hölder with $h-1$ equal exponents. The bound is
$$
      \prod_{i=1}^{h-1}\Big(\sum_x d_i(x)^h\Big)^{1/(h-1)}
                      \le\operatorname{tr} S^h ,
$$
since scalar Jensen in the spectral measure at $u_{i,x}$ gives $d_i(x)^h\le\langle u_{i,x},S^h u_{i,x}\rangle$. Finally $0\le S\le P$ and the eigenvalue min-max principle give the last inequality in (1). We do not use operator monotonicity of $t^h$.

The same proof of the first inequality works with a different law at each step and with rectangular maps $A_i:V_{i-1}\to V_i$ if the adjacent covariances $\mathbb E A_i A_i^*=\mathbb E A_{i+1}^*A_{i+1}=S_i$ agree at each interior space. Replace the first upper bound by the geometric mean of the $\operatorname{tr}S_i^h$ over the $h-1$ interior spaces when $h\ge2$. The recurrence now uses $\mathbb E A_i C_{i-1} A_i^*$.

## 2. Operators and conclusions

Use the half regime and notation of [one-test powers §1](one-test-powers.md). In particular $N=o(n^3)$, $R=1+N/n^2$, $v=n/R$. Take a list of $(a,b,c,s)$ of mass at least $\delta>0$ in units of $n^3$, with $(a,b,s)$ and $(b,c,s)$ each identifying the record. We require only
$$
        n^{-4}\sum_\tau\sum_{z\in B_b}H(s,z)1_{\{W_\tau(z)=-1\}}=o(1),
        \qquad W_\tau(z)=g(a,z)g(T_b z,c).                           \tag{2}
$$
The dual test follows by interchanging $X,Z$. Use $q(a,b,c)$ for the number of $s$ at a tip and $e_\tau=n^{-1}\#\{z\in B_b:W_\tau(z)\ne h(s,z)\}$, with $h(s,z)=2H(s,z)-1$. Use $T(a,(b,c))=q(a,b,c)$ as a probability kernel. More generally use
$$
 M_{k,b}(\mathbf a,\mathbf c)
      = n^{k-1}\#\{s:(a_j,b,c_j,s)\text{ listed for every }j\},
 \qquad S_k(\mathbf a,(b,\mathbf c))=M_{k,b}(\mathbf a,\mathbf c).
$$
These are the $k$-copy kernels with a **common** $b,s$. Each is substochastic by the two keys. In particular $S_1=T$. Define $L_{k,b}=M_{k,b}M_{k,b}^*$ and $P_k=S_k S_k^*=\mathbb E_b L_{k,b}$. Products of probability kernels integrate each interior vertex against its uniform law. Write $T_{[l]}$ for $l$ alternating factors starting with $T$.

The following assertions hold for fixed parameters, with the half-regime hypotheses understood along sequences.

1. In the branch
$$
                         n^{-3}\sum_\tau e_\tau=o(1),                 \tag{3}
$$
for every $k\ge1$ and real $p>0$,
$$
               \boxed{\quad \sum_j\sigma_j(S_k)^p
                                   \gg_{\delta,k,p} v^k .\quad}       \tag{4}
$$
There is no polynomial lower bound assumed for $v$ here.
2. With (2) alone and general $N=o(n^3)$ the ordinary averaged kernel satisfies
$$
              \boxed{\quad \sum_j\sigma_j(T)^p
                                  \ge v^{c(\delta,p)} .\quad}          \tag{5}
$$
3. If $N=O(n^{5/2})$, for each fixed $l$ there are $c,\eta>0$ such that
$$
               \boxed{\quad \int T_{[l]}1_{\{T_{[l]}\ge v^c\}}
                                              \ge\eta .\quad}         \tag{6}
$$
This includes the boundary $R\asymp v$. In (3) the threshold can be a fixed positive multiple of $v$ and a fixed positive multiple of $v$ singular values of $T$ exceed a fixed positive constant. The constants here may depend on the bound for $R/v$. The case $N=o(n^{5/2})$ of (6) is already in one-test powers §4.3.

## 3. From prescribed labels to all moments

Fix an integer $m\ge1$. Draw independent uniform outer labels $b_1,\ldots,b_m$ and write
$$
       D=\bigcap_i B_{b_i},\qquad C_{\mathbf b}=L_{k,b_1}\cdots L_{k,b_m}.
$$
The conditional density $C_{\mathbf b}$ represents $k$ independent starting rows with the same $2m$ inner labels, using (2)'s forward and backward partial injections at each successive outer label. Its total mass averaged over $\mathbf b$ is $\langle\mathbf1,P_k^m\mathbf1\rangle\ge\delta^{2km}$ by scalar spectral Jensen, since $\int S_k\ge\delta^k$ by Jensen at each $(b,s)$. By cut, $|D|\ge d n$ with probability $1-o(1)$ for $d=2^{-m-1}$.

Assume (3). For $k=1$ use [one-test powers (11)](one-test-powers.md). Denote the one-copy conditional endpoint density by $J_{\mathbf b}$. For each $Q=o(v)$ the mass on $J_{\mathbf b}\le Q$ is $o(1)$. This uses the product comparison on the common strip and the injective table with columns indexed by the inner word. It holds with the actual uniform-label denominator. Thus for each fixed $\epsilon>0$ we can choose $\tau>0$ such that for all large orders
$$
       \mathbb E_{\mathbf b}\int J_{\mathbf b}
                  1_{\{J_{\mathbf b}<\tau v\}}<\epsilon .
$$
Otherwise a diagonal sequence of thresholds with $\tau\downarrow0$ contradicts the preceding statement. The first pair marginal of the $k$-copy law is dominated by the one-copy law, since dropping the remaining coordinates' success tests only increases it. Therefore restrict the first pair to a set of size at most $n^2/(\tau v)$ at cost $\epsilon$.

On $D$, writing $(a_j,a'_j)$ for the $j$th pair, the path calculation gives
$$
             g(a_j,z)g(a'_j,z)=\prod_{i=1}^{2m}h(s_i,z)                \tag{7}
$$
up to $o(1)$ errors in the whole law with fresh $z$. This uses (3), dropping all other coordinates and bounding the error at each half-step by injectivity of the prefix. The right side in (7) is common to the copies. At fixed first pair put $u(z)=g(a_1,z)g(a'_1,z)$. The other pairs obey $g(a_j,z)\simeq u(z)g(a'_j,z)$ on $D$ in mean.

For completeness, on any such $D$ keep rows with at least $dn/3$ occupied places in $D$. There are $o(n)$ exceptions uniformly by cut. For $r=d^2/200$, disjoint classes of retained rows of diameter at most $2rn$ on $D$ have sum of squared sizes $O_d(nR)$ by the charge in [one-test powers (16)](one-test-powers.md), with coefficient $d^2/9-4r>0$. Join two copies of the retained rows at distance at most $rn$ after the common sign change $u$ on the second copy. Removing the neighbours of a current maximum-degree vertex charges at most the square of the number removed, and each deleted class has diameter at most $2rn$ before the sign change. Hence this entire graph has at most $C_d nR$ pairs, uniformly in $u$. Both single marginals in every copy are subuniform at fixed $\mathbf b$ by partial injectivity. Thus cut and Markov cost $o(1)$ when imposing this graph on every remaining pair.

Taking $\epsilon=\delta^{2km}/4$, we have retained mass at least $\delta^{2km}/2$ for all large orders. At each $\mathbf b$ the set of allowable tuples now has relative size at most
$$
                \frac1{\tau v}\bigg(\frac{C_d}{v}\bigg)^{k-1}.
$$
Cauchy in $\mathbf b$ and all endpoints therefore gives
$$
          \mathbb E_{\mathbf b}\|C_{\mathbf b}\|_{\rm HS}^2
                                 \gg_{\delta,k,m} v^k.              \tag{8}
$$
Apply (1) with $A=L_{k,b}$. It follows that $\sum_j \sigma_j(S_k)^{2m}=\operatorname{tr}P_k^m\gg v^k$. For arbitrary $p$ take $2m\ge p$ and use contractivity. This proves (4).

There is a shorter check for $k=1$ and the fourth moment. At independent $b,d'$ the conditional path from a symbol through $M_{1,b}^*M_{1,d'}$ ends at a symbol. Its product comparison is on $B_b\cap B_{d'}$, reindexed in the last factor by $T_{d'}$. The argument of one-test powers §5 uses this positive strip and arbitrary input signs, and gives conditional squared Hilbert–Schmidt norm $\gg v$ in mean. Its average is exactly $\operatorname{tr}P_1^2$ by cycling the trace. The longer proof avoids any such change of starting space.


## 4. Trimming a single list and the boundary

In branch (3), a positive fraction of the list survives a trim to $q\le K R$ with $K$ depending only on $\delta$. To see this, discard records with $e_\tau>r=1/3200$, and discard $b$ with $|B_b|<n/4$. For each $b$ keep only $s$ with at least $n/12$ occupied places of $H(s,\cdot)$ on $B_b$. The total loss is $o(n^3)$ by (3), cut of $H$ and the $(a,b,s)$ key. At fixed $a,b$, partition the remaining $s$ by $c$. On each class the $h_s$ are within distance $rn$ of the common sign string $W_{abc}$ on $B_b$. The disjoint-class bound from §3, now for the shadow $H$, yields
$$
          \sum_c \widetilde q(a,b,c)^2\le C nR                     \tag{9}
$$
where $\widetilde q$ counts the remaining records. Deleting tips with $\widetilde q>K R$ costs at most $C n^3/K$. Choose $K$ large enough to retain mass at least $\delta/2$, and give this new list its own multiplicities. Denote the new operator by $T'$.

All powers of $T'$ have density at most $KR$ by substochasticity. They are pointwise bounded above by the corresponding powers of $T$. With $U=T'_{[l]}$, (4) on the retained list gives
$$
         \int U^2=\sum_j\sigma_j(T')^{2l}\ge c_l v
$$
for a constant $c_l>0$, with an entrywise square inside the integral. The portion on $U<c_l v/2$ contributes at most $c_l v/2$. Consequently even without assuming $R=O(v)$, in (3)
$$
       \int T_{[l]}1_{\{T_{[l]}\ge c_l v/2\}}
                             \ \ge\ \frac{c_l v}{2K R}.              \tag{10}
$$
In particular this implies $R\gg_\delta v$ in this branch and proves the boundary assertion about path mass. When $R=O(v)$, use $\sum\sigma_j(T')^2\le KR$ and $\sum\sigma_j(T')^4\ge c_2 v$. These imply $\gg_\delta v$ singular values of $T'$ above a fixed positive threshold, allowing dependence on the bound for $R/v$ as well.

Pointwise ordering of kernels alone does not give singular-value ordering. For the assertion about $T$ itself, use (9) before the $K R$ cutoff. The operator $\widetilde T$ after the first $o(n^3)$ deletions has squared Hilbert–Schmidt norm $O(R)$ by (9) and fourth sum $\gg_\delta v$ by (4). The error $T-\widetilde T$ could have large squared Hilbert–Schmidt norm. Instead discard input rows and output columns whose deleted marginal exceeds $\epsilon_n\downarrow0$ sufficiently slowly. Only $o(1)$ relative measure is discarded on each side by Markov. The compression of $\widetilde T$ still comes from a list of mass at least $\delta/2$ satisfying (3), and obeys the same second and fourth moment bounds. On this compression the difference has operator norm at most $\epsilon_n$ by the two marginal bounds and Cauchy. Singular values change by at most $\epsilon_n$ in operator norm perturbation, and compression cannot increase them. This proves the claimed fixed-threshold assertion for $T$.

## 5. Leaving the branch and remaining limits

If $\mathbb E_\tau e_\tau$ stays bounded below by $\epsilon>0$ on a subsequence, [one-test powers §§4.1–2](one-test-powers.md) prove (6) at every fixed length with constants depending on $\epsilon,\delta,l$, without a rate on $N/n^3$. For clarity, the signed baseline $h(s,z)$ has zero limiting pairing by cut and the $(a,b,s)$ key. A nonzero discrepancy from it gives a positive pairing of the conditional prediction differences against $H(b,z)g(T_b z,c)$ by (2) and the conditional tail estimate. The positive return and product argument uses this pairing before clipping. At length $l$ with $2l\ge p$, (6) gives (5) with possibly a smaller exponent by squaring the density on the heavy part.

To obtain uniform constants in (5), otherwise form a countersequence with $v\to\infty$ and $\sum_j\sigma_j(T)^p<v^{o(1)}$. Either there is such a subsequence with the preceding positive discrepancy, or (3) holds and (4) gives the contradiction. For (6) at bounded $R/v$ argue the same way using both threshold exponent and mass tending to zero. This proves the assertions of §2.

A quantitative dichotomy also follows. For fixed lower list mass and fixed $p,l$, either the positive power path conclusion holds with uniform constants, or one can use (4) at that $p$ and (10) at that $l$ with uniform positive constants. To justify the finite-tolerance form of the second branch, if no fixed upper tolerance on $n^{-3}\sum e_\tau$ suffices for given sufficiently small constants from the zero-error limit, a contrary diagonal sequence would satisfy (3). Equivalently one can take a diagonal requiring both constants to decrease to zero. This argument concerns a fixed finite set of moments and lengths at a time.

The unbounded ratio $R/v$ is important. A large moment can be concentrated on a small part of path space. The transfer in (1) does not by itself improve the factor $v/R$ of (10) to an absolute positive constant. The spectral gain for a single active test is separate from the effective-rank factor under two active tests in [return powers](../return-powers.md). No new exclusion of the half regime, general reversal obstruction, or individual centre-bit lower bound follows here.


## 6. A limitation of the passage from moments to mass

[COUNTEREXAMPLE TO AN INFERENCE ONLY] The following model has large conditional and averaged moments at **every** fixed order, as well as very concentrated paths with the internal label retained. Its averaged one-row returns have negligible mass above **every** positive power of the model scale. It even admits exact sign comparisons on cut-small shadows of a half-dense partial Latin square. Two essential host hypotheses fail. The four-entry count is cubic, and the table of comparisons is not the table of actual triangles of that square.

### 6.1. Partitions and projections

Use powers of two $k\to\infty$ and $V=k^{k^2}$. Put
$$
      n=V^2 k^k,\qquad R_0=n/V=V k^k,\qquad m=R_0/k.
$$
Here $V$ is a **model parameter**. It is not $n/(1+N/n^2)$ for the example below. In particular $k=V^{o(1)}$ and $R_0/V=V^{o(1)}$ tends to infinity.

Split $n$ rows into $k$ equal groups. In each group put $m$ clusters of size $V$, with the positions within every cluster indexed by the same set of $V$ residues. At each of $n$ outer labels $b$ independently partition the clusters of each group uniformly into blocks of $k$ clusters and write $A_b$ for ordinary averaging within each block of $Vk$ rows. These are orthogonal projections. Write $\bar A=n^{-1}\sum_b A_b$. For two rows in distinct clusters of the same group, the probability of sharing a block is $(k-1)/(m-1)$. Their mean probability-kernel density in $\bar A$ is therefore $m(k-1)/(m-1)\le k$, with variance at most $m k/n=1/V$. Across different groups the entry is zero. Within the starting cluster the total transition mass is exactly $1/k$.

By averaging the absolute deviations over pairs, choose deterministic partitions with
$$
                    \bar A=U+E,\qquad 0\le U\le k,\quad
          E\ge0,\quad\int E\le1/k+1/\sqrt V                         \tag{11}
$$
in probability densities, for instance by clipping off-cluster entries at $k$ and discarding the starting cluster. The same light bound and mass error hold for every fixed positive power by multiplying (11) on the right by a substochastic kernel.

### 6.2. A table with three keys

Use the field of size $V$ for the residue, writing $a_0,s_0,b_0,c_0$ for the residues of row, inner label, outer label and output. A vertex consists of a residue and an index modulo $R_0$. Cluster names are the indices of the rows. Order the $k$ clusters in each block. For each fixed $b,s$, shift the slot of the initial cluster inside its block by $i_s\bmod k$ and shift the row residue by adding $\sqrt{s_0}$. These shifts commute and together are uniform on the $Vk$ positions when $s$ is uniform. At $b_0\ne0$, follow the shifts by a permutation $\pi_b$ taking residue $u$ to residue $u/b_0$, independently permuting the $R_0$ indices inside each image residue. Take an arbitrary permutation at $b_0=0$ before trimming that label. Denote the output by $c$. The first two keys hold because the map for each $b,s$ is a permutation. Before any trimming, $M_{1,b}$ in ordinary normalization is block averaging followed by $\pi_b$ on the outputs. Thus $M_{1,b}M_{1,b}^*=A_b$.

Only keep nonzero residues with $a_0+\sqrt{s_0}\ne0$ and impose the following further restrictions, explained in §6.3. Write $D=\sqrt{s_0}/\sqrt{b_0}$ and $A=a_0/\sqrt{b_0}$. Use the absolute trace from the field to its prime field. Require
$$
    \operatorname{Tr}D=0,\quad \operatorname{Tr}A=1,\quad
    \operatorname{Tr}(AD)=\operatorname{Tr}(A/D)
       =\operatorname{Tr}(A/D^2)=\operatorname{Tr}(A/D^3)=0 .         \tag{12}
$$
This retains positive mass. Indeed the five linear forms in $A$ are independent for all but boundedly many $D$. A dependence of their multipliers would make $D$ a root of a nonzero binary polynomial of degree at most four after multiplying by $D^3$. The trace pairing is nondegenerate since the trace polynomial $\sum_{i=0}^{\log_2 V-1} X^{2^i}$ is nonzero of degree less than $V$, and multiplication by any nonzero element is bijective. Thus for each allowed generic $D$ the choices of $A$ have density $1/32$. The requirements $A\ne0,D$ follow already from the traces.

One may additionally enforce the third key $(a,c,s)$ by deleting all but one record at each such triple. At fixed $a,s$ each retained outer residue yields a different output residue, since $c_0=(a_0+\sqrt{s_0})/b_0$. For a given outer residue the $R_0$ possible indices give independent uniform output indices under the independent image permutations. The expected number of distinct images is $R_0(1-(1-1/R_0)^{R_0})\ge(1-e^{-1})R_0$. Thus some choice keeps positive list mass with all three keys. It does not change the partitions already chosen.

### 6.3. What the signs do and what fails

Make a partial Latin square on the same three parts by defining the row $x$ at $(b,z)$ for nonzero residues by
$$
           x_0=b_0z_0,\qquad i_x=i_b+i_z \pmod {R_0},
                \qquad\operatorname{Tr}(x_0 z_0)=0 .
$$
Each two vertices determine the third when it exists. Write $\chi(u)=(-1)^{\operatorname{Tr}u}$. At nonzero residues the three shadow signs are
$$
          g(x,z)=\chi(x_0 z_0),\qquad h(b,z)=\chi(\sqrt{b_0}z_0),
                   \qquad f(x,b)=\chi(x_0/\sqrt{b_0}),
$$
using invariance of the trace under squaring. These signs have cut norm $o(1)$ by orthogonality of distinct additive characters for the field pairing, averaging first over the indices. The zero residues affect $O(1/V)$ of each array. The square has density $1/2+o(1)$.

For every retained abstract record, $b_0c_0=a_0+\sqrt{s_0}$. Thus for every $z\in B_b$,
$$
            g(a,z)g(T_b z,c)=\chi((a_0+b_0c_0)z_0)=h(s,z).
$$
All three outer pairs are holes. For $(a,b),(a,c),(b,c)$ the trace tests are respectively $\operatorname{Tr} A$, $\operatorname{Tr}(A^2+AD)$ and $\operatorname{Tr}(A+D)$, all one. The edge at $(a,s)$ exists by $\operatorname{Tr}(A/D)=0$. With $t=P_s a$, $x=T_b t$ exists by $\operatorname{Tr}(A/D^2)=0$, and $P_s x$ exists by $\operatorname{Tr}(A/D^3)=0$. Also $(s,c)$ is occupied by $\operatorname{Tr}(AD+D^2)=0$.

Actual triangle closure, however, requires $c_0=b_0a_0/s_0^2$, hence $A+D=A/D^4$. At each nonzero $D$ this holds for at most one $A$, costing $O(1/V)$ mass even before the index tests. We may delete those possibilities at the start. In addition at every active label $b$ the opposite signs for two symbols $z,z'$ are **equal**, both $\chi(b_0 z_0 z'_0)$. Their occupied-occupied count is $\Omega(n^3)$ by the cut of $G$ on $A_b\times B_b$ summed over typical $b$. The diagonal costs only $O(n^2)$, so the double-positive charge gives $N=\Omega(n^3)$. This violates the angular and count assumptions used throughout §§1–5.

### 6.4. Simultaneous endpoint properties

Use the retained table with its original full denominator. Its averaged kernel $P_1$ is entrywise bounded by $\bar A$. Consequently for each fixed $h\ge1$ and each $c>0$,
$$
        \int P_1^h 1_{\{P_1^h\ge V^c\}}=o(1)                        \tag{13}
$$
by (11), since $k=o(V^c)$. Explicitly on the indicated set the integral is at most $(1-k/V^c)^{-1}\int E$ using the propagated error. The total mass of $P_1^h$ is bounded below by the retained list density raised to $2h$, and all endpoints lie in the same one of the $k$ original groups. Thus even a conclusion of escape from every bounded density threshold holds, by bounding the mass below a fixed $L$ by $L/k$.

For a prescribed length-$h$ outer word the possible final rows from a fixed row are contained in at most $k^h$ clusters, hence at most $V k^h\le R_0$ rows for all large orders. For $r$ synchronized starting rows the support per tuple has size at most $R_0^r$. Indeed sharing the inner letters only restricts the product support. By the same Cauchy and trace comparison as in §3 this gives $\sum_j\sigma_j(S_r)^p\gg_{r,p} V^r$ for every fixed $r,p>0$ with integral $r$. The synchronized mass is positive by Jensen on the retained list.

Finally the graph of [retained labels](retained-labels.md) preserves the value $a_0+\sqrt{s_0}$ on the left and $b_0c_0$ on the right. Each nonzero value has at most $n^2/V$ vertices on either side. Hence all paths in this graph have a common endpoint support of relative size at most $1/V$, even after arbitrary thinning. In particular the length-two conclusion with an exponent less than one holds here in units of $V$.

This construction distinguishes the spectral and path assertions even with all these additional features at once. A proof for actual triangles can still use their closure identity or the small angle defects. In particular (13) is not a counterexample to a half-regime statement.


## 7. Finite checks

[DATA] [Matrix tests](check_averaged_powers.py), seed 1157384, include 1,152 trace comparisons on 180 sample families, 164 of which contained noncommuting matrices. The first inequality of (1) was strict in 751 tests. Direct enumeration of 1,680 products verified 80 recurrences. The script also checked 36 mixed fourth moments, 72 averaged endpoint formulas and 1,008 compressed action estimates, using integers.

[Model checks](check_block_example.py), seed 1157386, use field sizes 64, 128 and 256 to test the shadow and trace identities. They checked 85,123 projection triples, 147,413 equal-angle pairs, 199 independent trace systems and 557,136 exact sign comparisons. All 5,040 sampled records after the trace restrictions met the stated hole and domain requirements and did not close. The separate block check at $V=4,k=2$ tested 4,096 row profiles, 256 projection cells and 47,456 three-key survivors after the nonzero restrictions and third-key trim only. The block check does not claim that the five independent traces can be imposed in a field of size four. The finite computations do not prove the limit statements.

