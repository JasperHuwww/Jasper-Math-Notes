# Repeated colours in ternary predictors

[Local proof modulo the binary-line estimate, provisional, priority independent review]

## 1. Statement

Take the full binary projective Latin lift of [Round 6, track 4 §2](../literature/round6/04-private.md). The base consists of the $M=2^k-1$ nonzero binary vectors. Every base line carries a full Latin table on its three fibres of size $b$. We use only blocks above base lines. Fix **one** colour $c$ and predict membership in this colour. The other colours need no hypotheses.

Partition each fibre into states, with no bound on their number. At an actual point there is one ternary reading for each incident line, and within each nonempty state readings on any two distinct incident lines are jointly uniform. For each pair of distinct fibres and each pair of states, predict membership in $c$ from the two readings for the joining line, by a binary $3\times3$ matrix. Suppose
$$
          \text{every such matrix has at least three ones}.             \tag{1}
$$
In particular all balanced ternary colour tables qualify, even if they have constant rows or columns, and **each** of the three colours then qualifies separately. The one-colour hypothesis allows varying counts from three to nine. The readings are shared across the tests. The state of the third point need not be predictable.

Let $e$ be the mean binary prediction error on a uniform ordered pair of distinct base points and independent actual points above them. Given both orientations, use the lower-error one for each pair of states and its transpose for the reverse. This can only decrease $e$. Let $s_c$ be the number of monochromatic sails of colour $c$ with external base centre divided by $M(M-1)(M-3)b^3/6$. For all sufficiently large $k$,
$$
                            s_c+3e\ge c_*>0                             \tag{2}
$$
for an absolute constant. The conclusion is qualitative. The coefficient on the error in (2) is not optimized against the constant.

A sail here uses a transversal and one actual centre whose base point is outside its base line, with the three spokes from the centre to the hits. The other three base endpoints are different from one another and from the four chosen base points by binary addition. Each resulting four-set has a unique degree-three point and opposite block. Thus the normalization gives exactly the probability under a uniform base line $B$, a uniform actual block above it and a uniform external base point with an independent uniform actual centre there.

## 2. Two pair tests in the original law

Suppose along a sequence $k\to\infty$ we have $s_c+3e\to0$. Use vertices $h,i,j$ consisting of a base point and a state, sampled under the law $\mu$ of a uniform base point and a uniform actual point there, keeping just its state. Write $T_{hi}$ for the prediction matrix, with centre $h$ indexing rows. Put
$$
 m_{hi}=\#\text{ones},\qquad d_{hi}=\#\text{empty columns},\qquad
 r_{hi}=\#\text{columns with at least two ones}.
$$
For pairs on the same base point fill in identity matrices for convenience. Write $D_h=\mathbb E_i d_{hi}$ and $R_h=\mathbb E_i r_{hi}$ with $i$ independent. Thus $m_{hi}=m_{ih}$ and
$$
 d_{hi}+d_{ih}\le2,\qquad
 m_{hi}\ge5\ \Longrightarrow\ d_{hi}+d_{ih}\le1.                     \tag{3}
$$
Indeed the product of the numbers of occupied rows and columns is at least $m_{hi}\ge3$. Also $r_{hi}=0$ forces $m_{hi}=3$ with one entry per column.

In the sail sample take the external base point and its state $h$ first. Order the hits of $B$ uniformly. For the actual hit at position $a$ with vertex $i$, let $S_a$ be the set of allowable centre readings according to $T_{hi}$ and the hit's reading on the spoke. Let $U_a$ indicate $|S_a|\ge2$ and $V_a$ indicate $S_a=\varnothing$. Write $F$ for the event that the actual transversal has colour $c$.

Conditional on $h,B$, the law $P$ of the three centre readings is independent of the actual transversal. The directions at the centre are the nonzero elements of the quotient by its binary span. Each line in this quotient has four lifts avoiding the centre, by choosing representatives of two different directions freely. Thus by [ternary changes (1)](ternary-changes.md), except with probability $o(1)$ both estimates there hold for $P$, uniformly over the centre states. On a good line any box of three nonempty sets, one of size at least two, has $P$-mass at least $\kappa$. Indeed after fixing one value on each of the other axes, at most one entry of total mass at most $1/9-\kappa$ is lost from a line of mass $1/9$.

Replacing the three true spokes by predictions costs at most $3e$ on average, by the uniform law of each pair. Consequently
$$
             \Pr(F,U_1=1,V_2=V_3=0)=o(1).                            \tag{4}
$$
For **any** sequence of sets $J$ of centre vertices, the left side dominates the expectation of
$1_{\{h\in J\}}1_F U_1(1-V_2-V_3)$. This latter expectation equals
$$
 \frac1{81}\mathbb E_{h,i,j}1_{\{h\in J\}} r_{hi} m_{ij}(3-2d_{hj})
                   +o(1),                                             \tag{5}
