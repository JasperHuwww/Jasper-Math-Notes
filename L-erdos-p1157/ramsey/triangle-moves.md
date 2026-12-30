# Positive density of high intercalate triangles suffices for Ramsey supersaturation

[PROOF modulo partite removal, provisional hand proof] This strengthens the hypothesis range of [three moves](../three-moves.md). The last tetrahedron argument follows §4 there. The change is to use **two variable paths of length two**, one set of available labels depending on the other path, and a common test on their endpoints. No three large classes of nearly complete cross pairs are required.

## 1. Statement

Consider partial Latin tables of order $m$. For a label $i$, let $P_i$ be the involution interchanging the ends of its matching between rows and columns, on the actual domain. Products below act from the rightmost factor first. For distinct labels $i,j$ write $f(i,j)$ for the fraction of all rows in intercalates between them. The column fraction is the same. Put $f(i,i)=0$.

For every fixed $\tau>0$ and palette size $q$ there exist $\theta,c>0$ such that the following holds for all sufficiently large $m$. If the graph on labels with edges $f(i,j)\ge 1-\theta$ has at least $\tau m^3$ ordered triangles, every $q$-colouring of the occupied cells gives at least $c m^3$ monochromatic nontrivial matched rectangles in this orientation. In particular these give that many up to a constant factor distinct four-edge sets on at most seven vertices. There is no separate density hypothesis on the host.

We prove the sequential form with high edges being any symmetric loopless graph $G$ satisfying $f(i,j)\ge1-o(1)$ uniformly on its edges. A failure of the fixed-constant statement gives a contrary sequence by setting both constants to $1/r$ and choosing successively larger orders. The proof does not give a practical value for $c$. The stronger conclusion of three moves that every output label may be restricted to a prescribed class is not claimed here.

## 2. A path overlap lemma

For a label set $D$ write $B_D(x,v)$ for the indicator that row $x$, column $v$ carries a label in $D$, and put
$$
             T_D(x,u)=\mathbb E_v B_D(x,v)B_D(u,v).
$$
All expectations use the full part of size $m$ unless indicated. Suppose each label of $D$ is present on $(1-o(1))m$ rows uniformly. Let $\mathcal C\subseteq D^2$ contain at least $\gamma m^2$ ordered pairs for some fixed $0<\gamma\le1$. For each pair $(c_1,c_2)$ let $A=A(c_1,c_2)\subseteq D$ have size at least $\gamma m$. Dependence on the pair is arbitrary, but $A$ is fixed before sampling the starting row.

There are $\Omega_\gamma(m^6)$ choices of
$$
                     x,c_1,c_2,a_1,a_2,h
$$
with $(c_1,c_2)\in\mathcal C$, $a_1,a_2\in A$, $h\in D$, for which the following are actual paths and some $s\in D$ satisfies
$$
   u=P_{c_2}P_{c_1}x,\qquad y=P_{a_2}P_{a_1}x,\qquad
                              P_h u=P_s y.                        \tag{1}
$$
In each such choice $s$ is unique. The assertion uses no commutation assumption.

**Row partition.** Given any $\epsilon>0$ there is a partition into at most $K=K(\epsilon)$ classes such that
$$
 \mathbb E_{x,u}\mathbb E_{y\in L(x)}
             |T_D(y,u)-T_D(x,u)|\le\epsilon,                       \tag{2}
$$
where $L(x)$ is the class of $x$. Sample $k$ columns independently and approximate $T_D$ by their empirical average. The mean absolute error averaged also over the sample is at most $1/(2\sqrt k)$ by the variance bound. Fix a sample meeting this bound and partition rows by their $k$ indicator bits. The empirical kernel has equal rows on each class. In the comparison $y$ drawn uniformly within $L(x)$ is itself uniform after averaging over $x$. This proves (2) with $K\le2^{\lceil\epsilon^{-2}\rceil}$.

**Relative mass within the current class.** Write $p_L=|L|/m$. For fixed $A$ as above let $E$ be the set of rows where the $B_A$ row density is below $\gamma/2$. This set has $o(m)$ elements uniformly, since the total deficit from $|A|/m$ is $o(m)$ and all deficits are nonnegative. For each class $L$ consider the set $J$ of rows $x\in L\setminus E$ for which
$$
                      \mathbb E_y 1_{y\in L}T_A(x,y)<\lambda p_L.
$$
Writing $t=|J|/m$, nonnegativity and Cauchy give
$$
    \frac{\gamma^2}4 t^2
       \le\mathbb E_v(\mathbb E_x1_J(x)B_A(x,v))^2
       \le\mathbb E_{x,y}1_J(x)1_L(y)T_A(x,y)
       \le t\lambda p_L .
$$
Thus the total fraction of such exceptional rows over the classes is at most $4\lambda/\gamma^2$, besides $o(1)$. There is **no factor $K$** in this error. The bound holds for every fixed pair before averaging over the pairs.

