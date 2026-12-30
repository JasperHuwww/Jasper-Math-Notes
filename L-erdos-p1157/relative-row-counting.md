# A relative diagonal criterion with a different internal table at each base letter

**Scope update.** For the count with a single mark in a same-letter lift, [extension counting §6](extension-counting.md) already suffices and needs weaker hypotheses. The relative test for different inputs is separate. See [varying column model](varying-column-model.md) and [independent internal tables](independent-internal-tables.md) for blocks that differ within a base letter.

[PROOF, provisional] This is a relative version of [one-part counting](one-part-counting.md). It retains whole internal cells as variables in the predictor. The internally sampled column in §4 is shared by the two rows in that column.

## 1. Statement

Let $B$ be Latin of order $m\to\infty$ with row-to-column matchings $H_s$. For each base letter $s$ let $L_s$ be Latin of the same order $r$, possibly bounded, with matchings $K_t^s$. The full Latin table has order $n=mr$ and entries
$$
             ((i,x),(j,y))\mapsto(s,L_s(x,y)),\qquad s=B(i,j).       \tag{1}
$$
In the box average choose $s,t,i,I,x,X$ independently uniformly and put
$$
          J=H_s i,\quad j=H_s I,\quad Y=K_t^s x,\quad y=K_t^s X.
$$
The diagonal cells are $((i,x),(j,y))$ and $((I,X),(J,Y))$, positions 1 and 4. The other two positions 2 and 3 carry the common letter $(s,t)$. Write
$$
    \Delta(f)=\sup_{U,V,Z}|\mathbb E_{i,x,j,y}
                         f(i,x,j,y)U(i,x)V(j,y)Z(x,y)|           \tag{2}
$$
with independent inputs and real unit-bounded tests. Suppose

* For any fixed $\rho>0$ the internal tables have a common positive lower bound for normalized box counts of sets of density at least $\rho$, including repetitions. This can hold outside $o(m)$ letters at each fixed $\rho$.
* The base has (Q), meaning
$$
 \sup_{u,v}\mathbb E_s
     |\mathbb E_i u(i)v(H_s i)-\mathbb E u\,\mathbb E v|=o(1)       \tag{3}
$$
for real unit-bounded tests.
* Along every subsequence of unit-bounded tests, $\Delta(f)\to0$ implies $\mathbb E f_1 g_2 h_3 k_4\to0$ in the above box average. By symmetry one may use the same test at position 4.

Then every fixed-density marked subtable has $\Omega(n^3)$ boxes. If base coincident-diagonal boxes have count $o(m^3)$ one gets exactly seven vertices in $\Omega(n^3)$ boxes, by forgetting the internal coordinates. This statement imposes no algebraic structure on $L_s$.

## 2. A row partition balanced at each internal row

