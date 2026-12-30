# Gluing rectangles when only the column has a mask

[PROOF, provisional hand proof for audit] This is a new bounded multiplicity test for the **missing** centre, using the two-rectangle parity argument of [three reversals](three-reversals.md) and the six-cycle calculation in [moving rectangles §2](moving-rectangles.md). The row mask is now common to the whole table. The other masks can vary arbitrarily with the column. We use a lower bound of one half on their average relative size.

**Continuation.** [Fibre descent](fibre-descent.md) uses the mask difference at two representations of the same missing triple to extend the conclusion to certain growing multiplicities at quadratic configuration count. Its §5 also explains why the bounded-multiplicity exclusion below holds for either centre sign.

## 1. Result at a missing centre

Assume the half regime and $N=o(n^3)$ as in [centre split §1](centre-split.md). For triangles with three missing outer pairs use
$$
      (a,s,t),\quad(r,b,t),\quad(r,s,c),\qquad m=m(a,b,c),
         \qquad d_{bs}=\frac2n\sum_{p\in A_b}f(p,s)h(s,P_b p).
$$
If $K_-=o(1)$ then for **every** fixed $K$ and every $\eta_n\downarrow0$,
$$
          \#\{\tau:m\le K,\ d_{bs}\ge-\eta_n\}=o(n^3).             \tag{1}
$$
In particular at least half the triangle mass escapes each bounded range of multiplicities. More precisely under the uniform triangle law,
$$
       \Pr_\tau(m>K)\ \ge\ \frac{1+\mathbb E_{b,s}|d_{bs}|}{2}
                                        -o(1).                   \tag{2}
$$
Consequently if $M=n^{-3}\sum_{a,b,c}m^2=O(1)$ then **both centre signs have positive lower limits**. The occupied sign already follows from centre split (1), since $D_4=o(1)$ by cut discrepancy. For the missing sign the weaker condition $\limsup_n\Pr_\tau(m>K)<1/2$ at any fixed $K$ suffices. No fourth-moment rate and no operator norm assumption on the matching products are needed.

## 2. A table with variable column masks

We first prove the following impossibility. Use the actual half-regime matchings $T_y:B_y\to A_y$, the cut estimate on $G$, and the angle sign
$$
                 g(T_y c,d)g(T_y d,c)=-1                          \tag{3}
$$
on defined pairs outside $o(n^3)$ triples $y,c,d$. Fix a set $A\subset X$ of size $\Omega(n)$. Let $\mathcal S$ be a set of $\Omega(n)$ column indices. For each $s\in\mathcal S$ let $D_s\subset A$. Assume
$$
              \frac{\sum_{s\in\mathcal S}|D_s|}
                         {|A||\mathcal S|}\ge 1/2-o(1).
                                                                    \tag{4}
$$
In an auxiliary table with at most $n$ rows $a$ and at most $n$ columns $s$, suppose each $s\in\mathcal S$ has at least $\delta n$ entries, $\delta>0$ fixed. The entries $C(a,s)\in Z$ are injective in each column, with multiplicity at most $K$ in each row. Suppose for signs $v_a(p),w_s(p)$ one has
$$
                   g(p,C(a,s))=v_a(p)w_s(p)\quad(p\in D_s)          \tag{5}
$$
apart from $o(n^3)$ errors. Then these assumptions are inconsistent. There is no finite approximation or cut hypothesis on the masks. The proof follows in §§3–6.

## 3. Top rows with a common symbol

Fix $y$. At every occupied position where it is defined write $X_{as}=T_y C(a,s)$. An initial record is
$$
              (a,s,j),\qquad x=X_{as},\quad z=X_{aj},\qquad
                   x\in D_s\cap D_j,\quad z\in A .
$$
For each $y,x$ we regard its records as edges $e=(s,j)$ labelled by $z_e=z$. They form a simple bipartite graph on two copies of $\mathcal S$, since $x,s,y$ determine $a$. Given $s$ any particular $z$ occurs at most $K$ times. Given $j$ the same bound follows since $z,j,y$ determine $a$ and $x$ occurs at most $K$ times in that row. Thus all three pair multiplicities among $s,j,z$ are bounded by $K$, and each coordinate has multiplicity at most $Kn$.

