# Odd paths in the labels adjacent to a single bad label

[PROOF, provisional hand proof] This is a different consequence of the operator identities used in [comparison components](comparison-components.md). Only **one** neighbourhood of a label graph occurs in the conclusion. In particular there is no intersection of four neighbourhoods in its hypothesis.

## 1. Statement

Let $E\subset X\times Y\times Z$ be a partial Latin square of order $n$ in the half regime, with $N=O(n^2)$ four-edge sets on at most seven vertices. Use the three cut and angle conclusions of [half cap §7](half-cap.md). For $i\in Y$ let $P_i:A_i\to B_i$ be the matching $X\to Z$ and $T_i$ its inverse. Use $F,G,H$ for the projections on $XY,XZ,YZ$, and $g=2G-1$. Take a symmetric simple graph $D$ on $Y$ with
$$
     \mathbb E_{i,j}D(i,j)K_3(i,j)=o(1)                             \tag{1}
$$
where $K_3$ is the unsigned reversal statistic of [comparison components (2)](comparison-components.md). Write $D_i$ for the neighbours of $i$. For $S\subseteq Y$ let $M_S$ be the $XZ$ indicator of the cells with label in $S$. Use probability normalization for kernel multiplication and $\mathbb E$ on each full part. Write $M_S^{[r]}$ for the length-$r$ alternating walk kernel, using the transpose for steps from $Z$. The starting side will be clear from the arguments.

For every fixed odd $r\ge1$ we have
$$
     \boxed{\quad \mathbb E_{i,p} F(p,i)
                M_{D_i}^{[r]}(p,P_i p)=o(1).\quad}               \tag{2}
$$
Indicators also impose definedness. Equivalently, of the ordered even cycles of length $r+1$ in the row-symbol projection, only $o(n^{r+1})$ have the label of their closing edge adjacent in $D$ to **every** other label. Repetitions are permitted. At $r=1$ the quantity is identically zero by the loop convention. Even at $r=3$ there is no condition on the other three pairs of labels.

We can work throughout with a fixed positive minimum nonzero degree in units of $n$. Otherwise, on a putative positive cycle mass, peel vertices of degree below $\delta n$. Each prescribed incident pair of labels at distinct slots of a cycle of length at least four has at most $n^{r-1}$ lifts. Indeed the two prescribed edges form a forest on the formal vertices. Choose the root of each component, including isolated vertices, and follow the prescribed matchings. The loss is at most $2r\delta$ in density. Fix $\delta$ small enough to preserve positive mass.

## 2. A path forces an ordinary repetition

Consider all actual rectangles
$$
 \begin{array}{c|cc}
     &i&l\\ \hline
   a&t&u\\
   p&w&v
 \end{array}                                                       \tag{3}
$$
with both labels nonisolated. Set $S_{il}=D_i\cap D_l$. Let $q(t,u,w,v)$ count **all** rectangles with this ordered array of entries, without imposing any label condition. The order of the bottom entries in (3) matters. For any fixed even $m\ge2$,
$$
  \lim_{\epsilon\downarrow0}\limsup_n
    n^{-4}\sum_{(3):\,q(t,u,w,v)\le\epsilon n}
                  M_{S_{il}}^{[m]}(t,w)=0 .                       \tag{4}
$$
The path in (4) starts on the symbol side.

Use $X_y=g(y,\cdot), Z_z=g(\cdot,z)$ and the two signed substitutions $V_i,W_i$ of [power mask removal §§4–5](power-mask-removal.md). For fixed $i,l$ put $A=W_l V_i$ and $B=V_l W_i$. By (10) of that note,
$$
                     B Z_t\simeq Z_u,\qquad B Z_w\simeq Z_v
$$
on the two real rows of (3). On any actual $(y,k,z)$ with $k\in S_{il}$ we have
$$
            B Z_z\simeq V_k A X_y,\qquad A X_y\simeq W_k B Z_z.   \tag{5}
