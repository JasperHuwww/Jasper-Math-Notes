# Active disagreement at quadratic configuration count

**Later result.** [Finite options (2)](finite-options.md) extends the active discrepancy conclusion to $N=o(n^{5/2})$ on every dense label square. See also [weighted descent (12)](weighted-descent.md) for the unsigned count under the smaller bound there.

**Update.** [Fresh flip](fresh-flip.md) now gives positive lower limit at length three in all orientations under half density and $N=O(n^2)$. It uses the bounded-multiplicity argument of [three reversals §§2–3](three-reversals.md) and the [active gap](active-gap.md).

[PROOF, joint line of work, provisional hand draft for audit] This version uses row choices, with no bijection to construct. It extends [mixed pivots §7](mixed-pivots.md) and [the diagonal argument in the parallel thread](ramsey/pivot-diagonal.md) to $N=O(n^2)$. The final diagonal test and the support correction are due to that thread. The four-choice argument, finite sampling and mixed identity are included below. Only the ordinary half-regime facts are required as inputs.

## 1. Statement

Let $E\subset X\times Y\times Z$ be a partial Latin square on parts of size $n$, with $(1/2+o(1))n^2$ edges. Let $N$ count four-element subsets of edges on at most seven vertices. Suppose $N=O(n^2)$. Use $F,G,H$ for the $XY,XZ,YZ$ shadows and $f,g,h$ for their signs, twice the indicator minus one. For $b\in Y$ let $P_b:A_b\to B_b$ be its actual matching from rows to symbols and $T_b$ its inverse. A triangle here is
$$
      (a,s,t),\quad(r,b,t),\quad(r,s,c)
      \qquad F(a,b)=G(a,c)=H(b,c)=0.                             \tag{1}
$$
Then
$$
 \#\{(\text{triangle},p):p\in A_b,\ g(p,c)\ne g(a,P_b p)\}
                      =\Omega(n^4).                              \tag{2}
$$
All three orientations of this statement hold. In particular this rules out active agreement, the assertion that the left side is $o(n^4)$.

We use [half cap](half-cap.md), including the attribution there to Wu and Peng. Each shadow has cut discrepancy $o(n^2)$ from one half in counting normalization. Almost every actual angle has opposite cross signs in the remaining projection, with $o(n^3)$ exceptions. The stronger bound $O(N)$ holds for the number of ordered angles between distinct edges with **both** crosses occupied. The three angle rules give $n^3/8+o(n^3)$ triangles, since a pair at $t$ with one actual cross determines the triangle and each additional failure on the other two orientations determines the same triangle. For $b\in Y$, $t\in B_b$, $a\notin A_b$ and $G(a,t)=1$, the triangle is recovered by $r=T_b t$, $s=M_t a$ where $M_t$ maps a row to its middle label at $t$, and $c=P_s r$. This recovery works outside $o(n^3)$ choices by the angle rules. Every outer pair occurs at most $n$ times, by fixing also one internal vertex and using linearity.

## 2. Bounded options after identifying nearby sign vectors

For distinct symbols $c,d$ let $e(c,d)$ count middle labels $y$ at which both are active and both crosses are occupied. We have
$$
                \sum_{c\ne d}e(c,d)=O(n^2).
$$
Given $\epsilon>0$, delete at most $\epsilon n+o(n)$ symbols so that the retained ones have $G$-degree $n/2+o(n)$ uniformly and
$$
                    \sum_{d\ne c}e(c,d)\le C_\epsilon n.          \tag{3}
$$
This uses only Markov's inequality and the degree estimate. Any list of retained symbols contains a sublist of size at least its size divided by $1+C_\epsilon/\beta$ on which every distinct pair has $e(c,d)\le\beta n$, by greedy selection at any fixed $\beta>0$.

First, the number of retained symbols in a full $g$-column Hamming ball of radius $1/6$ about a retained column is $O_\epsilon(1)$. Write $g_c(x)=g(x,c)$. For centre $c$, take the set $U=\{x:G(x,c)=1\}$. For every symbol $d$ in the ball the set
$$
                    Y_d(U)=\{y:T_y d\text{ exists in } U\}
$$
has size at least $(5/12-o(1))n$. Indeed the number of its positive entries on $U$ is the intersection size of the two neighbourhoods. Their degrees are $n/2+o(n)$ and their symmetric difference has size at most $n/6$. At most $(1/12+o(1))n$ entries in $U$ are missing for each such column. Thus for two different symbols $d,d'$ in the ball,
$$
          |Y_d(U)\cap Y_{d'}(U)|\le (1/6+o(1))n+e(d,d').          \tag{4}
