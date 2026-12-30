# A single projection at the intercalate threshold

[PROOF, provisional hand proof] We only count matched rectangles in a prescribed row-column projection. There are two reductions here. One uses the **whole host** with a bounded palette. The other uses a single mark of density tending to half. The group problem left at the end uses this same projection.

## 1. Statement

Let $T$ be an order-$m$ partial Latin table with
$$
                          4I/m^3\ge 1/2-o(1),
$$
where $I$ counts intercalates. Suppose that one of the following holds.

* A fixed finite colouring of the occupied cells gives only $o(m^3)$ monochromatic nontrivial matched rectangles in this projection.
* A mark $E\subseteq T$ of size at least $(1/2-o(1))m^2$ gives only $o(m^3)$ such rectangles entirely in $E$.

Then $T$ is almost full, $4I/m^3\to1/2$, and the three vertex sets admit balanced bit partitions with only $o(m^2)$ occupied violations of the zero bit sum. Each of the four blocks agrees with a group table of order $(1/2+o(1))m$ up to injections of all but $o(m)$ vertices on each part and $o(m^2)$ missing or incorrect cells. In the first case these group tables can be coloured with the same palette and still have negligible monochromatic count in this projection. In the second they all admit marks of density $1/2+o(1)$ and negligible count in the same projection.

Use $E=T$ for the first case and one colour on $E$ for the second. In the second case the row-column incidence of $E$ has vanishing cut discrepancy from half by [half cap §1](half-cap.md). Apply [marked Mantel §§2–4](marked-mantel.md) just to the graphs on the label set indexed by rows and by columns. These are precisely the two available local tests by [local triangles §§5–6](local-triangles.md). Their marked degrees in the second case are asymptotic to $m/2$ at almost every row or column by this one cut. In the first case total local triangles are already negligible. Thus the host is almost full, the intercalate ratio tends to $1/2$ and there is a partition of the **labels** into classes $A,B$ of proportions tending to $1/2$, with
$$
             \mathbb E_{a\in A,b\in B}(1-f(a,b))=o(1).            \tag{1}
$$
In particular the position indicator $F=1_E$ has cut discrepancy $o(1)$ from a constant $\rho$, either $1$ or $1/2$. Only the first two parts of the partition remain to be obtained.

## 2. A path through the other class

Also write $A,B$ for the position indicators of the two label classes. For an indicator $B$ put
$$
              D_B(x,y)=\mathbb E_{z,w} B(x,z)B(w,z)B(w,y)
$$
where $z$ is a column and $w$ a row. We claim
$$
                         \mathbb E F A D_B=o(1).                 \tag{2}
$$
In fact this holds for any marks with a fixed colouring giving negligible monochromatic marked count, assuming (1), positive limiting class proportions and near-fullness. We need no cut assumption for (2).

Suppose the left side stays positive along a subsequence. There is a fixed $d>0$ such that a positive fraction of positions have $F A=1$ and $D_B\ge d$. By two applications of Cauchy there is a positive probability that an independent rectangle lies entirely on these positions. Use the four $A$ letters as follows:
$$
\begin{array}{c|cc}
     & y_0 & y\\\hline
 x   & a & s\\
 x'  & h & c
\end{array}
$$
Add the $B$ path $x,z,w,y$ with probability at least $d$. Thus a positive fraction of all six-tuples $x,x',w,y_0,y,z$ have this structure. Write $P_j$ for the involution of the matching of $j$, completed separately by any bijection between the unused vertices of the two parts. Put $W=P_cP_hP_a$, so $Wx=P_s x=y$. We show that
$$
                            W^{-1}x=P_s x                         \tag{3}
$$
apart from $o(m^6)$ records.

For a uniform $a,h,c$ in $A$, $b$ in $B$ and vertex $v$ uniform in a prescribed part, $W P_b v=P_b W v$ except with probability $o(1)$ by three adjacent interchanges using (1). For each interchange the preceding steps are bijections on the starting part with the letters fixed. The same applies to $P_s$ in place of $W$. Apply these estimates at each of the successive inputs $v=x,z,w$ with $b$ the corresponding $B$ letter. Here we must justify the last interchange in particular, since the two paths close.

The six original parameters are recoverable from $x,a,h,c,z,w$ on the actual records. At the first step, fixing $a,h,c,x,b$ leaves at most $m$ choices for $w$. At the second, fixing $a,h,c,z,b$ leaves at most $m$ choices for $x$. At the third, fixing $a,h,c,w,b$ recovers $y=P_b w$, hence $x=W^{-1}y$, and leaves only $z$ free. Thus each use for $W$ costs $o(m^6)$. For $s$ the edge at $x,y$ and any one $B$ edge form a forest, so $s,v,b$ has atom at most $m^{-3}$ with the original denominator. Equivalently, recover both endpoints of the $B$ edge from $v,b$ and use $s$ to specify one further vertex. Consequently $W$ and $P_s$ agree successively at $z,w,y$. At $y$ this gives $Wy=x$ and proves (3). All steps from $x$ in $W^{-1}$ are actual outside $o(m^6)$ records, by the bounded marginal on $x,a,h,c$ and near-fullness. We now discard $z,w$, leaving $\Omega(m^4)$ keys $x,a,h,c$, each with a determined $s$ and a marked position $x,P_s x$.

