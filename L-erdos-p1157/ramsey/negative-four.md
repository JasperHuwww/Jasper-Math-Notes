# A single colouring law below the independent benchmark on all three linear four-edge types

[PROOF and finite arithmetic, provisional, priority independent review] This is an upper comparison for the minimum monochromatic count. It applies on arbitrary linear hosts without a typicality assumption. The calculation uses a symmetric function on three vertex labels, with an independent term involving signed permutation matrices.

## 1. Statement

Let $r\ge3$ and $H$ be any finite linear $r$-uniform hypergraph. For a palette of $k\ge2$ colours set
$$
          B_r=20\binom r3+3(r-3)\binom r2,\qquad
          \Delta_r=5/B_r^4 .
$$
There is a random colouring with uniform one-edge marginals for which **every** set of four distinct edges spanning at most $4r-5$ points has monochromatic probability at most
$$
                 k^{-3}\left(1-\frac{2\lfloor k/2\rfloor}{k}
                                                     \Delta_r\right).   \tag{1}
$$
In particular $\Delta_3=1/32000$. For any prescribed nonnegative weights on the target sets there is a deterministic colouring with total monochromatic weight at most (1) times the total target weight. The same deterministic choice need not work for different weight assignments. This gives a strict improvement over the independent-colouring expectation whenever there are targets of positive weight. No optimality claim is made.

For the shape classification count the deficit $\sum_v(d_v-1)$ within the four edges, restricting to used vertices. It is at least five and is at most $\sum_v\binom{d_v}2\le6$. A point on four edges would consume all six pairs and give deficit three. A point on three consumes three pairs. To reach five, every edge through that point must also meet the fourth at a distinct point. This is a sail with private vertices added. With all degrees at most two, the graph of intersecting edges is either $K_4$ (Pasch) or $K_4$ minus an edge (split Pasch). In the three types each edge has at most three nonprivate points.

## 2. A symmetric three-point score

Give each vertex an independent label. Its first component consists of two independent uniform signs $X,Y$, and put $Z=XY$. Write
$$
 P(i,j)=X_i X_j+Y_i Y_j-Z_i Z_j,\qquad
 Q(i,j,k)=\sum_{\{a,b\}\subset\{i,j,k\}}P(a,b)
             +2\sum_{(a,b,c)} X_a Y_b Z_c ,
$$
where the last sum is over all six orders of the three positions. Here positions are distinct even if labels coincide. The average over one position gives $P$ on the other two. Averaging over any two gives zero. The $64$ ordered label choices give $Q=-1,3,-9,15$ with counts $24,24,12,4$ respectively.

Independently, each point has a uniform type in $\{1,2,3\}$, a uniform index in $\{0,1,2,3\}$ and a fair sign $\epsilon$. For an edge with all three types different read the indices in type order as $(i,y,z)$ and put
$$
             J=\epsilon_1\epsilon_2\epsilon_3\, A_i(y,z),
             \qquad A_i=U_i H_4 ,
$$
using their three signs. Otherwise put $J=0$. Here $H_4(y,z)=(-1)^{y\cdot z}$ using the two binary coordinates, and $U_0,U_1,U_2,U_3$ are the real signed permutation matrices for left multiplication on the quaternions by $1,\mathbf i,\mathbf j,\mathbf k$ in that basis. This is symmetric in the three input labels. The matrices $U_iU_j^\top$ are skew orthogonal for distinct indices and identity for equal indices.

Use the score
$$
                    K=Q+(20-|Q|)J .
$$
It is bounded in absolute value by 20. The extra term has conditional mean zero on every proper subset of the three positions by its independent signs. Hence $K$ has the same two-point and one-point projections as $Q$.

## 3. Fourth products

We first calculate on triples, using the following ordered lists of sets of positions.
$$
\begin{array}{c|c|r|r}
 & \text{positions} &\mathbb E\prod Q &\mathbb E\prod K\\\hline
 \text{Pasch}&012,\ 034,\ 135,\ 245&57&-17927/2304\\
 \text{split Pasch}&012,\ 034,\ 135,\ 246&-5&-5\\
 \text{sail}&012,\ 034,\ 056,\ 135&-12&-12
\end{array}
$$
Here products run over the four triples and expectations are over independent vertex labels.

For a reproducible finite calculation of the third column, list the four vectors $(X,Y,XY)$ in lexicographic order on the first two signs. For each of the $4^v$ strings on the $v$ displayed positions substitute those vectors in $Q$ and add the four-factor products. The sums are $233472,-81920,-196608$, with $v=6,7,7$. For the first row the analogous sum of $\prod(20-|Q|)$ is $257912640$. The full integer loops are in [check_negative_four.py](check_negative_four.py).

Here are additional symbolic checks of the last two rows. For the split, integrate the two private vertices to obtain the matrix $P$ on the crosses. On the two arms expand the two common-pivot slices of $Q$. In the orthonormal basis $X,Y,Z$ the nonconstant part on both indices of each slice has diagonal $(1,1,-1)$, with off-diagonal entries $2Z,2Y,2X$ on pairs $XY,XZ,YZ$ evaluated at the pivot. Terms constant in one index vanish against $P$. The crossed pairing is therefore $3+8(1-1-1)=-5$. For the sail integrate the three private vertices. The three resulting $P$ factors paired with the fourth $Q$ leave only its six ordered three-coordinate terms. Each costs $-2$ because $XYZ=1$ pointwise and the $Z$ coefficient in $P$ is negative.

