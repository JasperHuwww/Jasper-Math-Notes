# Many endpoints for the same three corners

[PROOF, provisional hand proof] This strengthens [eight packing](eight-packing.md). The endpoint Gram observation and the proposed two-endpoint improvement by diagonal pruning came in a parallel Ramsey handoff after §12.942. We give the proof here with arbitrary arity, physical disjointness and a worst-case example. The finite argument has no group or inverse input.

## 1. The endpoint Gram matrix

Use a partial Latin table $T\subset X\times Y\times Z$, all parts of size at most $n$. Order the axes cyclically, starting with the desired endpoint axis. A page at the root $d=(a,b,u)$ is the list
$$
      (s,p,w),\qquad (a,p,z),\qquad (b,q,z),\qquad (u,q,w).          \tag{1}
$$
Call $s$ the endpoint. A fan of order $k\ge2$ consists of $k$ pages with the same root and **all** $3+5k$ displayed vertices distinct, counting each shared root vertex once. It uses $4k$ entries. Each pair of pages is an injective eight-entry diagram equating its endpoints in the universal group. No claim of disjointness between the $\binom k2$ diagrams of a fan is intended.

Write $H_s(d)$ for the number of pages, initially allowing repetitions. The matrix of ordered pairs of pages is
$$
     J_{st}=\sum_d H_s(d)H_t(d),\qquad
     \operatorname{tr}J=\mathcal N_T=\nu n^5.                       \tag{2}
$$
Indeed the diagonal counts two rectangles on $YZ$ with identical lists of $X$-values. Equivalently compare [eight count §2](eight-count.md) before summing the two path ends. The ordinary count is unchanged by cyclic permutation, by using the three coordinate directions of the cube. For a directed forbidden graph with maximum in- and out-degree $r$ the total cost is at most $r\nu n^5$, by $2J_{st}\le J_{ss}+J_{tt}$.

There is an alternative list bound in the original host, even for the mixed $E,F$ of eight count. For $b_0$ ordered endpoint pairs let $D_0(v)$ count starts of the $F$ path with word $v$ and a listed pair of ends. Then $D_0\le n$ and $\sum_vD_0(v)\le b_0n^3$ by the three interior path vertices. The number of diagrams charged is at most
$$
                 \sum_v L_E(v)D_0(v)\le n^4\sqrt{b_0 n\nu_E}.
$$
This estimate alone makes any $b_0\nu_E=o(n)$ list negligible in units of $n^5$.

## 2. Two simple restrictions

Fix $\delta>0$ and $0<\epsilon<\delta$. Suppose $|T|\ge\delta n^2$. All constants below may depend on these two parameters. We may suppose $n$ sufficiently large. In particular
$$
                        \nu n\ge\delta^4
$$
since the sum of the $H_s(d)$ counts all shadow rectangles, at least $\delta^4 n^4$, and $\sum H_s(d)^2\ge\sum H_s(d)$.

On each of the three axes discard at most $\epsilon n/6$ endpoints with $J_{ss}>6\nu n^4/\epsilon$ by (2). Delete all their incident entries. Apply [eight packing §2](eight-packing.md) with the remaining budget $\epsilon n^2/2$. This gives a core and constants $\gamma,\beta,c>0$ such that even after deleting at most $\gamma n$ further entries per vertex and excluding any set of at most $\beta n$ vertices from the seven internal positions of (1), each remaining core endpoint has at least $c n^3$ pages supported by simple $YZ$ rectangles. Endpoints themselves may be in the excluded pool. These statements hold on all three axes.

We can also insist on distinct $s,a,b,u$. The two possible opposite equalities cost at most $2n^2$ per $s$. For $s=b$ choose $p,z$ and solve for $w,q$. For $a=u$ choose $p,z$, find $w,a$ and then solve for $q$. Moreover we can discard all pages in bins $(s,d)$ with **original** $H_s(d)>C\nu n$. This costs at most $6n^3/(\epsilon C)$ per surviving $s$ by (2). Fix $C$ sufficiently large. Decrease $c$ once, so all these restrictions still leave at least $c n^3$ pages per endpoint.

