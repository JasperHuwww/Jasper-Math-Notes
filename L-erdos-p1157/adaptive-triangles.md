# Complementary spectral ranks at the multiplicity of each triangle

**Later result.** [Residual masks (3)](residual-masks.md) strengthens the input estimate here to the entire tail. [Weighted descent (2), (12)](weighted-descent.md) gives a lower multiplicity bound and the dense-square consequence.

[PROOF, provisional hand proof] Use a one-colour partial Latin square in the half regime, with $N=o(n^3)$ as in [reverse words §§3–5](reverse-words.md). No rate on the shadow cuts or the angle errors is imposed. The fixed-rank projection facts used below are those of [one product §2](ramsey/one-product.md) and [pivot transfer §1](ramsey/pivot-transfer.md). Here the rank is chosen separately at each tip. In particular the list need not have tight multiplicities on any one scale.

## 1. Statement

Take **any** list of distinct triangles
$$
      (a,s,t),\quad (r,b,t),\quad (r,s,c),
           \qquad F(a,b)=G(a,c)=H(b,c)=0.
$$
Write $m=m(a,b,c)$ for the number of occurrences in this list at the same outer triple, always at least one on the list. At a fixed tip the $s$ are distinct. At $b$ write $P_b:A_b\to B_b$ for the matching $X\to Z$. Use $f,g,h$ for twice the corresponding shadow indicators minus one. Put
$$
 W(p)=g(p,c)g(a,P_b p),\quad Q=2\int_{A_b} W,\quad
 d_{bs}=2\int_{A_b} f(p,s)h(s,P_b p),\quad
 U=\{p\in A_b:W(p)=-1\},
$$
where integrals use probability on the full part. Write $B_J(k)=\sum_{j\le k}\sigma_j(J/n)^2$, padding with zeros, and round real rank bounds up. The full normalization for a list average is $n^3$, with no conditioning. Write $\preceq$ for domination up to a nonnegative error with list average $o(1)$.

For **every** $A=A_n\to\infty$ the following holds without any reversal assumption:
$$
                        |Q|\preceq B_g(A m).                       \tag{1}
$$
Now require only that the list have $o(n^4)$ failures of the two tests together, that is
$$
            n^{-3}\sum_{\tau}\int_U [F(p,s)+H(s,P_b p)]=o(1).     \tag{2}
$$
This holds on every list if $K_3^Y=o(1)$, by reverse words (6). Write $q$ for $Q$ clipped to $[0,1]$. Then
$$
 \boxed{\qquad
  \max\left(\frac{1-d_{bs}}2,\frac{1-b_*}{1+b_*}\right)
   \preceq q\preceq B_g(A m),\qquad
  b_*=\min\{B_f(A n/m), B_h(A n/m)\}.
 \qquad}                                                          \tag{3}
$$
In particular $(1+B_g(A m))(1+b_*)\succeq 2$. At either adjacent sign one must use the **same occurrence** in this test. Also
$$
            \lim_{\epsilon\downarrow0}\limsup_n
               n^{-3}\#\{\tau:q\le\epsilon\}=0.                  \tag{4}
$$
The last assertion uses the one-orientation removal argument of [moving glue §§1–2](ramsey/moving-glue.md). Its use removes the $N/n^3$ term in the multiplicity scale in [nested rectangles (1)](nested-rectangles.md). It does not remove every use of a configuration count in the subsequent agreement arguments.

## 2. Simultaneous restriction at separated ranks

For any sign $J$ write $\lambda_j=\sigma_j(J/n)$ and $D_k$ for its first $k$ terms in entry scale, with a single ordered singular basis throughout. Put $R_k=J-D_k$. For $k\lambda_{k+1}^2=o(1)$, the normalized squared column norms of $D_k$ equal $B_J(k)+o_{L^1}(1)$, and likewise on rows. For example, when $J=g$, the angle flip at $b$ transfers $D_k$ to its negative transpose on $A_b\times B_b$ in mean square. This follows by testing the difference against itself, using the flip for $g$ and rank at most $2k$ versus residual norm $\lambda_{k+1}$. The normalized Frobenius norm of the difference is bounded. The entrywise product $gD_k$ is then invariant on that domain in mean absolute error. Testing it against arbitrary row or column marks and using the other two shadow cuts gives the stated spread, as in one product (4). The column and row norms are at most one by projection on the opposite side.

