# Collapsing nearby columns and rows at the half threshold

[PROOF, working hand draft, unrefereed] Use the hypotheses of [reverse words](reverse-words.md). The three parts $X,Y,Z$ each have size $n$. An occupied or red cell $(x,b)$ has original symbol $t$ with $(x,b,t)\in E$. Use $F,G,H$ for the three shadows on $XY,XZ,YZ$, and lower-case $f,g,h$ for their signs. The column $b$ indexes a matching from $X$ to $Z$. In particular the middle part $Y$ will be kept as a set of indices until the last quotient step.

## 1. Statement

Suppose the normalized sign kernel $g$ has operator norm $O(n^{-1/2})$. Suppose also that no two rows of $g$ are nearly opposite and no two columns of $g$ are nearly opposite. Precisely, the normalized Hamming distance from any row to the negative of any row, and likewise for columns, is bounded below by a fixed positive number. There is **no lower bound on distance between rows or between columns**. Then
$$
 \liminf_n K_j(X,Z;Y)>0\qquad (j\ge5\text{ fixed odd}).
 \tag{1}
$$
In fact the exclusion of opposite pairs need only hold after omitting $o(n)$ vertices on each side.

This gives many short signed relations, as in [odd extension §5](odd-extension.md), under different assumptions from the earlier separation tests. It does not by itself give a box. We first prove structural statements without excluding opposite pairs. A useful observation about skew symmetry was communicated by the parallel Ramsey research thread.

## 2. A permutation on each column, with agreement on signs

Suppose to the contrary that $K_j=o(1)$ on a subsequence. By [odd extension §§1–2](odd-extension.md) we have $K_5=o(1)$ and the signs $Z_p(x,b)$. By [triangle correlation (13)](triangle-correlation.md), the multiplicity $m$ at a random triangle satisfies
$$
 \lim_{\lambda\downarrow0}\limsup_n \Pr_\tau(m\le\lambda n)=0.
$$
For each outer triple $(a,b,c)$ there are $m$ different internal columns $s$. By the operator norm bound on $f$, the mean square over $p$ of the average of $f(p,s)$ over these columns is at most $n\|f\|_{\rm op}^2/m$. This tends to zero in probability because $\|f\|_{\rm op}=o(1)$, and the actual mean square is at most one. Thus by [odd extension (2)](odd-extension.md) we have
$$
 Z_p(a,b)=g(p,c)
 \tag{2}
$$
for all but $o(n^4)$ choices of triangle and test row. We use only triangles with the three outer pairs missing. For a red cell $(x,b,t)$ we also have
$$
 Z_p(x,b)=-g(p,t)
 \tag{3}
$$
apart from $o(n^3)$ choices. Indeed it is the central edge of $n/4+o(n)$ triangles in mean absolute error, by the number of moves at $(x,b)$, the flip and the other outer-pair conditions. Use the sign flip along the move to the hole and (2), then average.

There exist permutations $\Phi_b:X\to Z$ extending the original matchings on the red cells such that
$$
 Z_p(x,b)=-f(x,b)g(p,\Phi_b x)
 \tag{4}
$$
apart from $o(n^3)$ choices. To see this keep at each $b$ only the holes on the two sides. They have equal sizes. Place weight $4m(a,b,c)/n$ on the pair $a,c$. The sum of the absolute deviations of all row and column sums from one, over all $b$, is $o(n^2)$ by the common-neighbour estimate in [reverse words §9](reverse-words.md). Delete pairs where the Hamming error in (2) exceeds a slowly vanishing tolerance. This deletes total weight $o(n^2)$ by (2). Trim excesses of row and column sums above one, at total cost $o(n^2)$. In each bipartite graph the remaining weight is at most its maximum matching size. Indeed a maximum matching admits a vertex cover of the same size, by alternating reachability from unmatched left vertices. Every cover bounds the weight by the vertex constraints. Thus we can match all but $o(n^2)$ holes overall on good pairs and complete arbitrarily on the rest. Now (3) and the good-pair condition give (4). In particular $f(x,b)=h(b,\Phi_b x)$ exactly, including the arbitrary completions.

## 3. Full skew symmetry

We have
$$
 Z_p(x,b)=-Z_x(p,b)
 \tag{5}
