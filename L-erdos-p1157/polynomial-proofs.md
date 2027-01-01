# A polynomial bound on all finite same-axis proofs

[PROOF, provisional hand proof] The following replaces the exponential bound in [terminal quadrangles §6](terminal-quadrangles.md). The idea is to select a radius using **physical mass**. Near-fullness of the resulting partial Latin table of names then propagates one gap in distance to every vertex. All lengths are in the original cyclic presentation before pinning.

## 1. Statement

Use either of the two regimes of terminal quadrangles §6, with minimum degrees at least $\delta n$ for fixed $\delta>0$. Thus $n$ bounds the side sizes, $K=\mathcal N/n^4$ and we have either

* free tables extremal at a positive limiting value for fixed positive weights in [extremal names §1](extremal-names.md), with $K=o(n)$, or
* equal sides, density tending to half, $N=o(n^3)$ witnesses and $K(1+N/n^2)=o(n)$.

In the second case sides $(1+o(1))n$ also work, by padding and ignoring the dummy vertices on applying the name theorem. One may use $n$ equal to the largest side. For the first case $K=o(n)$ uses [ordinary scarcity](ordinary-scarcity.md) if it is not assumed separately.

Let $d$ be the extended conjugated-relator distance between physical generators. There is a fixed $C$ such that, for all sufficiently late terms on all three parts,
$$
            d(s,t)<\infty\quad\Longrightarrow\quad
            d(s,t)\le (2+K)^C .                                    \tag{1}
$$
This is an existence bound on the exponent. The group identification, polynomial-time equality detection and the order bound $O_\delta(K)$ of terminal quadrangles continue to hold. The proof below also puts a bound on the number of simultaneous rounds of short comparisons needed. The word length counts occurrences with multiplicity, even if an intermediate comparison is reused.

## 2. Selecting one radius simultaneously

Put $M=\lceil K\delta^{-16}\rceil$. By [eight-ten (1)](eight-ten.md) each part has a partition into at most $M$ sets of diameter at most twenty. Use a maximal subset of pairwise distances greater than ten, and assign to a covering centre. For a uniform vertex $v$ on a given part with law $\mu$, this gives
$$
          \mathbb E_v\log\frac1{\mu(B(v,20))}\le\log M
$$
by entropy of the partition. Use closed balls and $D=10^6$. For any positive integer $l$ some $r=20D^i$, $0\le i<l$, satisfies
$$
       \sum_{\rm parts}\mathbb E_v
             \log\frac{\mu(B(v,Dr))}{\mu(B(v,r))}
                    \le 3\log M/l.                                \tag{2}
$$
This follows by telescoping. Take $l/\log(2+M)\to\infty$. Except on $o(1)$ mass per axis we have
$\mu(B(v,Dr))\le(1+o(1))\mu(B(v,r))$ uniformly.

Choose a maximal list of such good vertices on each part at mutual distance greater than $3r$. Their $r$-balls are disjoint. In fact the centres are at distance greater than $(D-1)r$, since otherwise the smaller ball and the larger both lie within the $Dr$-ball about the centre of the smaller, contradicting the mass estimate. The $3r$-balls cover all good vertices, so the $r$-balls alone cover all but $o(1)$ mass. There are at most $M$ of them per part. Call these balls classes for now. Within each, distances are at most $2r$, and between them greater than $(D-3)r$.

On these classes the represented triple types form a partial Latin table. Two triples agreeing on two classes give third vertices at distance at most $2+4r$. This uses only two cell equations. Give the unassigned vertices a single extra name per part and ignore the $o(n^2)$ entries meeting them. The large-class branch of [extremal names §§3–4](extremal-names.md) or [scale dichotomy §1](scale-dichotomy.md) now applies, respectively, since $M=O_\delta(K)$ and the bounds of §1 hold. We obtain lists of $(1+o(1))m$ classes of sizes $(1+o(1))|X|/m$ on $X$ and similarly on the other parts, carrying almost all physical vertices. The table on the lists misses $o(m^2)$ pairs on each projection. Dropping the extra name costs negligible mass. By trimming $o(m)$ classes we may require that each remaining class misses just $o(m)$ partners on either projection within the lists. Call these the typical classes. When $m$ stays bounded the typical table is full.