$$
A common $y$ gives both crosses unless one tested row is missing in the other column. Each row for each of the two symbols occurs at most once as $y$ varies. If the ball size were unbounded, take a growing sublist with $\beta=1/300$ in (3). The mean intersection over two independent choices divided by $n$ is at least $(5/12-o(1))^2$ by Cauchy–Schwarz. This exceeds $1/6+1/300+o(1)$, a contradiction since repetitions have negligible weight.

Suppose (2) fails along a subsequence and assume active agreement on it. At each $b$ delete outer positions $(b,c)$ failing
$$
             |Y_c(A_b)|=\sum_p F(p,b)G(p,c)=n/4+o(n)
$$
at a uniform vanishing tolerance, or with $c$ already deleted. There are at most $\epsilon n^2+o(n^2)$ such positions by cut discrepancy and degrees. For $a\notin A_b$ allow any remaining $c\notin B_b$ satisfying
$$
               \#\{p\in A_b:g(p,c)\ne g(a,P_b p)\}\le \tau_n n,    \tag{5}
$$
where $\tau_n\downarrow0$ sufficiently slowly. Only $\epsilon n^3+o(n^3)$ triangles are lost by these restrictions, using agreement and the outer pair bound.

We can make the following two further deletions at a total cost of $o_{\epsilon,\eta}(n^2)$ positions for fixed $0<\eta<1/6$. For each pair of retained symbols with full distance at least $\eta$ and either full distance at most $1/6$ or $e(c,d)>n/100$, remove their two positions at every $b$ where the two columns agree on $A_b$ up to $2\tau_n n$ entries. Indeed there are $O_\epsilon(n)$ such pairs by the ball bound and (3). For any one pair its difference set has size at least $\eta n$, so only $o_\eta(n)$ such $b$ exist uniformly by the cut bound on $F$.

Let $\epsilon,\eta$ decrease to zero sufficiently slowly by diagonal selection. We lose $o(n^3)$ triangles in total. For two symbols still allowed at any one $a,b$, either their full distance is less than $\eta$ or it exceeds $1/6$ and $e(c,d)\le n/100$. Select a maximal sublist of pairwise distances at least $\eta$. It has size at most four. The sets $Y_c(A_b)$ have sizes $n/4+o(n)$ and pair intersections at most $n/100+4\tau_n n$, by (5) and the same injectivity argument as (4). Five such sets have union larger than $n$. Thus at each hole choose at most four representatives, pairwise separated by $1/6$ on all rows, with every allowed symbol at distance $o(1)$ from its representative uniformly. If there are no options give that row one arbitrary fixed symbol. Such holes account for $o(n^2)$ positions by the $n/4+o_{L^1}(n)$ common-neighbour count of $t$ per hole. At actual rows allow only the actual symbol. We do not require distinct rows to choose distinct symbols.


## 3. From visible rows to the whole column

An assignment at $b$ is a function $\Phi:X\to Z$ taking one of the selected options in each row. Define
$$
             W_\Phi(x,p)=f(x,b)g(p,\Phi x).
$$
We will obtain, for almost all $b,t$ with $t\in B_b$, assignments satisfying
$$
              W_\Phi(x,p)=-W_\Phi(p,x)                            \tag{6}
$$
apart from $o(n^2)$ errors per assignment, and predicting $c$ in (1) at $a$ up to vanishing full $g$ distance. The total triangle loss is $o(n^3)$.

Call $a\notin A_b$ visible at $t$ if $G(a,t)=1$. On such rows use the representative of $c_a(t)=P_{M_t a}(T_b t)$, or any option on exceptions. For two visible rows $a,p$,
$$
                       g(p,c_a(t))=-g(a,c_p(t))                   \tag{7}
$$
with $o(n^4)$ exceptions in $b,t,a,p$. To verify this put $r=T_b t$, $s=M_t a$, $e=M_t p$. Suppose $F(a,e)=1$ and write $v=P_e a$. The other orientation interchanges $a,p$. At $e$ the edges of rows $r,a$ give $g(a,c_p(t))=-g(r,v)$. The triangle $(p,e,t),(a,s,t),(a,e,v)$ with extra test edge $(r,s,c_a(t))$ gives $g(p,c_a(t))=g(r,v)$ by active agreement. The triangle with its test specifies the entire record. Each failed angle in the construction leaves at most $n$ choices, for instance the angle at $e$ leaves the choice of $t$ and then $b$ is determined. This proves (7). Replacing $c_a(t)$ by its representative costs $o(n)$ tests in the free coordinate $p$ on each good occurrence, and the same applies in the other direction. Thus (6) holds on visible pairs in the required mean. The actual-actual pairs obey (6) by the angle flip, and actual-hole pairs by (5), apart from the negligible empty lists. These two estimates work for arbitrary choices at the holes.

