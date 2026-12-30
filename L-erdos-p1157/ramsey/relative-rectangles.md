# Relative density in an invariant factor at scales of bounded growth

[JOINT CONSEQUENCE, provisional hand proof] We use p1157 [angular rectangles §§1–5](../angular-rectangles.md) and [three-input paths §§1–3](three-input-paths.md). The path argument can be normalized by a **local** size parameter. This gives a uniform lower bound for the compact kernel under an additional volume hypothesis. The full indicator can still have holes invisible to rectangular tests.

## 1. Statement

Use the half regime and notation of angular rectangles. Thus $N=o(n^3)$, $|S|\ge\rho n$, and $L$ is an angularly invariant indicator covering the unmasked discrepancy on $S^2$ in mean. No assumption on $K(S)$ is used here. On a subsequence take the compact kernel $k$ of that note. On the row and label sides use the compact metric probability supports $(\mathcal X,\mu)$ and $(\mathcal Y,\nu)$ with metrics matched by the involutions $O$ there. A uniform symbol gives a random $O$, and for each $u,v$ in the supports $Ou$ has law $\nu$ and $Ov$ law $\mu$. All the balls of a given radius $r>0$ on either side have a common positive mass $v(r)$. Indeed each isometry takes one ball to a ball of equal mass. Varying the isometry at a fixed centre gives the equality at almost every opposite centre, and repeating for each original centre gives the assertion.

Suppose along a sequence $r\downarrow0$ we have
$$
                          v(64r)\le D v(r)                        \tag{1}
$$
for fixed $D$. Then
$$
 \boxed{\quad \operatorname{ess\,inf}_{\mu\times\nu} k>0 .\quad}     \tag{2}
$$
In particular on this subsequence there is $c>0$ such that
$$
    \mathbb E_{x,b}1_P(x)1_B(b)L(x,b)
          \ge c\, |P||B|/n^2-o(1)                               \tag{3}
$$
uniformly over all row and label sets, with error in the full denominator. The constant is independent of the two densities. This goes beyond a positive lower bound depending arbitrarily on their fixed lower limits.

One can use any compatible metrics for which the almost sure matching maps are isometries. More generally the proof works for a sequence of continuous pseudometrics with that property, balls of common mass and (1), provided that the diameters of the $12r$ balls in a fixed compatible metric tend uniformly to zero. In particular it works for nested finite clopen partitions exchanged by the matching maps and separating points, by taking the discrete distance on the quotient and $64r<1$. For a compact support in a fixed Euclidean dimension with the isometric Euclidean metric, (1) follows by covering a ball of radius $64r$ by a bounded number of balls of radius $r$ with centres on the support. A maximal $r/2$-separated family has bounded size by packing disjoint Euclidean balls of radius $r/4$. We do not assume that an arbitrary compact factor has either property.

## 2. Selecting small rectangles

We may ensure continuity of all ball probabilities at the finitely many integer multiples up to $40r$ used below. To make this adjustment, take open balls and slightly decrease $r$ while preserving at least half the original $v(r)$ by left continuity. Avoid the countably many atoms and allow $2D$ in the volume bound. For pseudometrics from clopen partitions no adjustment is required.

Pass to the limiting marked measure of labels of $S$ on $\mathcal Y$ and write $s(v)\in[0,1]$ for its density relative to $\nu$. Its integral is at least $\rho$. First it suffices to show
$$
        \operatorname{ess\,inf}_{u,v:\,s(v)\ge\rho/2} k(u,v)>0 .
                                                                    \tag{4}
$$
Indeed $k(u,v)=k(Ov,Ou)$ for almost every triple of the product variables and the independent isometry. The event $s(Ou)\ge\rho/2$ has probability bounded below for each $u$, and the product law of independent $u,v$ is preserved at every admissible $O$. Fubini transfers any lower bound in (4) to (2).

The averaging operator over balls at each of the chosen radii is an $L^1$ contraction because of equal ball mass and symmetry of the distance. As the radii shrink it converges strongly to the identity on $L^1$ by continuous approximation. The same holds for two independent balls on the product. If (4) fails, there are therefore radii tending to zero and centres $u_0,v_0$, allowed to vary with the radius, such that
$$
   \fint_{B(v_0,r)} s\,d\nu\ge\rho/4,\qquad
   \fint_{B(u_0,12r)\times B(v_0,12r)} k\,d(\mu\times\nu)=o(1).
                                                                    \tag{5}
