# How often can two wedges agree on the fourth bit?

[PROOF, provisional hand proof] The argument compares common **outputs** in two column matchings. It works for a selected list of pairs of wedges, including dependent choices of the two wedges. The basic comparison uses no inverse theorem. One corollary invokes ordinary scarcity. The result on an individual wedge with a uniform list of possible strings is in §4.

## 1. Statement

Use the half setting of [half cap §7](half-cap.md), with $N=o(n^3)$ four-sets spanning at most seven vertices. The argument uses the three shadow cuts at density $1/2$ and the quantitative bound on one count of both-positive angles. Write $L(x,y)$ for the entry at an occupied position, $F,G,H$ for the three shadows on $XY,XZ,YZ$, and $T_b y$ for the row of letter $b$ at column $y$. Include all repetitions.

A wedge $(x,y,j)$ has entries $a=L(x,y),u=L(x,j)$ and the binary response
$$
                  c_{yj}(b)=F(T_b y,j),\qquad H(y,b)=1 .
$$
A path is a pair of wedges $(x,y,j),(x',y',k)$ with the same ordered letters $a,u$. Write $m(y,y',j,k)$ for the number of paths at those four columns. Each $a$ determines the rest at fixed columns. The path count is $(1/16+o(1))n^4$ by the codegrees in $G$. Its squared load is
$$
                  \sum_{y,y',j,k}m^2=\nu n^5,                    \tag{1}
$$
where $\nu$ counts ordinary ordered octahedra. Indeed a second path at the same four columns gives exactly a rectangle on $y,j$ and one on $y',k$ with equal ordered arrays. Also put
$$
\begin{split}
 B(k,l)&=\frac1n\sum_{s:H(k,s)H(l,s)=1}
             F(T_s k,l)F(T_s l,k),\\
 R&=\frac1n\sum_{k,l} B(k,l)\le 1+4N/n^2.
\end{split}
$$
A four-set contributing off the diagonal has at most two equal diagonals and two orders per diagonal. In particular $R\ge1/2-o(1)$.

For an individual path define
$$
 d=\frac1n\sum_{b:H(y,b)H(y',b)=1}
                          |c_{yj}(b)-c_{y'k}(b)|,\qquad
 d_0=\frac{1-\sqrt{7/8}}8 .                                    \tag{2}
$$
We will prove, for every fixed $\epsilon>0$,
$$
 \lim_{\eta\downarrow0}\limsup_n n^{-4}
       \#\{\text{paths}: d<d_0-\epsilon,\ m\le\eta n/R\}=0 .      \tag{3}
$$
The same conclusion holds on all paths if $R\nu=o(1)$. The mismatch fraction **within the common domain** is $4d+o(1)$ in path probability. At $N=O(n^2)$ we can use [ordinary scarcity §1](ordinary-scarcity.md) to conclude $\nu=o(1)$. Alternatively, for perfect prediction the vanishing argument in [corner swaps](corner-swaps.md) avoids this inverse theorem.

## 2. A finite comparison

Let a selection of paths have weights in $[0,1]$. At a fixed $p=(y,y',j)$ put $w_k$ equal to the selected multiplicity at $p,k$ divided by $n$, $\rho=\sum_k w_k$, and $\pi_k=w_k/\rho$ when $\rho>0$. At fixed $y,y'$ the matrix $W=(w_{jk})$ has row and column sums at most one. For each fixed $a$, the rule $j\mapsto k$ is a partial injection, using the two rows $T_a y,T_a y'$ and their common letters.

Let $I=\{T_b y':H(y,b)H(y',b)=1\}$. Transfer $c_{yj}(b)$ to a binary function $C(r)$ on $I$ via $r=T_b y'$. With full row denominator $n$ use the notation
$$
 u(r)=\sum_k\pi_k F(r,k),\quad
 t=|I|/n,\quad v=\int_I u,\quad e=\int_I |C-u|=\sum_k\pi_k d(p,k).
$$
Draw $k,l$ independently from $\pi$. Each column $k$ uses a set of symbols on $I$. If its normalized expected size is $v$, the normalized expected intersection is at least $v^2$, by Cauchy on the symbol frequencies. For a common symbol $s$ at rows $r,r'$ either both crosses occur or $F(r,l)=0$ or $F(r',k)=0$. Each row in a column supplies only one symbol. Hence
$$
 v^2\le \pi^\top B\pi+2\int_I u(1-u)
     \le \pi^\top B\pi+2(e-e^2/t).                               \tag{4}
$$
Use $0/0=0$ in this display. The second inequality holds because $u(1-u)=|C-u|(1-|C-u|)$. In particular no independence of either symbol list from the row selection was assumed.

## 3. Averaging at the original multiplicities

Write $P=\mathbb E_p\rho$ for selected mass in $n^4$ units. Use $\mathbb E_*$ for probabilities on $p$ proportional to $\rho$, with zero-weight fibres always ignored. If $P$ stays bounded below then
$$
                \mathbb E_* t=1/4+o(1),\qquad
                \mathbb E_* v=1/8+o(1).                         \tag{5}
$$
The first follows by codegrees in $H$. For the second, at fixed $y,y'$ test the cut of $F-1/2$ on the row set $I$ against the **column sums** of $W$. Their supremum is at most one, even under arbitrary selection, so this gives $\mathbb E_p\rho(v-t/2)=o(1)$.

At any threshold $\tau>0$, fibres of $\rho<\tau$ cost at most $\tau$ in original units. On the others drop one factor $1/\rho$ at cost $1/\tau$. The result is
$$
\begin{split}
 P\,\mathbb E_* \pi^\top B\pi
 &\le \tau+\tau^{-1}\mathbb E_{y,y'} n^{-1}\langle W^\top W,B\rangle_F\\
 &\le \tau+\tau^{-1}\sqrt{R\nu_{\rm sel}},\qquad
     \nu_{\rm sel}=n^{-5}\sum m_{\rm sel}^2\le\nu .              \tag{6}
\end{split}
$$
Here the pairing and matrix norms are ordinary unnormalized Frobenius ones. The operator norm of $W$ is at most one by both sum bounds. Use $\|W^\top W\|_F\le\|W\|_F$, $\mathbb E\|W\|_F^2=n\nu_{\rm sel}$ and $\|B\|_F^2\le nR$.

Averaging (4), with Jensen on $v$ and Cauchy on $e^2/t$, gives for $\bar d=\mathbb E_*e$
$$
    \frac1{64}\le 2\bar d-8\bar d^2+
                       \frac{2(R\nu_{\rm sel})^{1/4}}{P}+o(1).   \tag{7}
$$
On any positive-mass selection with $R\nu_{\rm sel}=o(1)$, the mean lies in $[d_0,1/4-d_0]$ up to vanishing errors. This statement may be applied **after** a selection by the discrepancy itself. On the low multiplicities of (3) one has $R\nu_{\rm sel}\le\eta P$. This proves (3) and its upper-tail analogue with $d>1/4-d_0+\epsilon$.

## 4. Lists of response strings

Suppose first $R\nu=o(1)$. For every ordered key $(a,u)$ give a list of at most $q$ binary strings on the alphabet $Z$, with $q$ an arbitrary fixed integer. On any wedge with that key allow choosing any one of these strings, even with access to the entire wedge. Then except on $o(n^3)$ wedges the absolute error divided by $n$ is at least
$$
              z_0-\epsilon,\qquad z_0=\frac{1-(7/8)^{1/4}}4 .   \tag{8}
$$
Here $\epsilon>0$ is any fixed constant.

To check the precise radius let $z$ denote a proposed bound on the number of incorrect defined positions divided by $n$. Select all successful wedges, assigning a single successful index. If the selected mass is $\delta n^3$ then pairing within the same key and index gives at least $\delta^2 n^4/q$ paths. For each fixed first wedge and its error set of size at most $zn$, the allowed second wedges form a subset with distinct $y'$ by the fixed key. The $H$ cut against this subset and the first error set shows that the contribution of the first errors on the common domain is at most $z/2+o(1)$ in selected path mean. Indeed the unnormalized error in this cut bound is $o(n^2)$ per first wedge and the path/test denominator is at least $\delta^2 n^5/q$. The other side costs the same. Use the actual weighted mean $z'$ in place of $z$, weighting each selected wedge by the size of its group. Subtract twice the common errors. For a group of size $m_0$, the number of ordered pairs in error at the same letter, summed over letters, is at least $n m_0^2$ times the square of the group mean full-unit error, by Cauchy. Averaging the groups with weights $m_0^2$ gives $\bar d\le z'-2(z')^2+o(1)$. Now use $z'\le z$ and (7). The lower root of $z-2z^2=d_0$ is $z_0$. This gives the radius **$z_0$ in full units and $2z_0$ relative to the defined positions**, using the degrees of $H$ in wedge probability.

In particular no bounded list can capture a positive mass to error below this radius. The path bound applies to each of the two sides of the corner by transposition.

## 5. Growing lists, and removing the shadow hypotheses

There is a stronger form of (6). Suppose the selected path weights are nonnegative and at most $L$, possibly growing. Then
$$
          P\,\mathbb E_* \pi^\top B\pi
               \le \tau+\sqrt{R L^3\nu/\tau}.                    \tag{9}
$$
In the proof of (6), instead of dropping $1/\rho$, use the matrix $J$ with rows $w/\sqrt\rho$ on $\rho\ge\tau$ and zero otherwise. For any vector $v$,
$$
        \|Jv\|^2\le\sum_{j,k}w_{jk} v_k^2\le L\|v\|^2
$$
by weighted Cauchy. Also $\mathbb E_{y,y'}\|J\|_F^2\le n L^2\nu/\tau$. Pair $J^\top J$ with $B$ as in (6). This proves (9). In particular in (7) for weights at most one the fourth root may be replaced by a cube root. The following application does not use (5) or any cut hypothesis.

**Arbitrary partial Latin tables.** Keep (1) and the definition of $R$ with diagonal. Give each ordered pair $a,u$ at most $q=q_n\ge1$ response strings, and suppose
$$
                            q^2 R\nu=o(1).                       \tag{10}
$$
On any set of at least $\delta n^3$ wedges, choose one string per wedge from its list. Write $p$ for the mean number of ones in the true response divided by $n$, and $z$ for the mean error count divided by $n$. Then
$$
                    2p^4+(1-2z)^4\le 1+o(1)
                       \qquad\text{if }z\le1/2.                 \tag{11}
$$
In particular $p\ge\delta$. Moreover with $p_e,z_e$ the two individual statistics, for every fixed $\epsilon>0$ the wedges with $z_e\le1/2$ and $2p_e^4+(1-2z_e)^4>1+\epsilon$ number $o(n^3)$. This last assertion follows by taking a fixed sufficiently fine mesh of the two statistics and applying (11) in a positive-mass box. In these assertions each string can be chosen to minimize error, including ties.

**Proof.** Group selected wedges by key and chosen index, and discard groups of size below $n/L$ with $L/q\to\infty$ sufficiently slowly that $L^2 R\nu=o(1)$. The discarded size is at most $q n^3/L=o(n^3)$. In each remaining group of size $m_0$ give each ordered pair weight $n/m_0$. This samples a uniform first wedge and a uniform second one in its group, with total normalized mass $P\ge\delta-o(1)$.

Here a marginal bound saves a power of $L$ compared with (9). Every second wedge has the same total path weight $n$, hence $\mathbb E_p w_k\le1/n$ for each column $k$ since it occurs on at most $n^2$ wedges. With $d_k=\sum_l B(k,l)$, use $\sum_l B(k,l)\pi_l\le\sqrt{d_k}\,\|\pi\|_2$ and then Jensen over $k$. On $\rho\ge\tau$,
$$
  \rho\,\pi^\top B\pi
      \le \left(\sum_k w_k^2\right)^{1/2}
          \left(\tau^{-1}\sum_k w_k d_k\right)^{1/2}.
$$
Thus the bound in (9) improves to $\tau+\sqrt{R\nu_{\rm sel}/\tau}$, with $\nu_{\rm sel}$ defined as in (6) for the weighted path list. Here $\mathbb E_p\sum w_k^2=\nu_{\rm sel}\le L^2\nu$. This proves vanishing of the angle term.

The average $\mathbb E_* v$ is the probability of a defined response on the first wedge and a positive response on the second, for a uniform letter. At each group and letter let $p'$ be the fraction of wedges with a positive response. Then the probability is at least $(p')^2$ conditionally. Hence $\mathbb E_* v\ge p^2-o(1)$. Similarly the probability of a disagreement on the common domain is at most $2z'(1-z')$ for the fraction $z'$ in error, counting undefined responses outside that fraction. Thus $\mathbb E_* e\le 2z(1-z)+o(1)$. Apply (4) with $t\le1$ and Jensen. On $[0,1/2]$ the map $d\mapsto 2d(1-d)$ is increasing. Two applications give (11). Finally at a wedge on $y,j$ the number of positive responses is exactly the number of common rows of $y,j$. This dominates the selected wedge count at $y,j$. Cauchy on the $n^2$ column pairs gives $p\ge\delta$.

In any table with $\Omega(n^2)$ occupied cells there are $\Omega(n^3)$ wedges. Thus at $N=O(n^2)$ the result excludes vanishing-error prediction on any positive fraction of wedges, at **every fixed positive density**, by [ordinary scarcity §1](ordinary-scarcity.md). This last corollary depends on that note's inverse-theorem inputs. Only the angle count in $B$ is needed if using the corresponding one-orientation version of ordinary scarcity.

### A bound in terms of the column pair alone

For fixed $p>0$, almost every wedge having at least $pn$ common rows at its two columns has error count at least
$$
      n\left(\frac{1-(1-2p^4)^{1/4}}{2}-\epsilon\right),
               \qquad 0<p\le 2^{-1/4}.
$$
The exceptional scale is $o(n^3)$ in original units. The same lower bound for a single string on a given wedge need not hold on every individual wedge. A prediction given both actual columns can simply use the true response. The restriction to $q$ strings for a given pair of **letters** is essential.

## 6. Finite tests

[DATA] [Integer checks](code/check_codex_corner_overlap.py) use full paths and two additional thinnings per board, keeping repeated labels, common-symbol intersections and angle errors. The same program checks the two transpositions of [corner swaps](corner-swaps.md), the occupied-centre sign accounting, and the tensor product inequalities before taking limits. These are finite checks of the local counting steps. The first weighted check used a normalized angle inequality with a raw count. After correcting that test, the final sample passed on 108 boards with 116,954 paths, 818,242 ordered repeated rectangles, 64,043 overlays, 38,004 weighted fibres and 11,727 nonempty groups. The signed checks covered 230,994 swaps, 107,068 centre comparisons, 174,174 product tests, 219 column moments and 63 even-moment identities.

## 7. A finite alternative and an information bound

The same proof gives a direct criterion without a little-oh hypothesis. Let $\delta n^3$ selected wedges each admit at most $\delta^4 n/128$ errors using one of $q$ strings at their key. Then
$$
                 q^2R\nu\ \ge\ 2^{-23}\delta^{17}.              \tag{12}
$$
In particular either the octahedron statistic is large or
$$
             N\ge \frac{n^2}4
                    \left(\frac{\delta^{17}}{2^{23}q^2\nu}-1\right).
$$
When $\delta>0$ the denominator is positive by repetitions. This inequality is in actual counts and allows all finite orders. It gives no growth if the expression in parentheses is negative.

Indeed for $\delta>0$ trim at $L=2q/\delta$ in §5, giving $P\ge\delta/2$. Now $p$ on the retained wedges is at least $P$ by the same Cauchy bound. Thus $\mathbb E_*v\ge P^2$, and the disagreement is at most $\delta^4/64$. Equations (4) and (9) with the marginal refinement give
$$
 \delta^5/64\le P(P^4-\delta^4/32)
      \le P\,\mathbb E_* \pi^\top B\pi
      \le 2(RL^2\nu)^{1/3}.
$$
Cubing gives the claim.

For example, consider an arbitrary law on wedges of maximum atom $C/n^3$. Call the wedge $W$, its key $K$ and an arbitrary finite message $M$. Suppose a decoder, given $K,M$ and the queried letter, reports the bit with mean error count $o(n)$ over the wedge and message law. Only defined positions are scored. If $R\nu\to0$, then in bits
$$
         \liminf \frac{I(W;M\mid K)}{\log_2(1/(R\nu))}\ \ge\ 1/2. \tag{13}
$$
For fresh random decoder coins use a deterministic best bit at each input. For any fixed $\epsilon\in(0,1/2)$ put $l=(1/2-\epsilon)\log_2(1/(R\nu))$. Under the joint law, the information density
$\log_2(\Pr(M\mid W)/\Pr(M\mid K))$ exceeds $l$ with probability tending to one. Otherwise, for some $\alpha>0$ on a subsequence, probability at least $\alpha$ has information density at most $l$ and error count at most $o(n)$ with a common decreasing tolerance by Markov. With wedge probability at least $\alpha/2$, the conditional good probability is at least $\alpha/2$. For each of these wedges a single draw from the message law given the key succeeds to this tolerance with probability at least $\alpha 2^{-l}/2$. Draw $\lceil 2^l\rceil$ times per key. A deterministic choice covers a fixed positive wedge probability and hence at least $\delta n^3$ distinct wedges for fixed $\delta>0$. This violates (12). The negative part of the information density has expectation at most $1/\log 2$ (natural logarithm in this denominator), since the conditional probability of a value below $-t$ is at most $2^{-t}$ by comparison to the key law. Taking expectations and then decreasing $\epsilon$ proves (13). The message is sent before the query, with no restriction on its alphabet size at a given order.
