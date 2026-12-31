# Separate (H) for two three-cycle relabellings and failure under joint composition

[PROOF, provisional hand proof] The conclusion uses the local [strip tests](strip-certificates.md) and [one-step signs](one-step-signs.md). Its purpose is to isolate a transfer issue for general Latin squares. In particular (H) for the individual factors of a word in matched labels does not imply (H) for the word.

## 1. Two partial tables

Write $M_s$ for the original matchings on the row and column sets. The statements concern sequences of growing order. Here (H) is the condition in [one-step signs, Theorem B](one-step-signs.md) on partial Latin tables, with undefined moves zero.

* Given any sequence of partial Latin tables, any fixed $\epsilon>0$ and any bounded palette on their entries, choose the three-cycle packings of [crossing cycles §1](crossing-cycles.md) covering at least $|E|-\epsilon n^2$ arms. They can be chosen so that the two output partial tables $A,B$ satisfy (H) in **all three orientations**, also after arbitrary further deletions. The support of $A$ is within the original cells. At $Q^\circ=o(n^3)$ we can also require the support of $B$ to be within the holes.
* For **full** input Latin squares, without any prescribed colouring or hole restriction, the same statement holds with a single choice of outputs missing only $o(n^2)$ arms. This requires an additional argument in §4.

In either case, on the full used domain of label $s$,
$$
  A_s=M_s\pi_s,\qquad B_s=M_s\pi_s^{-1},\qquad
       A_s B_s^{-1} A_s=B_s A_s^{-1}B_s=M_s .                      \tag{1}
$$
The products are maps read right to left, using the **same label** at all three steps. The first two equalities follow from [crossing trades §7](crossing-trades.md), and the last two from $\pi_s^3=1$ on that domain. Thus the product is the original partial table with just the unused arms deleted. In particular any hypothetical dense free sequence would, at fixed small loss, have a dense free subtable of the form (1) with each factor satisfying (H) in all orientations. We will give an unconditional failure of (H) transfer in §5, on inputs that do have many witnesses.

## 2. A criterion for the outputs

Use a fixed catalogue $\mathscr D_n$ of $\exp(o(n^2))$ subsets of $X\times Y\times Z$, including all three permutations of the tests in [strip certificates §1](strip-certificates.md), with level sets and the differences of two tests used there. It suffices that each output $T$ obeys
$$
     \forall\alpha>0\ \exists\beta>0\ \forall n\gg1:
     \quad \max_{\substack{D\in\mathscr D_n\\|D|\le\beta n^3}}
                            |T\cap D| < \alpha n^2 .               \tag{2}
$$
Indeed, a failure of (H) gives a positive-density intersection with a test of vanishing slice densities along a subsequence by [strip certificates §2](strip-certificates.md). Such a test has $o(n^3)$ total size. The condition in (2) is hereditary under all deletions. Moreover by §3 of the same reference every fixed positive-density subset of either output has $\Omega(n^3)$ ordered occupied crossings separately in each orientation. The implied constant may depend on the sequence and the density. A sequence of subsets contradicting this assertion would be almost covered by one of the vanishing tests.

We detail the (H) criterion for clarity. For a balanced sign $f$ of vanishing box norm, failure of the one-step test gives a nonvanishing pairing of actual triples with
$$
 D_s(x,y)=\frac1n\sum_{u} w_s(u) f(x,M_su) f(u,y),
$$
where $M_s$ here denotes the tested matching, and the weights are signs or zero on its domain. Indeed in each nonnegative box fourth power freeze a row and a column to get two one-variable sign tests, then reindex by the matched column. Each slice of $D_s$ has vanishing normalized squared norm by the operator bound on $f$. A fixed positive level of $|D_s|$ thus has vanishing slice densities. The simultaneous strip approximation preserves a positive-density intersection at half this level, giving the contradiction. The same catalogue works with the weights and functions selected after seeing the table.

## 3. Fixed target loss

Run the rounding of [crossing cycles §§5–6](crossing-cycles.md) for a directed triangle, using labelled copies. Its number of rounds is bounded solely in terms of the fixed parameters. The chance of accepting all copies in any specified list of $j$ distinct copies is at most $(C/n^2)^j$. This follows from the independent proposal variables, without conditioning on a successful total size.

