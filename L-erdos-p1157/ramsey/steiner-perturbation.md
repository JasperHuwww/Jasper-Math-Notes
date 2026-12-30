# Arbitrarily coloured Steiner systems under sparse independent changes

[PROOF, provisional hand proof for independent review] This is a separate argument from [prism sampling](prism-sampling.md). It works in any nearly complete partial Steiner system. It needs no centre, spectral, half-density or four-block hypothesis. The only external input is the ordinary [graph triangle removal lemma](https://arxiv.org/abs/1006.1300). No priority claim is intended.

## 1. Statement

Fix integers $2\le t<r$, $c\ge1$ and $k\ge4$. In an $n$-point partial $S(t,r,n)$ every $t$-set is in at most one block, and we assume all but $o(n^t)$ of them are covered. In particular a full design suffices. Colour the blocks arbitrarily from $c$ colours before sampling. Independently at each block, with probability $p=p(n)$ replace its colour by an independent uniform colour from the same palette, otherwise keep its colour.

Fix $\delta>0$. With probability tending to one **each** colour initially having at least $\delta n^t$ blocks has
$$
          \Omega_{\delta,t,r,c,k}\big(n^{t+1}p^{k-3}\big)          \tag{1}
$$
different monochromatic $k$-block sets spanning at most $(r-t)k+t+1$ points, provided
$$
 \begin{array}{ll}
           n^t p\longrightarrow\infty & (k=4),\\
           n^{t+1}p^{k-3}\longrightarrow\infty & (k\ge5).
 \end{array}                                                       \tag{2}
$$
The old colouring must be specified before the trials. The bounds are uniform over its choice. In particular one may take a largest original colour. The configurations have a common $(t-2)$-set. After removing it they are connected, and each block is in a loose triangle inside the configuration. The requested span is an upper bound and equality is not asserted. For $r=t+1$ the span bound is $k+t+1$.

The proof also works with a fixed dense uncoloured family $D$ of initial blocks. Use independent random additions of probability $p$ outside $D$, keeping $D$. One can require three or more blocks from $D$ with designated roles and all other blocks from the resulting family. There is no claim of a statement simultaneous over $D$ chosen after the trials in (2). The unperturbed Ramsey question for arbitrary colour counts remains open here.

For illustration in a Steiner triple system, any fixed initial colouring permits the lower bound $\Omega(p n^3)$ at four under $pn^2\to\infty$. At five the lower bound is $\Omega(p^2n^3)$ under $p^2 n^3\to\infty$. These are sufficient conditions for this proof.

## 2. A deterministic family with controlled overlaps

Let $D$ be any set of at least $\delta n^t$ blocks. Put
$$
         q=k-3,\qquad b=\lceil q/2\rceil .
$$
We will construct a family $\mathcal F$ of $\Omega(n^{t+1})$ distinct $k$-sets satisfying the span and triangle requirements. In each $F$ designate a subset $R(F)$ of at most $q$ blocks as requiring a random success. Every block in $F\setminus R(F)$ belongs to $D$. The following properties are simultaneous, with constants allowed to depend on the fixed parameters.

* A given block belongs to $O(n)$ members of $\mathcal F$.
* For every $F$, at most $O(1)$ members $F'$ have $|R(F)\cap R(F')|>b$.

The second bound uses the **balance between two vertices** in each witness. It does not assert bounded pair codegrees for arbitrary pairs of blocks.

For a $(t-2)$-set $U$, delete $U$ from the blocks through it. The resulting link is a linear $s$-uniform hypergraph on $n-t+2$ points with $s=r-t+2\ge3$. At least $\Omega(n^{t-2})$ choices of $U$ have $\Omega(n^2)$ marked link blocks and $o(n^2)$ missing pairs, with uniform constants and vanishing error. Indeed a marked block contributes $\binom r{t-2}$ to the sum of marked link counts and each uncovered $t$-set contributes $\binom t2$ missing pairs. Use the $O(n^2)$ upper bound per link and discard the exceptional leaves by Markov. For $t=2$ use just the empty set.