We need the following strengthened version for an arbitrary set $\mathcal J_n$ of integer ranks with $\sup_{k\in\mathcal J_n}k\lambda_{k+1}^2=o(1)$. Write $i$ for a column of $J$, $x$ for a row and let $L(x,b)$ be any indicator at cut distance $o(1)$ from $1/2$. Then
$$
 \mathbb E_{i,b}\ \sup_{k\in\mathcal J_n}
     \left|2\int_x L(x,b) D_k(x,i)^2-B_J(k)\right|=o(1).          \tag{5}
$$
In addition, for a cut-small $J$, the same supremum for the first moment $2\int_x L(x,b)D_k(x,i)$ is $o(1)$ in mean, with zero target. Either assertion also works with rows and columns exchanged.

At a single such rank replace $D_k^2$ inside the integral by $JD_k$. To see this in absolute mean, at each fixed $b$ insert any signs of $i$ choosing the absolute values. The test against $R_k$ is a row and column weighting of $D_k$, of rank at most $k$ and normalized Frobenius norm at most one. Its normalized nuclear norm is at most $\sqrt k$, so the error vanishes. Now the cut of $L$ removes its centred part in mean over $b$ at each $i$, since $JD_k$ has normalized column norm at most one and bounded cut-small kernels have $o(1)$ probability operator norm. The full column mean is the squared projection norm. For the first moment, use the same cut and bound the full column means in $L^2(i)$ by $\lambda_1=o(1)$.

For uniformity, first truncate all ranks at $n$. Divide $[0,1]$ into intervals of fixed length at most $\eta$. In each occupied bin of $B_J$ keep its least and greatest allowed ranks. At these finitely many endpoints all the preceding estimates hold, with mean of the maximum error $o_\eta(1)$. For every column the squared column distance from any intermediate projection to its lower endpoint is bounded by the difference of the endpoint squared column norms, by orthogonality. Thus the mean of the **maximum** such squared distance is at most $\eta+o_\eta(1)$ by endpoint spread. Cauchy and the norm bound one give (5) and the first moment after sending $\eta$ to zero. This argument also applies to an empty rank family by taking the supremum of nonnegative errors to be zero.

## 3. Two projections at a moving dyadic rank

For any $C\to\infty$ put $j_0$ equal to the first power of two at least $C m$. Among $j_0,2j_0,\ldots,2^{\lfloor\log_2 C\rfloor}j_0$ choose $j=j(m)$ minimizing $j\lambda_{j+1}^2$ for $J=g$. The elementary budget
$$
                \sum_{j=1,2,4,\ldots}j\lambda_{j+1}^2\le2           \tag{6}
$$
follows by charging the previous half of each dyadic block, with the singleton $j=1$ charged at index one. Thus all selected ranks are separated. They satisfy $Cm\le j\le 2C^2m$, and we allow ranks past $n$.

Replace $g(p,c)$ by $D_j(p,c)$ in $Q$, then replace $g(a,P_b p)$ by $D_j(a,P_b p)$. For **each** replacement the mean squared error over occurrences is at most $8/C$. For the first, fix $a,b$ and divide $c$ by the chosen $j$. For any test $v_j$ on $X$ of norm at most one, depending on $a,b,j$ but common to the class,
$$
  \frac1n\sum_{c:m>0}m\,\langle v_{j(m)}, R_{j(m)}(\cdot,c)\rangle^2
       \le \frac1C\sum_j j\lambda_{j+1}^2\le\frac2C .             \tag{7}
$$
Indeed at each $j$ the nonnegative sum can be extended to all columns after replacing $m$ by $j/C$. Use $v_j=1_{A_b}g(a,P_b\cdot)$ and account for the factor two. For the second error fix $b,c$ and use the transpose test with $1_{B_b}D_j(T_b\cdot,c)$, $T_b=P_b^{-1}$. Its norm is at most one and **it may depend on $j$**. No number of bins is paid in (7).

The resulting expression is bounded in absolute value by the geometric mean of the two restricted squared norms in (5), using $L=F$ or the transpose of $H$. Both the $(b,c)$ and $(a,b)$ marginals of the list have atoms at most $1/n^2$ in full normalization. Arithmetic mean and (5) give (1) with $2C^2\le A$.