$$
with three independent vertices. To see it, average the two expressions $1_F U_1(1-2V_a)$ for $a=2,3$ and replace $F$ in each by the prediction from just those two hits. The error is at most $e$ in the full denominator. Those hits are independent uniform actual inputs given their base pair, since their transversal table is Latin. Given their states, their two transversal readings are independent uniform and are jointly independent of their two spoke readings, also independent uniform. Thus the three factors give $r_{hi}/3,m_{ij}/9,1-2d_{hj}/3$ respectively. The ordered base triple differs from independent sampling only by excluding collisions and one binary dependence, at total variation cost $O(1/M)$. We never condition on the third state in this computation.

## 3. Finding a positive set of centres with negligible repetition

For fixed $h,i$,
$$
 \mathbb E_j m_{ij}(3-2d_{hj})
 \ \ge\ 9-6D_h-6\Pr_j(d_{hj}=2)
 \ \ge\ 9-9D_h .                                                       \tag{6}
$$
Only $d_{hj}=2$ has a negative multiplier, where the maximum entry count nine is used instead of the minimum three. If for some $\epsilon>0$ the set $J=\{D_h\le1-\epsilon\}$ has mass bounded below on a subsequence, (4)–(6) give $\mathbb E 1_J R_h=o(1)$ there.

Otherwise $(1-D_h)_+\to0$ in mean. Since $\mathbb E D_h\le1$ by (3), we have $D_h\to1$ in mean absolute deviation. Also (3) gives $\Pr(m_{ij}\ge5)=o(1)$. Now the first estimate in (6) improves to $9-6D_h-\Pr_j(d_{hj}=2)-5\Pr_j(m_{ij}\ge5)$. In (5) with $J$ the entire space, the last penalty costs $o(1)$ because $r_{hi}\le3$, and the first three terms are at least $9-(13/2)D_h$. Thus $\mathbb E R_h=o(1)$.

In both cases, on a subsequence there is $J$ of mass bounded below with
$$
                        \mathbb E 1_J R_h=o(1).                        \tag{7}
$$

## 4. A single marginal forces a whole Latin plane

Take the original sail sample with $h\in J$, retaining $h,B$ and the ordering but averaging over the actual hits. For each position $a$ let $w_a$ be the probability over the state of that hit that its matrix from $h$ has exactly one entry per column. On average over the indicated samples all $1-w_a=o(1)$ by (7). Moreover for a positive fraction of samples a fixed positive mass of states at position 1 give **permutation** matrices. Indeed in the independent pair law $h,i\in J$ has mass bounded below and both $r_{hi},r_{ih}$ vanish there off mass $o(1)$ by (7). This statement transfers to the marginal of the centre and the first base hit, with its independent state, then to the conditional fraction of states by boundedness.

Choose a sequence of such samples with this permutation fraction bounded below, $w_a\to1$ for every $a$, both line estimates for $P$, conditional errors of all three transversal pair predictions tending to zero, and conditional probability of $F$ and simultaneous predicted spoke success tending to zero. This is possible by the preceding positive fraction, Markov and the unconditional bounds in §§1–2.

At a hit let $X_a$ be the unique required centre reading when its table has one entry per column. Assign an arbitrary letter otherwise. Write $p_a$ for its marginal law under the unconditional hit draw in this fixed sample, before testing $F$. All three entries of $p_1$ are bounded below since a permutation table sends a uniform reading to a uniform reading. Let
$$
                W(z)=\Pr(F,\ (X_1,X_2,X_3)=z\mid h,B)
$$
with the chosen order understood. Pass to limits for these finitely many arrays, keeping the same names. We obtain
$$
       \langle P,W\rangle=0,\qquad
       \tfrac13 p_a(u)p_b(v)\ \le\ W_{ab}(u,v)\ \le\ p_a(u)p_b(v)
                                      \quad(a\ne b).                   \tag{8}
$$
The first follows since the exceptional assignments cost at most $\sum(1-w_a)$. For the second, replace $F$ by its prediction using $a,b$ only. As in (5), conditional on their states and spoke readings the prediction probability is $m_{ij}/9\in[1/3,1]$. The two hit records are independent in this pair law. A dummy assignment on the exceptional states may be taken constant.

Every axis line of $P$ has at most one zero by the second estimate of ternary changes (1). Thus no two supported cells of $W$ agree on two coordinates. By (8) every pair from the respective supports of $p_a,p_b$ occurs. Fixing a supported second letter and varying the first over all three letters forces three different third letters. Then fixing a third and varying the first forces all three second letters. Hence $W$ supports an entire Latin square. Every order-three Latin square is a signed plane, since normalizing the first row and column forces the cyclic table and all ternary permutations are affine. This contradicts the first estimate of ternary changes (1). This proves (2).

The proof uses no uniformity of the **required** triple's pair laws. A common colour with the lower count in (1) is essential to these estimates. They do not prove the assertion for arbitrary three-colour predictors.


## 5. An explicit alternative when the colours vary

Here $s$ counts all monochromatic sails, and $e$ measures errors of the three-colour prediction, with the same denominators. We allow a different frequent colour on every pair and in every pair of states. Assume **each colour meets at least two rows and at least two columns** in every matrix of three-colour predictions. This assumption and (1) are incomparable. Then
$$
          s+(3+2\kappa)e\ \ge\ \frac{\kappa}{2196}-o(1).               \tag{9}
