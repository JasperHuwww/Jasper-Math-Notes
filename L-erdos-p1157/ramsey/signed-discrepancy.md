# Both signs occur on discrepancies, and a rank criterion without a prism hypothesis

[PROOF, provisional hand proof] The first result is a statement about unsigned row tests at a specified centre sign. The second puts back the missing incidence requirement by a singular approximation. We use [centre split §2](../centre-split.md), [fresh flip §2](../fresh-flip.md) and [marked reversals §§1–2](../marked-reversals.md). We do not use a bound on the prism moment, any assumption on $Q_*$, or the descent at small $Q$.

## 1. Statements

Use the half regime and notation of [agreement cover §1](agreement-cover.md), with the stronger count $N=O(n^2)$. Fix $\sigma\in\{+1,-1\}$. For $S\subset Y$ put
$$
 \begin{split}
 \Delta_\sigma(S)&=n^{-4}\sum_{\tau:b,s\in S}\sum_{p\in A_b}
            1_{\{g(p,t)=\sigma\}}1_{\{g(p,c)\ne g(a,P_b p)\}},\\
 K_\sigma(S)&=n^{-4}\sum_{p,t:g(p,t)=\sigma}
       \sum_{\substack{b,s\in S:\ p\in A_b\cap A_s\\
                                   t\in B_b\cap B_s}}
             G(T_b t,P_s p)G(T_s t,P_b p).
 \end{split}
$$
In the first sum $\tau=((a,s,t),(r,b,t),(r,s,c))$ has three missing outer pairs. In particular **no** condition $p\in A_s$ is imposed in $\Delta$. Then for every fixed $\delta>0$,
$$
 \boxed{\quad \liminf_n\ \min_{\sigma,\,|S|\ge\delta n}\Delta_\sigma(S)>0 .\quad}        \tag{1}
$$
This is not yet a statement about $K_\sigma$. For decreasing singular values of $A/n$, keep $B_A(j)$ for the sum of their first $j$ squares. This notation now also allows a restricted matrix with zero padding. Put $T_g(k)=1-B_g(k)$. Then, uniformly in $S,k,\sigma$, even at $N=o(n^3)$,
$$
  |2K_\sigma(S)-\Delta_\sigma(S)|
       \le \sqrt{B_{f1_S}((k+1)^2)}+\sqrt{T_g(k)}+o(1),             \tag{2}
$$
where $1_S$ acts on columns. The swapped statement uses $h^\top$ instead of $f$, the same $K_\sigma(S)$ and $T_g(k)$, and the swapped discrepancy at $z=P_b p$ with test $g(r,z)=\sigma$.

In particular, at quadratic count, suppose for some moving ranks $k\ge1$ that
$$
               T_g(k)=o(1),\qquad
          \min\{B_f(k^2), B_h(k^2)\}=o(1).
$$
Then
$$
                 \liminf_n\min(K_+,K_-)>0 .                       \tag{3}
$$
Indeed $B_A((k+1)^2)\le4B_A(k^2)$. One can replace either of the two matrices in the hypothesis by its restriction to any sequence of output sets $S$ of density bounded below, using $K_\sigma(Y)\ge K_\sigma(S)$. In particular if $g$ admits rank $n^{o(1)}$ approximations with vanishing normalized $L^2$ error, it suffices to have vanishing energy up to some rank $n^\alpha$ on just one such restricted adjacent sign, $\alpha>0$ fixed. The assumption about $g$ concerns its **whole** singular mass up to vanishing error. The weaker conclusion that some mass is in subpolynomial rank does not meet it.

## 2. Why neither signed discrepancy can disappear

We may insert the restriction $b,s\in S$ in both identities (3) of centre split §2:
$$
 \begin{split}
    \int_S F(p,s)1_{\{g(p,t)=\sigma\}}1_{\{W=-1\}}
      &=K_\sigma(S)+o(1),\\
    \int_S H(s,z)1_{\{g(r,z)=\sigma\}}1_{\{W=-1\}}
      &=K_\sigma(S)+o(1).                                        \tag{4}
 \end{split}
$$
Here $z=P_b p$, $W=g(p,c)g(a,z)$ and $\int_S$ has the $n^{-4}$ counting measure of $\Delta$. The complement comparison at fixed $p,t$ still uses an injectively relabelled rectangle on the eligible arms restricted to $S$. The two orders preserve the condition and interchanging inputs preserves both $S$ and $K_\sigma(S)$. The angle exceptions are bounded by their unrestricted counts. These observations also justify uniformity over $S$. We do not impose an arbitrary mark on just one of the two arms.

