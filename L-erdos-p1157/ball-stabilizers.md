# An additive gap and the stabilizers of a ball

[PROOF, provisional hand proof using the earlier local group criterion] The twofold gap in [polynomial tolerance §5](polynomial-tolerance.md) can be replaced by an **additive** gap, provided the test extends to a larger power and a packing bound holds there. For a fine chart of limiting relative density $\delta$, the resulting sufficient tolerance is of order $\delta/(1+\log(1/\delta))^2$. The group may be noncommutative.

## 1. A finite alternative

Let $D$ be a symmetric set containing $1$ in a group with bi-invariant metric. Write $\|x\|=\operatorname{dist}(x,1)$, fix $k\ge1$, and let $W=D^{5k}$. Choose an integer $m\ge1$, $L=2^m$, and a width $a>0$. At least one of the following holds.

* $W^{3m}$ contains $L$ elements of norm at most $2La$ with all mutual distances greater than $a$.
* There is a symmetric $K\subset W$ containing every element of $W$ of norm at most $a$, contained in the ball of radius $2La$, with these two properties:
$$
 \begin{split}
  u,v\in K,\quad uv\in W&\ \Longrightarrow\ uv\in K,\\
  u\in K,\quad b\in W,\quad b^{-1}ub\in W
                       &\ \Longrightarrow\ b^{-1}ub\in K.        \tag{1}
 \end{split}
$$

Test the $L$ intervals
$$
          (t,t+a],\qquad t=(2j+1)a,\quad 0\le j<L .
$$
If all contain norms in $W^{3m}$, choose one witness from each. The differences of norms already give the required strict separation. Otherwise use an empty interval and put $\chi(x)=1_{\|x\|\le t}$. For $0\le l\le 3m-1$ put
$$
    K_l=\{g\in W:\ \chi(xg)=\chi(x)\text{ for every }x\in W^l\}.
                                                                    \tag{2}
$$
Here $W^0=\{1\}$. These sets decrease, $K_0$ is the part of $W$ in the ball, and every $g\in W$ with $\|g\|\le a$ belongs to all of them. Indeed the points $x,xg$ in such a comparison belong to $W^{3m}$ and a crossing requires distance strictly greater than $a$.

If $K_l=K_{l+2}$ for some $l=3j$, $0\le j<m$, take $K=K_l$. For inversion use the test at $xu^{-1}$ for $u$, and for products apply the two tests at $x$ and $xu$. For conjugation use
$$
              \chi(xb^{-1}ub)=\chi(bxb^{-1}u)
                      =\chi(bxb^{-1})=\chi(x) .
$$
The extreme identities use bi-invariance. The middle test needs at most $l+2$ factors. This proves (1).

In the remaining case take
$$
        g_j\in K_{3j}\setminus K_{3j+2},\qquad
        x_j\in W^{3j+2},\qquad \chi(x_j g_j)\ne\chi(x_j)
                                   \qquad(0\le j<m).
$$
Use all ordered subproducts $g_0^{e_0}\cdots g_{m-1}^{e_{m-1}}$ for bits $e_j$. Every such product lies in the ball of radius $t$, since just before factor $j$ the current product belongs to $W^j$ and its test value is still $\chi(1)$. For different bit strings cancel their common prefix through the position **before** the first difference $j$. Multiply both suffixes on the left by $x_j$. Immediately after position $j$ the two values of $\chi$ disagree. At every later index $i>j$ the accumulated word before its factor has length at most
$$
                    3j+2+(i-j)\le3i.
$$
Thus the disagreement persists. The two final tested words have length at most $3m$ and are at distance greater than $a$. By left invariance so are the original subproducts. This proves the alternative.

The norm of a subproduct is controlled by its own tests at earlier prefixes. Using just the triangle inequality here would cost another factor of $m$ in the final tolerance. The empty interval need have no multiplicative width.

## 2. A discrete local group in the second case

Take the classes of $D^k$ under $x\sim y$ if $x^{-1}y\in K$. All equivalence checks use products belonging to $W$. Inversion is well-defined by symmetry and conjugation. Define
$$
     [x][y]=[z]\quad\Longleftrightarrow\quad (xy)^{-1}z\in K
                              \qquad(x,y,z\in D^k).               \tag{3}