$$
The first is [comparison components (10)](comparison-components.md). For the second use $X_y\simeq W_k Z_z$, swap $V_i W_k$ at $Z_z$, then $W_l V_k$ at $W_i Z_z\simeq h(i,z) X_{\Psi_i z}$. Both minus signs cancel. These are mean $L^1$ statements in the full law of $i,l,k,y$ or $i,l,k,z$ before restrictions.

Follow the path from $t$ to $w$ with consecutive labels $k_1,\ldots,k_m$. Starting with $Z_u$ apply $W_{k_1},V_{k_2},\ldots,W_{k_{m-1}},V_{k_m}$ in that order. The resulting sign vector $Y$ depends only on the word and $u$. By (5)
$$
       \|Y-Z_v\|_1=o_{L^1}(1)                                      \tag{6}
$$
in units $n^{m+3}$ on rectangles equipped with paths, corresponding to $n^4$ times the path denominator $n^{m-1}$. Indeed $t,i,l$ and the $m$ path letters determine every entry, since $a=T_i t$ and $p=T_i w$. Any path vertex can replace $t$ by following real partial inverses. Thus for each application we can drop restrictions to the full product of the current vertex and the letters $i,l,k_1,\ldots,k_m$. The two real rows for the start and end have the same bound using $a$ or $p$ instead of the vertex. Fixed earlier or later substitutions on the error terms preserve negligible mean by the uniform integrability in power mask removal §5. No map is being assumed to be a permutation.

Here is the packing argument for (6). Discard symbols $v$ with atypical $G$-column degree, and those whose total double-positive cost exceeds $C n$, with $C$ large fixed. The number discarded is $o(n)+O(n/C)$ by the quadratic hypothesis and the angle charge in [comparison components §6](comparison-components.md). Each costs at most $n^3$ rectangles in the normalized path sum, by choosing $i,l,a$ and recovering $p$. For **any** sign vector $Y$ on $X$ at most $O_C(1)$ surviving $v$ satisfy $\|Y-Z_v\|_1\le 1/100$. Indeed any pair of these has at most $n/100$ differing positions. For a symbol $v$ use the labels $k$ at which $T_k v$ exists, a list of size at least $.49n$. For a pair of distinct symbols sharing more than $.05n$ labels, both crosses are occupied at more than $.03n$ common labels by injectivity and the distance bound. This graph has degree at most $C/.03$ on survivors. An independent set of size $b$ satisfies $.49^2\le 1/b+.05$ by the second moment of the label loads, proving the bound.

Fix $t,u,k_1,\ldots,k_m$. These determine $w,Y$. On the good alternatives the packing leaves $O_C(1)$ choices for $v$, and each admits at most $\epsilon n$ rectangles in (4). There are at most $n^{m+2}$ choices of the fixed indices. With (6) the normalized upper bound is therefore $O_C(\epsilon)+O(1/C)+o(1)$. Send $\epsilon$ to zero and then $C$ to infinity. This proves (4).

## 3. Excluding a high vertical angle

For an angle formed by two actual edges meeting in one part, its first load is the number of representations of the outer triple of its unique completed loose triangle, taken as zero at exceptional angles, as in [octahedron angles §1](ramsey/octahedron-angles.md). Two ingredients are used.

* On angles with common row and label pair in $D$, the first load divided by $n$ stays away from zero in probability, with full $n^3$ denominator. This is [triangle overlays §1](triangle-overlays.md) by (1) and the quadratic bound.
* For every fixed $\epsilon,\gamma>0$, only $o(n^4)$ actual rectangles have $q\ge\epsilon n$ and first load at least $\gamma n$ at **any given vertical angle**, by [octahedron angles (1)](ramsey/octahedron-angles.md) after reindexing. Indeed (1) there excludes high angles with $n^5$ denominator on ordered pairs of copies. Every such rectangle gives at least $\epsilon n$ pairs. The reindexing uses the same four entries, with the two sets of matching indices from the two copies.