$$
Under the Latin hypothesis of track 4 the stronger bound is
$$
          s+(3+\kappa)e\ \ge\ \kappa/9-o(1).                           \tag{10}
$$

To see this take a good $P$ and fix **just one** pair of coordinates, say the first two. Define $q(u,v)=\min(\kappa,\min_z P(u,v,z))$. Then
$$
                         \sum_{u,v}q(u,v)\ge\kappa .                   \tag{11}
$$
Indeed select a minimizing third coordinate in each cell. If two selected entries agree on two coordinates, their masses sum to at least $\kappa$ by the atom bound on the remaining entry of that axis line, and clipping preserves this lower bound. Otherwise the choices form a Latin square, and the plane bound proves (11).

Assume all spoke predictors are Latin for the moment. For the actual transversal colour, every hit gives a unique required centre reading. Just for hits 1 and 2 replace the actual colour by its prediction on their transversal pair. The two resulting requirements are independent uniform given their states and transversal readings, by Latin inversion of their independent uniform spoke readings. Thus $q$ of these requirements has mean at least $\kappa/9$ conditional on $h,B$ on every good line. Restoring the actual colour costs at most $\kappa e$ on average, since $q\in[0,\kappa]$. The simultaneous predicted success probability given all three hits is at least this restored $q$, regardless of the third requirement. Restoring true spokes costs at most $3e$, proving (10).

For (9), after choosing consistent orientations let $\lambda$ be the mass of non-Latin tables on a random ordered pair of vertices from distinct base points. Temporarily replace just the non-Latin **spoke** tables by Latin ones. Keep the original transversal prediction. On a sample with any changed spoke table discard the lower bound $q$, at cost at most $3\kappa\lambda$. We get
$$
                     s+(3+\kappa)e\ge\kappa(1/9-3\lambda)-o(1).
$$
For the other bound sum the calculation of (5) over colours under the original tables, taking all centres. The replacement on each transversal pair costs at most $2e$ since the signed score of the true colour lies in $[-1,1]$. Each summand in the numerator of (5) is at least $2r_{hi}$ for that colour, since $m_{ij}\ge2$ and $d_{hj}\le1$. In at least one of the two orientations of a non-Latin table a column repeats a colour. Thus $\mathbb E\sum_c r_{hi}^c\ge\lambda/2-O(1/M)$. On good lines a success with a repeated column and both other sets nonempty gives simultaneous predicted probability at least $\kappa$. This proves
$$
                     s+(3+2\kappa)e\ge\kappa\lambda/81-o(1).
$$
The larger lower bound is at least $\kappa/(9\cdot244)-o(1)$ as claimed.

## 6. Audit of the Round 6 error bound

Under the original plane estimate alone, the proposed $23/6$ in place of $7$ checks out assuming the exact uniform-pair bound of [track 5 §3](../literature/round6/05-tools.md). In their notation put $\gamma=\min(\delta/9,1/54)$, and let $\tau_{ij}$ be the individual pair total variations. In
$$
          V=W-\sum_{i<j}\left(
             \Delta_{ij}/3-(\Delta_i+\Delta_j)/18\right)
$$
each bracket tests the pair deviation with values $0,-1/18,2/9$ according to the number of matches. Its absolute value is at most $5\tau_{ij}/18$ by the oscillation bound. Put $m=(5/18)\sum\tau_{ij}$. Summing out any coordinate verifies uniform pairs of $V$. Pairwise uniformity of $P$ preserves the scalar product. Apply the exact estimate to $(V+m)/(1+27m)$ to get
$\langle P,W\rangle\ge\gamma-(1-27\gamma)m$. Thus even $3+(5/6)(1-27\gamma)$ suffices for the error coefficient against the right side $\rho\gamma$, since $\mathbb E\sum\tau_{ij}\le3e$. This verifies the correction at the level of its algebra and sampling. The proof of (10) above uses the additional atom estimate and avoids the vertex classification entirely.


## 7. Checks and a failed shortcut

[Finite checker](check_ternary_changes.py) covers the square identities, the no-two classification at order eight, 1,548 avoiding function triples at order four, all 466 binary matrices in (1), the twelve possible Latin supports in §4 and 263,088 ordered base samples. This does not certify the high-dimensional or limiting proof.

[Triangle search](ternary_triangle.cpp) groups surjective three-colour tables into 555 records by counts, occupied lines and repetitions on both axes. It tests the sum of the signed numerators in (5) over all six orders of **one** triangle of vertices and all colours. Even under balanced counts this sum may be negative. Take cyclically oriented edges with row-major strings 012012012, 120201012 and 000111222. Reverse by transposition. The sum is $-18$. This rules out a pointwise nonnegativity shortcut on arbitrary triples of tables. It does not impose global compatibility on a Latin lift, nor does it contradict (2), where one can select the set $J$ in the actual sampling law.