In one such link the marked blocks contain $\Omega(n^3)$ loose triangles. Take one ordinary graph triangle on three points of each marked block. They are edge-disjoint by linearity, so graph triangle removal supplies $\Omega(n^3)$ triangles in their union. Apart from the $O(n^2)$ chosen triangles, the three edges come from distinct blocks. Indeed two edges from the same graph triangle determine the third. The blocks therefore meet pairwise at distinct points and a triple of blocks has bounded multiplicity.

Order the triangle blocks as $A,B,C$ and put
$$
             v=A\cap B,\qquad x=A\cap C,\qquad z=B\cap C ,
$$
identifying singleton intersections with their points. Take a fixed $y=y(A,v,x)\in A\setminus\{v,x\}$. For a fixed anchor $A,v,x,y$ use partners $B$ through $v$. Each partner has at most $s-1$ choices of $z$, with $C$ determined at $x,z$. Keep one initial $C$ for each such partner. This gives $\Omega(n^3)$ pairs of anchor and partner in the link. At a fixed anchor the sets $B\setminus\{v\}$ are disjoint.

## 3. Two partitions outside an anchor

For an anchor put $V$ equal to the points outside $A$. All blocks through $x$ other than $A$ cut out disjoint $(s-1)$-sets in $V$. Do the same at $y$. Call the blocks of these two kinds connectors. On each side the uncovered points are exactly the missing pairs from its vertex to $V$. Form a bipartite graph whose vertices are the connectors and whose edges are the common outside points of opposite connectors. It is simple by linearity. An outside point covered on both sides gives one edge.

The local construction only needs the part reached in a bounded exploration from $B\setminus\{v\}$. For precision, put a graph on $V$ joining points in a common connector, of maximum degree at most $2(s-2)$. Discard any partner having, within distance $2k+2$ of its outside points, a point uncovered on either side. The total discard is $o(n^3)$ per link. To see this, fix an ordered missing pair $x,w$ or $y,w$. The number of choices of $A$ through its first point is $O(n)$, with bounded additional anchor choices. At that anchor only $O_{s,k}(1)$ partners can approach $w$ in the stated radius, by bounded degree and disjointness of their outside sets. This proves the claim without requiring a bound on the maximum leave degree.

At each anchor first thin the remaining partners so the balls of radius $k+1$ around their outside sets are pairwise disjoint. Greedy selection loses at most a constant factor, since each ball of twice that radius around an outside set has bounded size and the partner sets are disjoint. Partition those selected into groups of $k$ distinct partners, dropping fewer than $k$ per anchor. There are $O(n^2)$ anchors in the link, leaving $\Omega(n^3)$ groups in total. The balls contain every connector used below outside $A$.

For an individual partner $B$ order the connectors in the components meeting $B\setminus\{v\}$. Start at the prescribed $x$-connector $C$. Until the current component has been exhausted, alternate sides, always adding a vertex adjacent to one already visited in this component. Start any subsequent component with an $x$-connector meeting $B$. Stop as soon as $k$ connectors have been ordered or all these components are exhausted.

Here is why the order exists. Every visited vertex has degree $s-1$ by the radius test. With one more visited $x$-vertex than $y$-vertices, an edge leaves from an $x$-vertex to an unvisited $y$-vertex, by the degree sums. With equal numbers, the two numbers of boundary edges are equal. Unless the component has ended, either side can be taken next. At exhaustion the side sizes are equal. For any additional component choose any point of $B$ in it and use the connector on the $x$ side there. To reach the first $k$ connectors one uses only points of the ball of radius $k+1$, so no regularity of remote vertices is needed.

## 4. Obtaining the exact number of blocks

Start with $A$. In one group use successive partners, each time adding $B$ and a nonempty prefix of its connector order. Every such addition is covered by loose triangles. The starting connector of a component, $B$ and $A$ form a triangle on distinct intersection points. Every further connector forms a triangle with a visited neighbour and $A$, using $x,y$ and their common outside point. All blocks are distinct by the two partitions, the different old roles and the disjoint partner balls.

