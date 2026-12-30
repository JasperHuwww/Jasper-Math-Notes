# Common outputs forced by a bounded singular scale

[PROOF, provisional hand proof for independent audit] The small and large multiplicity arguments in [residual diamonds](residual-diamonds.md) left an intermediate window. At quadratic configuration count and vanishing path error one can close it without any input rank hypothesis. The main new step is to square the mean of a residual column multiplied by the row sign of its outer input. A correlation of two such vectors puts one of their outputs on a bounded list. This creates a large set of labels with common outputs at many inputs. The fresh-symbol argument of [fibre descent §3](../fibre-descent.md) then applies.

## 1. Statement

Use the half setting of [centre split §1](../centre-split.md) with $N=o(n^3)$, parts $X,Y,Z$ of size $n$, output $Y$ and the usual signs $f,g,h$. Set $R_0=1+N/n^2$. A triangle is written
$$
      (a,s,t),(i,b,t),(i,s,c),\qquad F(a,b)=G(a,c)=H(b,c)=0.
$$
Write $m=m(a,b,c)$ for its full multiplicity. For fixed $b$, the table on $a,s$ has entry $C_b(a,s)=c$ at a triangle. This is well defined since $t=P_s a$, $i=T_b t$, $c=P_s i$. At given $b,s$ the values $a,i,t,c$ separately parametrize the list injectively. A root is $(a,b,c)$.

For any sign matrix $A$, write $\mathcal L_L(A)=\sum_{\sigma_j(A)\le L\sqrt n}\sigma_j(A)^2/n^2$ using ordinary singular values, and $T_A(r)=\sum_{j>r}\sigma_j(A)^2/n^2$. The conclusion is
$$
 \boxed{\quad N=O(n^2),\quad K_-+|Q_*|=o(1)
    \quad\Longrightarrow\quad
     \mathcal L_L(f)+\mathcal L_L(h)+\mathcal L_L(g)=o(1)
                           \quad(0<L<\infty).\quad}               \tag{1}
$$
In particular all three matrices have approximations of rank $o(n)$ and squared Frobenius error $o(n^2)$, by the diagonal argument in [missing energy §1](missing-energy.md). That note already gives the result for $f,h$ even at subcubic count. Here the added result is for $g$. The count assumption enters only in comparing $R_0$ with the multiplicity threshold.

There is a rate variant. Let $T_f(r)+T_h(q)=o(1)$ and $(r+q)R_0=o(n)$. Then (1) holds at subcubic count under the same centre and comparison hypotheses. The individual rank assumptions in this variant can be obtained from [missing energy §7](missing-energy.md) if the favourable multiplicities escape all fixed multiples of $R_0$.

For example, at quadratic count and $D_4(g)M=o(1)$, a positive lower bound at **any fixed bounded singular scale of any one sign** gives positive lower limits at both centre signs. Here $D_4(g)=\sum_j\sigma_j(g/n)^4$ and $M=n^{-3}\sum m^2$. Indeed $|Q_*|\le2\sqrt{D_4(g)M}$ by [centre split (3a)](../centre-split.md), and $K_+$ already has lower bound $1/192-o(1)$ there. The conclusion of (1) is a necessary spectral condition in the remaining case. It does not exclude simultaneous concentration of all three spectra.

## 2. A table lemma with large full multiplicity

At $b,s$ on $A_b$ define
$$
 \begin{split}
      I_{bs}&=\{p\in A_b:F(p,s)=H(s,P_b p)=1\},\\
      W_\tau(p)&=g(p,c)g(a,P_b p),\\
      w_\tau(p)&=
        \begin{cases}
           f(p,s)&\text{if }g(p,t)=\sigma,\\
           h(s,P_b p)&\text{otherwise}.
        \end{cases}
 \end{split}
$$
Here $\sigma$ is either fixed sign. At $K_\sigma=o(1)$ and $n^{-3}\sum_{\tau\in\mathcal T}|Q_\tau|=o(1)$ the error $W_\tau\ne w_\tau$ has size $o(n^4)$ on the indicated family $\mathcal T$, by the two baselines of [centre split §2](../centre-split.md), or [fibre descent (4)](../fibre-descent.md). For (1) we use $\sigma=-1$ and the global error bound of [missing paths (2)](../missing-paths.md).

Suppose $\mathcal T$ is any family of triangles with $m\ge l_n$ and $l_n/R_0\to\infty$, with $o(n^4)$ path errors on this family. Let $B$ be an arbitrary real matrix on $X\times Z$, with each column of normalized norm at most one and $\|B\|_{\rm op}\le L\sqrt n$ in the ordinary matrix norm for fixed $L$. Set
$$
   Y_{abc}(p)=1_{A_b}(p)\,B(p,c)g(a,P_b p),\qquad
   Z_{bs}=\frac1n\sum_{\tau\in\mathcal T\text{ at }b,s}Y_{abc}.
