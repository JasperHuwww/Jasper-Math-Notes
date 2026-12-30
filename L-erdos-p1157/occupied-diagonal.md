# An occupied-centre comparison rules out rows with tight linear multiplicity

[PROOF, provisional hand proof for audit] We use the half regime, $N=O(n^2)$ and $K_+=o(1)$ as in [centre split §1](centre-split.md). No rate on a spectral norm is used here. The diagonal is related to [marked reversals §§3–5](marked-reversals.md) and [the parallel pivot argument](ramsey/pivot-diagonal.md). The new features are a triangle-removal count on a family of matchings, and dealing with a diagonal identity seen on just **one** row mask.

## 1. Statement

There is no sequence of sets $I\subset X$, $|I|\ge\delta n$ for fixed $\delta>0$, such that the triangles
$$
      (a,s,t),\quad(r,b,t),\quad(r,s,c),\qquad
                  F(a,b)=G(a,c)=H(b,c)=0
$$
satisfy
$$
        \lim_{\epsilon\downarrow0}\limsup_n
        n^{-3}\#\{\tau:a\in I,\ m(a,b,c)\le\epsilon n\}=0 .        \tag{1}
$$
This is the full multiplicity with no marks on the internal edges. In particular [moving rectangles §6](moving-rectangles.md) and this result give
$$
  \boxed{\quad N=O(n^2),\quad D_4=O(1/n)
               \quad\Longrightarrow\quad\liminf_n K_+>0
                \quad\text{at half density.}\quad}                \tag{2}
$$
Here $D_4=\sum_l\sigma_l(g/n)^4$ for the signs between the two input parts. Section 9 strengthens the spectral condition to uniform integrability, even locally on one positive-density set of input rows or symbols. The conclusion concerns **only occupied centres**, whereas [fresh flip §1](fresh-flip.md) requires no spectral assumption for the sum of the two centre bits.

Write $x_j^t=T_j t$, and use $M_t$ for the matching from rows to labels at $t$. For any occupied centre $(p,t)$ and eligible arms $i,k$,
$$
            g(x_k^t,P_i p)=-g(x_i^t,P_k p)                        \tag{3}
$$
apart from $o(n^4)$ choices. This follows directly by adding the complemented comparison to $K_+$ as in [arm symmetry §1](arm-symmetry.md). The complement costs the same up to $o(n^4)$ by the cut bound on $G$. No comparison at a missing centre will be used.

## 2. Finite states at $j$

Suppose (1) holds. For each $j$ let $U_j=I\setminus A_j$. Consider triples $j,t,a$ with $x=x_j^t\in I$, $a\in U_j$ and $G(a,t)=1$. Put $i=M_t a$. Except for $o(n^3)$ triples we have $F(x,i)=1$ by the angle flip at $t$, and $v=P_i x$ gives a triangle of §1 at $(a,j,v)$ with all outer pairs missing by the other two angle flips. For fixed $j,t$ call this $v$ the prediction at $a$.

There are $\Omega(n^3)$ such triples. Indeed count ordered pairs of the edges at $t$ with rows in $I$. Their sum is $\Omega(n^3)$ by Cauchy–Schwarz and the cut estimate on $G$. On all but $o(n^3)$ pairs exactly one order has $F(a,j)=0$. Each failure of one of the other angle conditions determines the triangle, by the Latin property.

We can assign a bounded number of colours to the pairs $(j,t)$ and keep $\Omega(n^3)$ triples so that, whenever $j,t,a$ and $j,u,a$ are kept and the colours at $j$ coincide, their predictions $v,v'$ satisfy
$$
           \#\{p\in U_j:g(p,v)\ne g(p,v')\}=o(n)                  \tag{4}
$$
uniformly. Passing to a subsequence is harmless.

