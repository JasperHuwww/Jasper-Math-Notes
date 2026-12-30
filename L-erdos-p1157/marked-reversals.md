# Three-step reversals inside marked middle matchings

[PROOF, provisional hand proof for audit] We combine the marked visibility argument of the [parallel thread §§2–5](ramsey/marked-pivots.md) with a restricted comparison and the [fresh flip](fresh-flip.md). We give details since a global hypothesis on reversals is unavailable and both the parity test and the distances between options must be localized.

## 1. Statement

Let $E\subset X\times Y\times Z$ be a partial Latin square with parts of size $n$, $|E|=(1/2+o(1))n^2$, and $N=O(n^2)$ sets of four edges on at most seven points. Denote the shadows by $F,G,H$ on $XY,XZ,YZ$, and their signs by lower case. At $b\in Y$ write $P_b:A_b\to B_b$ for the actual matching from rows to symbols and $T_b$ for its inverse. At $t\in Z$ put $x_b^t=T_b t$ where defined, and $M_t x_b^t=b$.

Take **any** $P\subset X$ and any $D\subset E$ of size at least $\delta n^2$ whose rows belong to $P$, for fixed $\delta>0$. Put
$$
     D_t=\{b:(x_b^t,b,t)\in D\},\qquad V_t=\{x_b^t:b\in D_t\}.
$$
Then
$$
 K(P,D)=\frac{1}{n^4}\sum_{p\in P,t\in Z}
    \sum_{\substack{b,s\in D_t\\p\in A_b\cap A_s}}
      G(x_b^t,P_s p)G(x_s^t,P_b p)
                    \quad\text{has positive lower limit}.        \tag{1}
$$
This is a three-step reversal starting at $p$ with middle letter $t$, and **both edges at that letter in the same mark set** $D$. There is no mark requirement on the other four edges. The constant may depend on $\delta$ and the bound for $N/n^2$. The assertion is uniform over the allowed choices along the sequence.

In particular any positive-density sets of starting rows and middle letters can be prescribed simultaneously. Indeed take $D$ to be the edges with row in the first set and symbol in the second. Its density is bounded below by the cut bound on $G$. One may further require both intermediate columns $b,s$ to belong to a prescribed set if these three restrictions retain a positive density of edges.

The input facts from [half cap §7](half-cap.md) are the $o(n^2)$ cut discrepancies from one half, the angle flip with $o(n^3)$ total exceptions in every orientation and the $O(N)$ cost of distinct-edge angles having two occupied crosses. No conclusion assuming $K_3^Y=o(1)$ is used.

## 2. Comparison and active agreement on the restricted rows

A marked triangle has edges
$$
       (a,s,t),(r,b,t)\in D,\quad (r,s,c)\in E,
                  \qquad F(a,b)=G(a,c)=H(b,c)=0.                 \tag{2}
$$
Write $m_D(a,b,c)$ for the count of **marked** representations of its outer vertices. There are $\Omega(n^3)$ marked triangles. Indeed at each $t$ take pairs from $D_t$, orient them by the occupied cross, and discard exceptional angles in any of the three orientations. Each failed angle determines the triangle. Use $\sum_t|D_t|^2\ge |D|^2/n$. Put
$$
 U_{abc}=\{p\in P\cap A_b:g(p,c)\ne g(a,P_b p)\}.
$$
We claim
$$
       n^{-4}\sum_{\text{marked triangles}}\sum_{p\in U_{abc}} F(p,s)
                                   = K(P,D)+o(1).                \tag{3}
$$
For each $p,t$ the two crossed indicators in (1) may both be replaced by their complements at a uniform cost $o(n^2)$ in the inner sum. The difference is the sum of the two indicators minus one over the square of eligible labels. Each indicator is a restriction of $G$ to a rectangle with injectively relabelled sides. This is the entire balance argument. Orient an eligible pair so that $a=x_s^t,r=x_b^t$ and (2) holds, multiplying by two. At $s$ the angle with the test edge $(p,s,P_s p)$ gives $G(r,P_s p)=1-G(p,c)$ apart from $o(n^4)$ cases, since a bad angle leaves at most $n$ choices of $t$. The other indicator is $G(a,P_b p)$. Averaging the original and the complemented counts proves (3). No symmetry between the marked and unmarked parts is required.