$$
With normalized vector norm, we claim that for every fixed $\delta>0$,
$$
       \mathbb E_{b,s}1_{\{|I_{bs}|\ge\delta n\}}\|Z_{bs}\|_2^2
                         =o(1).                                  \tag{2}
$$
There is **no** spectral bound on the other factor $g$. The assertion holds uniformly over the matrices and subfamilies with the specified asymptotic errors. In particular signs of summands can be chosen arbitrarily by splitting into two lists.

Discard triangles with more than $\eta_n n$ path errors for a sufficiently slowly vanishing $\eta_n$. There are $o(n^3)$ discards, negligible by the individual norm bound. Retain only the indicated $b,s$ with $|I_{bs}|\ge\delta n$. From now on every occurrence in the selected table has these two properties. The multiplicity $m$ is still measured in the full table.

### 2.1. The bounded lists

If (2) fails there are a constant $\rho>0$ and at least $\rho n^4$ ordered records $b,s,a,a'$ with both triangles selected and
$$
   |\langle Y_{abc},Y_{a'bd}\rangle|\ge\rho,\qquad
           c=C_b(a,s),\qquad d=C_b(a',s).                         \tag{3}
$$
Indeed expand the square in (2), and use that every summand has magnitude at most one. For each fixed $a,b,c,a'$ there are at most $K=\max(1,\lceil L^2/\rho^2\rceil)$ possible $d$, **independently of $s$**. In fact (3) is the absolute inner product of $B(:,d)$ with the vector
$$
          1_{A_b}(p)B(p,c)g(a,P_b p)g(a',P_b p).
$$
The vector has normalized norm at most one, so the sum of the squared inner products over $d$ is at most $L^2$. Denote this list of candidates by $\Lambda_{abc}(a')$.

For a root $\omega=(a,b,c)$, let $S_\omega$ be its full set of $m$ labels. Call $(s,a')$ good if it gives (3) at that root. Some set of roots of total weight $\sum m=\Omega(n^3)$ has at least $\rho m n/2$ good pairs per root. This follows by the upper bounds $mn$ per root and $\sum m\le n^3$.

At any such root, count good pairs grouped by $a',d$. There are at most $nK$ groups. By Cauchy–Schwarz the sum of squares of their sizes is at least $\rho^2 m^2 n/(4K)$. Thus for some $s_0\in S_\omega$ there is a set $J_\omega\subseteq S_\omega$ of size at least $\gamma m$, with $\gamma=\rho^2/(8K)$, such that for every $j\in J_\omega$ there are at least $\gamma n$ inputs $a'$ with
$$
                  C_b(a',s_0)=C_b(a',j)                           \tag{4}
$$
and both entries selected. Indeed each ordered pair of labels contributes at most $n$ to the sum of squares, and an average over the first label then a threshold at $\gamma n$ suffices. The common inputs can be different for different $j$.

### 2.2. Common outputs force a common occupied set

Fix such a root. Set $I=I_{b s_0}$, so $|I|\ge\delta n$. Then
$$
                  |I\setminus I_{bj}|=o(n)
                         \quad(j\in J_\omega)                    \tag{5}
$$
uniformly. To see this take a list $A$ of the common inputs in (4). Both path comparisons involve the very same vector $W$ at each $a'\in A$. On $I$ the comparison at $s_0$ gives $+1$ except for at most $\eta_n n$ errors per input. On $I\setminus I_{bj}$ either the two signs at $j$ are both negative, or one is negative and one positive. In the first case the path comparison at $j$ always gives $-1$. In each mixed case it gives $-1$ on half the rectangle up to $o(n^2)$ errors by cut discrepancy of $G$ on the fixed set of test rows and the distinct columns $P_j a'$ for $a'\in A$. Therefore
$$
      \tfrac12|A|\, |I\setminus I_{bj}|
                       \le 2\eta_n n |A|+o(n^2).
$$
The estimate is uniform by the cut norm, and $|A|\ge\gamma n$ proves (5). In particular all these $j$ cover almost all of the **same** positive-density set $I$ by their occupied rows.

### 2.3. Fresh symbol contradiction

Choose a root among the retained roots with weight proportional to its **full** $m$, and then choose $j_1,j_2$ independently uniformly in $J_\omega$. Each conditional atom is at most $1/(\gamma l_n)$, and each unconditional label atom is $O(1/n)$. For the latter, each root containing that label gives a representation with the label and there are at most $n^2$ such representations in the whole table. Thus the joint label atoms are $O(1/(nl_n))$ by conditioning.

Draw a fresh independent uniform symbol $z$. Given the root, the probability of both $T_{j_h}z$ being defined and lying in $I$ is at least $(\delta-o(1))^2$ by Jensen over $z$ and (5). Equal labels cost $O(1/l_n)$. For different labels, if both opposite cells in $F$ are occupied this is a real four-edge configuration. There are at most $12N$ such ordered triples of labels and symbol by [fresh flip (3)](../fresh-flip.md) with the parts exchanged. Their probability is $O(N/(n^2l_n))=o(1)$. Otherwise at least one of the opposite incidences is missing. For fixed labels at most $|I\setminus A_{j_1}|+|I\setminus A_{j_2}|=o(n)$ symbols give this, by injectivity of both inverse matchings. This is a contradiction, proving (2).

## 3. Vanishing of the tested pairing

We use the assumptions of the rate variant in §1. At quadratic count these follow from (1)'s hypotheses by [missing energy (1)](missing-energy.md), since $R_0=O(1)$ and we can take $r,q=o(n)$. Choose $l_n$ so that
$$
                  R_0=o(l_n),\qquad (r+q)l_n=o(n).
$$
For each fixed $L$ let $B$ be the singular part of $g$ on the ordinary scale at most $L\sqrt n$, restored to entry scale. In fact for the following assertion any $B$ satisfying the column and operator hypotheses of §2 works:
$$
        n^{-4}\sum_{\tau:m\ge l_n}\sum_{p\in I_{bs}}B(p,c)g(p,c)=o(1).
                                                                    \tag{6}
$$
This remains true on arbitrary subfamilies. The global small-error property holds by [missing paths (2)](../missing-paths.md). On $I_{bs}$ we may replace $g(p,c)$ by $g(a,P_b p)$ at cost $o(1)$ by the path identity and Cauchy–Schwarz. Indeed the squared integral of $B(p,c)$ is at most one by the column bound. For $m\ge l_n$ the resulting sum is bounded by the mean norm of $Z_{bs}$ in §2. Use (2) when $|I_{bs}|\ge\delta n$ and the bound $\sqrt{\delta}$ on the excluded pairings by Cauchy–Schwarz. Send $\delta$ down to zero.

For $m<l_n$ we first test **all agreement rows**
$$
  D_{bs}=\{p\in A_b:f(p,s)=h(s,P_b p)\},\qquad
  V_b(p,s)=1_{A_b}(p)(f(p,s)+h(s,P_b p))/2.
$$
Pair $Y_{abc}$ with $V_b(:,s)$ on the selected triangles. This equals the analogue of (6) on $D_{bs}$ up to $o(1)$, since $W_\tau=V_b$ there off the path errors. At fixed $a,b$ the tested matrix on $p,s$ with columns $Y_{abc}$ has ordinary operator norm at most $\sqrt{l_n}L\sqrt n$ by the repetition bound on $c$. The approximation of $V_b$ by the two projections has rank at most $r+q$, norm at most one in uniform measure, and vanishing error there. Thus the absolute pairing costs at most $L\sqrt{(r+q)l_n/n}+o(1)$ as in [residual diamonds §2](residual-diamonds.md).

**Care with the diagonal product.** This last estimate gives a vanishing signed pairing on $D_{bs}$. It need not give the signed assertion on the subset $I_{bs}$ at a fixed spectral cutoff. Accordingly, for general $B$ the combination of (6) and the small-multiplicity argument is the following *mixed* formula:
$$
      n^{-4}\sum_\tau\sum_{p\in J_\tau} B(p,c)g(p,c)=o(1),
       \qquad
       J_\tau=\begin{cases}
           I_{bs},&m\ge l_n,\\
           D_{bs},&m<l_n .
       \end{cases}                                                \tag{7}
$$
One may use $D_{bs}$ at large multiplicity on pairs with $|I_{bs}|\ge\delta n$ as well, by (2). The passage from (7) to a statement on $I_{bs}$ for all multiplicities is done **after** the separation below.

## 4. A separated projection and the simultaneous row bound

Suppose along a subsequence $\mathcal L_{L_0}(g)\ge\beta>0$ for some fixed $L_0$. Write $\lambda_j=\sigma_j(g/n)$, and for $L=2^h$ set $k(L)=\#\{j:\lambda_j>L/\sqrt n\}$. By further extraction take $L^2 k(L)/n$ convergent for every such $L$, $h=0,1,\ldots$. The limits tend to zero as $h\to\infty$ since
$$
             \sum_{h\ge0} 4^h k(2^h)/n
                      \le \tfrac43\sum_j\lambda_j^2=\tfrac43.
$$
Take $L=L_n\to\infty$ through these values sufficiently slowly that $L_n^2 k(L_n)/n=o(1)$ and (7) holds with error $o(1)$ for the low part $B=R$ at $L_n\sqrt n$. This uses (7) at each fixed $L$, before the varying choice. Set $k=k(L_n)$, $D=g-R$. Then $\sqrt k\,\lambda_{k+1}=o(1)$, $k=o(n)$ and $\|R\|_2^2\ge\beta$. The case $k=0$ causes no projection error.

At fixed $b,s$, separately on each side of the multiplicity threshold, the entries of $(p,c)$ in (7) form a rectangle. The triangle list is injective in $c$ there. Replacing $Rg$ by $R^2$ costs at most $2\sqrt k\,\lambda_{k+1}$ per label pair with normalization $n^{-2}$, by testing the restricted rank-$k$ matrix $D$ against $R$. Therefore
$$
                n^{-4}\sum_\tau\sum_{p\in I_{bs}} R(p,c)^2=o(1), \tag{8}
$$
since $I_{bs}\subseteq J_\tau$. We also have the inherited skew
$$
           n^{-3}\sum_s\sum_{i,y\in A_s}
                   |R(i,P_s y)+R(y,P_s i)|^2=o(1)                \tag{9}
$$
by [residual diamonds (6)](residual-diamonds.md). Only now is the restriction to $I_{bs}$ made for the small multiplicities.

The graph $J=\{(i,z):|R(i,z)|>\beta/2\}$ has positive density since $\beta\le\mathbb E Rg\le\beta/2+\Pr(J)^{1/2}$ by orthogonality. By [residual diamonds §7 (13)](residual-diamonds.md), there are $\Omega(n^4)$ choices of $\tau,y$ with $y\in A_s\cap A_b$, $P_s y\notin B_b$ and $(i,P_s y)\in J$. The row flip at $y$ puts $P_b y\in B_s$ off $o(n^4)$ exceptions, so $y\in I_{bs}$. By (9), $|R(y,c)|>\beta/4$ except for $o(n^4)$ choices, since $c=P_s i$ and each skew error has at most $n$ choices of $b$. This contradicts (8) and proves (1).

The diagonal choice used no rate on the operator discrepancy and did not interchange the smallness estimate at a fixed spectral cutoff with an estimate for a moving one.

## 5. All but the intermediate comparisons can be removed

We next drop the small path-error assumption, retaining $K_{\min}=o(1)$ and $N=O(n^2)$. Suppose for some fixed $L$,
$$
                          \liminf\mathcal L_L(g)>0.
$$
For each fixed $\delta>0$ there is $\epsilon>0$ and a threshold $l_n\to\infty$ such that for every $S\subseteq Y$, $|S|\ge\delta n$, for all sufficiently large $n$,
$$
 \boxed{\quad
   \#\{\tau:b,s\in S,\ m\ge l_n,\ \epsilon\le Q_\tau\le1-\epsilon\}
                                     \ge \epsilon n^3 .
   \quad}                                                         \tag{10}
$$
This uses positive mass on one bounded singular scale. It allows a large head of $g$ of arbitrary shape. In comparison, [opposite centres §1 (2)](../opposite-centres.md) assumes a vanishing polynomial head. The assertion here includes either vanishing bit. It also recovers the conclusion about $g$ in (1), without using the approximation of $f,h$.

### 5.1. Large multiplicity under either of two favourable restrictions

The following cover argument needs only $N=o(n^3)$. Fix a sequence of dense sets $S$ and write $\mathbb E_{bs}$ for averaging over $S^2$ in §§5.1–5.2. Take arbitrary dense sets $P\subset X$ and $C\subset Z$. Define
$$
      x_{bs}=\frac{2}{|P|}\sum_{p\in P\cap A_b} f(p,s)h(s,P_b p),
 \qquad y_{bs}=\frac{2}{|C|}\sum_{z\in C\cap B_b} f(T_b z,s)h(s,z).
$$
Write $C_{bs}$ for the set of outputs $c$ of all triangles at $b,s$, changing the local notation of residual diamonds §7. We have
$$
 \begin{split}
      |P\cap I_{bs}|/|P|&=(1+x_{bs})/8+o_{L^1}(1),\\
      |C\cap C_{bs}|/|C|&=(1+y_{bs})/8+o_{L^1}(1),\\
      x_{bs}+x_{sb}&=o_{L^1}(1),\qquad y_{bs}+y_{sb}=o_{L^1}(1).
 \end{split}                                                      \tag{11}
$$
All errors are uniform at fixed positive minimum densities. For $x$, expand the two indicators $F(p,s),H(s,P_b p)$ on $P\cap A_b$. The constant uses degree into $P$ and each linear term costs a cut error over $s$ at fixed $b$. On $P\cap A_s\cap A_b$ one order is counted except at the angle exceptions at $p$. This gives skew by the common-neighbour estimate. For $y$, first count $z\in C\cap B_b\cap B_s$ with $F(T_b z,s)=1$: these are the internal symbols $t$ in $C$ at $b,s$ up to the angle errors, giving $(1+y_{bs})/8$ by the identical expansion. Again the two orders add to $1/4+o_{L^1}(1)$ by the flip at $z$.

For the **outer** symbols $c$ we need a separate step. In $C\cap B_s$ they satisfy $F(T_s c,b)=1$ and $H(b,c)=0$. This characterizes them up to angle errors by the flips at $i=T_s c$, $t=P_b i$ and $s$, as in [agreement cover §2](agreement-cover.md). Thus by expansion their relative size is $(1-y_{sb})/8+o_{L^1}(1)$, giving the second line of (11). Both $x,y$ have negligible excess of absolute value over one by the degree estimates.

Choose $\eta_n\downarrow0$ slowly enough for skew within $\eta_n$ off $o(n^2)$ pairs for both quantities, uniformly over the sets at every fixed minimum density. This is possible by a countable diagonal. For another sufficiently slow $l_n\to\infty$, uniformly in those sets, we have
$$
       \#\{\tau:m<l_n,\ \max(x_{bs},y_{bs})\ge-\eta_n\}=o(n^3),             \tag{12}
$$
where $m<l_n$ is required in both alternatives.

To check the quantifiers, first fix a multiplicity bound. Either vanishing sign gives the path comparison at bounded multiplicity by [fibre descent §5](../fibre-descent.md), using the unweighted second moment in [centre split (3a)](../centre-split.md). At each $b$ use the row set $P\cap A_b$ for the first alternative and $T_b(C\cap B_b)$ for the second. Its size is linear except on a negligible set of labels. On either set, the corresponding near-nonnegative bias says that at least half the rows up to a vanishing error have $f(p,s)=h(s,P_b p)$. Therefore the argument of [column masks §7](../column-masks.md) applies, as in [local centres §2 (3)](../local-centres.md). Explicitly a positive mass gives one $b$ with a quadratic number of selected entries and negligible path errors, then a linear number of columns with linearly many selected inputs each. The injective-column table with bounded row multiplicity and those agreement masks is forbidden by the column-mask lemma. The argument works for arbitrary sequences of $P,C$ at each fixed minimum density, giving the required uniformity by contradiction. Now increase the fixed multiplicity bound by a diagonal choice. No assertion about columns of growing multiplicity is used to establish (12).

### 5.2. A lower tail for the occupied-corner cover

Put $C^*_{bs}=\{c\in C_{bs}:m\ge l_n\}$, using uniqueness of the triangle at fixed $b,s,c$. Define
$$
      L_S(p,c)=\mathbb E_{bs}1_{I_{bs}}(p)1_{C^*_{bs}}(c).
$$
Then
$$
             \lim_{\theta\downarrow0}\limsup_n
                         \Pr_{p,c}(L_S(p,c)\le\theta)=0.          \tag{13}
$$
Here the centres $p,c$ are sampled independently on the full parts. The conclusion works through any sequence of dense $S$.

Indeed with $A_{bs}$ denoting the disjunction of the two favourable orders in (12), (11) and (12) give
$$
   \mathbb E_{p\in P,c\in C} L_S(p,c)
       \ge \tfrac1{64}\mathbb E_{bs}1_{A_{bs}}(1+x_{bs})(1+y_{bs})-o(1).
$$
At fixed lower densities the error bounds suffice, since each omitted triangle loses at most $1/|C|$ in a single pair average. After clipping $x,y$ to $[-1,1]$ at negligible cost, the two ordered summands together are at least $1-|x_{bs}|-o(1)$ in mean. If both orders survive, their sum is $2(1+x_{bs}y_{bs})+o(1)$. If one order fails, both scores in the reverse order are nonnegative up to the skew tolerance, giving at least one. Hence
$$
  \mathbb E_{p\in P,c\in C} L_S(p,c)
              \ge \tfrac1{128}\mathbb E_{bs}(1-|x_{bs}|)-o(1).   \tag{14}
$$

For each fixed minimum density of $P$, the last mean has a strictly positive lower limit uniformly in $P$, depending also on the minimum density of $S$. Otherwise on the dense graph of actual edges with $p\in P,b\in S$ the products $f(p,s)h(s,P_b p)$ would agree with $\operatorname{sign}x_{bs}$ for all but $o(n^3)$ tests $s\in S$ by the degree bounds. These predicted signs are skew outside $o(n^2)$ pairs. The six-cycle argument of [residual diamonds §9](residual-diamonds.md) applies directly to this dense graph, with $o(n^4)$ exceptional comparisons of disjoint edges and $o(n^3)$ exceptional comparisons of adjacent edges. The product of fifteen negative comparisons cannot be positive.

The positive lower bound in (14) is independent of the minimum density of $C$. Thus (13) follows by the finite sampling argument of [agreement cover §2](agreement-cover.md). In detail, suppose a positive density of columns have at least $\rho n$ rows of value $o(1)$ at a common tolerance. Approximate $L_S$ in mean absolute error by an average of a fixed number $d$ of its rectangles. The expected squared error is at most $1/d$. First fix a column error tolerance much smaller than $\rho$ times the lower bound in (14) at minimum row density $\rho$, then take $d$ sufficiently large. A positive density of the indicated columns have that small mean absolute error, and some positive fraction of them have the same approximating column (at most $2^d$ choices). Use these columns as $C$ and the small rows of one of them as $P$. The rectangle mean is at most the initial tolerance plus twice the column error divided by $\rho$, contradicting (14).

### 5.3. Completing (10)

Take the $l_n$ of (12). Suppose (10) fails. On a subsequence take dense $S$, a fixed vanishing sign after further extraction, and tolerances tending to zero such that apart from $o(n^3)$ exceptions the triangles at $b,s\in S$, $m\ge l_n$ split into two families, one with $Q_\tau=o(1)$ and the other with $1-Q_\tau=o(1)$ uniformly. This reduction uses the negligible mean negative part of $Q_\tau$ by [fibre descent (4)](../fibre-descent.md) and $Q_\tau\le2|A_b|/n$ with degree concentration. Indeed failure at tolerances $1/j$ permits a diagonal sequence with intermediate mass tending to zero.

On the first family use (6) on $I_{bs}$ with the fixed vanishing sign. Only §2 is needed for this part. The condition $l_n/R_0\to\infty$ holds since $N=O(n^2)$. On the second family $W_\tau=1$ off $o(n^4)$ tests by the definition of $Q_\tau$. For $B$ as in §2 let
$$
          Z(a,b,c)=\mathbb E_p F(p,b) B(p,c)g(a,P_b p).
$$
For each $a,b$ we have $\sum_c Z(a,b,c)^2\le L^2$ by the operator bound. Then
$$
     n^{-3}\sum_\tau |Z(a,b,c)|\le L\sqrt{M/n}=o(1)
$$
by Cauchy–Schwarz against $m$ and [octahedron diamonds (6)](octahedron-diamonds.md). Thus on the second family we have (6) with $A_b$ in place of $I_{bs}$, using the whole set to make the weight independent of $s$.

Use the slow cutoff of §4 for these two pairings together. At each $b,s$ the two families give separate rectangles, with row sets $I_{bs}$ and $A_b$ respectively. After the replacement of $Rg$ by $R^2$, restrict both to $I_{bs}$. The exceptional $o(n^3)$ triangles are harmless since each column of $R$ has normalized norm at most one. Hence
$$
                      \mathbb E_{p,c}L_S(p,c) R(p,c)^2=o(1).
$$
But $\|R\|_2^2=\langle R,g\rangle\ge\beta$ for a fixed $\beta>0$ along the subsequence. For every fixed $\theta>0$ this gives
$$
     \beta\le\Pr(L_S\le\theta)^{1/2}
                 +\theta^{-1/2}\big(\mathbb E L_S R^2\big)^{1/2},
$$
contradicting (13). This proves (10).

Under $N=o(n^3)$ the same proof works if (12) can be taken with $l_n/R_0\to\infty$ uniformly at each fixed minimum set density. This is an extra escape condition. The contradiction for the upper extreme alone needs only $M=o(n)$ and does not use a small path error.

## 6. First finite audit

[DATA] [check_common_outputs.py](check_common_outputs.py) checked 118 boards with 1,946 triangles, 436 repeated roots, 11,564 ordered mask comparisons (7,672 on different labels), 1,008 additional common inputs for different labels, 14,688 distinct-label fresh tests and 66 direct configuration counts. It also checked 9,144 bounded-list inequalities, 2,352 choices of stars and 26,730 restricted projection bounds. The four additional stress systems are partial cyclic tables of even order. The code counts the actual cut and comparison errors and uses a numerical Jacobi rotation routine. It does not check the asymptotic statements by enumeration.

[DATA] [check_column_cover.py](check_column_cover.py) also checked 2,052 localized comparison bounds, 8,553 score pairs with 5,346 off-diagonal, 342 covers and 10,201 grid points for the paired inequality. It retained 2,444 errors in the outer sets on the 114 finite boards.

## 7. A simultaneous multiplicity and common-output requirement

We strengthen (10). Continue to assume $N=O(n^2)$, $K_{\min}=o(1)$ and $\liminf\mathcal L_L(g)>0$ for some fixed $L$. Fix $\delta>0$. Allow **any two** sets $S\subseteq Y,\ C\subseteq Z$ with $|S|,|C|\ge\delta n$. Put
$$
 A=g1_C,\qquad
 \xi_C=\min\{\lambda_1(A)^2,\sqrt{D_4(A)D_4(g)}\},
 \qquad D_4(A)=\sum_j\sigma_j(A/n)^4,
$$
where $\lambda_1(A)=\sigma_1(A/n)$. Thus $0<\xi_C\le D_4(g)=o(1)$ by singular value contraction and cut discrepancy. Define $\mathcal T$ by $b,s\in S$, $c\in C$ and $m\ge l_n$ with $l_n$ from (12), and write $m_*$ for multiplicity within $\mathcal T$. For $\epsilon>0$ define a smaller list
$$
 \mathcal U=\{\tau\in\mathcal T:
            \epsilon\le Q_\tau\le1-\epsilon,\quad
                               \xi_C m_*\ge\epsilon\}.
$$
Let
$$
  h_{bsj}=\#\{a': C_b(a',s)=C_b(a',j),
                        \text{ both entries in }\mathcal U\}.
$$
There is a fixed $\epsilon>0$ so that for all large $n$ and all the indicated sets the following hold:
$$
 \begin{split}
      |\mathcal U|&\ge\epsilon n^3,\\
      \#\{(b,s,j)\in S^3:s\ne j,\quad
                   h_{bsj}\ge\epsilon n\}
                              &\ge\epsilon n^2/\xi_C.             \tag{15}
 \end{split}
$$
In fact the triples in the second line can be required to have $|I_{bs}\setminus I_{bj}|\ge\epsilon n$. The second condition is ordered. The common output need not be constant as the input varies. After interchanging the input parts there is a separate assertion with a restriction on $a$. The two assertions do not impose both endpoint restrictions on the same triangles.

### 7.1. Localizing to an outer column set

We give a sequential proof so that the thresholds are independent of the two sets. Suppose the conclusion fails and choose violating sets along a subsequence at tolerances tending to zero. Pass further to a fixed vanishing sign. We continue to write $S,C,\mathcal T$ for these choices. Extract the dyadic limits of §4 on this subsequence. Use (13) for this $S$.

With $I_{bs}$ as before consider for any family $\mathcal A\subseteq\mathcal T$ and matrix $B$ of §2 the pairing
$$
       \Pi(\mathcal A,B)=
             n^{-4}\sum_{\tau\in\mathcal A}\sum_{p\in I_{bs}}
                              B(p,c)g(a,P_b p).
$$
For each fixed $L'$ let $B_{L'}$ be the low part of $g$ up to $L'\sqrt n$. We claim that for some fixed dyadic $L'$ there is a positive lower bound for $\Pi(\mathcal T,B_{L'})$ along the extracted subsequence.

Indeed for any $L'$ the diamond comparison in [centre split (3)](../centre-split.md) permits replacing $g(a,P_b p)$ by $g(p,c)$ on $I_{bs}$ with uniform $o(1)$ error by the column norm bound and Cauchy–Schwarz. If there is no such positive lower bound, then one can take successive dyadic $L'\to\infty$ and a further sequence of orders such that $k(L')(L')^2/n=o(1)$ and the pairing has upper limit at most zero. This uses the convergence at each fixed cutoff established in §4. Write $R=B_{L'}$ on this sequence, $D=g-R$. The separated-rank replacement gives
$$
             \mathbb E_{p,c} 1_C(c)L_S(p,c)R(p,c)^2=o(1).
$$
But $n^{-1}\sum_p R(p,c)g(p,c)$ is $\|R\|_2^2+o_{L^1(c)}(1)$ by [one product §2 (4)](one-product.md) for $D$, subtracting from one. The total on $C$ with denominator $n$ is therefore at least $\delta\beta-o(1)$ with $\beta$ a fixed positive lower bound for $\mathcal L_L(g)$. The Cauchy–Schwarz argument after (13) contradicts this. This proves the claim without requiring a bound on the distribution of projected entries.

### 7.2. Removing the two extreme correlations

Fix that $L'$. On any subfamily with $Q=o(1)$ uniformly, the pairing tends to zero by §2 and the proof of (6), since $l_n/R_0\to\infty$. On a subfamily with $1-Q=o(1)$ one must be more careful at a fixed cutoff. The signed pairing on the entire $A_b$ tends to zero by §5.3, which by itself does not imply the same for $I_{bs}$. For a fixed dyadic cutoff write $e_{L',n}=L'\sqrt{k(L')/n}$. The rank replacement on the whole rectangle shows that the integral of $B_{L'}^2$ there is at most $e_{L',n}+o(1)$. Applying the replacement on $I_{bs}$ gives an upper bound $2e_{L',n}+o(1)$ on the pairing on that subset. In §7.1 we may and do require
$$
               \liminf_n\big(\Pi(\mathcal T,B_{L'})-2e_{L',n}\big)>0,
$$
since the same diagonal contradiction works for this expression by $e_{L',n}\to0$ in the iterated dyadic limit.

For the multiplicity constraint one has
$$
            n^{-3}\sum_{a,b,c:\ c\in C} Q(a,b,c)^2\le4\xi_C.     \tag{16}
$$
In fact in the matrix formula $(2/n)gP_b^\top A$ with $P_b$ now the zero-one matching matrix, apply the trace Cauchy–Schwarz estimate of [centre split (3a)](../centre-split.md) to the two distinct factors. Alternatively use the operator norm of $A$ against the Frobenius norm of $g$. Either gives the stated bound after summing over $b$. Thus on $\mathcal T$ with $\xi_C m_*\le u_n\to0$, the normalized squared sum of $Q$ is at most $4u_n$. Such a family has negligible pairing by the low-comparison argument, after discarding negligible mass. By the vanishing negative and upper excesses used in §5.3, for some sufficiently small fixed $\epsilon_0>0$ the family $\mathcal U$ at $\epsilon_0$ has pairing bounded below by a positive constant. Otherwise take a diagonal sequence with $\epsilon_0\downarrow0$, split the omissions into the three cases above, using the whole-set high comparison estimate once, and contradict the strengthened bound from §7.1. Each discarded occurrence costs at most one with denominator $n^3$.

### 7.3. Overlap and disagreement at the same labels

Decrease the pairing lower bound by a fixed small amount to keep only entries with $|I_{bs}|\ge\delta' n$ for fixed $\delta'>0$. This is allowed by the column norm bound. Cauchy–Schwarz against $1_{I_{bs}}$ gives a positive lower bound on the mean squared norm in (2) for this list and $B_{L'}$. We are **not** assuming a small path error on it. Section 2.1 needs no such assumption.

Use multiplicity $m_*$ in place of $m$ in §2.1, as the selected columns are all in $\mathcal T$. This produces a set of roots of total $m_*$ weight $\Omega(n^3)$ with a star of at least $\gamma m_*$ partners per root, each sharing at least $\gamma n$ inputs with the centre of its star. All these roots have $m_*\ge\epsilon_0/\xi_C$. We need many ordered pairs, rather than one star per root. At each retained root the sum of squares in §2.1 gives at least $\gamma m_*^2$ ordered pairs with that many inputs, by the threshold there. Both endpoints in each such pair are selected at the root.

For some fixed $\lambda>0$ a positive fraction of this supply, in the law with root weights proportional to $m_*$ and uniform **independent** endpoints within the root, has $|I_{bs}\setminus I_{bj}|\ge\lambda n$. Otherwise a sequence of positive-mass supplies of ordered pairs in that law has $|I_{bs}\setminus I_{bj}|=o(n)$ uniformly, with $|I_{bs}|\ge\delta'n$. Choose at each of a positive mass of roots one centre $s$ with $\Omega(m_*)$ partners satisfying that estimate. Then use §2.3 with $I=I_{bs}$ and these partners. The unilateral inclusion is enough, and $m_*\to\infty$ uniformly. This contradicts the fresh-symbol estimate at quadratic count. In fact the mass with this difference tending to zero is negligible for any such selection with the fixed lower bound on the first occupied set.

It follows that there are $\Omega(n^3/\xi_C)$ ordered records of root and pair of distinct labels with both stated properties, since $m_*\ge\epsilon_0/\xi_C$. Each triple $b,s,j$ accounts for at most $n$ such records, by choice of the input at the root. This proves the second line of (15), and the pairing lower bound gives the first line. Decrease the final common constant $\epsilon$ as necessary. The list grows when the tolerance is decreased, so the positive estimates persist and contradict the original violating sequence.

In particular for each fixed integer $d\ge1$ the off-diagonal moment $\sum_{b,s,j:\ s\ne j}h_{bsj}^d$ is $\Omega(n^{d+2}/\xi_C)$. A lower bound on the first moment alone would not ensure any common inputs at a fixed positive linear scale.

**Further constraints.** [Shared output arrays](shared-output-arrays.md) takes any fixed number of labels at once. Its §4 packs the internal images and bounds the average comparison on the common input list.