Here is the selection. By (1) choose $\rho>0$ small and retain a positive fraction of the triples by requiring $v$ to be in the list of symbols with $m(a,j,v)\ge\rho n$. At any fixed $a,j$ this list has size at most $1/\rho$, since $t$ determines all the other data. First separate the distances on $U_j$ between members of these bounded lists. After passing to a subsequence, for some small fixed $\kappa>0$ and some $\eta_n\downarrow0$, discard a small fixed fraction of positions $a,j$ so that every list pair at a remaining position has distance divided by $n$ either below $\eta_n$ or above $\kappa$. To see this take a weak limit of the finite measures placing mass $n^{-2}$ at each distance divided by $n$. Choose $\kappa$ at a continuity point with arbitrarily small mass in $(0,\kappa]$, then send the lower cutoff down slowly through continuity points. Discarding one position costs at most $n$ triples.

For any far pair on the list at $j,a$, a typical $t$ has at least $\kappa n/3$ distinguishing rows $p\in U_j$ active at $t$, by the cut estimate on $G$ applied to the fixed difference set. The exceptional $j,a,t$ total $o(n^3)$ since the lists have fixed bounded size. Draw $h$ uniform test rows for each $j$, with $h$ fixed sufficiently large. At a triple still retained, the probability of missing a far pair is at most $\rho^{-2}(1-\kappa/3)^h$. At each test $p$ encode invisibility when $p\notin U_j$ or $G(p,t)=0$. When visible, encode the index of its prediction on the list at $j,p$ with a second threshold $\rho'>0$. This is a bounded alphabet. If the prediction fails to exist or to qualify, discard that $(j,t)$ altogether. The expected number of pairs discarded for the $h$ tests is as small a fraction of $n^2$ as desired by taking $\rho'$ small **after** $h$, using (1) and the negligible angle errors. Delete also triples failing (3) at any visible test with centre $(x_j^t,t)$ and arms $i,M_t p$. They cost $o(n^3)$ in expectation since $(x_j^t,t,i,M_t p)$ recovers $j,t,a,p$. Thus a deterministic choice retains $\Omega(n^3)$ triples. Colour by the tuple of test states.

At same-colour pairs the visible tests have exactly the same predictions. At such a test $p$, (3) expresses $g(p,v)$ as minus $g(a,\text{prediction at }p)$, so the two predictions at $a$ agree in sign on the tested rows. All far pairs were distinguished. This proves (4). The fixed cutoff $\rho$ applies to the rows $a$ used for the count, while the smaller cutoff $\rho'$ applies only to tests. No separation on all untrimmed lists is being assumed.

## 3. Obtaining the common activation

For each $a,j$ and colour take the set of retained letters at that position and colour. Choose $t,u$ in the same set. Use
$$
 x=x_j^t,\quad p=x_j^u,\quad i=M_t a,\quad l=M_u a,\qquad
               v=P_i x,\quad v'=P_l p .
$$
We claim there are $\Omega(n^4)$ choices with
$$
                  F(p,i)=G(p,t)=1 .                              \tag{5}
$$
This is a simultaneous condition involving two shadows.

If (5) has $o(n^4)$ successes, fix $a$. Each set of letters gives a matching
$$
                 \{(x_j^t,M_t a):t\text{ in the set}\}
$$
from $X$ to $Y$. Both coordinates are injective in $t$, and the matchings for fixed $a$ are edge-disjoint since $a,i$ recover $t$, then $x,t$ recover $j$. Their edges are positive positions of $u_a(p,i)=f(p,i)g(p,P_i a)$ because both incidences hold on the diagonal. On the rectangle of a matching the count of positive positions equals twice the count of (5) up to $o(n^2)$ uniformly, since the two shadows separately balance on the rectangle by cut discrepancy. Summed over all $a,j$ and the boundedly many colours this is $o(n^4)$.

