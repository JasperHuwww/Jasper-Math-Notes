# Finite lists of codegrees and the two half sets

[PROOF, provisional, priority independent challenge] This note concerns near-complete fifteen-coloured partial $S(4,6,n)$ systems with $o(n^5)$ monochromatic six-block sets on at most seventeen points. Assume only within this note the following extra regularity. At each pair $K$ and in each colour $i$ there is a number $\alpha_{K,i}\in[0,1]$ giving vanishing mean squared error for the normalized codegree on link edges, averaged as in [pencil links (1)](pencil-links.md). The numbers may depend on the pair and the colour with no cap. Write $d=1/15$, $\rho_{K,i}=\alpha_{K,i}/d$.

The ingredients are pencil links §§2–5,7 and the change of anchor in [pencil marks §2](pencil-marks.md). There is no assumption of uniformity across the colours at a pair.

**Update.** [Saturated wedges](saturated-wedges.md) now excludes the two-half obstruction using three saturated pivots and the same three axes. Subject to that hand proof, §5 applies without (S). The conditional argument below is kept separately for comparison.

## 1. Typical limits and an upper bound

We can discard $o(n^2)$ anchors once per order so that all retained sequences have the degree, coverage, codegree-error and bad-angle properties of pencil links §4. Use simultaneous cut limits and take limits of the fifteen values along further subsequences. In all statements about typical limits we may shrink the retained sets by $o(n^2)$ again. In particular any condition required of every typical limit is unchanged as a sufficient hypothesis by such shrinking.

We claim
$$
                          \rho_i\le 2d                                 \tag{1}
$$
in every typical limit. We spell out the uniformity argument. Designate an anchor as low if every $\rho_{K,j}\le 7/60$. By pencil links §5 the low anchors have all link cut errors from $d$ and all $|\rho_{K,j}-d|$ tending to zero in mean, with full anchor denominator. On every subset of at least $\delta n$ vertices, $\delta>0$ fixed, a positive fraction of the pairs are low, uniformly at large orders. Indeed the graph of nonlow pairs is covered by fifteen graphs with $o(n^3)$ triangles each. Apply the fixed finite Ramsey test there and count subsets, with the global triangle errors still negligible on every such vertex subset.

Fix $\epsilon>0$. If a positive fraction of pairs in colour $i$ have $\rho_{K,i}>2d+\epsilon$, a positive proportion of vertices $a$ have a positive fraction of such neighbours. For each such $a$ take the low pairs $bc$ among these neighbours. A positive proportion of all triples then have this pattern. The sum of the three ratios in colour $i$ is at least $5d+2\epsilon-o(1)>1/3$ outside negligible error, contrary to pencil links (4). A slow threshold and the fixed palette prove (1).

## 2. Two possibilities for a colour with positive internal classes

In a simultaneous limit write $W_i$ for the kernels. The partition in pencil links §2 uses independent sets and classes with equal rows and positive internal value. A positive internal class has common row $\rho_i 1_N$ for an isolated set $N$ of measure $d/\rho_i$ containing the class. Different such sets in one colour are disjoint up to null sets. Indeed if a positive internal class seeing $N'$ meets $N$, isolation implies $N'\subset N$ up to null sets, hence equality by size. Otherwise it is outside $N$ and the same argument gives disjointness. These sets and classes are intrinsic up to null sets, since the positive classes are positive-measure equal-row classes with positive internal value.

By (1) at most two such sets can occur in a colour, and if there are two they are disjoint halves with $\rho_i=2d$. We do **not** infer that the whole of either half is constant. We will use the additional hypothesis

* **(S)** In every typical simultaneous limit, each colour has at most one such isolated set.

This still allows arbitrary variation on the complement, including non-step kernels. A conclusion below is that if all typical limits are finite step kernels, then (S) must fail. A sequence of finite graphs itself does not give the assumption about its limits.

Under (S) take a common countable refinement of the fifteen partitions. Let $I_i$ be the union of cells on which $W_i$ has positive internal value. Its rows have the indicated form. At almost every vertex $x$, summing on its common cell square gives $\sum_i\rho_i 1_{I_i}(x)=1$. On integration
$$
                 1=\sum_i \rho_i |I_i|\le15d=1 .
$$
Each term therefore equals $d$. Every colour has its own $N_i$, $I_i=N_i$ up to null sets, and $W_i=\rho_i$ on the entire square $N_i^2$. The isolated complement $R_i$ admits a countable partition into independent sets. In particular $\rho_i\ge d$.

If $\rho_i>d$, put $u=1/\rho_i$. Then $u\ge 15/2$ by (1), and pencil links (2) applied to $R_i$ yields
$$
           15-u\ge \frac4{1/4+3/u},\qquad
           u^2+13u-180\le0.                                          \tag{2}