Suppose (1) tends to zero on a subsequence. We first show that for every fixed $M$ only $o(n^3)$ marked triangles have $m_D\le M$. Set $\rho=|P|/n\ge\delta$. At each $a,b$ the average over $c$ of the square of
$$
             n^{-1}\sum_{p\in P\cap A_b}g(p,c)g(a,P_b p)
$$
is $o(1)$ uniformly, by the cut bound on $G$ or its normalized operator norm. On the bounded-multiplicity set the same holds in the unnormalized triangle law, at a loss of at most $M$. Also $|P\cap A_b|=\rho n/2+o(n)$ and $|P\cap A_b\cap A_s|=\rho n/4+o(n)$ in the triangle mean, by applying the cut estimate on $F$ first to $P$ and then to $P\cap A_b$. Each $b,s$ has at most $n$ records. By (3) the product in the sum equals one on the latter intersection with negligible exceptions. Consequently on the bounded-multiplicity set, apart from $o(n^3)$ records,
$$
       g(p,c)=f(p,s)g(a,P_b p)
          \quad\text{on } P\cap A_b\text{ up to }o(n)\text{ errors}.      \tag{4}
$$
All tolerances here and below can be chosen uniformly after a vanishing fraction of deletions.

If there were $\Omega(n^3)$ such records, fix $b$ with $A=P\cap A_b$ of size $\Omega(n)$ and $\Omega(n^2)$ good records. At this $b$ the pairs $a,s$ determine $c$, the pairs $s,c$ determine $a$, and the pairs $a,c$ allow at most $M$ values of $s$ **within the selected records**. The rectangle argument of [three reversals §§2–3](three-reversals.md) applies with this $A$. Explicitly a uniform ordered rectangle in $a,s$ has four labels with pair atoms $O_M(n^{-2})$, and their $g$ columns multiply to one up to $o(n)$ errors on $A$ by (4). A fresh uniform $y$ takes all four labels into $A$ via $T_y$ with positive probability by cut discrepancy of $G$ and two applications of Cauchy–Schwarz to the retained graph. Glue two rectangles at one label with weight $n$ on equality. Joint activation still has positive mass by Cauchy–Schwarz, while the other fifteen cross comparisons between the lists must all be negative by the angle flip. Their product must be positive by the two column relations. Each evaluation on an error row costs $1/n$ over $y$ by injectivity, and the unglued pair atoms remain $O_M(n^{-2})$. This is a contradiction.

Thus $m_D\to\infty$ in probability under the marked triangle law. At fixed $(a,b,c)$ draw a uniform marked representation. The conditional atoms of $s$ are at most $1/m_D$, and its marginal atoms are $O_\delta(1/n)$. Truncate below a sufficiently slowly increasing multiplicity, discarding $o(1)$ mass. Apply [fresh flip (5)](fresh-flip.md) to $U_{abc}$ using (3). This yields
$$
                  \sum_{\text{marked triangles}}|U_{abc}|=o(n^4). \tag{5}
$$
The set $P$ is fixed before sampling the representation. A set of test rows varying with the middle letter would require a new argument at this step.


## 3. Separating options on $P$

We specify the changes needed in [marked pivots §§1–3](ramsey/marked-pivots.md). For $b\in D_t$ and $a\in V_t$, predict $C_b^t(a)=P_b a$ at an actual row and $C_b^t(a)=P_{M_t a}x_b^t$ at a hole. Use arbitrary values when undefined and extend at all actual rows in $P$ by the actual symbol. Define
$$
                 W_b^t(a,p)=f(a,b)g(p,C_b^t(a)).
$$
The following identities hold with $o(n^4)$ exceptions in their respective four indices:
$$
 \begin{split}
 W_i^t(x_j^t,p)&=-W_j^t(x_i^t,p)
             &&(i,j\in D_t,\ p\in P),\\
 W_b^t(a,p)&=-W_b^t(p,a)
             &&(b\in D_t,\ a,p\in V_t\cup(P\cap A_b)).
 \end{split}                                                     \tag{6}
$$
The first follows from the actual cross and its prediction at the opposite position. The second with at least one actual row uses the actual angle or (5). For two visible holes put $r=x_b^t$, $s=M_t a$, $e=M_t p$. Suppose $F(a,e)=1$, the other direction interchanging $a,p$. Put $v=P_e a$. The angle at $e$ gives $g(a,C_b^t(p))=-g(r,v)$. The triangle
$$
            (p,e,t),(a,s,t),(a,e,v)