A contradiction now follows from the graph triangle removal lemma in its usual edge-disjoint triangles form. Choose one $a$ with $\Omega(n^2)$ matching edges but $o(n^3)$ positive positions counted over the matching rectangles. Take a tripartite graph on $X,Y$ and the $O(n)$ matching indices. Include the matching edges and join each index to both sets of its endpoints. There are $\Omega(n^2)$ edge-disjoint triangles from the matchings. Every triangle uses a positive position on the rectangle of its index, so there are $o(n^3)$ triangles in all, which is impossible. This proves (5).

## 4. A masked identity and its diagonal

On (5) put $w=P_i p$. By the actual angle at $i$ we have
$$
                         g(p,v)=-g(x,w)                          \tag{6}
$$
apart from $o(n^4)$ cases. The angle $i,x,p$ leaves only the choice of $j$, since $t=P_j x$, $u=P_j p$ and $a=T_i t$. Coincidences $t=u$ cost $O(n^3)$.

Set
$$
         J_{tu}=\{k:H(k,t)H(k,u)=1,\ x_k^u\in I\}.
$$
For $k\in J_{tu}$ with $F(p,k)=1$, the angle at $u$ gives $F(x_k^u,j)=0$, except for $o(n^5)$ choices over the records and $k$. The angle fixes $j,u,k$, leaving $a,t$. Therefore $x_k^u\in U_j$. By (4) and the two uses of (3) at $(p,u)$ and $(p,t)$,
$$
 g(x_k^u,v)=g(x_k^u,v')=-g(a,P_k p)=g(x_k^t,w) .                   \tag{7}
$$
The first equality costs $o(n)$ errors per record by injectivity at $u$. For the second, the comparison $p,u,l,k$ leaves only $t$ since $p,u$ recover $j$ and $l,u$ recover $a$. For the third, $p,t,i,k$ leaves only $j$ since $a=T_i t$ and $u=P_j p$. Thus (7) costs $o(n^5)$ errors in total. The direct uses of (3) explain the two conditions in (5).

Crucially $j\in J_{tu}$ and $F(p,j)=1$, yet the endpoint equality at $k=j$ contradicts (6). To make this single exception count we next control the number of possible pairs $v,w$.

Choose $t,u$ with $\Omega(n^2)$ records satisfying (6) and having $o(n)$ errors in the endpoint equality of (7) on their masks, at a uniform vanishing tolerance. This is possible by (5) and Markov. Write $J=J_{tu}$. The pair $j,v$ determines a record since $x=x_j^t$ and $v$ recover $i$, and $a=T_i t$. Likewise $j,w$ determines it by using $p$. In particular $|J|=\Omega(n)$. View the records as a table with rows $v$, columns $j$ and entries $w$. Put
$$
       R_k=x_k^t,\quad S_k=x_k^u,\quad
       D_{vw}=\{k\in J:g(S_k,v)\ne g(R_k,w)\}.
$$
The maps $k\mapsto R_k,S_k$ are each injective. For every position of the table,
$$
                   j\in D_{vw},\qquad
                 \sum_{k\in D_{vw}}F(S_j,k)=o(n) .                \tag{8}
$$


## 5. Removing the mask

First, for every fixed $K$ only $o(n^2)$ positions can have the pair $(v,w)$ repeated at most $K$ times. Otherwise restrict to a positive-density table of those positions. Then
$$
     \sum_{k\in J}g(R_k,w)g(S_k,v)=o(n)
$$
in mean absolute error on the table. Indeed for any $v$ sum over all $w$, using the cut bound on $g$ on the $R_k$ rows with fixed signs. Then use the bound $K$. Also the mask in (8) has size $|J|/2+o(n)$ in table mean, by the cut bound on $F$ and injectivity of $S_j$. Since the product is positive there up to the errors of (8), it must be negative on the complement up to $o(n)$ errors in mean. After trimming we have a positive-density table with
$$
             g(R_k,w)=g(S_k,v)f(S_j,k)\quad(k\in J)                \tag{9}
$$
apart from $o(n)$ errors per position.

We recall the bounded case of the rectangle argument from [three reversals §3](three-reversals.md). On a fresh uniform label $y$, call a symbol $w$ active if $T_y w$ belongs to $\{R_k:k\in J\}$. In total $\Omega(n^3)$ choices of $y$ and a table position have an active entry. This uses cut discrepancy of $G$, since a symbol occurs at most $n$ times in the table. Counting rectangles of active positions by Cauchy–Schwarz gives $\Omega(n^5)$ choices including $y$. Glue two such rectangles at their upper left symbol $q$, keeping the same $y$. Cauchy–Schwarz over $y,q$ gives $\Omega(n^8)$ pairs. The eight free indices are $y,q$ and, per rectangle, the two column indices and bottom row. The top row is then specified by $q$ and its column. Given $q$ each nonroot symbol has atoms at most $K/n$ under these free choices, by using the fresh column on the top row or the fresh row on the bottom. Thus the fifteen comparisons across the two lists other than $q,q$ have diffuse pair atoms and the angle sign at $y$ is negative outside $o(n^8)$ choices. The root-root sign is positive. But on each of the four tests $T_y w$ from the other list, (9) makes the product of the four columns of a rectangle equal to one, by cancellation of the two row and two column factors. The free $y$ costs $o(1)$ probability for an error at each evaluation. The product of all sixteen comparisons would be positive. This proves the bounded-repetition assertion.

Now trim up to a slowly diverging repetition threshold. Choose a uniform remaining table position. Conditional on $v,w$, the rows $S_j$ have maximal atom $o(1)$ by injectivity, and the unconditional atom of any such row is $O(1/n)$ because $j$ occurs at most $n$ times. Apply the transposed [fresh flip (5)](fresh-flip.md) to the sets $D_{vw}\subset Y$ with these random rows. Its small-incidence hypothesis is exactly (8). Since $N=O(n^2)$ we obtain
$$
                      \mathbb E |D_{vw}|/n=o(1).
$$
Keep $\Omega(n^2)$ positions on which $|D_{vw}|=o(n)$ uniformly.

Finally at fixed $v$ there are only boundedly many $w$ needed after trimming. Here are details so this step uses no spectral rate. Write $U=\{R_k:k\in J\}$, with $|U|\ge c n$ for fixed $c>0$. All but $o(n)$ symbols $w$ have at least $cn/3$ labels $y$ with $T_y w\in U$, by cut discrepancy of $G$. For two distinct symbols $w,w'$ let $e(w,w')$ count labels with both active in the full square and both opposite crosses occupied. The total is $O(N)$ by charging the actual box. Remove symbols with total cost above $C n$ at a large fixed $C$. These deletions cost arbitrarily small fixed table mass since each symbol occurs at most $n$ times.

