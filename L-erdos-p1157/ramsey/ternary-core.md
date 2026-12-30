# One marked class above one third of each selected fibre

[Local proof modulo the selection and binary-line estimates, provisional]

## 1. Statement

In the three-colour setting of [ternary dense](ternary-dense.md), let $D$ have density at least $\delta>0$ among the base points. For each $p\in D$ mark an arbitrary set $A_p$ of at least $\alpha_0 b$ actual points with $\alpha_0>1/3$ fixed. Require shared ternary readings with uniform pair marginals within this **single marked class** at each selected fibre. Predict a block colour from the first point's reading on the joining line and the entire second point, using a rule for each ordered pair. Test $e$ with a uniform first base point in $D$, uniform first input from its marked class, a uniform other base point and a uniform unrestricted second input. No structure at unmarked points is required.

Let $s_A$ count successes in the full sail probability law with the centre and at least two of the three hits in the marked sets. Then
$$
                          s_A+e\ge\eta(\delta,\alpha_0)>0                 \tag{1}
$$
for sufficiently large base dimension. The one-third constant comes from an upper estimate for one shape of prediction table. [Ternary cells](ternary-cells.md) removes this restriction by retaining the individual table cells. This is a threshold on the availability of one state in the **three-colour** prediction problem. The [four-colour one-third obstruction](third-mask.md) concerns a different question.

## 2. Middle degree with a second restriction

Use a putative countersequence and the affine selection of [ternary dense §2](ternary-dense.md), with just the one state at odd points, limiting common proportion $\alpha\ge\alpha_0$. On odd-odd pairs project the two orientation guesses to a table on the two readings, conditioning both inputs to be marked. The additional conditioning has bounded cost. Include [ternary slices (1)](ternary-slices.md) in the good centre conditions. As in that selection, every prescribed test at the chosen incidences in which the centre and both outside hits are marked has vanishing true success, with bounded cost for conditioning. There is one common three-colour table $T$ on roles 1,3. We use only list $a$ of (2) there.

For the unrestricted middle input $y$ and a designated odd partner $p$ on its line, put
$$
 d_p(y)=\Pr\{\text{colour }c,\ \text{opposite odd hit is marked}
                  \mid y,\ \text{uniform marked input at }p\}.
$$
Use this degree **including** the mark at the other end in the moment records. It depends only on the indicated line, partner and actual middle point. Write $d_0$ for the added partner in role 1 of the transversal and $A$ for the mean over the external list. The marked comparisons are unchanged since the other odd point is determined by the two marked roles. In limiting unrestricted middle law, $\mathbb E[d_0\mid A]=A$ as in ternary dense (3).

Let $m_c$ count the cells of colour $c$ in $T$, and $E_c$ denote the event that both outside hits are marked and the actual colour is $c$. Conditional on just the first hit being marked the middle is still uniform, so
$$
        \mathbb E A=\mathbb E d_0=\alpha m_c/9,\qquad
        \mathbb E[A\mid E_c]=\frac{\mathbb E A^2}{\mathbb E A}
                             \ge \alpha m_c/9                          \tag{2}
$$
for every $m_c>0$. The first equality for the mean uses that the two outside inputs are independent before testing colour. For the second, the conditional probability of the event given $y$ and first retention is precisely $d_0(y)$.

The predictor at an odd centre with actual middle input $y$ gives a set $S_h(y)$ of centre readings for $c$. It bounds $d_h(y)$ **above** by $|S_h(y)|/3$ up to vanishing mean positive excess. It need not predict that the opposite endpoint is marked. Restricting to $E_c$ costs only a bounded factor. Thus (2) yields
$$
          \liminf\mathbb E_h\mathbb E[|S_h|/3\mid E_c]\ge\alpha m_c/9.   \tag{3}
$$

## 3. Contradictions for each possible shape

The conditional tests of [ternary dense §4](ternary-dense.md) hold on $E_c$. For the two outside readings use the independent restricted outside inputs before colour conditioning. For either outside reading and a middle test use just that input restricted and the middle unrestricted. Test against the common event of opposite retention and colour. Thus on typical list entries in the limit the two outside letters are independent uniform, and each separately is independent of the middle set. Simultaneous predicted success has probability zero. The two outside masks are now always the colour mask of $T$ and its transpose.

Any $m_c\ge4$ is impossible by (3) and the two outside tests of ternary dense §5. Therefore all three colours have count three and each mask is a permutation or three corners. For a three-corner mask, both outside supports have size two. In every typical limit we have $|S|\le1$ and $\Pr(S\ne\varnothing)\le1/3$ by the second case of ternary dense §6. Indeed a repeated first row on $\{S\ne\varnothing\}$ forces the empty third row, costing at most $1/9$ under the independent outside law. This bounds the left side of (3) above by $1/9$, contradicting $\alpha/3>1/9$.

Finally for a permutation mask, condition on any fixed nonempty $S$ of positive probability in a typical limit, available by (3). The two outside requirements are uniform individually under this conditioning because their masks are permutations. By [ternary slices §5](ternary-slices.md) the predicted success has positive probability, again impossible. This proves (1).

In fact the permutation case uses only $\alpha_0>0$. Thus for any fixed positive lower bound on the marked fractions, vanishing sail count and vanishing error would force each homogeneous limiting table to partition into three masks of three corners each. This statement concerns the tables selected by the proof.