Let $F$ be the mark, $\mathbb E F\ge\kappa>0$. Work in probability units. A partition into $M$ classes of full rows is balanced if at each $x$ every class has $\lfloor m/M\rfloor$ or $\lceil m/M\rceil$ choices of $i$. Use the projection
$$
       P(i,x,j,y)=p_C(x,j,y)=
          \mathbb E_{i':(i',x)\in C} F(i',x,j,y),\quad (i,x)\in C .
$$
For each fixed $\delta>0$ and positive function $\epsilon(M)$ there are nested balanced partitions, of sizes bounded in terms of these data, with coarser and finer projections $P,P'$ satisfying
$$
                   \mathbb E|P-P'|^2\le\delta^2,\qquad
                   \Delta(F-P')\le\epsilon(M),                  \tag{4}
$$
where $M$ is the coarser size.

In fact begin with one class. At a stage starting with $M$ fix tolerance $\epsilon(M)$. If a witness in (2) exceeds tolerance, take its row test to be a sign by linearity. Within each current class at each $x$ order the base rows by that sign and split into $k$ nearly equal consecutive parts, using the same $k>8/\epsilon(M)$ everywhere. Balancedness persists by rounding, and at most one new part per old class at each $x$ straddles the sign change. Replacing the sign by one constant on each new part at that $x$ costs at most $2/k+o(1)$ in the correlation. Its product with $VZ$ lies in the enlarged projection space. Thus the energy increases by at least $\epsilon(M)^2/4$. Iterate to tolerance and start the next stage there. Within $\lfloor1/\delta^2\rfloor+1$ stages two consecutive endpoints satisfy (4) by orthogonality. All bounds are fixed before $m$ grows.

Fix $b=\kappa/2$ and $\sigma_0=b/2$. For any fixed sufficiently small $\zeta>0$ choose $\delta<\kappa\zeta/4$. Some coarser class $C$, of global proportion $d=1/M+o(1)$, has
$$
          \mathbb E 1_C F\ge bd,\qquad
          \mathbb E 1_C |P'-P|\le\zeta d.                         \tag{5}
$$
Classes failing either test together carry at most $b+\delta/\zeta$ marked mass. We will choose $\zeta$ depending only on $\kappa$ and the internal lower bound, independently of $M$.

## 3. Restriction, replacement and the two column factors

Restrict all rows to $C$ and keep the original mark in positions 2 and 3 only when their coarse predictions are at least $\sigma_0$. Write
$$
 D(x,y;j)=1_{\{p_C(x,j,y)\ge\sigma_0\}},\qquad G=1_C F D.
$$
Then $\mathbb E G\ge (b-\sigma_0)d$. Replace the diagonal marks $1_C F$ by $1_C P'$ and then by $1_C P$. In the first replacement row masks preserve the small relative norm. The total cost can be made at most $\zeta d^2$ by prescribing $\epsilon(M)$ sufficiently small in (4), for all large orders. Indeed the sequential assumption of §1 gives an arbitrarily small fixed upper bound at some fixed tolerance for each $M$, by contradiction and subsequence selection. There are finitely many possible $M$ after the recursion. The second replacement costs at most $2\zeta d^2$. For each fixed first diagonal cell there are precisely $dn$ second rows in $C$, each determining the whole box by the Latin property. The same holds with the diagonals interchanged. This uses (5).

Lower the diagonal predictions to $\sigma_0 D$. At fixed $s$ define functions of a base column $j$ by
$$
       W_s(x,y;j)=d^{-1}G(H_s^{-1}j,x,j,y),\qquad
       P_s(x,X,y)=\mathbb E_j W_s(x,y;j)D(X,y;j).
$$
Balancedness gives $0\le P_s\le1+o(1)$ uniformly, although $W_s$ can be as large as $1/d$. The resulting lower bound before the errors, in global units, is
$$
      d^2\sigma_0^2\,\mathbb E_{s,t,x,X}
               P_s(x,X,Y)P_s(X,x,y).                             \tag{6}
$$
Indeed the mark $G$ at $(i,x,J,Y)$ already restricts $(i,x)$ to $C$, so the coarse prediction at the opposite diagonal in its column depends only on $X,J,Y$. The second column uses the independent row $I$. This is where keeping the entire column in the projection matters.

## 4. Restoring unit-bounded tests on base columns

For any prescribed $\tau>0$ there exist $0\le A_s(x,y;j)\le D(x,y;j)$ with
$$
\begin{split}
 \mathbb E_{s,x,y,j} A_s(x,y;j)&\ge b-\sigma_0-o(1),\\
 \mathbb E_{s,x,X,y}
 \left|P_s(x,X,y)-\mathbb E_j A_s(x,y;j)D(X,y;j)\right|
                      &\le\tau+o(1).                            \tag{7}
\end{split}
$$
Here $\tau$ is fixed, $M$ is bounded, and $s,x,X,y$ are independent. In particular accuracy parameters in constructing $A_s$ may depend on $M$. The eventual lower bound does not.

For each $y$ partition the base columns so that replacing $D(X,y;j)$ by its column-block means at each $X$ leaves product-test norm on $X,j$ at most $\tau/(8M)$. This requires boundedly many parts by the usual energy increment, splitting columns by a witnessing sign as in §2 without balancing. For each fixed $x,y$ refine that partition by the one bit $D(x,y;j)$. Average $W_s(x,y;j)$ over these refined cells of $j$, obtaining $\widetilde A_s$. It preserves total mass and vanishes off $D(x,y;j)$. In testing $P_s$ the column-block means of $D(X,y;j)$ give exactly zero error. Pair its residual with $W_s-\widetilde A_s$ and a sign of $X$ at fixed $s,x,y$ to see that the mean absolute error in $X$ is at most $\tau/2$ for large orders. The bound uses $1/d\le2M$.

Clip $\widetilde A_s$ at one. For each refined cell $J_0$ of the partition at $x,y$, its positive excess integrated over the cell is at most
$$
 \left(d^{-1}\mathbb E_i 1_C(i,x)1_{J_0}(H_s i)
                                      -\Pr(j\in J_0)\right)_+ .
$$
Its mean in $s$ is $o(1)$ uniformly by (3) and $\mathbb E_i 1_C(i,x)=d+o(1)$. The cell is independent of $s$. Sum over boundedly many cells, then average over $x,y$. The original mean of $W_s$ is $\mathbb E G/d$ since a uniform base letter makes $H_s^{-1}j$ uniform in the base row. This proves (7). No uniform common partition over internal positions has been taken.

## 5. Sampling independently in the internal columns

For fixed $s$ draw one independent uniform $j_y$ per internal column $y$. Mark the internal cell $(x,y)$ with probability $A_s(x,y;j_y)$, independently conditional on these choices. Its mean density averaged also over $s$ is at least $b/2-o(1)$. Thus with probability at least $b/8$ the density is at least $b/4$ for large orders, including only letters for which the count bound applies. Let the common normalized lower bound at $b/4$ be $c>0$. When $x\ne X$, also $Y\ne y$, and the expected product of marks on this internal box is
$$
   (\mathbb E_j A_s(x,Y;j) A_s(X,Y;j))
   (\mathbb E_j A_s(X,y;j) A_s(x,y;j)).
$$
It is at most the integrand in (6) with $W$ replaced by $A$, using $A\le D$. When $x=X$ the expected actual mark is $\mathbb E_j A_s(x,y;j)$, while the replacement integrand is its square since $A\le D$. Thus if $1/r\le bc/16$, using only the nontrivial boxes gives a lower bound $bc/16$. If $1/r>bc/16$, using only $x=X$ and Jensen gives at least $(bc/16)(b/4)^2$. Take the smaller positive bound $c_0$.

For each factor separately the variables $(s,x,X,Y)$ or $(s,X,x,y)$ have the product law by uniform $t$. Thus (7) costs at most $3\tau+o(1)$ in (6) after the outside factor is removed, with no assumption that $y,Y$ are independent given $s,x,X$. Choose $\tau<c_0/12$, then $\zeta<\sigma_0^2 c_0/12$ for §2. The count on the original marks is bounded below by a fixed positive multiple of $d^2$, proving §1.

The proof is asymmetric. It needs (3) on the base, and supersaturation for each internal table, but it does not require the internal tables to satisfy (Q). Both requirements differ from [extension counting](extension-counting.md).