The initial $A$ has size $s$. Adding a partner costs $s-1$ new points. Every connector costs at most $s-2$, since it meets $A$ and at least one previous block outside $A$. For a partner whose relevant components have all been used, let $l$ be their total number of connectors. All $s-1$ outside points of this partner belong to the union of the components. Each outside point of these connectors lies in exactly two of them, so the partner and its connectors together cost exactly $l(s-1)/2$ points outside $A$. The saving relative to the preceding upper costs is
$$
                (s-1)+l(s-2)-l(s-1)/2
                     =(s-1)+l(s-3)/2\ge s-1.                     \tag{3}
$$
We need only one unit of saving per partner after the first. Indeed at $k$ blocks with $g$ partners the preliminary bound is $k(s-2)+2+g$.

Use partners in order until the remaining space in the $k$-set fits one partner and a nonempty prefix. If the remaining space is exactly one after exhausting a partner, remove its last connector and take a new partner with one connector. An exhausted order has even length at least two. The shortened order is still covered and loses at most $s-2$ units of the saving in (3), leaving at least one. This follows by reducing the preliminary bound by $s-2$ while actual size cannot increase. Thus the procedure always reaches exactly $k$ with at most $k(s-2)+3$ points. It uses at most $k$ partners. Restoring $U$ gives the asserted $(r-t)k+t+1$ bound.

Designate $A$, all used partners and the **first** connector of each used partner as old blocks in $D$. All remaining connectors make up $R(F)$, even if some are also in $D$. With $g$ partners there are $k-1-2g\le q$ such connectors. Since each prefix starts at $x$ and alternates, after omitting the first connector each side has at most half the original prefix length. Summing and using integrality, either side contains at most
$$
              \left\lfloor(k-1-g)/2\right\rfloor
                     \le\lfloor(k-2)/2\rfloor=b                   \tag{4}
$$
designated random blocks.

## 5. Multiplicity and dependence

For fixed $U$ and anchor, all groups use disjoint sets of link blocks except $A$, by the disjoint balls and the distinct partners. The same final set determines $U$ uniquely by intersecting the blocks, since $A,B,C$ have empty common intersection in the link. There are boundedly many choices of its anchor and at most one group per choice, since each output has a partner. Hence we can keep one description per set and retain $\Omega(n^{t+1})$ sets.

Fix a block $E_0$. There are boundedly many possible $U\subset E_0$. If it is the anchor block it costs $O(n)$ descriptions. Otherwise its link block meets $A$ at $v,x$ or $y$, so choose that point in boundedly many ways and $A$ through it in $O(n)$ ways. The remaining anchor data have bounded choice and there is at most one group. This proves the first overlap bound in §2.

