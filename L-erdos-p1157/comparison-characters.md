# Ruling out the four-label character alternative

[PROOF, provisional hand proof] We use [rectangle characters](rectangle-characters.md) through §3, the comparison operators of [comparison components](comparison-components.md) and the repeated-entry version of the separation lemma in [uniform tip power §2](uniform-tip-power.md). The last lemma is used at $N=O(n^2)$, where row multiplicities $o(n)$ suffice.

## 1. Statement

In every choice of the two opposite-label blocks at the aligned one-quarter endpoint, for every varying $I_0\subseteq I$ of positive lower density,
$$
 \boxed{\quad\liminf_n
   \mathbb E_{\mathcal R}1_{\{\mathcal R\subset B\}}
     \left(\mathbb E_{i\in I_0}
           \prod_{(y,z)\in\mathcal R}q_i(k(y,z))\right)^2>0 .\quad}   \tag{1}
$$
Here $q_i(k)=2D(i,k)-1$, the outer expectation is on two independent rows of $X_0$ and two independent symbols of $Z_0$, and $B$ is the whole block on $X_0,J,Z_0$. The endpoint hypotheses, including $N=O(n^2)$, and the freedom to transpose are exactly those of rectangle characters §1. In fact (1) is a test of $B$ against the opposite label set alone. One can use the other block with the common symbol part to supply the records. The squared expression is equivalently the eighth power of the three-variable box norm of
$$
                 B(y,z)q_i(k(y,z)),\qquad (i,y,z)\in I_0\times X_0\times Z_0 .
$$
No cell of the first block occurs in this norm.

We will need the **orientation** of the row factors in rectangle characters (2), and their agreement for whole vectors. The fact that many rectangles give binary coordinates alone would not prove (1).

## 2. A single fibre with many compatible records

Suppose (1) fails and pass to a subsequence on which the average tends to zero. Use all first-block cells with label in $I_0$ as the mark $A$. At fixed $t,u\in Z_0$, index the records of paired boxes (3) by $i,j$, so
$$
 (a,i,t),(x,j,t),(x,i,v),\quad (a,l,u),(p,j,u),(p,l,v),\quad (p,i,w)
                                                                    \tag{2}
$$
are actual, $D(i,j)D(l,j)=1$, $g(p,v)\ne g(x,w)$, and $a=T_i t,\ l=M_u a,\ x=T_j t,\ p=T_j u$. Here $i,l\in I_0$, $j\in J$, $x,p\in X_0$, $v,w\in Z_1$. We use the cleaned host. Put $R_i=\{j:(i,j)\text{ is a record}\}$. Each of $(i,j),(i,v),(i,w),(j,v),(j,w)$ determines the record in this fibre. The total record count is $\Omega(n^4)$.

Put $L_i(y)=W_l V_i X_y$ for the **whole** vector in comparison components (5). For pairs $i,o$ write $l'=M_u T_o t$ and $Q_{io}=q_i q_l q_o q_{l'}$. For every fixed $\delta>0$ the pairs with $|R_i\cap R_o|\ge\delta n$ have signs $r_{io}(y),s_{io}(z)$, on $X_0,Z_0$, with the following properties up to vanishing errors in full mean in $t,u,i,o$:
$$
 \begin{split}
 Q_{io}(k(y,z))&=r_{io}(y)s_{io}(z)
                              &&\text{on almost all edges of }B,\\
 \mathbb E_{X_0}r_{io}&=o(1),\\
 r_{io}(T_j t)&=+1             &&\text{for all but }o(n)
                                      \text{ common records }j,\\
 \mathbb E_{y\in X_0}1_{\{r_{io}(y)=+1\}}
                    \|L_i(y)-L_o(y)\|_1&=o(1).                    \tag{3}
 \end{split}
$$
Use absolute errors in the second line. Indeed take the same construction as rectangle characters §3, shrinking the distance thresholds **slowly to zero**. In detail the edge and seed distance errors before thresholding are $o(1)$ in the full mean by comparison components (9)–(11) with all common neighbours in the edge sum. Take thresholds in $[\eta_n/2,\eta_n]$ with $\eta_n\downarrow0$ slowly enough that the errors divided by $\eta_n$ still vanish. This gives the last two lines with $r=2U-1$ and the vanishing disagreement on the restricted edges. Choose symmetrically in $i,o$. For every fixed seed threshold $\delta$, separation from constants on $X_0$ still holds. In the fixed-strip argument a decrease of the distance threshold only reduces the upper bound on the transport error, and the seed loss still vanishes. Thus the capacity argument there applies at every fixed $\delta$ with this same choice. In particular its two-sided convergence of the common degree uses the full weighted estimate (3) there before restricting to a fibre.

