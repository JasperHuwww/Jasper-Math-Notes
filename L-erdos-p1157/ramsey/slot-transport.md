# Small costs after matching transports, with independent signs at the puncture

[PROOF, provisional, 2027-01-01 UTC] This is a different inner rule for [the raw logarithm construction](raw-logarithm.md). It retains logarithmic sharpness of the weighted information test even under small one-shift costs at every fixed transport length. The common-key projection and information consequence are in [shared pin](shared-pin.md). We use the notation of [transported degree §§1–2](../transported-degree.md) and [transported overlap §§1–2](../transported-overlap.md).

## 1. Statement

For odd $m\ge3$ and $q$ a power of two at least two, let
$$
     \ell=q^2,\qquad h=2^\ell\ell,\qquad n=m h^{3m}.
$$
There is a full Latin table with two half-regular colours satisfying the following on each colour in every orientation. Use $S_j$ for the raw one-shift success after $j$ simultaneous matching transports on a pair of draws from one page. Any sequence of parts is allowed. At each step the matching letter on the unused part is fresh uniform, and the final one-shift test also uses a fresh letter. Drop undefined moves without renormalizing. Let $\eta$ be the raw negative four-corner mass and $K$ the trace of any raw transition. Then
$$
 \boxed{\quad \eta\le12/m,\quad K/n\le 3/m+1/\ell,\quad
          S_j\le 3/m+1/\ell+(j+1)(1/q+(9+j)/m).\quad}               \tag{1}
$$
In particular all fixed lengths are small simultaneously as $\min(m,q)\to\infty$, and so are lengths $j=o(\min(\sqrt m,q))$. At $m\asymp q$ the fixed-length bound is $O_j((\log n)^{-1/3})$. At fixed $q$ followed by sufficiently large $m$, then diagonalizing in $q$, the weighted sharpness (1) of [raw logarithm](raw-logarithm.md) holds with these small costs. Indeed $H_B\le S_0$, and the same support and information estimates apply. We make no claim of the trimmed count estimates from that note for this different table.

The seven-slot and shifted fifteen-slot tests instead satisfy
$$
       S_7^{\rm punct}\to 2^{-10},\qquad
       S_*\to 2^{-18}                                    \tag{2}
$$
as $\min(m,q)\to\infty$. The superscript distinguishes the first test from seven successive transports in (1). In fact the three shadow signs at either target are jointly uniform up to $o(1)$ in the original mass scale. The two signs involving the changed endpoint at a one-shift test are nearly always opposite. Thus small raw $\eta$ and small $S_j$ for every fixed $j$ together do not imply small $S_*$. The unrestricted genuine hit count is cubic. This is a limitation of inference from these tests.

## 2. A table with coupled indices

Let $W=\mathbb F_q^2$ additively, with $|W|=\ell$. Write $e_i$ for the coordinate vector at $i\in W$ in $\mathbb F_2^W$. Set $\sigma(v)=\sum_i v_i i\in W$, an additive map because the characteristic is two. Every binary vector is uniquely $c+e_s$ with $\sigma(c)=0$, $s=\sigma(v)$. This decomposition includes the coordinate at $0$. Take
$$
                  H=\mathbb F_2^W\times W .
$$
Each part has an index in $\mathbb Z/m$ and an $H$-value at every position $(U,i)$ for $U\in\{X,Y,Z\}$ and $i\in\mathbb Z/m$. The indices of a cell sum to zero. At each of the three positions named by its part and its index use the following rule. Elsewhere the three values sum to zero.

For every part $U$ at the base cell choose a line $C_U\le W$ over $\mathbb F_q$. Choose these so that at a fixed vertex of the base table, its own lines in the $m$ incident cells use each of the $q+1$ lines at most $\lceil m/(q+1)\rceil$ times. The three roles have separate choices, so distributing cyclically at every vertex suffices. For each $V\ne U$ take an additive linear map $L_{UV}$ with image $C_U$ and kernel $C_V$. Such a map exists by a vector-space quotient. The first subscript is the recipient.

At the position named by $U$, its own value is
$$
     B_U=(c_U+e_{s_U},t_U),\qquad \sigma(c_U)=0 .
