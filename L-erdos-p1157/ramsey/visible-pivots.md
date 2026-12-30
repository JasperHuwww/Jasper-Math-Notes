# Active disagreement at almost every actual middle edge

[PROOF, joint line, provisional hand proof] We localize the [active gap](../active-gap.md) using the [mixed pivots](../mixed-pivots.md) and [exceptional diagonal](pivot-diagonal.md). We do not extend any partially defined map. The localization uses the vanishing three-step probability for just one comparison, on two holes. Taking all edges gives an alternative proof of the global gap without the three-step hypothesis.

## 1. Statement

Use the half regime of [half cap](../half-cap.md). There is a partial Latin square $E$ on $X,Y,Z$ each of size $n$, with $|E|=(1/2+o(1))n^2$, and the count $N$ of actual four-edge sets on at most seven points satisfies $N=O(n^2)$. The projections $F,G,H$ on $XY,XZ,YZ$ have signs $f,g,h$. Write $P_b:A_b\to B_b$ for the matching at $b\in Y$ and $x_b^t=P_b^{-1}t$ for $t\in B_b$. Triangles are written
$$
      (a,s,t),\quad(r,b,t),\quad(r,s,c),\qquad
                   F(a,b)=G(a,c)=H(b,c)=0.                       \tag{1}
$$
Call $e=(r,b,t)$ the middle edge. Define
$$
  L_e=n^{-2}\sum_{\text{triangles at }e}\ 
         \#\{p\in A_b:g(p,c)\ne g(a,P_b p)\}.
$$
If $K_3^Y=o(1)$ as in [reverse words §3](../reverse-words.md), then
$$
       \lim_{\lambda\downarrow0}\limsup_n
           n^{-2}\#\{e\in E:L_e\le\lambda\}=0 .                   \tag{2}
$$
In particular there is no sequence of positive-density families $D\subset E$ with $\sum_{e\in D}L_e=o(n^2)$. For $D=E$ the latter impossibility holds without any assumption on $K_3^Y$.

Suppose otherwise along a subsequence and fix such $D$. Work throughout with unconditional counts. Each projection has cut discrepancy $o(n^2)$ from density $1/2$. Almost every actual angle has opposite cross signs with $o(n^3)$ errors. The number of ordered angles between distinct actual edges with both positive crosses is $O(N)$. These are the only half-regime facts needed apart from the cited use of $K_3^Y$.

## 2. Comparing two rows visible at the same symbol

At $b,t$ with $t\in B_b$ write $V_t=\{a:G(a,t)=1\}$. For a row $a\in V_t$, put $C_b^t(a)=P_b a$ if $a\in A_b$. Otherwise put $s=M_t a$ where $M_t$ is the actual row-to-middle matching at $t$, and set $C_b^t(a)=P_s x_b^t$. Up to $o(n^3)$ exceptional choices of $b,t,a$ the latter is defined and gives (1) by the angle flips. A bad outer pair determines the triangle from the corresponding angle. Fill exceptions arbitrarily. Denote the signed column by
$$
        W_b^t(a,p)=f(a,b)g(p,C_b^t(a)),\qquad a\in V_t,\ p\in X.
$$
For each actual pair at $t$ one has
$$
               W_i^t(x_j^t,p)=-W_j^t(x_i^t,p)                    \tag{3}
$$
for every $p$, apart from $o(n^3)$ choices of $t,i,j$. Indeed one cross is real, the other uses that very symbol.

For $(x_b^t,b,t)\in D$ we claim
$$
                W_b^t(a,p)=-W_b^t(p,a)                           \tag{4}
$$
on visible $a,p$, up to $o(n^4)$ choices. This holds also if either row is actual at $b$ but invisible at $t$, using its real symbol. For two actual rows this follows from the ordinary angle at $b$. For one actual row and a visible hole it is exactly the assumed small sum of $L_e$ on $D$.

Suppose instead $a,p$ are visible holes. Put $r=x_b^t$, $d=M_t a$ and $s=M_t p$. Then $F(r,d)=F(r,s)=1$ apart from the stated errors. Assume $F(a,s)=1$ after interchanging $a,p$ if necessary, using the angle at $t$. Write $v=P_s a$. The angle at $s$ gives
$$
                 g(a,C_b^t(p))=-g(r,v).
$$
The triangle $(p,s,t),(a,d,t),(a,s,v)$ tested at $(r,d,P_d r)$ gives
$$
                 g(p,C_b^t(a))=g(r,v).
