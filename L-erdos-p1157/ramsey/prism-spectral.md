# Spectral tests for prism extensions via a sparse relation

[PROOF, provisional hand proof] Use [prism localization §§1–3](prism-localization.md), in particular the lemma about two rich coordinates. The new input here is spectral truncation of the **original shadows** at the multiplicity scale. It incurs no angle-error term. The host can have arbitrary density subject to the given matrix bounds.

## 1. Statement

Take the same list at three holes, $P=n^{-3}\sum m\le1$, $M=n^{-3}\sum m^2\to\infty$ and $W=n^3 M$. Write $A_7,A_8$ for exact-span extensions containing a pair of kept triangles at a common tip, counting only sets in which every cell lies in a loose triangle. Let $I_6$ count unordered sets of four cells on six vertices. For a shadow sign $f=2F-1$ on $XY$ use singular values $\lambda_i=\sigma_i(f/n)$ and put
$$
          \mathcal E_f(u)=\sum_{\lambda_i>u}\lambda_i^2,
                    \qquad D_4(f)=\sum_i\lambda_i^4 .
$$
Say that this plane satisfies the spectral condition if
$$
              \mathcal E_f(cM/n)=O_c(M/n)
                       \qquad\text{for every fixed }c>0 .         \tag{1}
$$
This holds if $D_4(f)=O((M/n)^3)$, by dividing the fourth moment by $(cM/n)^2$. We can also use a different approximating matrix at each $c$, provided the squared Frobenius error from $f$ is $O_c(nM)$ and the approximating matrix has ordinary operator norm at most $cM$.

* Condition (1) on one plane gives $A_7=\Omega(W)$.
* Condition (1) on two planes gives $A_8=\Omega(W)$ if $I_6=o(n^2 M)$.
* Condition (1) on all three planes gives $A_8=\Omega(W)$ without the hypothesis on $I_6$.
* For a one-plane alternative at eight see §4. In all cases a proof at eight also gives seven.

Only signs at internal vertices are used. Thus (1) suffices for the sign of the indicated plane restricted to a product of two fixed vertex sets containing all internal coordinates of those two types, with zeros elsewhere and the same normalization.

## 2. A simultaneous assignment of types

Suppose along a subsequence that $o(W)$ records have two active planes. Recall that a plane is active if either of its two opposite crosses is occupied. Take a fixed finite set of planes satisfying (1). We may include in advance any symmetric relation $\mathcal R_0$ of size $O(nM)$ on the disjoint union of the three parts.

Assign to each incidence a type $X,Y,Z$ so that all but $o(W)$ records have every $\mathcal R_0$ hit between their internal vertices joining the assigned coordinates. Moreover, for each controlled plane $XY$ take arbitrary subsets $U_\omega,V_\omega$ of the incidences at each tip. Require that the first set has no type $X$ or that the second has no type $Y$, allowing the choice to depend on the tip. Then
$$
    \sum_\omega
       \left|\sum_{\alpha\in U_\omega,\,\beta\in V_\omega}
                 f(i_\alpha,j_\beta)\right|=o(W) .               \tag{2}
$$
The estimate is uniform over the displayed choices. In particular it holds on each same-type square, including arbitrary subrectangles of it. One cannot infer an unrestricted cut estimate across different types by this argument.

Here are the details. For each positive integer $k$ write $f=S_k+T_k$, with $\|S_k\|_{\rm op}\le M/k$ and $\|T_k\|_F^2\le C_k nM$ in ordinary matrix norms. Use the singular values above $M/k$ for $T_k$. Form the nested relations $\mathcal R_k$ by adding to $\mathcal R_0$ every pair where $|T_j|\ge1/j$ for $1\le j\le k$ on any controlled plane, in both orientations. For each fixed $k$ this has size $O_k(nM)$. By [prism localization (3) and §4](prism-localization.md) there is an assignment with at most $(6/k+o_k(1))W$ records violating the hit rule on $\mathcal R_k$. Use $k\ge2$ and let $k$ grow sufficiently slowly. This gives a single assignment along the failure subsequence for which the hit rule on **every fixed** $\mathcal R_j$ has $o(W)$ exceptional records.

For a fixed $j$ the total contribution of $S_j$ to the left of (2) is at most
$$
         (M/j)\sum_\omega\sqrt{|U_\omega|\,|V_\omega|}
                  \le W/j