Choose $t,u$ with $\Omega(n^2)$ records, (3) valid in $i,o$ mean at each fixed $\delta$, and the following two errors vanishing:
$$
 \begin{split}
  n^{-2}\sum_{\text{records}}\mathbb E_{y\in X_0}
                |L_i(y)(v)-g(y,w)| &=o(1),\\
  n^{-3}\sum_{\text{records}}\#\{k\in J_i:
                   g(T_k t,w)\ne g(T_k u,v)\}&=o(1),              \tag{4}\\
  J_i&=\{k:t,u\in B_k,\ D(i,k)D(l,k)=1\}.
 \end{split}
$$
For the first line use comparison components (6) on a fresh $y$ and the $i,v$ key, then (7) of that note. The second is its (8). All these conditions hold in mean before choosing the fibre. Use a slow diagonal over rational thresholds. A threshold with negligible higher-level mass causes no restriction.

Two more consequences hold in the fibre. First, up to deleting $o(n^2)$ records each $(v,w)$ occurs $o(n)$ times uniformly. To see this keep those pairs with multiplicity at least $\xi n$ for fixed $\xi>0$. There are at most $n/\xi$ of them. In the graph on $i,j,(v,w)$ of comparison components §6 the generating triangles are edge-disjoint by the keys. Every triangle has $j\in J_i$ by the $i,j$ edge, and its $j,(v,w)$ edge forces the disagreement in the second line of (4). The $i,(v,w)$ edge fixes the record where this error is counted. Thus there are $o(n^3)$ triangles. Ordinary removal gives $o_\xi(n^2)$ generating records, as claimed by a slow diagonal. Second, we may delete records to have
$$
                \mathbb E_{y\in X_0}g(y,w)=o(1)                  \tag{5}
$$
uniformly. Indeed the block with row part $X_0$ and symbol part $Z_1$ has the half cut, and each bad $w$ costs at most $n$ records. Continue to write $R_i$ for the reduced lists. Decreasing a common list preserves the estimates (3) on pairs still above the threshold.

## 3. Orienting all pair comparisons by a single reference

There are a reference $h$ and $\Omega(n)$ indices in a set $P$ such that all but $o(n^2)$ ordered pairs $i,o$ in $P$ have
$$
                      |R_i\cap R_o\cap R_h|\ge\delta n            \tag{6}
$$
for some fixed $\delta>0$. All $i\in P$ satisfy $|R_i\cap R_h|\ge\delta n$. We may arrange that the errors in (3) on the pairs with $h$ are $o(1)$ on average over $P$. Indeed a positive fraction of $h$ have $\sum_i |R_i\cap R_h|\gg n^2$ by Cauchy. Choose one on which all the pair errors vanish in mean, again at all fixed seed levels. Use the rows $R_i\cap R_h$ of this dense bipartite graph. To see (6) directly, pass to a bipartite cut limit $W$. The codegree kernels converge to $WW^*$ in probability $L^2$, by telescoping with one operator error and one bounded Hilbert–Schmidt norm. On a positive-measure set the rows of $W$ have norms bounded below, and a positive-measure subset lies in one sufficiently small ball in the separable row space. Its pairwise inner products are bounded below. Pull back this subset by approximating it in measure with unions of row atoms, and discard the negligible set of indices of too small degree. For a finite covariance version see [one branch §3](ramsey/one-branch.md).

For $i\in P$ put $r_i=r_{ih},\ s_i=s_{ih}$. For almost every pair in $P$, (3) gives
$$
                r_{io}(y)=r_i(y)r_o(y)\quad
                             \text{for almost every }y\in X_0.      \tag{7}
$$
In fact $Q_{io}Q_{ih}Q_{oh}=1$ identically. Thus the row and symbol triple products agree on almost every actual edge of $B$. By its cut they must both be close to the same constant sign. On the common records of (6) all three row factors are positive except for $o(n)$ errors, and $j\mapsto T_j t$ is injective. This fixes the constant as $+1$. The argument uses neither independence of the four labels nor an assertion about a special individual evaluation of a comparison.

It follows in particular that
$$
 \mathbb E_{i,o\in P}\big|\mathbb E_{X_0}r_i r_o\big|=o(1),\qquad
 \mathbb E_{i,o\in P,\,y\in X_0}
       1_{\{r_i(y)=r_o(y)\}}\|L_i(y)-L_o(y)\|_1=o(1).              \tag{8}
$$
For the second assertion use the norm bound two on the exceptional sets in (7).

## 4. A common positive answer is impossible on many rows

Restrict to records with $i\in P$. View them as a table with row $v$, column $i$, and entry $w=w_i(v)$. The table has positive density since each selected $i$ has at least $\delta n$ records. Each column has no repeated entry and each row has maximum multiplicity $o(n)$. Retain a set $V$ of $\Omega(n)$ rows each having at least $\epsilon n$ entries for fixed $\epsilon>0$. For $v\in V$ let $P_v$ be its column set. In what follows take uniform $v\in V$, $y\in X_0$, and two independent $i,o$ uniform in $P_v$. Define $b_i(y,v)=g(y,w_i(v))$.