For a fixed $d$ any one of $p,q,z,w$ determines the entire page. Follow the three matchings $a,b,u$ along the path $p,z,q,w$, then read $s$. Consequently at a fixed root a page has at most **four** other pages with a cross-position coincidence in $Y$ or $Z$. These are from $p=q'$, $q=p'$, $z=w'$ or $w=z'$. Same-position coincidences force the page itself. There is no $X$ conflict except equal endpoints after the restrictions.

## 3. A list bound for any arity

Let $S$ be any available set of endpoints and $m=|S|$. Forbid arbitrary pairs of endpoints. Write $b_0$ for the number of ordered forbidden pairs inside $S$, counting both orders, and $r$ for the maximum forbidden degree there. At root $d$ take all remaining pages with endpoints in $S$. Write $m_d$ for their number and $e_d$ for the number of ordered incompatible pairs, including each page with itself. Put $D=C+4/\delta^4$. Then
$$
 \sum_d m_d\ge cmn^3,\quad m_d\le n,\qquad
 \sum_d e_d\le D\nu n^4(m+b_0).                                    \tag{3}
$$
In the last bound charge at most $C\nu n+4$ same-end or physical conflicts per page. For a forbidden pair $(s,t)$ charge at most $C\nu n$ choices of the second page for every first one. Each start has at most $n^3$ choices even without the restrictions.

If the compatibility graph at $d$ has no $k$-clique then $m_d^2\le(k-1)e_d$. To see this take a random order of the pages and keep pages first among their incompatible neighbours including themselves. Their expected number is at least $m_d^2/e_d$ by Cauchy. Empty roots are harmless. Thus the absence of a legal fan implies
$$
       m^2\ \le\ A(k-1)\nu n(m+b_0),\qquad A=D/c^2.                \tag{4}
$$
Here we used $n^3\sum m_d^2\ge(\sum m_d)^2$. In particular the leftover bound is the smaller of
$$
          L+\sqrt{L b_0},\qquad (1+r)L,\qquad L=A(k-1)\nu n.        \tag{5}
$$
One can use the actual remaining list in both bounds. For $k=2$ this gives $O(\nu n)$ before forbidden pairs, compared with $O(n\sqrt{\nu+1/n})$ in eight packing. More generally, if $m^2>2L(m+b_0)$ the sum of $m_d^2$ on roots supporting a legal fan is at least $c^2m^2n^3/2$. There are at least $c^2 m^2 n/2$ such roots.

## 4. Scheduling large fans

Use the **same** core for $\lfloor\kappa n\rfloor$ rounds on each axis, in any order, with $\kappa>0$ sufficiently small. In each round one may specify $S$, the forbidden list and $k\ge2$ afresh. Greedily take legal fans on the unused endpoints of $S$, deleting the entries permanently and retiring the $k$ endpoints for this round. Stop with (4) on the leftover set. All fans over all rounds are entry-disjoint.

Here is the load check when $k$ grows. Use the internal exclusion pool for both of the following.

* Retire vertices from internal use after $L_0$ fans of this round. Each round has at most $n/k$ fans with $3+5k$ vertices each. Take $L_0\ge14/\beta$, giving at most $\beta n/2$ retired vertices. A vertex occurs in at most $L_0+1$ fans of the round, allowing its one endpoint use.
* Also retire vertices from internal use once their **cumulative entry degree lost** reaches $\gamma n/3$. The total lost degree on all three parts is at most $36\kappa n^2$, since one round consumes at most $4n$ entries. Choose $108\kappa/\gamma<\beta/2$. This pool thus costs at most $\beta n/2$ vertices at all times.