## 3. Propagating the gap

For **any** two physical vertices $s,t$ of one part we claim
$$
                    d(s,t)\le 10^4 r\quad\Longrightarrow\quad
                    d(s,t)\le 46r .                               \tag{3}
$$
Work on the other two parts, with outputs on this part. Choose one actual entry at each of $s,t$ with both partners in typical classes. These exist since losing $o(n)$ vertices costs $o(n)$ entries at each link. For each chosen entry form a rectangle starting there, working with classes at the remaining corners. Prescribe the same two typical output classes $a,u$ at the adjacent positions in both rectangles. For a $1-o(1)$ fraction of the $(a,u)$ choices this is possible simultaneously, with both opposite positions also filled by typical classes. Indeed each of the two initial partner classes misses only $o(m)$ desired outputs, and on successful choices the new rows and columns are individually injective functions of the corresponding output, so the $o(m^2)$ holes at the opposite position are negligible. No common physical representative for occurrences of a class is required.

Take one representative per typical class and treat the original two entries as having outputs $s,t$ themselves. Each of the eight corner relations, after moving to these representatives, has cost at most $1+6r$. With three close outputs the fourth outputs have distance at most $8(1+6r)$ plus the sum of the three corresponding distances. This follows by the three-corner formula $b=a s^{-1}u$ in cyclic notation and bi-invariance. Here only $d(s,t)$ needs to be added. Thus the opposite classes must be equal by the separation in §2. Now solve at the initial corner with the other three outputs identical. More precisely, the two initial equations each cost at most $1+4r$ since their outputs were unchanged. This gives
$$
             d(s,t)\le 2(1+4r)+6(1+6r)=8+44r\le46r .
$$
This proof works for arbitrary coincidences of physical vertices or classes.

Consequently $d\le46r$ is an equivalence relation by the triangle inequality and (3), with distinct classes at distance greater than $10^4r$. The quotient is partial Latin and satisfies the quadrangle criterion on every projection. Indeed even a two-rectangle discrepancy costs at most $8(1+3\cdot46r)$ between representatives. Typical classes have stayed distinct and each belongs to one quotient class. Every original vertex has $\Omega(n)$ entries with typical partners giving $\Omega(m)$ distinct typical class pairs by the size bound on the original typical classes. Thus all three properties of [terminal quadrangles §1](terminal-quadrangles.md) hold. Its group embedding separates all quotient classes in the original presentation. This proves that every finite distance is at most $46r$.

## 4. A fixed exponent

If (1) fails for all fixed exponents, take a subsequence with a finite distance greater than $(2+K)^j$ for $j\to\infty$. In (2) take $l=\lceil\sqrt j\log(2+M)\rceil$. Then $46r\le920 D^l<(2+K)^j$ eventually. Sections 2–3 contradict the choice. This also proves uniformity over any family of permitted restrictions for which every sequence of choices still satisfies §1, using the original upper bound on $K$ when convenient.

For the comparison depth, start with the actual equalities at costs at most ten, tested as in eight-ten §2. In each parallel round join by transitivity through one intermediate vertex, by the two-cell comparison and by the eight-cell comparison. More explicitly the latter two tests allow a physical entry at each slot, provided all repeated inputs and corresponding known outputs have already been equated. Each round is sound by the cell equations. To realize the small balls in §2 one needs to account for proofs of radius $r$ that may use more general words. The next paragraph gives a construction that avoids this problem.

Instead of the full distance, give each same-axis comparison the minimum cost of a derivation tree. Use an identity leaf of cost zero, reversal for free, sum of costs at a transitivity node, and at a two-cell or two-rectangle node charge the number of entries plus the costs of matching the repeated inputs and corresponding known outputs. In a rectangle match the four pairs of inputs along its sides, allowing different physical representatives, with two rectangles giving eight input pairs. These charges are valid by moving one representative of each pair to the other. The resulting extended distance is symmetric and satisfies the triangle inequality. Every eight or ten comparison of [eight-ten §2](eight-ten.md) is available at its stated charge. Sections 2–3 apply verbatim with these costs, including the sharper bound in (3) since each input pair inside a ball costs at most $2r$. In the quotient test each of the eight input pairs and three known output pairs costs at most $46r$, also within the gap. This proves (1) for the tree cost, which bounds the original word cost.

