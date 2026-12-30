# A finite cut inequality and distortion of the binary word metric

[PROOF, provisional hand proof, 2026-12-29] The only asymptotic input is [binary six §12](binary-six.md). Unlike the six-cell conclusion, the inequality below charges every parity cut by a single set of nonnegative weights. It has a small extra term on individual vertices. Its general removal with a strict margin is open here. See [error walks §7](error-walks.md) and [ball transport §3](transport-balls.md) for removal under an ordinary rectangle count bound, including a fixed saving when that count has a fixed power saving.

## 1. Statement

Let $E\subset X\times Y\times Z$ be an order-$n$ partial Latin table with $|E|\ge\delta n^2$. Fix any $R\ge6$ and any $\alpha>0$. There exist $\eta,\gamma>0$ depending on $\delta,R,\alpha$ such that if $n$ is sufficiently large and $\min(C_X,C_Y,C_Z)\le\gamma n^3$, the following holds for any choice of distinguished part $X$. Set $L=100/\delta$. There is a probability $\lambda$ on **unordered distinct pairs** in $X$, and nonnegative weights $c_e$ on cells and $b_x$ on vertices in $X$, such that
$$
 \lambda_{ij}\le\alpha/n,\qquad c_e\le L/n^2,\qquad b_x\le L/n,
 \qquad \sum_e c_e+R\sum_x b_x\le 6-\eta .                       \tag{1}
$$
For every subset $S\subset X\sqcup Y\sqcup Z$ simultaneously,
$$
 \sum_{i<j}\lambda_{ij}1_{\{|S\cap\{i,j\}|=1\}}
           \ \le\ \sum_{e\in E}c_e1_{\{|S\cap e|\ {\rm odd}\}}
                        +\sum_{x\in X} b_x1_{\{x\in S\}}.           \tag{2}
$$
Here $i<j$ uses any order on $X$. Thus if the indicated finite linear feasibility test fails at arbitrarily large orders with margin tending to zero, a subcubic direction is impossible along that sequence. No efficiency claim is made for solving the test.

## 2. Proof

Suppose no constants work. Take a sequence with $\min C=o(n^3)$ and no solution at budget $6-\eta_n$ with $\eta_n\downarrow0$. One may fix the distinguished part by permutation. For large $n$ the set of capped probabilities is nonempty. Over all choices in (1), the vectors of left minus right sides of (2) form a compact convex set disjoint from the nonpositive orthant. Strict separation gives nonnegative weights $w_S$ of sum one for which **every** admissible choice gives strictly positive weighted difference. Equivalently, take the nearest two points and normalize their nonzero displacement from the orthant. Its coordinates are nonnegative by the projection onto that orthant. The supporting inequality follows by taking a first derivative along segments in the compact convex set.

Give a vertex $v$ the bit string $(1_{\{v\in S\}})_S$ with normalized Hamming weights $w_S$. Let $d_{ij}$ be the distances within $X$, $a_e$ the weights of the binary cell sums and $z_x$ the individual $X$ weights. Write $D$ for the minimum of $\sum\lambda_{ij}d_{ij}$ over the capped probabilities. Separation gives
$$
             D>\max_{c,b}\left(\sum c_e a_e+\sum b_x z_x\right)
                    \ \ge\ 0 .
$$
Put $\epsilon=D/(6-\eta_n)>0$. Fewer than $\lceil (6-\eta_n)n^2/L\rceil$ cells have $a_e>\epsilon$, since otherwise those cells alone can absorb the entire budget. Likewise fewer than $\lceil (6-\eta_n)n/(RL)\rceil$ vertices have $z_x>R\epsilon$. Discard these cells and vertices. At most $n$ cells were incident to any discarded vertex, so at least $\delta n^2/2$ cells remain.

