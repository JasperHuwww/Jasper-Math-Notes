# Localizing a repeated translation by two reference symbols

[PROOF, provisional hand proof] The positive and negative errors in [chart corners (4)](chart-corners.md) have a lower bound with the multiplicity as a factor. In particular at quadratic four-edge count a single dense separated metric piece forces a superquadratic number of double **negatives** in every orientation. The proof first applies to the abstract records of [record projections](record-projections.md). It uses the two orders of multiplication in (3) and (6) of [record translations](record-translations.md), which are automatic on those records. These are different from the two descriptions of a whole marked table in [opposite products](opposite-products.md).

## 1. Finite lemma

There are four parts of size at most $M$, with records $(i,j,v,w)$ of which every pair of coordinates except possibly $(v,w)$ is a key. Three binary tests $A(i,k), B(v,k), C(w,k)$ are one at $k=j$ on every record. Assume one-separated symbol values $Z_v,Z_w$ in a group with bi-invariant metric and two lists $D_i,E_j$ with
$$
     \operatorname{dist}(Z_w,Z_v D_i)\le r,\qquad
     \operatorname{dist}(Z_w,E_j Z_v)\le r,\qquad r<1/8 .           \tag{1}
$$
Here separation is needed only within the $w$ part. Write $h(v,w)$ for the number of records at that pair. For every fixed $\delta>0$ there is $c_\delta>0$ such that
$$
 \sum_{v,w:\ h(v,w)\ge H}h(v,w)\ge\delta M^2
   \quad\Longrightarrow\quad
 \mathcal S=\sum_{(i,j,v,w)}\sum_k A(i,k) B(v,k) C(w,k)
                          \ \ge\ c_\delta H M^2                 \tag{2}
$$
for every $1\le H\le M$. Constants can be independent of $r<1/8$. The conclusion applies to every sublist, using its own multiplicities. In particular if a proportion $\delta$ is supplied by keys of multiplicity at least $H$ one can count using just that part.

## 2. Bins and blocks

Restrict first to the heavy keys in (2). Call the degrees of the first and second indices $d_i,e_j$. All but at most $\delta M^2/2$ of the retained records have both degrees at least $\delta M/4$. Draw **independent** uniform padded symbols $v_0,v_1$. Assign $i$ to bin $a$ if $(i,\cdot,v_0,a)$ is a retained record, and $j$ to bin $b$ if $(\cdot,j,v_1,b)$ is a retained record. Exclude unassigned indices. Each assignment is unique by a key. A record survives with probability $d_i e_j/M^2$. Thus some choice keeps $\ge\lambda M^2$ records, with $\lambda=\delta^3/32$. Keep the original bin sizes even if some vertices lose their last edge at this step.

Let $I_a,J_b$ be these bins of sizes $s_a,t_b$. Every nonempty size is at least $H$ since it is exactly $h(v_0,a)$ or $h(v_1,b)$. At these reference symbols the diameters of the $D_i$ or $E_j$ within a bin are at most $2r$, while distances between bins of the same axis are at least $1-2r$.

For a pair of bins use $V_{ab}$ for its used symbols $v$ and $u_{ab}=|V_{ab}|$. In a block $I_a\times J_b$, $v$ determines $w$ since candidates are at distance at most $4r<1$. Moreover at fixed $a$, two uses of $v$ must have identical $w$ and then the two $E_j$ values differ by at most $2r<1-2r$, so the $b$ bins coincide. The same holds at fixed $b$. Thus
$$
         \sum_b u_{ab}\le M,\qquad \sum_a u_{ab}\le M.              \tag{3}
$$
There is no assumption of a doubling constant, or of bounded overlap of balls of different radii in the ambient group.

Let $m_{ab}$ count records in a block. By the keys
$$
    m_{ab}\le\min(s_a t_b,s_a u_{ab},t_b u_{ab}).
$$
The three quantities on the right each sum to at most $M^2$ by (3). Discard blocks whose count is below $\kappa=\lambda/6$ times **any** of the three. At least $\lambda M^2/2$ records remain. In each remaining nonempty block the sizes $s_a,t_b,u_{ab}$ are within a factor $1/\kappa$ of each other and the count is at least $\kappa^3 L^2$ for $L=\max(s_a,t_b,u_{ab})\ge H$.

## 3. Count within one block

On the three parts $I_a,J_b,V_{ab}$ take the triangles $(i,j,v)$ coming from the block. The keys give edge disjointness. By graph triangle removal, after padding to $L$ the graph has at least $c(\kappa)L^3$ triangles, decreasing the constant also for bounded $L$. For any such triangle $(i,k,v)$, take the unique record $(i,j,v,w)$ supplying the edge $(i,v)$. The edge $(i,k)$ gives $A(i,k)=1$, while $(k,v)$ supplies $B(v,k)=1$ and $C(w,k)=1$ since $v$ determines $w$ within this block. Distinct triangles give distinct terms of the star sum, also across blocks. The contribution is at least $c(\kappa)H m_{ab}$. This proves (2).

