# Prediction on two matching moves and the two real diagonals

[PROOF, provisional hand proof, 2026-12-29] We use the [two-prediction criterion](paired-directions.md#2-a-criterion-with-two-arbitrary-predictions), including the other two orientations in its §8. The letters are in $X$ and their matchings are $P_x:Y\to Z$. For a partial Latin table $E$ write $N$ for the number of unordered four-cell sets on at most seven points and $C_X,C_Y,C_Z$ for the three ordered box counts. The paths in this note require no extra cell at either end.

## 1. The graphs and their diagonals

For $i=(x,b)$ let
$$
 A_i=\operatorname{dom}P_x\cap\operatorname{dom}P_b,\qquad
 B_i=\operatorname{im}P_x\cap\operatorname{im}P_b.
$$
Use unnormalized sizes $a_i,b_i$. At every $(t,d)\in A_i\times B_i$ put
$$
       \alpha_i(t)=(P_xt,P_bt)=(r,s),\qquad
       \beta_i(d)=(P_x^{-1}d,P_b^{-1}d)=(c,y).
$$
These are the initial and final coordinates of the two-move path $(r,c)\to (s,y)$ using $x,b$ in order. The **endpoint multiplicity**
$$
 m(r,s,c,y)=\#\{(i,t,d):\alpha_i(t)=(r,s),\ \beta_i(d)=(c,y)\}
$$
is different from the multiplicity at a triangle tip. At fixed $\alpha,c$ its sum over $y$ is at most $n$, since giving $x$ determines $t,b,d$. The same statement holds if any one of the four coordinates is summed out, using either matching or its inverse.

For fixed $\tau>0$ draw the bipartite graph $W_i$ of all positions with $m\ge\tau n$. Any subgraph of this graph is also allowed. Thus any three coordinates at a drawn position specify a list of at most $1/\tau$ values for the fourth, common to all $i$. For a list of size $K$ predicting $y$ from $r,s,c$, successes outside these graphs cost at most $K\tau n^4$ in total when using the full graphs. The result holds equally for the other three output choices.

There are two partial matchings between $A_i$ and $B_i$ given by
$$
                      e=P_b u,\qquad e=P_x u.                     \tag{1}
$$
They are restrictions to the indicated domains. Write $J_i$ for any matching chosen from the union and $k_i$ for its size.

## 2. A forbidden three-step walk

If $\min(C_X,C_Y,C_Z)=o(n^3)$ then
$$
 \sum_i\sum_{(u,e)\in J_i}\ \sum_{t\in A_i,d\in B_i}
                  W_i(t,e)W_i(t,d)W_i(u,d)=o_\tau(n^5).           \tag{2}
$$
The conclusion holds with the two matchings counted separately even if they overlap. It is an estimate on a sum of products. There is no assumption of uniformity on individual fibres.

Indeed first take $e=P_b u$. Let $z=P_xu$, $c_1=P_x^{-1}e$. The five cells are
$$
 (x,u,z),(b,u,e),(x,c_1,e),(x,t,r),(b,t,s).
$$
Fix $c_0=P_x^{-1}d$ by averaging. If (2) fails there are $\Omega(n^4)$ different such records for one $c_0$, since the fixed value determines $d$ given $x$. The first factor predicts $u$ from $r,s,c_1$. The second predicts $y_0=P_b^{-1}d$ from $r,s,c_0$. The last then predicts $z$ from $e,c_0,y_0$. The last two lists compose to give at most $\tau^{-2}$ candidates for $z$ given $r,s,e$. This proves the two predictions required by [paired directions (4)](paired-directions.md), and therefore forces all three cubic box counts. For $e=P_x u$ interchange $x,b$. The full graphs are unchanged by this reversal, by the involution $(r,s,c,y)\mapsto(s,r,y,c)$. Subgraphs may always be enlarged first.

The same proof excludes walks of every fixed odd length $2l+1\ge3$ from $e$ to $u$ along the graph, in units $n^{2l+3}$. Keep the first left vertex $t$ free. At each subsequent interior right vertex fix its first $\beta$ coordinate, and at each subsequent interior left vertex fix its first $\alpha$ coordinate. There are $2l-1$ fixed parameters. The next coordinate can be recovered by a bounded list at every step, using the last step for $z$ as above. The parameters and the five cells recover the walk, so averaging is valid even for repeated vertices. No corresponding deduction about a single edge on the diagonal has been made.

## 3. The loss

For every fixed list size $K$, if $S_i$ counts successes at $i$, then
$$
 \boxed{\quad
   \sum_i \left[S_i-a_i b_i+
             \frac{a_i b_i}{a_i+b_i} k_i\right]_+=o_K(n^4).
 \quad}                                                          \tag{3}
$$
The ratio is zero at two empty sides. The result is uniform over the lists and choices of matchings. In particular it applies if one retains an arbitrary set of letter pairs after the lists have been chosen.

To prove (3), take $W_i$ to be the successful positions of multiplicity at least $\tau n$. For the moment write $a,b,k$ for the two sizes and the matching size, $w$ for the number of drawn edges, $R_t,C_d$ for the two degrees, and $T_i$ for the summand in (2) at $i$. On an edge $(t,d)$, the sum $R_t+C_d$ is at most $a+b-k$ plus the number of matched pairs belonging to both neighbourhoods. Summing and applying Cauchy gives
$$
             (1/a+1/b)w^2\le\sum_t R_t^2+\sum_d C_d^2
                         \le(a+b-k)w+T_i.                        \tag{4}
$$
When $ab>0$ the excess over the claimed bound is at most $\sqrt{nT_i}$. Summing this error gives $o_\tau(n^4)$ by (2). Add $K\tau n^4$ and let $\tau$ decrease after the order tends to infinity.

This gives a direct lower bound at arbitrary density. Either one of the matchings in (1) has total size equal to the full triangle count of the three shadows, repetitions included. If this count is $p n^3$, then $a_i b_i/(a_i+b_i)\ge k_i/2$ and the total loss is at least $(p^2/2-o(1))n^4$. At fixed positive density $p$ has positive lower limit by ordinary triangle removal. The argument is internal to any chosen subtable.

## 4. At half density

Suppose now that $|E|=(1/2+o(1))n^2$ and $N=o(n^3)$. Then
$$
   \sum_i [S_i-n^2/32]_+=o_K(n^4),\qquad
   \sum_i(a_i b_i-S_i)\ge (1/32-o(1))n^4.                         \tag{5}
$$
Thus **at least half** of all actual two-move paths are missed in the limit, uniformly in the choice of a fixed list budget. Here one can even use a different omitted coordinate for each path if bounded lists for all four choices are supplied.

Indeed $a_i,b_i=n/4+o_{L^1(i)}(n)$ by the shadow cut estimates of [half cap §7](half-cap.md). For $x\ne b$, a conflict on the left of (1) means that both crossed $XZ$ pairs of the angle at $u$ are occupied. A conflict on the right means the same for the $XY$ pairs of the angle at $e$. The total number of conflicts is $o(n^3)$, counting $x=b$ separately. Each matching has total size $(1/8+o(1))n^3$ by the shadow triangle count. Deleting conflicting edges therefore gives $k_i=n/4+o_{L^1(i)}(n)$. This is where we use the two real diagonals together. Equation (3) gives (5). For the choice among four outputs only the discarded bound changes to $4K\tau n^4$.

The assertion is about two moves, not a direct estimate on six-edge relations. All constants in (2) and (3) are asymptotic. In particular replacing $K$ by an arbitrary diverging sequence is not justified by this proof.

## 5. A strict improvement at half density

In fact there is an absolute $\epsilon>0$ such that in the setting of §4
$$
 \boxed{\quad\limsup_n n^{-4}\sum_i S_i\le 1/32-\epsilon .\quad}     \tag{6}
$$
This holds for every fixed $K$, with the same $\epsilon$, including the choice among four outputs. The proof uses a second graph on the **letters** at a fixed intermediate position, in addition to the graphs on positions at a fixed letter pair.

Suppose otherwise. For a sequence approaching equality take two thresholds $0<\gamma<\tau$ such that the success loss upon restricting to multiplicity at least $\tau n$ tends to zero and $\gamma/\tau^2\to0$. Use the full graphs at both thresholds. We can arrange that (2) divided by $n^5$ tends to zero for both. More explicitly, on the $j$-th contrary half sequence take a fixed list budget $K_j$ and limiting upper success density at least $1/32-1/j$. Choose $\tau_j\le1/(4jK_j)$ and $\gamma_j=\tau_j^2/(2j)$. Then choose one sufficiently large order on that sequence where the success density is at least $1/32-2/j$ and both normalized errors are at most $1/j$. We also require the half and subcubic errors to tend to zero. This argument respects the order of quantifiers in (2). The bound (4) applies directly to the full graphs. Consequently both have total edge count $(1/32+o(1))n^4$, and they differ by $o(n^4)$ positions. Write $W$ for the graph at $\tau$.

### 5.1. Stability on positions

For almost all $i$ we may identify both sides via the matching $J_i$ from §4, with $o(n)$ vertices lost. On $h=k_i\sim n/4$ vertices the resulting directed graph has $(1/2+o(1))h^2$ edges and $o(h^3)$ triples of the form
$$
                   t\to u,\qquad t\to v,\qquad u\to v .            \tag{7}
$$
Here and below the assertion for almost all parameters follows by Markov, using the positive excess from (4) together with equality of the total mass for the lower bound. On this identified square (4) forces both degrees to be $h/2+o(h)$ in mean absolute error. Choose a vertex with outdegree $h/2+o(h)$ starting $o(h^2)$ triples in (7). Its outneighbour set has $o(h^2)$ internal edges. Both its total indegree and its total outdegree are $h^2/4+o(h^2)$, so both directions of the cut are full up to $o(h^2)$ errors. This accounts for all but $o(h^2)$ edges.

We obtain signs on the two sides with
$$
        D_{xb}(t,d)=a_{xb}(t)b_{xb}(d)=2W_{(x,b)}(t,d)-1
                     \quad\text{off }o(n^4)\text{ positions},     \tag{8}
$$
each factor balanced up to $o(n)$ in mean over the letter pair. Choose the signs symmetrically in $x,b$ since the full graphs and the union of (1) are symmetric. On matched positions choose the second sign opposite to the first at its partner. In particular
$$
                D_{xb}(t,P_xt)=-1                                \tag{9}
$$
off $o(n^3)$ exceptions where the evaluation exists. This assertion follows by construction on the matching. It is not a restriction of the error estimate in (8) to a thin diagonal.

### 5.2. Transitivity on letters

At fixed $t,d$ a letter $x$ is available if $P_xt$ and $P_x^{-1}d$ exist. It corresponds to the point
$$
                      v_x=(P_xt,P_x^{-1}d)\in Z\times Y .
$$
For fixed $t,d$ these points are distinct. In the symmetric grid graph join $(r,c)$ to $(d,t)$ for every letter $x$ with $(P_xt,P_x^{-1}d)=(r,c)$. The reverse step uses the same letter. The graph is simple allowing loops and has degree at most $n$. The number of common neighbours of $v_x$ and $v_b$ is exactly $m(r,s,c,y)$ in §1. Indeed a common neighbour recovers the two letters, and conversely.

Except for $o(n^5)$ choices of three available letters and $t,d$, the three signs in (8) do not have exactly one negative. To see this first require two multiplicities at least $\tau n$ incident to a common point $v$, and third multiplicity less than $\gamma n$. For each of $n^2$ choices of $v$ there are at most $n/\tau$ possible grid points at either other vertex, since the total two-step count from $v$ is at most $n^2$. The last two points admit fewer than $\gamma n$ common neighbours $(d,t)$, so the count is at most $(\gamma/\tau^2)n^5$ per ordering. Multiplicities in the intervening band cost $o(n^5)$ by the difference of the two graphs, leaving the third letter free. Replacing the three edge signs using (8) again costs $o(n^5)$.

### 5.3. Two possibilities on triples

For almost every ordered triple of letters, restrict $t,d$ to the product of their common domains and common images. Each set has size $(1/8+o(1))n$, and the six separate factors of the three signs in (8) are balanced on the corresponding sets up to $o(n)$. The same assertions hold for four letters, with $1/16$ in place of $1/8$. Indeed one additional independent letter restricts any bounded test on one side by a factor $1/2$ in absolute mean, by the corresponding shadow cut. Apply this successively, starting with the pair and its own signs.

On almost every triple one of the following holds, up to $o(1)$ probability for independent uniform positions on that product.

* **Parity.** The product of the three signs is $+1$.
* **Equality.** All three signs agree.

For the proof take independent sign vectors $A,B\in\{\pm1\}^3$ of the row and column factors, and pass to limits of their two eight-point laws. Every coordinate is balanced. By §5.2 no product $AB$ has exactly one negative in its support. If $---$ is absent, parity holds. Otherwise take a supported pair $a,b$ with $ab=---$. Every supported row is at distance $0,1$ or $3$ from $a$, since distance two would produce just one negative against $b$. The mean distance is $3/2$, so $-a$ is supported too. The same mean-distance argument on the columns gives $-b$ in their support, and a row at distance one from $a$ gives exactly one negative against $-b$. Thus only $\pm a,\pm b$ occur. This proves equality. Compactness of the two laws gives the stated approximate alternatives. They cannot both hold with vanishing errors because every product coordinate is balanced.

### 5.4. Consistency and contradiction

On almost every quadruple the preferred choices in §5.3 all hold on the common product of the four letters with vanishing error. The common sides have a fixed positive relative size. An equality triangle $123$ forces the three incident edge signs there to be the same balanced function $q$ up to vanishing errors. If $14$ agrees with $q$ in probability up to vanishing error, parity on $124$ or $134$ would force a constant positive edge, so both have equality, and then so does $234$. Otherwise both $124$ and $134$ must have parity, giving $24=34$ up to vanishing error. Now $234$ must have equality, which forces $14=+1$ up to vanishing error, again impossible. Formally one may take limits of the six-sign laws on any contrary sequence of quadruples, making the identities exact and retaining balance. Thus all four triples have the same type. Two independent triples can be connected by replacing one letter at a time. At each replacement the union is a uniform quadruple, so with probability tending to one the types of the independent triples agree. On a subsequence one type holds almost everywhere.

Finally restrict $d=P_x t$ for a triple $x,b,j$ of letters with all three available. Both the parity identity and the two pairwise identities specifying equality are products of a row and a column sign. If such a product equals $+1$ on $1-o(1)$ of a product of two sets of linear size, each factor equals a common constant off $o(n)$ positions. The identity therefore holds on all but $o(n)$ edges of **any matching** between those sets. Apply this to $P_x$ and then (9) at $xb$ and $xj$. We conclude that $D_{bj}(t,d)$ has one fixed sign, positive in the parity case and negative in the equality case, off $o(n^4)$ choices. The choices in question are exactly
$$
             t\in A_{(b,j)},\quad d\in B_{(b,j)},\quad H(t,d)=1 ,
$$
since the last shadow condition recovers $x$ uniquely. But by the $YZ$ shadow cut there are $(1/32+o(1))n^4$ such choices and the sum of $D_{bj}$ on them is $o(n^4)$ by (8) and the separate balances. This contradiction proves (6).

## 6. An explicit tolerance and consequences

One may take $\epsilon=10^{-34}$ in (6). Here are details with generous losses. All decimal constants are fixed. Vanishing errors in this section are taken at fixed thresholds.

Suppose along a subsequence the success density is at least $1/32-2\cdot10^{-34}$. Put $\delta=10^{-32}$, choose $\tau$ with $4K\tau\le10^{-34}$ and $\gamma=10^{-20}\tau^2$. Both full graphs have density at least $1/32-\delta/16$ in $n^4$ units. Their difference in these units is at most $\delta/16+o(1)$ by (4).

On the identified graphs of §5.1 put $p_i$ equal to the edge density and $e_i=(1/2-p_i)_+$. Then $\mathbb E_i e_i\le\delta+o(1)$, by (4) and $h/n=1/4+o_{L^1}(1)$. For clarity the remaining estimates on a typical pair have an additive vanishing error, uniform after dropping $o(n^2)$ pairs, by (2) and (4). In units of $h$, the sum of the two degree mean squares about $1/2$ is at most $1/2-p_i+o(1)$ by (4). Choose a vertex with relative outdegree $v$ within $2\sqrt{e_i}+o(1)$ of $1/2$ and a vanishing relative number of starting triples. This follows by averaging the squared distance after dropping vertices with too many starting triples. Its outneighbour set is internally empty up to vanishing density. Both directed cross densities, in $h^2$ units, are at least $v/2-\sqrt{e_i}-o(1)$ by Cauchy. The total missing cross density is then at most
$$
          2v(1-v)-v+2\sqrt{e_i}+o(1)\le4\sqrt{e_i}+o(1).
$$
The total error versus the two-way cut is at most twice this plus $p_i-2v(1-v)$, hence at most $16\sqrt{e_i}+o(1)$. Thus (8) costs at most $\sqrt\delta+o(1)$ in $n^4$ units, and each factor's absolute mean on its side averages at most $4\sqrt\delta+o(1)$.

The two common side sizes for triples and quadruples are respectively $(1/8+o(1))n$ and $(1/16+o(1))n$ outside negligible exceptions. On either kind of tuple each restricted factor still costs at most $4\sqrt\delta+o(1)$ in average absolute imbalance by the shadow cut. By §5.2 the average probability of one negative on the common triple product is at most
$$
            64\cdot3(10^{-20}+\delta/16+\sqrt\delta)+o(1).
$$
Discard triples with this probability above $10^{-8}$ or any absolute imbalance above $.01$. The limiting discarded fraction is below $10^{-5}$ by Markov.

On a remaining triple, if the all-negative probability is below $.001$, the parity error is below $.002$. Otherwise some pair $a,b$ with $ab=---$ has probability at least $1/8000$. Each marginal is at least this large. Row mass at distance two from $a$, and column mass at distance two from $b$, are each at most $.00008$. The mean distances are at least $1.485$, so the opposite atoms each have mass above $.24$ by the bound $1+.00008+2\Pr(\text{distance three})$. Testing against these atoms also bounds each distance-one mass by $.00008$. Thus equality holds with error below $.002$.

On a quadruple with no discarded triple and all restricted imbalances at most $.01$, each of its four triple identities fails on at most $.01$ of the common product by the ratio of sizes. We omit the negligible size exceptions throughout. If $123$ has equality and $124$ parity, the edge $14$ agrees with $34$ when $134$ has equality, and $24$ is then constantly positive on the joint good set by the first two identities. Likewise equality at $234$ would make $14$ positive there. If both $134,234$ have parity, their two products and the equality at $123$ give $14=24$ on the joint good set, forcing $12$ constantly positive. All three possibilities contradict balance, since that set has probability at least $.96$. Thus no types are mixed. Counting the excluded quadruples costs less than $.00005$ in upper limit. Replacing the three letters successively, even with arbitrary default types for bad triples, gives probability at most $.00015+o(1)$ of different types on two independent triples. The minority fraction is no larger. In particular fewer than $.001$ of all triples need be discarded to obtain a common type to accuracy $.002$.

A sign product on a product set with error at most $.002$ has both absolute factor means at least $.996$, with the same majority sign. Thus on the matching in §5.4 each tested identity fails at most $.004n$ times. Including two identities for equality, atypical triples and the exceptional positions of (9), the wrong final sign has mass at most $.009+o(1)$ in $n^4$ units. The shadow cut requires mass $1/64+o(1)$ for **each** final sign. This finishes the quantitative proof.

Write $O^\top=\sum m^2$ as in [even words (3)](even-relations.md), counting transposed rectangle pairs with entry part $X$. Then
$$
       \limsup_n O^\top/n^5 \le 1/256-10^{-34}/8,\qquad
       \liminf_n D_Y\ge(1/32+10^{-34})^2.                         \tag{10}
$$
In fact, at fixed $r,s$ there are $n/4+o_{L^1}(n)$ choices of $t$ with $H(t,r)H(t,s)=1$, giving distinct $x$ for $r$. The additional test $F(x,c)=1$ halves this bound in absolute mean over $r,s,c$. Thus $m(r,s,c,y)\le n/8$ up to an error depending on $r,s,c$ with sum $o(n^4)$. Multiply the error by the multiplicity and sum, using the $n$ cap at each triple. Now count the paths with $m\ge \tau n$ by (6) at budget $\lceil1/\tau\rceil$. The rest cost at most $\tau n^5$. Send $\tau$ to zero to get the first bound of (10). For the second, count the paths with smaller multiplicity in each bin $r,s,c$, square the counts and subtract at most $\tau n^5$ equal pairs before applying Cauchy. The special case of a size-one predictor gives the same bound. These estimates concern the half regime and the transposed statistic. They do not upper bound ordinary octahedra.

## 7. Finite checks

[Finite audit](code/check_codex_matched_paths.py) checks (4) and the equality cuts on all 66,066 directed squares up to order four, allowing loops. It tests the two-type conclusion on 54 products of supports passing the necessary balance tests and avoiding exactly one negative, and the 16 type assignments on four vertices. There were 358,036 three-link reconstructions on 60 actual tables. The rational checks include the numerical margins of §6. No asymptotic removal bound is inferred from these tests.

[Long dispersion](long-dispersion.md) applies (2) to paths centred in any prescribed positive-density set of actual grid positions. [Frozen predictions](frozen-predictions.md) gives extra hypotheses needed to predict a path coordinate from frozen terminal data.