**Combining the paths.** Use $\alpha=\gamma/8$, $\lambda=\gamma^3/64$ and $\epsilon=\alpha\lambda\gamma/128$ in (2). Take uniform independent $x,c_1,c_2$ with the restriction to $\mathcal C$ imposed as an indicator. The total mass of actual paths to $u$ is at least $\gamma-o(1)$. With no restriction except $c_1,c_2\in D$, the pushforward on $x,u$ has density exactly $T_D(x,u)$ against uniform independent rows. Indeed each common column gives exactly one ordered pair and conversely. Hence paths with $T_D(x,u)<\alpha$ cost at most $\alpha$ in the full denominator, and the loss from
$$
        \mathbb E_{y\in L(x)}|T_D(y,u)-T_D(x,u)|>\alpha\lambda/4
$$
is at most $4\epsilon/(\alpha\lambda)$ by (2). Use the preceding relative mass bound for the actual pair's $A$. Finally rows in classes of mass below $\gamma/(8K)$ cost at most $\gamma/8$. The remaining mass is at least $\gamma/2$ for large orders.

On each retained record the $y\in L(x)$ with $T_D(y,u)<\alpha/2$ occupy at most a $\lambda/2$ fraction **within that class**. Since $0\le T_A\le1$, we obtain
$$
         \mathbb E_y T_A(x,y) T_D(y,u)
             \ \ge\ \frac{\alpha\lambda}{4} p_{L(x)}
             \ \ge\ \frac{\alpha\lambda\gamma}{32K}.
$$
The first kernel counts the second two-step path with letters in $A$, and the second kernel counts the choices of $h$ in (1). In the latter count, a common column fixes the label $h$ at $u$ and the label $s$ at $y$. This proves the claimed lower bound. The order of the estimates matters. The small parameter for the partition does not need to be chosen after its number of classes is known.

## 3. From triangles to a list of commuting paths

At least $(\tau/2)m$ labels $b$ have $D=N_G(b)$ spanning at least $(\tau/2)m^2$ ordered edges. Every letter of $D$ misses $o(m)$ inputs uniformly by its high edge to $b$. For each such choice,
$$
  \sum_{c_1,c_2\in D}|D\cap N_G(c_1)\cap N_G(c_2)|
       =\sum_{a\in D}|D\cap N_G(a)|^2\ge\tau^2m^3/4 .
$$
Thus with $\gamma=\tau^2/8$ at least $\gamma m^2$ choices have this intersection of size at least $\gamma m$. Take them as $\mathcal C$ and the intersection as $A$. Applying §2 gives $\Omega_\tau(m^7)$ records with $b$ as well as (1). In particular all four pairs between $a_1,a_2$ and $c_1,c_2$ are high, and **each of the six labels** $a_1,a_2,c_1,c_2,h,s$ is high to $b$.

Set
$$
          V=P_{a_1}P_{a_2},\qquad W=P_{c_2}P_{c_1}.
$$
Equation (1) gives $V y=x$, $W x=u$ and $P_hP_s y=u$. After losing $o(m^7)$ records we also have
$$
                  V W y=W V y=P_hP_s y                            \tag{3}
$$
with all steps actual. Indeed move the two letters of $V$ across those of $W$, one swap per cross pair. For fixed $a_1,a_2,c_1,c_2$ each swap starts at a partial injective image of $x$ on the domain of preceding successes, so fails on $o(m)$ possible $x$ by the high condition. The remaining free labels $b,h$ cost at most $m^2$ choices and $s$ is uniquely determined. Each successful interchange uses original edges in both orders, so the resulting path is valid. Nothing here requires interchanges between the two $a$ letters or between the two $c$ letters.

Drop $b$. For counting this step use the key
$$
                        (y,a_1,a_2,c_1,c_2,h).
$$
It determines $x=V y$, $u=W x$ and $s$ by (1). Each key has at most $m$ choices of $b$. By Cauchy, summing the squares of their numbers gives $\Omega_\tau(m^8)$ keys with two ordered helpers $b_1,b_2$ counted with multiplicity. They are both high to every letter in the three words (3).

## 4. Transport and freezing

Put $t=P_{b_2}P_{b_1} y$. Except for $o(m^8)$ choices in the preceding count, this path is actual and
$$
                         V W t=W V t=P_hP_s t                      \tag{4}
$$
with actual paths. For each of the three original paths, at every step from $v$ with letter $j$, require a successful interchange between $b_1$ and $j$ at $v$. This translates the entire path by $P_{b_1}$, vertex by vertex. Then require the interchange of $b_2$ with $j$ at $P_{b_1}v$. Each successful test certifies all four edges of the corresponding intercalate. The translated paths have a common start $t$ and a common end, proving (4) if no test fails.

For the two long paths, fix the free letters $a_1,a_2,c_1,c_2,h,b_1,b_2$ and vary $y$. Each tested input is an injective function of $y$ on its domain, and the tested letters are fixed. The same holds for the second step of the short path, with tested letter $h$, because its input before translation is $P_s y=P_h W V y$. For the **first** step of the short path, replace $h$ by $s$ among the seven free letters. Given them and $y$, recover $h$ as the unique label at $(W V y,P_s y)$. This fixes the tested letter $s$ and allows the same count. Each of the twenty interchange tests thus costs $o(m^8)$ records, including any failure of actuality at that test.