$$
up to $o(n^3)$ errors. If $(x,b)$ is red, this follows from (3) and the defining agreement of $Z_x(p,b)$ on this event. The same holds if $(p,b)$ is red. To remove the restrictions, on the matching at $t$ write $(x_i,y_i,t)$ and set
$$
 T(k,i,j)=Z_{x_k}(x_i,y_j).
$$
It changes sign under the swap of $i,j$ by the diagonal step at $t$, and under the swap of $k,i$ whenever one of $F(x_i,y_j),F(x_k,y_j)$ is one. Exceptions cost $o(n^4)$ over $t,i,j,k$. For the first swap a step and the extra row determine all the data. For the second, three specified vertices allow at most $n$ choices of $t$. Ignore repeated indices and any failure of the tournament rule on the triple, at cost $o(n^4)$.

On the six permutations of a triple the adjacent swaps give a six-cycle. The second test is missing on at most one edge, because at most one of three tournament vertices beats both others. The other five sign changes force the sixth. Finally for all but $o(n^3)$ prescribed triples of rows $x,p$ and column $b$, there are $n/8+o(n)$ choices of $t$ active on all three by cut counting in $G,H$. This proves (5).

Combining (4) and (5) gives for typical $b$ a signed matrix of the form
$$
 f(x,b)g(p,\Phi_b x)=-f(p,b)g(x,\Phi_b p)
 \tag{6}
$$
with $o(n^2)$ errors. This also identifies approximate row and column distances **up to sign**.

## 4. Passing to bounded classes

For sign vectors use the distance $\bar d(v,w)=\min(d(v,w),d(v,-w))$ with normalized Hamming distance $d$. Every ball of radius $1/8$ for this distance contains only boundedly many rows of $g$, and likewise for columns. In fact their squared inner products against any unit vector sum to $O(1)$ by $\|g\|_{\rm op}=O(n^{-1/2})$, and each contributes at least $(3/4)^2$. Fix a common integer bound $K$.