At fixed $v$, every two remaining columns $g_w,g_{w'}$ agree up to $o(n)$ on $U$ since both agree with $g(S_k,v)$ via $R_k$. The two sets of activating labels on $U$ intersect in at most $e(w,w')+o(n)$, because a missing cross gives a difference of the signs at one of the tested rows, counted at most once in each direction. Greedily select a sublist with pair costs at most $c^2 n/100$, losing a factor at most $1+100C/c^2$. The size $l$ of a nonempty selected list satisfies
$$
                         c^2/9\le 1/l+c^2/100+o(1)
$$
by Cauchy–Schwarz on the activating label sets. This proves the claimed bound.

There are now $O(n)$ pairs $v,w$. At each such pair every realizing $j$ lies in its one exceptional set $D_{vw}$ by the diagonal in (8). These $o(n)$ choices each recover the record, contradicting the retained $\Omega(n^2)$ positions. This proves §1.

## 6. Scope

For the spectral corollary (2), a putative subsequence with $K_+\to0$ admits a further subsequence satisfying [moving rectangles (10)](moving-rectangles.md), which implies (1). Thus (2) follows. This argument has no conclusion for $K_-$ separately and no contradiction just from the two centre counts being positive.


## 7. A positive atom already forces the linear scale without a spectral rate