Suppose $|R(F)\cap R(F')|>b$. By (4) two common designated blocks must meet different sides of the anchor of **$F'$**. Choose these two blocks from $F$, choose $U'$ inside them and the two distinct points $x',y'$ on these blocks outside $U'$. These choices cost only a bounded factor. The pair $x',y'$ determines $A'$ uniquely by linearity. Thus only boundedly many $F'$ are possible, proving the second bound. No claim is needed about whether the sides agree in the two descriptions.

## 6. The random count

Write $\rho=p/c$. For a colour class $D$ fixed before the trials, let $I_F$ be the event that the designated old blocks have the desired final colour and the designated random blocks are resampled to it. Acceptance on each designated old block has probability at least $1/c$. Put
$$
                     Z_F=\rho^{q-|R(F)|}1_{I_F}.
$$
The weights merely equalize the expectation scale. They are at most one and $\mathbb E Z_F\ge c^{-k}\rho^q$. For two sets with $a=|R(F)\cap R(F')|$,
$$
                     \mathbb E Z_F Z_{F'}\le \rho^{2q-a} .
$$
Indeed ignore all the old-block tests in the intersection event. This works even if a designated random block of one is an old block of the other.

Disjoint sets of blocks give independent tests. Using §5, counting the diagonal as an overlap and putting $M=|\mathcal F|$, gives
$$
       \frac{\operatorname{Var}(\sum Z_F)}{(\mathbb E\sum Z_F)^2}
             \lesssim_{k,c}
             \frac{n}{M\rho^b}+\frac1{M\rho^q}
             \lesssim \frac1{n^t p^b}+\frac1{n^{t+1}p^q}.        \tag{5}
$$
For $q=1$ the first term requires $n^tp\to\infty$. For $q\ge2$,
$b/q\le2/3\le t/(t+1)$, so $n^t p^b=n^{t-(t+1)b/q}(n^{t+1}p^q)^{b/q}$ diverges under (2). Thus Chebyshev and the union bound over the fixed palette prove (1). For independent additions to $D$, designate artificial independent trials on blocks already in $D$ and use the same test. All successful outputs lie inside the enlarged family.

Only independence on at most $2k$ distinct block trials is used. It is sufficient to impose this on the pairs consisting of the resampling decision and the fresh colour. The calculation does not permit the initial colouring to depend on those trials.

## 7. A packing and a deletion bound at the sparse probabilities of (2)

[PROOF, provisional hand proof] Under the full independence of §1, fix any one initially dense class. With high probability it has
$$
          \Omega\big(\min\{n^{t+1}p^{q},\,n^tp^{b}\}\big)             \tag{6}
$$
successful outputs pairwise disjoint **as sets of blocks**. Shared points are allowed. There is also a count version. After arbitrarily recolouring at most a sufficiently small constant times the quantity inside (6), the conclusion (1) still holds with a smaller constant. In both assertions take a union bound over the bounded palette. The argument for this section does not claim that bounded independence suffices.

To prove these statements use the fixed family of §2. Accept $I_F$ with an extra independent coin of bias $\rho^{q-|R(F)|}$. Use one coin per output. Write $a=q-b$, $L=\max(1,n\rho^a)$, $\mu=M\rho^q$ and $J=\mu/L$. Then $J$ is comparable to the quantity inside (6) and diverges by (2). Let $X$ count the accepted sets and $P$ count **ordered** pairs of distinct accepted sets sharing a block. By §§5–6,
$$
 c^{-k}\mu\le\mathbb E X\le\mu,\qquad
 \mathbb E P=O\big(M n\rho^{2q-b}+M\rho^q\big)=O(\mu L).
$$
Independently thin the accepted sets again at rate $\epsilon/L$. The expected number left minus the expected number of intersecting ordered pairs left is at least $(c^{-k}\epsilon-O(\epsilon^2))J$. Dropping one set per intersecting pair gives a packing.

For both conclusions at once, let $h=\lceil L\rceil$ and let $Y$ be the maximum number of accepted outputs one can keep with every block in at most $h$ kept outputs. We claim $\mathbb E Y\gg\mu$. For each accepted output with more than $D L$ intersecting neighbours discard it, at expected cost at most $\mathbb E P/(D L)$. Choose the fixed $D$ so this costs at most $c^{-k}\mu/2$. In the remainder the intersection graph has maximum degree at most $D L$, so it can be greedily coloured with at most $\lfloor D L\rfloor+1$ colours. Take the $h$ largest colour classes, or all if fewer. This retains a constant fraction and satisfies the cap.

Here is a variance argument to make the lower bound simultaneous against arbitrary subsequent changes. For each independent coordinate $i$ (one block trial or one private coin), let $Y_i$ be the same optimum forbidding every output that tests this coordinate. Thus $Y_i$ is independent of the value at $i$. Fix any optimal collection in the given realization. Then
$$
  0\le Y-Y_i\le h,\qquad
  \sum_i(Y-Y_i)\le(k+1)Y .
$$
Indeed deleting just its members testing $i$ is feasible for $Y_i$. Reveal the coordinates one at a time. The $i$th difference of the conditional expectations of $Y$ equals that for $Y-Y_i$, by independence. Its expected square is at most $\mathbb E (Y-Y_i)^2$ by orthogonal projection. Summing the orthogonal increments gives
$$
      \operatorname{Var}Y\le(k+1)h\,\mathbb E Y .
$$
Since $\mu/h\gg J\to\infty$, with high probability $Y\gg\mu$. Recolouring $\gamma J$ blocks destroys at most $\gamma J h\le2\gamma\mu$ kept sets. Greedy packing loses at most a factor $kh$, proving (6) as well. The conclusions only ask for the existence of the family in the actual colouring, so the extra independent coins can be forgotten. This gives a constant-fraction count after deletion even when $n\rho^a$ is smaller than $\log n$.

## 8. A single random set for every dense family chosen afterwards

[PROOF, provisional hand proof] There is also a different guarantee whose quantifiers allow arbitrary selection **after** the random choices. Keep the same host, $k$ and $\delta$. Set
$$
         d=k-2,\qquad f=\lfloor d/2\rfloor,\qquad e=\lceil d/2\rceil .
$$
Let $P$ contain every host block independently with probability $u$. If $u\ge C n^{-1/d}$, then with probability tending to one the following holds for **every** $D$ of at least $\delta n^t$ host blocks and **every** $Z$ of at most $\gamma n^t u^e$ host blocks, for suitable fixed $C,\gamma>0$. There are at least
$$
                          \Omega(n^{t+1}u^d)                       \tag{7}
$$
distinct $k$-block sets satisfying §1's geometric conclusions, with the anchor and all partners from $D$, and all connectors in $P\setminus Z$. Thus at least two blocks have prescribed roles in $D$. The two sources need not be disjoint. We do not forbid $Z$ in the old roles unless $D$ avoids $Z$. This proof does not need triangle removal.

### 8.1. Tests at a fixed intersection point

In every link through $U$, for each pivot $v$ and each ordered pair of distinct blocks $A,B$ through $v$, choose two ordered points $x,y$ of $A$ other than $v$, depending only on $A,v$ in this link. Choose also one point $z$ of $B$ other than $v$. Make these choices deterministically before sampling. The first connector is the block through $x,z$. Discard the pair if the radius test of §3 fails, including when that first connector does not exist. Otherwise use the first $l$ connectors in the order of §3, where $l$ is $d$ or the full length if shorter. Fix all tie breaking in advance. The trial succeeds if all these connectors belong to $P$ and a private coin of bias $u^{d-l}$ succeeds. Each success has probability $u^d$.

Two elementary bounds on reuse of connectors will be useful.

1. With $U,v$ fixed, any prescribed connector $E$ occurs in at most a constant number of trials. Its point on $A$ together with $v$ determines $A$, and $E$ cannot contain $v$. For that anchor the outside points of $B$ come within distance $k+1$ of $E\setminus A$ in the graph of §3. Only a bounded number of partners can do so. The bound also holds when $E$ is specified as an original block and $U,v$ are fixed.
2. Across **all** $U,v$, a prescribed original block $E$ occurs as connector in $O(n)$ trials, by choosing $U\subset E$ and then $v$ in the preceding bound. If a second original block $G$ is specified as a connector on the **opposite** side in the same trial, only $O(1)$ trials remain. Choose $U$ in their intersection and choose the two different points on $A$ from their respective link blocks. The link block $A$ is now determined, so $v\in A$ has bounded choice. Apply the first bound.

Fix $U,v$ and a subset $S$ of the blocks through $v$. Suppose at least $\alpha n^2$ of the ordered pairs in $S$ survived the radius test. The first reuse bound gives a constant maximum degree in the graph joining two such trials when their tested connectors meet as sets of blocks. A greedy independent set of at least $c_\alpha n^2$ trials can be fixed without the random choices. Its successes are independent, with the same probability $u^d$. Thus the chance of fewer than $c_\alpha n^2 u^d/2$ successes among all the pairs in question is at most $\exp(-c_\alpha n^2 u^d/8)$ by the binomial lower tail. There are at most $2^n$ choices of $S$ at each $U,v$, and only polynomially many $U,v$. Taking $C$ large in terms of $\alpha,t,r,k$ makes this bound simultaneous.

Here and below $\alpha$ can be fixed in terms of $\delta,t,r$. Indeed over all $U,v$ the sum of the numbers of arms in $D$ is $\binom r{t-2}s|D|$, each summand is at most $n$, and there are at most $n^{t-1}$ summands. Hence $\Omega(n^{t-1})$ slices have $\Omega(n)$ arms each, with uniform constants. The total number of spoiled pairs even before restricting to $D$ is $o(n^{t+1})$ by the missing-pair charge of §3 summed over the links. Consequently for every $D$ there are $\Omega(n^{t-1})$ slices with at least $\alpha n^2$ valid ordered pairs of its arms. These yield $\Omega(n^{t+1}u^d)$ successful trials for every $D$ simultaneously.

### 8.2. Arbitrary exclusions on the added blocks

For a fixed original connector $E$, upper bound its successful trials by ignoring all tests on the same side as $E$, **including** the test at $E$ itself. Keep the private coin. In a trial with $l$ connectors at most $e$ are on that side. The probability of this relaxed event is therefore at most $u^{d-e}=u^f$. The second reuse bound shows that the relaxed trials at $E$ have a dependency graph of bounded degree, by joining trials sharing an opposite connector. Partition into a bounded number of independent classes by greedy colouring. Each class has $O(n)$ members. The upper tail at a sufficiently large constant times $n u^f$ is at most $\exp(-\Omega(n u^f))$, by the exponential moment at one. As $n u^f\gg\sqrt n$, with high probability every $E$ is in at most $O(n u^f)$ successful trials as a connector. This uses the very same trials as §8.1.

An arbitrary $Z$ as in §8 destroys only $O(\gamma n^{t+1}u^d)$ successes in their connector roles. Choose $\gamma$ small. For fixed $U,A,v$ thin the surviving partners to disjoint balls as in §3, losing only a constant factor. Dropping remainders to group them in batches of $k$ costs $O(n^t)$ trials **in total**. The pre-grouping lower bound has constant independent of $C$ once $C$ is sufficiently large, so increase $C$ to absorb this loss as $n u^d\ge C^d$. Apply §4 to each group. No partner needs more than $d$ connectors, so all used connectors passed the tests. The same bounded description multiplicity of §5 gives (7). The private coins were only used to find the required sets.

### 8.3. Consequence for adaptive colour classes

In the resampling model take $P$ for each colour to consist of blocks resampled to it, with $u=p/c$. Apply the preceding guarantee simultaneously by a union bound. After seeing all trials one may make up to $\gamma n^t(p/c)^e$ additional arbitrary colour changes. For **every** subset $D$ of size at least $\delta n^t$ of any resulting colour class, (7) gives monochromatic sets with all the prescribed old roles in $D$. Use the changed blocks for $Z$. The other roles have their final colour but need not belong to $D$. At least one such class exists for any fixed $\delta<1/(c\,t!\binom rt)$ by counting covered $t$-sets. One can even specify the original colours after observing the resampling locations and replacement colours, if those replacements are honoured apart from the stated changes.

In particular the four-block case gives $\Omega(n^{t+1}p^2)$ sets under $p\ge C' n^{-1/2}$ after up to $\gamma' n^t p$ arbitrary changes. The fixed-colouring result (1) has a better rate and count but does not put the anchor and partners in an arbitrarily selected dense subset of a final class. Neither statement gives unperturbed Ramsey supersaturation.


## 9. Finite checks

[DATA] [check_steiner_perturbation.py](check_steiner_perturbation.py) tested 11 full or leave-deleted links including binary, Bose, affine orders three, four and five and a link of the binary $S(3,4,64)$. The grouping tests used 957 full groups and also 388 smaller groups with enough slots. They reached 335 cases with several partners and 82 one-place repairs. There were 955 overlap keys in the group tests, 564 ordered off-diagonal comparisons in a separate Fano test and 16 multiple-component tests in a local model. The extra checks for §§7–8 used 508 masks of a toy cap optimization, 38,536 valid ordered pairs with 420 spoiled, 6,611 short orders and 458,902 opposite-side checks. These are finite checks on the construction and accounting. They do not prove the probability bounds.

For random colours with a growing palette see [Steiner random palette](steiner-random-palette.md). That argument counts sets made entirely of freshly sampled blocks.

