# Names on extremal free tables at an unknown positive density

[PROOF, provisional hand proof] The extremal value below is unknown. Its positivity throughout is a counterfactual hypothesis for BES(7,4). The arguments through §5 require no inverse theorem, metric chart, or half-density assumption.

## 1. Three projection sizes

A free partial Latin table $T\subset X\times Y\times Z$ has no four distinct entries spanning at most seven physical vertices. Write $a,b,c$ for the part sizes, $n=\max(a,b,c)$, $M=|T|$. Fix $\lambda_X,\lambda_Y,\lambda_Z>0$ with sum one and set
$$
 s_i=1-\lambda_i,\qquad
 V=a^{s_X}b^{s_Y}c^{s_Z}=(bc)^{\lambda_X}(ca)^{\lambda_Y}(ab)^{\lambda_Z},
 \qquad d=\lim_{L\to\infty}\ \sup_{n\ge L} M/V.                       \tag{1}
$$
The supremum is over all free partial tables with nonempty parts. The equal weights give $V=(abc)^{2/3}$. Give zero volume and count to empty subproblems.

Each ratio $M/(bc),M/(ca),M/(ab)$ is at most one. If $M/V$ stays above $\delta>0$, each ratio stays above $\delta^{1/\lambda_i}$ on its corresponding pair. The sizes are comparable since the largest pair product divided by the smallest is $n/\min(a,b,c)$. Thus $d>0$ for one choice iff there is a positive-density free sequence in equal parts by padding, iff $d>0$ for every fixed choice. The tripartite formulation suffices for the ordinary asymptotic question. In a free simple triple system a pair has at most three completions, so greedy pair-disjoint selection retains at least a seventh. A random tripartition retains in expectation $2/9$ of these. In the converse direction use the union of the three parts. By [the shadow bound](half-cap.md) on the three actual rectangles after padding, $d\le1/2$.

Assume $d>0$, and take any sequence with $n\to\infty$ and $M/V\to d$. Call this extremal for the fixed weights. All limits below are along this sequence. The tail supremum in (1) gives **uniformly** $M'\le(d+o(1))V'$ on arbitrary free pieces with maximum side at least $L_n\to\infty$. In particular, even allowing every choice of three subsets, the uniform entry law $\mu$ satisfies
$$
       \mu(A\times B\times C)
          \le p_X(A)^{s_X}p_Y(B)^{s_Y}p_Z(C)^{s_Z}+o(1),             \tag{2}
$$
where $p_i$ are uniform vertex laws. Pieces of maximum side below $\sqrt n$ cost $O(n)$ entries. This inequality alone gives no cut equality in a projection.

## 2. A core and a two-part obstruction

One can remove $o(n)$ vertices per part so that every remaining degree on part $i$ is at least $(s_i-o(1))M/|i|$, using the original sizes and count. Indeed fix a small $\eta>0$ and delete below $(s_i-\eta)M/|i|$ on each part, with these thresholds fixed. At total deleted fractions $u=\sum_i u_i$, the fraction of surviving entries is at least $1-\sum_i s_i u_i+\eta u$. The volume ratio is $1-\sum_i s_i u_i+O(u^2)$ uniformly for $u<1/2$. Reaching any fixed sufficiently small positive $u$ (up to one deletion) contradicts (1). Thus the number of deletions is $o(n)$ for fixed $\eta$. Take a slow diagonal. This core remains extremal, as does any deletion of $o(n^2)$ entries and $o(n)$ vertices.

In particular no two axes can carry a nonconstant common bit up to vanishing entry error. If on $X,Y$ the bits agree on $1-o(1)$ of entries and their physical one-fractions tend to $u,v$, (2) forces
$$
          1\le u^{s_X}v^{s_Y}+(1-u)^{s_X}(1-v)^{s_Y}.
$$
By Hölder with exponents $(s_X+s_Y)/s_i$ the right side is at most one, strictly smaller if either fraction is interior since $s_X+s_Y=1+\lambda_Z$. The only possibilities are $u=v=0$ and $u=v=1$. The argument uses the full third part twice.

## 3. Tight sizes or diverging sizes

Give each physical vertex a name on its axis. Require that, outside $o(n^2)$ entries, **each** pair of names determines the remaining one. Keep the successes, so the represented triples of names are a partial Latin table $B$. For a uniform physical vertex in part $i$, denote the size of its own class by $b_i$.

On any two axes, the number of retained entries with $b_X>D b_Y$ is at most $ac/D$. Indeed at a fixed actual $z$, each name on $X$ has at most one partner name on $Y$. The number of entries for that name is at most the partner's class size, by the physical matching. Sum first on $X$ and then over $z$. This argument works in all six orders.