$$
So $15\rho_i>7/4$ whenever the colour is nonconstant. With $P\le W_i$ step tests approximating the restriction to $R_i^2$ in $L^1$ from below, pencil links (7) instead gives
$$
          15-u\ge \frac4{1/6+3/u},\qquad
          u^2+27u-270\le0,\qquad 15\rho_i>15/8.                       \tag{3}
$$
The proof of that step-test bound uses only the full-star property and the independent partition, so the changed value of $u$ is allowed. The same improvement holds for trace-class residual kernels by the replacement argument in pencil links §8 with error tending to zero.

## 3. Quantization without equality across colours

Under (S) the possible vectors of limiting values belong to a fixed finite set. Put $p_i=\rho_i/d$ and let $\mathcal V\subset\{0,1\}^{15}$ be the positive-mass membership vectors of the sets $I_i$. Then
$$
                p\cdot v=15\quad(v\in\mathcal V),\qquad
                (1/p_i)_i\in\operatorname{conv}\mathcal V .           \tag{4}
$$
For each choice of $\mathcal V$ there is at most one positive solution. If $p,p'$ both work, both reciprocal vectors have zero dot product with $p-p'$. Subtracting gives
$$
                0=-\sum_i\frac{(p_i-p'_i)^2}{p_i p'_i}.
$$
There are only finitely many choices of $\mathcal V$. This gives the claim without estimating the list size. At finite orders, assign each typical anchor a nearest possible vector. The maximum error tends to zero by subsequence selection. In particular a proposed level with no nearby typical realizations except on $o(n^2)$ anchors can be dropped.

## 4. Excluding the level $p_i=2$ under (S)

Suppose a positive fraction of anchors are assigned $p_i=2$ for a fixed colour. Call their graph $B$. In the rest of this section call a pair *flat in this colour* if assigned $p_i=1$. At such pairs the limiting kernel is $d$ by §2. All but $o(n^3)$ triples $a,b,c$ with $ab,ac\in B$ have $bc$ flat in this colour. Indeed every assigned value is at least one, and the sum of the three $p_i$ is at most $5+o(1)$ on typical triples by pencil links (4). Quantization makes every value above one separated from it.

Mark at every $ab\in B$ the half $I_{ab}$ corresponding to $I_i$ in §2. We need the following finite interpretation, suppressing the colour index.

* The half has measure $1/2+o(1)$, the cut error of $G_{ab}$ from $2d$ on its square is $o(1)$ and the number of crossing edges is $o(n^2)$, uniformly along typical anchors.
* For every sequence of these anchors and every joint subsequential limit of the graph and the mark, the other half admits a countable independent partition.

For the first part take vertex sets minimizing the sum of the three errors, using the limit in §2 and approximation by unions of vertex intervals as in pencil marks §1. The minimum tends to zero. For the second, use cut compactness with initial partition by the mark. Its limit is an isolated constant square of positive internal value, so (S) leaves only independent parts outside. The same selection works simultaneously for the other colours by common refinements.

### A wedge forces both marks

For all but $o(n^3)$ ordered triples with $ab,ac\in B$, the point $c$ is in $I_{ab}$ and $b$ is in $I_{ac}$. To prove it put $T=abc$ and take $U$ its colour-$i$ extensions, of size $(d+o(1))n$. Each of the three link graphs on $U$ is tested on the same groups of three supplied by the actual blocks at $T$. For almost all these triples the total ordered edge count across the three axes on $U$ is
$$
                  (5d+o(1))|U|^2=(1/3+o(1))|U|^2.
$$
This is the codegree summation of pencil links §5 at equality, since the three levels are $2,2,1$. Each distinct pair of groups has at most three occupied cells across the axes except at $o(n^2)$ bad group pairs. Hence all but $o(n^2)$ pairs of groups have **exactly three**, and every good comparison is a simultaneous single cell on each axis or a full three-cell star on one axis.

On each of the two axes from $B$, all but $o(n)$ points of $U$ lie on the side of its pivot for almost all triples, by the crossing estimates averaged over pivots. If the asserted marks fail on a positive proportion of triples, select a sequence of failures satisfying all these typical conclusions. Extract simultaneous cut limits of the three graphs respecting the marks. At least one of the first two axes has pivot on the residual side. For every such axis impose the independent partition from above on this side. Keep enough parts to omit less than $d/20$ measure per such axis and transfer these finitely many parts to the vertices with internal edge counts $o(n^2)$. After discarding whole groups meeting omitted vertices or crossing errors there remain $\Omega(n)$ intact groups. Indeed each omitted vertex costs at most three vertices of a group. Order each group and select $\Omega(n)$ groups with the same part list in all residual axes by pigeonhole.

Compare two independent uniform groups on that list in their selected order. The expected total across the three axes tends to three by the exact-count property, with repeated groups negligible. On each residual axis every diagonal position has mean $o(1)$ by its independent part and the linear list size. A full star there would require a diagonal position. Thus each such axis has mean at most $1+o(1)$. A marked constant side has mean $9\cdot 2d+o(1)$ by the cut estimate on its square and the nine position tests, and the third, flat axis has mean $9d+o(1)$. With one or more residual axes the sum is at most
$$
                   1+18d+9d+o(1)=14/5+o(1)<3.
$$
This contradiction proves the assertion. This argument uses a single positive-size list and constant or zero rectangles only. It never replaces a two-sided approximation after conditioning on a growing number of parts.

### Switching to a flat pair

Let $B_a$ be the neighbours of $a$ in $B$, and $C_a$ the points $x$ for which $ax$ is flat in this colour. For almost all $ab\in B$, the wedge assertion says $B_a\subset I_{ab}$ up to $o(n)$ points. Therefore, for most such $ab$, the row sum of $G_{ab}(x,z)$ over $z\in B_a$, divided by $n$, differs from
$$
                2d\,(|B_a|/n)\,1_{I_{ab}}(x)
$$
by $o(1)$ in mean over $x$. This follows by cut testing with the fixed second set $B_a$ and choosing the sign of the first-variable error. On the other hand for $x\in C_a$, the same sum is a row sum in $G_{ax}$ at $b$, and thus equals $d|B_a|/n$ with vanishing mean absolute error over $a,x,b$ with this restriction. Here $B_a$ is chosen before $b$, which permits the change of anchor. Since both values of the bit give the same absolute discrepancy, comparison shows
$$
                  \mathbb E_a (|B_a|/n)^2 (|C_a|/n)=o(1).             \tag{5}
$$
This cannot hold at positive density of $B$. On a linear set of vertices of positive $B$-degree fraction the mean $C_a$-degree fraction is bounded below, by the low-pair property in §1 and the fact that almost all low pairs are flat in this colour. Thus $B$ has vanishing density. Discard these anchors for all colours.

## 5. Remaining nonconstant profiles under (S)

By §§2–4 one can retain all but $o(n^2)$ anchors so that in every simultaneous limit each colour either has $p_i=1$ and constant kernel $d$ or has $7/4<p_i<2$ and a single constant square of measure $1/p_i$ with a countably independent complement. If $m>0$ colours are nonconstant, the number $k$ of those whose square contains a typical vertex satisfies
$$
                 \frac m2< k< \frac{4m}7,\qquad
                 \sum_{i:\,p_i>1,\ x\in I_i}p_i=m.                  \tag{6}
$$
This uses the constant colours on every part of the common refinement. Enumerating the integers at $m\le15$ gives only
$$
                 (m,k)=(9,5),(11,6),(13,7),(15,8).
$$
In particular at least one of the selected $p_i$ is at most $m/k\le 15/8$. Thus it fails (3). Its residual is neither trace class nor approximable in $L^1$ from below by nonnegative rectangular step kernels. Indeed for any such $p_i$ put $u=15/p_i\ge8$. The gap between the whole-clique lower bound and the step-test upper bound in units $d|R_i|$ is
$$
            4/(15-u)-3/u-1/6\ge5/168,
$$
by monotonicity. The absolute-value testing argument of pencil links §8 applies with this new residual measure.

A positive density of nonconstant anchors is necessary by the triangle sum in pencil counts §5. Thus the original low-count hypothesis with separate constant codegrees on link edges is impossible under (S) if all typical simultaneous limits are finite step kernels. The same holds if their residuals are all trace class or approximable from below as above. Conversely, under the finite-step hypothesis on the limits alone there must be a typical limit with two positive internal classes in one colour seeing different isolated halves. This conclusion refers to limits, not to the fact that each finite graph has a step representation.

For clarity, the possible sizes in (6) are not just a rounding artefact of using $7/4$. Setting all the $m$ nonconstant values equal to $m/k$ and taking the uniform law on their $k$-subsets solves (4) and passes the scalar residual test (2) in all four cases. This is only a membership law. It provides no link kernel or packing.

## 6. Exact scope of the two-half obstruction

Even without (S), when a simultaneous limit has a positive internal class with $1<p_i<2$, the isolated set is unique for that colour and its complement has a countable independent partition. The same holds at $p_i=2$ if the second isolated half contains no positive internal class. However equality of all the terms in the integrated bound of §2 can fail as a deduction if one colour has two different halves with internal classes. The bound for that colour is then $2d$ and another colour could have no positive internal class. The reciprocal-vector identity (4) is no longer justified. Also the wedge in §4 needs a flat third colour and a residual side with an independent partition. Both are substantive inputs. The general within-colour hypothesis and the fully variable problem remain open.

[DATA] [check_pencil_levels.py](check_pencil_levels.py) checks 120 integer size pairs, 8,739 membership cells in the four scalar examples and the four constant-side or residual-side combinations in the wedge bound. The same script checks the calibration sum of squares on 500 samples, all 41 labelled triangle-free graphs on four points, 560 bipartite graphon moments, 303 profile normalizations and 300 weighted sums of abstract pencil contributions. These are checks on local counting and arithmetic. They do not prove the joint limit selection, the cut replacements or existence of a design.