$$
For each positive integer $j$ the set with $k<1/j$ and $s\ge\rho/2$ has positive product measure. Choose the radius small enough for both averaged functions to be within $1/j$ on a positive part of that set. No uniformity of differentiation in the centre is required.

## 3. Local coordinates in the finite systems

For one fixed choice in (5) let $X_a,Y_a$ consist of vertices with coordinates in the open balls of radius $ar$ about $u_0,v_0$ respectively, $1\le a\le40$. Define symbol sets $Z_a$ as follows. In the compact space of measures on the product, the support of the limiting law of matching measures consists of graph couplings of the isometries in angular rectangles §3. The map from such a coupling to the image of $v_0$ is continuous. Indeed the family of blockwise orthogonal maps is compact for coordinatewise convergence, the induced graph laws are continuous there, and agreement almost everywhere of two continuous maps implies equality on the support. Restrict to the closed subset mapping the compact supports onto one another. Equivalently, a convergent sequence of these couplings admits a subsequence of convergent isometries and the image is fixed by the limiting coupling.

For the empirical matching law at each symbol $t$ choose a nearest point of this fixed compact support of limiting couplings in any metric for weak convergence. Denote the selected map by $O_t$. The distance to the chosen point tends to zero in mean by weak convergence of the laws. Thus the joint law of the projection and a random matched pair converges to the corresponding graph-law experiment. Here we may first project vertex coordinates to the limiting metric supports by nearest points. The perturbation tends to zero in probability by weak convergence and does not change the limiting tests. In particular the distance between the row coordinate and $O_t$ applied to the label coordinate tends to zero in probability on actual edges. This holds for each fixed compatible metric or continuous pseudometric by continuity on the compact supports. Uniform-edge and uniform-symbol sampling followed by a uniform matched pair differ by $o(1)$ on bounded tests by degree concentration.

Put $Z_a=\{t:d_{\mathcal X}(O_t v_0,u_0)<ar\}$. Each of $X_a,Y_a,Z_a$ has limiting density $v(ar)$ by continuity of the thresholds. For almost every edge in the full denominator, two coordinates lying in the respective sets of indices $a,b$ force the third into the set of index $a+b+1$, whenever this index is used. This follows by the triangle inequality and the isometry, in all three orders.

Now take a diagonal sequence of systems tending to infinity so slowly in the choices of (5) that, writing $m=\lceil n v(r)\rceil\to\infty$,
* the unit sets have sizes $(1+o(1))m$ and the sets through index 40 have sizes $O_D(m)$,
* the just stated failures of the ball implications number $o(m^2)$,
* all three shadow cut errors are $o(m^2)$ and the angular exceptions are $o(m^3)$,
* $|S\cap Y_1|\ge\rho m/5$, and the sum of $L$ on $X_{12}\times Y_{12}$ is $o(m^2)$,
* the sum of the uncovered discrepancies in (1) of angular rectangles, with all four free coordinates counted, is $o(m^4)$.

Each is a fixed-radius condition before taking the diagonal, by (5), step testing, cut approximation and the original vanishing errors. For the penultimate assertion the ratio $v(12r)/v(r)$ is bounded. Vanishing of the normalized global error alone would not justify an arbitrary shrinking radius.

## 4. Local moving tests

Here is the precise rescaling of [moving glue §§1,3–4](moving-glue.md). Take any orientation of an output and a test point in the sets of index at most 12. The input coordinates of a position have spaces of size $O_D(m)$ with full counting denominators $m$. Use any fixed number of masks as in that note, with conditional output atoms $O_D(1/m)$ in the full laws. In our applications these follow from partial injectivity in an omitted input. For a fixed positive mass before asking for the status of the tested pair, each value occurs with positive mass.

For the implication from positive occupied mass to positive missing mass, restrict the host to sets of index 30 on the three sides. Its shadow on the test rectangle agrees with the original up to $o(m^2)$ entries by the ball implications. Pad the parts by isolates to a common integer order $O_D(m)$ at least $m$ and pad all input sets as necessary, with missing positions given zero mass. The occupied-cross error is $o(m^3)$ and the forward direction of moving glue has no half-density requirement. Errors in the tested shadow cost $o(1)$ by the atom bound. This argument also applies with input sets and tests up to index 14, since $14+14+1\le30$.

