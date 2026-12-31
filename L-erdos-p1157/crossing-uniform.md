# Almost complete coverage by odd-group shifts under pair discrepancy

[PROOF, provisional hand proof] We sharpen [crossing groups](crossing-groups.md) on partial Latin tables with two uniform pair shadows. This addresses the coverage loss of [crossing variance](crossing-variance.md). We give explicit comparison densities, which allow additional tests beyond (H).

## 1. Hypotheses

Consider partial Latin tables $M$ on three $n$-sets $X,Y,Z$ with matchings $M_s$ at $s\in Z$. Write $F(x,y),G(x,s),H(y,s)$ for the zero-one projections on the three pairs, $E=\{F=1\}$, and $d_s=\sum_xG(x,s)$. Suppose for a fixed $\delta>0$ that
$$
 \|F-\delta\|_\square=o(1),\qquad
 \mathbb E_s|d_s/n-\delta|=o(1),\qquad
 \mathbb E_{x,y}|c(x,y)/n-\delta^2|=o(1),
 \quad c(x,y)=\sum_sG(x,s)H(y,s).                                 \tag{1}
$$
Cut norms here are normalized by $n^2$. It suffices that $F$ and either of $G,H$ have cut discrepancy $o(1)$ from $\delta$. For example, with $G$ uniform, test it on the column set $\{s:H(y,s)=1\}$ at each $y$. This replaces $G$ by $\delta$ in $c/n$ at $o(1)$ mean absolute cost. The $H$-degree at $y$ equals its $F$-degree and the remaining conditions follow by testing against whole sides.

Take any fixed odd-order group $\Gamma$ of order $k\ge3$ with positive directions $P$ as in [crossing groups §1](crossing-groups.md). We make no arm colour requirement. All conclusions there hold with a **single** family covering $|E|-o(n^2)$ arms. In the catalogue comparison the nonidentity shifts have the following fixed references, with arguments outside the matching domains assigned zero.
$$
 K_a(x,y,s)=\delta^{-2}G(x,s)H(y,s) F(x,y),\qquad
 K_{a^{-1}}(x,y,s)=\delta^{-2}G(x,s)H(y,s)
                              F(M_s^{-1}y,M_s x),\quad a\in P.     \tag{2}
$$
In particular the constant $C$ in [crossing integrals §§4–5](crossing-integrals.md) may be taken to be $\delta^{-2}$ per shift or per rotation. The proof does not need any bound on the number of crossings unless the negative shifts must avoid $E$.

## 2. Pinned extensions

Use the tournament on $\Gamma$ with arcs $i\to ai$ for $a\in P$. Write $m=\binom{k}{2}$. An ordered candidate at $s$ is an injection of its vertices into the domain of $M_s$ respecting all arcs as occupied cells via $D_s(x,u)=F(x,M_s u)$. When $d_s\ge\delta n/2$, the directed matrix $D_s$ has normalized cut discrepancy $o(1)$ from $\delta$ uniformly in $s$, since the matching just selects and renames a submatrix of $F$.

Pin one vertex, or pin the endpoints of one arc and delete that arc. For $b=1,2$ respective pins, the number of injective extensions is
$$
       \delta^{m-b+1}d_s^{k-b}+o_{L^1}(n^{k-b})                    \tag{3}
$$
over the pin values. For two pins no eligibility of the deleted arc is needed. To see this, compute the mean and second moment after division by $d_s^{k-b}$. In the second moment glue two copies on the pins. Every unordered vertex pair has at most one directed requirement, since we deleted the sole possible shared arc. Replacing the directed entries by $\delta$ one at a time costs $o(1)$ per arc by fixing all the other vertices, leaving separate one-variable weights. Coincident vertices within a copy cost $O_k(1/d_s)$. This proves (3) by the variance bound. The same count without pins is $(\delta^m+o(1))d_s^k$. All errors are uniform in these labels. Labels with $d_s<\delta n/2$ have vanishing proportion by (1).