Here are details on filling the invisible rows. For fixed $b$, index the hole rows by $a$ and their options by $1,\ldots,4$, repeating the first as needed. For each of the sixteen ordered state pairs form the matrix on hole rows indicating failure of (6) with those two states. At any fixed $\xi>0$ take a common partition into $O_\xi(1)$ parts giving each matrix cut error at most $\xi n^2$ from its block averages. Indeed, while one residual has larger error, refine by the two sets of a witnessing rectangle. The sum of squared projection norms normalized by $n^2$ increases by at least $\xi^2$ by Cauchy–Schwarz, and is bounded by sixteen. The partition is fixed before sampling $t$.

Each part has half its rows visible up to $o(n)$ error in mean over $t\in B_b$ for typical $b$, uniformly at fixed $\xi$, by testing the cut estimate on $G$ at that set of rows. We may ignore $o(n)$ labels with $|B_b|<n/4$. Keep the sampled states and fill the remaining rows of each part so that the final state counts differ from twice the sampled ones by total $o(n)$ in mean. Just copy the sampled counts once, trimming or supplementing to the required size. For block averages the new error sum differs from four times the sampled one by $o(n^2)$ in mean. Passing to each original matrix on the rectangle of its two state sets costs at most $\xi n^2$, on either sample or completion. Decrease $\xi$ slowly. Together with (7) this proves the required mean skew estimate. Discard $o(n^2)$ edges $b,t$ by Markov so that each retained assignment has at most $o(n^2)$ errors in (6) uniformly. Each discarded edge loses at most $n$ triangles.

## 4. Eight test rows

We can reduce to $q=4^8$ assignments per middle label. At a typical $b$, if two retained assignments differ at $D$ positions, then
$$
                      D(n/6-D)\le o(n^2).
$$
Indeed at each changed row the two representatives differ on at least $n/6$ tests. On tests where the assignments coincide, a difference forces a failure of (6) for at least one of the two assignments. Thus either $D=o(n)$ or $D\ge(1/6-o(1))n$, uniformly.

Choose a maximal family with mutual distances at least $n/12$ in number of positions. Suppose it contains $q+1$ members. Take just that many before drawing eight independent uniform test rows among the holes. At each row with nontrivial options there are at most six unordered pairs of different representatives. Each such pair agrees on at most a $2/3+o(1)$ fraction of the hole rows by (5), its full separation and $|A_b|=n/2+o(n)$. Count pairs with their row of origin, even if a pair occurs at many rows. The expected number not distinguished by the eight tests is at most
$$
               \big(3(2/3)^8+o(1)\big)n<n/6.
$$
With probability tending to one the eight rows have $o(n)$ skew errors against the full row set for all $q+1$ members by Markov and a finite union bound. Choose these two properties simultaneously, with fewer than $(1/6-\delta)n$ undistinguished pairs for some fixed $\delta>0$. Two assignments agree at all eight test rows by the number of possible lists. Then (6) makes their options indistinguishable by those tests at all but $o(n)$ differing positions. This contradicts the separation bound on $D$. This argument counts by the row of origin and needs no inverse for an assignment.

Colour each actual edge $(T_b t,b,t)$ by a nearest assignment in this maximal family. The change costs $o(n)$ rows per retained edge. On exceptional edges use any colour, on exceptional labels any extensions, and repeat assignments to pad the lists. With $\Phi_{b,l}$ the resulting functions, $l_b^t$ the colour and $\Phi_b^t=\Phi_{b,l_b^t}$, we have (6) with $o(n^3)$ total failures over $b,l,x,p$. Also
$$
                 \sum_{\text{triangles (1)}}d(g_c,g_{\Phi_b^t a})
                        =o(n^3).                                  \tag{8}
$$
Here $d$ is full normalized Hamming distance. Thus for $x_i^t=T_i t$ and $W_i^t=W_{\Phi_i^t}$,
$$
             W_i^t(x_j^t,p)=-W_j^t(x_i^t,p)                       \tag{9}
$$
except at $o(n^4)$ choices of $t,i,j,p$ with $H(i,t)H(j,t)=1$. Indeed the angle at $t$ makes just one of $x_j^t,i$ and $x_i^t,j$ real. Its actual symbol is the missing-position prediction target of (8) for the other label. The sign of $f$ changes and (8) counts the bad tests $p$. Failed angle or triangle choices cost at most $n$ tests each.

