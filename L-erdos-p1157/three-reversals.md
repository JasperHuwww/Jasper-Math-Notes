# Three moves, repeated outer triples and a four-column test

**Update.** [Fresh flip](fresh-flip.md) now gives positive lower limit at length three in all orientations under half density and $N=O(n^2)$. It uses the bounded-multiplicity argument of [three reversals §§2–3](three-reversals.md) and the [active gap](active-gap.md).

[PROOF, provisional hand draft] Adopt the half-density regime of [five reversals](five-reversals.md). Part $Y$ is the output part and $K_3^Y=K_3(X,Z;Y)=K_3(Z,X;Y)$ by [reverse words (3)](reverse-words.md). The signs $f,g,h$ are on $XY,XZ,YZ$. We write $f_b,g_c$ for columns, and $g^a$ for a row. All vector inner products are normalized. The assertions below are local consequences of the angle estimates, the cut bounds and, for the last step, the five-move result. We use the shared-root parity test of the parallel Ramsey thread.

## 1. Statements

For a uniform loose triangle
$$
          (a,s,t),\quad(r,b,t),\quad(r,s,c)                         \tag{1}
$$
with all three outer pairs missing, let $m=m(a,b,c)$ count the triangles on those outer vertices. If $K_3^Y=o(1)$, then
$$
                     m\longrightarrow\infty\quad\text{in probability}.
                                                                    \tag{2}
$$
This has no norm or separation assumption. We prove it without density Hales–Jewett. It does not assert tightness away from zero at scale $n$.

For a second result use the following condition on the columns of $f$. For every $\eta,\delta>0$ one may discard at most $\delta n$ indices, so that on the others
$$
       \#\{s:\langle f_s,f_b\rangle\ge\eta\}\le B(\eta,\delta)
       \quad\text{for each retained } b,                           \tag{3}
$$
where $s$ also ranges only over retained indices and $B$ is independent of $n$. Then
$$
                         \liminf_n K_3^Y>0.                        \tag{4}
$$
The same holds if (3) is imposed instead on the **rows of $h$**. In particular one incident sign matrix with normalized operator norm $O(n^{-1/2})$ suffices, without assumptions on $g$ or another output part. The still weaker condition
$\sum_{b,s}\langle f_b,f_s\rangle^2=O(n)$ suffices by counting high entries and deleting indices. The latter follows from the operator condition by the Frobenius norm bound. Uniform upper bounds $o(1)$ for distinct inner products suffice as well.

## 2. A parity test

Here is the form of [row relations §1](ramsey/row-relations.md) we use. Take a fixed set $A\subseteq X$ of size $\Omega(n)$ and a law on lists $C=(c_1,\ldots,c_4)$ of symbols in $Z$. Any pair of distinct positions must have atoms $O(n^{-2})$. Suppose
$$
               \Pr_{C,p\in A}\left(\prod_i g(p,c_i)\ne1\right)=o(1).
                                                                    \tag{5}
$$
For an independent uniform $y\in Y$ let $T_y$ be the matching at $y$ from $Z$ to $X$. Call a symbol active if $T_y c$ exists and belongs to $A$. Then the probability of joint activity of all four tends to zero. The statement is uniform for sequences of sets and laws with fixed atom and size bounds.

Indeed glue two independent lists at their first position by giving equal first positions weight $n$ and other pairs weight zero. Each marginal is bounded by a constant times the original law, and every two unglued positions in different lists have atoms $O(n^{-2})$, by summing over the common symbol. The glued mass of joint activity is at least the square of the original probability by Cauchy–Schwarz at fixed $y$ and then in $y$. For each of the sixteen cross pairs use
$$
                     g(T_y c_i,c'_j)g(T_y c'_j,c_i)=-1
$$
by the angle rule, except on the glued pair where the product is one. All failures have negligible mass by the pair bounds and the independent $y$. But the product of all sixteen left sides is positive by (5) for both lists evaluated on the matched rows of the other list. Even for a fixed pair of lists, any prescribed evaluation row costs at most $1/n$ over $y$ by linearity. Thus joint activity has negligible glued mass. This proves the test.

## 3. Bounded multiplicity is impossible

Suppose $K_3^Y=o(1)$ and a fixed positive mass of triangles has $m\le M$ for some fixed $M$. Define
$$
 Q(a,b,c)=\frac2n\sum_{(p,b,z)\in E}g(p,c)g(a,z).