On (3) impose
$$
                   j=M_t p\in S_{il},                             \tag{7}
$$
where $M_t p$ denotes only in this label lookup the unique label of $(p,t)$. We then have the triangle $(a,i,t),(p,j,t),(p,i,w)$. The angle at $p$ on $j,i$ and the vertical angle at $i$ on $a,p$ have the same first load apart from $o(n^4)$ exceptions by the three flips. The triangle is keyed by $p,i,j$ and $l$ is free, so the first ingredient applies. Now (4) and the second ingredient give
$$
          n^{-4}\sum_{(3),(7)}M_{S_{il}}^{[m]}(t,w)=o(1)
                  \qquad(m\ge2\text{ fixed even}).               \tag{8}
$$
First take fixed thresholds and then let them decrease. In particular this implication did not charge a rare angle by dividing its error by a small path density.

## 4. A common neighbour can start the path

Fix odd $r\ge3$. First we show that
$$
     \mathbb E_{i,l,p}F(p,i)F(p,l) M_{S_{il}}^{[r]}(p,P_i p)
                                                  =o(1).          \tag{9}
$$
Suppose the left side stays positive. We may mark a positive fraction of triples $i,l,p$ where both edges exist, $|S_{il}|\ge c n$ and the path value is at least $c$, for a fixed $c>0$. Indeed the first step of the path has at most $|S_{il}|$ choices.

At a positive fraction of all quadruples $i,l,p,j$ we have that mark and
$$
       j\in S_{il},\qquad (p,j,t)\in E,\qquad
                   H(i,t)=1,\qquad F(T_i t,l)=1 .                 \tag{10}
$$
First insert $F(p,j)=1$ by the cut of $F$ at each $i,l$ against the marked $p$ and $S_{il}$. Impose $H(i,t)=1$ by [moving glue §§1,3](ramsey/moving-glue.md) at fixed $l$ with position $(p,j)\mapsto t=P_jp$ and test $i$. The triple mark uses $p,i$, the condition $D(i,j)$ uses $i,j$, and $D(l,j)$ is a position restriction. Now freeze $i$ and use the restricted partial Latin table $(p,j)\mapsto T_i P_jp$ with test $l$. The triple mark uses $p,l$, and $D(l,j)$ uses $j,l$. The previous activation is included in definedness, and $D(i,j)$ is a position restriction. This inserts the last test. Each fixed-parameter use passes to the average by selecting a contrary fibre if the implication fails. This is the only use of moving glue.

For fixed $i,l$ write $M=M_{S_{il}}$, $w_p=P_i p$, and use the matrices on $X\times Z$
$$
 \begin{split}
   A(p,t)&=1_{\{\text{marked and (10) holds with this }t\}},\\
   B(p,z)&=1_{\{\text{marked}\}} M(p,z) M^{[r-1]}(z,w_p).
 \end{split}
$$
Here $j$ in $A$ is recovered from $p,t$. Both matrices are bounded by $M$. The mean of $A$ over $i,l,p,t$ is positive, and each marked row of $B$ has mean at least $c$. Thus
$$
 \begin{aligned}
  0&<\liminf\mathbb E_{i,l,t,z}
                    \big(\mathbb E_p A(p,t)B(p,z)\big)^2\\
   &\le \liminf\mathbb E_{i,l,p,t} A(p,t)M^{[r+1]}(t,w_p).
 \end{aligned}                                                    \tag{11}
