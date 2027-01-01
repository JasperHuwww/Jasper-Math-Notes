# Six steps with the block diagonal removed

[Local hand proof for independent challenge.] We combine [single-side removal](split-returns.md) with the longer pairing of [six steps](six-arm-returns.md). This changes the growth restriction from the conjugacy class count to the order of the group. Independence is counted across **blocks**, not across prescribed individual entries.

## 1. Result

Let the base be any group table of order $m$, with full arbitrary prescribed Latin fillings of order $h$, $m,h\to\infty$. In every cell independently in the limited sense below, randomly relabel one prescribed axis, with uniform ordered distinct pair images. The chosen axis may vary across cells. Assume
$$
                              h=o(m).                            \tag{1}
$$
Under eighteen-wise independence across blocks the joint profile comparison and all the four-cell threshold conclusions of [pinned returns §§3–4](pinned-returns.md) hold with probability tending to one. The base need not itself have a known recurrence theorem for the comparison.

Twelve-wise independence suffices under any one of the following additional conditions.

* $h^2=o(m)$.
* None of the relabelled axes is a requested pivot, when comparing only the requested orientations.
* The mean of $\mathcal N(B)/h^4$ over prescribed blocks $B$, multiplied by $h/m$, tends to zero. Here $\mathcal N$ counts ordered pairs of rectangles with the same four outputs. The mean condition can be restricted as in §4.

The analogous extra variance condition also applies to the eight-wise result of split returns when $h=o(k)$. These statements have no relative-size implication for unrestricted $h$.

## 2. A positive estimate despite a signed remainder

Take $P,A$ of [split returns §2](split-returns.md) and put $K_3=\sum_\pi d_\pi^{-2}$, $K=mK_3$. Thus $\|P\|_{S_6}^6=K$ and $(PP^{\mathsf T})^2P$ equals $K/n^3$ on the support of $A$, $n=mh$. Let $G=AA^{\mathsf T}$ and let $D$ keep its entries with both indices above the same name tuple, setting all other entries to zero. This operation is the pinching onto those diagonal blocks. Set
$$
             T_R=\operatorname{tr}G^3-\operatorname{tr}D^3,
$$
and similarly define $T_C$ with $A^{\mathsf T}A$. For unit-bounded real $u,v$,
$$
 |n^{-3}u^{\mathsf T}A v|^2
       \le \frac{4k}{mK_3}
               +\left(\frac{\min(T_R,T_C)}K\right)^{1/3},       \tag{2}
$$
where $k$ is the number of conjugacy classes. The first term tends to zero since $k^2\le mK_3$ by Cauchy on the representation degrees and $K_3\ge1$.

Indeed set $B=G-D$. The key inequality is
$$
 T_R=3\operatorname{tr}D B^2+\operatorname{tr}B^3
               \ge \operatorname{tr}|B|^3 .                     \tag{3}
$$
The mixed term with $D^2 B$ has trace zero. Also $G+D\succeq B$ and $G+D\succeq -B$ since both $G,D$ are positive. In a $B$-eigenbasis every diagonal entry of $G+D$ is therefore at least the absolute value of the corresponding eigenvalue. Consequently $\operatorname{tr}|B|^3\le\operatorname{tr}(G+D)B^2=T_R-\operatorname{tr}D B^2$. No positivity of $B$ was assumed.

Write $R=PP^{\mathsf T}$ and take the same diagonal tests $U,V$ as before. Pair $R U A$ with $RPV$ and use Frobenius Cauchy. The absolute pairing equals $K|n^{-3}u^{\mathsf T}A v|$ and its square is at most $K\langle G,U R^2 U\rangle_F$. Against $B$ use (3) and Schatten Hölder, with $\|UR^2U\|_{S_{3/2}}\le K^{2/3}$. On equal-name pairs $R^2$ is constant $k/(m^2h^3)$ by the fourth-trace support identity (sum the third power along a row of $P$). The absolute entry sum of $D$ is at most $4n^3/m$ by the same per-column bound of split returns. This contributes at most $4k$. Divide by $K^2$ and use the transpose for the other side. This proves (2).

Expand $T_R$ using the common physical word $w$ with names $\lambda=(a,b,c,d,e,f)$ legal in both orders as in [six steps §1](six-arm-returns.md). The term $\operatorname{tr}D^3$ retains precisely the walks with all three row tuples above the same name tuple. This is equivalent to $a=b,\ c=d,\ e=f$. The column condition is $b=c,\ d=e,\ f=a$. As before, equality of a pair of successive letters here refers to names only. Write $E_R,E_C$ for these two events. With $X_0=N_+/m$ and $Y_{\mathcal B}=N_-^{\mathcal B}/m$ now taken at length six,
$$
          0\le T_i/K\le
             \mathbb E_{I_3} 1_{E_i^c}|X_0-1|Y_{\mathcal B}^2
             \qquad(i=R,C).                                    \tag{4}