For another record at the same $y,x$ write its data as $(a',S,J)$ with $Z=X_{a'J}$. Call the two records compatible if
$$
                      z\in D_S\cap D_J,\qquad Z\in D_s\cap D_j.    \tag{6}
$$
We will prove there are $\Omega(n^6)$ ordered compatible pairs over $y,x$. The important freedom is that the tests of the *opposite* top row must lie in the two masks. The second test need not lie in the masks on its own side.

For the proof assume that the number is $o(n^6)$ along a subsequence. Pass to a cut limit $D$ of the zero-one mask matrices on $A\times\mathcal S$, using the two uniform probability spaces. One can align the two unit intervals by nested weak regularity as in [arm symmetry §2](arm-symmetry.md). The finite matrices are constant on the vertex mesh. Write $\overline D_n$ for the average of $D$ on each mesh cell. Then $\overline D_n\to D$ in $L^1$ by approximation with continuous functions, and the difference between the finite mask and $\overline D_n$ has cut norm $o(1)$. Write $D_n(p,s)=1_{D_s}(p)$. By (4) either $D=1/2$ almost everywhere or $D>1/2$ on a set of positive measure.

### 3.1. Producing many initial records

We give details that will also control exceptional sets in the second case. Let $P\subset A$, $I\subset\mathcal S$, both of fixed positive relative size, and for some $d\ge1/2$ assume
$$
     \#\{(z,s)\in P\times I:\overline D_n(z,s)<d\}\le\epsilon n|I|.
                                                                    \tag{7}
$$
We use a fixed lower bound $|P|/n\ge u>0$. The permitted $\epsilon$ below will depend on $\delta,u$, independently of how small the fixed fraction $|I|/n$ is.

Keep entries with $s\in I$ and $X_{as}\in P\cap D_s$. Their number over $y,a,s$ is at least
$$
                   \delta n\,\sum_{s\in I}|P\cap D_s|/2
                                   -o(n^2|I|).
$$
Indeed at each $s$ the count sums $G(p,C(a,s))$ over $p\in P\cap D_s$ and occupied $a$, by uniqueness of $y$ at $p,C(a,s)$. Use column injectivity and cut discrepancy. The mask sum is at least $d(|P|-\epsilon n)|I|-o(n|I|)$ by (7). Thus the number of kept entries is at least $c n^2|I|$ with $c=\delta u/16$ if $\epsilon\le u/2$ and $n$ is large.

Pair two kept entries at the same $y,a$ in order, giving at least $c^2 n^2|I|^2$ choices by Cauchy–Schwarz. Require additionally $x=X_{as}\in D_j$. For each $y,a$ this is a cut test of $D_n(x,j)$ between two independent kept entries, with $x$ of multiplicity at most $K$. Replacing by $\overline D_n$ costs $o(n^4)$ in total, negligible for the fixed fraction $|I|/n$. The choices with $\overline D_n(x,j)<d$ are at most $\epsilon n^2|I|^2$. Indeed fix the bad pair $x,j$, then $a,s$ have at most $n|I|$ choices and $y$ is determined. The same count applies to either of $\overline D_n(z,s)<d$ and $\overline D_n(z,j)<d$, fixing $z$ and the indicated column, with $a$ and the other column free. Therefore after requiring the extra incidence and
$$
                \overline D_n(z,s),\ \overline D_n(z,j)\ge d,       \tag{8}
$$
there are at least $(c^2/4)n^2|I|^2$ records for $\epsilon<c^2/32$. These are valid initial records, with a possible additional restriction on their own second test. This calculation takes $\epsilon$ **before** the size of the column group is known.


## 4. A region of density strictly greater than one half

