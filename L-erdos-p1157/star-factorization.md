# A star colouring at order sixteen and the full-colour case

[PROOF, provisional hand proof] This revisits [the star questions and old searches](attack-log.md) §§12.1–3, 7, 15. The result at order sixteen is unconditional and requires no search or classification. The classification below has an extra hypothesis on one colour. No priority claim is made.

## 1. Two tests and the counting bound

A proper colouring of $K_{n,n}$ is a star edge-colouring if every pair of colours induces paths of length at most three, allowing isolated vertices. Equivalently, whenever two edges meet, at most one of them has its colour present at the far endpoint of the other edge. Two such presences produce an alternating four-edge path or cycle, and these are all failures by taking the middle two edges.

In two distinct rows with $k$ common colours, the $k$ positions of the common colours in the first row and the $k$ in the second row must be disjoint as sets of column indices. Hence $k\le\lfloor n/2\rfloor$. For $q$ colours with sizes $d_i$ we have
$$
 \frac{n^4}{q}\ \le\ \sum_i d_i^2
 \ \le\ n^2+n(n-1)\lfloor n/2\rfloor.                          \tag{1}
$$
This gives $q\ge 2n-1$ for even $n$ and $q\ge 2n$ for odd $n>1$. In the latter case the real lower bound is $2n^3/(n^2+1)>2n-1$.

## 2. A signed factorization

Let $X$ have even size $n$. Take $n-1$ perfect matchings of the complete graph on $X$ partitioning its edges. Denote the mate involutions by $M_d$ and give each matching a function $b_d:X\to\mathbb F_2$. Write $\Delta_d b(x)=b(x)+b(M_dx)$. Suppose
$$
 \Delta_d b_d=1,\qquad
 \Delta_d b_e+\Delta_e b_d=1\quad(d\ne e).                     \tag{2}
$$
On the square with rows and columns both indexed by $X$, put a common colour $*$ on the diagonal and put $(d,b_d(x))$ on $(x,M_dx)$. This is proper. At a row $x$ the colour of the $e$-edge occurs at the column $M_dx$ precisely when $\Delta_d b_e(x)=1$, since the two ends of each $e$-edge have opposite bits. Thus exactly one presence holds for $d\ne e$. The same holds at a column by reversing all bits under transposition. When one edge is diagonal its colour is present and the other is absent across it. This proves the star property.

## 3. The two coordinate systems

Use $V=\mathbb F_2^3$, with binary vectors encoded as integers $0,\ldots,7$, and the permutation
$$
                   \alpha=(0,1,7,2,5,6,3,4)
$$
in image-list notation. Its sole required property is
$$
       (x+y)\cdot(\alpha(x)+\alpha(y))=1 \qquad(x\ne y).          \tag{3}
$$
Here is a short check. For input difference $d=1,\ldots,7$ the four output differences on its unordered pairs have sets
$$
 \{1,5,3,7\},\ \{7,3,6,2\},\ \{2,6,1,5\},\
 \{5,7,4,6\},\ \{6,4,3,1\},\ \{3,5,2,4\},\ \{4,2,1,7\}.
$$
Each entry has odd dot product with its corresponding $d$.

On $X=V\times\mathbb F_2$ use two types of matching:
$$
\begin{array}{c|c|c}
\text{index}&\text{mate of }(x,i)&\text{bit at }(x,i)\\\hline
 A_d,\ d\ne0 &(x+d,i)&\alpha(x)\cdot d+i\\
 B_w,\ w\in V &(Y_w x,i+1)&x\cdot w+i\,1_{w=0}
\end{array}
\qquad Y_w x=\alpha^{-1}(\alpha(x)+w).                         \tag{4}
$$
The first type partitions the pairs within a half, the second the pairs across halves. For two distinct nonzero $d,e$ the sum of the two differences in (2) is
$$
 (\alpha(x+d)+\alpha(x))\cdot e+
 (\alpha(x+e)+\alpha(x))\cdot d=1.
$$
This follows by adding (3) on the three pairs of $x,x+d,x+e$. The same argument for $\alpha^{-1}$ gives the test between distinct nonzero $B$ indices. The test with $B_0$ and $B_w$, $w\ne0$, is $0+1=1$. The single-index identities follow from (3) or the toggle of $i$ for $B_0$. Finally the mixed test is
$$
            d\cdot w + (w\cdot d+1)=1.
