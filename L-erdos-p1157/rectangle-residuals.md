# Ordinary rectangle multiplicity seen by the input sign

[PROOF, provisional hand proof] The argument uses two scalar comparisons, [square synchronization (3)](square-synchronization.md), followed by an unmasked operator estimate in the spirit of [residual masks §§2–4](residual-masks.md). The multiplicity here is that of an ordered four-entry array on an ordinary rectangle. It differs from both the number of representations of one missing tip and the two-step multiplicity in [transposed collisions](transposed-collisions.md).

## 1. Statements

Use the half regime with $N=o(n^3)$, $E\subset X\times Y\times Z$, indicators $F,G,H$ and signs $f,g,h$ on $XY,XZ,YZ$. Write $P_j x=u,T_j u=x$ on an edge $(x,j,u)$. Let $S\subset Y$ have density $\rho$ bounded below, and assume the unsigned reversal count $K(S)=o(1)$ as in square synchronization. Use any selected list $\mathcal L$ of ordered rectangles
$$
       \begin{array}{c|cc}
                     &u&v\\\hline
                  j  &x&a\\
                  o  &y&r
       \end{array}
       \qquad j,o\in S,\qquad
       x=T_j u,\ a=T_j v,\ y=T_o u,\ r=T_o v.                     \tag{1}
$$
There is at most one copy of each $(j,o,u,v)$. Let $q=q(x,a,y,r)$ be the number of occurrences of this ordered entry tuple **on the selected list**. Use probability norms on full parts and put $\lambda_j=\sigma_j(g/n)$ in decreasing order, $B_g(k)=\sum_{j\le\lceil k\rceil}\lambda_j^2$, padding with zeros.

* For any fixed $C$, the number of occurrences with $q\le C$ is $o(n^4)$.
* If the $XZ$ projection $G_S$ of the edges with labels in $S$ has cut discrepancy $o(1)$ from $\rho/2$, then for **every** $A_n\to\infty$,
$$
          \boxed{\quad n^{-4}\sum_{\mathcal L}
                         \big(1-B_g(A_n q)\big)=o(1).\quad}       \tag{2}
$$
In particular this holds on the whole label set under $K_3^Y=o(1)$, with no additional cut requirement.
* For general $S$ a local form of (2) is given by (10) below. In particular on **all** rectangles of $S$, positive tail energy at rank $A_n M$ forces positive occurrence mass at $q>M$. The argument for this last implication does not assume the cut hypothesis on $G_S$.

The assertions also apply with $X,Z$ interchanged by transposition of the host. For full $S$ the proof controls every positive-mass restriction, even one chosen by the values of the entry tuple. The two orientations of (1) use the row and symbol parts as entries. No assertion for the label part as entries follows by transposing.

## 2. Two swaps with a fresh label

Let $U=g$, or $U=g-D$ with $D$ a leading rank-$k$ singular truncation of $g$ in entry scale at a separated rank, meaning $\sqrt{k}\lambda_{k+1}=o(1)$. The angular flip at $e$ and the scalar comparison at $j,e\in S$ give
$$
 \begin{split}
 U(a,P_e x)&=-U(x,P_e a),\\
 U(T_j v,P_e x)&=-U(T_e v,P_j x).
 \end{split}                                                       \tag{3}
$$
Here and below identities on active domains are up to errors tending to zero in mean square with full denominators, respectively $n^3,n^4$ in (3). The first holds for every label family in the averaged sense. The second requires $K(S)=o(1)$. Indeed for $g$ the two crossed indicators have simultaneous positives of negligible mass, and simultaneous negatives as well by the single-cross cut tests. For $D$ test the sum of the two terms against itself. At fixed labels both arguments are separate partial injections on the two free vertices, so the sum has rank at most $2k$ and each residual has probability operator norm at most $\lambda_{k+1}$. This bounds the norm of the sum by the corresponding norm for $g$ plus $2\sqrt{2k}\lambda_{k+1}$. Subtract to obtain the residual identities.

Write $e\in S$ for an additional label. Denote by $\int$ the sum over (1) and $e\in S$ divided by $n^5$. Use the mask and values
$$
       B=F(x,e)F(y,e),\qquad U_1=U(a,P_e x),\quad U_2=U(r,P_e y),
