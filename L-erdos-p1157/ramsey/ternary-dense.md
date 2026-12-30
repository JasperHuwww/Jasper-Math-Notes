# Ternary prediction on a positive fraction of the fibres

[Local proof modulo finite vector Ramsey and multidimensional density Hales–Jewett, provisional, priority independent review]

## 1. Statement

Consider any three-colouring of the blocks of the full binary projective Latin lift from [ternary states](ternary-states.md). Let $D$ be a set of at least $\delta M$ base points, for fixed $\delta>0$. Only above these points assume the following.

* Actual points are partitioned into states with uniformly tight lists, for instance at most $q$ states per fibre or uniformly bounded entropy. At each point there is a shared ternary reading for each incident line. Within each nonempty state the readings on any two distinct incident lines are jointly uniform.
* On an ordered pair with first base point in $D$, the predictor may see the first input's state and reading on the joining line and the **whole second input**. Measure its mean error $e$ on this restricted ordered pair law, with independent uniform actual inputs.

Let $s_D$ be the probability in the full sail sample that the configuration is monochromatic, its base centre belongs to $D$, and at least two of the three base hits belong to $D$. Then
$$
                          s_D+e\ge\eta>0,                               \tag{1}
$$
for sufficiently large base dimension. The constant depends only on $\delta$ and the common tail bound. There is no assumption on states, prediction or readings at points outside $D$. No lower bound on occurrences of any colour in a predictor is needed.

In particular a uniform bound on the **mean** state entropy over fibres suffices for the unrestricted sail count with the original error law. Restrict to at least half the fibres with at most twice the bound, increasing the error by at most two. This deduction uses the affine selection and the unstructured middle below. Selecting a linear space inside a dense set would be invalid.

## 2. Selecting the two lists

Suppose $s_D+e=o(1)$ along a sequence with growing base dimension. For pairs in $D$ use the two-orientation projection of [ternary states §7](ternary-states.md), giving common tables based only on the two states and readings, with vanishing error. Indeed conditioning on the second base point also being in $D$ has bounded cost. Use consistent transposes.

Use the affine selection of [masked transversals §§2,5](masked-transversals.md). For each fixed auxiliary dimension $r$ sample a uniform linearly independent list $a,v_1,\ldots,v_r$. With positive probability depending on $r,\delta$, $a+\langle v_1,\ldots,v_r\rangle\subseteq D$. This follows by the iterated Jensen cube count there. In the direction coordinates choose a growing homogeneous subspace by finite vector Ramsey with the distinguished $a$ kept fixed. In the final coordinates embed by $x\mapsto x+x_1a$ using the selected direction basis. Thus odd points (first bit 1) belong to $D$. On the span of any list containing odd points, oddness is exactly the first coefficient in its reduced basis.

Use these records, first with a fixed maximum dimension, state cutoff and rounding mesh, then taking the bounds to infinity and the mesh to zero sufficiently slowly.

1. State proportions at odd points and the projected table on the two odd points of every odd-even-odd line in reduced order. In the limit write $\pi$ for the common state masses and $T(u,z)$ for the table in outside state pair $u,z$, with the first outside reading on rows. The tail bound ensures $\sum_u\pi(u)=1$. Work only on positive limiting states.
2. At an even point, in its uniform unrestricted actual law, joint moments of the following degrees for the specified odd partners in each marked subspace. Given that actual point $y$, define $d_p(y)$ to be the probability that the block to a uniform point of prescribed state $w$ over odd partner $p$ has prescribed colour $c$. The numbers lie in $[0,1]$. Record joint products for every finite sublist within the prescribed dimension. States of zero size can be assigned zero degrees.

The required homogeneous records exist by the selection in masked transversals. One can record every choice of parity functional on each direction subspace before making the final embedding. In the comparisons below the induced functional is always the first coordinate in the reduced span.

Require negligible errors for each indicated prediction and projected pair, negligible sail success for each indicated test, and good centre laws as in [ternary changes (1)](ternary-changes.md) in all listed centre states. These conditions can first be imposed on every applicable incidence in the bounded ambient span. Indeed, before restricting the independent list, each fixed base pair or transversal and external centre is uniform by transitivity. For a centre in $D$ each of its quotient direction lines has four transversal lifts, so bad centre laws have vanishing total fraction per listed state. Only incidences with the needed points in $D$ are tested. The cost of the initial affine event and the number of tests are fixed at each stage. Taking a slow diagonal justifies all assertions also for tight lists. The subsequent Ramsey restrictions preserve the individual tests.

In dimension $2m$ write $T_j=e_1+\cdots+e_j$, $p_1=e_1,p_2=T_m+e_1,p_3=T_m$. Here $T_j$ with a single index denotes a vector. Take $B=(p_1,p_2,p_3)$ and the two lists of [grouped transversals (2)](grouped-transversals.md),
$$
\begin{array}{c|c|c|c}
        &h&\text{indices}&\text{hit-to-centre roles}\\\hline
 a & e_1+e_j &m<j\le2m &13,21,31\\
 b & T_j &2\le j<m &13,23,31 .