The proof also gives the three lower bounds on the **block** counts, with the three pairwise products of part sizes as denominators. Within a retained block the table on $i,j,v$ is partial Latin. All conclusions remain valid if the initial sets of possible $v$ and $w$ have different names or are disjoint.

## 4. Paying by the actual equal crosses

Use the hypotheses and classes of chart corners §§1–3, with $M=n$. Write
$$
                    R_{\rm eq}=1+(C_0+C_1)/n^2.
$$
Uniformly for any thinning, if $\sum_{d,v,w:h_d\ge H} h_d\ge\gamma n^3$ then
$$
                    C_0+C_1\gg_{\gamma,\epsilon} H n^2 .          \tag{4}
$$
Indeed, a positive fraction in units of $n$ of the classes have heavy mass bounded below in units of $n^2$ by the class count and the individual upper bound. On a class take $D_i=Y_{l_i}^{-1}Y_i$ and $E_j=X_{p_j}^{-1}X_{x_j}$. The three cells give (1) at $r=2\eta$. Apply (2), add over classes and use chart corners (4). In particular $h_d/R_{\rm eq}$ is tight in occurrence measure.

For a dense piece, under $C_0+C_1=o(n^3)$ the lower half of chart corners (5) gives $h_d\to\infty$ in occurrence probability. Taking $H$ arbitrarily large in (4) at one fixed mass yields
$$
              (C_0+C_1)/n^2\longrightarrow\infty.                 \tag{5}
$$
In particular at $N=O(n^2)$ we must have $C_0/n^2\to\infty$ because $C_1\le n^2+12N$. For half density and $N=O(n^2)$ any permutation of the three axes satisfies the two subcubic error hypotheses. The metric equation admits every such rearrangement by cyclically permuting $X_x Z_v Y_i^{-1}\simeq 1$ or inverting the whole word. Thus the double-negative conclusion holds in all three orientations. Nothing here turns the double negatives themselves into four-edge sets.

For example, write $T=\sum_{x,i,v}F(x,i)H(i,v)G(x,v)$, the number of triangles of the three shadows, and $d_i$ for the real degree of label $i$. The exact identity
$$
                C_0-C_1=\sum_i d_i^2-2T                          \tag{6}
$$
follows by expanding the two negative factors at a matching. Thus $\sum_i d_i^2-2T=\omega(n^2)$ at $N=O(n^2)$ and half density on any sequence admitting a dense piece, even though its size is $o(n^3)$.

## 5. Conditional consequences

In the quadratic half regime, if even one of the three deficits (6) is bounded above by $O(n^2)$, the ordinary octahedron count is $o(n^5)$ in each of the three orientations. Otherwise [Gowers–Long, Theorem 1.9](https://arxiv.org/pdf/1904.08732#page=9) at the fixed precision of chart corners would yield a dense piece on a subsequence, contradicting (5). As in [neighbour octahedra](neighbour-octahedra.md) this gives for any vanishing threshold $\lambda_n$ and any label part
$$
                 \#\{(i,j):K_3(i,j)\le\lambda_n\}=o(n^2).         \tag{7}
$$
Indeed a contrary graph of positive lower density on a subsequence would supply a positive normalized ordinary octahedron count by (2) there. No estimate that (6) is always $O(n^2)$ is used or proved.

For the grouped setting of [record translations](record-translations.md), keep its same dense sublist and take $M=\Theta(m)$. For clarity, write $C_0$ for the global number of double negatives in the orientation of its three tests. The two charges in [record projections §1](record-projections.md) sum to at most
$$
                   O\big(n^2(n^2+N)+nm C_0\big).
$$
At a positive fraction of the $n^4$ record mass in keys of size at least $H$, (2) on $\Omega(n^4/m^2)$ dense fibres gives a lower bound $\gg Hn^4$. Thus at quadratic $N$ we have
$$
                  H\ll 1+m C_0/n^3.                              \tag{8}
$$
The lower tail there therefore forces $m C_0/n^3\to\infty$. This holds separately at any of the scales $m$ supplied by the fixed-energy bands in [label tiles](label-tiles.md) whenever the full record construction applies.

## 6. Finite accounting

[DATA] [Checks](code/check_codex_translation_blocks.py) on 24 small masked permutation tables verified the two-reference average, both disjointness estimates, the three size budgets, and the injection into the three-test sum for 128,517 block triangles, including 97,621 recombined triangles. The full relations were tested as well as restrictions with a missing cross. The finite shadow identity (6) held on the masked tables. These tests do not establish the asymptotic graph removal step.