We can improve the route to (2). Take $N=O(n^2)$ and $K_+=o(1)$ without the hypothesis on $D_4$. On a convergent typical sequence of input rows $a$ with $\beta=P\{1\}>0$, in the notation of [arm symmetry §9](arm-symmetry.md), we claim
$$
          \lim_{\epsilon\downarrow0}\limsup_n n^{-2}
               \#\{\tau:\text{outer row }a,\ m(a,b,c)\le\epsilon n\}=0 .
                                                                    \tag{10}
$$
This strengthens [moving rectangles (9)](moving-rectangles.md). We will resample twice, first on internal labels and then on outer symbols.

If (10) fails, [moving rectangles (8)](moving-rectangles.md) allows us to select $\Omega(n^2)$ triangles at $a$ in whole fibres with
$$
          l_n\le m(a,b,c)\le M_n,\qquad l_n\to\infty,\quad M_n=o(n).
$$
Use the approximating sections $D_s$ of $\{u=1\}$ in [arm symmetry (16)](arm-symmetry.md). Approximate these further by list entries $D^j$ with mean symmetric difference $o(n)$ and list size $k_n$ growing sufficiently slowly that
$$
                    k_n=o(\sqrt{l_n}),\qquad k_n M_n=o(n).
$$
Here $j$ depends on $s$. Under the uniform law of the selected triangles each of $s,b,c$ has atoms $O(1/n)$. Indeed $s,b$ specify the triangle at $a$, as do $s,c$. We have
$$
               |D^j\cap A_b|/n=\beta/2+o_{L^1}(1)
$$
by (17) there. Moreover on this test set $f(p,s)=g(p,P_s a)$ up to $o(n)$ errors in triangle mean by (16) there. Consequently, writing
$$
 U_{bcj}=\{p\in D^j\cap A_b:g(p,c)\ne g(a,P_b p)\},
$$
we have $\mathbb E n^{-1}\sum_{p\in U_{bcj}}F(p,s)=o(1)$ by [centre split (3)](centre-split.md) at the retained $a$. The only use of typicality at $a$ here is the same comparison error as in arm symmetry §9.

Condition first on $b,c,j$. Dropping classes below $\sqrt{l_n}$ costs $o(1)$ since each $(b,c)$ originally had at least $l_n$ members. The conditional atoms of $s$ are at most $1/\sqrt{l_n}$. Thus [fresh flip (5)](fresh-flip.md) yields
$$
                         \mathbb E |U_{bcj}|/n=o(1).               \tag{11}
$$
Keep the law after this deletion. Now condition only on $b,j$, discarding classes of size below $\sqrt{M_n n/k_n}$ at a cost of $O(\sqrt{k_n M_n/n})=o(1)$. The conditional atoms of $c$ are at most $\sqrt{k_n M_n/n}=o(1)$. On the common set
$$
                 V_{bj}=\{p\in D^j\cap A_b:g(a,P_b p)=-1\}
$$
we have $\mathbb E n^{-1}\sum_{p\in V_{bj}}G(p,c)=o(1)$ by (11). Use fresh flip again, now for the shadow $G$ with random column $c$. This gives $\mathbb E|V_{bj}|/n=o(1)$.

It follows that the same diffuse conditional law of $c$ has
$$
      \mathbb E n^{-1}\#\{p\in D^j\cap A_b:G(p,c)=0\}=o(1)
$$
by (11). This is impossible by the common occupied set estimate. Explicitly, draw $c,c'$ independently given $b,j$. At least $\beta n/2-o(n)$ labels in mean take $c$ into $D^j\cap A_b$, and by Cauchy–Schwarz at least $(\beta^2/4-o(1))n$ labels in mean take both there. Of these only $o(n)$ in mean can have a missing cross, by the last display and injectivity in the label. Coincidence has probability $o(1)$, while distinct symbols have pair atoms $o(1/n)$ from the marginal and conditional bounds. Their total expected both-positive count is therefore $o(n)$ since the unweighted sum is $O(N)=O(n^2)$. This proves (10).