$$
By (1) and §2 this proves
$$
                  \boxed{\chi'_{\rm star}(K_{16,16})=31}.        \tag{5}
$$
It resolves the 31-colour search left open in §12.7 of the local log. The diagonal together with any opposite pair of off-diagonal cells gives a non-rainbow four-cycle. The third BES test from §12.1 therefore fails.

The direct template with (3) stops here. Subtract the image at zero so $\alpha(0)=0$. On nonzero vectors the matrix with entries $x\cdot\alpha(y)$ sums with its transpose to $J+I$ over $\mathbb F_2$. In dimension $r$ the left side has rank at most $2r$, while $J+I$ on $2^r-1$ points has rank $2^r-2$. Thus $r\le3$.

## 4. Necessity with a full colour

Suppose a star colouring with $2n-1$ colours has a colour $*$ of size $n$. Permute its matching to the diagonal. For another colour $c$, let $R_c,C_c$ denote its row and column sets. They are disjoint after this identification. Otherwise the two $c$-edges at a common index and its diagonal extend using another diagonal to a forbidden path or cycle. Thus $d_c\le n/2$. Counting off-diagonal cells forces equality for every $c$, with $R_c,C_c$ complementary. The right inequality in (1) is then equality. Every two rows and every two columns have exactly $n/2$ common colours, and the two position sets in §1 partition the indices. Every pair of incident edges has exactly one presence.

Let $a_c(x)=1$ on $R_c$ and $-1$ elsewhere for $c\ne *$. For three distinct indices put
$$
                  T(x,y,z)=a_{c(y,z)}(x),
$$
where $c(y,z)$ is the colour at $(y,z)$. Exactly one presence at column $z$ makes $T$ skew in $x,y$. The row test and complementarity make it skew in $x,z$. Hence $T$ is alternating. In particular $a_{c(y,z)}=-a_{c(z,y)}$ on all indices, including the two endpoints by disjointness. No two colours have identical sign columns. Indeed they would occur at the same column with both corresponding rows containing both colours. Consequently the non-diagonal colours pair uniquely into opposites and reversal exchanges each pair. The unordered edges of each pair form a perfect matching. Taking $b_d$ to distinguish the two colours gives (2) by the presence test of §2.

Adjoin a column of ones indexed by $0$ to the $n-1$ sign columns $(-1)^{b_d}$. The resulting matrix $H$ is Hadamard. Two rows agree in $n/2-1$ nonconstant columns by their number of common colours other than $*$. This is also the two-sign version of the odd rectangle condition on the symmetric Latin table $L(x,M_dx)=d$, $L(x,x)=0$. On both the row-label and column-label projections use the same $H$. At each fixed vertex the odd rectangle test is exactly (2), including the colour $0$ with constant sign. No signing on the row-column projection is asserted.

## 5. A small exhaustive check under the full-colour hypothesis

Normalize at a vertex $0$, choosing signs so $H(0,d)=1$, and name the matchings by their mates of $0$. The nonzero square of $H$ has diagonal $-1$ and is skew off the diagonal by (2). Its positive entries give a tournament on $m=n-1$ vertices with outdegree $(m-1)/2$ and $(m-3)/4$ common outneighbours per distinct pair, by Hadamard orthogonality. Order two has just one tournament vertex.

The [finite check](code/check_codex_star_factorization.py) generates these tournaments by adding one row at a time. At each step the unprocessed vertices are partitioned by all their signs at previous rows. Choose the next vertex from the first class. It suffices to try each possible number of outneighbours in every class, putting them first within the class. Relabelling inside classes preserves all prior data. Check all degree and earlier-row intersection counts as each row is finished.

For each $y\ne0$ enumerate permutations $p(x)=L(y,x)$ with $p(0)=y$, $p(y)=0$. Require for $x,z\ne y$, $x\ne z$,
$$
 H(x,p(x))=-H(y,p(x)),\qquad
 H(x,p(z))H(y,p(z))=-H(z,p(x))H(y,p(x)).
$$
The first test is applied also when there is no such $z$. The second is (2) at $y$. Require symmetry when joining the independent lists of permutations. These tests are exhaustive by §4.

| $n$ | generated cores | accepted tables | associative tables |
|---:|---:|---:|---:|
| 2 | 1 | 1 | 1 |
| 4 | 1 | 1 | 1 |
| 8 | 1 | 2 | 2 |
| 12 | 2 | 0 | 0 |
| 16 | 38 | 19 | 0 |

Counts use the stated branching and can include isomorphic copies. The last column tests associativity of the normalized operation with unit $0$. In particular the 23-colour case at order 12 with a full colour is excluded. The search does not decide the remaining case at that order. Separately, the code checks (4) directly as a colouring using all 465 unordered pairs of colours. Over these pairs the components have lengths $0,1,3$ with respective counts $3360,1920,1920$. The proof of (5) is independent of these checks.