Suppose (1) fails on a subsequence and choose the failing sets and a common sign. By the first line of (4), $K_\sigma(S)=o(1)$. The second line and the angle $g(r,z)=-g(p,t)$ show that except for $o(n^4)$ tests, every discrepancy on the restricted triangles has
$$
                   g(p,t)=-\sigma,\qquad H(s,z)=0.                \tag{5}
$$
For all but $o(n^3)$ triangles the row set satisfying these two conditions has size $n/8+o(n)$. Indeed at fixed $b,s$ the second condition selects $|B_b\setminus B_s|=n/4+o_{L^1}(n)$ rows by cut discrepancy of $H$. Use the cut estimate on $G$ at this row set as $t$ varies, since $b,s,t$ determine the triangle. Thus, writing $B_\omega=\{p\in A_b:W=-1\}$ with $\omega=(a,b,c)$, we get for all but $o(n^3)$ restricted triangles
$$
             |B_\omega|\le n/8+o(n),\qquad
          Q_\omega=2(|A_b|-2|B_\omega|)/n\ge1/2-o(1).
$$
Degree exceptions cost $o(n^3)$ by the key $b,s,t$. By [centre split (3a)](../centre-split.md), the set of all outer triples with $Q_\omega\ge1/3$ has size $o(n^3)$ since $D_4=o(1)$. Hence the **restricted** multiplicity $m_S(\omega)$ diverges in restricted triangle probability. There are $\Omega_\delta(n^3)$ restricted triangles, by orienting pairs at $t$ with both labels in $S$ as in marked reversals §2.

Delete entire fibres below a sufficiently slowly increasing threshold $l_n$. Draw uniformly among the retained restricted triangles. Conditional on the outer triple the label $t$ has atoms at most $1/l_n$, since $a,t$ recover $s$ and $b,t$ recover $r$. Its marginal atoms are $O_\delta(1/n)$ by the key $b,s,t$. The set $B_\omega$ depends only on the outer triple. When $-\sigma=-1$, (5) makes it a common missing set in the averaged sense of [fresh flip (4)–(5)](../fresh-flip.md), now on $G$. The required ratio $(1+N/n^2)/l_n$ tends to zero. Consequently $\mathbb E|B_\omega|/n=o(1)$.

When $-\sigma=+1$ the same conclusion follows from the simpler common occupied set argument. Given $\omega$ draw $t,t'$ independently. Use a fresh uniform $y\in Y$ and keep each draw if $T_y t\in B_\omega$ (respectively for $t'$), including definedness. Setting $d=|B_\omega|/n$ and $v=\mathbb E_{t\mid\omega}|B_\omega\cap G_t|/n$ with $G_t=\{p:G(p,t)=1\}$, the conditional probability of keeping both averaged over $y$ is at least $v^2$. Coincidence costs $1/l_n$. For distinct draws both opposite cells being occupied costs $O_\delta(N/(n^2 l_n))$ by the actual angle count: the joint atoms of $t,t',y$ are $O_\delta(1/(n^2 l_n))$. A failure in each direction costs at most $\mathbb E(d-v)$ by injectivity of $y\mapsto T_y t$ on its domain. Hence $\mathbb E v^2\le2\mathbb E(d-v)+o(1)=o(1)$ by (5), implying $\mathbb E d=o(1)$.

We have obtained $o(n^4)$ discrepancies including the deleted mass, contradicting [marked reversals (1),(3)](../marked-reversals.md) with $P=X$ and $D$ all real edges whose output label belongs to $S$. This proves (1).

## 3. Restoring the incidence

Fix $a,b$. Each $s$ gives at most one triangle there. On the full $p,s$ grid put
$$
    Z_{ab}(p,s)=1_{A_b}(p)1_{\{\text{triangle at }a,b,s\}}1_S(b)1_S(s)
          \frac{1+\sigma g(p,t)}2\frac{1-g(a,P_b p)g(p,c)}2 ,
$$
using zero at undefined entries. Then $\mathbb E_{ab}\langle f,Z_{ab}\rangle=2K_\sigma(S)-\Delta_\sigma(S)+o(1)$ by (4). All inner products use uniform probability on the grid.

In $Z$ replace $g(p,t)$ and $g(p,c)$ by entries of $U$, the leading $k$ terms of $g$. **Do not** truncate the fixed row factor $g(a,P_b p)$. Call the result $Z'$. At fixed $a,b$ each affine factor, after arbitrary choices on undefined columns, can be represented with rank at most $k+1$. The row factor acts by a diagonal multiplier on the second kernel before adding its constant. The product has rank at most $(k+1)^2$ by expanding outer products, and the final row and column restrictions preserve this bound.

