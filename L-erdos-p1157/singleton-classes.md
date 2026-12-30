# A finite Steiner system forced by equality of the covering bound

[PROOF, provisional hand proof for independent audit] Continue under the equality hypothesis of [ambiguity cost §7](ambiguity-cost.md). Thus the density tends to $1/2$, the witness ratio $N/n^2$ tends to $b\in(0,1/8)$, and the log filling count in that construction per $n^2$ tends to $\Psi(b)$. We write
$$
      0<r=(3-\sqrt{9-64b})/4<1/2,\qquad
      \lambda=\frac{r}{1-r}.
$$
The paired regions $X_1,Y_1,Z_1$ have sizes $(r+o(1))n$. Write $X_0,Y_0,Z_0$ for the remaining regions, discarding $o(n)$ exceptions in each part. In this note suppose
$$
                               r<1/13.                              \tag{1}
$$

## 1. Conclusions

There must be an integer $q=(1-r)/r$ and a Steiner triple system on $q$ points. In particular $q\equiv1,3\pmod6$. The three singleton regions each split into $q$ classes of $(r+o(1))n$ vertices indexed by these points. Each class consists of whole four-point orbits.

* Between distinct classes in any two parts, almost all blocks are checkerboards. Within equal classes almost all blocks are constant, with the constant-one blocks cut-close to density one half there.
* Almost every true cell with three singleton vertices has distinct class indices forming a block of the Steiner system. In any one ordered block of distinct indices the actual restriction is within $o(n^2)$ deletions of the eight-cell lift of [checker lift §2](checker-lift.md). The base has order $(r/4+o(1))n$, is near-full and satisfies all three odd rectangle conditions.
* Almost every cell with one paired vertex uses the same class on the other two axes.

Thus at every fixed $b$ satisfying (1) with $q$ outside the indicated arithmetic set there is a **strict** improvement on the covering exponent $\Psi(b)$. This uses the subsequence argument in ambiguity cost §7. At all such positive budgets equality requires the near-full odd rectangle model even without taking $r$ to zero. There is no claim of sufficiency for any $q$.

## 2. Notation and error conventions

All indicators below use values zero and one. Use the four-point orbits from ambiguity cost §10, with the two independent bits for the two shadows as in checker lift (1). For $F$ on $X_0,Y_0$ write $U_F,W_F,D_F$ for the three block indicators of constant one, constant zero and checkerboard. Use analogous notation on the other two rectangles. We also view them as functions on individual vertices. The assignments on $o(n^2)$ exceptional pairs can be made arbitrarily at the orbit level. On $X_0,Y_0$ one has
$$
         \|2U_F-(1-D_F)\|_\square=o(1),\qquad
          \mathbb E_{Y_0}U_F(x,\cdot)=\lambda/2+o(1)                \tag{2}
$$
where the second estimate holds outside $o(n)$ rows and also for columns. For the first use the cut of $2F-1$ on unions of entire orbits. Its average on each orbit block is $U_F-W_F$, and this suffices for arbitrary subsets by averaging. For the second use the degree to $Z_1$ by the cut of $G$. Almost all of these incidences at singleton rows have singleton columns and the projection of type $001$ agrees with $U_F$ up to $o(n^2)$ pairs. The identical degree estimate holds for $W_F$ by (2). Thus the constant blocks in each typical row occupy $(r+o(1))n$ individual columns. We use (2) in all orientations.

All changes of a single bit within a four-point orbit are permutations. On a shadow with a paired opposite vertex, changing the incident bit complements its value up to $o(n^2)$ errors by ambiguity cost (8). Changing the other bit preserves the value up to the same error. Almost every actual cell passes all three flip tests with $o(n)$ failures by [half records §3](half-records.md). All these typicality estimates may be used at once. In particular the row errors may be assumed uniformly $o(n)$ off $o(n)$ vertices, and entire orbits touching these exceptions cost $o(n)$ vertices. A partially defined change of cell that changes a specified incident pair by a permutation has multiplicity at most one by the Latin property. We can therefore require typicality at any fixed number of such images.

## 3. Keeping the third vertex in its own orbit