Fewer than $\lceil n/\alpha\rceil$ unordered pairs have $d_{ij}<D$ by the definition of the capped minimum. Keep the $X$ vertices of remaining degree at least $\delta n/4$. There are at least $\delta n/4$ of them. On this set the graph of bad pairs has a linear independent set. Indeed in a random ordering the vertices preceding all their neighbours have expected count $\sum_i(1+\deg i)^{-1}$, linear by Cauchy. Restrict to these independent vertices. A positive density remains with internal separation $D=(6-o(1))\epsilon$, and all their labels lie in one ball of radius $R\epsilon$. The box hypothesis survives restriction, contradicting [binary six §12](binary-six.md) with the original order and unused vertices allowed. This proves (1)–(2).

## 3. Averaging over translations

Let $G=\mathbb F_2^{X\sqcup Y\sqcup Z}$ and denote its basis by $\mathbf e_v$. Put $r_e=\sum_{v\in e}\mathbf e_v$. For every map $F:G\to L^p$ with real functions and $1\le p\le2$, write
$$
                D_F(u)=\mathbb E_g\|F(g+u)-F(g)\|_p^p .
$$
The same weights as in (1) give
$$
  \sum_{i<j}\lambda_{ij} D_F(\mathbf e_i+\mathbf e_j)
       \le \sum_{e\in E} c_e D_F(r_e)+\sum_{x\in X} b_x D_F(\mathbf e_x).
                                                                    \tag{3}
$$
No linearity, injectivity or translation invariance of $F$ is required.

Here is a direct proof. For a complex-valued function $f$ on $G$, expansion in the orthonormal signs $\chi_S(g)=(-1)^{\sum_{v\in S}g_v}$ gives
$$
 \mathbb E_g|f(g+u)-f(g)|^2
             =4\sum_S |\widehat f(S)|^2 1_{\{\chi_S(u)=-1\}}.
$$
This proves (3) for scalar squared distances. For real scalar differences and $p<2$, use
$$
   |v-w|^p=c_p\int_0^\infty
        |\exp(itv)-\exp(itw)|^2\,\frac{dt}{t^{1+p}} .
$$
Indeed at unit difference the integral is finite and positive by the bounds $t^2,4$ on the numerator. Normalize there and scale the variable. Apply the squared comparison to these phase functions and integrate. Finally apply the scalar result pointwise to the real-valued functions representing $F$ and integrate again. All summands on the two sides are nonnegative, with finite lists.

## 4. A conditional obstruction at the critical radius

Suppose every box with $X$ entries is an intercalate. In particular this holds on a table avoiding all four-sets on at most seven vertices. Use the word metric on $G$ with basis cost one and each cell-vector cost $1/6$. By [binary six §9](binary-six.md), distinct $X$ basis vectors are at distance at least one. Normalize any bi-Lipschitz embedding into $L^p$ to be noncontractive, and write $D$ for its Lipschitz constant. With $R=36$ in (1), inequality (3) implies
$$
       1\le D^p\big(6^{-p}\sum c_e+\sum b_x\big)
           \le D^p(6-\eta)6^{-p},\qquad
       D\ge \frac{6}{(6-\eta)^{1/p}} .                            \tag{4}
$$
The same $\eta>0$ works throughout $1\le p\le2$. Thus in particular the metric cannot embed isometrically into $L^1$, with a uniform gap at fixed density. Even for a map defined only by comparisons of these three kinds of displacements, their averaged lengths must satisfy (3). For $L^1$ this is a strict obstruction at a radius where an arbitrary invariant metric always exists on a hypothetical BES-free host.

This deduction uses the **whole** binary group and averaged displacements. A map specified only on the original three vertex sets need not have such an extension. We have no upper embedding bound contradicting (4). The vertex term in (2) can be given arbitrarily small total weight by taking $R$ large first, but the strict saving $\eta$ may then also shrink.

[DATA] [Checks](code/check_codex_binary_prices.py) verify 3,048 displacement identities for scalar absolute and squared differences by finite sign sums, using level sets in the absolute case. They also verify 654 cap comparisons with rational costs. These do not independently certify the existence of the separating weights or estimate $\eta$.