## 8. No saturated mass in a typical product limit

Assume only $N=O(n^2)$ in the half regime and $K_+=o(1)$. For every fixed $\zeta>0$, every subsequence has a further subsequence on which one may discard at most $\zeta n$ input rows so that **every** convergent selection among the remaining typical rows as in [arm symmetry](arm-symmetry.md) has
$$
               P\{-1\}=P\{1\}=0,\qquad P\text{ symmetric}.         \tag{12}
$$
The row mean law is symmetric too. Thus there are no near-constant rectangles of either sign on a positive proportion of rows at fixed positive area. The other input part obeys the same conclusion.

First observe that if a positive fraction of typical rows on a subsequence have the property that every convergent selection from them has $\beta>0$, then (10) holds uniformly on these sets. Indeed failure gives a diagonal selection at $\epsilon_n\downarrow0$, and extracting a cut limit contradicts (10). This gives (1), which §§1–5 exclude.

Apply this observation to $h_q(a)=\mathbb E_x m_a(x)^q$ for any fixed odd $q$. A positive lower bound on $h_q$ on a positive fraction of rows would force $\beta>0$ on every limit by [arm symmetry (14)](arm-symmetry.md). Hence the mean positive part tends to zero, and so does the mean absolute value by the global skew of the row means. Trim $o(n)$ rows by a slow diagonal to make every fixed odd moment tend uniformly to zero. This gives symmetry of the row mean law in every remaining limit. By [arm symmetry §6](arm-symmetry.md) it implies symmetry of $P$ (at $L=0$ or $1$ this follows directly from the column mean and second moment).

To exclude atoms at the endpoints we keep track of the multiplicity law. This is the reason for allowing a fixed arbitrarily small deletion in the assertion about all convergent selections.


For each row $a$, form the nonincreasing sequence
$$
      d_k(a)=n^{-2}\#\{\tau:\text{outer row }a,\ m(a,b,c)\le n/k\},
                  \qquad k\ge1 .
$$
On any subsequence extract a weak limit of the empirical laws on the compact countable product $[0,1]^{\mathbb N}$. Its random sequence $d$ is nonincreasing. The event $\inf_k d_k=0$ has probability zero. Indeed, if it had probability $\gamma>0$, choose $k_l$ increasing so that
$$
     \Pr(\inf_k d_k=0,\ d_{k_l}\ge 1/l)<2^{-l-2}\gamma .
$$
Every finite intersection of the open conditions $d_{k_l}<1/l$ then has probability at least $\gamma/2$. By weak convergence, demanding a slowly growing number of these conditions on the finite rows retains at least $\gamma n/3$ rows. They satisfy (1), a contradiction.

Thus for some $c>0$ the open condition $d_k>c$ has probability greater than $1-\zeta/2$ simultaneously for all $k$. Applying weak convergence again to finitely many conditions and increasing their number slowly gives, after the allowed deletion, $d_{k(n)}(a)>c$ for $k(n)\to\infty$ at every retained row. This is incompatible with (10) on any selection whose limit has $\beta>0$. Symmetry gives (12). In particular a positive fraction with rectangles of fixed positive area and error tending to zero at either sign would survive a sufficiently small deletion and give a contrary cut limit by [arm symmetry (12)](arm-symmetry.md) or its positive counterpart.

Combining this last consequence directly with [centre split §9](centre-split.md) proves (2) again. More generally, under $K_+=o(1)$ and $N=O(n^2)$, for every fixed $\epsilon,\delta>0$,
$$
  n^{-3}\#\{\tau: Q(\tau)\le1-\epsilon,\ m(a,b,c)\ge\delta n\}
                                      \longrightarrow0 .          \tag{13}