$$
Indeed expand with a second $p'$ and bound its two factors by $M(p',t)M(p',z)$. The resulting path starts at $t$, goes through $p',z$, and continues to $w_p$. The actual rectangle uses $a=T_i t$ and $p$, with the other column $l$, and satisfies (7). Its $i,l,p,t$ are recovered. This contradicts (8). Simply prefixing the single edge $(p,j,t)$ to each walk would lose a factor $n$. The extra row in (11) avoids this loss.

## 5. Removing the second label on any graph

This step uses only the cut of $F$, Latin uniqueness and bounded graph regularity. Suppose (2) fails by a fixed amount $\delta_0>0$ for $r\ge3$. Count paths with their closing edge $i$, starting at $p$ and using ordered labels $\mathbf k=(k_1,\ldots,k_r)$ all in $D_i$. Give each path mass $n^{-(r+1)}$.

* The joint law of $(p,\mathbf k)$ is bounded by the uniform law. The start and word determine the path, including its endpoint $w$, which determines $i$ together with $p$.
* For every $h$, the marginal of $(i,k_h)$ is bounded by the uniform law, by the two-edge forest count of §1. These assertions also hold after any restriction.

On a further subsequence take $0\le P\le1$ with $D-P=o_\square(1)$ and $P$ approximable in mean absolute error to any fixed precision by step kernels of bounded complexity. For instance use the nested partitions and convergent cut limit of [pair projections §2](pair-projections.md), with $P$ the grid averages of the limit in the original coordinates.

For every fixed $\zeta>0$,
$$
            \mathbb E_{i,k}D(i,k)1_{\{P(i,k)<\zeta\}}
                            \le 2\zeta+o(1).                     \tag{12}
$$
Majorize the indicator by a continuous cutoff supported on $[0,2\zeta]$ relative to $[0,1]$. It has bounded-complexity step approximations at every fixed accuracy, so cut permits replacing $D$ by $P$ against it. By the second marginal above, for $\zeta$ sufficiently small we retain mass at least $\delta_0/2$ with all $P(i,k_h)\ge\zeta$.

Choose a finite row partition $\mathcal C$ with
$$
 \mathbb E_{i,k}\mathbb E_{l\in C(i)}|P(l,k)-P(i,k)|
                             <\delta_0\zeta/(100r).
$$
Use the row classes of a sufficiently good step approximation and the triangle inequality. Here $C(i)$ is the class containing $i$. Pass to limits of class proportions and discard classes of limiting mass zero, losing $o(1)$. The same pair marginals and Markov's inequality leave positive mass of paths on which at least half the $l$ in $C(i)$ satisfy $P(l,k_h)\ge\zeta/2$ for all $h$. Indeed the mean over paths of the fraction violating some test is at most $2r/\zeta$ times the last displayed error.

For each remaining class $C$, in absolute mean on **free** $p,\mathbf k$,
$$
 \mathbb E_{l\in C} F(p,l)\prod_h D(l,k_h)
                 =\tfrac12\mathbb E_{l\in C}\prod_h P(l,k_h)+o_{L^1}(1).
                                                                    \tag{13}
$$
First use the $F$ cut at fixed word. In each subsequent replacement fix all letters but the replaced one and use the cut of $D-P$. The class proportions have fixed positive limits. The first path marginal transfers all these errors to our retained paths, even with the choice of class made from the closing edge. Thus adjoining a uniform $l$ gives positive mass with $F(p,l)=1$ and all $k_h\in D_l$. The resulting normalized count is bounded by (9), a contradiction. This proves (2).

The proof never asserts that the closing label is independent of the full word. Step approximation is applied to the auxiliary label, with the original tests $D(i,k_h)$ left unchanged.

## 6. Matched blocks, with the original label crossing

Here is a consequence of (2) involving no lengths or thresholds. Put $d_i=|D_i|/n$. Fix $\delta>0$. Except for $o(n)$ labels with $d_i\ge\delta$, there are partitions of $X$ and $Z$ into corresponding classes $X_c^i,Z_c^i$ such that
$$
 \begin{gathered}
  2\le b_i\le\lfloor1/\delta\rfloor,\quad
  |X_c^i|/n=|Z_c^i|/n+o(1)\ge d_i-o(1),\\
  \sum_{c\ne e}\int_{X_c^i\times Z_e^i} M_{D_i}=o(1),\qquad
  n^{-1}\sum_c|\{p\in X_c^i\cap A_i:P_i p\in Z_c^i\}|=o(1).
 \end{gathered}                                                     \tag{14}
$$
Integrals use the ambient probability normalization. The errors can be taken uniform over retained labels. In particular every positive fraction of such labels needs at least two blocks, including when the label sets vary without a finite cover.

Here and below the following elementary cut-limit facts will be useful. For matrices with entries of absolute value at most a fixed bound, vanishing cut norm implies vanishing operator norm in probability normalization. One can truncate both unit test vectors at height $L$, losing $O(1/L)$ by their $L^1$ tails, and use layer cake on the bounded parts. For a limiting measurable bipartite kernel $W$ with constant positive degrees $c$ on both sides and $0\le W\le1/2$, split its sides into corresponding classes with no off-diagonal mass. Any such class of positive measure has matching masses on the two sides by the degrees and common mass at least $2c$. Thus a partition maximizing the number of positive classes is finite. For $T=W/c$ viewed as a probability operator from the second side to the first, the eigenvalue-one space of $T^*T$ consists precisely of the functions constant on these second-side classes. In fact equality in contraction means $f(z)=Tf(x)$ for $W$-almost every edge, by the conditional variance identity. A level cut would split a class further if its function were not constant. Conversely each class indicator has equality. All singular values of $T$ below one are bounded away from one by compactness.

To prove (14), a contrary positive mass would permit choosing a sequence of labels with a fixed failure tolerance, $|A_i|/n\to1/2$, $d_i\to d\ge\delta$, and vanishing individual expression in (2) for every fixed odd $r\ge3$ by a slow diagonal. Complete the matching $P_i$ to any bijection and use it to identify $Z$ with $X$ for this paragraph. Take a simultaneous cut limit $W$ of $M_{D_i}$, keeping $A_i$ as a unary mark on the common space. Use the same ordering for both sides, by refining the same partition on witnessing row and column sets. The unary mark converges in $L^1$ to an indicator $1_A$, as it is in the first partition. The two degrees converge in $L^1$ to $c=d/2$ by the cuts of $F,H$. Since $M_{D_i}\le G$, the cut of $G$ gives $W\le1/2$ by testing rectangles and then grid averages.

For every fixed $h\ge1$, the marked diagonal trace passes to the limit:
$$
               \operatorname{tr}\big(1_A T(T^*T)^h\big)=0,\qquad
                        T=W/c .                                  \tag{15}
$$
Here $1_A$ acts by multiplication. In the finite step model before taking limits the trace with the unscaled kernel is exactly the individual mean in (2) at length $2h+1$. In telescoping a kernel change use its operator norm tending to zero and the Hilbert–Schmidt norms of two remaining factors. For the unary change combine it with its adjacent bounded kernel to get Hilbert–Schmidt norm $o(1)$ and use one other Hilbert–Schmidt factor. This is why a trace at length one is unnecessary.

As $h\to\infty$, $T(T^*T)^h$ converges in trace norm to the kernel
$$
                 \sum_c \frac{1_{X_c}\otimes1_{Z_c}}{\mu(X_c)}
$$
of the maximal partition just described. This follows by summability of the squares of the singular values and dominated convergence of the powers. Thus $\mu(A\cap X_c\cap Z_c)=0$ for every class under the chosen identification. There must be at least two classes. Pull back these finitely many sets by rounding to unions of grid cells with $o(1)$ symmetric difference. The cut convergence gives the first error in (14) and the marked overlap gives the second. The size lower bound follows from $2c=d$. This contradicts the fixed failure tolerance. Applying the assertion first at every fixed tolerance proves the uniform version by diagonalization.

## 7. A dichotomy at the global one-quarter endpoint

Let $D$ satisfy (1) with density tending to $1/4$. The same applies to the threshold graph for any putative equality in [pair cycles (2)](pair-cycles.md). By [universal switching §7](universal-switching.md) and [pair cycles (1)](pair-cycles.md), after deleting $o(n^2)$ edges we have a partition $I,J$ of limiting proportions $1/2,1/2$, all edges crossing, and $D-1/2$ cut-small on $I\times J$. Indeed the ordered crossing capacity is at most $|I||J|+o(n^2)$ and equality forces the two proportions. A negative cut deviation on that rectangle is bounded using its three complementary rectangles. In particular almost every vertex has $d_i=1/4+o(1)$.

Take cut limits $W_J,W_I$ of $M_J,M_I$ with common orderings. Both have degrees $1/4$, both lie in $[0,1/2]$, and $W_I+W_J=1/2$. After extraction one of the following holds.

1. There are common balanced binary partitions of $X,Z$ such that, up to $o(n^2)$ exceptions, the edges with labels in $J$ are within corresponding blocks and the edges with labels in $I$ go between blocks.
2. Both limits have just one component. For almost every $i\in I$ there are balanced signs $c_i(x),e_i(z)$ (means $o(1)$) satisfying
$$
 \begin{aligned}
           c_i(x)e_i(z)&=2D(i,k)-1 &&((x,k,z)\in E,\ k\in J),\\
           c_i(p)e_i(P_i p)&=-1 &&(p\in A_i).
 \end{aligned}                                                    \tag{16}
$$
The errors are $o(n^2)$ and $o(n)$ respectively for all retained $i$. There is the reverse representation for $j\in J$ on all the $I$ edges. In particular for every fixed even cycle length $l\ge4$, on the $l$-cycles of the $J$ shadow with labels $k_1,\ldots,k_l$,
$$
             \prod_{a=1}^l(2D(i,k_a)-1)=1                         \tag{17}
$$
except for $o(n^{l+1})$ choices including $i$. The reverse identity also holds. This is a joint restriction on the two sides even though the graph need not be close in $L^1$ to a bounded partition.

If either kernel has two or more components, the size bound in §6 forces two components of mass $1/2$ each. It attains the upper cap $1/2$ on the two diagonal blocks by its degrees, and the other kernel is the complementary pair of blocks. This gives case 1 after choosing the labelling.

Suppose now that $W_J$ has a single component and use (14) for $i\in I$. We claim that every corresponding pair of classes $U_i,V_i$ from (14) projects weakly to a common constant in the coordinates of the cut limit, on every typical convergent subsequence. Here is the full selection argument. For every fixed bounded test function $u$ on the symbol limit space, pulled back by grid averaging, one has
$$
   \mathbb E_{i\in I}
       \big\|(M_{D_i}-M_J/2)u\big\|_1=o(1).                       \tag{18}
$$
Indeed at fixed $x$ use the cross cut estimate on $D-1/2$ with column test $F(x,k)u(P_k x)$ on $J$. This bound is uniform for each prescribed $u$. Its transpose follows at fixed $z$. Take a countable dense collection of bounded tests on the two sides and a slow diagonal, excluding $o(n)$ indices so both approximations hold for every fixed test along any retained sequence. 

Choose any retained sequence, any of its classes and a subsequence giving weak $L^2$ limits $a,b$ of $1_{U_i},1_{V_i}$. These exist by boundedness, or by diagonal extraction on the same tests. The two class sizes have a common limit $\mu\ge1/4$. On the real edges of $D_i$ the indicators agree in mean. Testing against each fixed row or symbol test, using degrees $1/8+o_{L^1}(1)$, (18) on the **fixed** test and operator convergence, gives
$$
                     a=4W_J b,\qquad b=4W_J^* a .
$$
Thus $a=b=\mu$ by the one-component assertion in §6. By compactness, the full $M_J$ mass on $U_i\times V_i$ tends to $\mu^2/4$, while its $M_{D_i}$ mass tends to $\mu/8$. Consequently $\mu\ge1/2$. There are at least two classes, so there are exactly two of equal limiting mass, and equality holds in both block comparisons. Cases with different numbers of classes or a fixed positive error would yield a contrary subsequence of this argument. Taking the two class signs now gives (16), including the cross condition from (14). Repeat on $I$ for the reverse conclusion. The errors in (17) are negligible since a specified actual edge has at most $n^{l-2}$ extensions at each slot of the cycle.

This dichotomy does not exclude either structure. In particular a binary quotient can separate all fixed odd paths even with a nonempty collection of neighbouring matchings.

## 8. The size of the factors in the second case

Still in case 2, fix any $h\ge1$. For almost all tuples of $h$ indices $i_1,\ldots,i_h$ in $I$, form the three binary strings of length $h$ supplied by (16) on $X,J,Z$. The strings on the labels are $(2D(i_a,k)-1)_a$. The label frequencies are $2^{-h}+o(1)$ in $J$ by the cut of $D-1/2$ applied to each fixed pattern in absolute mean over tuples. At all but $o(n)$ rows the incident $J$-labels have the same relative frequencies by the cut of $F$, and dually at symbols by $H$. Consequently the strings on both $X,Z$ are equidistributed as well. Indeed at each typical row the string on the opposite endpoint is the fixed row string times the label string up to $o(n)$ exceptions in mean. Then use the constant symbol degrees, and reverse roles for rows. The pair of row and symbol strings on a uniform actual $J$ edge therefore tends to the independent uniform law. This yields arbitrarily large fixed binary additions on the **labelled quotient** of this subtable. It does not give any small complete Latin subsquare on actual vertices.

There is an upper restriction in the other direction. Use the approximate abelian labelling theorem [metric, Theorem thm:metric](ramsey/metric.tex) of the parallel local draft. For each of the three parts $X,J,Z$ of the $J$ subtable, put the entire vector of signs indexed by $I$ on its vertices, ignoring the $o(n)$ excluded $i$. Use normalized Hamming distance. For **every** fixed $\xi>0$, any subset with pairwise distances at least $\xi$ on any one of these parts has size $o(n)$. Otherwise keep cells meeting such a subset of positive density. The degrees on each part are asymptotically positive in measure by the cuts. By (16) the mean error in the multiplicative identity on these cells tends to zero, so a positive-density subtable has uniformly vanishing error. Use the exponent-two group of sign strings with metric divided by $\xi$, and the theorem at binary dimension one with a single colour. Unused vertices can be padded using extra separated coordinates in an enlarged binary group. The result gives $\Omega(n^3)$ intercalates, contradicting $N=O(n^2)$. The same conclusions hold for the $I$ subtable.

In particular, at every fixed accuracy a maximal separated set gives an $o(n)$-size cover of the neighbourhood profiles on either side. By choosing the accuracy slowly, the cross sign matrix admits a rank-$o(n)$ approximation of vanishing normalized squared error, by replacing rows by centres. No bounded rank suffices by its vanishing cut norm and unit entry moduli. These are simultaneous restrictions at the global endpoint.

## 9. A uniform gap and classes of growing size

Here is a further restriction in case 2. Write $q_i(k)=2D(i,k)-1$ on $I\times J$. There are a fixed $\alpha>0$ and errors $\epsilon_n\to0$ such that, after deleting $o(n)$ indices of $I$, any two remaining rows have normalized Hamming distance over $J$ either at most $\epsilon_n$ or at least $\alpha$. The analogous statement holds for columns. More generally the same dichotomy holds for the distance from $+1$ of a product of any fixed number of the remaining rows, allowing repetitions. The gap is independent of that number, and the vanishing errors can depend on it.

To prove this take a product $q$ of $h$ rows and the corresponding products $C,E'$ of the signs in (16). Put $\lambda=\mathbb E_{k\in J} q(k)$. On the two probability spaces,
$$
        \|4M_J E'-\lambda C\|_2+
        \|4M_J^* C-\lambda E'\|_2=o_h(1).                         \tag{19}
$$
In the first term use (16) and then sum $F(x,k)q(k)$ over $k\in J$ at each $x$. Its mean with full denominator is $\lambda/4$ up to $o(1)$ in $L^1$ over $x$ by the cut of $F$, uniformly for every such $q$. Boundedness gives the $L^2$ conclusion. Use $H$ for the second term. Only the uniform error for retained indices in (16) is needed here.

Let $\theta<1$ be the norm of $4W_J$ on the complement of the constants, available by connectedness as in §6. The block operator having $4W_J$ and its adjoint off the diagonal has just one dimension at eigenvalue one, generated by the common constant pair. Its spectrum elsewhere is bounded above by $\theta$. It differs in operator norm by $o(1)$ from the step operator in (19). If $\lambda>(1+\theta)/2$, project (19) off that one-dimensional space. The pair $(C,E')$ has distance $o_h(1)$ from a common constant pair by the gap. It has squared norm two, so the common constant can be taken to be a sign. Projecting on the same line then gives $\lambda=1-o_h(1)$. This proves the asserted dichotomy with $\alpha=(1-\theta)/4$ on this side. For the other side use $W_I$ and decrease $\alpha$ if necessary.

For $h=2$ the small-distance relation is transitive for large $n$, by the triangle inequality and $2\epsilon_n<\alpha$. The resulting classes on $I$ have diameter $o(1)$, pairwise separation at least $\alpha$ and maximum size $o(n)$ by the cut of $D-1/2$. Indeed a positive-size class would correlate with a fixed representative on a positive fraction of the rows. There are $o(n)$ classes by applying the metric consequence of §8 to one representative of each class, using the reverse sign representation of the $I$ subtable. Thus apart from a further $o(n)$ vertices all classes can be required to have sizes tending uniformly to infinity. The same holds on $J$. Taking block averages of the sign matrix on these two partitions loses $o(1)$ in normalized $L^1$ by the two within-class diameter bounds and the triangle inequality. Rounding each average to the nearest sign still costs $o(1)$.

For example, (17) in reverse gives a further uniqueness property. At all but $o(n^4)$ ordered rectangles of the $I$ subtable, the class of any three labels determines the class of the fourth, for each fixed ordering of the slots. Indeed omit cells with deleted labels and rectangles for which the row product is not within a slowly vanishing distance of $+1$ by (17) and averaging. Two retained rectangles sharing three classes would have fourth profiles at distance $o(1)$, hence in the same class. This concerns the label **classes** only. The argument does not bound the number of fourth labels within one class by a constant.

## 10. Checks and scope

[DATA] [Finite checks](code/check_codex_neighbour_paths.py), seed 1157283. On 30 small partial Latin tables the raw expansions for $r=3,5$ gave 58,301 closed paths, 55,116 with repeated labels, 3,271 pair loads and 99,714 choices including the auxiliary label. The prefix comparison (11) was checked 1,620 times, with 698 positive cases. Its raw-count version has the factor $n^{r-2}$ for dropping the second suffix. A first version of the script omitted this factor in converting the probability inequality and failed. The corrected test includes it. There were 9,167 reverse swap chains, 23,879 propagation chains retaining endpoint errors and 16,134 output-count budgets.

As a sign check, with $x,k,i$ in a binary vector space of even dimension and $B$ the alternating symplectic form, let $z=x+k$ and take $c_i(x)=(-1)^{B(i,x)}$, $e_i(z)=-(-1)^{B(i,z)}$. Their product on a $k$ edge is $-(-1)^{B(i,k)}$, symmetric in $i,k$ and negative at $k=i$. There were 266,304 checks and 3,000 rectangle parities. The calculation illustrates why the algebraic identities by themselves do not give a contradiction. This full addition table violates the few-configuration hypothesis.

The cut limits, the large multiplicity exclusion for angles and the use of the approximate labelling theorem are hand deductions. Neither case of §7 has been excluded in general. No conclusion for the two centre signs separately, or strict bound below half for the host density, is claimed.