For the other direction use a fresh vertex of the third part in its **unit** set. For all but $o(m^2)$ output-test pairs the number of such fresh vertices adjacent to both is $(1/4+o(1))m$ in mean absolute error. This is the ordinary common-neighbour estimate from the two cut bounds on sets of order $O_D(m)$, by centring one factor and applying its vanishing normalized operator norm to the rows of the other. The reindexed output and test point under this move belong to the sets of index 14 except on negligible mass by $12+1+1=14$. The pair sign flips up to $o(m^3)$ exceptional steps. For each fixed fresh vertex apply the preceding occupied-to-missing implication with the two tested sides exchanged, exactly as in moving glue §3. Averaging over the good fresh choices gives the reverse implication. The reindexing at a single fresh vertex is injective, so all conditional atom bounds survive. We have used the original host for the flip. No claim of half density of the padded table was needed.


## 5. Counting the localized paths

Take $S_1=S\cap Y_1$. Run [coloured paths §§2–5](coloured-paths.md) with one colour and [three-input paths §§2–3](three-input-paths.md), in the notation of the latter. We check the normalization because a qualitative count with $n$ as parameter at fixed radius would not suffice.

Start with $x,x_1\in X_1$ and labels $j,o\in S_1$. There are $\Omega(m^3)$ oriented arcs $j\to o$ over these $x$, by the cut of $F$, Cauchy and the $o(m^3)$ flip exceptions. Use any positive subfamily at this scale. Doubling over $x,x_1$ at fixed $j,o$ gives $\Omega(m^4)$ choices. The two symbols $P_j x,P_j x_1$ are in $Z_3$, and their inverse rows at $o$ are in $X_5$ up to $o(m^4)$ choices. Indeed each failed two-coordinate implication concerns a real cell, hence fixes two of the coordinates in the successive injections, leaving $O_D(m^2)$ choices. For instance for a failed inverse one knows the symbol and $o$, then chooses $j$ and the other original row. Keep only the localized choices.

The lists of $o$ now used in the second doubling are indexed by $x,y,r$ in $X_1\times X_5^2$. There are $O_D(m^3)$ such indices, so the two choices $o,i$ give $\Omega(m^5)$ choices. The extra symbol $t=P_i r$ belongs to $Z_7$ up to $o(m^5)$ choices. Retaining $H(o,t)=1$ uses the $o(m^2)$ cut error summed over these lists. This proves positive relative density for the resulting single path. Use the same construction at $k,l$, and choose both branches over $x,o,t$ as in coloured paths §4. The number of these triples is $O_D(m^3)$, and each set of extensions uses at most $O_D(m)$ labels for each choice. Thus the threshold and tournament argument is unchanged with $m$ in place of $n$.

For clarity one can impose the following ranges on all decoded auxiliary names. The unsubscripted $Y,Z$ inside the table are the primed row and symbol of the second branch. A number is an upper bound on the ball index on the corresponding side.
$$
\begin{array}{c|l}
1 & x,\ j,k,o,i,l,d,e\\
3 & u,U,z,Z\\
5 & y,Y,r,R,c,\ b_1\\
7 & t,v,V,w,Q,\ P,D_1,L_1\\
9 & a,J,K,I,q,h_1,D,E_1\\
11& A,N_1
\end{array}
$$
Here $r,R$ are kept in $X_5$ by the construction. The radius checks for $z,Z$ use $x,d$ and $x,e$, not the larger row neighbourhoods. In bounding $b_1=T_d U$ use the radius three of $U$. The otherwise unused completions $P_o x$ and $T_o t$ of the tests $xo,ot$ have indices at most 3 and 9 respectively. The letter $m$ used for $T_e u$ in the sign chain denotes another row in $X_5$ and is unrelated to the local size parameter.

All later insertions of coloured paths and the last insertion of three-input paths are valid on these sets. Specifically the two ordinary cuts still have error $o(m^2)$ per choice of the other five coordinates. The moving tests in two and three inputs use §4 here, with every coordinate in a set of size $O_D(m)$. Restrictions to a range at a vertex already computed on a face are unary restrictions on that face. When an incidence first supplies a new vertex, a failure of the indicated bound costs $o(m^2)$ choices of the two arguments, times at most $O_D(m^5)$ completions. For the cells obtained by insertions this last bound follows from the separately injective position and the independent test. For cells on the original paths the two arguments are independent slots or one is an injective image of an independent slot with other labels fixed. For the extra flips use the same three-slot loads as coloured paths §7 and then free one of the slots. Thus one may first obtain each positive count and then discard these exceptional values. In particular $c=T_k u$ and $I=T_j Q$ are controlled by the occupied tests at $k,u$ and $j,Q$. Formula (6) of three-input paths after freezing $c,k,t$ still has all the required faces. We obtain $\Omega(m^7)$ paths.