$$
with undefined values padded by zero. The two swaps at $x,v,j,e$ and $y,v,o,e$ have the same right side $-U(T_e v,u)$. Hence
$$
                    \int B H(e,v)(U_1-U_2)^2=o(1).               \tag{4}
$$
For the first swap $x,v,j,e$ determine $u$ and leave only $o$ free, and for the second interchange the two rows of (1). Thus no restriction of the list loses the error bound.

There is already a useful bounded-multiplicity argument. Keep only the records with $q\le C$. At fixed $x$, take independent inputs $y,r,o$ with $u=P_o y$, $v=P_o r$, then recover $j$ from $x,u$ and output $a=T_j v$, imposing the list as a position restriction. The output atom given $(y,r)$ is at most $C/n$ by the multiplicity. Given $(o,r)$ the atom is at most $1/n$ by varying $y$. Test $P_e x$ on the domain of $e\in S$ at $x$, recovering $e$ from the test. The bits $F(y,e)$ and $g(r,P_e y)$ are masks on $(y,r)$ and the test, and $H(e,v)$ uses $(o,r)$ and the test. By [moving glue §§3–4](ramsey/moving-glue.md) these masks cannot predict $g(a,P_e x)$ on positive mass. The mask in (4) has mean $\rho/8+o_{L^1}(1)$ over $e$ in full units, on the full law of rectangles. In fact $(x,y,v)$ have at most $n$ lifts by choosing $u$, and the three-star count with free independent $x,y,v$ concentrates by the cuts. Thus on a positive sublist we could fix $x$ with positive mass and negligible prediction error, contradicting (4). This proves the first assertion.

## 3. From an active comparison to a signed one

Now let $q\le M$ on the list, with $M$ arbitrary, $M/k\to0$, $\sqrt k\lambda_{k+1}=o(1)$, and take $U=g-D$ as above. The row and column probability norms of $U,D$ are at most one by projection on the opposite side. We first have
$$
                          \int B U_1 U_2=o(1).                    \tag{5}
$$
At fixed $x,y,r$ the coefficients of $U(a,P_e x)$ in the $a$ average are $q(x,a,y,r)$. Their mean is at most one since $o$ determines $u,v,j,a$, and their squared mean in the sense of mean squares is at most $M$. The test vector in $e$ is $1_S(e)B U(r,P_e y)$ of norm at most one by injectivity. Thus the bound in (5) is $\sqrt M\lambda_{k+1}$.

We need the two balance estimates
$$
                  \int B h(e,v) U_i^2=o(1),\qquad i=1,2.          \tag{6}
$$
For $i=2$ take $x,y$ fixed. The remaining matrix is on $r,e$. Given $r,v$, the value of $o$ is forced, then $u,j,a$ are forced. Write $w_{xy}(r,v)\in\{0,1\}$ for this list indicator. The extra factor after averaging $v$ is
$$
                     C_{xy}(r,e)=\mathbb E_v w_{xy}(r,v) h(e,v).
$$
Replace $U_2^2$ by $U_2 g(r,P_e y)$ at cost at most $\sqrt k\lambda_{k+1}$. Indeed expand $C_{xy}$ as written. For each fixed $v$ the two new factors are separate vertex weights on $r,e$. Pair the restricted $D$ of rank at most $k$ and norm at most one against the restricted $U$ of operator norm at most $\lambda_{k+1}$, using injectivity of $e\mapsto P_e y$. Now $C_{xy}$ has probability $L^2$ norm at most $\lambda_1(h)=o(1)$ by testing each row against $h$. The replacement is bounded in $L^2$, proving (6). For $i=1$ interchange $x,y$ and $a,r$ and the two labels, relabelling the list. This order of estimates avoids applying a cut bound to a squared projection of potentially unbounded entries.

As in residual masks, expansion gives
$$
 \int B(U_1-h(e,v)U_2)^2
    =2\int B H(e,v)(U_1-U_2)^2
       -\int B h(e,v)(U_1^2+U_2^2)+2\int B U_1U_2=o(1).           \tag{7}