A fan can raise a degree by at most $k$. We can increase $A$ in (4) to ensure $k\le\gamma n/4$ whenever the leftover test $m^2>L(m+b_0)$ fires, using $\nu n\ge\delta^4$ and $m\le n$. Only take a fan when this test fires. An internally retired vertex can still incur at most $3\kappa n$ further endpoint entries. Decrease $\kappa$ to ensure $\gamma/3+\gamma/4+3\kappa<\gamma$. This proves the claimed schedule without a hidden loss of $k$ in the number of rounds.

If $\nu=o(1)$ we may therefore take any $k=o(1/\nu)$, missing $o(n)$ endpoints without a list. For distinct unordered endpoint pairs even across rounds on an axis, add the earlier co-memberships to the list. At fixed arity $k$ in the first $R$ rounds on that axis this gives $r\le(R-1)(k-1)$. Thus $Rk^2\nu=o(1)$ suffices for sublinear leftovers. At $k=2$ even a sufficiently small fixed multiple of $1/\nu$ rounds allows a prescribed fixed small leftover fraction.

Each full round on an axis of linear size with $k\nu=o(1)$ gives $\Omega(kn)$ pair certificates sharing pages inside the fans, from only $O(n)$ entries. The repeated group equalities are sharp in word length by [shortest relations](shortest-relations.md). A fan in isolation is free even for large $k$. Indeed a loose triangle would have to be in one page, where all four row values are different, or use three distinct intersections across pages. Intersections across pages can use only one row of a given entry. Thus there is no loose triangle. In a linear triple system four entries on at most seven vertices require a loose triangle. For example, with no vertex of degree three they have at least five pair intersections, and with three entries through one vertex the fourth must meet at least two of them elsewhere. Four entries through one vertex use nine vertices.

## 5. Sharp scales for general tables with small ordinary count

For an odd prime $l$ take
$$
          X(p,z)=p z+p^2,\qquad p\in\mathbb F_l^\times,\quad
          z\in\mathbb F_l.
$$
For each $z$ and output choose just one preimage $p$ when possible. This is partial Latin with at least $l(l-1)/2$ entries. Its ordinary count is between $\Omega(l^4)$ and $4l^4$. Indeed, words of four outputs $(s,a,b,u)$ on simple rectangles occur at most twice. In (1),
$$
              (b-u)/(a-s)=q/p=\lambda,\qquad
              b=\lambda a+\lambda(\lambda-1)p^2 .
$$
Here $\lambda\notin\{0,1\}$. Thus $p^2$ is determined, then $q,z,w$ follow. Nonsimple rectangles have $p=q$ or $z=w$, forced by equality of the corresponding adjacent outputs. There are at most $2l^3$ of them and any output word has multiplicity at most $l$. The lower bound follows from §2.

Take the direct product with an addition table of order $M$ and put $n=Ml$. The ordinary counts multiply and the addition factor has count $M^5$. Thus $\nu=\Theta(1/l)$ with absolute constants. Within a fan all endpoints have the same addition coordinate, determined by $a-b+u$. In particular $k\le l=O(1/\nu)$. Even after any small fixed entry loss, there are $\Omega(M)$ addition classes each with $\Omega(l)$ active endpoints on the first axis, by total degree. Taking $k-1$ such endpoints in each of those classes forces $\Omega(k\nu n)$ leftovers for $2\le k\le c_1 l$, with a small absolute $c_1$. For arity two and $r\le c_1 l$ use $r+1$ per class and forbid all pairs within each class. This forces $\Omega((1+r)\nu n)$ misses with $O((r+1)^2\nu n)$ directed prohibitions, also attaining the square-root order in (5) for $r\ge1$.

These examples show optimal orders for arbitrary prescribed subsets under the ordinary-count assumption. They do not have a bounded witness budget. In applying §§1–4 at a quadratic witness budget, only the assertion $\nu=o(1)$ uses [ordinary scarcity](ordinary-scarcity.md) with its additional inputs.