$$
This follows by the same trace expansion as split returns (3). In particular all contributions of the centred root at a surviving word are summed before taking absolute values. Again split the auxiliary blocks by relabelled axis. Use the row exclusion for $X$, column exclusion for $Y$, and either for $Z$.


## 3. Six-step exceptions

A name word with a singleton letter visits a block exactly once in either direction at every starting name. We treat this main case in §4. There are exactly $m^4K_3$ legal name words. Those with at most two distinct letters have probability $O(1/(m^2K_3))$. Conditional on any name word the physical word average of $Y_{\mathcal B}$ is at most one by the last-step rule for each start, with the allowed list fixed by the names. Thus even the elementary cost $h^2$ for the average of $|X_0-1|Y_{\mathcal B}^2$ is sufficient on words with at most two letters.

For three different letters and no singleton each letter occurs twice. These words have probability $O(1/(mK_3))$. Take a surviving word of this kind and fix an allowed auxiliary start. If a block occurs just once, the expected return for that start conditional on the physical letters is one. Otherwise there are exactly three different blocks, each used twice, since different names require different blocks. They form a connected simple bipartite graph on row and column names with three edges. It must be a tree, either a path or a star. The walk traverses each edge once in each direction and immediately turns around at a leaf.

There exists a leaf whose axis is **different** from the relabelled axis on its incident block. For a path there is a leaf on each side and the relabelled axis is the same on all the allowed auxiliary blocks. For a star with all leaves in $X$, all column names are the same in this auxiliary walk starting on the column side, hence $E_R$ holds. This case was removed for type $X$. For leaves in $Y$ the corresponding event is $E_C$, removed for type $Y$. Type $Z$ never relabels a leaf.

If either occurrence pair of any one of the three letters has identical physical labels, charge $h^2$ for the integrand's **conditional average** as follows. There are three possible equalities and for each we need a bound $O(h)$ on its contribution before the name probability. Bound the square by $hY_{\mathcal B}$ and $|X_0-1|$ by $h$. The conditional physical mean of $Y_{\mathcal B}$ remains at most one even given that equality. Indeed start each closed walk at another point so that a slot outside this equality comes last. For a fixed starting name the cyclic change moves it to a uniquely determined name and preserves its fixed-point count by conjugacy of bijections. The last label is still uniform independent. Each equality has probability $1/h$. This gives the required $O(h)$ after summing, even when several equalities hold.

With different physical labels at all three pairs, expose everything on the auxiliary walk except the selected leaf block. The two steps there induce a derangement of the fibre at its neighbour with uniform off-diagonal transition probabilities, as in [split returns §3](split-returns.md). The rest of the walk is a fixed bijection. The expected number of returns is at most $h/(h-1)\le2$. Thus in either case (singleton block or selected leaf) the auxiliary return has conditional expectation at most two, on the event of different physical labels. Bound $Y_{\mathcal B}^2\le hY_{\mathcal B}$. For a disjoint root and auxiliary pair of starting names the two returns are independent over the table at fixed physical letters. Use the auxiliary bound, then average the root over all physical words by nonnegativity. The proportion of pairs sharing a block is at most $36/m$ by fixing two slots and using name injectivity. On such pairs the unrestricted mean of the product is at most $h$, retaining only the root mean. This gives total conditional cost $O(h+h^2/m)$ for the three-letter case. Multiplying by $O(1/(mK_3))$ proves that all these exceptions cost $o(1)$ under (1). At most twelve independent blocks were used.

## 4. A singleton name and a variance alternative

At a fixed name word with a singleton, each start has mean one over the table at every physical word. The only required property is that the cell at that singleton position is used once, so conditioning on the rest leaves probability $1/h$ on each of the $h$ possible completing edges. The interaction relation on starts in either direction now has at most 36 neighbours per start. Under eighteen-wise independence the proof of [split returns (4)](split-returns.md) applies with six blocks per walk. In particular both absolute centred third moments are $O(h/m+h^2/m^2)$ for the normalized sums, and Hölder gives the desired bound on (4).

For twelve-wise independence we have the variance bound $O(h/m)$ on the root. Let $b$ be the fraction of allowed auxiliary starting names for the given word. As in that note, the cost is bounded in expectation by
$$
          O(\sqrt{h/m})+2h\,\mathbb E(Y_{\mathcal B}-b)^2,         \tag{5}
$$
where we can now integrate over physical labels as well. The crude auxiliary variance $O(h/m)$ works for $h^2=o(m)$. If the auxiliary is endpoint-randomized the singleton cell gives a second moment at most two by the agreement calculation, hence variance $O(1/m)$. Both estimates are uniform over the chosen names.