Suppose first $D>1/2$ on positive measure. We can meet (7) with $d>1/2$ and $\epsilon$ as small as required in §3.1. Indeed some $d>1/2$ has a positive measure set of column profiles exceeding $d+\theta$ on a set of rows of measure at least $2u_0$, for constants $\theta,u_0>0$. By separability in $L^1$, a positive fraction of those profiles are arbitrarily close to one such profile. Take its indicated row set and that column group. By Markov the fraction of bad row indices in the original row space, averaged over that group, can be made arbitrarily small. Round both sets on the vertex mesh and use the $L^1$ convergence of $\overline D_n$, leaving margin $\theta/2$ before rounding. Take $u$ smaller than $u_0$ times a lower bound for $|A|/n$. This proves the claimed order of choices.

Under the sparse compatibility assumption we may now fix $y,x$ with at least $\kappa n^2$ records from §3.1 and $o(n^4)$ compatible pairs, for some constant $\kappa>0$. This follows by averaging and the bound $n^2$ per $y,x$. Group the edges by label $z$, with edge set $E_z$. Keep the labels of multiplicity at least $\kappa n/2$. There are at least $\kappa n/(2K)$ such labels, by the upper bound $Kn$.

For any fixed small $\lambda>0$, all but an arbitrarily small fixed fraction of the rows of $\overline D_n$ can be covered in normalized $L^1(\mathcal S)$ by a bounded number of balls of radius $\lambda$. Indeed approximate $D$ by a fixed rectangular step function in $L^1$ and use Markov, or use separability and the convergence in measure of the profiles. Thus a set $L$ of $\Omega(n)$ retained labels has mutual row distances at most $2\lambda$. For $z,Z\in L$, (8) gives
$$
 \frac1{|E_z|}\sum_{(s,j)\in E_z}
           \big(\overline D_n(Z,s)+\overline D_n(Z,j)\big)
                   \ge 2d-8K\lambda/\kappa .                     \tag{9}
$$
This uses only the $K$ bounds on the two coordinate multiplicities given $z$. Choose $\lambda$ so that the right hand side is greater than $1+(d-1/2)$.

For each fixed $z$ one can replace both averages at $Z$ in (9) by those for $D_n$ at cost $o(1)$ in mean absolute error over $Z\in L$, uniformly in $z$. Indeed each index weight is at most $2K/(\kappa n)$ and the mask difference has vanishing cut norm. Thus for all but $o(n^2)$ ordered pairs in $L^2$, at least a fraction $(d-1/2)/2$ of $E_z$ has $Z\in D_s\cap D_j$, by the union bound. The reverse holds simultaneously. Choose the records independently in these two groups. We obtain $\Omega(n^4)$ compatible pairs at this $y,x$, a contradiction.

## 5. The critical density

Suppose now that $D=1/2$ almost everywhere. Use §3.1 with the whole grid, $d=1/2$ and no exceptions. Fix $y,x$ with a graph of $\Omega(n^2)$ edges and $o(n^4)$ compatible pairs as above. Write $l(z,s)=2D_n(z,s)-1$ on $A\times\mathcal S$, of vanishing cut norm. For $e=(s,j)$ write $H_e(Z)=l(Z,s)l(Z,j)$ and set
$$
                 \xi(e,e')=H_e(z_{e'})H_{e'}(z_e).
$$
Expanding the four indicators in (6) gives
$$
             16\#\{\text{compatible pairs}\}
                    =\sum_{e,e'}(1+\xi(e,e'))+o(n^4).             \tag{10}
$$
For a term with just one factor from $e$, fix $z_e$ first. The remaining factors from $e'$ are bounded weights depending only on $e'$ at this fixed label. The cut test on one index of $e$ and the label of $e'$ has multiplicities at most $K$ and $Kn$, respectively, so costs $o(n^3)$ per fixed label. The reverse estimate is identical. If both factors of $e$ and none of $e'$ occur, write $a(Z)=|E_Z|/(Kn)$. Then
$$
              \sum_{s,j}\left|\sum_Z a(Z)l(Z,s)l(Z,j)\right|
                                    =o(n^3)
$$
by fixing $j$ and applying the cut estimate with the optimizing signs in $s$. Multiply by $Kn$ and use simplicity of the edge graph. This proves (10).