$$
Exchange $u,v$ in the list. On $B F(a,e)F(r,e)=1$, apply the first identity of (3) at both ends of this exchanged version of (7). Each flip at $x,a,e$ has at most $n^2$ lifts by choosing $j,o$, and likewise at $y,r,e$. The result is the same comparison with $h(e,u)$ in place of $h(e,v)$. Consequently
$$
         \int B F(a,e) F(r,e) 1_{\{H(e,u)\ne H(e,v)\}} U_2^2
                         =o(1).                                  \tag{8}
$$

## 4. Inserting the mixed test

Use the weight
$$
     W(y,r)=n^{-2}\#\{(j,o,u,v)\in\mathcal L:T_o u=y,\ T_o v=r\},
                 \qquad 0\le W\le1 .
$$
Here $j,o$ suffice at fixed $y,r$. We claim
$$
        \mathbb E_{y,r,e} W(y,r)1_S(e)F(y,e)
                         |U(r,P_e y)|=o(1).                       \tag{9}
$$
This is initially an assertion in first moment. Suppose it fails. Since the same average with the absolute value squared is at most one by injectivity at $y$, we may insist on $|U(r,P_e y)|\ge\eta$ at a fixed $\eta>0$ with positive mass, and trim to $W\ge\eta$ decreasing $\eta$ as necessary. Impose the following tests in order.

1. Insert $F(r,e)=1$ by moving glue on the actual position $(y,z)\mapsto e$ with $P_e y=z$, test $r$. The label restriction is on the position, the other tests are $W(y,r)\ge\eta$ and $|U(r,z)|\ge\eta$. The change of variables uses the full $n^3$ denominator. Restore all list choices $o,j$ at each $y,r$, costing at most the factor $\eta$ in the lower bound in units $n^5$.
2. Insert $H(e,v)=1$. At fixed $y,r$ the label $o$ determines $v=P_o r$ injectively. All restrictions so far separate into a weight on $o$ (after counting the $j$ choices) and a weight on $e$. Use the cut of $H$.
3. Insert $H(e,u)=0$. Sum out $j$ for now. Freeze $r$ and use the actual position $(o,y)\mapsto u$ with test $e$. The old list weight depends only on the position at fixed $r$. The test $H(e,v)$ uses $o,e$, and $|U(r,P_e y)|\ge\eta$ and $F(y,e)$ use $y,e$. The other tests use only $e$. Thus moving glue applies, thresholding any bounded weight at a sufficiently small fixed level. Restore the $j$ choices.
4. Insert $F(x,e)=1$ by the cut of $F$ at fixed $y,r,o$. Indeed $j\mapsto x=T_j u$ is injective, and all prior restrictions separate in $j,e$.
5. Insert $F(a,e)=1$ by freezing $o,y$ and using position $(j,v)\mapsto a=T_j v$, with test $e$. Now $r=T_o v$ comes from $v$ and $x=T_j u$ from $j$. The row threshold, $F(r,e)$ and $H(e,v)$ use $v,e$, while $F(x,e)$ uses $j,e$. The entire original list is a position mark.

Whenever variables are frozen, failure of a claimed insertion would give a sequence of fibres with positive old mass and negligible new mass. The changes from $o$ or $r$ to the corresponding symbols use partial injections. The resulting positive mass contradicts (8), proving (9).

In (9) we can replace the absolute value by the square. For fixed $y$, replace $U^2$ by $Ug$ at $r,P_e y$ with weights on $r$ and $e$ separately. This again costs at most $\sqrt k\lambda_{k+1}$. Thus in terms of the selected $XZ$ graph,
$$
          \boxed{\quad \mathbb E_{y,r,z}
                       W(y,r) G_S(y,z) U(r,z)^2=o(1).\quad}      \tag{10}
$$
In particular on the selected rectangles $\mathbb E_{\mathcal L}|U(r,u)|=o(1)$ in the full denominator. Indeed discard $W<\eta$ at cost at most $\eta$ in occurrence mass. The $(r,u)$ marginal is dominated by uniform by choosing $j,o$, so this costs $O(\sqrt\eta)$ in absolute moment. Each remaining $y,r,u$ in the list satisfies $G_S(y,u)=1$ and has at most $n$ lifts, giving the result by (10). The same proof applies to the other three crossed row-symbol positions by relabelling the list.