\end{array}                                                            \tag{2}
$$
Both outside hits and all these centres are odd. The middle point $p_2$ needs no usable state.

## 3. What transfers at the middle

On $B$ generate a uniform actual block with outside states $U,Z$, actual middle point $Y$ and colour $C$. Here $U,Z$ are independent with limiting law $\pi$. Conditional on $U=u,Z=z$ the limiting colour masses are the counts in $T(u,z)$ divided by nine.

Fix $w,c$ and one list. Write $d_0(Y)$ for the degree from §2 towards $p_1$ in list $a$, towards $p_3$ in list $b$, and let $A(Y)$ be the mean of $d_h(Y)$ over the external list. In a limiting law under the unrestricted middle input,
$$
                             \mathbb E[d_0\mid A]=A.                    \tag{3}
$$
Indeed the partner sublists at the middle, including the added partner, have identical reduced types at each fixed size as verified in [grouped transversals §2](grouped-transversals.md). For list $a$ the partners are $e_1+t$ for $t=0$ or distinct tail vectors. For list $b$ the partners are $T_j$ including $T_m$. For indices $j_1<\cdots<j_s$ put $R=T_m+T_{j_s}$. The reduced rows are $e_1+R,T_{j_1}+e_1+R$ and $T_{j_i}+T_{j_{i-1}}$ for $i\ge2$. The middle is the sum of all but the first row and partners are successive prefix sums starting with two rows. In either list the mark of the partner itself and its role are preserved. Thus $\mathbb E[d_0 A^l]=\mathbb E[A^{l+1}]$ in the limit for every fixed $l$ by discarding repeated indices. Polynomial approximation proves (3).

For list $a$ take $w=u$. Conditional on $U=u$, $Y$ is uniform by the Latin property and $d_0(Y)$ is the conditional probability of colour $c$. Hence for any fixed positive event
$$
                          E=\{U=u,Z=z,C=c\}
$$
in the limit we have $A>0$ almost surely on $E$. In fact the mass of $\{U=u,C=c,A=0\}$ is $\pi(u)\mathbb E[d_0 1_{\{A=0\}}]=0$. Also, when $\Pr(C=c\mid U=u)>0$,
$$
          \mathbb E[A\mid U=u,C=c]
             =\frac{\mathbb E A^2}{\mathbb E A}
             \ge \mathbb E A=\Pr(C=c\mid U=u).                         \tag{4}
$$
The identities with $d_0$ pass to limits first against continuous functions of $A$ and then as identities of measures. List $b$ has the corresponding properties with $w=z$ and $Z=z$. Joint limits needed here and below can be taken for the finite lists of variables at each fixed state and then diagonally.

For centre $h$ in its designated state $w$, let $S_h(Y)$ be the set of allowable centre readings according to its original predictor on the whole opposite input $Y$ for colour $c$. Then $|S_h(Y)|/3$ differs from $d_h(Y)$ by vanishing mean absolute error, uniformly on the list. This follows by the state-restricted ordered pair error and the uniform centre reading. This replacement in the average remains valid on any positive limiting event $E$ by bounded domination. Thus in either list
$$
             \lim \mathbb E_{h}\mathbb E[|S_h|/3\mid E]
                     =\mathbb E[A\mid E]>0                             \tag{5}
$$
for uniform $h$ on that list.

## 4. Conditional pair tests with arbitrary middle sets

Fix one positive event $E$ and one list. Write $X_1(h),X_3(h)$ for the respective outside spoke readings. Under $E$, for all but a vanishing fraction of $h$, the joint law of these two readings tends to independent uniform letters. Each is also asymptotically uniform independently of the random set $S_h(Y)$, with the same exception convention.

For the first assertion use the two outside inputs conditional only on $u,z$ as reference. Across distinct $h$ on a list the spoke lines at either fixed hit are distinct, since the partners are odd and their difference is even. Centred indicators of any pair of prescribed letters are orthogonal by independence of the two inputs and pairwise uniformity within each state. Bessel against the actual event of colour $c$ gives the assertion as in [ternary states (2)](ternary-states.md). For the second assertion use as reference one outside input in its given state and the unrestricted middle $Y$, which are independent. For any one of the eight sets $S$ test the functions
$$
             (1_{\{X_i(h)=x\}}-1/3)\,1_{\{S_h(Y)=S\}} .
$$
They are bounded and orthogonal for distinct $h$ by their outside factors, regardless of the middle factors. Test against the common event of the other outside state and the true colour. Cauchy applied to a signed sum bounds the mean absolute deviation by $O_E(1/\sqrt m)$. This argument imposes no independence after conditioning on $Y$.

In the following deductions take any convergent selection of typical $h$ in a list and work in its limiting conditional law on $E$. Thus $X_1,X_3$ are pairwise independent uniform and each is independent of $S$. The centre reading law $P$ is independent of all three data, satisfies both estimates of ternary changes, and has zero probability of simultaneous predicted success averaged over these data. Indeed the three original or projected predictions have vanishing errors even restricted to $E$ and the designated centre state, and the actual success probability vanishes there. Any bound proved for every such limiting selection also holds for the list average up to vanishing error by compactness. In particular (5) permits a selection with $\Pr(S\ne\varnothing)>0$.