$$
By [reverse words (16)](reverse-words.md) $\mathbb E_c Q(a,b,c)^2\le4\gamma_G^2=o(1)$ for each $a,b$, with $\gamma_G$ the normalized operator norm of $g$. Thus the restricted mean square in the triangle law on $m\le M$ is $O(M\gamma_G^2)=o(1)$, without renormalizing. For a typical triangle on this event, on all but $o(n)$ actual $(p,b,z)$ we have
$$
                          g(p,c)=f(p,s)g(a,z).                    \tag{6}
$$
Indeed $F(p,s)=1$ on $n/4+o(n)$ edges of the $b$-matching by common neighbours and the bound of $n$ on the number of triangles per $b,s$. On these edges the product equals one by [reverse words (6)](reverse-words.md) except for negligible errors. The degree at $b$ is $n/2+o(n)$, so $Q=o(1)$ leaves only $o(n)$ other positive products.

Fix $b$ with $A=\{p:F(p,b)=1\}$ of size $n/2+o(n)$ and $\Omega(n^2)$ such records $(a,s,c)$ satisfying (6) at a uniform vanishing tolerance. This is possible by averaging after trimming. The pairs $a,s$ determine $c$, and $s,c$ determine $a$, by decoding (1) at fixed $b$. The pairs $a,c$ determine at most $M$ choices of $s$ by the restriction on $m$.

Use these records as a labelled bipartite graph on $a,s$ with label $c$. Choose a uniform ordered rectangle in it, allowing repetitions. There are $\Omega(n^4)$ choices by two applications of Cauchy–Schwarz. The four labels in their formal positions have pair marginals $O(n^{-2})$. For two positions at the same $a$, fix $a$, then each $s$ has at most $M$ choices and the other row is free. At the same $s$ both rows are determined given that $s$, and the other column is free. At opposite positions each label occurs on at most $n$ edges and two opposite edges determine the rectangle. Multiplying (6) at the four positions gives (5) since the two $a$ factors and the two $s$ factors each occur twice.

For a uniform $y$, keep the records whose labels are active into $A$. Almost all symbols have $|A|/2+o(n)$ such $y$ by the cut bound on $G$, uniformly in the choice of the set $A$ in the mean-error sense. Each symbol occurs at most $n$ times. Thus the mean number of kept records is $\Omega(n^2)$. The mean rectangle count is $\Omega(n^4)$ by the same Cauchy–Schwarz bound and convexity. This contradicts §2, proving (2).

## 4. Agreement on active tests under (3)

Continue to suppose $K_3^Y=o(1)$ and now impose (3) on $f$. For the uniform triangle we have
$$
       \mathbb E_{\tau,p}
       1_{\{F(p,b)=1\}}1_{\{g(p,c)\ne g(a,L(p,b))\}}=o(1).          \tag{7}
$$
Indeed at fixed $a,b,c$ let $S$ be its $m$ internal indices $s$, all distinct. Their conditional distribution is uniform. Given $\eta,\delta$, discard indices as in (3) and let $q_S$ be their fraction in $S$. We have
$$
     \left\|\frac1m\sum_{s\in S} f_s\right\|_2^2
       \le 2q_S+\eta+B(\eta,\delta)/m .
$$
The expected $q_S$ is $O(\delta)$ since the marginal of $s$ in the triangle law has atoms $O(1/n)$. By (2) first take $n$ to infinity for fixed parameters, then send them to zero. Thus $F(p,s)=1$ has conditional frequency $1/2+o_{L^1}(1)$ over $s$ at a sampled outer triple and independent $p$. On that half (7) follows from [reverse words (6)](reverse-words.md). The event on the left of (7) is independent of the internal choice, proving the assertion.

## 5. From active agreement to global agreement

Resample $c,c'$ independently at the same hole $a,b$ with the law in [five reversals §4](five-reversals.md). Write $\pi$ for the resulting law of $b,c,c'$. Both $b,c$ and $b,c'$ have atoms $O(n^{-2})$, since each outer pair supports at most $n$ triangles and the holes retained have at least $n/8$ choices. By (7) the difference set
$$
              D(c,c')=\{p:g(p,c)\ne g(p,c')\}