For distinct singleton symbols from **different** four-point orbits, the total number of both-positive angles at a common row is $o(n^2)$. Indeed apart from that many witness incidences all witnesses are prescribed Pasches in the paired or mixed regions by ambiguity cost §§7–9. A prescribed Pasch using singleton symbols uses two in the same orbit. Each witness supplies boundedly many angles. In particular, discarding $o(n)$ first symbols, every comparison to a symbol in a different orbit has $o(n)$ such angles.

Write $B_z,C_z$ for the column and row neighbourhoods of a symbol. For the typical distinct-orbit comparisons it follows that
$$
               |C_{u}\cap C_{v}|\le |B_{u}\triangle B_{v}|+o(n).    \tag{3}
$$
At a common row one of the two images must miss the other column set, apart from the stated angles. Each miss charges a different member of the symmetric difference.

Take a typical actual cell $(x,y,z)$ of type $000$. Write $y'$ for the change of just the $H$ bit at $y$. Then $(x,y',z')$ is actual for some singleton $z'$ outside $o(n^2)$ initial exceptions, since $F$ is checkerboard at this position. Write $v$ for the change of just the $H$ bit at $z$ and $\bar v$ for the subsequent change of the $G$ bit. These have the same $H$ neighbourhood up to $o(n)$. We claim
$$
                    |B_{z'}\triangle B_v|\le(3r+o(1))n.           \tag{4}
$$
At each $t$ with $F(x,t)=1$ write $w$ for its actual symbol at $x$. Away from $o(n)$ exceptions the flips at $x$ give
$$
                H(t,z)=1-H(y,w),\qquad H(t,z')=1-H(y',w).
$$
The two right sides are opposite except when $w\in Z_0$ and $H$ is constant on its block with $y$, up to $o(n)$ more exceptions. Also $H(t,v)$ is opposite to $H(t,z)$ except when $t\in Y_0$ and $H$ is constant on its block with $z$, with the same error convention. Each exceptional constant-block set has size $(r+o(1))n$ before testing activity. Its intersection with $G_x$ in the first case or $F_x$ in the second has size $(r/2+o(1))n$ for almost every starting cell. Indeed for each fixed $y$ apply the cut bound of $G$ to the first set and sum over $y$. The pair $(x,y)$ determines the starting cell. For the second set use the pair $(x,z)$ and the cut of $F$. Thus the difference in (4) restricted to $F_x$ has size at most $(r+o(1))n$.

On $Y_0$ the difference indicator is independent of the $F$ bit apart from $o(n)$ errors. All blocks except $W_F$ at $x$ test at least half the copies of each $H$ bit. The uncovered $W_F$ has size $(r/2+o(1))n$. The untested part of $Y_1$ has size $(r/2+o(1))n$ by cut. Doubling the restricted count and adding both losses proves (4).

If $z'$ is outside the orbit of $z$, apply (3) to $z'$ against both $v,\bar v$. Their $C$ sets together cover all rows except for the constant-zero $G$ blocks and $o(n)$ errors, since on $X_1$ the bit change gives complementary answers. Thus
$$
  (1-r)n/2-o(n)\le |C_{z'}\cap C_v|+|C_{z'}\cap C_{\bar v}|
                      \le (6r+o(1))n ,
$$
contradicting (1). In the orbit of $z$ the $G$ checkerboard fixes the $G$ bit and $z'\ne z$, hence $z'=v$.

Apply this to all three simultaneous changes of incident bits on the cells of type $000$. As in checker lift §3, all but $o(n^2)$ of those cells lie on full eight-cell fibres. We may discard all the fibres meeting a witness through a type $000$ cell, still at cost $o(n^2)$ by ambiguity cost §7. Distinct retained fibres have distinct projections on each pair of orbits by the checkerboard rule. They form a partial Latin table on the sets of orbits.

## 4. Propagation and the index set

At a singleton row $x$ take two actual cells $(x,y,z)$ of type $000$ and $(x,b,t)$ of type $010$. We can change $y,z$ together to $y',v$ as in §3. Apply the two flips at $x$. They give
$$
                H(y,t)=1-H(b,z),\qquad H(y',t)=1-H(b,v).
$$
Since $b$ is paired, the right sides differ. The $Y_0,Z_0$ block at $y,t$ must be a checkerboard. All exceptions cost $o(n^3)$ angles. In particular the pair $b,z$ is used at most $n$ times, and the same holds at $y,t$. Given $x,y,t$ both remaining labels are determined.

In orbit notation this gives
$$
                  D_F(x,y)U_G(x,t)\le D_H(y,t)                   \tag{5}
$$
apart from $o(n^3)$ triples on the singleton parts. To see the passage to entire orbits, each orbit triple on the left has half its $x,y$ choices active and every $x,t$ choice active in the block models. Errors in the three models and in the cell types cost $o(n^3)$ triples. The same proof at $t$ gives the converse on $U_G$. Therefore
$$
                  \mathbb E U_G(x,t)|D_F(x,y)-D_H(y,t)|=o(1).
$$
For fixed $y$ the absolute difference is a sum of two rectangle indicators in $x,t$. By (2) we may replace $U_G$ by $(1-D_G)/2$. Write $C_F=1-D_F$ and likewise on the other parts. We have proved
$$
               \mathbb E C_G(x,t)|C_F(x,y)-C_H(y,t)|=o(1),        \tag{6}
$$
and both other orientations. Thus a random triangle of the three relations has probability $o(1)$ of having exactly two edges. Each relation has degrees $\lambda+o(1)$ in normalized units on both sides outside a vanishing fraction, by (2).

Here is the finite partition consequence of these last statements. Work on whole orbits with the original normalized measures on each part. Choose a typical orbit $x$ at which the two degrees are $\lambda+o(1)$ and the probability of exactly two edges is $o(1)$. Write $J,K$ for its neighbours in the other two parts. Then $C_H$ is almost full on $J\times K$ and almost empty on $J\times K^c$ and $J^c\times K$. For almost every row $x'$ the fractions $p,p'$ of its neighbours in $J,K$, with denominators $|J|,|K|$, satisfy
$$
                        p(1-p')+(1-p)p'=o(1)
$$
by (6) on $J\times K$. Hence they are either both near zero or both near one, by taking a slowly vanishing tolerance. The latter rows form a set $I$ of mass $\lambda+o(1)$ by averaging the degrees into $J$. Their connections outside $J,K$ have vanishing total mass by the degree bound. We have removed three matched classes of mass $\lambda+o(1)$ with all edges within and none leaving, up to $o(1)$ in the product measures.

Repeat on the remainder as long as it has positive limiting mass, always using the initial units for degrees. At each of these finitely many stages the remaining degrees are still $\lambda+o(1)$ on typical remaining vertices. A positive remainder of mass less than $\lambda$ is therefore impossible. This proves $\lambda=1/q$ with $q$ an integer, and the relations $C_F,C_G,C_H$ agree with equality of indices up to $o(n^2)$ disagreements. The within-class cut assertion for $U_F$ and its analogues follows from (2). The projections of the mixed cells give the claimed equal classes there.

## 5. The Steiner triples and the near-full bases

Each type $000$ cell now has three distinct indices apart from $o(n^2)$ exceptions. Use the retained eight-cell fibres, removing exceptional fibres. For two of their cells $(x,y,z),(x,\tilde y,\tilde z)$ at a common row, apply the flip at $x$, then change the $H$ bits of $y,z$ together and apply that flip again. In
$$
                    H(y,\tilde z)=1-H(\tilde y,z)
$$
the left side changes precisely at checkerboards, and the right side does too. Therefore
$$
        [\,\operatorname{cl}(y)=\operatorname{cl}(\tilde z)\,]
          =[\,\operatorname{cl}(\tilde y)=\operatorname{cl}(z)\,]     \tag{7}
$$
outside $o(n^3)$ pairs. The tested cross positions occur with multiplicity at most $n$. Coincident cells and pairs in a common fibre cost $O(n^2)$ here.

For a typical row $x$ of class $i$ form its finite matrix of counts of these cells by column class $j$ and symbol class $k$, dividing by $rn/2$. Off the index $i$ the row and column sums are $1+o(1)$ by the cuts of $F,G$ to each class and the retained cells. The diagonal is zero. In any limit of such matrices at rows with vanishing error in (7), a positive entry $j,k$ forces every entry in row $k$ to be in column $j$, by using it as the first edge in (7). Thus row $k$ has its unit in column $j$. Reversing the roles forces row $j$ to have its unit in column $k$. The matrix is a fixed-point-free involution. By finite-dimensional compactness almost every row has such an involution up to vanishing error. The same holds at column and symbol vertices.

For fixed different $i,j$, almost every actual incidence between these classes predicts the same $k$ from each of its two vertices. For each possible prediction the two corresponding vertex sets are ordinary subsets, so by the half cut the independent predictions from a uniform row of class $i$ and uniform column of class $j$ also agree with probability $1-o(1)$. Two independent random variables on a fixed finite set agreeing with this probability are concentrated on a common value. Take a subsequence so that all these values are fixed. Write the resulting operation as $k=L(i,j)$ for $i\ne j$. The row involution yields $L(i,k)=j$ and the column involution yields $L(k,j)=i$. Applying both identities again gives all six orders of the triple. Thus each unordered pair is covered exactly once. Counting pairs at a point and counting all pairs gives $q\equiv1,3\pmod6$.

For a fixed ordered triple $(i,j,k)$ so obtained, all but $o(n^2)$ of the checkerboard entries between the first two classes have their actual symbol in the third and lie on the retained fibres. There are $(rn/4+o(n))$ orbits in each of these classes. Padding with isolated orbits gives a near-full partial Latin base. The retained system is free of witnesses on those cells. Equation (2) of checker lift forces odd sums in all three orientations. This proves §1.

## 6. Comparing two paired columns

In fact even the exceptional arithmetic set in §1 is impossible. We need only the partition in §4 and the original descriptions of the mixed cells and the paired core. Section 5 can be skipped.

Fix an index $i$. Use $X[i],Y[i],Z[i]$ for its singleton classes and put $A=X_1,B=Y_1,C=Z_1$. There are $(r^2/2+o(1))n^2$ positions $(x,t)$ with $x\in X[i],t\in Z[i]$ and $G(x,t)=1$. They are almost all of type $010$. Write $x'$ for the change of just the $F$ bit in $x$ (the involution $P_X$ of ambiguity cost (8)). We can require the two actual cells
$$
                       (x,b,t),\quad (x',b',t),\qquad b,b'\in B.      \tag{8}
$$
This loses $o(n^2)$ positions by the $G$ agreement. At almost every such position $b,b'$ are in **different** paired classes. Indeed $F(x',b)=0$ apart from $o(n^2)$ errors by complementation on $B$. The mate of $b$ has the same value there up to the same order of errors by the class diameters. In both tests $(x',b)$ has multiplicity at most one.

Three consequences of flips will be used. For almost every position (8), with $o(n)$ exceptions in each of the respective arguments,
$$
\begin{array}{ll}
 H(b,c)=H(b',c) & (c\in C,\ G(x,c)=1),\\
 F(a,b)=F(a,b') & (a\in A,\ G(a,t)=1),\\
 F(u,b)=1-F(u,b') & (u\in X_0\setminus X[i],\ G(u,t)=1).
\end{array}                                                       \tag{9}
$$
Here are the checks.

* For the first take the actual cell $(x,y,c)$. This is almost always a prescribed $001$ Pasch with $(x',P_Y y,c)$ present, where $P_Y$ preserves $H$. The two flips at $x,x'$ compare the displayed bits to $1-H(y,t)$ and $1-H(P_Y y,t)$. Those values agree in measure.
* For the second take the actual cell $(a,v,t)$. We have $v\in Y[i]$ in measure by §4, since this is a mixed cell. At $t$ the comparisons use $1-F(x,v)$ and $1-F(x',v)$. The block is constant.
* For the last take the actual cell $(u,d,t)$. This is of type $000$ in measure, and $d$ is outside $Y[i]$ since $H(d,t)$ is a checkerboard at almost all these incidences. Again compare at $t$, this time with $1-F(x,d)$ and $1-F(x',d)$. These are opposite by the checkerboard rule.

Each test uses the usual $o(n^3)$ angle error. The pair tests, such as $y,t$ in the first comparison or $x,d$ in the last, have multiplicity at most $n$, by fixing $x$ or $t$ respectively. Dropping $o(n^2)$ incidences in a cell role is also legitimate by the bound $n$ on the number of partners. This verifies (9) before any choice of popular column pairs.

## 7. A sparse list and a contradiction in the core

On each orbit in $X_0\setminus X[i]$ the last test in (9) sees both values of the $F$ bit, since $G(\cdot,t)$ is checkerboard on its own bit. The two tested $F$ columns do not depend on the $G$ bit there. Thus for almost every (8)
$$
             F(u,b)=1-F(u,b')\quad
             \text{on } X_0\setminus X[i]\text{ up to }o(n)
             \text{ errors}.                                     \tag{10}
$$
The orbit errors used here are uniformly small at typical $t,b,b'$, and these three vertex marginals have atoms $O_r(1/n)$ on our positions.

In particular almost all the pairs can be tested on a list of size $O_r(n)$ after a fixed small loss. Use the budget (5) of [half records](half-records.md) on columns. Both $b,b'$ have budget at most a fixed large $K$ except for $O_r(1/K)$ of the positions, by their marginals. For each typical $b$ use the fixed set
$$
                J_b=\{u\in X_0\setminus X[i]: F(u,b)=0\}
$$
of size $((1-2r)/2+o(1))n$ by cut. Each candidate $b'$ hits all but $o(n)$ members. Half records (6) gives $O_r(K)$ candidates at this $b$ by charging the bounded budgets. This is packing into a set of fixed positive relative size. It uses no estimate for sets shrinking with $n$.

For a fixed candidate pair consider the set of disagreements in $C$ in the first line of (9). If its size exceeds $\xi n$ for fixed $\xi>0$, then only $o_\xi(n)$ choices of $x$ see $o(n)$ members in $G_x$, uniformly by cut. At fixed $b$ the row $x$ determines $t$. The second line of (9) gives the identical conclusion on $A$ using the cut in the other direction and the fact that $t,b$ determine $x$. Sum over the list and send $\xi$ slowly to zero. Keeping $K$ fixed large, we obtain $\Omega_r(n^2)$ positions with
$$
  |(F_b\triangle F_{b'})\cap A|+|(H_b\triangle H_{b'})\cap C|=o(n).   \tag{11}
$$
In this formula subscripts denote neighbourhoods. The positions have at most $n$ occurrences per first column, so there are $\Omega_r(n)$ distinct pairs of different paired classes.

Keep just the full prescribed Pasches in the $111$ core. The deletion cost is $o(n^2)$ within the core, and its projections differ from the original restrictions to $A\times B$ and $B\times C$ by $o(n^2)$ pairs since cells with exactly two paired vertices have vanishing relative mass. Thus (11) survives on typical columns, with degrees $(r/2+o(1))n$ on both sides by cut. The two marginals of the positions allow us to drop atypical columns and still have $\Omega_r(n)$ different pairs. Descend by the prescribed pairs as in ambiguity cost §6. On the resulting table of order $(r/2+o(1))n$ there are $\Omega_r(n)$ different ordered pairs of distinct columns, each with both neighbourhoods within $o(n)$ and both degrees $(r/4+o(1))n$. Each pair yields $\Omega_r(n)$ both-positive angles at common rows by injectivity. This contradicts the subquadratic witness count downstairs.

Consequently equality in the filling exponent is impossible throughout (1). In particular for each fixed
$$
                       0<b<37/1352
$$
there is an $\epsilon_b>0$ such that the log covering number in bits, with a suitable vanishing relative edit tolerance, is at most $(\Psi(b)-\epsilon_b+o(1))n^2$ for the half-density families with $\limsup N/n^2\le b$. Indeed $8b=3r-2r^2$ at equality. A sequence of costs approaching the earlier upper bound must have $N/n^2\to b$ by strict monotonicity. The uniform form follows by the worst-subsequence argument of class records §4. The proof does not give a rate for $\epsilon_b$ as $b\downarrow0$, an improvement in the leading coefficient there, or a gap for the original density.