$$
has **both** its first two edges marked by the visibility of $p,a$. Its extra test edge $(r,s,C_b^t(a))$ has $r\in P$ by the mark at $b,t$. Hence (5) gives $g(p,C_b^t(a))=g(r,v)$. This test and triangle determine all the data, and each bad angle has at most $n$ extensions as in [active gap §3](active-gap.md). This proves (6).

Here are the list bounds with the smaller test set. Fix a small trimming parameter $\epsilon>0$. On both rows and symbols trim the vertices whose sum of conflict costs exceeds $C_\epsilon n$, losing at most $\epsilon n$ of each kind. For symbols $e(c,d)$ counts labels at which both are active and both row-symbol crosses are occupied. For rows take the dual. Each total cost is $O(n^2)$. In particular from a list of length $L$ one may select at least $L/(1+C_\epsilon/\beta)$ elements with each distinct pair cost at most $\beta n$, for any fixed $\beta>0$.

For $U\subset P$ define $Y_c(U)=\{y:T_y c\in U\}$ with undefined values excluded. For $c\ne d$ we have
$$
     |Y_c(U)\cap Y_d(U)|\le e(c,d)+
                         2\#\{p\in U:g(p,c)\ne g(p,d)\}.         \tag{7}
$$
Indeed any missing cross costs one difference on a matched row, usable only once per symbol. There is also the dual estimate for rows on a set of symbols.

For a hole $a\in P\setminus A_b$ allow a retained $c\notin B_b$ with retained $a$, $|U_{abc}|\le\tau_n n$, and
$$
 |Y_c(P\cap A_b)|=\rho n/4+o(n),\qquad
 \sum_{z\in P_b(P\cap A_b)}G(a,z)=\rho n/4+o(n).
$$
Take $\tau_n\downarrow0$ slowly. These size estimates hold except on $o(n^2)$ pairs $b,c$ and $a,b$ by the cut bounds at each fixed $b$. We lose $O(\epsilon n^3)+o(n^3)$ marked triangles by (5) and the upper bound $n$ per outer pair.

The following elementary list argument will be used several times. If on a fixed set $U$ all list elements have $|Y_c(U)|\ge h n$ and pairwise differences on $U$ at most $r n$, with $2r+\beta<h^2$, the list has bounded length depending on $h,r,\beta,\epsilon$. On the greedy sublist above, the mean intersection divided by $n$ is at least $h^2$ by Cauchy–Schwarz, and at most $2r+\beta$ plus the repetition probability by (7). The dual holds as well. In particular at fixed $b,c$ only $O_{\epsilon,\delta}(1)$ rows $a$ are allowed, by the dual argument on $P_b(P\cap A_b)$ with errors $2\tau_n n$.

Choose $\kappa_0=\delta^2/1000$. Trim also symbols atypical on $P$ at a cost of $o(n^3)$ records. Each retained symbol has $O_{\epsilon,\delta}(1)$ partners within $\kappa_0 n$ differences on $P$, by the list argument with $h=\delta/3,r=2\kappa_0,\beta=\kappa_0$. For fixed $0<\eta<\kappa_0$, take all pairs at distance at least $\eta n$ on $P$ which are either this close or have $e(c,d)>\kappa_0 n$. There are $O_{\epsilon,\delta}(n)$ pairs. For each, the number of $b$ with agreement up to $2\tau_n n$ on $P\cap A_b$ is $o_\eta(n)$ uniformly by the cut estimate on $F$ at the difference set in $P$. Delete both symbol positions at these $b$. Thus only $o_{\epsilon,\delta,\eta}(n^3)$ further records are lost.

Choose maximal $\eta n$-separated lists on $P$ at every hole. Different representatives now differ on more than $\kappa_0 n$ rows of $P$ and have $e(c,d)\le\kappa_0 n$. The number of representatives is at most a constant $L=L(\delta)$ **independent of $\epsilon$**. In fact apply (7) on $P\cap A_b$ directly to all representatives. This gives
$$
        (\delta/5)^2\le\kappa_0+4\tau_n+1/L'
