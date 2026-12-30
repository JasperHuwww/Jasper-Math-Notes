# Quadrant reduction and sums over one colour

[PROOF, provisional hand proof] Continue [six signs](six-signs.md) at $N=o(n^3)$ with fixed output $Y$. We separate the low input norm hypothesis from a centre hypothesis. No quadratic count is used. Below $m=|E|$, $e=(i,b,t)$ is a uniform actual edge and $s$ is an independent uniform output label.

## 1. Three of the four coefficients

Let $U_i(k,b)=F(i,b)f(k,b)g(k,P_b i)$ and use $U'_t(u,b)=H(b,t)h(b,u)g(T_b t,u)$ in the dual order. Extend undefined expressions by zero throughout. As in [missing paths](../missing-paths.md), set
$$
      B_X=\mathbb E_i\nu(U_i),\qquad B_Z=\mathbb E_t\nu(U'_t)
$$
where $\nu$ is the maximum absolute sum against two separate real weights of modulus at most one, divided by $n^2$. The results in this section use neither centre bit. Take any real mark $|w(k,s,u)|\le 1$ on the second edge. Set $u=P_s k$ and
$$
 P(k)=g(k,t)g(i,u),\quad C(k)=f(k,b),\quad D(k)=h(b,u),\qquad
 L_{ab_0}(e,s)=\frac{n}{m}\sum_{k\in A_s} w(k,s,u)P(k)C(k)^a D(k)^{b_0}
$$
for $a,b_0\in\{0,1\}$. In particular $L_{11}$ with unit mark is $f(i,s)h(s,t)M(e,s)$ in the notation of six signs. Uniformly in the mark,
$$
\begin{aligned}
 \mathbb E_{e,s}|L_{00}|&=o(1),\\
 \mathbb E_{e,s}|L_{10}|&\le (n^4/m^2) B_X,\qquad
 \mathbb E_{e,s}|L_{01}|\le (n^4/m^2) B_Z.                         \tag{1}
\end{aligned}
$$
For $L_{00}$ fix $i,s$ and use the cut estimate on $G$ as $t$ varies, since $i,t$ determine the first edge. For $L_{10}$ fix $i,s$ and test $U_i(k,b)$ by the row weight $1_{A_s}(k)w(k,s,u)g(i,u)$ and the column sign of the sum at each $b$. For $L_{01}$ fix $t,s$ and parameterize by $u$, using $1_{B_s}(u)w(T_s u,s,u)g(T_s u,t)$ against $U'_t$. These are signed cut estimates before the first edge and second label averages. The row weights may even depend on $i$ in the second estimate, or on $t$ in the third, but the same freedom is not asserted simultaneously.

Define $R_{cd}=R_{cd}(e,s)$ to be the sum for $L_{00}$ restricted to $C=c,D=d$, for $c,d\in\{-1,1\}$. Then
$$
 4R_{cd}=L_{00}+cL_{10}+dL_{01}+cdL_{11}.                         \tag{2}
$$
Consequently if $B_X+B_Z=o(1)$, **all four quadrants determine the same signed coefficient**, after multiplication by $4cd$, with errors vanishing in absolute mean. The statement allows an arbitrary common mark on the second edges. In particular any family of marks depending only on the second matching and its vertices can be optimized in this bound. The first edge and the mark cannot be chosen jointly without restriction.

## 2. A tournament statistic at the first matching

Now take $w=1$. At $b$ write $S_b(i,k)=g(i,P_b k)$ as before, and use the arcs of colour $s$ at $b$, that is, $k\to j$ with $P_s k=P_b j$. Define
$$
      Y(i,b,s)=\frac{n}{m}\sum_{k\to j\text{ of colour }s\text{ at }b}
                                   S_b(i,k)S_b(i,j).
$$
Use the retained arcs of [diamond transfer §2](diamond-transfer.md). The tail $k$ gives exactly a $++$ choice in (2), and
$$
       P(k)=g(k,P_b i)g(i,P_b j)=-S_b(i,k)S_b(i,j)
$$
up to the skew exceptions. Discarded arcs cost only $o(n^4)$ terms by the one free row $i$, and failed skew costs $o(n^4)$ by the one free label $s$. Thus
$$
 \boxed{\quad
   \mathbb E_{e,s}|M(e,s)+4 f(i,s)h(s,t) Y(i,b,s)|
                           \le (n^4/m^2)(B_X+B_Z)+o(1).
       \quad}                                                     \tag{3}
$$
For fixed $b,s$, $Y$ uses only the tournament at $b$ and its matching of colour $s$. As a statistic on the matching at $b$, it is also unchanged by swapping $X,Z$ up to negligible mean error, since both signs are then negated by skew and each arc is reversed.

Apply (9) of six signs with (3). Whenever $K_{\min}+B_X+B_Z=o(1)$, the sum $Y$ vanishes in absolute mean on $F(i,s)=1$ or $H(s,t)=1$. This covers both endpoints of the colour matching at $b$ and also rows supporting the opposite central type. The open part concerns just those vertices $i$ at $b$ with $F(i,s)=H(s,t)=0$. These conditions mean that the edge of $b$ is isolated in the overlay of the two matchings.

In particular under $K_-+|Q_*|=o(1)$ the hypotheses follow by [missing paths (1)](../missing-paths.md). The fixed-axis norm assumption can instead simply be imposed along with $K_+=o(1)$. No implication from the occupied-centre assumption alone to small input norms is used.

## 3. What pairing the other way gives

For unit marks, the two opposite-sign quadrants $R_{+-},R_{-+}$ are respectively the sums of $P(k)$ on tails $k$ and $P(l)$ on heads $l$ of the matching of colour $b$ at $s$. Equality of those sums in absolute mean already follows from (1)–(2) at small input norms, on **all** first edges. It need not use the comparison at a doubly missing row. In particular substituting the sign equality from [six signs §7](six-signs.md) on that mask and observing the same equality does not prove that the sums vanish.

There is an immediate size constraint. For each $b,s$ let $d_{bs}$ be the output bias of [centre split §6](../centre-split.md). The four quadrants of the $s$-matching have sizes $n(1+cd\,d_{sb})/8+o_{L^1}(n)$. Taking the smallest in (2) gives, if $B_X+B_Z=o(1)$, for every bounded second-edge mark
$$
                    |L_{11}|\le 1-|d_{bs}|+o_{L^1}(1).
$$
Combining with the active-union estimate for the **unit** mark and counting the $n(1+d_{bs})/8+o_{L^1}(n)$ isolated choices on the first matching proves
$$
 \mathbb E_{e,s}|M(e,s)|\le \tfrac14(1-\mathbb E_{b,s}|d_{bs}|)+o(1)
                  \quad(K_{\min}+B_X+B_Z=o(1)).                  \tag{4}
$$
Here the term $d_{bs}(1-|d_{bs}|)$ cancels by approximate skew. The upper bound is compatible with a positive residual even when the output bias vanishes.

## 4. Simultaneous positive correlations on the same records

Suppose along a subsequence $\mathbb E_{e,s}|Y(i,b,s)|\ge\delta>0$. By (3) this is necessary on a further subsequence if $B_X+B_Z=o(1)$ but $\mathbb E_{e,s}|M(e,s)|$ fails to vanish. In this section the hypothesis on $Y$ alone suffices. For each pair $b,s$ let $\alpha=(k,j)$ run through its retained arcs $k\to j$ of colour $s$ at $b$. Put $w=P_b k$, $y=P_b j=P_s k$. Define two vectors on the **full** parts by
$$
      v_\alpha(i)=g(i,w)g(i,y),\qquad z_\alpha(t)=g(k,t)g(j,t).
$$
For an ordered pair of arcs $\alpha,\beta$, define $A_{\alpha\beta}=\langle v_\alpha,v_\beta\rangle$ and $B_{\alpha\beta}=\langle z_\alpha,z_\beta\rangle$ using uniform probability measures. These are the full four-column and four-row sign correlations of the two ordered endpoint quadruples. Then for some $c=c(\delta)>0$ there are at least $cn^4$ ordered records $(b,s,\alpha,\beta)$ with disjoint arcs and
$$
                        A_{\alpha\beta},B_{\alpha\beta}\ \ge c.     \tag{5}
$$
This is simultaneous on the same records. The two independent lower bounds without simultaneity would be weaker. If $K_{\min}=o(1)$ we can also require the two arcs to give a diamond by [centre split (8)](../centre-split.md).

Here is the proof. By two skews $z_\alpha(P_b i)=v_\alpha(i)$ for $i\in A_b$ except on $o(n^4)$ choices of $b,s,\alpha,i$. Indeed for fixed $b,i,k$ or $b,i,j$ there are at most $n$ choices of the other endpoint, and the colour is then determined. For each $b,s$ form
$$
     L=\frac1n\sum_\alpha v_\alpha\otimes z_\alpha,\qquad
     q_{bs}=\frac1n\sum_{i\in A_b}
                  \left(\frac1n\sum_\alpha v_\alpha(i)\right)^2 .
$$
We have $\mathbb E_{bs} q_{bs}=(m/n^2)^3\mathbb E_{e,s}Y(i,b,s)^2$. Restrict $L$ to $A_b\times B_b$ with the original denominators, and transport the columns by $P_b$. Up to vanishing mean absolute error over $b,s$ and the entries, the restricted matrix is $n^{-1}\sum_\alpha \bar v_\alpha\otimes\bar v_\alpha$, with $\bar v_\alpha=1_{A_b}v_\alpha$ and zero padding. This matrix dominates $\bar v\otimes\bar v$ in positive semidefinite order for $\bar v=n^{-1}\sum_\alpha\bar v_\alpha$ by Cauchy–Schwarz and $\#\alpha\le n$. Its normalized Hilbert–Schmidt norm is at least $\|\bar v\|_2^2=q_{bs}$. All entries have modulus at most one. Therefore
$$
 \frac1{n^4}\sum_{bs,\alpha,\beta} A_{\alpha\beta} B_{\alpha\beta}
         =\mathbb E_{bs}\|L\|_2^2
         \ \ge\ (\mathbb E_{bs}q_{bs})^2-o(1)\ \ge\ c_0>0.        \tag{6}
$$
In this formula $\|L\|_2$ uses the uniform measure on the product of the full parts.

Each joint monomial $A^aB^d$ with nonnegative integer exponents has nonnegative sum over the records. At fixed $b,s$ it is the squared norm of the sum of $v_\alpha^{\otimes a}\otimes z_\alpha^{\otimes d}$. Keep the diagonal arc pairs at this step. Hence the normalized sum of $AB(1+A)^r(1+B)^r$ is at least $c_0$ for every fixed positive integer $r$. Terms with opposite signs are nonpositive. On two negative signs a term is at most $(r+1)^{-2}$, by maximizing $x(1-x)^r$ on $[0,1]$. Choose $r$ making this less than $c_0/4$. Among positive pairs, if either entry is below $\eta$, the term is at most $4^r\eta$. Choose $\eta$ so this costs less than $c_0/4$. Each term is at most $4^r$, proving (5) after deleting the $O(n^3)$ diagonal pairs. Distinct retained arcs are disjoint.

## 5. Repetition and Latin octahedra

Write $\beta=(p,q)$, $v=P_b p$, $z=P_b q=P_s p$. A record in (5) contains two ordered Latin rectangles. In the first one the rows $k,p$ and labels $b,s$ give symbol entries $w,y,v,z$ in row order. In the other, the symbols $y,z$ and labels $s,b$ give row entries $k,j,p,q$ in row order. Thus either endpoint quadruple can be counted as the entry tuple of an ordered rectangle of the appropriate partial Latin square. Either rectangle, including its indices, recovers the record uniquely. The extra conditions for an arc can only decrease multiplicities.

Put
$$
 L_X=\mathbb E_{i,i'}\left(\mathbb E_t g(i,t)g(i',t)\right)^4,\qquad
 L_Z=\mathbb E_{t,t'}\left(\mathbb E_i g(i,t)g(i,t')\right)^4 .