The following estimates hold:
$$
 \begin{split}
   \mathbb E_{v,y}\Big(\mathbb E_{i\in P_v}r_i(y)\Big)^2 &= o(1),\\
   \Pr[r_i(y)=r_o(y),\ b_i(y,v)\ne b_o(y,v)] &= o(1).             \tag{9}
 \end{split}
$$
Expand the square and use the first estimate in (8) with the fixed density bound. For the second estimate, (4) replaces $b_i$ by $L_i(y)(v)$ at vanishing mean absolute cost. The law of $i,o,v$ has bounded density relative to uniform on all triples, so the second estimate of (8) now applies, using the whole-vector norm to average in $v$. Each sign disagreement costs two.

At each $v,y$ take the majority sign of $b_i$ in each of the two $r_i$ classes. Ties and empty classes can be handled arbitrarily. By (9), outside vanishing mass both classes have probability at least $1/4$. The conditional minority mass in a class of size $s\ge1/4$ is controlled in the original probability by four times its within-class pair disagreement mass: for minority mass $l\le s/2$, the latter is $2l(s-l)\ge l/4$. Thus the majority predictions are correct off vanishing mass. There are four maps from a sign to a sign. They consist of the two constant answers and the two functions $r\mapsto\pm r$.

We show that the region $Y_v^+\subseteq X_0$ where both answers are $+1$ has vanishing mean density. On this set almost all the columns under consideration are positive in the integrated sense
$$
          \mathbb E_{v,i} n^{-1}\#\{y\in Y_v^+:G(y,w_i(v))=0\}=o(1).
                                                                    \tag{10}
$$
Let $\pi_v$ be the law of $w_i(v)$ at $v$. We have $\max_{v,w}\pi_v(w)=o(1)$ by the deletion in §2 and $\max_w\mathbb E_v\pi_v(w)=O(1/n)$ by column injectivity. For a symbol $w$ consider the set
$$
       L_{v,w}=\{b:w\in B_b,\ T_b w\in Y_v^+\}.
$$
Its size is $|Y_v^+|$ minus the number of missing entries in (10). For $w,w'$ let $e(w,w')$ count common labels at which both crosses are occupied, including the diagonal. We have $\sum_{w,w'} e(w,w')=O(n^2)$ by the quadratic four-edge count. On the intersection of the two $L$ sets, a failure of either cross uses a missing entry of one of the columns on $Y_v^+$, each at most once in that direction. Consequently, with $w,w'$ independent from $\pi_v$ given $v$,
$$
 \begin{split}
   \left(\mathbb E_{v,w}|L_{v,w}|/n\right)^2
    &\le\mathbb E_{v,w,w'}|L_{v,w}\cap L_{v,w'}|/n\\
    &\le\mathbb E_{v,w,w'}e(w,w')/n+o(1)=o(1).                   \tag{11}
 \end{split}
$$
The last estimate follows from the uniform $o(1/n)$ bound for the joint pair atoms furnished by the two bounds on $\pi_v$. This argument works for the **moving** sets $Y_v^+$, where one cannot use a uniform degree assertion for the given columns.

The region of two negative answers also has vanishing mass. Indeed the total mean of $b_i$ tends to zero by (5), and on the two nonconstant regions the contribution is $o(1)$ by the first line of (9) and the majority error. The two constant regions therefore have equal mass up to $o(1)$.

## 5. Contradiction on the repeated-entry table

We obtain signs $u_v(y)$ with
$$
                  g(y,w_i(v))=u_v(y)r_i(y)                       \tag{12}
$$
except with probability $o(1)$ on the law of §4. Equivalently the total error is $o(n^3)$ over the retained positions and the strip $X_0$. This strip has size $(1/2+o(1))n$. Pad the table of §4 by empty entries to order $n$. The host parameter $n/(1+N/n^2)$ is comparable to $n$, hence the maximum row multiplicity $o(n)$ is within the range of uniform tip power §2. Its (4) allows arbitrary signs for the rows and columns on this strip and implies that only $o(n^2)$ positions can have at most $2^{-44}n$ errors. By Markov almost all the $\Omega(n^2)$ positions do. This contradiction proves (1).

In particular for a positive fraction of opposite label pairs $i,o$ the sign $B(y,z)q_i(k(y,z))q_o(k(y,z))$ has cut norm bounded below. This follows by the two-label identity in rectangle characters §3 and bounding the rectangle average by four times the cut norm after fixing one row and one symbol. A nonzero average square here is compatible with cut-smallness between the label halves. We do not obtain (2) of rectangle characters for the actual remaining case, nor do we rule out the endpoint itself.

## 6. Finite accounting

[DATA] [Integer and rational checks](code/check_codex_comparison_characters.py) tested 300 triple orientations, 148 with a common positive seed, 3,136 minority bounds and 13,077 pair charges on 107 moving laws, including 962 charges at repeated positions. The comparison components and uniform tip power checks passed again. These tests do not address cut limits, removal or the asymptotic parameter choices.