For either output any one specified triple occurs in at most $3n$ labelled copies. Its label fixes the matching. Its row and column fix two arm indices once the arc is known, with at most $n$ choices of the third arm. Thus an arbitrary $D$ of size at most $\beta n^3$ can be hit by at most $3\beta n^4$ candidate copies. Each gives at most three output triples. The probability of intersection at least $\alpha n^2$ is at most
$$
  \binom{\lfloor 3\beta n^4\rfloor}{j}(C/n^2)^j
             \ \le\ (9\mathrm e C\beta/\alpha)^j,\qquad
                 j=\lceil\alpha n^2/3\rceil .                     \tag{3}
$$
For fixed $\alpha$ choose $\beta$ small. The bound is exponentially small in $n^2$, even after the union over both outputs and the entire catalogue. Simultaneously impose these conditions for a slowly growing initial list $\alpha=1,1/2,1/3,\ldots$. The target size holds with probability at least $1/2$ by the choice of parameters in crossing cycles §6, so there is a joint choice satisfying (2).

The constants in this proof need not stay bounded as the allowed loss $\epsilon$ decreases. Simply sending $\epsilon$ to zero in the fixed-loss construction would not prove the full-input assertion.

## 4. Vanishing loss for full inputs

For full squares the fractional packing is explicit. Take **all** ordered directed triangles on the $n$ arms of each label, without a distinct-completing-label requirement. Give each copy weight
$$
                     1/(3(n-1)(n-2)).
$$
The load of every vertex in each of the three roles is one. For an arm there are three choices of its index, then the remaining arms. For a fixed board cell as source, each of the $n-1$ labels other than its own gives two distinct arms in a specified order, and any third arm is available. The same count applies to targets. The total weight is $n^2/3$, the maximum weight is $O(n^{-2})$ and the pair loads are $O(1/n)$ by crossing cycles §5.

Run the rounding there with uniformity nine, proposal parameter $\alpha_0=1/j$ and $j^2$ rounds for successively larger **fixed** integers $j>18$. For every prefix of $t\le j^2$ rounds the expected fraction of uncovered arms is at most
$$
             9/j+\exp(-t/j)+o_{n\to\infty;j}(1)                  \tag{4}
$$
by the calculation in [crossing trades §6](crossing-trades.md). Choose $j=j(n)\to\infty$ sufficiently slowly that the last error is at most $1/j$ simultaneously for all these prefixes. The final loss fraction is at most $j^{-1/2}$ with probability tending to one.

For $i\ge1$ put $\alpha_i=2^{-i}$ and choose $R_i$ large enough that $2e^{-R_i}/\alpha_i<2^{-i-5}$. At $t_i=\lceil R_i j\rceil$, the chance of more than $\alpha_i n^2/2$ uncovered arms is at most $2^{-i-4}$ for large $j$ by (4). A bounded total probability less than $1/4$ suffices for all such exceptional events, using a slowly growing initial list of $i$ with $t_i\le j^2$.

Through this prefix every individual proposal probability is bounded by
$$
          \frac{1}{3j(n-1)(n-2)}(1-1/j)^{-8t_i}.
$$
Summing over its rounds gives at most $C_i/n^2$ **independently of $j$**. For any specified list of copies the corresponding upper bound multiplies, by the independent proposal variables. Use (3) on this prefix with threshold $\alpha_i/2$ and a fixed $\beta_i$ depending only on $i$. With probability tending to one the required bounds hold for both outputs and a slowly growing initial list of $i$. On the good uncovered-arm events later rounds add at most $\alpha_i n^2/2$ cells to either output, because each cycle uses as many arms as output cells. This proves (2) jointly with vanishing final loss. The two diagonal choices can be made in order, first $j(n)$ for (4), then the number of prefix tests. No rate of convergence in (H) is used.

## 5. A certificate against composition closure

Take binary addition on $\mathbb F_2^d$ of order $n=2^d$, so $M_sx=s+x$. Put $f(x,y)=(-1)^{x\cdot y}$. Its normalized box fourth power is $1/n$ by character orthogonality. On each matched rectangle
$$
             f(x,y)f(M_s^{-1}y,M_s x)=
                         (-1)^{s\cdot x+s\cdot y+s\cdot s}.
$$
This product separates and its box fourth power is one. After deleting $o(n^2)$ arbitrary entries of the addition table the product is the same on each surviving matched domain and zero outside. Its average box fourth power tends to one since the domains have average relative size tending to one. The sign $f$ can be balanced by changing $n/2$ entries, since its sum is $n$. This changes either box average by $O(1/n)$, by the union bound on the four or eight tests, all partial moves being injective. The resulting product table therefore fails (H) by the balanced-sign characterization, even on the nearly full domain of (1). In contrast both partial tables in (1) satisfy (H) at all pivots.