For triangles whose variables and testing edge are all within the indicated ranges and whose labels belong to $S_1$, the number of unmasked disagreements is $o(m^4)$. Off $L$ this is the last diagonal condition of §3. On $L$ it follows by (5) and §3 since each tested pair $(p,s)$ has at most $O_D(m^2)$ choices of $a_0,b$, which determine the rest of the triangle. For the scalar swaps at the five meeting rows and symbols in the two paths use the derivation of three-input paths (2). The meeting rows are $x,y,r,a,R$ and the meeting symbols are $t,t,w,u,U$ respectively. All four incident real cells for each swap are present in the displayed paths and extra incidences, with all coordinates in range. If deriving a swap needs a third edge at an occupied cross, its row has index at most 9 and its label index 1. Its symbol is therefore in $Z_{11}$ off the bad two-coordinate incidences. At the swap scale a fixed bad row-label pair leaves at most $O_D(m^2)$ choices of the other label and meeting row, since the incident label at that row fixes the meeting symbol. The other angular exceptions have $o(m^3)$ choices times $O_D(m)$ lifts. The testing rows of the ten positive steps are $r,J,J,I,I,c,c,y,K,Y$. Thus the upper loads in the sign chain still give $o(m^7)$ errors. This contradicts the five negations on the positive count and proves (4), hence (2).

To see (3) directly, take a contrary sequence of rectangles with a fixed positive additive deficit, and retain the two membership bits in extracting limiting coordinate laws on a further subsequence. The same compact kernel evaluates their integrals against the product of the two conditional mark probabilities as in angular rectangles §2. Inequality (2) rules out that deficit. This uses the fixed lower bound for $k$ already proved, so the new marks do not affect its value.

## 6. Consequences and limitations

If the two invariant supports from [angular support §7](angular-support.md) are used and one corresponding compact factor has (1), the incident sign in that orientation satisfies
$$
          B_{1_P f1_B}(R^\xi)
                   \ge c\, |P||B|/n^2-o(1)\qquad(\xi>0)
$$
by the same restricted approximation as angular support (4). Here $K(S)=o(1)$ and $R=1+N/n^2$ are as in that application. If both kernels satisfy (2) with constants $c,c'$, then on actual edge and label axes, for all edge sets $D_0$ and label sets $B$,
$$
      \int_{D_0\times B} Q_{\sigma,\tau}
           \ \ge\ \frac{cc'}4\,\frac{|D_0|}{n^2}\frac{|B|}{n}-o(1) .
$$
Indeed first pass to $Q/4$ by angular support (8). Fix the symbol coordinate $z$ of an edge, applying (3) in $p,s$ to the rows of $D_0$ at $z$ and the label weights $1_B(s)L'(z,s)$. Then apply (3) for $L'$ with row weight equal to the normalized number of edges of $D_0$ at $z$. The errors are uniform in the restrictions and bounded weights by layer cake.

This is conditional on volume growth and controls the compact component of an invariant indicator. It implies neither $L=1+o_{L^1}(1)$ nor a bound for one specified shrinking rectangle relative to its own area. The metric in the countable product may fail (1). We have not shown that the actual factor always admits the required scales.

## 7. Finite checks

[DATA] [Local bookkeeping](check_relative_rectangles.py) verifies 66 two-slot projections before or at the joining of the paths. It also checks all 96 two-slot projections on the 32 real cells of the completed chain. In each case the two named values and at most five of the seven free slots recover all free values by Latin uniqueness. The calculation uses the two original paths, the cell under test and any of its prerequisite cells among $Yjw,cku,aiV,rlQ$. Thus removing a bad pair has the claimed cost without using a later insertion. The radius calculation includes the two unused completions of $xo,ot$. Both directions of each of the five swaps pass the cross-range and lift tests, with 40 angular projections. In cyclic models $O_t v=t-v$ with the circular metric, the script checks 360 ball sizes and 249,063 three-coordinate implications. These examples test the radius bookkeeping alone. The compactness, removal and diagonal arguments are hand proofs.