$$
Both lie between $1/n$ and $D_4=\sum_j\sigma_j(g/n)^4$. On four independent uniform symbols the second moment of their full four-column correlation is exactly $L_X$, by expanding the square. Use $L_Z$ for four rows. Thus the number of ordered symbol quadruples available in (5) is at most $n^4 L_X/c^2$, and the analogous row count is at most $n^4 L_Z/c^2$. Deleting the records whose symbol quadruple occurs fewer than $c^3/(4L_X)$ times in (5) costs at most $cn^4/4$. Repeat with rows and the original list. This leaves $\Omega_\delta(n^4)$ records, **each** having both multiplicity bounds relative to that list. If the bounds are required in the retained list, iteratively discard any underfull tuple and its current records. Each tuple is discarded at most once, so the very same cost estimate works.

An ordered Latin octahedron is a pair of ordered rectangles with the same four entries, as in [Gowers–Long, Definition 1.7](https://arxiv.org/pdf/1904.08732#page=7). Denote the number by $\mathcal N$. It is invariant under permuting the parts, with repetitions allowed. Indeed use binary indices $a,b_0,c_0$ and choose $x_{ab_0},y_{ac_0},z_{b_0c_0}$ so all eight triples $(x_{ab_0},y_{ac_0},z_{b_0c_0})$ are edges. Fixing $a$ exhibits the two rectangles and permutation of the three binary indices gives the other representations. Summing the two multiplicity estimates separately yields
$$
             \boxed{\quad \mathcal N
                  \ \gg_\delta\ n^4/\min(L_X,L_Z).\quad}          \tag{7}
$$
In fact the two choices of entry part both have many contributing pairs from the same retained records. If either fourth entry moment is $O(1/n)$ this gives $\Omega(n^5)$ octahedra. This rate need not be imposed on $D_4$ itself. No inference to this many octahedra at arbitrary $o(1)$ entry moments is made.

## 6. The rectangular correlation test without centre assumptions

This transfer between two types of octahedral counts is unconditional. Use any partial Latin square and any matrix $g$ of signs. Write
$$
 \mathcal G(p,b,k)=F(k,b)g(p,P_b k).
$$
Let $\mathcal O(\mathcal G)$ be the signed eight-factor average on a $2\times2\times2$ array, exactly [centre descent §6](../centre-descent.md). For an ordered tuple of symbols $\mathbf u$ let $r(\mathbf u)$ count its ordered Latin rectangles, and $c(\mathbf u)=\mathbb E_p\prod_{a=1}^4g(p,u_a)$. Grouping the eight factors first on the two $p$ indices gives
$$
 \mathcal O(\mathcal G)=n^{-4}\sum_{\mathbf u} r(\mathbf u)c(\mathbf u)^2,
 \qquad
 \boxed{\quad \mathcal O(\mathcal G)^2
                  \le \frac{\mathcal N}{n^4} L_X .\quad}          \tag{8}
$$
Indeed $\sum r^2=\mathcal N$ and $\sum c^4\le\sum c^2=n^4 L_X$. This also works for the dual array using $L_Z$. The repeated indices in these averages match the rectangle convention exactly.

Combining (8) with (12) of [six signs](six-signs.md) gives, without a centre assumption or a small-product hypothesis,
$$
          \mathbb E_{e,s}|M(e,s)|\le \frac{n^4}{m^2}
                   \left(\frac{\mathcal N\min(L_X,L_Z)}{n^4}\right)^{1/8}
                         \quad(m>0).                              \tag{9}
$$
In the half regime, $\mathcal N\min(L_X,L_Z)=o(n^4)$ therefore rules out a nonvanishing absolute mean on **any** mask. Sections 4–5 add a common family of same-colour records and positive correlations on both sides when the product hypotheses hold.

For [centre descent (14)](../centre-descent.md) apply (8) to the relevant shadow in each order. Nonvanishing mean fourth singular sum of $U_i$ implies $\mathcal N L_X=\Omega(n^4)$. A nonvanishing mixed mean for $V_{ab}$ requires the analogous bounds for *both* arrays $\mathcal G,\mathcal H$, with their respective entry moments. Here and below a lower bound is understood along the same subsequence. In particular at quadratic count, under the four energy assumptions in §6 of that note, $\mathcal N L_X=o(n^4)$ or $\mathcal N L_Z=o(n^4)$ suffices for positive occupied-centre lower limit. This last assertion is conditional on the cited descent argument.

Under the order-$n^5$ lower bound on $\mathcal N$, [Gowers–Long, Theorems 1.9 and 1.11](https://arxiv.org/pdf/1904.08732#page=9) respectively yield a dense subsystem admitting separated approximate multiplication labels in a metric group for each fixed accuracy parameter, and a dense subsystem obeying the quadrangle condition. These are literature implications. The density may depend on the accuracy and there is no abelian conclusion in that theorem. In particular one cannot invoke the approximate abelian result in [binary labels](../binary-labels.md) on this basis. Neither actual finite group containment nor a positive lower bound on the four-edge count follows here.

## 7. Checks

[DATA] [check_isolated_arcs.py](check_isolated_arcs.py) used all six part orders on companion boards through order nine, seeded partial addition tables and two full binary addition tables. The 114 systems yielded 38,486 marked quadrant tests, 19,243 tournament entry sums with finite errors retained, 1,567 pairs of Gram families including 11 exact common-domain transfers, and 321,326 ordered Latin octahedra in total. The script checked invariance under the three choices of entry part, both expansions of the signed average and the finite form of (8). When using unnormalized column sums in the script the fourth powers cost a factor $n^2$ relative to their squares; this factor disappears for normalized correlations.