$$
Indeed the proof of centre split §9 after its spectral deletion produces the forbidden negative rectangles on a positive fraction of rows from just such a family. Equivalently, on all linear multiplicity scales one has active agreement in triangle mean, although the hypothesis only concerns occupied centres.

The general case of $nD_4\to\infty$ is open here. The intermediate correlations of centre split §8 must now live at sublinear multiplicity under the vanishing occupied-centre hypothesis.


## 9. A stronger spectral corollary on every positive-density subfamily

Still take $N=O(n^2)$ at half density. Write the ordinary singular value decomposition of the **unnormalized** sign matrix $g$ and let $g_{>L}$ be the part with singular values greater than $L\sqrt n$. The convention is equivalent to cutting $g/n$ at $L/\sqrt n$, as in [the parallel spectral tail test](ramsey/spectral-tails.md) for a different reversal statistic. Set
$$
      e_a(L)=\frac1n\sum_z |g_{>L}(a,z)|^2,\qquad
      e'_c(L)=\frac1n\sum_x |g_{>L}(x,c)|^2 .
$$
Each quantity belongs to $[0,1]$ by projection. If $K_+=o(1)$ then for every $\delta>0$ there is $\kappa_\delta>0$ such that for every fixed $L\ge1$,
$$
  \limsup_n\frac1n\#\{a:e_a(L)<\kappa_\delta\}\le\delta,\qquad
  \limsup_n\frac1n\#\{c:e'_c(L)<\kappa_\delta\}\le\delta.           \tag{14}
$$
In particular there is a slowly growing $L_n\to\infty$ such that both energies stay away from zero in probability, on a subspace of rank at most $n/L_n^2=o(n)$. The meaning is a positive lower tail, not convergence of the energies to one.

To prove this choose arbitrary $A\subset X$ of size at least $\delta n$ and mark all edges with row in $A$. The cut bound on $F$ makes this a dense family. By [centre split (13)](centre-split.md) there are $\Omega_\delta(n^3)$ triangles with $a\in A$ and $\epsilon\le Q\le1-\epsilon$ for a fixed $\epsilon>0$ independent of $A$. The constants may depend on the sequence. By (13) above we may restrict to $m\le M_n=o(n)$ at a loss of $o(n^3)$, choosing the cutoff slowly before the marks. All estimates are uniform over $A$.

Use the factorization $Q_b=(2/n)gJ_b^\top g$ from centre split §3. Replacing the first $g$ by $g_{\le L}=g-g_{>L}$ gives, for fixed $b,c$, a sum of squares over $a$ at most
$$
                 \frac4{n^2}(L^2 n)n=4L^2 .
$$
The contribution to the normalized triangle second moment on $m\le M_n$ is at most $4L^2 M_n/n=o(1)$ for fixed $L$. The part with first factor $g_{>L}$ is bounded at each $a,b,c$ by $2\sqrt{e_a(L)}$ by Cauchy–Schwarz. Thus it is impossible to have all $e_a(L)<\epsilon^2/16$ in $A$. Exchanging the inputs gives the column assertion, with a possibly smaller common constant. A diagonal over integer $L$ and countably many $\delta$ gives the simultaneous slowly growing cutoff.

It follows that $\liminf K_+>0$ if the squared rescaled singular values of $g/n$ are uniformly integrable, that is, writing $\lambda_l=\sigma_l(g/n)$,
$$
               \lim_{L\to\infty}\limsup_n
                    \sum_{\lambda_l>L/\sqrt n}\lambda_l^2=0 .      \tag{15}
$$
Indeed the sum is the mean of either energy. It suffices even that the mean row energy on some sets of fixed positive relative size tends to zero in this iterated sense, or likewise for the columns. For $nD_4=O(1)$ the sum in (15) is bounded by $nD_4/L^2$, proving (2) as a special case. Neither (14) nor (15) imposes an assumption on the other two shadows.