Pass to any subsequence with the three size laws converging on the one-point compactification of the positive integers. Choose a slowly growing integer $L$ so that on every axis the fractions with sizes at most $L$ and at most $L^2$ both converge to the finite mass of the limiting law. A diagonal over fixed integer cutoffs suffices. Classes in between support $o(n^2)$ entries. All other disagreements of the bits $1_{b_i\le L}$ cost $O(n^2/L)$ by the size comparison. Section 2 now implies that either all three size laws are tight or all three sizes tend to infinity in physical probability. A single axis with $o(n)$ names forces the latter. The identity names show why a tight branch must be allowed for arbitrary predictions.

## 4. A simultaneous sharp majorant

Suppose now that sizes diverge. Discard classes of size below a slowly growing $L_n$, losing $o(n)$ vertices per part and $o(n^2)$ entries. Use $B$ for the remaining represented table. Write $x_i=|X_i|/a,y_j=|Y_j|/b,z_k=|Z_k|/c$ for the original physical masses of the classes and $M_{ijk}$ for the retained entry count. On each $t=(i,j,k)\in B$ write
$$
     P_X=y_j z_k,\quad P_Y=x_i z_k,\quad P_Z=x_i y_j,\quad
     G=\prod_l P_l^{\lambda_l},\quad A=\sum_l\lambda_l P_l .
$$
Each projection is injective on $B$, so $\sum_B P_l\le1$. The physical entries in one cell are free on its three classes, with volume $VG$. Taking $D$ to be the tail supremum in (1) at $L_n$, we have
$$
 \nu(t)=M_{ijk}/(DV)\ \le\ G(t)\ \le\ A(t),\qquad \sum_B\nu=1-o(1).
                                                                    \tag{3}
$$
This argument works on *any* successful sublist of large cells, with no bound on the number of cells. In finite form put $\epsilon=1-\sum_B\nu$. Then
$$
 \sum_l\lambda_l(1-\sum_B P_l)+
 \sum_B\sum_{l<h}\lambda_l\lambda_h(\sqrt{P_l}-\sqrt{P_h})^2+
 \sum_B(G-\nu)\ \le\epsilon .                                      \tag{4}
$$
Indeed $G\le(\sum_l\lambda_l\sqrt{P_l})^2$. The middle sum is the weighted variance. In particular
$$
       \sum_B |P_l-\nu|\le \epsilon+2\sqrt{\epsilon/\lambda_l}
                                                                    \tag{5}
$$
by $|P_l-\nu|\le |P_l-A|+A-\nu$, Cauchy applied to differences of squares, then Cauchy on the weights.

Thus the law of each pair of names on actual entries is $o(1)$ in total variation from the product of those two physical name laws. This includes the missed pairs and allows restoring the discarded entries. On a random retained entry all ratios $P_l/P_h$ tend to one in probability by (5), since $P_l/\nu\to1$ there. Consequently $x_i/y_j,y_j/z_k,x_i/z_k$ tend to one in probability even under independent physical draws on the two indicated parts. Fixing a typical first name at a slowly shrinking tolerance gives a common scale $1/m$ for the other two masses, and then for the first by independence. As in [saturated names §2](saturated-names.md), discard further classes of total physical mass $o(1)$ to make all remaining sizes uniformly
$$
             (1+o(1))a/m,\quad (1+o(1))b/m,\quad (1+o(1))c/m .
$$
Here $m=o(n)$ by divergence. It can be taken integer by using the retained class count on the first part. All three lists have $(1+o(1))m$ names. Removing the classes loses $o(n^2)$ entries, so (3)–(5) persist. Missing pairs now cost $(1+o(1))/m^2$ each. The retained table has $(1-o(1))m^2$ cells. A uniformly chosen represented cell is itself free and has $M_{ijk}/(VG)\to d$ in probability by (4). In particular any fixed number of further hereditary applications on typical cells is legitimate while their side lengths diverge.

## 5. What can be excluded directly

For arbitrary predictions on the tight branch, a dense free subtable of the table of names must exist on the original scale. Keep classes of size at most a large fixed $L$ on the three axes so that at least half the entries remain. Choose one actual representative independently per class on every axis. Each surviving entry has probability at least $L^{-3}$ to be induced. The resulting dense subtable on some choice of representatives is isomorphic to its name image. Thus a prediction family excluding dense free subtables on distinct names has only the diverging branch.

The argument gives cell counts and their ratios. It does not imply cut uniformity within cells or that any useful prediction exists. The quantifiers differ from [the half-cap alternative](scale-dichotomy.md), which handles subcubic counts and internal cuts at a specified density.