$$
Call $s_U$ its slot. Fix an order of the other two roles, calling the first $p=(v,r)$ and the second $w$. Set
$$
 \begin{split}
   i_U&=s_U+r+\sum_{V\ne U} L_{UV}s_V,\\
   w&=(v+c_U+e_{i_U},\,r+t_U),\\
   b_U&=\sum_{i\in s_U+r+C_U} v_i\pmod 2 .
 \end{split}                                                     \tag{3}
$$
The total colour is $\sum_U b_U$ modulo two. In (3) the other slots are read at their **own** positions. For a missing part $U$, at its own position $p,w$ are given. Their sum recovers $c_U,i_U,t_U$ by the syndrome decomposition and hence $s_U$ from the known other slots. Then the remaining positions are solved by (3) or addition. Thus each pair has a unique completion.

Three pair readings of $b_U$ will be useful. For a coset $D$ write $v[D]=\sum_{i\in D}v_i$ modulo two. At this position let $p=(v,r), w=(v',r')$. The readings for the pairs $(B_U,p),(B_U,w),(p,w)$ are respectively
$$
     v[s_U+r+C_U],\qquad
     1+(v'+c_U)[s_U+r'+t_U+C_U],\qquad
     v[\sigma(v+v')+C_U].                                       \tag{4}
$$
The other slots disappear since the maps into $U$ have image in $C_U$. These identities hold as pair tests for arbitrary input pairs, even if a specified triple does not satisfy (3). Each pair test is balanced when the named letter is fixed and one of the opposite roles varies uniformly. Thus fixing any vertex of a base cell and varying a second, the overall colour is balanced, using the position named by the fixed vertex and independence across positions. This proves half-regularity.

The table also has at least $(1-1/m)n^3/16$ ordered genuine hits on exactly seven vertices per colour per orientation. To check the independent-bit argument of [raw logarithm §4](raw-logarithm.md) in the presence of coupling, first sample the two matched entries by choosing the pivot and both columns independently, and condition on different column indices. At $(Y,j)$ the second column supplies a uniform passive value and hence the second matched row there is uniform by the inactive sum. This passive value is used nowhere in solving other positions, including all named slots. It gives an independent fair bit at the cross with the first column by (4). The same holds with the two roles interchanged at $(Y,j')$. Neither passive value affects either matched colour. The two matched colours themselves are independent fair bits conditional on the pivot and indices by regularity. Their joint event therefore has probability $1/4$ and both prescribed crosses add a factor $1/4$. For distinct column indices $j,j'$ the new labels have different indices as $m$ is odd.

## 3. What raw pairs and fresh matchings do to a slot

Work initially in the full table and bound any restricted mass by dropping colour requirements. The index support argument in [raw logarithm §3](raw-logarithm.md) is unchanged because the inactive positions are additive. At each family a raw pair differs in at most four positions. Its output index $J$ is the alternating sum of the three key indices. Uniform key mass gives at most $1/m$ per index. Since the pair readings (4) are local, the same independent pair argument there gives $\eta\le12/m$.

For a page on $U$ call the key generic if $J$ differs from its three indices. The exception costs at most $3/m$. On a generic key the position $(U,J)$ is inactive on all three steps. Hence at closure the values $p,w$ have sum fixed by the key at that position. In particular $c_U,i_U,t_U$ are fixed, and the two closures from a common key have the **same** $c_U,t_U$. Their slots are independent uniform on $W$ before colour restrictions. Indeed condition on the entire key and on the initial input outside this one position. No active equation along the path reads that position, and the two other slots at closure are then known. The value $r$ in (3) is uniform by addition along the path. This argument also covers the reverse orientation by swapping the two opposite roles. The two full outputs therefore coincide with probability at most $1/\ell$, proving the trace estimate in (1). Equally, a prescribed coset of a line receives at most $1/q$ of a generic raw output law.

Consider two vertices on $U$ with common index, equal $c_U,t_U$ and different slots, with difference $d\ne0$. After $a$ transports allow them to differ in at most $4+a$ positions in each family. Match them through a fresh uniform vertex on a second part to the third part $V$. Except on probability at most $(8+2a)/m$, the two other active positions avoid the differences, since their indices are both uniform given the common index. Also $d\in C_U$ has probability at most $1/q+1/m$ by the line counts. Discard these exceptions.

At the position named by $V$ both opposite values now agree across the two completions. Formula (3) gives common $c_V,t_V$ and slot difference $L_{VU}d\ne0$ on $V$. The fresh matching vertex is the same at both completions. The only possible new differences are at the three active positions, as every other equation is additive. In family $U$ the active position was already in the difference set. In family $V$ and the remaining family at most one new position per family can enter. This proves the claimed support bound inductively.

At the final one-shift test use a fresh opposite vertex as before and complete against the first endpoint. Test the other endpoint against those two unchanged vertices. At the two positions named by the unchanged parts, the pair readings still agree because all three values at each position are unchanged. At the position named by $U$, the two changed readings in (4) are opposite. Indeed their sum modulo two is
$$
          1+(v+v'+c_U)[s_U+d+r+C_U]=1 ,
$$
since $v+v'+c_U=e_{i_U}$ for the first endpoint and $d\notin C_U$. Thus the two required pair colours cannot both occur for either chosen colour. Adding the initial loss $3/m+1/\ell$ and the errors $1/q+(9+2a)/m$ for $0\le a\le j$ proves (1). All probability bounds used fresh letters before restriction, with no division by the mass of earlier successful moves.

## 4. A free bit on the pair opposite each root

We give details for (2) to distinguish the one-shift identity from the diagnostic signs at three roots of a puncture. First consider the seven-slot experiment at $(x,y,z)$ with weights $G_7(x,y,z)/n^5$. Use the three equivalent readings described in [shared pin §1](shared-pin.md). In the $X$ reading there is a uniform key $D$ on $X$, an open path from $y$ to $z=P_Dy$, and an independent closure producing $x$. The input $y$ is uniform before restriction. With uniform weights on assignments in this experiment we can bound errors by dropping slot colours. The same is true in the other two readings. The target indices sum to zero by the base equations.

In any reading $U$, discard a nongeneric key at cost at most $3/m$. The position named by the root on $U$ is inactive on all three steps of its open path. The endpoint values $p,w$ there have the same sum as on the opposite closed page. Thus $c_U,t_U$ of the actual root agree with the values predicted by $p,w$. The root's slot is uniform before colour restrictions conditional on the key and the open path. Discard the event
$$
                  s_U+r+C_U=\sigma(v+v')+C_U                     \tag{5}
$$
at cost at most $1/q$. Recall that the line is at the target base cell. We retain all three good conditions together.

For any one $U$ add the same unit vector $e_\lambda$ to the binary components of the four opposite-part vertices along the open path at this position, leaving their $W$ tags unchanged. Use any fixed choice of $\lambda$ from the coset $\sigma(v+v')+C_U$, for example its first element in a fixed order. The position is inactive on those three slots. The formal vertices being changed occur only on the open path. Hence the slots retain their prescribed colours and satisfy their Latin rules. This is a bijection on **assignments** even with coincident values at different formal vertices.

It toggles the third reading of (4), for the pair opposite this root. The first two readings stay fixed since their coset is disjoint from the toggled coordinate. The two opposite values change together, so no sum, coset or choice of $\lambda$ changes. All conditions at the other two positions are unchanged. The three commuting involutions therefore give exactly equal masses to the eight possible sign patterns after the exclusions. In particular it would be incorrect to infer the sign of the third pair from the opposition of the first two in a local position.

## 5. The same test with a shift on a root

For definiteness move $y$ to $t$ with the independent raw $Y$ transition $B(y,t)$, so the new target is $(x,t,z)$. Apply the seven-slot exclusions before the shift (the row sums are at most one). Add the following exclusions.

* In the two added $Y$ pages require the common key to be generic. Require both pages to avoid the active root positions $(X,i),(Z,k)$ of the puncture, where $i,k$ are its row and label indices. The total additional loss here is $O(1/m)$. Indeed the marginal of the puncture on either pair $(x,y)$ or $(y,z)$ is at most $1/n^2$ by the open-path reading on the remaining coordinate: for each choice of two key letters the third is determined and the opposite page has at most $n$ choices. The $y$ marginal is at most $1/n$. For the nongeneric-key cost sum out the puncture using that last bound, leaving the ordinary raw two-page law. For the other exclusions freeze the two added pages with their shared $y$, and sum over at most four forbidden indices for the other root using the pair bound. The raw weights used here are the actual two-page weights, with no independence assumption conditional on $y$.
* At $(Y,J)$ the two added outputs have the same $c_Y,t_Y$ by genericity. Require the new named letter to miss (5) with the same opposite values. The charge is at most $1/q$. In fact for each fixed $y$ and specified slot coset the weight under the generic part of $B(y,\cdot)$ is at most $n\mathbb E_E\mu_E(y)/q\le 1/q$. This also holds for a coset specified by all the original puncture data. At the other two positions the values of $y,t$ agree by additivity in both added pages.

The involution opposite the $Y$ root does not move $y$ and requires no change in the added pages. For either of the other involutions the original path moves $y$. At the corresponding position add the same $e_\lambda$ on **all letters of two parts** in the two added pages, choosing $Y$ and one other part. This includes both $y$ and $t$ (the shared $y$ is changed only once). All eight slots there are inactive in this position, so addition and all colours persist. The moved target still undergoes the selected single toggle in (4). These bijections preserve both the original and the additional exclusions. This proves equal masses on the eight patterns up to discarded mass $O(1/q+1/m)$ in the shifted law too.

## 6. The masses before the sign tests

Each signed pair shadow has operator norm at most $1/\sqrt m$ in the uniform normalization. In fact two columns of different base indices have orthogonal sign vectors. At the position named by the first column its value is fixed, the opposite input is uniform, and the second column ignores this position. Formula (4) makes the first reading balanced and independent of all the other active inputs. Thus the normalized Gram matrix is supported on same-index pairs and has absolute row sums at most $1/m$ when the averaging operator is included. This works in all orderings.

Let $b_D$ denote the mass of a raw page on $X$. Its mean is the $YZ$ shadow rectangle density $1/16+O(m^{-1/2})$, by telescoping each edge to $1/2$ and using the operator bound on the resulting two unary functions. The proportion $d_D$ of the domain of $P_D$ is $1/8+O_{L^2}(m^{-1/2})$. Indeed start from the uniform submeasure and transport along the three fresh steps. At each step the input has every atom at most $1/n$ by injectivity. The error in halving its mass has mean square at most $1/(4m)$ by applying the signed shadow operator to its density. The total unshifted mass is therefore $\mathbb E_D b_D d_D=2^{-7}+O(m^{-1/2})$. Restricting to the single opposite shadow $H(y,z)=1$ gives exactly $\mathbb E_D b_D^2$ by closing the open path. Hence by §4
$$
      \mathbb E_D b_D^2=2^{-8}+O(m^{-1/2}+1/q),\qquad
      S_7^{\rm punct}=2^{-10}+O(m^{-1/2}+1/q).
$$
The second moment estimate applies to each axis.

For the shifted experiment use independent raw keys $D,E$ on $X,Y$, with masses $b_D,b_E$. Before the sign requirements its total mass is
$$
       \mathbb E_{D,E} b_D b_E\,\mu_E(\operatorname{dom}P_D).
$$
The domain mass differs from $b_E/8$ by $o(1)$ in mean square, as follows also from [transported overlap (3)](../transported-overlap.md). Indeed the three successive transports test a fresh signed degree at each step. For any one transported law, averaging its squared degree deviations on the two opposite parts is bounded by the associated one-shift success by [transported degree (2)](../transported-degree.md) with both arguments that law and all degree errors zero. Apply this at zero, one and two moves, then sum the three errors of halving. Thus the shifted mass is $\mathbb E b_D\,\mathbb E b_E^2/8+o(1)=2^{-15}+o(1)$ by independence. Dividing by eight for the required three signs proves (2). All assignment and mass assertions here are in the original table with repetitions allowed.

## 7. Local checks and scope

[Component checks](check_slot_transport.py) use the binary plane $q=2$ at $m=17$. They test 2,400 inversions, 9,600 good slot steps, and 800 simultaneous seven- and fifteen-slot comparisons on 100 eligible orbits from 4,375 sampled diagrams. The toggle tests preserve the entire word of slot colours, with arbitrary original colours, and invert the named assignments. They are tests of the finite maps, without claiming an empirical estimate of the asymptotic probabilities.

The lower bound on genuine hits from different base indices matters. A vanishing one-shift cost concerns a highly constrained law on matched pairs. Here this law omits the very pairs supplying the unrestricted cubic count. The sharpness of the logarithm concerns the weighted criterion, including the branch of small $S_j$. The additional hypothesis of small punctured or shifted success is a different regime.

## 8. Two different operations on transports

**Four-corner tests.** Start from any one raw pair matrix, transport both endpoints through the same independent fresh matching at each of $a$ steps and average, ending on $X$. Call the resulting matrix $P_a$. Likewise obtain $Q_b$ ending on $Y$. Each is substochastic in rows and columns by partial injectivity. Every surviving pair still has the same base index at both endpoints and differs at most at $4+a$ or $4+b$ positions in any family. This last assertion needs no good slots, since each step activates just one position of each family. Each common base index has mass at most $1/m$ in the law with matrix divided by $n$, by the last fresh matching or the initial key. Thus
$$
 \eta(P_a,Q_b)\le
   \frac{(4+a)+(4+b)+\min(4+a,4+b)}m .
$$
Indeed at the $X$ position require agreement of the column pair, at $Y$ of the row pair and at $Z$ of the pair with the smaller bound. The other independent index is uniform up to domination. By (4) agreement suffices. For arbitrary products of such averaged matrices on each axis one can sum this estimate over all pairs of factors, using cancellation on the grid as in [transported fourth §2](../transported-fourth.md). The bounds apply before any conditioning on survival.

**A change under survival conditioning.** Distribute lines cyclically as in §2, so every line receives either floor or ceiling of $m/(q+1)$. Fix any prescribed succession of parts. Write $M_j$ for the mass of pairs surviving $j$ transports, starting at raw mass $M_0\ge2^{-8}$. Put $p=1/(q+1)$, $a=(1-p)/2$ and $c=p/(1-a)=2/(q+2)$. Uniformly for $q\to\infty$, $q=o(m)$ and $j=o(m)$,
$$
 \begin{split}
   2^j M_j/M_0&=a^j+c(1-a^j)+o(1/q),\\
   2^{j+1}S_j/M_0&=c(1-a^{j+1})+o(1/q).                         \tag{6}
 \end{split}
$$
Here $S_j$ uses this same succession of parts. Given the two pages, all transports and the first actual entry of the final shift have survived, the success probability is $2S_j/M_j$. If $2^j/q\to u\in[0,\infty]$, this tends to $2u/(1+2u)$, with value one at infinity. For finite $u$ use $a^j\sim2^{-j}$ and for infinite $u$ use $a^j\le2^{-j}$. The limit is unchanged if physically equal endpoints are excluded, by $K/n=o(1/q)$ and injectivity.

To prove (6), multiply the weights by two at every transport and at the final test. A first endpoint always survives with probability $1/2$ even at a prescribed fresh base index, so these steps are substochastic on pairs. After removing nongeneric keys and initial equal slots at cost $O(1/m+q^{-2})$ in this scale, start with different slots. Call a step clean if the two other active positions avoid the differences. With common $c_U,t_U$ at the current named position the following alternatives hold on clean steps.

* For different slots and $d\notin C_U$, half the scaled weight survives a transport. In fact given the fresh index the two input colours on the new matching are independent fair bits. In (4) they use disjoint cosets on a fresh binary vector even after fixing its tag and all other positions. The next slots differ by §3. The final shift gives zero in this case.
* For $d\in C_U$, including $d=0$, all the scaled weight survives. Both readings involving the changed endpoint agree with their originals by the coincident cosets in (4), and the other positions agree. The new slots are equal since $L_{VU}d=0$. The final shift also succeeds with full scaled weight. Once the slots agree, a clean step keeps the complete difference support unchanged, since all three active positions agree and addition transports every other difference.

Ignoring the errors from unclean indices and line rounding therefore gives the column update on the two states (different, equal)
$$
                 \begin{pmatrix}a&0\\p&1\end{pmatrix}.
$$
The final test reads its second coordinate after one more update. Iterating from $(1,0)$ gives (6) without the errors.

For the errors, after $i$ clean moves the scaled mass still in the first state is at most $2^{-i}$. Its next unclean loss plus line rounding is $O((1+i)2^{-i}/m)$. The scaled mass first entering the second state after step $i+1$ is at most $2^{-i}(p+1/m)$, with support size at most $5+i$ per family. Its subsequent first unclean loss through the final test is at most $O((j+1)(5+i)2^{-i}(p+1/m)/m)$. These are upper bounds also on the effect of restoring bad paths by substochasticity. Summing and including initialization gives $O(q^{-2}+1/m+(j+1)(p+1/m)/m)=o(1/q)$. This proves (6). In particular the growing-length statement in (1) cannot in general be used on the conditioned pair law.