## 4. The two masks and the reciprocal scale

By the two common-neighbour estimates and degree concentration at $b$, the fraction in full units of $p\in A_b$ with $F(p,s)=H(s,P_b p)=0$ is $(1+d_{bs})/8+o_{L^1}(1)$ over $b,s$, by reverse words (7). This also holds in the list law, since $b,s$ leave at most $n$ choices. Therefore
$$
   |U|/n\preceq (1+d_{bs})/8,\qquad
   Q=2|A_b|/n-4|U|/n\succeq(1-d_{bs})/2.                          \tag{8}
$$
In particular clipping changes $Q$ by $o(1)$ in list mean. If (4) failed, a positive mass of occurrences on a subsequence would have $d_{bs}\to1$ uniformly after trimming. These involve a positive density of ordered label pairs. Retain a positive density of these pairs with matching size $n/2+o(n)$. The equation $f(p,s)=h(s,P_b p)$ then holds on $A_b$ with $o(n^3)$ total errors. This contradicts [moving glue §2](ramsey/moving-glue.md) on the directed selector, with both multipliers $+1$. Equivalently, symmetrize by $d_{bs}+d_{sb}=o_{L^1}(1)$ and use [symmetric centres (2)](symmetric-centres.md). The argument uses no symmetry of the original list.

Choose $j=j(m)$ between $Cn/m$ and $2C^2n/m$ by the construction of §3 with $f$ in place of $g$. Use (6) also for these singular values. For each fixed tip, $U$ is common to its $m$ occurrences. Therefore
$$
 \frac1m\sum_{s\text{ at tip}}
       \left|\int_U R_j(p,s)\right|^2
       \le \frac nm\lambda_{j+1}^2\le 1/C                         \tag{9}
$$
by extension to all columns. Write $\mu_b$ for uniform probability on $A_b$ and $u=\mu_b(U)$, with arbitrary zero conventions for empty domains. We may discard $b$ with $|A_b|<n/3$ at negligible list cost. By the $F$ test of (2) and (9),
$$
       \int_U D_j(p,s)\,d\mu_b(p)=-u+o_{L^1}(1).
$$
By both assertions of (5), restricted to the diffuse pairs $(b,s)$, this projected column has $\mu_b$-mean $o_{L^1}(1)$ and second moment $B_f(j)+o_{L^1}(1)$. Test against $1_U-u$. Cauchy gives
$$
        u^2\preceq u(1-u)B_f(j),\qquad u=(1-q)/2+o_{L^1}(1).