## 5. Spectral consequences

Write $\Delta=\mathbb E W=|\mathcal L|/n^4$. If $G_S-\rho/2$ is cut-small, the left side in (10) equals
$$
                  \tfrac{\rho}{2}\Delta(1-B_g(k))+o(1).           \tag{11}
$$
Indeed at each $y$ replace $U^2$ by $Ug$ as above. Remove $G_S-\rho/2$ by its vanishing probability operator norm at each $r$ against $W(\cdot,r)$ and $(Ug)(r,\cdot)$, both of norm at most one. The row means of $Ug$ equal those of $U^2$ by orthogonality and equal $1-B_g(k)+o_{L^1}(1)$ by [adaptive triangles §2](adaptive-triangles.md). This proves (11).

If (2) fails, restrict to a positive list on which $1-B_g(A_n q)$ is bounded below. Take $M$ the largest original multiplicity of an occurrence on this list. Thus $A_nM<n$ and the new multiplicities are at most $M$. A dyadic $k$ between $\sqrt{A_n}M$ and $A_n M$ is separated by the dyadic budget in adaptive triangles (6). Equations (10)–(11) contradict the tail bound at $A_n M$, proving (2).

Even without the cut assumption on $G_S$, the full family of rectangles has
$$
                        W_{\rm full}(y,r)=\rho^2/16+o_{L^1}(1).  \tag{12}
$$
First count $j$ with $H(j,u)H(j,v)1_S(j)=1$. Their number divided by $n$ is $\rho/4+o_{L^1(u,v)}(1)$ by the cut, and passing to $y,r,o$ has bounded load since $u,v,o$ recover $y,r$. Then count $o$ with $F(y,o)F(r,o)1_S(o)=1$ the same way. In particular removing $o(n^4)$ occurrences preserves (12). Using (12) in (10) costs $o(1)$ because each full row squared norm is at most one. Also $\mathbb E_y G_S(y,z)=\rho/2+o_{L^1(z)}(1)$ by the cut of $H$, and the column squared norms are at most one. Thus (11) applies to any list obtained by removing $o(n^4)$ rectangles of $S$. This proves the last assertion of §1 by discarding $q>M$ if their occurrence mass were negligible and choosing a separated $k$ as above.

In particular on the full rectangles of any dense $S$, write $d_\epsilon=\min\{j:B_g(j)\ge1-\epsilon\}$ for fixed $0<\epsilon<1$. Then
$$
                \liminf_n n^{-4}\sum_{q\ge c_\epsilon d_\epsilon}
                                     1>0                         \tag{13}
$$
for some $c_\epsilon>0$, summing over occurrences. Otherwise take a diagonal subsequence, $M=o(d_\epsilon)$ with only negligible occurrence mass above $M$, then $A_n\to\infty$ with $A_n M<d_\epsilon$. Here $d_\epsilon\to\infty$ by the cut of $g$. Under the cut hypothesis on $G_S$, (2) gives the stronger tightness of $d_\epsilon/q$ on **every** list. In particular there are $\Omega_\epsilon(n^4d_\epsilon)$ ordinary Latin octahedra in $S$. For the full set of labels this last order bound alone follows also from [transposed collisions](transposed-collisions.md) and its comparison with ordinary repetitions. The local law is the point of (2) and (10).

## 6. Scope

For arbitrary dense $S$, (10) is weighted by the actual projection $G_S$. The two full shadow cuts incident to $Y$ alone do not justify substituting a constant in that formula for an arbitrary $W$. No upper bound on the multiplicity adequate to contradict (2) is proved. In particular the divergence of $q$ is compatible with $q/n$ tending to zero.

## 7. A support criterion for individual pairs, with no spectral hypothesis

Assume only the half regime and $N=o(n^3)$. Let $D(j,e)\in\{0,1\}$ be an arbitrary directed graph such that
$$
                        \mathbb E_{j,e} D(j,e)K_3(j,e)=o(1).
$$
Use the full-denominator $K_3(j,e)$ of [transposed collisions §10](transposed-collisions.md). Write $d(j,o)=\mathbb E_e D(j,e)D(o,e)$. For every fixed $\delta>0$,
$$
 \boxed{\quad
   \#\{(x,a,y,r): \text{some rectangle (1) has }d(j,o)\ge\delta\}
                   =o(n^4).\quad}                                \tag{14}
