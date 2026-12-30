# Counting checks for the two endpoint inputs

This is the finite-count companion to [the audit of occupied-diagonal §8](occupied-diagonal-8.md). It uses the notation and half-regime input estimates there. All orders of magnitude are along arbitrary subsequences. Error estimates on a selected positive-density family are in the original counting units unless a conditional probability is specified.

## 1. Comparisons and a resampling test

At an occupied $(p,t)$ take labels $i,k$ incident to both coordinates. Then, apart from $o(n^4)$ choices in total,
$$
             g(T_k t,P_i p)=-g(T_i t,P_k p).                    \tag{C1}
$$
The both-positive count is $n^4K_+^Y=o(n^4)$. On the square of eligible labels, the difference between the both-positive and both-negative indicators is the sum of the two binary crossed indicators minus one. Its sum is $o(n^2)$ uniformly per centre by the cut of $G$ on the two injectively indexed sides. This proves (C1). The test at an occurrence $\tau$ and $p\in A_b$ reads
$$
 F(p,s)G(p,t)=1\quad\Longrightarrow\quad
            W(p)=g(p,c)g(a,P_b p)=1                              \tag{C2}
$$
outside $o(n^4)$ errors. Indeed (C1) compares $g(a,P_b p)$ to $g(r,P_s p)$, and the angle at $s$ compares the latter to $g(p,c)$. The centre and arms recover the occurrence. Each exceptional angle leaves at most $n$ choices of $t$. Thus one can include $o(n^3)$ errors per base row in the typicality requirements. This recovers the part of [centre-split (3)](../../centre-split.md#2-two-disjoint-tests) used here.

For any orientation, the number of ordered distinct inputs and a common matching index for which both opposite crosses are occupied is at most $12N$. The initial ordered pair of edges determines the other two by Latin uniqueness. The four edges are distinct and span at most seven vertices. Degenerate equal inputs must be charged separately.

**Resampling lemma.** Given a random parameter $\omega$, take a test set $U_\omega\subset X$ and a random label $s$ with conditional law $\pi_\omega$. Suppose the unconditional atoms are $O(1/n)$ and the conditional atoms are uniformly bounded by $a_n$ with $(1+N/n^2)a_n=o(1)$. Then
$$
       \mathbb E\,n^{-1}\sum_{p\in U_\omega}F(p,s)=o(1)
               \quad\Longrightarrow\quad \mathbb E |U_\omega|/n=o(1).       \tag{C3}
$$
The roles of the three parts can be permuted. Here is a check of [fresh-flip §2](../../fresh-flip.md#2-a-common-missing-set-cannot-persist-under-diffuse-resampling).

Draw an independent uniform symbol $t$. Push the conditional law of $s$ to $x=M_t^{-1}s$, omitting undefined mass **without renormalizing**. Write $\rho$ for this subprobability, $b$ for its mass, $J=M_t(U_\omega\cap\operatorname{dom}M_t)$ and $d=|J|/n$. Put $A=\sum_x\rho(x)n^{-1}\sum_{y\in J}F(x,y)$. By angle flip at $t$, $\mathbb E(bd-A)=o(1)$. Each missing cross is paid for by a positive original incidence or an exceptional angle. The latter is negligible because $(t,s)$ has atoms $O(n^{-2})$ and the extra row has counting weight $1/n$.

For two independent draws from $\rho$, the fraction of common symbols at which both output labels are in $J$ has conditional integral at least $A^2$ by Cauchy–Schwarz. A missing opposite cross costs at most $bd-A$ in either direction by injectivity of the outputs of the other row. Repeats cost at most $a_n$, and $\mathbb E\rho(x)\le 1/n$ since $t$ is fresh. Thus
$$
         \mathbb E A^2\le2\mathbb E(bd-A)+a_n+12Na_n/n^2=o(1).
$$
It follows that $\mathbb E bd=o(1)$. The cut of $G$ gives $d=|U_\omega|/(2n)+o_{L^1}(1)$ by averaging over the independent $t$. Also $\mathbb E_t b=1/2+o_{L^1(\omega)}(1)$ by the degree error on $H$ and the unconditional label atom bound. This proves (C3).

## 2. Positive atom at a fixed base row

Fix a typical sequence $a$ with cut limit $u$ and common column law $P$ with $\beta=P\{1\}>0$. Approximate $\{u=1\}$ in measure by unions of vertex cells on the aligned intervals. Denote the sections by $D_s$. They satisfy
$$
 |D_s|/n=\beta+o_{L^1(s)}(1),\qquad
 \sum_s\#\{p\in D_s:f(p,s)\ne g(p,P_s a)\}=o(n^2).               \tag{C4}
$$
For the second assertion, first test $1-u_a$ on a **fixed** finite union of rectangles approximating the level set, pass to the cut limit and then let the approximation error tend to zero. Boundedness pays for the difference between the fixed approximation and the vertex cells. Similarly the sections admit finite-list approximations at any fixed mean accuracy. No pointwise convergence of the signs is used. By the cut of $F$, in mean over $(b,s)$,
$$
 |D_s\cap A_b|/n=\beta/2+o_{L^1}(1),\qquad
 |D_s\cap A_s\cap A_b|/n=\beta/4+o_{L^1}(1).                    \tag{C5}
$$
For the second test, use a fixed list first to balance $A_s$ on $D_s$ and then vary $b$. Both estimates apply on any $\Omega(n^2)$ occurrences at this row since $(b,s)$ is a key. On $D_s\cap A_b\cap A_s$ we have $W=1$ up to $o(n^3)$ errors by (C2)–(C4).

### Bounded multiplicities

Suppose $\Omega(n^2)$ occurrences at this row have $M(a,b,c)\le K$ for a fixed $K$. Write their symbols in a table $C(b,s)=c$. Each column is injective and each row has at most $K$ entries of a given symbol. For bounded multiplicity, a direct cut estimate suffices in place of singular-value truncation. We obtain
$$
        \sum_{(b,s)}\left|\sum_{p\in D_s\cap A_b}W(p)\right|=o(n^3).
$$
Replace $D_s$ by a fixed list. For each $b$ and list member the sum of the absolute inner products over **all** $c$ is $o(n^2)$ by the cut of $g$ against the fixed signed row weights. Each $c$ occurs at most $K$ times. Sum over $b$ and the fixed list, then send the list error to zero. By (C5), the positive half already accounted for on $A_s$ forces
$$
 g(p,C(b,s))=g(a,P_b p)f(p,s)\qquad (p\in D_s\cap A_b)           \tag{C6}
$$
apart from $o(n^3)$ errors. On this domain the sum of the right side is $o(n)$ in table mean absolute value, now by the cut of $f$ for each $b$ and section approximation. Hence on average $(\beta/4+o(1))n$ labels $y$ take $C(b,s)$ by $T_y$ into $D_s\cap A_b$. This is precisely the activation required in [moving-rectangles §1](../../moving-rectangles.md#1-statement). The check of its contradiction is in §4 below. Thus every fixed bounded range costs $o(n^2)$ occurrences.

### Diverging sublinear multiplicities

If (A) fails, monotonicity and a diagonal selection give a subsequence and $\Omega(n^2)$ occurrences in **whole** fibres with
$$
        l_n\le M(a,b,c)\le M_n,\qquad l_n\to\infty,\quad M_n=o(n).
$$
Indeed first choose thresholds $n/k$ with $k\to\infty$ slowly on a subsequence with a fixed positive mass, then delete a slowly increasing bounded range using the previous paragraph. Choose a list $D^j$ with mean section error $o(n)$, of size $k_n=o(\sqrt{l_n})$ and $k_nM_n=o(n)$. Both allowed sizes diverge. The index $j$ depends only on $s$.

On the uniform selected law, $s,b,c$ individually have atoms $O(1/n)$ by the two keys. Put
$$
 U_{bcj}=\{p\in D^j\cap A_b:g(p,c)\ne g(a,P_b p)\}.
$$
By (C2) and (C4), $\mathbb E n^{-1}\sum_{U_{bcj}}F(p,s)=o(1)$. There are at most $n^2/l_n$ fibres $(b,c)$. Drop classes $(b,c,j)$ of size below $\sqrt{l_n}$ at a relative cost $O(k_n/\sqrt{l_n})$. The conditional label atoms are at most $1/\sqrt{l_n}$, since $b,s$ determine the occurrence. Apply (C3) to deduce $\mathbb E|U_{bcj}|/n=o(1)$.

Next discard classes $(b,j)$ smaller than $\sqrt{M_n n/k_n}$. There are at most $nk_n$ classes, so the lost fraction is $O(\sqrt{k_nM_n/n})$. The conditional symbol atoms are at most $\sqrt{k_nM_n/n}$ by the full multiplicity upper bound. Marginal bounds and mean errors persist under both trimmings. On the fixed conditional set
$$
     V_{bj}=\{p\in D^j\cap A_b:g(a,P_b p)=-1\}
$$
the mean normalized number of positive $G(p,c)$ is negligible by the first resampling. Apply (C3) in the $G$ orientation. This makes $\mathbb E |V_{bj}|/n=o(1)$, so $G(p,c)=1$ on $D^j\cap A_b$ up to negligible mean error.

Now draw $c,c'$ independently given $b,j$. By (C5) and Cauchy–Schwarz they have at least $(\beta^2/4-o(1))n$ common matching labels in expectation taking both into this set. A missing cross costs $o(n)$ by injectivity. Coincidence has probability $o(1)$ and each ordered distinct pair has probability $o(1/n)$ by multiplying one unconditional bound by one conditional bound. The expected count of both-positive crosses on distinct symbols is at most $12N\cdot o(1/n)=o(n)$. This contradiction proves (A). For general subcubic $N$ the two conditional atom bounds here need not suffice for (C3).

## 3. No positive set of rows can concentrate at the linear scale

Here is a reconstruction of [occupied-diagonal §§2–5](../../occupied-diagonal.md#2-finite-states-at-j), proving (B). Suppose there is a family as in (B). Write $x_j^t=T_j t$ and $U_j=I_n\setminus A_j$. Consider triples $j,t,a$ with $x=x_j^t\in I_n$, $a\in U_j$ and $G(a,t)=1$. Set $i=M_t a$. Except for negligible angle errors $F(x,i)=1$ and $v=P_i x$ gives a valid occurrence at $(a,j,v)$. There are $\Omega(n^3)$ triples by counting ordered pairs of cells at $t$ with both rows in $I_n$ and using the single-cross property. The other missing-pair failures are exceptional angles, each of which recovers the full triangle.

**Finite tests.** By (B) retain positive mass with $M(a,j,v)\ge\rho n$ for fixed $\rho>0$. The list at each $a,j$ has size at most $1/\rho$ since $t$ determines the rest. Use distance on $U_j$ between sign columns divided by $n$. After subselection, discard a small fixed fraction of positions $a,j$ to make all remaining list distances either $o(1)$ uniformly or greater than a fixed $\kappa>0$. Indeed the measures charging each listed distance by $1/n^2$ have bounded mass. Take a weak limit, choose an upper continuity point with small mass in $(0,\kappa]$, and decrease the lower continuity cutoff slowly. A position costs at most $n$ triples.

For each far pair its distinguishing set has at least $\kappa n/3$ rows occupied at $t$ except for $o(n)$ values of $t$, uniformly by the cut of $G$. Choose a large fixed number of independent test rows for each $j$. For any good triple the union bound for missing a far pair is at most $\rho^{-2}(1-\kappa/3)^{\#\mathrm{tests}}$. At each test $p$ encode an invisible state outside $U_j$ or if $G(p,t)=0$. Otherwise encode the index of the prediction at $p$ in a list using a **second**, smaller fixed threshold $\rho'$. Discard the pair $j,t$ if a visible test fails to give this index. By (B) the expected cost can be made arbitrarily small after fixing the number of tests. Failures of (C1) at the centre $(x,t)$ cost $o(n^3)$ retained triples in expectation because $(x,t,i,M_t p)$ recovers $j,t,a,p$. Also discard triples whose far pairs were missed. Thus some choice keeps positive density with a bounded alphabet of colours on $j,t$.

For two retained triples with common $j,a$ and colour, the predictions at visible tests coincide. By (C1) the two predictions $v,v'$ at $a$ agree in sign on those tests. Consequently their columns agree on $U_j$ except on $o(n)$ rows uniformly.

**Common activation.** Pair $t,u$ in one colour at $a,j$, writing $p=T_j u$, $l=M_u a$, $v'=P_l p$. There are $\Omega(n^4)$ paired records with $F(p,i)=G(p,t)=1$. To check this, at fixed $a$ each $j$ and colour gives a matching of edges $(T_j t,M_t a)$. The matchings are edge-disjoint since $a,i$ recover $t$, then $x,t$ recover $j$. All matching edges have positive sign $f(p,i)g(p,P_i a)$. On a matching rectangle the number of positive products equals twice the number of both-positive entries up to $o(n^2)$ uniformly by the two separate cuts. If the assertion failed, one could fix $a$ with $\Omega(n^2)$ edges and $o(n^3)$ summed positive entries. Join each of the $O(n)$ matching indices to both endpoint sets and include the matching edges. The tripartite graph has $\Omega(n^2)$ edge-disjoint triangles, and at most $o(n^3)$ triangles in total since every completing edge is positive. Graph triangle removal gives the contradiction.

**The masked diagonal.** On activated records set $w=P_i p$. The angle at $i$ gives $g(p,v)=-g(x,w)$ except for $o(n^4)$ records since $i,x,p$ leave only $j$. For $k$ defined at $t,u$ with $T_k u\in I_n$ and $F(p,k)=1$, the angle at $u$ gives $T_k u\in U_j$ up to $o(n^5)$ exceptions. Thus
$$
 g(T_k u,v)=g(T_k u,v')=-g(a,P_k p)=g(T_k t,w)
$$
outside $o(n^5)$ errors by the finite tests and (C1) at $(p,u),(p,t)$. The first comparison costs $o(n)$ per record by injectivity. The two centre records $(p,u,l,k)$ and $(p,t,i,k)$ leave at most $n$ choices each. The special case $k=j$ is allowed to be an error.

Fix $t,u$ retaining $\Omega(n^2)$ records with uniform $o(n)$ errors by trimming and averaging. Let $J$ be the labels defined at both with $T_k u\in I_n$, and $R_k=T_k t,\ S_k=T_k u$. Both maps are injective. In the table with position $(v,j)$ and symbol $w$, both $(j,v)$ and $(j,w)$ recover the record. In particular $|J|=\Omega(n)$. Define
$$
       D_{vw}=\{k\in J:g(S_k,v)\ne g(R_k,w)\}.
$$
The two comparisons say exactly
$$
            j\in D_{vw},\qquad \sum_{k\in D_{vw}}F(S_j,k)=o(n).     \tag{C7}
$$

**Removing the mask.** Suppose a positive fraction of positions have $(v,w)$ repeated at most a fixed $K$ times. Restrict to them. Then $\sum_{k\in J}g(R_k,w)g(S_k,v)=o(n)$ in mean absolute value by the cut of $g$ at fixed $v$, summing over $w$ with multiplicities bounded by $K$. The mask $F(S_j,k)=1$ has size $|J|/2+o(n)$ in table mean by the cut of $F$. Thus (C7) forces
$$
                       g(R_k,w)=g(S_k,v)f(S_j,k)
$$
up to $o(n)$ exceptions per position after trimming.

For a fresh label $y$ keep entries $w$ with $T_y w\in R(J)$. The cut of $G$ and at most $n$ copies per symbol give $\Omega(n^3)$ active positions summed over $y$. Two Cauchy–Schwarz applications for rectangles give $\Omega(n^5)$ rectangles summed over $y$, and gluing two at their top-left symbol $q$ and $y$ gives $\Omega(n^8)$ pairs. The eight free indices are $y,q$ and the two columns and lower row of each rectangle. The top rows are recovered. The sign contradiction in §4, final paragraph, applies with this common test domain. Therefore bounded pair repetition has negligible mass.

Trim to a slowly diverging lower bound on repetition. Given $v,w$, a uniform surviving position has $S_j$ atoms $o(1)$ by injectivity. Unconditionally the atoms are $O(1/n)$. Apply (C3) transposed to (C7), then trim so $|D_{vw}|=o(n)$ uniformly.

Finally put $|R(J)|\ge cn$. Except for $o(n)$ symbols, at least $cn/3$ labels take a symbol into $R(J)$ by the cut of $G$. Drop those exceptions and symbols whose total both-cross counts with other symbols exceed $C n$. Since the sum is $\le12N$ and each symbol occurs at most $n$ times, large fixed $C$ preserves positive density. At fixed $v$ all surviving columns agree on $R(J)$ up to $o(n)$ errors via their common comparison with $g(S_k,v)$. Greedily choose a sublist of symbols with pair costs at most $c^2n/100$, losing a factor at most $1+100C/c^2$. Two activating label sets overlap in at most $c^2n/100+o(n)$ points. A missing cross would require a column mismatch on $R(J)$, counted at most once in each direction. For a sublist of size $l$, Cauchy–Schwarz gives $c^2/9\le 1/l+c^2/100+o(1)$. Thus each $v$ permits only boundedly many $w$. The $O(n)$ remaining pairs permit only $o(n)$ choices each of $j$ by (C7), contradicting $\Omega(n^2)$ positions. This proves (B).

+## 4. Checking the moving rectangles used for bounded multiplicity

This verifies the combinatorial step [moving-rectangles §§1–4](../../moving-rectangles.md). Use the table $C(b,s)$ and masks of (C6), with at most $K$ occurrences of any symbol per row and one per column. Trim to $o(n)$ errors per position. A test of an entry $c$ is the row $T_y c$ for one common label $y$. We need two rectangles with a shared top-left symbol such that every test from either rectangle belongs to both row masks and both section masks of the other rectangle. Tests on the same side are unnecessary.

**First column.** At fixed $y,s$ take the rows whose entries pass their own two masks. For a pair $b,w$ of these rows also require $z=T_y C(b,s)\in A_w$. The cut of $F$ keeps half the square up to $o(n^2)$ uniformly, since $b\mapsto z$ is injective. The activation in §2 and Cauchy–Schwarz give $\Omega(n^4)$ records. Put $q=C(b,s)$, $x=T_y C(w,s)$. At fixed $y,q$, these records are edges $e=(s,w)$ with $b=b(s)$ recovered, and label $x_e=x$. Each $x$ occurs at most $n$ times, at most once at a given $s$ and at most $K$ times at a given $w$ or $b$. Each pair $b,w$ also occurs at most $K$ times.

**Two columns with the same root.** Use a second record $(S,W)$ with top row $B$ and $x_{e'}=X'$. The root test $z$ is already valid on both sides. Put
$$
 M(e,e')=1_{\{X'\in D_s,\ x\in D_S\}},\quad
 H_e(p)=f(p,b)f(p,w),\quad \xi=H_e(X')H_{e'}(x).
$$
Here $A_b,A_w$ are the masks on the first side and $A_B,A_W$ those on the second. Sixteen times the number of ordered pairs with $M=1$, $X'\in A_b\cap A_w$, $x\in A_B\cap A_W$ is $\sum M(1+\xi)+o(n^4)$ uniformly in $y,q$. To verify the expansion, in any term with one sign from the first edge, fix $x_e$ and partition the first edges by a finite section approximation. The remaining cut test of $f(X',b)$ or $f(X',w)$ has multiplicities at most $n,K$, so costs $o(n^3)$ for each fixed $x_e$ and class. The same applies with the roles reversed. With two signs from just one edge, approximate both sections and use
$$
       \sum_{b,w}\left|\sum_p a(p)f(p,b)f(p,w)\right|=o(n^3),
                         \qquad |a|\le1 ,
$$
by fixing $w$ and using the cut, then multiply by at most $Kn$ for pair and label multiplicity. Each list approximation costs at most $n^2\sum_s|D_s\triangle D_s^{\rm list}|$. Take the fixed-list error down after the limit.

If there were only $o(n^6)$ valid pairs, one could fix $y,q$ with $\Omega(n^2)$ edges and $o(n^4)$ pairs having $M=1,\xi=+1$. Retain a common sign of $H_e(x_e)$ at density at least $\delta>0$. Group columns by a fixed list approximation with error at most $\epsilon n$ per good column, losing at most $\delta n/4$ columns. A class $I$ of size $\Omega(n)$ has edge density at least $\delta/2$ on $I\times[n]$. The number of ordered six-cycles is at least $(\delta/2)^6 |I|^3 n^3-o(n^6)$ by the sixth power of the largest singular value of the incidence matrix, subtracting repetitions. Within the class, the loss from $M=0$ on any pair is at most $60\epsilon |I|^3n^3$ by fixing the columns and varying the row of the offending label. Choose $\epsilon$ before the list, depending only on $\delta$.

Nonadjacent bad edge pairs have at most $O(n^2)$ extensions each. For adjacent edges the $o(n^4)$ bound alone would be insufficient. Group first edges by $(x_e,p,H_e(p))$ with $p\in D_s$. A bad pair uses two reversed buckets with the same sign. The number of such bucket pairs with both sizes at least $\tau n$ is $o_\tau(n^2)$. At most $(1+K)n$ adjacent pairs arise from each, by the label multiplicities at a vertex. The small buckets contain at most $2\tau n^3$ edge-test pairs, each allowing at most $1+K$ adjacent partners. Charge either order, then let $\tau$ decrease. Thus only $o(n^3)$ bad adjacent pairs exist, each with $O(n^3)$ extensions.

A surviving six-cycle would have all fifteen pair signs negative. Yet for each test the product of the six $H_e$ is one, since $w$ and $b(s)$ occur in pairs. Multiply at the six test labels and remove the six equal diagonal signs. This gives product $+1$, a contradiction. Hence there are $\Omega(n^6)$ valid initial pairs.

**Extension with masks.** Keep $a_0=0$ or $1$ auxiliary indices, each with at most $n$ choices, and an arbitrary family of at least $\delta' n^{6+a_0}$ valid records. At fixed $y,b,B$ choose a pair $(s,S)$ with $C(b,s)=C(B,S)=q$ and $z=T_y q$ defined, using mass $1/(Kn)$ per pair and a null outcome for the remainder. Each column has at most $K$ partners and each $z$ at most $K^2$ realizations. Keep $w,W$ and auxiliary indices uniform. The event has probability at least $\delta'/K$. Trim the columns to within $\epsilon' n$ of their respective fixed section approximations, preserving at least $\delta'/(2K)$. Partition the draws by the two list indices and the cell of $z$ in a partition into $m_0$ equal intervals, up to vertex rounding. Draw $(j,J')$ independently in the same class. By conditional Jensen the probability that both draws succeed is at least $(\delta'/(2K))^2$.

For the new left column we need $\widetilde x,\widetilde z\in D_S$ and $x_{e'},z\in D_j$. Here tildes refer to the second draw. The two nonroot tests cost at most $4\epsilon'$ together since $w,W$ are still independent before success and both maps into test labels are injective. For the root tests let $H_0$ be the number of list-index pairs. Discard refined classes of mass below $\tau/m_0$ at cost at most $H_0\tau$. Each second root then has conditional atoms at most $K m_0/(\tau n)$ within its interval. The first draw can be unconditioned when bounding its disagreement cost, since $y$ is free and the original $z$ has atoms at most $1/n$ for fixed $b,B,s,S$. Thus the first root error is bounded by
$$
 \frac K\tau\,\frac1n\sum_S\frac{m_0}{n^2}
 \sum_{I}\sum_{p,p'\in I}|1_{D_S}(p)-1_{D_S}(p')|.
$$
The second is bounded by exchanging the draws. In the aligned order of (C4) these averages tend to zero in the iterated limit by approximation of the level set by finite unions of interval rectangles. The valid order of choices is $\epsilon'$ small in terms of $\delta',K$, then the list, then $\tau$, then $m_0$, then large $n$. There is no requirement that $\epsilon'$ be small relative to the reciprocal of its own list size.

The second pair has atoms $O(1/n)$ on retained classes. This gives $\Omega(n^{7+a_0})$ ordered successful extensions. Drop $J'$ at a cost of at most $K$ choices. Start with $a_0=0$, then reverse sides and take the already extended column $j$ as the common auxiliary index with $a_0=1$. The second draw then ensures compatibility with this same $j$. This produces $\Omega(n^8)$ ordered pairs of full rectangles.

**Final sign test, also used in §3.** Before imposing success expose the eight free indices $y,q,s,S,w,W,j,J$, with the last two the added columns. Root rows are determined by $q,s,S$. Given $q$, nonroot symbols have atoms at most $K/n$ by exposing a fresh row or column last. In §3 the row coordinate is $v$, the column is the matching index $j$, and the test $T_y w=R_k$ determines $k$ uniquely. The two symbol lists are independent given $q$ before imposing success, and $y$ is free. Undefined entries contribute no mass. Hence each nonroot comparison across the two lists has unconditional pair atoms $O_K(n^{-2})$, including comparisons with one root. Angle errors and coincidences cost $o(n^8)$ in all fifteen such comparisons. The root-root product is positive by incidence. The product of the sixteen comparison signs must be negative. But on each opposite test the four signs in one rectangle multiply to $+1$ by cancellation of the two row and two column factors in (C6). Evaluation errors cost $o(n^8)$ since $y\mapsto T_y c$ is injective and each tested position has $o(n)$ exceptional rows. The product over the eight tests is therefore positive. This finishes the bounded case and the common-domain version used in §3.