## 5. The contradiction

Count rectangles on rows $x=x_j^t,p=x_j^u$ and columns $j,i$ with actual symbols $(t,v),(u,w)$ in that order. Require
$$
      H(i,t)=H(i,u)=1,\qquad l_j^t=l_j^u,\qquad
                   g(p,v)=-g(x,w).                                \tag{10}
$$
These are $\Omega(n^4)$ in number. First count $x,i,j$ with both real entries and $H(i,P_j x)=1$. At fixed $x$, testing $H$ between the sets of its actual columns and actual symbols gives half their size product up to $o(n^2)$, because $P_j x$ parametrizes the latter set bijectively. Summing gives $(1/8+o(1))n^3$. Group by $i,j$ and the colour at $x,j$ and sum squares to get at least $(1/(64q)-o(1))n^4$ rectangles. The final sign in (10) fails on $o(n^4)$ of them by the actual angle at $i$, leaving only the choice of $j$. Repetitions cost $O(n^3)$.

Put $J_{tu}=\{k:H(k,t)H(k,u)=1,\ l_k^t=l_k^u\}$. In particular $j\in J_{tu}$. For a rectangle and $k\in J_{tu}$,
$$
\begin{aligned}
 g(x_k^u,v)&=W_i^t(x_j^t,x_k^u)
       =-W_j^t(x_i^t,x_k^u)= W_j^u(x_k^u,x_i^t)\\
       &=-W_k^u(x_j^u,x_i^t)= W_k^t(x_i^t,x_j^u)\\
       &=-W_i^t(x_k^t,x_j^u)= W_i^u(x_j^u,x_k^t)=g(x_k^t,w)
\end{aligned}                                                      \tag{11}
$$
outside $o(n^5)$ choices. The first change of sign in each line is (9). In the first line the extra tested row $x_k^u$ has at most $n$ representations by $u,k$ since each $u$ determines $k$. The other two lines have the same bound for $x_i^t$ and $x_j^u$ respectively. This is why the mean error in (8) is sufficient. The second change of sign uses (6). At fixed $t,u$ the two tested rows are specified by two separate labels by injections, leaving $o(n^3)$ errors summed over the three labels for that $t,u$, since the list of assignments was fixed. The switching of superscripts is justified by equal colours at $j,k$ and by the actual value at $x_j^u,i$ on the final line.

Discard rectangles with $|J_{tu}|<\delta n$ for sufficiently small fixed $\delta>0$. These cost at most $\delta n^4$ since $j\in J_{tu}$. By Markov ensure (11) has only $o(n)$ failures in $k$ at each remaining rectangle, at the cost of $o(n^4)$ rectangles. For fixed $t,u,w$ there are at most $n$ possible rectangles since $j$ determines $p$ and hence $i$ by $w$. Thus one can also require the symbol $w$ to obey (3) at a sufficiently small **fixed** $\epsilon>0$, using at most $(\epsilon+o(1))n^4$ deletions. Require
$$
     |Y_w(X_{tu})|=|J_{tu}|/2+o(n),\qquad X_{tu}=\{x_k^t:k\in J_{tu}\}.
$$
This costs $o(n^4)$ by the same multiplicity bound and the cut estimate on $G$ at each fixed $X_{tu}$. The retained count is still $\Omega(n^4)$.

At fixed $t,u,v$, all remaining $w$ have close column profiles on $X_{tu}$ by (11), with pairwise differences on $o(n)$ rows. Thus the sets $Y_w(X_{tu})$ have pair intersections at most $e(w,w')+o(n)$ by injectivity at each symbol. Only $O_{\epsilon,\delta}(1)$ possibilities for $w$ remain. Otherwise by (3) choose a growing list with $e(w,w')\le\delta^2 n/10$ for each distinct pair. Its mean intersection, including repetitions, is at least $(\delta^2/4-o(1))n$ by Cauchy–Schwarz, a contradiction.

There are now $O_{\epsilon,\delta}(n^3)$ arrays $t,u,v,w$. In each the indices $k\in J_{tu}$ where the two ends of (11) disagree form one set of size $o(n)$ depending only on the array. By (10), **every** representing rectangle has $j$ in this set. At a fixed array the index $j$ determines the rectangle. This gives $o(n^4)$ retained rectangles, the desired contradiction. Direct substitution of $k=j$ into a five-variable almost-everywhere identity would not suffice.

This proves (2). In the additional regime $K_3^Y=o(1)$, [reverse words (18)](reverse-words.md) now forces a positive fraction of triangles below a common sublinear multiplicity cutoff. No assertion here rules out that remaining possibility.