## 5. The outside tables are balanced

For $E$ as above use $X_1,X_3$ as the row inputs in the two masks of colour $c$. In list $a$ the masks are $T(u,u)$ and $T(u,z)^\top$. In list $b$ they are $T(u,z)$ and $T(z,z)^\top$. In either case use $S$ for the middle requirement. Write $n_1,n_3$ for the numbers of occupied rows of the two outside masks.

With $\Pr(S\ne\varnothing)>0$ the two counting tests of [ternary states §5](ternary-states.md) remain valid. If one outside mask has a repeated row and the other has all rows occupied, condition on $S\ne\varnothing$. The repeated row has conditional probability $1/3$ and gives positive centre probability by the atom estimate. Also, if both outside masks have at least two occupied rows and one gives two or more choices at every occupied row, conditioning on $S\ne\varnothing$ gives simultaneous hits with probability at least $1/3$, again impossible.

Consequently every diagonal $T(u,u)$ has three entries of each colour, each either a permutation or three corners of a two-by-two rectangle. Indeed choose a positive tuple with $z=u$ for any colour of count at least four. A full axis or a filled two-by-two rectangle is ruled out by the two tests. With three entries the first test excludes a full axis unless both axes are full. For any $T(u,z)$ a colour of count at least four would have at most two occupied columns by list $a$, since the diagonal is either a permutation or has a repeated row. It would have at most two occupied rows by list $b$ for the same reason. The resulting filled rectangle contradicts the second test in list $a$. Therefore **all** $T(u,z)$ are balanced. In particular $\Pr(C=c\mid U=u)=1/3$ for every $c,u$, and
$$
                     \Pr(Z=z\mid U=u,C=c)=\pi(z).                     \tag{6}
$$


## 6. Excluding a diagonal with three corners

Suppose a diagonal colour at $u$ consists of three corners. Use list $a$. The first mask has two occupied rows and one repeated row. For each fixed $z$ with $\pi(z)>0$, take the limiting conditional test of §4 under $E$. Write $D=\{S\ne\varnothing\}$ and $p=\Pr(D)$ in this paragraph only. A nonempty triple of requirements, one with at least two choices, is forbidden by the good centre atom bound.

* If $n_3=3$, then $p=0$ by the repeated row of the first mask.
* If $n_3=2$, on $D$ a repeated first row forces an empty third row. The former event together with $D$ has probability $p/3$ by independence from $S$. But the repeated first row and empty third row occur together with probability $1/9$ by independence of the outside readings. Thus $p\le1/3$. Further $|S|\ge2$ has probability zero, since conditional on that event both outside masks are hit with probability at least $1/3$. Therefore $\mathbb E |S|/3\le1/9$.
* If $n_3=1$, its unique occupied row has all three entries. On $D$ this row forces the empty first row. The same calculation gives $p\le1/3$ and hence $\mathbb E|S|/3\le1/3$.

All these upper bounds pass to (5). In particular $z=u$ has $n_3=2$. Averaging by (6) gives
$$
          \mathbb E[A\mid U=u,C=c]\le 1/3-2\pi(u)/9,
$$
contrary to (4). This proves that each diagonal colour is a permutation.

## 7. The actual centre

Still use list $a$. For each $u,z,c$, the first mask is a permutation and the third mask has three entries. By (5) there are typical selections with $p>0$, so no row of the third mask can repeat by the first test of §5. Both outside masks now have one entry per row. In every typical selection $|S|\le1$ almost surely by the atom estimate since both outside hits always succeed individually. Thus $\mathbb E[A\mid E]\le1/3$ by (5). Equations (4) and (6) force equality for every $z$ of positive weight. In particular take $z=u$ and choose a typical convergent selection with $\mathbb E|S|/3=1/3$, by the average in (5).

Now $S$ is a singleton almost surely. The three required centre readings are a function of $X_1$, the singleton in $S$, and a function of $X_3$, respectively. They are pairwise independent, the first with full support. Their law has to be disjoint from $P$. The axis-line and Latin support argument of [ternary repetitions §4](ternary-repetitions.md) excludes this: every axis line has at most one zero, forcing the entire support to be an order-three Latin square, and that signed plane has positive mass. This proves (1).

## 8. Scope and checks

The proof uses the real outside states and the full middle input. It never projects a predictor to a ternary table at a middle point. Neither an unbounded diffuse state law at every fibre nor arbitrary three-colour sails are settled. The original state-table proof of [ternary states](ternary-states.md) is shorter when all state lists are uniformly tight.

The marked middle comparisons are included in [the grouped checker](check_grouped_transversals.py). The [dense checker](check_ternary_dense.py) tests the two list orientations, the two outside tests without a middle reading, and the conditional mass inequalities. The limiting argument is by hand.

