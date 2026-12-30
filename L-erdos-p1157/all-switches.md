# Switching in every entry direction from one subcubic box count

[PROOF, provisional hand proof] Suppose $\min(C_X,C_Y,C_Z)=o(n^3)$. Fix **any** of the three entry parts, say $Z$. Use moves of both types and with arbitrary restrictions as in [universal switching §1](universal-switching.md). Then (2) there holds for this choice of entry part, without requiring that it minimizes the count.

In particular for each part there is a sign on all the cells such that the following holds for all laws of these maps with domain included in the probability and with $\Pr(Me=e')\le C/n$ for every ordered cell pair. The expected number of pairs where the sign fails to transform by the type of the map is $o(n^2)$. The sign is chosen before the laws. There is a possibly different sign for each entry direction. All three are available on the same host.

## 1. Three negative arcs

Work on a list of $O(n)$ negative maps. In coordinates the action on the cells with letter $x$ is
$$
          (a,d)\mapsto (c,b)=(P_i(d),Q_i(a)).
$$
The two coordinate functions are partial injections and the output has the input letter. Include inverses. Put an undirected edge between different cells on a letter matching if the transition is realized by a map of the list. We claim that summed over letters the number of ordered triangles is $o(n^4)$. Here no bound on repeated transitions in the list is needed.

Indeed each map uses the two crossed grid positions
$$
                   q=(a,b),\qquad v=(c,d)=V_x q .
$$
They belong respectively to the graphs of $Q_i$ and of $P_i^{-1}$. These two graphs each have at most $n$ positions. The sum of position loads over the whole grid and both roles is $O(n^2)$. Discard any position with load above a fixed $K$, in either role. Each discarded position costs at most $n$ ordered moves in a given role and each move at most $O(n)$ triangles. Thus if the triangle assertion fails we can retain $\Omega(n^4)$ ordered triangles for sufficiently large fixed $K$. For every retained oriented edge choose one witnessing map. Record at the first crossed position its index among the at most $K$ available first-role maps there.

Order a triangle on the matching $x$ so the three crossed positions in row-column order are
$$
                   (t,v_0),\quad (u,v_0),\quad (u,d_0),
                   \qquad d_0=M_xt .
$$
Here $v_0$ is the matched column of the third row, and $M_x$ is the matching $X\to Y$. Keep a frequent triple of the three recorded local indices. At fixed $u,v_0$ apply ordinary triangle removal to the edge-disjoint triangles $(x,t,d_0)$ from these records as in [binary six §2](binary-six.md). This gives $\Omega(n^5)$ tuples $u,v_0,t,d_0,x,y$ with the $x$ marks and $y$ marks at all three positions. At each position $q$ the two second-role outputs $V_xq,V_yq$ belong to the **same** second-role graph since the first-role index is local to $q$ and agrees. Both outputs are retained positions.

The relation on two retained outputs of belonging to a common second-role graph has at most $K$ completions of any three of their four coordinates. The specified whole output is in at most $K$ graphs, each a partial matching. This is the only property of the heavy relation used in [matched paths (2)](matched-paths.md). Alternatively, delete tuples where at some slot the two outputs have $m_E<\tau n$. There are at most $K n^3$ output pairs in the relation, costing at most $K\tau n^4$ ordered two-step paths at that slot. Each path fixes $q,x,y$ and leaves at most $n$ choices, including at the third slot where $x,d_0$ determine $t$. Choose $\tau$ small enough to keep positive mass. The remaining triples of slots violate matched paths (2) on the real diagonal $d_0=M_xt$. This proves the claim.

## 2. Arbitrary negative laws

Consider any probability law on negative maps, and put $p(e,e')=\Pr[Me=e']$. For each fixed $\eta>0$ the pairs with $p(e,e')\ge\eta/n$ have $o(n^4)$ triangles summed over letters, after symmetrization. Indeed use the equal mixture with the inverse law. Three independent batches each of $n$ samples hit the three respective edges of each such triangle with joint probability at least $(1-\exp(-\eta/2))^3$. A violation would contradict §1 on some lists of size at most $6n$ including inverses. This applies also to compositions with arbitrary partial domains. No finiteness of the original sample space is needed.

## 3. Combining both signs

Return to lists of at most $Cn$ maps of either type in which each ordered pair is used at most $C$ times, enlarging $C$ after adjoining inverses. Put the available signs on the corresponding undirected edges in the cell matchings. Ignore loops. We verify the negative closed-walk estimate (4) of universal switching in this setting.

Suppose a fixed signed pattern of length $l\ge2$ of product $-1$ gives $\Omega(n^{l+1})$ ordered closed walks. Split it into the first $l-1$ steps forward and the final step backwards. They have opposite signs. The resulting two path families have bounded pair loads of at most $C^{l-1}n^{l-2}$ and $C$ respectively, by choosing all but the last map. For each family take independent uniform indices at the indicated signs, padding each list to $\lceil Cn\rceil$ with empty maps. Compose on the sequential domains. Denote the two transition probabilities by $p_+,p_-$. Each is $O_l(1/n)$ and
$$
                       \sum_{e,e'}p_+(e,e')p_-(e,e')=\Omega(n).
$$
Indeed every walk contributes at least one pair of index words, and the endpoints and words recover the walk. There are at most $n^3$ ordered pairs with the same letter. Thus for some fixed $a>0$, $\Omega(n^3)$ pairs have **both** probabilities at least $a/n$. Symmetrize each law by inverse mixing to obtain an undirected graph $H$ of this size with both lower bounds $a/(2n)$.

On each letter graph let $c(e,f)$ count common neighbours in $H$. There are $\Omega(n^4)$ ordered triangles on pairs with $c(e,f)\ge b n$ for a sufficiently small fixed $b>0$. In detail, for adjacency $A_x$ at letter $x$, padded to $n$ vertices,
$$
  \sum_x\sum_{e,f,g}c(e,f)c(f,g)c(g,e)
       =\sum_x\operatorname{tr} A_x^6
       \ge\sum_x\big(n^{-1}\textstyle\sum_{e,f} A_x(e,f)\big)^6
       =\Omega(n^7).
$$
Triples with a repeated vertex cost $O(n^6)$, and those with a factor below $bn$ cost at most $3bn^7$. Each remaining pair has probability at least $ba^2/(4n)$ under an independent positive map followed by a negative map. These compositions are negative, contrary to §2. This also handles two opposite signs available on the same pair in the original list.

The cut construction in [universal switching §§3–4](universal-switching.md) now gives the asserted sign and the single exceptional set of $o(n^3)$ ordered pairs. In particular its greedy covering uses at most two signed arcs per ordered pair before adjoining inverses, as required in the present §3.

## 4. Consequences and comparison

All the coordinate-map deductions in universal switching §§5–6 can now use any entry part. For example, on a pair of rectangles with the same ordered entries in transposed order, corresponding cells have opposite signs for that entry part except on $o(n^5)$ pairs. For parallel rectangles the signs agree outside the same size of error. The first statement also gives [light moves (1)](light-moves.md) directly. Indeed write the two arrays
$$
       \begin{pmatrix}x&i\\ k&j\end{pmatrix},
       \qquad
       \begin{pmatrix}x&k\\ i&j\end{pmatrix}
$$
on rows $a,r$ and $c,t$ and columns $d,s$ and $b,v$ respectively. Given $r,t,j$, the columns $s,v$ are fixed. From $d$ obtain $k$ at $r$ and then $c$ at $v$. From $a$ obtain $i$ at $s$ and then $b$ at $t$. This is a negative map from $(a,d)$ to $(c,b)$ on its valid domain. Given the two cells, choose $r,t$ to fix $k,i,v,s,j$ if possible. Uniform indices thus have load at most $1/n$. These are exactly the three-step alternatives to the move on the two crosses of the two $x$ cells. Consequently the three simultaneous colour bits of light moves can be the three universal signs just constructed. The independent proof in that note avoids composition of maps.

As a further example, count ordered boxes whose two equal-letter cells have the same sign, allowing repetitions. For any relation on the **other two letters** of size $O(n)$ there are $o(n^3)$ such boxes with the two letters in the relation. In fact for crossed letters $i,k$ use $b=M_i a$ and $c=M_k^{-1}d$ in the negative map above, without auxiliary rectangle rows. Uniform indices in the relation padded to at least $n$ have load at most $1/n$ since the two cells determine both letters. This does not control all pairs of other letters. In particular the proof of the switching assertion for a prescribed part does not prove that the box count in that part is subcubic.

## 5. Cubic patterns

With the three bits from §3, the monochromatic conclusion of universal switching §6 for simple three-edge-connected cubic patterns holds under $\min C=o(n^3)$. In the nonplanar case the invoked grid transfer and grid crosses force **all** three directions, so the one small count suffices. In the planar case the same two-path test works at each edge, using the corresponding bit. If also $\liminf\nu_E>0$ for the ordinary octahedron density, [face triangles §4](face-triangles.md) therefore gives the same exact division under this weaker box hypothesis. One class attains the maximum order for every fixed alternating-face pattern. In every class the other fixed patterns have vanishing count in the maximum-order normalization. Neither this conclusion nor the proof gives a rate of decay.

[DATA] [Checks](code/check_codex_light_moves.py) tested 42,500 slots with identical local map indices in the traded triangles, including 9,480 with distinct letters and multiple candidates as well as loads and the finite sixth-moment comparison on 44 boards. No asymptotic inference uses the sample.