## 3. Transporting to marked roots

Choose a fresh uniform pair $b_1,b_2$ in $B$ independently and put $V=P_{b_2}P_{b_1}$. On rows this is a symmetric positive semidefinite Markov transition after averaging the letters. Indeed it is the product of the average one-step matrix with its transpose. Denote the transition by $K$. Write $M_s(x)$ for the mark at $x,P_s x$ (zero on added edges). For any $\epsilon>0$ the set $U_s=\{x:M_s(x)=1,\ K M_s(x)<\epsilon\}$ satisfies
$$
       \mu(U_s)^2\le\langle 1_{U_s},K1_{U_s}\rangle
                  \le\epsilon\mu(U_s).
$$
The first bound uses constants and positivity. Each $x,s$ has at most $m^2$ original keys, by choosing $a,h$ and recovering $c$. Thus for small enough fixed $\epsilon$ we retain $\Omega(m^6)$ keys with fresh letters and $M_s(Vx)=1$.

Move $V$ past $W,W^{-1}$ and $P_s$ at $x$. Each test holds outside $o(m^6)$ records by (1), using the original atom bounds on $x,a,h,c$ or $x,s$ and independence before imposing the new mark. Put $t=Vx$. We have
$$
                       Wt=W^{-1}t=P_s t.
$$
We can also require the two paths defining $V,W$ at their respective starts, the reversed $W$ at $t$, and $P_h$ at $P_s t$ to be actual. For the last step use that $x,h,s$ has atom at most $m^{-3}$, by choosing $a$ and recovering $c$. For the others use the same fixed-letter bijections. Given $x,h,a,c,t$ there are at most $m$ choices for the actual fresh two-step path. Freezing $x,h$ leaves $\Omega(m^3)$ distinct triples $a,c,t$ with $s=s_{x,h}(a,c)$ fixed by the original rectangle. Writing $U_j=P_h P_j$, we have
$$
                          U_c U_a t=U_a U_c t=U_s t .
$$
Choose one colour of the marked root $t,P_s t$ on a positive proportion of these triples. The four faces of [three moves §4](three-moves.md) now give cubically many monochromatic matched rectangles entirely in the marks by partite removal. This proves (2). The root transport is needed to keep the same closing label as a function of $a,c$ while varying the input.

## 4. Recovering a two by two partition

In both cases of §1 we have (2) and its interchange of $A,B$. The rows and columns of $B$ have means $1/2+o(1)$ in mean absolute error by the Latin property and near-fullness. Since $A=1-B$ up to a vanishing fraction, expansion gives
$$
        D_A+D_B=1/4+o_{L^1}(1),\qquad \mathbb E D_B=1/8+o(1).
$$
For the first identity each one- and two-edge term has its expected constant in mean absolute error by the degree estimates. In particular $0\le D_B\le1/4$ up to a vanishing mean excess. From (2) and its interchange,
$$
                     \mathbb E F D_B(1/4-D_B)=o(1).
$$
Both $D_B$ and $D_B^2$ are mixtures of indicator rectangles with total weight at most one by fixing the intermediate vertices. The cut of $F$ thus permits replacing $F$ by $\rho>0$. We conclude that $\mathbb E D_B^2=1/32+o(1)$.

Use normalized operators on probability spaces. The squared singular values of $B$ sum to $1/2+o(1)$. The largest is $1/4+o(1)$ by the degree test and the uniform upper bound $|B|/m=1/2+o(1)$ on row and column densities, where $|B|$ counts labels. The sum of their cubes is $\mathbb E D_B^2$. Thus the second squared singular value is also $1/4+o(1)$, with the remaining sum $o(1)$. Equivalently, writing $T(x,x')=\mathbb E_y B(x,y)B(x',y)$, we have
$$
         \mathbb E T^2=1/8+o(1),\qquad \mathbb E T=1/4+o(1).
$$
Since $T\le1/2+o(1)$, almost all pairs of rows are nearly identical or nearly complementary. Fix a typical row, split columns by its entries and split rows by the nearer of these two choices. Both partitions are balanced up to $o(m)$ vertices by the two degree estimates. This is the required parity description after one global choice of bit.

## 5. Scope

[Four charts §§2–5](four-charts.md) now applies up to the final use of the group theorem. The chart writes a column as label times row in group notation. This is isotopic without changing the prescribed label axis to the standard group table, since label equals column times inverse row, and inversion of the output gives row times inverse column. Extending an almost full colouring to a full group table costs $o(m^3)$ rectangles since a position is used $O(m)$ times. For the marked statement the row-column cut gives the density in each block. This proves §1. It does not convert an all-orientation group bound into a single-orientation bound.