## 3. Fractional loads

Start with constant weight on every candidate
$$
                 w=\frac1{k\delta^m(\delta n)^{k-1}} .
$$
The total is $|E|/k+o(n^2)$ and the arm loads differ from one by $o(n^2)$ in summed absolute value by (3) with one pin. Here and below $d_s$ can be replaced by $\delta n$ in the leading powers by (1). All loads per arm and per projected source or target are bounded in terms of $k,\delta$, including on the exceptional labels.

For direction $a$, picking one of the $k$ initial vertices of an arc and specifying $x_i=x,M_s x_{ai}=y$ pins two arms. The source must have $F(x,y)=1$. By (3) the weight times $n$ summed over all occurrences of $(x,y,s)$ in that direction is $K_a+o_{L^1}(1)$ over the full triple space, since
$$
                    n k w\, \delta^{m-1}(\delta n)^{k-2}
                              =\delta^{-2}.
$$
Equal pins affect at most $n^2$ triples and are harmless. Swapping the two pins gives $K_{a^{-1}}$ for the reverse direction. Thus the source loads on $E$ are $c(x,y)/(\delta^2 n)+o_{L^1}(1)$, and the target loads on the whole board are at most that leading term up to an $o_{L^1}(1)$ error. Here the loads are obtained by **averaging** the comparison densities over $s$. This is where the last condition of (1) is used.

Sum the excess above one over all capacity classes. By (1) it is $o(n^2)$. Decrease incident weights successively at overloaded vertices to enforce every capacity, at that total cost or less. When the number of ordered nonloop crossings is $o(n^3)$, delete candidates having any occupied reverse arc, also at cost $o(n^2)$ by [crossing groups §5](crossing-groups.md). Either change affects each reference by $o(1)$ in normalized $L^1$.

## 4. Rounding and the comparison measures

Pair loads are $O_{k,\delta}(1/n)$ as in the same proof. Round by [crossing catalogue §1](crossing-catalogue.md) on the scale $N=n^2$, keeping all the tests of [crossing integrals](crossing-integrals.md) for all nonidentity shifts and for the row and column rotations. For example, an edge observable for a shift sums a triple test over its $k$ cells and divides by $k$. The $o(N)$ error gives $o(1)$ normalized error for the sparse measure $n1_{T_g}$. Formula (2) follows from §3. For the row map $x\mapsto R_s(a)x=u$ the reference is
$$
                \delta^{-2}G(x,s)G(u,s)F(x,M_s u).
$$
The inverse has the transpose, and the column rotations have the corresponding densities under the relabelling by $M_s$. These formulas hold because the matching just permutes the allowed endpoints in the two-pin computation. This proves §1.

## 5. Two simplifications

At $\delta=1/2$ with $o(n^3)$ nonloop crossings, the negative reference in (2) can be replaced up to $o_{L^1}(1)$ by $4GH(1-F)$. Indeed under the measure with density $GH$, both $F$ and its matching reversal have integral $\delta^3+o(1)$ by the cut assumption, their intersection is negligible by the count and the diagonal bound, and the measure has mass $\delta^2+o(1)$.

For any $\delta$, each reference at fixed $s$ differs from $\delta^{-1}G(\cdot,s)H(\cdot,s)$ by $o(1)$ in normalized cut norm, uniformly in $s$. For negative directions use the same submatrix selection and permutation as in §2. If all three pair shadows are cut-uniform, then for every nonidentity $g$
$$
   \sup_{|a|,|b|,|c'|\le1}
       |\mathbb E (K_g-\delta)a(x)b(y)c'(s)|=o(1).                \tag{4}
$$
Indeed replace $G,H$ successively by $\delta$ after the slice comparison. The same estimate holds for the actual sparse measure by the catalogue. For (4) alone one would also get the assertion by testing the triangle $FGH$ on positive shifts. That triangle formula does not describe the negative shifts at general density.