For an alternative bound let $b_e=\mathcal N(B_e)/h^4$ for the Latin filling of cell $e$. This is independent of every relabelling and unchanged by the orientation by the symmetry of the ordinary cube. For a single auxiliary start with successive cells $e_1,\ldots,e_6$, let $R_i$ count its returns. Then deterministically
$$
            \mathbb E_{w\mid\lambda} R_i(w)^2
                  \le \frac16\sum_{j=1}^6 b_{e_j}.              \tag{6}
$$
Indeed use the paired incidence matrices of [mixed four-table tests §1](../mixed-four-tables.md) in the appropriate directions. At each step average the two copies of the matching at one common uniform physical label, a matrix of norm at most one and fourth Schatten power $b_{e_j}$. The trace of their product is the left side since all six physical letters are independent under the word law for fixed names, even above repeated names. Apply six-factor Schatten Hölder with $\|L\|_{S_6}^6\le\|L\|_{S_4}^4$ for each such contraction and use arithmetic-geometric mean. Compare [circuit lifts (2)](../circuit-lifts.md).

In the variance expansion only interacting pairs contribute. Bound their centred products by the half-sum of their squared residuals. After averaging the physical word, (6) thus bounds the integrated variance by a constant times $1/m$ times the average of $b_e$ along the walks, counting only allowed starts with the full denominator. Each slot under the unrestricted law of legal names and a uniform start has a uniform base cell. Indeed multiplying all name letters on the left preserves both closing identities and makes the chosen letter uniform. Conditional on the letters its relevant endpoint is uniform by the bijective step maps. Hence, after integrating over the singleton-name case with its original probability, the additional term of (5) costs at most
$$
                O\left(\frac h m \frac1{m^2}
                   \sum_{e:\ \text{pivot randomized}} b_e\right).          \tag{7}
$$
We need this only for the pivot-randomized auxiliary group, treating the other groups by the endpoint estimate. The four-factor version of (6) is identical with four in place of six, so (7) also suffices under the eight-wise law of split returns for the noncollapsed four-step case.

## 5. Transfer

The results of §§3–4 apply to the masked word bounds of (4), for both choices of new root after exchanging axes. Equation (2) then gives the sparse second-moment discrepancy. Apply [split returns §2](split-returns.md) to return to the crossed-slot estimates. The one-way pinned estimate uses only eight-wise independence and $h=o(m)$, by [eight blocks §2](eight-blocks.md). This proves the claimed simultaneous comparison. The integer 18 in this note counts independent **block choices** in the particular relabelling model. In [six steps §2](six-arm-returns.md) it counted prescribed **entries** under a uniform joint containment hypothesis without an aspect restriction. These have separate hypotheses.


## 6. Matrix verification and literature comparison

[PinchedSix.lean](PinchedSix.lean), Lean 4.36.0, proves the real finite-dimensional pinching inequality (3) with the eigenvalue absolute third powers on the left as `Ramsey.PinchedSix.pinch_gap`. Its inputs are a partition map to a finite type and positive semidefiniteness of the original matrix. It proves positivity of the pinched matrix, the zero mixed trace, the diagonal estimate and conjugation by the eigenvector unitary. The audit of the final theorem reports only `propext`, `Classical.choice`, `Quot.sound`. None of the probabilistic or transfer claims is formalized by that file.

The inequality itself also follows from [Éric Ricard, An inequality in noncommutative $L_p$-spaces, Theorem 2.1](https://arxiv.org/pdf/1601.07456#page=1), whose statement was checked. For any real $p>2$ it gives
$$
 \operatorname{tr}|G-D|^p
 \le\operatorname{tr}(G-D)(G^{p-1}-D^{p-1})
 =\operatorname{tr}G^p-\operatorname{tr}D G^{p-1}
 \le\operatorname{tr}G^p-\operatorname{tr}D^p .
$$
The equality uses the block diagonal support of $D^{p-1}$. Diagonalize $D$ within its blocks. Each diagonal entry of $G$ is then the corresponding eigenvalue of $D$, so the final step follows by scalar Jensen in the spectral measure of $G$ at each basis vector. This is a deduction from prior work. The direct cubic argument above and its Lean proof do not depend on that result.

[Integer checks](check_pinched_six.py) cover both signed orientations over 40,928 physical words, 324 first moments with a prescribed physical equality, 11,178 three-edge paths and 7,452 stars. Of the three-edge trees, counting choices of the relabelled axis, 44,712 survive the prescribed exclusion. The checker verifies that each survivor has an eligible leaf. The stronger three-axis result with no growth restriction is in [six blocks](six-blocks.md).