This example concerns separate tests on the factors. In particular it leaves open a test with joint information on the factors or on the prescribed label permutations. Binary addition itself is not a sparse example for BES.

## 6. Every nonzero shift simultaneously on full inputs

In fact fix any integer $k\ge2$ and a full Latin input. There are permutations $\pi_s$ on subsets of the rows, each made of $k$-cycles, with total domain loss $o(n^2)$, for which **all** the tables
$$
                      T_{j,s}=M_s\pi_s^j,\qquad 1\le j<k,          \tag{5}
$$
are partial Latin and satisfy (H) simultaneously at all pivots. Even every partial Latin subtable of their union in the three-coordinate space satisfies (H). The union itself need not be partial Latin. Put $T_{0,s}$ equal to the original matching on the used domain. Then
$$
        T_{a,s}T_{b,s}^{-1}T_{c,s}=T_{a-b+c,s}\quad\bmod k.         \tag{6}
$$
In particular for $k\ge3$ the missing shift zero is recovered from $1,2,1$. For $k\ge4$ even three distinct nonzero shifts can be used, for example $1,3,2$.

Use all ordered $k$-tuples of distinct arms at each label. There are $k$ separate capacity classes for shifts $j=0,\ldots,k-1$. Each tuple uses $k$ cells in each class, the pairs $(x_i,M_s x_{i+j})$ with indices read cyclically. The fractional weights are constant
$$
             \left(k(n-1)(n-2)\cdots(n-k+1)\right)^{-1}.
$$
Each vertex has load one. At shift zero fix the given cell and order the remaining arms. At any other shift, given the slot $i$ and cell, choose one of the $n-1$ labels distinct from that cell's own, then the $k-2$ remaining arms in order. The pair load is $O_k(1/n)$. The proof of [crossing cycles §5](crossing-cycles.md) applies, with one additional possibility for distinct nonzero shifts. Two crosses can use opposite orders on the same pair of indices. Then the two specified board cells recover the original two arms by exchanging columns, hence also the label. This gives at most $O_k(n^{k-2})$ completions. No directed cross occurs twice within a tuple.

Apply §4 with uniformity $k^2$ and $j$ there larger than $2k^2$. The round bound through each fixed prefix time is now $O_{k,i}(n^{1-k})$ per tuple. For a given nonzero shift a specified triple belongs to at most $k n^{k-2}$ candidates. Therefore the same proof of (3) works with $k$ cells per copy, and a union bound over the fixed list of shifts proves (2) for each. The union has the same avoidance property by summing intersections. For shift zero (2) can fail as in §5. This distinction holds even though each nonzero shift in a given label uses exactly the same sets of rows and columns as shift zero.

## 7. A reduction keeping the zero-count requirement

Here is a precise restricted version equivalent to unrestricted BES$(7,4)$ under the elementary reduction of [regular input §3](latin-regular-input.md). One may test the following assertion for sequences of **pairs** of order-$n$ partial Latin tables $A,B$.

1. Their occupied boards are disjoint, and the two matchings at each label $s$ have common domain and common range.
2. On their domain $B_s^{-1}A_s$ consists entirely of three-cycles. The matchings $M_s=A_s B_s^{-1}A_s$ together form a partial Latin table of density bounded below. Its occupied board is disjoint from that of $B$.
3. Every partial Latin subtable of $A\cup B$ satisfies (H) in every orientation, along every subsequence.

The assertion is that such an $M$ must contain a four-set on at most seven points for all sufficiently large orders in the sequence. It is enough even to require, as an additional hypothesis for the restricted assertion, that the symmetric difference between the occupied boards of $M$ and $A$ has size at most $\xi |M|$, for any one **fixed** $\xi>0$. Here $|M|$ counts entries. This last assertion is not made for a prescribed vanishing $\xi$.

Unrestricted BES would imply this directly. In the converse direction start with dense free partial Latin tables $E$ of density at least $\delta>0$. Use §1 with $\epsilon<\delta/2$ and $2\epsilon<\xi(\delta-\epsilon)$. Take $A,B$ as in (1). The product $M$ is an actual subtable of $E$. The disjointness and the bound on the symmetric difference follow because $A,M$ are both supported on $E$ with at most $\epsilon n^2$ omissions each, and $B$ is supported entirely outside $E$. On a common domain $B_s^{-1}A_s=\pi_s^2$. The catalogue property (2) holds on the union since it holds separately on the two pieces. This verifies all hypotheses while $M$ is still free.