The columns $c$ may repeat at fixed $a,b$. For the common norm we instead count by $c,t$. Any $c,t,s$ determines at most one triangle, since $r=T_s c$, $a=T_s t$ and $r,t$ determine $b$. Thus for every nonnegative function $\psi(p,c,t)$,
$$
           n^{-4}\sum_{\tau,p\in A_b}\psi(p,c,t)
                            \le\mathbb E_{p,c,t}\psi(p,c,t).
$$
Write $A(p,v)=(1+|U(p,v)|)/2$. For every $p$, $\mathbb E_v A(p,v)^2\le1$ by the row projection bound on $U$. The two factors of $Z'$ are dominated by $A(p,t),A(p,c)$, so $\mathbb E_{ab}\|Z'_{ab}\|_2^2\le1$. In telescoping the two replacements, the first pointwise error is at most $|g(p,t)-U(p,t)|/2$ and the second at most $A(p,t)|g(p,c)-U(p,c)|/2$. Apply the counting estimate to each squared error, separating the independent $c,t$ on its right. This gives
$$
                \big(\mathbb E_{ab}\|Z_{ab}-Z'_{ab}\|_2^2\big)^{1/2}
                                \le\sqrt{T_g(k)} .
$$
Against $Z'_{ab}$ one can project $f1_S$ onto the column space of $Z'_{ab}$, at cost in norm at most $\sqrt{B_{f1_S}((k+1)^2)}$. Cauchy–Schwarz and the common norm bound give (2). Swapping the input parts gives the second version. These calculations are valid for actual singular truncations without entrywise clipping.


## 4. A stronger local statement by changing the column index

There is a way of obtaining (1) without using a second marked comparison. In fact it permits arbitrary positive-density real-edge marks as in [marked reversals §1](../marked-reversals.md). It also splits discrepant entries according to which of their two cross signs is positive.

At quadratic count choose masks $R_{ab}\subset A_b$ in one of two ways. They may equal $R_b$ independently of $a$, with **no** lower bound on size. Alternatively they may vary with both labels, with $|R_{ab}|\ge |A_b|/2-o(n)$ uniformly. Put
$$
     d_R(\tau)=\frac{|B_\omega\cap R_{ab}|}{n},\qquad
     d_R^\sigma(\tau)=\frac1n\#\{p\in B_\omega\cap R_{ab}:g(p,t)=\sigma\}.
$$
For each fixed $\epsilon>0$ we have, uniformly over these choices,
$$
  \boxed{\quad\lim_{\eta\downarrow0}\limsup_n n^{-3}
       \#\{\tau:d_R(\tau)\ge\epsilon,\ d_R^\sigma(\tau)\le\eta\}=0.\quad}        \tag{6}
$$
In the second option the size requirement may fail at $o(n^2)$ pairs $a,b$ since each pair costs at most $n$ occurrences.

Otherwise, choose $\Omega(n^3)$ contrary triangles with errors tending uniformly to zero. Use multiplicity **inside this selection**. If it escapes every bounded range, discard fibres below a slowly growing threshold. The common set $B_\omega\cap R_{ab}$ has relative size at least $\epsilon$ and is almost entirely in sign $-\sigma$ at a random internal $t$ in each retained fibre in mean. The two resampling arguments of §2 rule this out. This step does not use any mask size hypothesis.

In the remaining case pass to a positive mass subfamily with at most a fixed $M$ entries at each outer triple. For all but $o(n^3)$ of its triangles, both $g(p,t)$ and $W=g(p,c)g(a,P_b p)$ are balanced on $R_{ab}$ up to $o(n)$ count error. Fix $a,b$ and vary $t$ for the first sign (injective), then vary $c$ for the second (multiplicity at most $M$), using cut discrepancy of $G$ with the respective row weights $1_{R_{ab}}$ and $1_{R_{ab}}g(a,P_b p)$. Since $d_R^\sigma=o(1)$, the two sets $\{g(p,t)=\sigma\}$ and $\{W=1\}$ on this mask coincide up to $o(n)$ errors. We obtain
$$
          g(p,c)=\sigma g(p,t)g(a,P_b p)\qquad(p\in R_{ab}).       \tag{7}
$$
Fix $b$ with $\Omega(n^2)$ such occurrences, $|A_b|=n/2+o(n)$ and vanishing normalized error. Now use the table with **row $t$, column $a$, entry $c$**. The cell determines $s$ from $a,t$ and $r$ from $b,t$. Each row has distinct entries: $t,c$ give $r=T_b t$ and then $s$ by $r,c$, hence $a$. In a column the entries have multiplicity at most $M$. Thin to one occurrence of each value in each column, retaining $\Omega(n^2)$ cells. Delete columns with fewer than a sufficiently small fixed multiple of $n$ surviving entries.

In the common-mask case $R_{ab}=R_b$, the set $R_b$ has size at least $\epsilon n$. In the varying case the masks have relative size at least $1/2-o(1)$ in $A_b$. Thus (7) is impossible by [column masks §§2–6](../column-masks.md), using $A=R_b$ or $A=A_b$ respectively, row signs $\sigma g(p,t)$ and column signs $g(a,P_b p)$. For the common-mask option the elementary rectangle argument of [three reversals §§2–3](../three-reversals.md) suffices as well. This completes (6). Under just $N=o(n^3)$ the proof excludes the bounded selected multiplicity case and the case escaping every fixed multiple of $1+N/n^2$.

### Two consequences

* Take arbitrary $D\subset E$ of size at least $\delta n^2$, and a row set $P$ containing the rows of $D$. Restrict to triangles with $(a,s,t),(r,b,t)\in D$ and tests in $R_b=A_b\cap P$. [Marked reversals (1),(3)](../marked-reversals.md) gives positive total discrepancy there. By (6), each of the two signs still gives $\Omega_\delta(n^4)$ discrepancies separately. In (2) one can now take the corresponding $K_\sigma(P,D)$ and discrepancy, replacing $f1_S$ by $f$ restricted to $P$ and the output labels of $D$. The first line of (4) holds by the complement calculation on the marked eligible arms at each $p,t$ and needs no swap. At fixed $a,b$, the two marks simply restrict columns, and the set $P$ restricts rows. One must not use the swapped version with unchanged arbitrary marks.
* For every $\epsilon>0$, on triangles with $|B_\omega|\ge\epsilon n$ each of the four events
$$
         g(p,t)=\sigma,\qquad g(a,P_b p)=\xi,\qquad g(p,c)=-\xi,
                         \qquad \sigma,\xi\in\{+1,-1\}
$$
has positive relative size on $A_b$ in the same iterated lower-tail sense. Indeed take $R_{ab}=\{p\in A_b:g(a,P_b p)=\xi\}$. Its size is $|A_b|/2+o(n)$ off $o(n^2)$ pairs by cut discrepancy. The two orientations of the discrepancy differ in size by $o(n)$ on almost all triangles, since the sums of $g(p,c)$ and $g(a,P_b p)$ on $A_b$ are each $o(n)$ in this sense. Both projections $(b,c)$ and $(a,b)$ have multiplicity at most $n$. Thus $d_R\ge\epsilon/3$ apart from negligible mass. Apply (6) and take a finite union. This last assertion concerns the sign triple alone, without the additional requirement $F(p,s)=1$.

## 5. Locating the required directions in both adjacent matrices

There is a per-column version of (3). Suppose $T_g(k)=o(1)$ and one centre count vanishes at quadratic count. For each $\delta>0$ there are $J<\infty$ and $\lambda>0$ such that for all large $n$, at least $(1-\delta)n$ labels $s$ satisfy **both**
$$
    \|\Pi_f f_s\|_2\ge\lambda,\qquad
    \|\Pi_{h^\top}(h^\top)_s\|_2\ge\lambda,                       \tag{8}
$$
where $\Pi_A$ projects onto the first $\lceil J(k+1)^2\rceil$ left singular directions of $A$ (or all when the cutoff exceeds $n$). Norms use uniform probability on rows.

Indeed (1)–(2) imply $B_{f1_S}((k+1)^2)\ge c_\delta>0$ for every $|S|\ge\delta n/2$, and the same for $h^\top$, by taking the smaller of the two lower bounds from the respective orientations. Put $d=(k+1)^2$. Projecting $f1_S$ onto the leading $d$ directions of that restricted matrix gives norm at least $\sqrt{c_\delta}$. The contribution from $(1-\Pi_f)f1_S$ is at most $\sqrt{d/(Jd)}$ by the operator bound followed by rank $d$. Choose $J$ with this error below $\sqrt{c_\delta}/2$. Thus $\mathbb E_s1_S(s)\|\Pi_f f_s\|_2^2\ge c_\delta/4$. Fewer than $\delta n/2$ labels can fail the first bound of (8) at $\lambda=\sqrt{c_\delta}/3$. Repeat for the second and take the union. If the vanishing bit alternates with $n$, pass to either sign, since all the discrepancy lower bounds are uniform over the two signs.

[DATA] [check_signed_discrepancy.py](check_signed_discrepancy.py) checked 1,915 triangles on 114 boards, including 1,916 pairs of colliding $c$ entries. All 1,915 reindexings and 7,660 masked sign identities passed. It checked 4,432 nontrivial dimension bounds, 2,084 aggregate inequalities and 456 full-rank incidence identities. An initial script compared a four-index sum divided by $n^2$ with its probability bound. This was corrected to $n^4$, and a separate per-matrix check was added. The finite code checks the signed incidence sum before (4), keeping asymptotic angle estimates separate. It does not certify a positive limiting constant.