$$
If $x'=xu$ is another representative, replacing $x$ inserts $y^{-1}u^{-1}y$ on the left of the error. This lies in $K$ by (1), with ambient length at most $4k$. The product after insertion has length at most $3k$ after cancellation. Replacing $y$ or $z$ is even simpler. Two possible answers have difference in $K$ by (1) at length $2k$. In particular (3) is a partial function of the two classes. Identity and inverse products always exist.

For the two bracketings of $x,y,z$ let $[p]=[x][y]$ and $[q]=[p][z]$ if defined. Then
$$
         (xyz)^{-1}q
             =z^{-1}\big((xy)^{-1}p\big)z\cdot (pz)^{-1}q\in K .
$$
The conjugated factor has length at most $5k$ and the final product at most $4k$. For the other bracketing with representatives $p',q'$ use
$$
         (xyz)^{-1}q'=((yz)^{-1}p')\cdot (xp')^{-1}q'\in K .
$$
The two answers have difference in $K$ whenever both exist. This proves the required local associativity. The discrete symmetric local group and its well-defined products are in the sense used in [local discretization §4](local-discretization.md). In particular $[D^2]$ has well-defined products through length $\lfloor k/2\rfloor$ by taking the classes of literal products on every subinterval.

The class relation need not agree with distance at most $t$. It identifies every pair at distance at most $a$, and each class has diameter at most $2La$. These are the only two metric properties needed below.

## 3. Application to fine product charts

Use the notation of [chart expansion §1](chart-expansion.md). The three coordinate lists are individually one-separated. The metric table $M_q$ consists of all $(x,i,z)$ satisfying $\operatorname{dist}(X_x Z_z,Y_i)\le q$, and $A_\epsilon=E\cap M_\epsilon$ consists of real cells. Set
$$
 \begin{gathered}
     k=400,\quad m\ge1,\quad L=2^m,\quad p=15km=6000m,\\
     w=1000p^2\epsilon,\quad a=2w,\quad
          R=(4L+1)w,\qquad
               0<\epsilon\le \frac{1}{80000\,L p^2}.              \tag{4}
 \end{gathered}
$$
Thus $R\le1/16$. For fixed parameters and $N=O(n^2)$ we claim that uniformly in every three-part box $P$,
$$
                     L|A_\epsilon\cap P|
                       \le |M_R\cap P|+o(n^2).                    \tag{5}
$$
The bound also holds when $N<n^2\exp(c\sqrt{\log n})$ for a sufficiently small absolute $c>0$ as in polynomial tolerance §5.

Here are the changes in that proof. Extract the normalized row set $R_0$ from any positive-density mark of $A_\epsilon$ using polynomial tolerance §2, and put $B=R_0\cup R_0^{-1}\cup\{1\}$. Every $B^j$ through $2p+1$ has a cover by $O(n)$ balls of radius $48j\epsilon$. For **any** $T\subset R_0$ of size at least a fixed positive multiple of $n$ apply §1 with $D=T^{-1}T$. The second case gives a local group by §2. In it $[D^2]$ has well-defined products through length 200, every $[D^j]$ for $j\le400$ has $O(n)$ elements by the covers and $2\cdot48(2p+1)\epsilon\le a$, and $|[D]|\ge|T|$ since $2La<1$. As in polynomial tolerance §5 a maximal family of disjoint translates of $[D]$ inside $[D^5]$ with translating elements in $[D^4]$ has bounded size and covers $[D^4]$ by the corresponding translates of $[D^2]$.

Use all original symbols to retain a positive-density mark on $T$ as in that same section. The lists of row, symbol and label representatives in $D,D,D^2$ have separation at least $1-6\epsilon>2La$ and on every remaining cell their product error is at most $6\epsilon\le a$. Therefore (3) gives an exact embedding into the local group. [Local discretization §§5–8](local-discretization.md) now gives the lower bound on $N$ via [Breuillard–Green–Tao, Theorem 2.10](https://arxiv.org/pdf/1110.5008#page=13) and translate boards. Thus along a contrary subsequence only the first case of §1 is possible. In particular for every such $T$, $D^p$ has $L$ shifts of norms at most $2La$, mutually separated by distances greater than $2w$. The conclusion is uniform for a fixed positive lower bound on $|T|/n$, by the same subsequence argument.

For the averaging step take the one-separated auxiliary lists $L_0,Z',Y'$ of chart expansion §2 with its covers (4) at length $2p$, radii $48(2p+1)\epsilon$ and $146\epsilon$. For $0\le q\le 4\epsilon$ write $F_q(l)=\Pr_{z\in Z'}(\operatorname{dist}(lz,Y')\le q)$. By its empirical comparison (6), at each fixed $\zeta>0$ one may choose $T$ of size $\gg_\zeta n$ such that
$$
             \mathbb E_{l\in L_0}
                    (F_q(l)-F_w(lu))_+\le\zeta
                             \qquad (u\in D^p).
$$
Indeed $4\epsilon+p(4\cdot48(2p+1)+292)\epsilon\le w$. Apply this to the $L$ shifts. At each $l,z$ the shifted successes within $w$ are mutually exclusive. Their target labels would otherwise be within $2R<1$, hence equal, violating strict separation of the shifts. All successes give unshifted hits at $R$. Summing the deficits and taking $\zeta$ down after the order tends to infinity gives
$$
              \mathbb E_{l\in L_0}
                       (L F_q(l)-F_R(l))_+=o(1).                  \tag{6}
$$
This uses only the first sampling argument of chart expansion. No commutation of different multipliers is needed. The return to the box in chart expansion §3 applies verbatim with factor $L$ and upper radius $R$, proving (5). In particular one keeps rows with positive linear excess first and only then extracts $R_0$. An ambient-density bound for the box alone would not give the relative version.

## 4. Consequences

For fixed $\delta>0$ take $m$ least with $2^m>1/\delta$. A chart of relative density at least $\delta$ on any rectangle between two parts with side sizes bounded below in units of $n$ satisfies
$$
               N\ge n^2\exp(c\sqrt{\log n})
$$
for all sufficiently large $n$ under (4). The enlarged table is partial Latin, which bounds its count in that rectangle by the product of the side sizes. One can count the four-cell sets within the restricted actual chart by using it as $E$ in the argument. By permuting the equation this applies in every orientation. The threshold order may depend on the fixed parameters.

At quadratic count with the order limit taken first the relative chart density at precision $1/b$ is
$$
                           O((1+\log b)^2/b).                      \tag{7}
$$
Indeed take $m$ maximal subject to $80000\cdot 2^m(6000m)^2\le b$. The next value fails this inequality and $m=O(\log b)$. The free-group collision budget of chart expansion §4 can be taken to be
$$
         b_3=80000\cdot 2^m(6000m)^2,\quad
              m=\min\{j:2^j>2/\delta\},
$$
of order $(1+\log(1/\delta))^2/\delta$. That argument gives at least $\delta|U||V|/(2b_3)$ disjoint witnesses on a rectangle of relative density at least $\delta$. The row-quotient energy expansion of chart expansion §5 follows from (6) at radii $\epsilon$ and $4\epsilon$ with factor $L$ and upper radius $R$.

[OPEN] This improves the power in [successive shifts](successive-shifts.md), though the earlier constants can give stronger bounds for individual parameters. The density supplied by Gowers–Long 1.9 can still tend to zero much faster than (7). No uniform assertion is made for growing $b$ with $n$, nor does a match of the enlarged metric table have to be an actual cell.

## 5. Checks

[DATA] [Finite checks](code/check_codex_ball_stabilizers.py) include 1,000 radii, 173,740 radial pairs, 174,251 first-difference tests with 33,842 noncommuting prefixes, 32,832 representative tests and 17,280 bracketing pairs. In the strict-chain family each coordinate first changes the test at a prescribed depth. In the stable example the original ball is not closed under multiplication and the smaller kernel is noncentral. These tests concern the elementary steps, not the structural theorem invoked in §3.