Thus all but $o(n^4)$ pairs have $\xi=-1$. Keep at least half the edges with one common sign of $H_e(z_e)$. There are still $\Omega(n^6)$ simple six-cycles in the bipartite graph by the six-cycle lower bound, for example by counting pairs of length-three paths between the same endpoints and applying Cauchy–Schwarz. The number of three-step paths is $\Omega(n^4)$ by trimming to minimum degree $\Omega(n)$, and nonsimple choices cost $O(n^5)$.

Here is the error check for adjacent pairs. At each $(z,Z)$ split the edges with label $z$ by the sign of $H_e(Z)$. For any fixed $\tau>0$, only $o_\tau(n^2)$ pairs $z,Z$ can have matching signs in two reverse buckets both of size at least $\tau n$, since their product counts failures of $\xi=-1$. Each such label pair supports at most $2K^2 n$ ordered adjacent edge pairs. The small buckets account for at most $2\tau n^3$ choices of edge and reverse label. Each has at most $2K$ adjacent edges with that label. Take both orders and let $\tau$ decrease to zero. This proves that only $o(n^3)$ adjacent pairs fail, each with $O(n^3)$ extensions to six-cycles. Nonadjacent failures cost $o(n^4)n^2$.

On a surviving cycle the product of the fifteen $\xi$ is negative. But for any label $Z$ the product of $H_e(Z)$ over the cycle equals one, because each vertex index is used twice. Multiply at the six test labels and remove the six equal diagonal signs to get a positive product. This contradiction proves the compatible-pair claim in the critical case as well.

## 6. Complete both rectangles

For every compatible pair keep the two top rows of two ordered rectangles with column pairs $(s,j)$ and $(S,J)$. Choose the bottom row $w$ of the first rectangle with
$$
                    X_{ws},X_{wj}\in D_S\cap D_J
$$
and the bottom row $W$ of the other rectangle with $X_{WS},X_{WJ}\in D_s\cap D_j$. For fixed $y,s,j,S,J$ the candidates for $w$ already include the first top row $a$, by (6) and the requirements on $x$. If there are fewer than $\tau n$ candidates, there are fewer than $\tau n$ possible $a$ and each determines $a'$ by the common upper left symbol and column $S$. This costs at most $\tau n^6$ initial pairs. The same applies on the other side. Thus for small enough fixed $\tau$ we obtain $\Omega(n^8)$ ordered pairs of rectangles with the extra parameter $y$. Each of the four tests $T_y C$ from one rectangle belongs to both masks on the other.

For clarity, without requiring the masks, there are $O(n^7)$ pairs of rectangles glued at the top left entry, before $y$ is drawn. One rectangle has at most $n^4$ choices and the other has at most $n^3$ given that entry. A prescribed ordered pair of symbols, one at a specified position of each rectangle, has $O_K(n^5)$ completions unless both specified positions are the shared one. Indeed choose the first rectangle with one prescribed label in at most $n^3$ ways. Given the shared label and a prescribed nonroot label, the second has at most $Kn^2$ choices. First choose the root column, which determines the top row. A prescribed top right entry then has at most $K$ column choices, a prescribed lower left entry determines the row, and a prescribed lower right entry determines the row once the second column is chosen. Exchange rectangles when necessary.

A failure of (3) at any of the fifteen cross comparisons therefore costs $o(n^8)$ choices, including coincidences. A failure of (5) at a position of one rectangle tested by a label from the other costs $o(n^8)$ as well. Indeed each fixed table position leaves at most $n^2$ choices of its rectangle and $n^3$ of the opposite one. A specified erroneous test row determines at most one $y$ given the test symbol. This uses all the original error estimates before imposing any activation. 

Multiply the sixteen cross comparisons. Fifteen signs must be negative and the common label compared with itself gives a positive product. On the other hand at each test from the opposite rectangle the four entries multiply to one by (5), since each row and column occurs twice. The whole product is positive. This finishes the proof of the table impossibility.


## 7. Application to the missing sign

Assume $K_-=o(1)$. On any family of triangles with $m\le K$ for fixed $K$ we have
$$
                       \sum_{\tau:m\le K}|Q_\tau|=o(n^3)          \tag{11}