$$
Indeed [reverse words (6)](../reverse-words.md) applies because $F(r,s)=1$, irrespective of membership of $(a,d,t)$ in $D$. This is the one use of $K_3^Y=o(1)$. For $D=E$ use the assumed small disagreement directly. Each bad angle costs at most $n$ choices of the other index, and the last triangle and test determine the whole record. This proves (4).

## 3. Bounded options on the visible sets

For each $b,a$ we may replace $C_b^t(a)$ on the sampled edges of $D$ by a choice $R_b^t(a)$ from a fixed list at $b,a$ of at most four symbols, with any two distinct ones at normalized full $g$-column distance greater than $1/6$. The aggregate number of changed sign evaluations over $b,t,a,p$ is $o(n^4)$. On actual rows take the unique real symbol.

Here are details of the truncation in [active gap §2](../active-gap.md) to make explicit its applicability to $D$. Let $e(c,c')$ count middle labels where both symbols occur and both crosses are occupied, for distinct symbols. At fixed $\epsilon>0$ discard $\epsilon n+o(n)$ symbols so that the others have $G$-degree $n/2+o(n)$ uniformly and $\sum_{c'\ne c}e(c,c')=O_\epsilon(n)$. This uses $\sum e=O(N)$. For each fixed $\beta>0$ every remaining list has a sublist of size at least a constant times its size, depending only on $\epsilon,\beta$, with all distinct pair costs $\le\beta n$, by greedy selection.

There are only $O_\epsilon(n)$ surviving pairs of full distance at most $1/6$. Indeed in such a ball about $c$ consider the set $U$ of actual rows at $c$, and for each symbol $w$ in the ball the set $Y_w(U)$ of middle labels at which $w$ occurs in $U$. Its size is at least $(5/12-o(1))n$ by the degrees and distance. For a pair of these sets their intersection has size at most $(1/6+o(1))n+e(w,w')$, since at most $(1/12+o(1))n$ rows in $U$ miss each symbol and each such row costs at most one label. If the ball size grew, select a growing sublist at $\beta=1/300$. The mean intersection divided by $n$ for independent choices would be at least $(5/12-o(1))^2$ by Cauchy–Schwarz, impossible even allowing repetitions.

At each hole $a,b$ admit symbols $c$ arising from (1) at $D$ with profile error at most $\tau_n n$ on $A_b$, where $\tau_n\downarrow0$ sufficiently slowly. Also require $|Y_c(A_b)|=n/4+o(n)$ at a uniform vanishing tolerance, valid apart from $o(n^2)$ pairs $b,c$ by cut discrepancy and degrees. The losses so far are at most $\epsilon n^3+o(n^3)$ triangles, since a fixed $b,c$ gives at most $n$. For fixed $0<\eta<1/6$ consider pairs $c,c'$ at full distance at least $\eta$ but either at most $1/6$ or having $e(c,c')>n/100$. They number $O_\epsilon(n)$. When both are admitted at the same hole, their difference set meets $A_b$ in at most $2\tau_n n$ entries. Only $o_\eta(n)$ such $b$ exist per pair by cut discrepancy of $F$. Delete both symbol positions at these $b$, losing $o_{\epsilon,\eta}(n^3)$ more triangles. Decrease $\epsilon,\eta$ sufficiently slowly to zero.

Take a maximal sublist of symbols separated by at least $\eta$ in each resulting list. Distinct representatives have full distance greater than $1/6$ and pair cost at most $n/100$. Their sets $Y_c(A_b)$ intersect pairwise in at most $n/100+4\tau_n n$ labels by injectivity and the profile error. Five would have union larger than $n$ by two-term inclusion-exclusion. Replace each occurrence by a nearest representative, using arbitrary list choices on exceptions and one fixed dummy option on empty lists. The claimed aggregate error follows. Write $\widetilde W$ for the signs after replacement, so (4) still holds with the same error order.

## 4. Finite tests on visible rows

There are a subset $D'\subset D$ of size $\Omega(n^2)$ and a colouring of $D'$ with a fixed number $q$ of colours such that for two edges at $b$ of the same colour, with symbols $t,u$, we have
$$
                R_b^t(a)=R_b^u(a)\quad(a\in V_t\cap V_u)          \tag{5}
$$
apart from $o(n^4)$ choices of $b,t,u,a$. Only the colour at the same $b$ is compared.

For each $b$ draw $h$ independent uniform test rows. At an edge $b,t$ record in order the list index of the chosen representative at each test row if visible, and zero otherwise. Use fixed orderings at each $b,a$, giving at most $5^h$ colours. Fix $\xi=1/1000$. We call the edge good if at most $\xi n$ rows $a$ have a pair of list options whose columns agree on every visible test row, and if the total failures of (4) for $\widetilde W$ at visible test rows against visible rows are $o(n)$ at a common tolerance.

The choices of rows can retain a positive proportion of $D$ as good. For each fixed option pair at $b,a$ let $U$ be its difference set. By cut discrepancy of $G$, $|U\cap V_t|\ge n/12-o(n)$ except on $o(n)$ symbols $t$ uniformly in $U$. The expected number of rows with an indistinguishable pair summed over $D$ is at most
$$
                     6(11/12+o(1))^h\, n|D|+o_h(n^3).
$$
Choose $h$ fixed so this is below $\xi n |D|/4$ for large $n$. The expected sum of skew failures at the tests is $o_h(n^3)$ by (4). Markov's inequality at a slowly vanishing tolerance and averaging now give the required choices and $D'$.

For two good edges of the same colour let $M_{btu}$ count discrepancies of their representatives on $V_t\cap V_u$. Then $M_{btu}\le \xi n+o(n)$. Indeed visibility of the test rows is the same at both edges, and their chosen outputs coincide there. Applying (4) to a common visible row and each visible test row shows that any different choices must be indistinguishable on those tests, apart from the declared skew errors.

For each option pair at each $b,a$ its difference set satisfies
$$
                     |U\cap V_t\cap V_u|\ge n/24-o(n)
$$
outside $o(n^2)$ choices of $t,u$ uniformly. Test the cut estimate on $U$ with $t$ free, then on $U\cap V_t$ with $u$ free. Since there are at most six pairs per row, the total number of exceptional $b,a,t,u$ is $o(n^4)$. Every nonexceptional differing choice on a common visible row thus has at least $(1/24-\xi-o(1))n$ distinguishing common rows on which the choices coincide. Each incurs a skew failure at one of the two edges. Each skew failure costs at most $n$ choices of the other letter, for $o(n^5)$ total failures. This proves (5).

## 5. A third letter gives the mixed comparison

On same-colour pairs at $b$ in $D'$, and $a\in V_t$, $p\in V_u$, we have
$$
                         W_b^t(a,p)=-W_b^u(p,a)                   \tag{6}
$$
apart from $o(n^5)$ choices of $b,t,u,a,p$, using the **original** candidates. First prove this with $\widetilde W$. A third letter $z$ in the same class seeing both $a,p$ gives
$$
         \widetilde W_b^t(a,p)=\widetilde W_b^z(a,p)
           =-\widetilde W_b^z(p,a)=-\widetilde W_b^u(p,a).
$$
The two uses of (5) leave at most $n^2$ choices each for the other row and letter. The use of (4) leaves at most $n^2$ choices of $t,u$. Thus $o(n^6)$ sextuples fail. For a fixed class $S$ of size at least $\gamma n$, the number of such $z$ is $|S|/4+o(n)$ apart from $o(n^2)$ pairs $a,p$, uniformly by two cut estimates on $G$, first at $S$ and then at the subset seen by $a$. Hence at fixed $\gamma>0$ the exceptional row pairs cost $o(n^5)$ over $b$, its at most $q$ classes, and $t,u$. On the rest, a failure would cost at least $\gamma n/8$ sextuples each. Classes of size less than $\gamma n$ contribute at most $\gamma n^5$ choices by bounding one letter conditional on the other. Let $\gamma$ decrease to zero. Returning to the original candidates costs $o(n^5)$ choices by §3 since only one extra letter is free.

## 6. The diagonal contradiction

For each $t$ consider ordered pairs of distinct columns $i,j$ whose edges at $t$ lie in $D'$ and with $F(x_j^t,i)=1$. Summed over $t$ there are $\Omega(n^3)$ such pairs by Cauchy–Schwarz on the sizes at each $t$ and the ordinary angle flip, which gives one order except for $o(n^3)$ pairs. Group by $i,j$ and the colour at $j,t$. Squaring and summing yields $\Omega(n^4)$ choices of $i,j,t,u$ with both directed pairs and equal colours at $j$. Repetitions $t=u$ cost $O(n^3)$. Set
$$
       x=x_j^t,\quad p=x_j^u,\quad v=P_i x,\quad w=P_i p .
$$
Keep only rectangles with $g(p,v)=-g(x,w)$, losing $o(n^4)$ since the angle at $i$ leaves only the choice of $j$.

Write $J_{tu}$ for the $k$ with both edges at $k,t$ and $k,u$ in $D'$ of the same colour. Then $j\in J_{tu}$. For $k\in J_{tu}$ repeat [the mixed calculation](pivot-diagonal.md), now using (6) at $j,k$ and (4) at $i$:
$$
 \begin{aligned}
 g(x_k^u,v)&=W_i^t(x_j^t,x_k^u)
       =-W_j^t(x_i^t,x_k^u)= W_j^u(x_k^u,x_i^t)\\
       &=-W_k^u(x_j^u,x_i^t)= W_k^t(x_i^t,x_j^u)\\
       &=-W_i^t(x_k^t,x_j^u)= W_i^t(x_j^u,x_k^t)=g(x_k^t,w).
 \end{aligned}                                                    \tag{7}
$$
The pairs of rows in (6) are visible in precisely the required order, by their definitions. At $i$ the first row $x_k^t$ is visible and $x_j^u$ is real, whether visible or not. Each use of (3) loses $o(n^5)$ by two free choices. For either application of (6), fixing $t,u$ makes the two remaining row parameters separate injective functions of the two remaining column indices. At $i$, fixing $t,u$ does the same, and the extra $u$ costs at most $n$ per exception to (4). Thus the total failures are $o(n^5)$.

Discard rectangles with $|J_{tu}|<\delta n$ for fixed sufficiently small $\delta>0$, losing at most $\delta n^4$ since $j\in J_{tu}$. Impose a common $o(n)$ upper bound for the number of failures in $k$ of the equality between the two ends of (7), costing $o(n^4)$ by Markov. For $X_{tu}=\{x_k^t:k\in J_{tu}\}$ impose also
$$
                   |Y_w(X_{tu})|=|J_{tu}|/2+o(n).
$$
At each $t,u$ only $o(n)$ symbols fail by cut discrepancy of $G$. For given $t,u,w$ the value of $j$ determines $i$ via $p,w$, so this costs $o(n^4)$ rectangles.

Finally discard at most $\epsilon n$ symbols $w$ with largest sums of $e(w,w')$, for a sufficiently small fixed $\epsilon$ after $\delta$ is fixed. This costs at most $\epsilon n^4$, leaving $\Omega(n^4)$ rectangles. Distinct possibilities $w,w'$ at the same $t,u,v$ have columns agreeing up to $o(n)$ on $X_{tu}$ by (7). Thus the sets $Y_w(X_{tu})$ and $Y_{w'}(X_{tu})$ meet in at most $e(w,w')+o(n)$ middle labels, by injectivity at each symbol. If the number of possibilities grew unbounded, take a growing sublist as in §3 with $e(w,w')\le\delta^2 n/10$ for distinct entries. Its mean intersection is at least $(\delta^2/4-o(1))n$ by Cauchy–Schwarz, impossible even allowing repetitions. Hence there are only $O_{\epsilon,\delta}(n^3)$ arrays $t,u,v,w$.

For each of those arrays, **every** realizing $j$ is an exceptional $k$ for the equality between the ends of (7), by the retained angle at $i$. There are only $o(n)$ such $j$ uniformly, and $j$ determines the rectangle given the array. This contradicts the positive count. Diagonal selection now gives (2).

## 7. A localized interval for the remaining problem

Assume $K_3^Y=o(1)$ and $N=O(n^2)$. There exist $M_n=o(n)$ and $\epsilon_n\downarrow0$ such that, if $T_e$ counts the triangles at $e$ with
$$
          m\le M_n,\qquad
          q_0-\epsilon_n\le Q_Y\le 7/9+\epsilon_n,                \tag{8}
$$
then
$$
       \lim_{\lambda\downarrow0}\limsup_n
           n^{-2}\#\{e\in E:T_e\le\lambda n\}=0 .
$$
Here $q_0$ is the root in [overlay moments §5](overlay-moments.md). Indeed the sum of disagreements at fixed linear multiplicities $m\ge\rho n$ is $o(n^4)$ for each fixed $\rho>0$ by [reverse words (18)](../reverse-words.md) and the degree error. Take $\rho=\rho_n\to0$ sufficiently slowly and $M_n=\lceil \rho_n n\rceil$. Among the remaining triangles the number outside the interval in (8) is $o(n^3)$ for some $\epsilon_n\to0$ by [activation cap §1](activation-cap.md) and [overlay moments §§4–5](overlay-moments.md). Thus $\sum_e(L_e-T_e/n)_+=o(n^2)$. Apply (2).

This is a lower-tail assertion over the actual middle edges. It does not assert a uniform positive lower bound at every edge. It does not rule out coexistence of linear and sublinear multiplicities.