$$
by injectivity of each coordinate at a tip. In the $T_j$ term the part with entries of size below $1/j$ costs at most $W/j$. Every other term is an exceptional ordered record or a diagonal pair, of which there are at most $n^3=o(W)$ diagonals. To handle the unbounded entries, a fixed $(i,j')$ occurs at most $n^2$ times across all ordered pairs, **including** diagonals. Indeed choose $a,b$, find $t$ at $i,b$ and $t'$ at $a,j'$, then $j$ at $a,t$ and $i'$ at $b,t'$, and finally $c$ at $i,j$. Consequently the total squared $T_j$ load is at most $n^2\|T_j\|_F^2\le C_j W$. Cauchy bounds the exceptional contribution by $o_j(W)$. Let $j$ tend to infinity after taking the limit in $n$. This proves (2). The order of the two limits avoids a comparison between $C_j$ and the quantitative cost of triangle removal.

## 3. Counting crosses

Assume $A_7=o(W)$ for the first claim, or $A_8=o(W)$ for the other claims. Then only $o(W)$ records have two active planes. Assign types by §2. Let $m_r$ be the count of type $r$ at a tip and put
$$
             W_0=\sum_{\omega,r}m_r^2\ge W/3 .
$$
There are $W_0-o(W)$ ordered same-type records. For each controlled plane the sum, over these records, of the number of occupied crosses on this plane is
$$
                                 W_0+o(W).                       \tag{3}
$$
Indeed use (2) on each same-type square, convert the sign to its indicator, subtract at most $n^3$ diagonals and count both orientations. A single plane in (3) gives a positive fraction of records with a seventh cell, proving the first claim. For three planes the sum is $3W_0+o(W)$, whereas one active plane contributes at most two, giving the third claim.

With two controlled planes, a one-plane record contributing twice uses both opposite cells, say at $ij',i'j$. If their fresh symbols differ they give an exact eight-set, with both cells in triangles through the old cells at $c$. If they agree they give an intercalate on six vertices with $(i,j,c),(i',j',c)$. There are at most $O(n I_6)$ such records. Choose the roles of the intercalate and $b$, which recovers $t,t'$ and then $a$. Hence with $I_6=o(n^2 M)$ all but $o(W)$ records contribute at most one on the failure subsequence. This contradicts $2W_0+o(W)$ from (3).

## 4. A single controlled plane at eight

Use (1) for $XY$. On any subsequence with $A_8=o(W)$, for **every** symmetric relation of size $O(nM)$ one has
$$
       \frac1W\sum_{(x,y)\ \mathrm{outside}}H_{XY}(x,y)
       \ \ge\ 3/8-o(1).                                          \tag{4}
$$
Here $H_{XY}(x,y)=D(e,x)D(e,y)$ for the cell at $x,y$ and zero otherwise, as in prism localization. Include the relation as $\mathcal R_0$. Use the single oriented test $ij'$ on ordered records. Of all nine ordered type rectangles at each tip, only the rectangle from type $X$ to type $Y$ needs to be excluded in (2). The area excluded is $\sum_\omega m_X m_Y\le W/4$. On the other rectangles (2) gives at least $3W/8-o(W)$ occupied oriented tests after subtracting the diagonals. Apart from $o(W)$ exceptions these are outside the relation, the only active plane is $XY$ and both secondary tests fail. Charge each occupied oriented test by [prism localization §2](prism-localization.md). There is **no factor two** here, since the order is fixed by the test. When both crosses are occupied the two orders give different charging cells. This proves (4).

One consequence is that at $I_6=o(n^2M)$ almost all same-type records must have **only** $XY$ active, in exactly one orientation, in any eight failure. So the two other planes are almost empty on these squares, with a total cost $o(W)$ in occupied off-diagonal entries. The sign of $XY$ itself can be balanced on a nearly skew square. The preceding argument by itself does not rule this out.

## 5. Conditional application to a vanishing centre

Under the subcubic half assumptions and $K_+^Y=o(1)$, fix a positive-density edge subfamily and take its triangles on the original holes. By [centre split (12)](../centre-split.md) the marked $M$ satisfies $M\gg1/D_4(g)$ for the **original** $XZ$ sign. Therefore
$$
                        D_4(g)=O(n^{-3/4})                        \tag{5}
$$
alone gives $A_7=\Omega(n^3M)$ with a marked prism. Indeed $D_4(g)^4=O(n^{-3})$ implies $D_4(g)=O((M/n)^3)$. The extra cell is in the host. There is no separate rate on negative angles, density deficit or $N$ beyond the assumed $N=o(n^3)$. With $N=O(n^2)$ and either centre sign vanishing at output $Y$ the same conclusion applies on the full list by [local descent (1)](../local-descent.md), which gives $M\gg n^{3/4}$ from (5). These statements are conditional on the cited inputs and the given spectral rates. No feasibility of those simultaneous assumptions is asserted.

## 6. Sparse lists and densities other than one half

The operator term in §2 actually costs $(M/k)\sum m=PW/k$. Thus throughout (1) one can move the argument of $\mathcal E$ to $c M/(nP)$ while leaving the right-hand side unchanged. The sufficient fourth moment becomes
$$
                     D_4(f)=O\big(M^3/(n^3P^2)\big).             \tag{6}
$$
This distinguishes a concentrated list from a full list having the same second moment. One can first restrict the list to a portion of the tips carrying a fixed positive fraction of $W$, using its own first and second moments in (6). The resulting prism count still has order at least $W$.

There is also a one-sided version. On each tested plane suppose for every fixed $c>0$ the shadow admits the entrywise lower bound
$$
                 F\ \ge\ \rho_{XY}+S+T,\qquad
          \|S\|_{\rm op}\le cM/P,\qquad
          \|T\|_F^2=O_c(nM),                                    \tag{7}
$$
with a constant $\rho_{XY}>0$. Only the possible internal product is tested. For untested planes put $\rho=0$. The negative error in the corresponding rectangle lower bounds has sum $o(W)$ by the same assignment, with $c=1/k$. Write $\rho_\Sigma$ for the sum over the three planes. On the same-type squares the lower bound in (3) becomes $2\rho_{XY} W_0-o(W)$. Consequently:

* $\rho_\Sigma>0$ suffices for seven.
* $\rho_\Sigma>1$ suffices for eight, or $\rho_\Sigma>1/2$ with $I_6=o(n^2 M)$.
* In an eight failure the outside cost on each tested plane in (4) is at least $3\rho_{XY}/4-o(1)$.

For example one tested plane with $\rho>1/2$ and $I_6=o(n^2 M)$ suffices for eight. At $\rho=1/2$ the equality case in the second bullet remains relevant.

## 7. Finite tests

[DATA] [Checker](check_prism_spectral.py) examined all six orientations on 150 boards, with 107,592 ordered pairs including diagonals, allowed type area 98,626 and 30,028 intercalate reconstruction keys. It checked the fixed-cross bound, the omitted rectangle area, oriented occupancy and the squared error estimate for integer splittings with a row and column norm bound. This tests neither the asymptotic type extraction nor any numerical spectral threshold.