$$
by [centre split (3a)](centre-split.md) and Cauchy–Schwarz, since each outer triple is counted at most $K$ times. At a test $p\in A_b$ use $z=P_b p$ and $W=g(p,c)g(a,z)$. As in [missing paths §2](missing-paths.md), the symmetric difference between the positive $W$ set and the union of the two negative-centre baseline sets has negligible size on this family. Indeed the baseline has size $n/4+o(n)$ in triangle mean before restriction, its negative comparisons in the whole system cost $2K_- n^4+o(n^4)$, and (11) gives the same positive count up to total error $o(n^4)$. On all but $o(n^4)$ tests of the family this gives
$$
       g(p,c)g(a,P_b p)=
             \begin{cases}
                f(p,s)&\text{if }G(p,t)=0,\\
                h(s,P_b p)&\text{if }G(p,t)=1.
             \end{cases}                                         \tag{12}
$$
The second branch uses the angle flip at $b$. Where the two candidate signs agree there is no dependence on $t$ in this equation.

Suppose (1) fails. Fix $b$ with $|A_b|=n/2+o(n)$ supporting $\Omega(n^2)$ contrary occurrences and $o(n^3)$ errors in (12), possible by averaging. Make the table on $a,s$ with entries $C(a,s)=c$ from these occurrences. Indeed $a,s$ determine $t$, then $r=T_b t$ and $c=P_s r$. Conversely $c,s$ determine $r$, then $t=P_b r$ and $a=T_s t$, so each column is injective. The row multiplicity is at most $K$ by construction. Keep the $\Omega(n)$ columns of size at least $\delta n$ for a sufficiently small fixed $\delta>0$.

Use $A=A_b$ and
$$
      D_s=\{p\in A_b:f(p,s)=h(s,P_b p)\}.
$$
Every retained column satisfies
$$
                  |D_s|=|A_b|/2+nd_{bs}/4
                                 \ge |A_b|/2-o(n).
$$
Equation (12) supplies (5) with $v_a(p)=g(a,P_b p)$ and $w_s(p)=f(p,s)$. This contradicts the table result. This proof uses neither a list approximation for the $D_s$ nor a rate on $D_4$.

## 8. The size of the escaping mass

The number of triangles at each $b,s$ equals $n(1+d_{bs})/8+o_{L^1(b,s)}(n)$ by [reverse words §5](reverse-words.md). This uses the central edge count in the $b$ matching with respect to $s$. In particular the total is $(1/8+o(1))n^3$. Choose $\eta_n\downarrow0$ slowly enough that
$$
                    \Pr_{b,s}(d_{bs}<-\eta_n)\le1/2+o(1)
$$
by approximate skew symmetry in $L^1$. Indeed the event and its reverse intersect with probability $o(1)$ for such a choice. Also $\mathbb E (d_{bs})_-=\mathbb E|d_{bs}|/2+o(1)$. Thus by (1),
$$
 \Pr_\tau(m\le K)
 \le\mathbb E_{b,s}(1+d_{bs})1_{\{d_{bs}<-\eta_n\}}+o(1)
 \le\frac{1-\mathbb E|d_{bs}|}{2}+o(1).
$$
This proves (2). The proof works also within any fixed positive-density subset of labels by requiring $b,s$ both in that subset and using conditional means there.

Finally $\mathbb E_\tau m=(8+o(1))M$. A uniform bound on $M$ thus violates (2) for sufficiently large fixed $K$. Passage to subsequences proves the positive lower limit assertion for $K_-$. Equivalently a bound $O(n^3)$ on two-copy prisms over missing tips suffices by the factorial identity of [the parallel count §4](ramsey/wp-map.md).

This still permits almost all triangle mass at growing multiplicities, even when the fraction of occupied centres supporting a reversal is positive. There is no strict half gap here.


[DATA] [check_codex_column_masks.py](code/check_codex_column_masks.py) checked 6,696 triangle keys and 9,516 masked comparisons on 11,897 systems. On 84 separate auxiliary tables it checked the exact expansion with all sixteen terms, 17,098 six-cycle identities and 97,890 quadruples of columns with compatible top rows. The latter gave 148,505 compatible top pairs and 1,854,489 double extensions counting degeneracies. These are checks of identities and multiplicities, not of asymptotic lower bounds.