A tree of total charge $B$ has $O(1+B)$ nodes after removing redundant identity and transitivity steps. It can be balanced for parallel evaluation by allowing one open comparison as a hypothesis. For precision, use also implications $a\Rightarrow b$ between individual comparison facts. Include tautologies and unconditional facts, compose implications, and at a fixed-arity rule allow one premise to be left open. These operations are sound and have polynomially many possible records. A subtree with one open leaf can be recorded by its implication. Any ordinary proof tree can be evaluated in $O(\log(2+B))$ rounds of these enlarged operations. To see this, contract a constant fraction of the tree each stage. Treat an already evaluated unary chain as one implication and a closed leaf as a fact. If a positive fraction of nodes are leaves, plug them into their parents in parallel, keeping the remaining fixed-arity rules with some premisses filled. Their stored implications before or after a rule can be composed when it becomes unary. Otherwise a positive fraction of nodes are unary by the degree sum, so disjoint consecutive unary pairs can be composed in parallel. In the latter argument take the leaf fraction below $1/10$, since the number of maximal unary chains is at most twice the leaf count plus one. This proves an $O(\log(2+K))$ round bound for this enlarged system on the stated sequences. It is not a bound for the unaugmented merge process.

## 5. Removing the size condition at half

In the second regime of §1, **drop $K(1+N/n^2)=o(n)$ altogether**. There is also no need for ordinary scarcity. We give the additional argument since it uses a different input from the scale dichotomy.

Whenever a partial Latin table of names obeys the quadrangle criterion, all its restrictions and all subsets of its entries obey the hereditary cube condition of [unequal names §5](unequal-names.md). Indeed on parts of sizes at most $q$ and with at least $\beta q^2$ entries, there are at least $\beta^4 q^4$ ordered rectangles. The quadrangle criterion bounds the support of their output words by $q^3$. Thus there are at least $\beta^8 q^5$ ordinary octahedra. This implication also works on the samples of §5 there. At half with subcubic counts the actual two-sided errors vanish on all three projections by [triangle lift cap §2](triangle-lift-cap.md). Consequently [unequal names §§5,7](unequal-names.md) gives the common-restriction cut conclusion (4) there for each projection with full alignment up to $o(n^2)$ exceptions. The extension to the full retained mass uses [half cap §1](half-cap.md). These are the comparison inputs for this strengthening.

For any such aligned partial Latin name table the typical class conclusion of [saturated names §2](saturated-names.md) follows without a metric realization. More explicitly, on represented cells with three class sizes $u,v,w$ and multiplicity $l$, the three estimates give summed absolute errors $o(n^2)$ in $2l\simeq uv,vw,wu$, including the missing pair mass on each projection. On a random retained entry all ratios of sizes tend to one in probability. Each such pair law is $o(1)$ in total variation from the independent physical name law, so fixing a typical size gives a common scale. This scale diverges by the bounded-fibre test of unequal names §7. The retained name lists are near full by the missing pair estimates. This proves precisely the input at the end of §2 here.

Indeed the classes selected in §2 already obey the quadrangle criterion, since its possible discrepancy costs at most $8+22r$ by matching eight repeated inputs and three outputs. This works also for the tree cost. Thus §§2–4 still apply and give (1). Independently, the terminal table of [bounded octahedra §1](bounded-octahedra.md) always obeys the same criterion. Applying the same argument to that table gives [terminal quadrangles §6](terminal-quadrangles.md) in this enlarged regime, with the same conclusion about **every** generator, all equality classes and the normalized group. This proves also [log resilience](log-resilience.md) throughout this regime. In particular even without any assumed scale bound the normalized group has order $o(n)$ and $O_\delta(K)$.

At this level of generality the common-restriction cut estimate has the supremum **outside** the sum. We have not used independent cut tests chosen separately inside all cells. For the latter conclusion use the extra size hypothesis as in [scale dichotomy](scale-dichotomy.md).