Given the key and $t$, at most $m$ helper pairs remain, since $b_1$ and the two endpoints determine the actual second label. Hence there are $\Omega_\tau(m^7)$ distinct seven-tuples of the key and $t$. Freeze $y,h,a_1,c_1$ leaving $\Omega_\tau(m^3)$ triples
$$
                              (a,c,t)=(a_2,c_2,t).
$$
On these triples put $V_a=P_{a_1}P_a$ and $W_c=P_cP_{c_1}$ on rows with their actual two-step domains. Both are partial injections and **each label is determined by input and output**. For $V_a$ invert the last fixed step, and for $W_c$ perform the initial fixed step. The label $s=s(a,c)$ is determined by the frozen data and $a,c$ using (3) at $y$. It is independent of the transported row $t$. We have the two representations
$$
                   W_c V_a t=V_a W_c t=P_h P_{s(a,c)} t .          \tag{5}
$$
Thus the two families of partial injections need not be the same family. Their composition has an actual label in the original table relative to the common chart $h$.

## 5. Tetrahedra and the original table

Use the construction of [three moves §4](../three-moves.md) with the two families above. Write $[r,l]$ for the original cell at row $r$, column $P_h l$, requiring this step and the entry to exist. Retain one colour on $[t,P_hP_{s(a,c)}t]$ occurring for $\Omega_{\tau,q}(m^3)$ of the triples. On four independent parameters $a,c,p,d$ define
$$
           t_1=V_a^{-1}p,\quad t_2=W_c^{-1}d,\qquad
           l_1=W_c p,\quad l_2=V_a d .
$$
On the four faces require respectively that the represented cells $[t_i,l_j]$ have the chosen colour. Require also that the two diagonal cells have the defined label $s(a,c)$. Each face tests only its own three variables, requiring all its steps to be actual. In detail the diagonals omit $d,p$ respectively and the crosses omit $c,a$ respectively.

For every retained triple set $p=V_a t$, $d=W_c t$. The tests all pass by (5), since $t_1=t_2=t$ and $l_1=l_2$. Distinct triples give face-disjoint tetrahedra. Either diagonal face recovers $t$ by inversion. Each other face recovers $t$ by one inverse and the missing variable from an input and output of the remaining family. Thus a deletion of $o(m^3)$ faces cannot destroy all tetrahedra. By [Tao, Corollary 1.14, version 2](https://arxiv.org/pdf/math/0503572v2#page=6) with four parts and all four triples, this implies $\Omega_{\tau,q}(m^4)$ accepted tuples. This is the only external theorem needed in §§1–5.

At most $m^3$ have $t_1=t_2$, by determining $d$ from $a,c,p$. Distinct rows imply distinct columns by the actual common label. Every ordered output has at most $m$ preimages. Given $a$ recover $p$ from $t_1$, $l_1$ from the first column by $h$, $c$ from $p,l_1$ and $d$ from $t_2$. An unordered set of four cells has boundedly many orders. These four cells use two rows, two columns and at most three labels. This proves §1.

## 6. Consequence for one odd signing

Suppose now that $H=o(m^2)$ ordinary holes are allowed and one projection has a signing with product $-1$ on every fully occupied nontrivial matched rectangle. Take that projection for rows and columns. By [odd row sums §5](odd-row-sums.md) one can choose a uniform threshold $\theta_m\downarrow0$ sufficiently slowly that outside $o(m^2)$ pairs
$$
          f(i,j)\le 1/4+o(1)\qquad\text{or}\qquad
          f(i,j)\ge 1-\theta_m .
$$
Indeed for each fixed $\epsilon>0$ the sum of the deficits from one above $1/4+\epsilon$ is $o(m^2)$, so take a slow diagonal with both errors going to zero.

With sign as colour, the conclusion of §1 is impossible. Thus the high graph has $o(m^3)$ ordered triangles. Every fixed positive-density subset of labels has high edge density at most $1/2+o(1)$ in the ordered convention. To see this, on $l$ vertices of such a subset let $d$ be the ordered edge density. The sum of common-neighbour counts over ordered edges is at least twice the sum of squared degrees minus $dl^3$, hence at least $(2d^2-d)l^3$. Consequently, uniformly on all $|S|\ge\delta m$ for fixed $\delta>0$,
$$
             |S|^{-2}\sum_{i,j\in S} f(i,j)
                                    \ \le\ 5/8+o(1).             \tag{6}
$$
In particular $\limsup 4I/m^3\le5/8$ for the number $I$ of intercalates. This supersedes [odd cliques (1)](odd-cliques.md) numerically and [five swaps §7](../five-swaps.md) on restrictions, conditional on the tetrahedron input. It does not cover tables with arbitrary positive triangle density at a threshold bounded well away from one. Nor does it force any intercalates to exist.