$$
for list size $L'>0$ and all sufficiently large $n$. An empty list can be given a dummy singleton. On actual rows take the singleton actual symbol. Let $\epsilon,\eta$ tend to zero slowly after the estimates below at fixed parameters. Replacing the predictions by representatives gives $R_b^t(a)$ and corresponding signs $\widetilde W$. It costs $o(n^4)$ evaluations with $p\in P$, by the $o(n^3)$ discarded records and the $\eta n$ approximation on each retained record. Thus (6) still holds in mean.

For any fixed $\lambda>0$, uniformly for every $U\subset P$ of size at least $\lambda n$, except for $o(n^2)$ positions $b,a$, any two different options at that position differ on at least $\kappa n$ rows of $U$, where $\kappa=\lambda^2/1000$. Indeed discard $o(n)$ symbols with $|Y_c(U)|<\lambda n/3$ by the cut bound. These affect $o_\epsilon(n^2)$ genuine positions by the bounded number of rows at $b,c$. The remaining close pairs on $U$ number $O_{\epsilon,\lambda}(n)$ by the list argument. For each such pair of representatives the difference on $P$ exceeds $\kappa_0 n$, so only $o(n)$ labels $b$ admit the pair and each admits $O_{\epsilon,\delta}(1)$ rows. This proves the claim upon slow diagonal selection, with exceptional positions depending on $U$.

## 4. Reusing the marked visibility argument

For clarity we detail how the finite-colour step of [marked pivots §§3–5](ramsey/marked-pivots.md) applies. Put $d=\delta/32$, $\lambda=d^2/4$ and use the preceding separation at this $\lambda$. At each $b$ draw $h$ uniform test rows of $X$ independently. For a mark at $b,t$ record the state of $R_b^t$ at each visible test and zero for invisibility. This uses $q=(L+1)^h$ colours. Ignore $|V_t|<dn$. The expected number of positions $b,t,a$ with two options undistinguished on these visible tests is at most
$$
          L^2(1-\kappa)^h n^3+o(n^3).
$$
This uses the uniform separation on $U=V_t$ separately for each $t$. Choose $h$ fixed to make the coefficient below $\delta\kappa/100$. The number of skew failures on visible rows against visible tests is $o(n^3)$ in expectation. By averaging and trimming keep at least $\delta n^2/2$ marks with at most $\kappa n/4$ undistinguished rows and $o(n)$ skew failures per mark. At a common label $b$ of two same-colour letters $t,u$, at most $\kappa n/4+o(n)$ common visible rows can have different representatives, by skew against the identical test states. If $|V_t\cap V_u|\ge\lambda n$, each such difference outside $o(n^4)$ exceptions in $b,t,u,a$ is distinguished on at least $\kappa n$ common rows. At least $\kappa n/2$ have identical states, giving that many skew errors across the two letters. The error budget with one extra letter is $o(n^5)$. Hence the two assignments coincide on the common visible rows outside $o(n^4)$ cases.

The selection in [marked pivots §4](ramsey/marked-pivots.md) uses only the visibility matrix $1_{a\in V_t}$ on $X\times Z$, the retained marks, $d,\lambda$ and the fixed number $q$. It applies unchanged since $V_t\subset P$. In particular, with $\gamma=d/q$, it gives $\Omega(n^2)$ retained marks $D'$ with letters in a single $T$ of linear size and rows in $R\subset P$. Each retained colour class at a label has at least $\gamma|T|$ members. Each retained letter misses sufficient common visibility with at most $\gamma|T|/8$ letters of $T$. For any $S\subset T$ of size at least $\gamma|T|/2$, all but $o(n^2)$ pairs in $R$ see $\Omega(n)$ common letters in $S$, uniformly in $S$. The two-scale choice in that proof is important because the marked matrix need not be cut-uniform.

For same-colour $t,u$ at $b$ in $D'$, and $a\in R\cap V_t,p\in R\cap V_u$, this gives
$$
                     W_b^t(a,p)=-W_b^u(p,a)                      \tag{8}
$$
outside $o(n^5)$ choices. Indeed take the common colour class minus the letters with insufficient intersection with either $V_t$ or $V_u$. Through a common visible letter $z$ in this set use agreement at $a$ between $t,z$, skew at $z$, and agreement at $p$ between $z,u$. The cost of the three errors is $o(n^6)$ before dividing by the $\Omega(n)$ choices of $z$. The total cost of undoing the representative replacement is $o(n^5)$.