$$
meets $\{p:F(p,b)=1\}$ in $o(n)$ rows in mean. We claim that
$$
                   \mathbb E_\pi |D(c,c')|/n=o(1).                \tag{8}
$$

Otherwise restrict to $|D|\ge\rho n$ for fixed $\rho>0$ on an event of fixed positive mass. Keep only records with at most $o(n)$ active differences at a uniform tolerance. Use (3) at $\eta=\rho/8$ and $\delta$ sufficiently small to lose less than half this mass on deleting the exceptional $b$. We may renormalize what remains at a bounded cost.

For any fixed $c,c'$ there are only boundedly many possible $b$ left. Indeed each has $\sum_{p\in D}f_b(p)\le-|D|/2$. For a list of $l$ distinct such indices the squared norm of the mean column is at least $|D|/(4n)\ge\rho/4$ by Cauchy–Schwarz on $D$. It is at most $\eta+B(\eta,\delta)/l$ by (3). Thus $l\le8B(\eta,\delta)/\rho$. Since $\pi(b,c)$ has atoms $O(n^{-2})$, the retained law now has $c,c'$ atoms $O(n^{-2})$ too.

It follows by the cut bound for $G$ that $|D|=n/2+o_{L^1}(n)$ under this law. Indeed the mean absolute inner product of two uniform sign columns tends to zero. The active half at $b$ has size $n/2+o_{L^1}(n)$, and the two sets have negligible intersection. Hence
$$
                            g_c g_{c'}\simeq f_b                  \tag{9}
$$
in mean normalized Hamming distance.

Let $\nu(b,c,c')$ denote the retained probability law. Glue two independent samples at $b$ with weight $n$, obtaining a bounded measure
$$
                  n\sum_b\nu(b,c_1,c_2)\nu(b,c_3,c_4)
$$
on the four symbols, of total mass at least one. Each pair of slots has atoms $O(n^{-2})$. Within a sample this uses the new bound on $c,c'$ and bounded weighted marginals, and across samples it follows from the two individual $(b,c_i)$ bounds. Equation (9) gives (5) with $A=X$ after normalization. But for uniform independent $y$ the active mass of one pair is $1/4+o(1)$ by common neighbours in $H$ and diffuseness of $c,c'$. By Cauchy–Schwarz, first in $b$ then in $y$, the unnormalized joint active mass is at least $(1/4+o(1))^2$. This contradicts §2 and proves (8).

Finally (8) contradicts [five reversals (5)](five-reversals.md), giving (4). Interchanging $X,Z$ proves the alternative using rows of $h$. By [odd extension §5](odd-extension.md) we obtain $\Omega(n^4)$ simple six-edge supports with nonzero boundary in $Y$, of which $\Omega(n^2)$ can be chosen edge-disjoint.

## 6. What remains

If $K_3^Y=o(1)$, both incident matrices must violate (3). Along a further subsequence at fixed positive correlation a positive fraction of the $Y$ indices have unboundedly many partners on each side, with the two sets of indices possibly different. The obstruction in §5 concerns pairs of columns agreeing on a half of the rows. It does not by itself control pairs agreeing only on smaller sets or concentrated on a small set of symbol pairs. Neither (2) nor (4) proves a strict density gap.


## 7. A simultaneous obstruction on both incident shadows

The two sets of exceptional indices in §6 can in fact be made the **same**, in the following stronger sense. Suppose $K_3^Y=o(1)$. On a subsequence there are $\rho>0$, $B\subseteq Y$ with $|B|\ge\rho n$, and lists $\mathcal U\subseteq 2^X$, $\mathcal V\subseteq 2^Z$, each of size $o(n)$. Every listed set has size at least $\rho n$. Each $b\in B$ has $U\in\mathcal U,V\in\mathcal V$ with
$$
                 \sum_{p\in U}F(p,b)+\sum_{z\in V}H(b,z)=o(n)      \tag{10}
$$
at a single vanishing tolerance. The two choices of sets can depend on $b$ separately. A common indexing of the two lists with just $o(n)$ **pairs** of sets is not asserted. In the first case below even the pairs can be shared.

A simple selection observation will be useful. Suppose a law of $(b,D)$ has $b$ atoms at most $C/n$ and, conditionally on $D$, the largest atom on indices tends to zero in mean. If being associated to $D$ gives a desired property of the index, a list of $o(n)$ possible $D$'s can cover all but $o(1)$ of the index mass. Indeed discard $o(1)$ mass of $D$'s to ensure conditional atom bounds $1/k$ with $k\to\infty$. While the uncovered mass exceeds $2/\sqrt k$ plus the discarded mass, some $D$ has conditional uncovered mass at least $1/\sqrt k$. It adds at least $\sqrt k$ indices to the union. One may use the same argument if, at each retained $D$, there is an additional conditional exceptional mass $o(1)$ of indices, with the stopping threshold increased by its mean. In this application a list entry is allowed to be a record determining one or more sets.

### 7.1. Failure of active agreement

If (7) fails, restrict to a positive mass of outer triples for which the set
$$
              U=\{p:F(p,b)=1,\ g(p,c)\ne g(a,L(p,b))\}
$$
has size at least $\rho n$. Let $V$ be its matched set of symbols at $b$. By both tests of [reverse words (6)](reverse-words.md), a random internal $s$ satisfies
$\sum_U F(p,s)+\sum_V H(s,z)=o(n)$ in mean. This gives (10) at the **internal** index $s$. Its marginal is diffuse and its conditional law given the outer triple is uniform on $m$ distinct choices. Use (2), Markov's inequality at a slowly vanishing tolerance and the preceding selection observation to cover a linear number of $s$ by $o(n)$ such pairs.

### 7.2. Dispersion on one side determines dispersion on the other

Suppose now that (7) holds. Write $\Delta_Z(b)$ for the mean distance between two columns of $g$ sampled by fixing $b$, taking a uniform hole $a$ there and independently resampling the two outer symbols. Use the same convention as in §5 for holes with too few triangles. Define $\Delta_X(b)$ dually by fixing a missing $b,c$ and resampling the two outer rows, comparing their rows of $g$. Use zero on undefined choices. Normalizing within each $b$ or assigning bounded weights relative to uniform $b$ gives the same vanishing statements, since the hole counts are $n/2+o_{L^1}(n)$ and the number of choices per hole is $n/4+o_{L^1}(n)$ on both sides.

For **any** sequence $J\subseteq Y$,
$$
      \frac1n\sum_{b\in J}\Delta_Z(b)=o(1)
       \quad\Longleftrightarrow\quad
      \frac1n\sum_{b\in J}\Delta_X(b)=o(1).                       \tag{11}
$$
Here no hypothesis on columns outside $J$ is imposed except the global (7). To see this suppose the left side vanishes. At $b\in J$ use the majority construction of [five reversals §4](five-reversals.md), writing $Z_p(x,b)=-g(p,L(x,b))$ at an actual cell and the majority $w_{xb}(p)$ at a hole. For all but $o(n^4)$ choices in (1) with $b\in J$ and free test $p$,
$$
                            w_{ab}(p)=g(p,c).                     \tag{12}
$$
For each $b\in J$ select a permutation $\Phi_b$ from rows to symbols extending its matching such that
$$
                   Z_p(x,b)=-f(x,b)g(p,\Phi_b x)                 \tag{13}
$$
up to a total of $o(n^3)$ errors. This is exactly the fractional matching argument of [twin quotient §2](twin-quotient.md). At the holes the weights $4m(x,b,c)/n$ have both marginal sums one up to $o(n^2)$ total error, and (12) allows deletion of bad pairs before rounding. We need skew symmetry in (13) at $b\in J$, including where both cells are missing.

At least one real cell among $x,b$ and $p,b$ gives $Z_p(x,b)=-Z_x(p,b)$ by the actual angle or (7) and (12), with $o(n^3)$ exceptions. For two holes take a common $t$ supporting both $x,p$ and $b$. Let $i$ be the row at $b,t$ and $d=M_t x,\ e=M_t p$. By the flips at $t$, $(i,d),(i,e)$ are real. Write $c_x=L(i,d), c_p=L(i,e)$. These are the two outer symbols for $x,b$ and $p,b$. Suppose first $F(x,e)=1$, so $F(p,d)=0$. Write $v=L(x,e)$. The angle at $e$ and the triangle with outer $(p,d,v)$ give
$$
                  g(x,c_p)=-g(i,v),\qquad
                  g(p,c_x)=g(i,v).                               \tag{14}
$$
The second equality is (7) on that triangle with the actual test $(i,d,c_x)$. Its three edges are $(p,e,t),(x,d,t),(x,e,v)$. It is crucial here that (7) is available at $d$ whether or not $d\in J$. The other orientation interchanges $x,p$. All failures cost $o(n^4)$ choices. The angle at $e$ leaves at most $n$ choices of $t$, the triangle with its test in (7) determines the matching triple, and each original exceptional angle has at most $n$ choices of a third index. Each invocation of (12) uses the triangle and the extra row, also determining the data. There are $n/8+o_{L^1}(n)$ common $t$ over the unrestricted triples $x,p,b$, by the first two moments of the common-neighbour count in $G,H$. Thus (12) and (14) give the required skew at $b\in J$.

Consequently, for any two inputs $x,x'$ with each of $b,x$ and $b,x'$ separately diffuse on $J$, the Hamming distance between $f(x,b)g_{\Phi_b x}$ and $f(x',b)g_{\Phi_b x'}$ differs from $d(g^x,g^{x'})$ by $o(1)$ in mean. This follows by reordering the common testing coordinate with $\Phi_b$ in the skew identity. Apply it to the two blue positions $a,\Phi_b^{-1}c$ of a sampled triangle with $b\in J$. Both pair bounds hold by the triangle marginals and the permutation. By (12)–(13) the output columns are near, so
$$
                           g^a\simeq g^{\Phi_b^{-1}c}.
$$
Resampling the row at the same $b,c$ proves the right side of (11). The reverse follows by permuting $X,Z$, since (7) is symmetric. This proves (11).

It follows that there are linearly many $b$ on which both dispersions exceed some fixed positive number along a subsequence. Indeed [five reversals (5)](five-reversals.md) bounds the mean of $\Delta_Z$ below. If the mean of the minimum tended to zero, partition by which dispersion is smaller and apply (11) on each part. This is impossible.

### 7.3. Concentration on few pairs

Let $B_0$ consist of the indices with both dispersions at least $\kappa>0$, of linear size as just obtained. Use uniform $b\in B_0$ and the sampling for $\Delta_Z$. Restrict to $|D(c,c')|\ge\kappa n/2$. This event has probability at least $\kappa/2$ at each $b$. The law of $b,c$ and that of $b,c'$ have atoms $O(n^{-2})$ after omitting negligible exceptional $b$ having too few eligible holes. By (7) the resulting law $\nu$ of $b,c,c'$ satisfies
$$
                \mathbb E_\nu \sum_{p\in D(c,c')}F(p,b)=o(n).
$$

The symbol pair is concentrated on a set of $o(n^2)$ pairs up to mass $o(1)$. Indeed for any fixed $K$, if the pairs with atom size at most $K/n^2$ carry positive mass along a subsequence, condition on them. Then all three pair projections are diffuse, and the proof from (9) through the end of §5 gives a contradiction. This step uses no correlation bound on $f$. Increase $K$ sufficiently slowly to infinity. On the surviving pairs of larger mass, any conditional atom of $b$ is $O(1/K)$ by the $b,c$ marginal. The selection observation applies with record $c,c'$ and set $D(c,c')$. After trimming failures at a slowly vanishing tolerance it gives $o(n)$ sets $U$ covering all but $o(n)$ indices of $B_0$, since each $b$ had retained probability at least $\kappa/2$ before normalization. The dual construction gives $o(n)$ sets $V$ on the same $B_0$. Intersect the two retained index sets, proving (10).

### 7.4. One may choose the controlling side separately at each index

For every fixed $\eta,\delta>0$ suppose that outside $\delta n$ indices, $Y$ can be partitioned into two sets, the first satisfying (3) for $f$ within that set and the second satisfying its analogue for the rows of $h$. Both the partition and the exceptional set may depend on the parameters. Then (4) holds. Indeed at $\eta=\rho/8$ any one listed $U$ in (10) can serve at most $8B(\eta,\delta)/\rho$ indices in the first part by the Cauchy–Schwarz argument of §5. The same applies to $V$ in the second part. With $\delta<\rho/2$ this contradicts (10).

More generally (10) directly gives a sufficient criterion involving only avoidance of large subsets. In particular any sets $U,V$ selected as there must be shared among arbitrarily many indices for almost all $b\in B$, after discarding all the groups with fewer than a slowly increasing number of indices. This statement concerns the two groupings separately.


## 8. Separate rates on the same set of indices

Combine §7 with [concentrated pairs §§2–4](ramsey/concentrated-pairs.md) of the parallel Ramsey thread. Use its notation $\Delta_Y$ for the fraction of failed angle tests at $Y$, including repeats, and $D(J)=n^{-2}\sum_{s,t}\langle J_s,J_t\rangle^2$ for the fourth singular sum of a normalized sign matrix. Define
$$
          a_F=\Delta_Y+D(g)+D(h),\qquad
          a_H=\Delta_Y+D(g)+D(f).
$$
They tend to zero and are at least $1/n$. If $K_3^Y=o(1)$, the lists in (10) can be taken to have sizes $O(na_F)$ and $O(na_H)$, respectively, still covering a **common** set of at least $\rho n$ indices. In particular for some $\eta,\kappa>0$ on a subsequence at least $\kappa n$ indices $b$ simultaneously have
$$
 \begin{split}
 \#\{s:\langle f_s,f_b\rangle\ge\eta\}&\ge \kappa/a_F,\\
 \#\{s:\langle h(s,\cdot),h(b,\cdot)\rangle\ge\eta\}
                                      &\ge \kappa/a_H.             \tag{15}
 \end{split}
$$
This strengthens two global fourth moment inequalities by locating both concentrations at the same indices. All constants here may depend on the sequence.

For a proof put $a_0=\Delta_Y+D(g)$. The triangle multiplicity has
$$
           \lim_{\lambda\downarrow0}\limsup_n
           \Pr_\tau(m a_0\le\lambda)=0                             \tag{16}
$$
by §3 of the cited argument. Briefly, on a positive mass with $m\le L$ and $La_0=o(1)$ truncate $g$ to normalized operator norm $o(L^{-1/2})$ with $o(1)$ normalized Frobenius error. This gives $Q=o(1)$ there as in §3 above, since outer symbol marginals are diffuse. The rectangle labels have pair masses $O(L/n^2)$ even in a common row, by first fixing the entire first edge with its specified label in at most $n$ ways. Their single masses are $O(1/n)$. In the gluing proof in §2 one large pair bound and one summed single bound give $O(L/n^2)$ for the glued pairs too, so the error is $O(L\Delta_Y)=o(1)$. This proves (16) by diagonal selection.

In §7.1 retain $m\ge\lambda/a_0$ with $\lambda>0$ fixed sufficiently small using (16), losing at most a small fixed fraction of the restricted mass. The conditional atoms on $s$ are $O(a_0)$ and failures are negligible at a slowly vanishing tolerance. While uncovered mass is at least a small fixed $\epsilon$, some record covers at least $c_\epsilon/a_0$ new indices. Thus $O(na_0)$ paired sets cover a positive fraction. Both claimed list bounds follow.

In §7.3 the lower tail of the mass $\nu(c,c')$ of a sampled symbol pair obeys
$$
  \lim_{\lambda\downarrow0}\limsup_n
           \Pr_\nu(n^2 a_F\,\nu(c,c')\le\lambda)=0.              \tag{17}
$$
Indeed on a contrary subsequence normalize on such a positive mass with $\lambda\to0$. Pair masses are $O(L/n^2)$ with $L=\max(1,\lambda/a_F)$, and $La_F=o(1)$. The two pairs involving $b$ are still diffuse. The normalized inner products of both $g_c,g_{c'}$ and $h(\cdot,c),h(\cdot,c')$ tend to zero in mean square by the fourth sums. This gives (9) and the near-quarter joint activity. Glue at $b$ exactly as in §5. The parity test now uses the $O(L/n^2)$ version just recalled, since $L\Delta_Y=o(1)$. This proves (17).

Trim the small mass in (17) at fixed $\lambda$ and apply the same fixed-$\epsilon$ selection to cover all but an arbitrarily small fixed fraction of $B_0$. Indeed on the retained pairs the conditional $b$ atoms are $O(a_F)$ by the diffuse $b,c$ projection. This takes $O(na_F)$ sets. Independently use the transposed argument on $B_0$, costing $O(na_H)$ sets. The intersection still has positive density.

Finally assign each $b$ in the common set to one of its listed $U$'s. With $\eta=\rho/8$, in each group at most $8\kappa/(\rho a_F)$ indices have fewer than $\kappa/a_F$ partners in the full column system, by the mean-column bound in §5 applied to those indices alone. The total lost is $O(\kappa n)$. The same bound in the other grouping proves (15) by taking $\kappa$ small. The proof does not identify a common partner $s$ in the two inequalities.