The binary addition counterexample in §5 tests an implication about (H) alone. It does not have the disjoint occupied boards of this reduction, and the product there contains many four-sets. The restricted assertion remains open.

## 8. Local checks

The [checker](code/check_codex_crossing_cycles.py) tested 1,088 four-role records, 49,644 oriented stars, 86,494 distinct joint loads, 597 unit fractional loads, 360 actual recovered triples, 47 price-bin comparisons, 64 joint survival identities and 37,448 binary phase evaluations. In the hole example the check concerns the selected cycles, with no freeness assumption on other cells. These tests do not certify the regularity, rounding or asymptotic (H) arguments.

## 9. Failure of (H) transfer even with disjointness and vanishing board error

The following seven-point base per part imposes **all** the structural hypotheses of §7, including the disjointness conditions, on a counterexample to the implication about (H). Take $s\in\mathbb Z/7$, let $(d_0,d_1,d_2)=(0,1,3)$, and read subscripts modulo three. On label $s$ take the three rows and columns
$$
          x_i=s+d_{i+1},\qquad y_i=s+d_i+d_{i+1}.
$$
Put the matchings $M_s^0,A_s^0,B_s^0$ at the pairs $(x_i,y_i),(x_i,y_{i+1}),(x_i,y_{i-1})$, respectively. Each is Latin on its support. Indeed the three column-minus-row differences for these tables are
$$
                 d_i,\qquad d_{i+2},\qquad 4-2d_{i+1},
$$
respectively. Each list has distinct values, and translates of a single pair by $s$ fill exactly that difference. The first two boards coincide, and the third is disjoint from them since its differences are $2,5,4$. At each label the same row three-cycle generates the three matchings. The base $M^0$ itself has no four-set on at most seven points, as also checked by direct enumeration below. The composition argument only needs its displayed matchings.

Take arbitrary full inner Latin squares of order $m\to\infty$ and apply §4 to obtain the inner tables $A^1,B^1$ with product $M^1$ omitting $o(m^2)$ original entries. Form the direct products $A=A^0\times A^1$, $B=B^0\times B^1$ on order $n=7m$, with labels $(s,t)$. Then
$$
             A_{s,t} B_{s,t}^{-1} A_{s,t}=M_s^0\times M_t^1 .
$$
The domain permutations still consist of three-cycles, since the base cycles have length three and the inner cycles have order dividing three. The two tables have disjoint boards, their product $M$ is disjoint from $B$, and the symmetric difference between the boards of $M$ and $A$ is $o(n^2)$ by the nearly full inner supports. All three have density $3/7+o(1)$.

Every partial Latin subtable of $A\cup B$ satisfies (H) in every orientation. To see the required uniformity in §4, include in the inner catalogue the restrictions of the order-$7m$ catalogue to each fixed triple of outer coordinates. There are still $\exp(o(m^2))$ tests and any test of size at most $\beta n^3$ leaves at most $343\beta m^3$ triples in each restriction. Applying (2) to this enlarged catalogue and summing over the bounded number of base triples proves the claim. This works even for a mixture chosen after seeing both tables.

Finally take inner binary addition and use the sign of §5 on the two inner coordinates only. The box fourth power still tends to zero and the sign can be balanced with $o(n^2)$ changes. On each matched domain the moved product separates. Its average box fourth power tends to $(3/7)^4$, since on average the domain sizes are $(3/7+o(1))n$ with mean absolute error $o(n)$. This calculation also works after permuting the axes, by the symmetry of inner binary addition and the three-regularity of the outer base. Hence the product fails (H) at **every** orientation. At the same time each fixed occupied base triple carries a nearly full copy of binary addition, so the product has $\Omega(n^3)$ witnesses. For example deletion of $o(m^2)$ entries spoils at most $o(m^3)$ of its ordered matched trials, by the four uniform marginals. Thus replacing the goal of the restricted assertion by a deduction of (H) would lose valid examples with many witnesses.

The [additional checker](code/check_codex_crossing_composition.py) verified the fractional weights and pair-load bounds in §6 on 34,540 tuples, examined all 5,985 four-sets of the base, and tested 71,442 product identities and 36,792 separation minors. The inner shifts in the product tests are toy permutations. The (H) conclusions depend on the asymptotic selection proof.