## 5. The diagonal

Write $D'_t$ for the middle labels of the surviving marks. At each $t$ count $i,j\in D'_t$ with $F(x_j^t,i)=1$. The sum is $\Omega(n^3)$ by Cauchy–Schwarz and the angle flip at $t$. Squaring at fixed $i,j$ and colour at $j$ gives $\Omega(n^4)$ choices of $i,j,t,u$ with both directed pairs and equal colours at $j$. For $x=x_j^t,p=x_j^u,v=P_i x,w=P_i p$, impose
$$
                          g(p,v)=-g(x,w).                        \tag{9}
$$
This costs $o(n^4)$ choices by the angle at $i$, leaving $j$ free. Put $J_{tu}=\{k\in D'_t\cap D'_u:\text{equal colours at }k\}$. For $k\in J_{tu}$ we have
$$
\begin{aligned}
 g(x_k^u,v)&=W_i^t(x_j^t,x_k^u)
       =-W_j^t(x_i^t,x_k^u)= W_j^u(x_k^u,x_i^t)\\
       &=-W_k^u(x_j^u,x_i^t)= W_k^t(x_i^t,x_j^u)\\
       &=-W_i^t(x_k^t,x_j^u)= W_i^t(x_j^u,x_k^t)=g(x_k^t,w)
\end{aligned}                                                     \tag{10}
$$
with $o(n^5)$ exceptions. Each first change of sign uses (6) on a test in $P$, leaving at most $n$ choices of a letter and its incident label for that test row. The first two second changes use (8) at $j,k$ on visible rows of $R$, with the two free labels recovered by injections at $t,u$. The final change uses (6) at $i$, where $x_j^u$ is actual and in $P$, leaving $u$ free. This verifies all row restrictions.

As $j\in J_{tu}$, discarding $|J_{tu}|<\zeta n$ costs at most $\zeta n^4$. Choose $\zeta>0$ small and keep rectangles with $o(n)$ exceptions in (10), at a uniform tolerance. For $X_{tu}=\{x_k^t:k\in J_{tu}\}$ impose $|Y_w(X_{tu})|\ge\zeta n/3$ and trim $w$ to conflict degree $O(n)$ at a sufficiently small fixed loss. Indeed each $t,u,w$ has at most $n$ representations, since $j$ gives $p$ and thus $i$, and the cut bound on $G$ controls the first deletion. Still $\Omega(n^4)$ rectangles remain. For fixed $t,u,v$ the columns $g_w$ agree up to $o(n)$ on $X_{tu}$ by (10), so the list argument of §3 bounds the number of $w$ by a constant. For each of the $O(n^3)$ resulting arrays $t,u,v,w$, **every** realizing $j$ is an exceptional $k$ for the endpoint equality in (10) by (9). The exceptional set is determined by the array alone and has size $o(n)$. Each $j$ determines $i$, giving $o(n^4)$ realizations in all. This contradicts the lower bound and proves (1).

## 6. Consequences

There are $\Omega(n^4)$ distinct simple six-edge supports with these restrictions and opposite output signs in row $p$, by the unrestricted error and collision counts of [reverse words (1)](reverse-words.md) and [odd extension §5](odd-extension.md). Each actual edge lies on $O(n^2)$ ordered witnesses, so one may retain $\Omega(n^2)$ edge-disjoint supports. For any fixed colouring of the edges one can require both middle edges to have the same colour by taking a largest colour class of $D$.

More locally, for **almost every** actual edge the number of ordered witnesses in which it is the first of the two middle edges, divided by $n^2$, stays away from zero in probability. Otherwise a positive-density subfamily of edges with vanishing such counts contradicts (1) with that subfamily as $D$ and $P=X$. This holds within each dense $D$ at any fixed $P$ containing its rows by taking the contrary subfamily inside $D$. Likewise the normalized counts at starting rows and at middle letters separately stay away from zero in probability by the rectangle consequence of (1). These are iterated lower-tail statements, with the tolerance tending to zero after the upper limit in $n$.

This argument leaves open a lower tail on arbitrary pairs $(p,t)$. A dense set of pairs need not contain a dense product set, and the proof of (5) uses a common test set before resampling.

