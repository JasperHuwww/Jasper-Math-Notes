# One prescribed pivot by tracking matching loads

[PROOF, provisional hand proof] The positive excess estimate of
[one shadow splits](one-shadow-splits.md) had linear height in the
reciprocal error. Here the height is quadratic in its logarithm on
comparable sides. Only a **single** orientation is used, at arbitrary
ambient density. A short matching enters a weighted square with its
actual length in the denominator. This works by removing arms, on
both sides of that square, on which the relative matching load
increases too fast.

## 1. Statement

Let $T$ be a nonempty partial Latin table on $X,Y,Z$ of sizes $a,b,c$
and $n=\max(a,b,c)$. Let $F$ be the indicator of its $XY$ projection,
and $P_z$ the partial matching from rows to columns at $z$. Count
$$
 Q=\sum_z\sum_{x,x'\in\operatorname{dom} P_z}
                     F(x,P_zx')F(x',P_zx),
 \qquad v=\frac{a^2 b}{Q}.
$$
Repetitions are included. Thus $1\le v\le a^2 b/|T|$. Use binary
iterated logarithms stopped at one, and put
$$
 h=\left(\log^* v-\log^*\max(K,n/a,n/b)\right)_+,\qquad K\ge1.
$$
For any partition of $X$ into at most $K$ classes, let
$$
 H=\sum_R\frac{|R|}a\mathbb E_y
                     (\mathbb E_{x\in R}F(x,y)-1/2)_+.
$$
When $b\ge n/5$ there are absolute positive constants $C,c_0$ such that
$$
 \boxed{\quad H\le C\exp(-c_0\sqrt h).\quad}                        \tag{1}
$$
In that range this bounds the excess against any $[0,1]$ mask with
at most $K$ distinct rows. For $K=2$ this includes every rectangle.
For the global density one may use the stronger form
$$
 \boxed{\quad \log^*v\le
 \log^*\max(n/a,n/b)+O\big(1+\log(1/D)
                              (\log(n/b)+\log(1/D))\big),\quad}    \tag{2}
$$
when $D=|T|/(ab)-1/2>0$. Thus for a thin row set with $b$ comparable
to $n$, the aspect ratio enters (2) only in the initial height.
The conclusion is on actual matched squares. At most $ab$ come
from repetitions, and each set of four distinct entries on at most
seven letters accounts for at most twelve ordered pairs.

## 2. A phase with the row and column sets held fixed

Write $a,b$ for the current sizes, keep $n$ fixed as an upper bound,
and allow $Q$ to be an upper bound from the original table. Restrict
only to subrectangles, always keeping all their actual entries.
Write $d=1/2+D$ for the current mean, $D>0$.

For a partition of the current rows into $m$ classes let $r=|R|$,
$A_{Rz}=R\cap\operatorname{dom}P_z$ in the current table and
$\lambda_{Rz}=|A_{Rz}|/r$. Its load potential is
$$
 \mathcal L=\frac1{ab}\sum_{R,z} r\lambda_{Rz}\log\lambda_{Rz},
 \qquad -\log(n/b)-1\le\mathcal L\le 0 .                           \tag{3}
$$
Use natural logarithms and $0\log0=0$. Pad the labels to $n$ and
apply Jensen at mean $db/n$ to get the lower bound. On a refinement
write $\lambda'_{xz}$ for the new load at the class of $x$.
If a fraction $B$ in units of $ab$ of actual entries satisfy
$\lambda'_{xz}>2\lambda_{Rz}$, then
$$
                    \mathcal L'-\mathcal L\ge(\log 2-1/2) B.        \tag{4}
$$
Indeed subtract the tangent at each old positive load. The remainder
at $t>2s$ is $t\log(t/s)-t+s\ge t(\log2-1/2)$. On a new class of
size $k$ and load $t$ there are exactly $kt$ actual entries at that
label. Old zero loads stay zero.

Take $\tau=1/64$ and a refinement with new column means
$p'(x,y)$ at **individual** columns satisfying
$$
 \|F-p'\|_\square\le \xi=\frac{D\tau^2 ab}{128m^2 n^2},
 \qquad m'\le m2^{1+\xi^{-2}}.                                     \tag{5}
$$
The cut norm is the largest absolute rectangle sum divided by $ab$.
Split by the row side of a violating rectangle until none remains.
Each split increases the normalized squared norm of the means by
at least $\xi^2$ by orthogonal projection. It suffices to do this
once per step, with accuracy determined by the old class count.

## 3. The length-weighted square

Assume
$$
                       \frac{Qmn}{\tau^2 a^2 b^2}\le D/64.          \tag{6}
$$
If $B<1/16$, then
$$
                        \mathbb E_{x,y}(p'(x,y)-d)_+>D/16.         \tag{7}
$$
To prove it discard classes with $r<\tau a/m$ and matchings with
$\lambda=\lambda_{Rz}<\tau b/n$. Each deletion costs at most $\tau ab$
actual entries. In the rest keep just those rows of $A_{Rz}$ with
$\lambda'_{xz}\le2\lambda$. Call this list $U$, and write $C=P_z U$.
It is a union of intersections of $A_{Rz}$ with whole new classes.
Define the following two sums over the retained lists:
$$
 L=\frac1{ab}\sum_{R,z}\frac{|U|^2}{r\lambda},\qquad
 J=\frac1{ab}\sum_{R,z}\frac{\sum_{U\times C} F}{r\lambda}.
$$
Then $L\ge d-2(2\tau+B)\ge5/16$ by $t^2/s\ge2t-s$.
The two orders of an arm pair give
$$
                    2J\le L+\frac{Qmn}{\tau^2 a^2 b^2}.            \tag{8}
$$
This uses the *same* list $U$ on both arms. The reciprocal of its
original length is bounded by $mn/(\tau^2 ab)$.

In $J$ replace $F$ by $p'$ at cost at most
$\xi m^2 n^2/(\tau^2 ab)=D/128$ by (5), one rectangle for each list.
On a new class $R'\subset R$ the number of rows in $U$ is at most
$2\lambda |R'|$. For each $y\in Y$ there are at most $r$ labels
with $y\in C$, by uniqueness on $XY$. Consequently
$$
           J\ge dL-2\mathbb E_{x,y}(d-p')_+-D/128.                 \tag{9}
$$
In particular the error in using the constant $d$ has no remaining
factor $1/\lambda$. Combine (6),(8),(9), use $\mathbb E p'=d$,
and obtain (7), with room to spare.

## 4. A restart

Begin each phase with one class. Unless (6) fails, after at most
$$
            2+\left\lceil 16(1+\log(n/b))/(\log2-1/2)\right\rceil
$$
steps (7) holds, by (3)–(4). The new classes of size below
$Da/(64m')$ can account for at most $D/64$ of the mean in (7).
Choose one remaining new class with mean positive deviation above
$D/32$, and take just its columns with mean above $d$. For the new
sizes $a',b'=\beta b$ and excess $D'$ we have
$$
   a'\ge Da/(64m'),\qquad
   D'\ge D(1+1/(32\beta)),\qquad
   D' (b'/n)^{1/64}\ge (33/32)D(b/n)^{1/64}.                       \tag{10}
$$
For the last inequality the function
$\beta^{1/64}(1+1/(32\beta))$ is decreasing on $(0,1]$.
In particular the number of restarts is $O(\log(1/D_{\rm in}))$,
by the middle inequality alone. The total column loss satisfies
$b\ge b_{\rm in}(2D_{\rm in})^{64}$ throughout. Using just a
separate polynomial lower bound on each $\beta$ would cost another
logarithm in (2).

## 5. Height and the initial mask

To see the height accounting directly, until the first failure of
(6) keep an upper bound $s\ge 100$ on $m,n/a,n/b,1/D$. We can start
at the maximum of these quantities and $100$. After a refinement
and its possible restart $2^{s^{100}}$ suffices by (5),(10), since
$\beta\ge D/16$. This increases $\log^*s$ by an absolute constant
(use $s^{100}\le 2^{2^s}$). At failure, with $a_0,b_0$ the initial
sizes, $a_0^2b_0/Q$ is at most
$$
                 \frac{64}{\tau^2D}
                  (a_0/a)^2(b_0/b)(n/b)m .
$$
Thus its iterated logarithm exceeds that of $s$ by at most a
constant. Failure must occur since $D\le1/2$ and (10) would
otherwise continue. The step bound in §4 and the bound on total
column loss give (2).

For $H>0$ discard initial classes of size below $Ha/(4K)$, losing
at most $H/4$ in the original mean. On some remaining class take
the columns with mean above $1/2$. They have relative size at
least $H/2$ and give excess at least $H/2$. Apply (2) there with the
original count as an upper bound. The factor lost in $v$ is at
most $32K^2/H^3$. For comparable initial columns this immediately
gives (1). For arbitrary initial $b$, the same argument gives
$$
 h\ll 1+\log(2/H)\big(\log(n/b)+\log(2/H)\big).                     \tag{11}
$$