By (6) there are $\epsilon_n\downarrow0$ and $o(n^2)$ exceptional pairs $b,x$ outside which (6) fails in at most $\epsilon_n n$ coordinates $p$. For two nonexceptional entries in column $b$,
$$
 \left|\bar d(g(x,\cdot),g(x',\cdot))
 -\bar d(g(\cdot,\Phi_b x),g(\cdot,\Phi_b x'))\right|\le 2\epsilon_n .
 \tag{7}
$$
Indeed the common coordinate multipliers $f(p,b)$ preserve distances, the two separate signs disappear in $\bar d$, and $\Phi_b$ is a permutation.

Partition the rows and columns separately into classes of diameter $o(1)$ in $\bar d$, with at most $K$ vertices per class. We can do so in such a way that on all but $o(n^2)$ entries the permutations $\Phi_b$ take an entire class bijectively to an entire class. Here are details of the choice of scale. Choose a radius $\eta\to0$, $\eta\gg\epsilon_n$, for which all but $o(n)$ vectors have no partner at distance in $[\eta,4K\eta]$, counting rows and columns separately. This is possible by averaging over a growing number of disjoint such intervals below $1/8$, with all their endpoints tending to zero. There are only $O(n)$ pairs in their union. Form classes by chains of steps of length less than $\eta$. A chain reaching more than $K$ distinct vertices in a connected component would put $K+1$ vertices within distance $K\eta$ of the first by connected growth. Thus class sizes are at most $K$, and diameters at most $K\eta$.

Discard for this argument all entries failing the coordinate tolerance or using an exceptional vector for the interval on either side. Discard also the row and column classes containing such entries, marking all their entries in that particular permutation. For precision, if $x$ is to be used, we require that every entry of its row class and every preimage of the class of $\Phi_b x$ passed the initial tests. Only $O(K)$ entries per initial failure are thereby lost. By (7) the whole row class maps into the column class, and the inverse inclusion follows in the same way. Indeed a distance at most $K\eta+2\epsilon_n$ from a nonexceptional vector is less than $\eta$. Retain just the whole class bijections passing these tests, losing $o(n^2)$ entries in total. The resulting partial matchings on classes are denoted by $\phi_b$.

The two numbers of classes are equal up to $o(n)$ by the near-cover for a typical $b$. Each size has the same number of classes on the two sides up to $o(n)$. Up to this point opposite vectors have been allowed.

### 4.1. Avoiding concentration after choosing permutations

In §2 choose the permutations with the following strengthening. For **any** $o(n^2)$-set of pairs in $X\times Z$, even one picked after the permutations, there are only $o(n^2)$ entries $(x,b)$ with $(x,\Phi_b x)$ in that set.

Here are the selection details. In the triangle law, $n/m$ is tight by §2. There is a nondecreasing function $w$ tending to infinity so slowly that $\mathbb E_\tau w(n/m)$ remains bounded. For instance choose increasing thresholds $L_i\to\infty$ with tail probabilities at most $2^{-i}$ uniformly in $n$, enlarging each for any finitely many initial exceptions. Use $w(v)=1+\sum_i1_{v>L_i}$. Complete the trimmed fractional matching on each column to a matrix of row and column sums one by filling deficits arbitrarily. The total added weight is $o(n^2)$. Decompose this into a random permutation of the holes with these entry probabilities. This follows by finding a perfect matching of positive entries using the row and column sums, subtracting its smallest weight and iterating on the equal residual sums. If an entry has both good and added weight, mark it as added with the corresponding conditional probability.

The expected number of added entries is $o(n^2)$, and the expected sum of $w(n/m)$ on the remaining selected blue pairs is $O(n^2)$ by the original weight $4m/n$. Choose a realization with the former $o(n^2)$ and the latter $O(n^2)$ by Markov's inequality. This retains (4). For fixed $L$ the selected pairs with $m<n/L$ now cost $O(n^2/w(L))$ besides the added entries. For the others a fixed $x,t$ occurs at most $L$ times since $\sum_b m(x,b,t)\le n$ by uniqueness of the internal choice at that outer pair. Red pairs have multiplicity one. Let $L$ grow after the limit in $n$ to get the claimed strengthening.

## 5. The case without nearly opposite vectors

Now impose the last hypothesis of §1, discarding the bounded classes meeting the allowed exceptional vertices at a cost of $o(n)$ vertices per side. The distances inside classes are ordinary Hamming distances $o(1)$ without any sign reversal. Call the row classes $A,P$ and the symbol classes $T,U$. Apart from $o(n^2)$ pairs of classes, $G$ is **constant** on $A\times T$. Indeed each row differs from its class representative at $o(n)$ positions, and similarly for the columns. The bounded sizes give the assertion by a union bound, using column comparisons at the representative rows. Write $R(A,T)$ for this common bit wherever defined. In view of §4.1 remove from the matchings $\phi_b$ all occurrences of the exceptional pairs. Remove also occurrences containing any added blue entry from §4.1. Still only $o(n^2)$ entries have been removed.

On a retained arrow $A\mapsto T$ of $\phi_b$ the bit $R(A,T)$ is exactly the common red status of its cells. This is automatic on red cells. A selected good blue cell has $G(x,\Phi_b x)=0$ because it comes from an outer triple with all three pairs missing. Each red arrow realizes a bijection from $A$ to $T$ in the actual edges at $b$.

In fact all but $o(n)$ vertices on both sides belong to classes of a **single common size** $k\le K$, on a subsequence. To see this, almost every original edge belongs to a retained red arrow, so only $o(n^2)$ edges can join unequal class sizes. The $G$ cut estimate gives half the product of the two vertex counts up to $o(n^2)$ edges for each pair of sizes. Since there are boundedly many sizes, any two sizes of positive limiting vertex mass on opposite sides must agree. Discard the other classes. Write $N=n/k+o(n)$ for the number of row classes, with the same estimate for symbol classes. The letter $b$ still ranges over $n$ original columns.

For a pair of classes with $R(A,T)=1$ set
$$
 \mathcal B(A,T)=\{b:\phi_b(A)=T\}.
$$
Each such arrow realizes $k$ distinct red cells in the $k^2$-edge block $A\times T$. Hence $|\mathcal B(A,T)|\le k$, with equality except at $o(n^2)$ red pairs by the bound on the unretained red edges. Delete arrows at red pairs failing equality. We use only the remaining red pairs in what follows. In particular every retained red pair has exactly $k$ choices of $b$. There are $(1/2+o(1))N^2$ retained red pairs, and they have cut discrepancy $o(n^2)$ from $1/2$ on the class grid by the original cut estimate and equal sizes.

## 6. Transport of red arrows

For all but $o(n^3)$ choices of two red arrows with a common symbol class,
$$
 \phi_b(A)=T,\quad \phi_d(P)=T
 \quad\Longrightarrow\quad
 \phi_b(P)=\phi_d(A).
 \tag{8}
$$
This includes existence of both crosses. Pick a common actual $t\in T$ and its two preimages $x\in A,p\in P$. The original angle at $t$ gives one red cross and one blue cross, up to negligible exceptions. Say $(x,d,u)$ is the red one. Then the triangle has outer triple $(p,b,u)$, with all pairs missing apart from the usual exceptions. By (2) and (4), $g(\cdot,\Phi_b p)$ and $g(\cdot,u)$ are close. Therefore their classes agree, as detailed below.

The other orientation gives for all but $o(n^3)$ choices
$$
 \phi_b(A)=T,\quad \phi_d(A)=U
 \quad\Longrightarrow\quad
 \phi_b^{-1}(U)=\phi_d^{-1}(T)
 \tag{9}
$$
when the two given arrows are red. Indeed choose a common actual $x\in A$. The original angle at $x$ gives exactly one red opposite pair in $H$. Suppose it is $(b,u)$ where $u=\Phi_d x$, and put $p=\Phi_b^{-1}u$, $P=[p]$. Then (8) at $U$ on $P,b$ and $A,d$ gives $\phi_d(P)=T$. The other case is symmetric.

Here and below failure of a displayed implication includes missing required arrows. The following bookkeeping justifies these two assertions.

* The choice of $\epsilon_n$ in §4 can include any finite number of additional mean $o(1)$ errors before choosing $\eta$. In particular use it for the column distances in (2) and (4) on triangles. An exceptional cell there occurs in at most $n$ triangles, and a symbol class representative comparison within $\epsilon_n$ puts the two symbols in the same class. The chosen $\Phi_b$ precede this scale choice.
* Every exceptional angle in the original system costs bounded multiplicity in (8) and (9). Every exceptional outer pair or removed arrow, on any of the three projections, costs $O_K(n)$ possible triangles since the projection pair fixes two vertices, and the remaining internal choice has at most $n$ values. For removed arrows on the $X,Z$ class pair use this estimate only for the $o(n^2)$ **pairs** removed there. For removed arrows in a specified matching use the underlying $X,Y$ or $Y,Z$ pairs. These estimates apply also to all three missing outer pairs by the common-neighbour parameterization.
* In (9) the invocation of (8) costs bounded multiplicity. From $P,b,U$ and $A,d,U$ recover $T=\phi_b(A)$. Repetitions of one class or one column among two incident arrows cost $O_K(n^2)$ in the displayed counts.

For a fixed $b$, almost every ordered pair of its red arrows $A\to T,P\to U$ also satisfies
$$
 R(P,T)+R(A,U)=1
 \tag{10}
$$
in the aggregate over $b$. Apply the angle test at $b$ to any actual representatives of the two arrows. Each unknown or deleted pair of classes on the left costs at most $n$ choices of $b$, since each $\phi_b$ is a partial matching.

## 7. Grouping the middle part

For all but $o(n^3)$ choices of a column $b$ and two of its red arrows $A\to T,P\to U$,
$$
             \mathcal B(A,T)=\mathcal B(P,U).
 \tag{11}
$$
Indeed use (10) and take any $b'\in\mathcal B(A,T)$.

* If $R(P,T)=1$, choose $d\in\mathcal B(P,T)$. By (8) we have
$$
 \phi_{b'}(P)=\phi_d(A)=\phi_b(P)=U.
$$
* If $R(A,U)=1$, choose $d\in\mathcal B(A,U)$. By (9) we have
$$
 \phi_{b'}^{-1}(U)=\phi_d^{-1}(T)=\phi_b^{-1}(U)=P .
$$

This proves inclusion, hence equality of the two sets of size $k$. The uses of (8) and (9) are valid even with the chosen extra arrow. In the first case an exceptional pair with columns $b',d$ specifies $A,P,T$, leaving at most $k$ choices of $b$ and then fixing $U$. In the second it specifies $A,T,U$ with at most $k$ choices of $b$, fixing $P$. The uses with columns $b,d$ recover all data except $b'$, with the same bound.

For all but $o(n)$ columns the number of red arrows is $N/2+o(n)$ by the original degrees and deletions. By (11) a set $B_b$ of $k$ columns occurs as $\mathcal B(A,T)$ on all but $o(n)$ of these arrows for typical $b$. Indeed the collision probability of the sets on two independent arrows tends to one, and is bounded above by the largest frequency. Each such $B_b$ contains $b$. For any $b'\in B_b$ all those arrows also occur at $b'$, with the same set. Atypical columns, including those with exceptional red degree, occur in at most $o(n)$ such distinct frequent sets in total. In detail the number of pairs (set, member) counted with the weight equal to the number of red class pairs having that set is the total number of red arrows. For any one member its contribution is at most $N$, so it can be in only boundedly many sets of weight at least $N/3$. Thus we can discard the frequent sets touching atypical columns at a cost of $o(n)$ columns. The remaining sets are disjoint since two of them meeting at any typical column would both be its strict majority. They form $(1+o(1))N$ classes of $k$ columns.

Call these classes $B$. Each has a common partial matching of red arrows $A\to T$ with $\mathcal B(A,T)=B$. Only $o(n^2)$ original red cells have been lost. The quotient red triples $(A,B,T)$ form a partial Latin square. Indeed a given $A,T$ determines the set $B$, and a representative $b\in B$ gives the matching property at $B$. Each red triple lifts to the $k^2$ original triples at these classes. In particular it uses **every** $x\in A$, $b\in B$, $t\in T$ in the respective projections.

## 8. The missing pairs and the contradiction

Fix one representative $b_B\in B$ for each remaining class and take the partial matchings $\phi_{b_B}$, retaining all common red arrows and retained blue arrows. They use $(1-o(1))N^2$ positions in total, since choosing a single member of each bounded class loses at most the sum of all exceptional counts. The only possible obstruction to a partial Latin extension is repetition of a blue pair $A,T$ in several matchings.

In fact all but $o(n^2)$ missing class pairs $A,T$ occur in these matchings. Take original triangles with three red quotient edges and the opposite hole. Almost all the original angles have this form, since each deleted red edge participates in $O(n)$ angles and the three original flips hold on almost all angles. Write the three quotient edges in the form
$$
 (A,B,U),\qquad (P,B,T),\qquad (P,D,U),
$$
with missing outer triple $(A,D,T)$. Applying (8) to the two $U$-edges with representatives $b_B,b_D$ yields
$$
 \phi_{b_D}(A)=\phi_{b_B}(P)=T.
 \tag{12}
$$
This is a blue arrow since $G$ is constant and zero on the outer pair, apart from $o(n^3)$ triangles lost to irregular class pairs. The two $U$-edges determine the third quotient edge since $P,B$ fix $T$. The selected representatives determine the classes, and a quotient triangle has only $O_K(1)$ actual lifts. Thus the exceptions in (8) still cost $o(n^3)$, irrespective of how the representatives were chosen. Coincident classes can be dropped at this cost too. For instance at a common actual $u$, the two distinct quotient arrows have different row and column classes by the matching property, and repeated quotient edges at an angle cost only $O_K(n^2)$.

Almost every missing actual pair $x,t$ has $n/4+o(n)$ original triangles with those two outer vertices by the earlier common-neighbour estimate. Hence only $o(n^2)$ such pairs lack a successful use of (12). This gives the claimed coverage of blue class pairs. The number of all arrows across the representative matchings is at most $(1+o(1))N^2$, and the distinct red and blue pairs together number $(1-o(1))N^2$. Thus only $o(n^2)$ blue arrows can be duplicates beyond the first. Keep one per pair. This produces a partial Latin extension. A discarded position at a representative costs $O_K(n)$ possible original triangles since it specifies the outer row and column classes. Consequently almost all the original angles now project to intercalates with exactly three red edges in this extension.

Finally every pair of distinct red quotient edges meeting in one part lifts to an actual angle, since each quotient red triple uses every vertex in each of its classes. A bad quotient angle would have no successful lift. The number of bad quotient angles is therefore $o(N^3)$. Pad the three parts to the same size $N+o(N)$ by isolated vertices if necessary. The red density tends to one half, contradicting [angle completion §1](angle-completion.md). This proves (1).

The argument up to §4.1 also applies when near negatives are present. In that case $G$ can be a signed product on a block of classes, with both signs present. An arrow on classes need not be uniformly red or blue. The use of all $k$ representatives in (8)–(11) must then be revisited.