In the expansion with $J$, a contributing subset of the four triples must have even degree at every point by the fair signs. Only the full Pasch admits a nonempty such subset. Indeed the split has private points on both crosses, and the sail has private points on its three spokes. On the Pasch all degrees are two and the intersection graph is connected.

For that full term the three types on the six points must give a proper three-edge-colouring of $K_4$ and there are six such assignments. Given those types, and the two indices $i,j$ on the first type, the matrix product mean over the other four indices equals
$$
              4^{-4}\operatorname{tr}\big((A_i A_j^\top)^2\big)
              =\begin{cases}1/4&i=j,\\-1/4&i\ne j.\end{cases}
$$
This uses $H_4 H_4^\top=4I$. Averaging gives $-1/8$ conditionally on proper types and hence $-1/972$ overall. Independence of the first component gives the corrected Pasch product
$$
                57-\frac{257912640}{4096\cdot972}
                       =-17927/2304<-5 .
$$
Thus the three fourth products are all at most $-5$.

## 4. Private points and arbitrary palettes

On an $r$-set $E$ define
$$
       K_r(E)=\sum_{\substack{T\subseteq E\\|T|=3}}K(T)
                   -(r-3)\sum_{\substack{P'\subseteq E\\|P'|=2}}P(P').
$$
The bound is $B_r$. After averaging over private vertices its projection onto any specified triple is $K$ on that triple, since each retained pair contributes $r-3$ extra times from triples containing one averaged point. The projection on a pair is $P$, and on at most one point zero. Thus when multiplying the four scores on an expanded type, private points can be integrated first. The resulting product mean is exactly the corresponding one in §3. Also the mean of a pair of different scores vanishes because the two edges meet in at most one point.

Pair off the colours. On each edge, conditional on the vertex labels, give the two colours of each pair probabilities $(1+K_r/B_r)/k$ and $(1-K_r/B_r)/k$, with a remaining singleton at probability $1/k$. Use independent draws on the edges given the labels. The probabilities sum to one and have uniform means. For each pair the odd terms in the monochromatic probability cancel, the pair contributions vanish, and the fourth term divided by $B_r^4$ is at most $-\Delta_r$. This proves (1).

In particular, on every triple system with linearity, two colours can keep the total below $(1-1/32000)/8$ times the number of targets in the weak sense of (1). For a hypothetical lower bound on the asymptotic minimum this excludes the independent benchmark itself. The statement says nothing about a vanishing monochromatic proportion.

## 5. All common cores at once in partial Steiner systems

Fix $r>t\ge2$ and let each $t$-set belong to at most one block. Put $s=r-t+2$ and $h=\binom r{t-2}$. For each $(t-2)$-set $A$ make an independent copy of the label experiment on all points outside $A$. Use the normalized score
$$
      V(E)=\frac{1}{h B_s}
            \sum_{\substack{A\subseteq E\\|A|=t-2}}
                           K_s^{(A)}(E\setminus A).
$$
It is in $[-1,1]$. Use the colour probabilities of §4 with $V$ in place of $K_r/B_r$. For any four blocks spanning at most $4(r-t)+t+1$ points their monochromatic probability is

* at most $k^{-3}(1-(2\lfloor k/2\rfloor/k)\Delta_s/h^4)$ when they share a $(t-2)$-set,
* exactly $k^{-3}$ otherwise.

Indeed the mean of an individual summand vanishes. For a common index $A$ in two different blocks, after deleting $A$ they intersect in at most one point. Hence their two scores have product mean zero. Different indices give independence. In the fourth moment every index pattern other than one index throughout has either a singleton or two pairs, so its contribution vanishes. A common index throughout gives four residual edges of a linear $s$-graph with span at most $4s-5$, to which §§1–4 apply. There is at most one such core. Otherwise all four blocks would share $t-1$ points and the span would be $4(r-t)+t+3$ by the packing property. This proves both assertions including the absence of an adverse contribution on the other types. In the uniform-host setting of [typical four](typical-four.md), the gain is therefore at least a fixed positive multiple of $n^{t+1}$ in expected total count relative to independent colouring, with high probability over the host for fixed parameters.

## 6. Prior overlap and verification

[Conlon, Lee and Sidorenko, Extremal numbers and Sidorenko's conjecture, Theorem 4.1 and Example 4.3](https://arxiv.org/pdf/2307.04588#page=10) already give non-commonness for the Pasch itself. Their Proposition 4.6 supplies a simultaneous negative test for a finite collection of non-positive hypergraphs. Negativity of the fourth product alone does not impose the vanishing lower projections used here. The split and the sail have private points, so applying the degree-one cancellation used to isolate the Pasch would lose precisely their contributions. The check here concerns the displayed common score with zero one-point projections, explicit constants and the core average. We have not established priority for those refinements.

[DATA] The integer checker verifies the 16 matrix contractions, both projections, the even subsets, the six proper type assignments and all $4096+2\cdot16384$ first-component label strings. It gives the three normalized fourth moments $-17927/368640000,-1/32000,-3/40000$ in the order of §3. These are moments of the normalized scores. For two colours, add one and divide by eight to obtain monochromatic probabilities.