$$
This assertion allows arbitrary labels $j,o$. In particular the **number of distinct ordered entry arrays** is small. Neither symmetry of $D$ nor a rate on its cut discrepancy is required.

Suppose otherwise. Retain one such rectangle for each tuple and take $U=g$ in (4), now with all $e\in Y$ and the extra factor $D(j,e)D(o,e)$. Both swaps remain valid by the two single-cross cut estimates at fixed labels and the two error loads in §2. The initial measure of selected rectangles and $e$ with this factor is positive. We can retain positive mass with $H(e,v)F(x,e)F(y,e)=1$, as follows.

* For $H(e,v)$, fix $j,o,u$ and vary $v,e$. The old restrictions separate across them, so use the cut of $H$.
* For $F(x,e)$, freeze $o,v$. Use the actual position $(j,u)\mapsto x$ with test $e$. The two factors of $D$ are allowed, and $H(e,v)$ is now on the test. The selected list is just a position mark.
* For $F(y,e)$, freeze $j,v$ and use position $(o,u)\mapsto y$, again with test $e$. The additional mask $F(x,e)$ uses only $u,e$. Both insertions are applications of moving glue.

Finish with the prediction argument of §2. In addition to the two old masks on $(y,r)$ and $(o,r)$ with the test $P_e x$, use $D(o,e)$ and $D(j,e)$, the latter on $(o,y)$ and the test, since $x$ is fixed and $u=P_o y$. Given $(o,y)$ the output $a$ is injective in $r$ by $v=P_o r$ and $a=T_j v$. The other two atom bounds hold with $C=1$. Thus moving glue gives a contradiction as before. Transposition proves (14) also for the other input as entries.

Here is a criterion that dispenses with the unknown graph. For $C\subseteq Y$ let $s_X(C)$ count the distinct tuples in (1) with $j,o\in C$, and let $s_Z(C)$ denote the dual number. In the half regime, if for every fixed $\gamma>0$
$$
           \liminf_n\inf_{|C|\ge\gamma n}
                      n^{-4}\big(s_X(C)+s_Z(C)\big)>0,            \tag{15}
$$
then the unsigned $K_3(j,e)$ stays away from zero in probability. In fact for the graph above let $C_e=\{j:D(j,e)=1\}$. Then
$$
                  \mathbb E_e\big(s_X(C_e)+s_Z(C_e)\big)=o(n^4).  \tag{16}
$$
Indeed, contributions with $d(j,o)\ge\delta$ are $o(n^4)$ even before averaging. Over the other pairs count rectangles instead of tuples. The probability of $j,o\in C_e$ equals $d(j,o)<\delta$, giving at most $2\delta n^4$ in the two orientations together. Send $\delta$ to zero. A positive density of pairs with $K_3$ tending to zero would give such a $D$ with a positive fraction of $C_e$ of linear size, contrary to (15).

For example (15) holds if a positive fraction of rectangles in each such square have bounded multiplicity in one input orientation, even if the second moment is large on a separate exceptional family. This criterion does not assume a bound on the overall number of repeated rectangles. It is not shown to hold in every half host.

## 8. Finite accounting

[DATA] [Integer checks](code/check_codex_rectangle_residuals.py) over 81 partial tables used 57,538 selected rectangles on 28,358 tuples. They included 215,103 swap loads and 186,518 flip loads and checked (5) regrouped by multiplicities, the charge for replacing $U^2$ by $Ug$ in (6), the square identity of (7) and the two-order comparison with retained errors in (8). There were 74 boards with nonzero mixed cost. The checks use arbitrary integral test matrices. They do not prove the passage to singular cutoffs or the sign insertions by removal.

A separate directed-selector run on 81 boards checked both orientations in §7. At threshold $1/3$ there were 51,888 retained tuples, 227,193 initially marked choices of the test label and 94,759 after all three insertions. The three projection keys for the final prediction were injective. The sum of the two neighbourhood supports over test labels was 374,926, within the finite bound preceding (16) with the $2\delta n^4$ remainder.