$$
There is no need to divide by a possibly small $u$. For $b'=B_f(j)$, the square of $(u-(1-u)b')_+$ is at most $(u^2-u(1-u)b')_+$. Hence $(1-q)/(1+q)\preceq B_f(A n/m)$ for $2C^2\le A$. Use $P_b U\subset B_b$ with uniform measure on $B_b$ and $h^\top$ for the other bound. This proves (3).

## 5. Consequences for individual lists

The following statements concern lists satisfying (2), and remain true after taking **any** sublist and recomputing its own multiplicities.

* For any $1\le L\le n$ with $B_g(L)=o(1)$, all but negligible occurrence mass has $m/L\to\infty$ in probability. Indeed $B_g(C L)=o(1)$ for every fixed $C$ by monotonicity of the singular values. Use a slowly diverging $A$ in (1) on any contrary fixed-multiple range, then use (4). In particular $mD_4(g)$ stays away from zero in iterated lower tail, where $D_4(g)=\sum_j\sigma_j(g/n)^4$. Otherwise take a positive sublist with $m\le L$ and $LD_4(g)\to0$, and use $B_g(L)\le\sqrt{LD_4(g)}$. This last bound has no additive count term.
* On every part of the list with $q\le 1-\epsilon$, both adjacent signs have energy at least $\epsilon/(2-\epsilon)-o(1)$ in positive-deficit mean at rank $A n/m$. If instead $\min(B_f(n/L),B_h(n/L))=o(1)$, then on $m\ge c L$ for each fixed $c>0$ the agreement $Q=1+o_{L^1}(1)$ holds and $B_g(A m)=1+o_{L^1}(1)$ there for every $A\to\infty$. Use (3) first for a slowly growing factor in the adjacent ranks, then (1) with the requested factor.
* For every $m\le C L$ range with $B_g(A L)\le 1-\epsilon$ at some $A\to\infty$, the same argument gives the two adjacent lower bounds at rank $A n/m$ in positive-deficit mean. Apply (1) to $A/\max(1,C)$ first. In particular these assertions do not require a fixed fraction of the list in a single dyadic class.

For example, consider occurrence laws of total mass bounded below on which $\log m/\log n$ converges in probability to $\theta$. If for some $\eta>0$ the energy below rank $n^{1-\theta+\eta}$ vanishes on one adjacent sign, then $g$ is approximable to normalized Frobenius error $o(1)$ at **every** rank $n^{\theta+\xi}$ with fixed $\xi>0$. This follows by squeezing the ranks on the given occurrence law, taking $A$ slowly growing. The energy conclusions concern the original matrices, not just their restrictions to labels seen in this law.

## 6. A spectral criterion for the unsigned count

Let $R=1+N/n^2$. A consequence in the same regime is
$$
 \boxed{\quad
 R=O(r),\qquad \min(B_f(r),B_h(r))=o(1),\qquad B_g(n/r)=o(1)
      \quad\Longrightarrow\quad\liminf K_3^Y>0,
       \qquad 1\le r\le n .\quad}                                \tag{10}
$$
This has the structure of [nested rectangles §5](nested-rectangles.md), with head energies instead of fourth sums and a non-strict comparison to the configuration scale. We include the details since the distribution of the reused symbols need not be diffuse on pairs.

Suppose $K_3^Y\to0$ on a subsequence and pass to a fixed minimizing adjacent side, say $f$. Write $L=n/r$. Both $r,L\to\infty$ since the first $k$ terms of each sign carry at least $k/n$ of the energy for integer $k\le n$. By §5 the full triangle law satisfies $m/L\to\infty$ in probability and $Q\to1$ in mean absolute error. In particular active agreement holds.

Choose $C\to\infty$ so slowly that $B_f(Cr)=o(1)$. After discarding $o(n)$ label indices, every remaining column has $o(1)$ normalized distance from the residual $R_{\lceil Cr\rceil}$ in $L^2$, uniformly. Thus for each fixed $\xi>0$, any unit-ball test has at most $O_\xi(n/(Cr))=o_\xi(L)$ remaining columns with absolute normalized response at least $\xi$, by the residual operator bound. This applies also to tests defined after the deletions.

Resample two triangles independently at the same hole $a,b$ as in [three reversals §5](three-reversals.md), giving outer symbols $c,c'$. The single marginals of $(b,c),(b,c')$ have atoms $O(1/n^2)$ and $g_c,g_{c'}$ agree up to $o(n)$ on $A_b$ in mean. If their full difference set $D$ has size at least $\xi n$, trim to at most $o(n)$ differences on $A_b$, discarding $o(1)$ mass. The column $f_b$ then responds to $1_D$ with absolute correlation at least $\xi/2$. Consequently for a prescribed $c,c'$ there are only $o_\xi(L)$ choices of retained $b$, giving atoms $O_\xi(L/n^2)$ on this restricted symbol-pair law.

Their full inner product tends to zero there in absolute mean. Indeed in one slot remove the first $\lceil L\rceil$ terms of $g$ at cost $o(1)$ by its single marginal and $B_g(L)=o(1)$. The squared residual response against the other full column costs at most $O_\xi(L)\lambda_{\lceil L\rceil+1}^2=o(1)$ by the pair bound, with $\lambda$ for $g$. Their distance is therefore $1/2+o(1)$ and the difference set fills the complement of $A_b$ up to $o(n)$ in mean. Sending $\xi$ to zero gives
$$
          \mathbb E\min\{\operatorname{dist}(g_cg_{c'},1),
                          \operatorname{dist}(g_cg_{c'},f_b)\}=o(1)
$$
in normalized Hamming distance.

Now [synchronization §§1–3](ramsey/synchronization.md), using [five reversals (5)](five-reversals.md), gives both permutations on a linear set of labels. Apply [paired switches §6](paired-switches.md) in the dual orientation. At a fixed Hamming radius $1/8$ the surviving $f$ columns have at most $K=O(1+L/C)=o(L)$ neighbours by the same unit-ball test, taking the column itself as test. The removed labels are negligible. Thus $N=\Omega(n^3/K)$, whereas $KN/n^3=O(K/L)=o(1)$. This proves (10).

For instance if $N=O(n^{5/2})$, vanishing energy in the leading $\lceil\sqrt n\rceil$ directions of the input and of either adjacent sign suffices. For all three output choices together, this example requires the condition on all three signs. Testing a specified orientation uses only two. The argument gives the sum of the two centre counts.

## 7. A localized alternative on arbitrary graphs of label pairs

Let $D$ be any symmetric set of ordered label pairs and
$\mathbb E_{b,s}1_D(b,s)K_3(b,s)=o(1)$, with the normalization of [pair centres §1](ramsey/pair-centres.md). Then (2) holds on all triangles with $(b,s)\in D$. At fixed $b,s$ the two crossed indicators have joint $11$ and $00$ counts differing by $o(n^2)$ uniformly, by the cut at the two independent arm endpoints. Therefore the two crossed signs are opposite almost always on these pairs. The flip at $s$ on the central and test rows converts this to the first agreement in (2), and the dual flip gives the second. An exceptional flip determines those two actual edges and leaves at most $n$ choices of $b$. These arguments count both signs together.

For any positive-density $D$ the triangle list has mass $|D|/(8n^2)+o(1)$ in full denominator by the count of $11$ at $b$ and skew of $d_{bs}$. Take any sublist, with its own multiplicities $m$. If $B_g(R)=o(1)$, then
$$
 \frac mR\to\infty,\qquad Q\to 1,\qquad
 \lim_{\eta\downarrow0}\limsup_n n^{-3}
                \#\{\tau:mR/n\le\eta\}=0.                         \tag{11}
$$
The convergences are in occurrence measure. The first is §5. For the second, trim to $m\ge l$ with $l/R\to\infty$ and negligible losses. Use [fresh flip (5)](fresh-flip.md) with the uniform internal label at the tip and the first test of (2). The label atoms are at most $1/l$ conditionally and $O(1/n)$ marginally on a positive sublist. Thus $|U|/n\to0$.

For the third assertion, if it fails take a positive sublist with original $m\le M$, $MR/n\to0$. Delete holes $a,b$ with fewer than $\gamma n$ occurrences on this sublist for small fixed $\gamma$, preserving positive mass. Resample $c,c'$ independently at the same hole. Their single atoms are $O(1/n)$ and pair atoms $O_\gamma(M/n^2)$ without conditioning on the hole. On
$$
           V_{ab}=\{p\in A_b:g(a,P_b p)=1\}
$$
of size $n/4+o(n)$ in mean by the cut, each sampled column is positive apart from $o(n)$ entries in mean. At a fresh uniform label $y$, both symbols activate into $V_{ab}$ with probability at least $1/16-o(1)$, by Jensen conditional on the hole and $y$, then averaging and using injectivity. Each cross is then positive except on negligible mass since $T_y c$ visits a row at most once as $y$ varies. Repetitions cost $O_\gamma(M/n)$ and distinct double positives cost $O_\gamma(MN/n^3)=o(1)$, a contradiction.

Thus, for example, if also $R\,n^{-4}\sum m^2=o(1)$ for the full list on $D$, the density of $D$ tends to zero. This last assertion needs no assumption on $f,h$ beyond the half regime. Neither (10) nor (11) gives the strict occupancy gap.

## 8. Checks and extension

[DATA] [Finite arithmetic](code/check_codex_adaptive_triangles.py) checked 3,553 dyadic bins, 960 moving ranks, 33,788 occurrences on 128 partial Latin hosts, 4,806 repeated tips and 9,409 scalar tests. These check the inequalities used in the proof with errors retained. They do not test the asymptotic removal input. For a full-matrix approximation using only the two active tests see [tip predictor](tip-predictor.md).

**One adjacent sign.** In (10) the separate input condition is automatic in the contrary case if $r\ge\sqrt n$ by [two paths (1)](anticommuting-paths.md).

**Removing the rate.** [Marked paths §§1–5](marked-paths.md) removes $R=O(r)$ from (10) by excluding both product alternatives together at subcubic count.

**Full concentration.** [Residual masks (3),(14)](residual-masks.md) upgrades the upper side of (3) on lists with (2) to $B_g(A m)=1+o_{L^1}(1)$ for every $A\to\infty$. The lower side and the unconditional test (1) remain independent estimates.
