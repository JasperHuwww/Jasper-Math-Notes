# Activating an octahedron inside its own edge mark

[PROOF, local hand proof for review] This strengthens the activation step of [octahedron diamonds](ramsey/octahedron-diamonds.md) and [crossing pairs §4](ramsey/crossing-pairs.md) when all four corner marks are identical. Both additional edges can be required in the same mark, even without any cut assumption. We lose a quantitative constant through graph removal.

**Continuation.** [Marked composition](marked-composition.md) now gives **all four** marked arms at both signs under the sole spectral condition in §4 and subcubic count. Sections 8, 10 and 11 below impose no spectral condition.

## 1. A list lemma

Let $B$ be a bipartite graph on two $n$-sets and let $(J_i)$ be any indexed family of matchings in $B$. Suppose each edge lies in at most $n^2$ lists and $\sum_i |J_i|^2\ge\delta n^5$. Then
$$
      \sum_i\sum_{(u,v),(x,y)\in J_i} B(u,y)\ge c(\delta)n^5.       \tag{1}
$$
In particular $\sum_i |J_i|\le n^4$. Discard lists smaller than $\delta n/2$, retaining squared mass at least $\delta n^5/2$. The remaining number $l$ of lists satisfies $\delta n^3/2\le l\le 2n^3/\delta$. Sample $n$ times independently and uniformly from them. For an edge $e$ its one-draw probability $q_e$ is at most $2/(\delta n)$. The expected number of distinct sampled edges is at least
$$
       \sum_e \frac{nq_e}{1+nq_e}\ge
             \frac{\delta n^2}{2(1+2/\delta)} .
$$
Here $1-(1-q)^n\ge nq/(1+nq)$ also at $q=1$. Thus with probability bounded below we see $\Omega_\delta(n^2)$ distinct edges. Add a third part of $n$ sample positions, each joined to both sets of endpoints in its sampled matching, keeping $B$ on the first two parts. Choosing one position for each distinct sampled edge gives edge-disjoint triangles by the matching property. Graph triangle removal gives $\Omega_\delta(n^3)$ triangles on this event. All triangles are counted by the inner sum of (1) at the sampled positions. Taking expectations gives (1) since the sampling factor is $n/l$.

## 2. Two applications

Let $D\subset X\times Y\times Z$ be any partial Latin square, each part of order $n$. Write $F_D,H_D$ for its pair shadows on $XY,YZ$. Order rectangles as
$$
 \begin{array}{c|cc}
     &u&w\\\hline
   y&s&c\\
   x&b&d
 \end{array}
 \qquad
 (y,s,u),(y,c,w),(x,b,u),(x,d,w)\in D.
$$
Write $r_\lambda$ for their number with entries $\lambda=(s,c,b,d)$ and $a_\lambda$ for the number also satisfying $F_D(x,s)H_D(s,w)=1$. Set $\nu_D=n^{-5}\sum r_\lambda^2$. Repeated coordinates are allowed. Each $r_\lambda\le n$ by choosing $y$, and $\sum r_\lambda\le n^4$. We claim
$$
        \nu_D\ge\delta>0\quad\Longrightarrow\quad
                     \sum_\lambda a_\lambda^2\ge c'(\delta)n^5.    \tag{2}
$$

Use primed variables for the second copy. First fix $y,x,y',x'$. List the pairs $u,u'$ synchronizing both rows, i.e. the two entries $s,b$ coincide across copies. They give a matching of $(s,u)$ in $H_D$ since $y$ is fixed and $s$ determines $u,u'$. A given $(s,u)$ fixes $y$. Choose $y'$ and $x$, recovering $u',b$ and then $x'$, so its load is at most $n^2$. The sum of squared lengths is precisely $\sum r_\lambda^2$. By (1), at least $c(\delta)n^5$ repeated rectangles have $H_D(s,w)=1$ in the first copy.

Now fix $u,w,u',w'$. List the pairs $y,y'$ synchronizing both columns. They give a matching of $(y,s)$ in $F_D$. Each $(y,s)$ fixes $u$, and choosing $u'$ and $w$ recovers $y',c,w'$, so again the load is at most $n^2$. Write $J$ for this list and $J^*$ for the sublist with $H_D(s,w)=1$. We just obtained $\sum |J^*||J|\ge c(\delta)n^5$. Thus $\sum |J^*|^2\ge c(\delta)^2 n^5$ by Cauchy. Apply (1) to the restricted lists, ordering the two choices so the new cross is $F_D(x,s)$. Dropping the redundant bottom-row restriction gives $\sum r_\lambda a_\lambda\ge c(c(\delta)^2)n^5$. Cauchy proves (2). The two activations are at the same ordered corner in both copies. Only this last use of Cauchy imposed the activations in the primed copy.

## 3. Four marked arms

Now $D\subseteq E$, in the half regime of [centre split](centre-split.md), $N=o(n^3)$. Use $P_b$ for the matching $X\to Z$ in the host, $T_b$ for its inverse, and $g=2G-1$ on $XZ$. In $K_\sigma^{[j]}(D)$ require at least $j$ of
$$
       (p,b,P_b p),\ (T_b t,b,t),\ (p,s,P_s p),\ (T_s t,s,t)
$$
to be marked. The centre condition $g(p,t)=\sigma$ and the two tested crosses $G(T_b t,P_s p)=G(T_s t,P_b p)=1$ refer to $E$. Count ordered $p,t,b,s$ in units $n^4$. We obtain
$$
        \liminf \nu_D>0\quad\Longrightarrow\quad
                     \liminf \min_\sigma K_\sigma^{[4]}(D)>0.      \tag{3}
$$

Here is the mark check in the diamond argument. At $s$ take an arc $i\to j$ of colour $b$ when $(i,s,P_s i),(j,s,P_s j),(i,b,P_s j)$ lie in $D$. Write $S_s(i,k)=g(i,P_s k)$. For ordered arcs $i\to j,k\to l$ of the same colour, the signs at $(i,P_s l)$ and $(k,P_s j)$ are opposite by the angle rule at $b$. At the second centre the two crosses are $S_s(i,k), S_s(j,l)$ and at the first they are their negatives by the angle rule at $s$. Both centres have all four arms in $D$. Angle exceptions cost $o(n^4)$ as an exceptional pair at $b$ leaves at most $n$ choices of $s$, and a pair at $s$ leaves at most $n$ choices of $b$, which determines both arcs for either the tails or the heads. Include coincident pairs and loops at $O(n^3)$ cost.

If $S_s(i,k)\ne-S_s(j,l)$, use the centre of prescribed sign $\sigma$. Its crosses are equal. At any centre the eligible labels having both edges in $D$ form one set. On its square double positives and double negatives differ by $o(n^2)$ uniformly, since the maps to opposite endpoints are injective and $g$ has small cut norm. Either placement recovers the arcs from the centre and labels. Thus at most $4K_\sigma^{[4]}(D)n^4+o(n^4)$ ordered pairs fail the comparison.

An active rectangle has arcs $x\to y,y\to z,x\to z$ of colours $b,c,d$ at $s$, where $z=T_s w$. Each is marked as above. The three comparisons between two active copies are incompatible, since they require three signs to be pairwise opposite. A failed arc pair extends in at most $n$ ways per placement, by choosing the missing vertex of the first triangle and using its recovered colour to determine the missing vertex of the second, as in [octahedron diamonds §3](ramsey/octahedron-diamonds.md). Thus $\sum a_\lambda^2\le12 K_\sigma^{[4]}(D)n^5+o(n^5)$, proving (3).

By [crossing pairs §1](ramsey/crossing-pairs.md), for any triangle list with one specified edge marked, its multiplicities satisfy $(n^{-4}\sum m_0^2)^4\le\nu_D\nu_E$. Splitting into three lists gives the consequence
$$
 \min_\sigma K_\sigma^{[4]}(D)=o(1)
      \quad\Longrightarrow\quad n^{-4}\sum m_0^2=o(1)             \tag{4}
$$
even when only **one** of the three triangle edges must be marked and its position may vary.


## 4. A single rectangle of the input sign

Write $B_L(k)=\sum_{j\le k}\sigma_j(L/n)^2$ for the squared head energy. Call $L$ flat if $B_L(k_n)=o(1)$ for every $k_n=o(n)$, equivalently the squared ordinary singular values divided by $n$ are uniformly integrable under uniform index sampling. Use triangles
$$
     (a,s,t),(r,b,t),(r,s,c),\qquad F(a,b)=G(a,c)=H(b,c)=0.
$$
Write $A=A_b^D=\{p:(p,b,P_b p)\in D\}$, $z=P_b p$, and put
$$
          W=g(p,c)g(a,z),\qquad Q_D(a,b,c)=\frac2n\sum_{p\in A} W .
$$
Let $|D|\ge\delta n^2$ and let $I\times J$ contain its projection on $XZ$. In the list of all-marked triangles let $m_0$ be the multiplicity at $(a,b,c)$, $M_0=n^{-3}\sum m_0^2$, $k=\max(1,\lceil M_0\rceil)$ and $L=1_I g1_J$.

At subcubic count,
$$
  K_+^{[3]}(D)=o(1)\quad\Longrightarrow\quad
      M_0=o(n),\qquad \liminf B_L(k)>0.                            \tag{5}
$$
In particular flatness of $L$ gives $\liminf K_+^{[3]}(D)>0$. The unknown position of the unmarked arm is allowed to vary. Both the centre row and the centre symbol must be in the given rectangle, though the edge realizing the occupied centre need not be marked.

Indeed the first conclusion is (4). More generally on any triangle list with $a\in I,c\in J$ and the same definitions of $m_0,M_0,k$ for that list,
$$
       n^{-3}\sum_\tau |Q_D(a,b,c)|\le 4\sqrt{B_L(k)} .            \tag{6}
$$
To see this write the first factor in $W$ as the head of $L$ plus its residual. The head costs at most $2\sqrt{B_L(k)}$ by Cauchy, since $c$ occurs at most $n^2$ times (choose $s,b$). For each $b$ the residual comparison matrix is $(2/n)L_{\rm res}J_b^\top L$ with $J_b$ the matching matrix of the mark. Its squared Frobenius norm is at most $4n^2B_L(k)/k$ by the residual operator bound, since $J_b$ is a contraction. Use Cauchy against $m_0$ over all $b,a,c$, costing at most $2\sqrt{M_0B_L(k)/k}$. This proves (6).

Finally [centre split §7](centre-split.md) gives
$16K_+^{[3]}(D)+n^{-3}\sum_{\tau\subset D}Q_D\ge c_\delta-o(1)$
by counting oriented cycles with all matching and completing edges marked. This proves (5).

## 5. Two prescribed arms at a common label

Write $K_\sigma^{b}(D)$ for the count with **both** $(p,b,P_b p),(T_b t,b,t)$ marked, the other label unrestricted. This is a different pair of positions from [two marks](two-marks.md), where both arms meet the same symbol. For any fixed $\delta>0$ we have
$$
 \boxed{\quad N=O(n^2),\quad |D|\ge\delta n^2,\quad g\text{ flat}
       \quad\Longrightarrow\quad
         \liminf \min_\sigma K_\sigma^b(D)>0.\quad}                \tag{7}
$$
One dense row or column strip of $g$ flat suffices by [cut extensions §7](ramsey/cut-extensions.md). Here the marked positions are prescribed, including for the missing sign.

Assume $K_\sigma^b(D)=o(1)$ on a subsequence, for one fixed sign. This implies $K_\sigma^{[4]}(D)=o(1)$. Take all triangles with the middle edge $(r,b,t)$ marked. By (4) their $M_0$ is $o(n)$. With $I=X,J=Z$ the sum in (6) is $o(1)$. Put
$$
      Z_s(p)=\tfrac12(f(p,s)+h(s,z)),\quad
      U_\tau(p)=\tfrac12\sigma g(p,t)(f(p,s)-h(s,z)),\qquad p\in A .
$$
We get, up to $o(n^4)$ errors on this list,
$$
                         W= Z_s+U_\tau.                           \tag{8}
$$
Indeed, the two tests are $g(p,t)=\sigma,F(p,s)=1$ and $g(r,z)=\sigma,H(s,z)=1$. They are disjoint up to angle errors by the flip at $b$. Each has size $|A|/4+o(n)$ in triangle mean by cut, first varying $s$ at fixed $b$, then $t$ or $r$ at fixed $b,s$. Both force $W=1$ up to negligible errors by [centre split §2](centre-split.md). In the first test use the centre $(p,t)$, in the second $(r,z)$, so both $b$-arms are always marked. At each centre the eligible labels form a rectangle for the two ordered roles, justifying double-negative balance. Since (6) exhausts the positives by these two tests, we have (8).

For a positive fraction of $b$ we have $|A|\ge\delta n/2$. For such $b$ write
$$
        d^D_{bs}= |A|^{-1}\sum_{p\in A} f(p,s)h(s,P_b p).
$$
For all but $o(n)$ such $b$, $\mathbb E_s d^D_{bs}=o(1)$ uniformly: on the distinct pairs $(p,P_b p)$ the mean over $s$ of the product has vanishing absolute average by the cut bound on $f$. Consequently a positive fraction of $(b,s)$ have $d^D_{bs}\ge-\eta_n$ for some $\eta_n\downarrow0$. Indeed either the total positive part stays bounded below on a further subsequence or the negative part also vanishes, and one can argue along subsequences. For all but $o(n^2)$ pairs the number of retained triangles is
$$
       |\{p\in A:Z_s(p)=1\}|+o(n)=|A|(1+d^D_{bs})/4+o(n)
$$
by the two cuts and the angle rules. In the first equality a row $r$ with both pairs occupied specifies the two other edges uniquely, and failed outer holes cost $o(n^3)$ over all pairs. Thus a positive mass of triangles has both $d^D_{bs}\ge-\eta_n$ and $|\{Z_s=1\}|\ge\epsilon n$ for fixed $\epsilon>0$.

At every bounded multiplicity these triangles have negligible mass. Otherwise fix a $b$ with a dense such family and $o(n^3)$ errors in (8). Form the table $(a,s)\mapsto c$ as in [column masks §7](column-masks.md). It is injective in each column, with bounded row repetitions inside this family. Trim columns below a small fixed density. On $\{Z_s\ne0\}$, of size at least $(1-\eta_n)|A|/2$, we have $g(p,c)=f(p,s)g(a,P_b p)$ by (8), contradicting the table lemma there. This is the use of the favourable order and the full choice of $s$.

## 6. Excluding growing lists directly

We spell out the remaining argument since it uses flatness only on the test rows versus the letters $t$. Take the positive family from §5 and retain a positive mass with multiplicity **in that family** at least $l_n\to\infty$. This is possible since the bounded-multiplicity argument used only the selected cells. Sample uniformly in this shortened family, then again independently at the same outer triple, denoting the second label by $j$. The marginals on triangles are identical. We have
$$
      \Pr(b,s,t,j)\le C/(n^3l_n),\qquad
      \Pr(s)\le C/n,\qquad
      \Pr(s\mid a,b,c)\le 1/l_n .
$$
In fact the first three indices determine the first triangle and the last determines the second. Use inner products with denominator $n$ on $A$ and put $D_s^*=\{Z_s\ne0\}$, $V_j=\{Z_j=1\}$. By (8) and the common $W$,
$$
       \mathbb E\langle U_\tau,Z_j\rangle
             =\mathbb E |D_j^*\setminus D_s^*|/n+o(1).             \tag{9}
$$
The left side tends to zero. Discarding singular values above $C_0\sqrt n$ in $g$ costs at most a constant times the discarded normalized Frobenius norm by the diffuse $t$ marginal. For fixed $b,s,j$ the remaining inner products are column tests against a vector bounded by one. The sum of their squares over $t$ is at most $C_0^2$, so the mean square costs $O(C_0^2/l_n)$ by the first atom bound. Let $C_0$ increase after $n$.

On $V_j\cap D_s^*$, (8) implies $F(p,s)=1$ up to the same errors. Hence $\mathbb E|V_j\setminus A_s|/n=o(1)$ by (9). But $|V_j|\ge\epsilon n$. Given the root and $j$, draw two new independent labels $s,s'$ at that root and one uniform fresh symbol $u$. By Jensen the probability both $T_s u,T_{s'}u$ exist and lie in $V_j$ is at least $(\epsilon-o(1))^2$. The probability of either missing opposite row-label pair there is $o(1)$ by injectivity and the preceding estimate. Equality of labels costs at most $1/l_n$. Two distinct labels with both crosses positive cost $O(N/(n^2l_n))=o(1)$ since $(s,s',u)$ has atoms $O(1/(n^2l_n))$ and each such angle lies in a four-edge witness with bounded multiplicity. This contradiction proves (7).


## 7. Three marked arms with two flat signs

At $N=O(n^2)$, suppose $1_Ig1_J$ is flat as in §4 and one of $f,h$ is flat. Then
$$
          \liminf\min_\sigma K_\sigma^{[3]}(D)>0 .                 \tag{10}
$$
In the adjacent-sign hypothesis one may keep just the rows in $I$ for $f$ or columns in $J$ for $h$. In fact it suffices to keep the corresponding rectangle if the marks use only a set $S$ of labels, restricting also to $S$ in the adjacent sign.

Assume a vanishing bit and use only all-marked triangles, of which there are $\Omega_\delta(n^3)$ by the cycle count in §4 (or by triangle removal on the three pair shadows of $D$). The latter proof uses the $|D|$ edge-disjoint triangles given by actual edges. All other graph triangles specify loose triangles uniquely. Those having an occupied outer pair in $E$ cost $o(n^3)$ by the angle errors. Use $A=A_b^D$. By (4) and (6) the mean absolute comparison is negligible. Thus (8) again holds. For the first baseline use the three marks at $(p,b,z),(r,b,t),(a,s,t)$, and for the second use $(p,b,z),(r,b,t),(r,s,c)$, exactly as in [centre split §7](centre-split.md). The labels have independent eligibility sets for each fixed centre after relaxing the extra edge condition. This justifies complement balance separately in both positions.

Here is the extra estimate needed because now the triangle list can bias the choice of $s$. We claim
$$
          \mathbb E_{b,s}1_S(s)
           \left(\frac1n\sum_{p\in A_b^D} f(p,s)h(s,P_b p)\right)^2
                  =o(1).                                         \tag{11}
$$
Take the flat adjacent sign to be $h$ after interchanging $X,Z$ if necessary, with $J_0=1_S h1_J$. Expand the square and fix $p,p'$. The expression averages over $s$ a weight of modulus at most one times
$$
        \mathbb E_b 1_{\{p,p'\in A_b^D\}}
                              J_0(s,P_b p)J_0(s,P_b p').
$$
Cauchy in $s,p,p'$ bounds its square by the second moment of this display. Expanding at $b,b'$ gives a four-symbol correlation over $s$ on **actual rectangles of $D$**. With $r'_\lambda$ counting $D$ rectangles with ordered entries in $Z$, the absolute bound is
$$
         n^{-4}\sum_\lambda r'_\lambda
               \left|\mathbb E_s\prod_{i=1}^4 J_0(s,\lambda_i)\right|
         \le \tau_{J_0}(C)+C\sqrt{\nu_D}.                          \tag{12}
$$
Here $\tau$ is the normalized Frobenius norm discarded above $C\sqrt n$. This is the single-factor truncation of [pair centres §2](ramsey/pair-centres.md): the first entry has at most $n^3$ rectangles per value, then for fixed last three symbols the truncated correlations have sum of squares at most $C^2$ over the first. The identity $\sum (r'_\lambda)^2=n^5\nu_D$ is the permutation symmetry of ordered Latin octahedra. This proves (11) by (3) and flatness.

Discard small $b$-lists $|A_b^D|<\epsilon n$ and pairs with fewer than $\epsilon n$ retained triangles, losing at most $2\epsilon n^3$. For fixed sufficiently small $\epsilon$ we still have a positive family, with $d^D_{bs}=o(1)$ outside negligible mass by (11), and $|V_s|\ge\epsilon n$ by the distinct central rows. The column-mask argument in §5 excludes every bounded multiplicity on this family. Now §6 applies using $1_Ig1_J$, since $p\in I,t\in J$ throughout. This gives (10).

## 8. Three prescribed arms without spectral assumptions

Here the centre sign is unrestricted. Write $K^{\rm path}(D)$ for the sum over both signs with the **three prescribed marks**
$$
         (p,b,z),\qquad (r,b,t),\qquad (a,s,t)\qquad
                   (z=P_b p,\ r=T_b t,\ a=T_s t).
$$
The fourth arm $(p,s,P_s p)$ and the two tested crosses need only occur in $E$. Under $N=O(n^2)$,
$$
             |D|\ge\delta n^2\quad\Longrightarrow\quad
                    \liminf K^{\rm path}(D)>0.                    \tag{13}
$$
By interchanging the labels or the input parts any one of the four positions can be the unmarked one. This strengthens the same-mark case of [marked reversals](marked-reversals.md) by placing the starting edge itself in $D$.

Suppose otherwise. First trim labels with $|A_b^D|<\delta n/2$ from $D$, retaining density at least $\delta/2$, and use $D$ for the trimmed mark. We have $\nu_D=o(1)$ by (3). Use triangles with $(r,b,t),(a,s,t)\in D$, completing at $(r,s,c)\in E$. There are $\Omega_\delta(n^3)$, by pairing the marked edges at $t$ and orienting using the angle at $t$. As usual failed outer holes cost $o(n^3)$. By (4), $m_0/n\to0$ in this occurrence law. Put
$$
             U_{abc}=\{p\in A_b^D:g(p,c)\ne g(a,P_b p)\}.
$$
By the first baseline alone, with both signs, we have
$$
           \sum_{\tau}\sum_{p\in U_{abc}} F(p,s)=o(n^4).           \tag{14}
$$
At each fixed $p,t$ use labels having both $b$-arms marked on one side and labels having their $t$-arm marked on the other. The two sides need not agree. Balance on their rectangle and the flip at $s$ give (14) exactly as in §7.

Every fixed bounded range of $m_0$ is negligible. On such a range (6) applied to this sublist with the full $g$ gives negligible absolute mean by cut, since the rank there is bounded. But $F(p,s)=1$ on half of $A_b^D$ in triangle mean, and (14) exhausts the agreements. Thus $g(p,c)=f(p,s)g(a,P_b p)$ on the whole common set $A_b^D$ up to $o(n^4)$ errors. On any contrary positive mass fix $b$ with a dense table and negligible error, contradicting [column masks §§2–6](column-masks.md) with full masks.

Now draw a uniform occurrence after trimming to $l_n\le m_0\le u_n$ with $l_n\to\infty$ and $u_n=o(n)$ slowly enough. Given the root $(a,b,c)$, the label $s$ has maximum atom $1/l_n$ and its marginal atoms are $O_\delta(1/n)$. By [fresh flip (5)](fresh-flip.md) applied to (14),
$$
                    \mathbb E |U_{abc}|/n=o(1).                    \tag{15}
$$
Trim further to pairs $(a,b)$ with at least $\epsilon n$ retained occurrences, at cost $\le\epsilon n^3$ for small fixed $\epsilon$. Sample a uniform remaining occurrence and, conditionally on $(a,b)$, another independent one with symbol $c'$. Each of $c,c'$ has conditional atoms at most $u_n/(\epsilon n)=o(1)$, and $(b,c)$ has atoms $O(1/n^2)$ since $b,s,c$ specify the triangle. Thus $(c,c')$ has atoms $o(1/n)$, and equality has probability $o(1)$.

Take a fresh uniform label $y$. With probability bounded below both $T_y c,T_y c'$ exist and lie in $A_b^D$. Indeed the single activation probability averaged over the first occurrence is
$$
       \mathbb E\, n^{-1}\sum_{p\in A_b^D}G(p,c)
                          =\mathbb E |A_b^D|/(2n)+o(1)
                          \ge\delta/4-o(1)
$$
by the cut estimate on $G$ at each $b$ with diffuse $(b,c)$. Square by Jensen at fixed $a,b,y$. On this double activation both opposite crosses are positive up to $o(1)$ probability, since (15) makes the two columns agree on $A_b^D$ outside negligible mean error and each preimage runs injectively with $y$. For distinct $c,c'$ this is impossible: each ordered $(c,c',y)$ has mass $o(n^{-2})$ and at most $12N=O(n^2)$ such records can have both crosses positive. This finishes (13). It is important to use the *second* small-atom bound coming from (4), after the fresh-flip test has used the first.

All results here concern six-edge reversal statistics or repeated rectangles. They do not give a four-edge configuration, nor a strict gap at half density.


## 9. Finite accounting

[check_codex_marked_octahedra.py](code/check_codex_marked_octahedra.py) checked 11,939 partial Latin systems, including every order at most three, with 499,001 nonempty lists, 1,324,481 ordered repeated rectangles and 681,932 pairs active on both copies. Checks included 474,896 diamond placements after the requisite flips, the marked moment bound, the Cauchy expansion for (11), 10,809 prescribed-path comparisons and 132 weighted distinct-symbol resamplings. The script tests finite inclusions and accounting. It cannot certify limiting estimates or the graph removal step.


## 10. A uniform local discrepancy and the fourth arm

This gives a quantitative strengthening of §8 in the small-moment case. Use $N=O(n^2)$. For any list of distinct triangles from §4 assume
$$
                         \sum m_0^2=o(n^4).                        \tag{16}
$$
Neither marks nor a centre hypothesis are required. For each $b$ prescribe any $P_b^*\subseteq A_b$, common to the triangles at that label. For $0<\rho\le1$ let $\eta=2^{-20}\rho^8$. Except for $o(n^3)$ triangles with $|P_b^*|\ge\rho n$, we have
$$
       \boxed{\quad
       \#\{p\in P_b^*: F(p,s)=1,\ g(p,c)\ne g(a,P_b p)\}
                                                 >\eta n .\quad}  \tag{17}
$$
The tolerance is independent of the density of the triangle list. Moreover the condition on $F(p,s)$ can be changed to $H(s,P_b p)=1$ by duality.

Suppose a contrary positive mass exists and use it as our new list throughout. Its own multiplicities still satisfy (16). On the cells with multiplicity at most a fixed $K$, the absolute comparison on $P_b^*$ is negligible in triangle mean by (6) at bounded rank, using the matching restricted to $P_b^*$. The $F$ test has size $|P_b^*|/2+o(n)$ by cut as before. Thus $g(p,c)=f(p,s)g(a,P_b p)$ fails at most $(2\eta+o(1))n$ times per such cell after negligible deletions. If a positive mass remains, fix $b$ with a dense table as in §5. We give the constants for the version of [compact pairs §3](ramsey/compact-pairs.md) needed here.

Sample an ordered rectangle of this table uniformly, allowing repetitions. Each of its two-slot symbol marginals at distinct positions has atoms $O_K(n^{-2})$ with a constant allowed to depend on the table density, by the counts in [three reversals §3](three-reversals.md). For a uniform fresh $y$ retain table cells whose symbol $c$ has $T_y c\in P_b^*$. The expected fraction of rectangles fully retained is at least $(\rho/2)^4-o(1)$. Indeed the number of rectangles of a zero-one matrix $V$ is the fourth power of its Schatten 4-norm. Apply convexity to the retained matrices: the mean matrix is the original one multiplied by $|P_b^*|/(2n)$ up to $o(n^2)$ in entrywise absolute sum, by the cut estimate on $G$ and at most $n$ occurrences per symbol. This costs $o(n^4)$ after expansion, and the original rectangle count is $\Omega(n^4)$.

Sample the upper left symbol with its true marginal, then two independent rectangles conditional on that symbol. Both marginals stay uniform and joint retention at the same fresh $y$ has probability at least $(\rho/2)^8-o(1)$ by Jensen. The other fifteen comparisons follow the angle rule except on negligible probability. For two nonroot slots on opposite lists discard common symbols of marginal below $\xi/n$ at cost at most $\xi$, use the two-slot estimates and conditional independence, then send $\xi$ to zero. On retention their negative product contradicts the positive product of the two rectangles as in [column masks §6](column-masks.md), unless one of the eight four-cell tests errs. Each costs at most $8\eta+o(1)$ by injectivity in $y$, before conditioning on retention. But $64\eta<(\rho/2)^8$. This eliminates bounded multiplicity.

Trim to $l_n\le m_0\le u_n$ as in §8, then **before** applying the fresh flip trim to holes $(a,b)$ of degree at least $\epsilon n$ for sufficiently small fixed $\epsilon$. This second trimming preserves each surviving root list intact. Define $U$ as in §8 with $P_b^*$ instead of $A_b^D$. The fresh-flip estimate now yields, writing expectations in the final retained law,
$$
                     \mathbb E |U|/n
                            \le4(\eta+\sqrt{2\eta})+o(1).           \tag{18}
$$
In detail, in [fresh flip (6)–(9)](fresh-flip.md) the lost occupancy $\mathbb E(bd-a)$ is at most $\eta+o(1)$ by the defining contrary inequality. Thus $\mathbb E a^2\le2\eta+o(1)$, while $\mathbb E bd=\mathbb E|U|/(4n)+o(1)$. These constants do not depend on $\epsilon$. Now resample $c,c'$ at the same hole. As in §8 the joint activation probability into $P_b^*$ is at least $\rho^2/4-o(1)$, and both-positive angles and coincidences cost $o(1)$. The two columns differ on at most $|U|+|U'|$ rows there. Either of the two preimages may hit a differing row, at a total cost at most $4\mathbb E |U|/n$. This contradicts $16(\eta+\sqrt{2\eta})<\rho^2/4$, proving (17).

## 11. Consequences for marks with few missed edges

Suppose $K_+^{[4]}(D)+K_-^{[4]}(D)=o(1)$. Then for **every** choice $P_b^*\subseteq A_b^D$ and fixed $\rho>0$, all but $o(n^3)$ triangles with $(r,b,t),(a,s,t)\in D$ and $|P_b^*|\ge\rho n$ satisfy
$$
                   |P_b^*\cap(A_s\setminus A_s^D)|
                                  \ge 2^{-21}\rho^8 n.             \tag{19}
$$
Indeed (4) supplies (16). In (17) only $o(n^4)$ records can also have $(p,s,P_s p)\in D$. This is the rectangle balance of §8 with all four arms marked. Subtract these records, losing fewer than $\eta n/2$ per triangle except on negligible mass. In particular a dense graph of near inclusions of the marked row sets relative to host activity is impossible whenever it supports a positive mass of these oriented marked angles. Swapping the inputs gives the analogous symbol version.

A convenient sufficient condition for the unsigned four-arm conclusion is as follows. Suppose $P\subset X$ has size at least $\alpha n$ and $S\subset Y$ has size at least $\beta n$, with $\alpha,\beta>0$ fixed. If
$$
        |P\cap(A_s\setminus A_s^D)|\le 2^{-22}(\alpha/4)^8 n
                                      \qquad(s\in S),             \tag{20}
$$
then $\liminf(K_+^{[4]}(D)+K_-^{[4]}(D))>0$. There is **no dependence on $\beta$ in (20)**. Indeed take $P_b^*=P\cap A_b^D$ on $S$. It has size at least $\alpha n/4$ at all but $o(n)$ labels there by cut. The marked edges on these labels have positive density. Pairing them at $t$ and orienting as in §8 gives a positive triangle mass contradicting (19).

More generally suppose the mark has positive lower density and there exist sets $R_s\subseteq X$ with
$$
     \sum_s |A_s^D\triangle(A_s\cap R_s)|=o(n^2)
$$
whose indicator vectors are precompact in mean: for every fixed $\lambda>0$ a bounded number of Hamming balls of radius $\lambda n$ covers all but $\lambda n$ labels. Then both arms at both labels can be marked in the unsigned count. Indeed choose a positive fraction of labels with $|A_s^D|\ge\delta n/2$ if $|D|\ge\delta n^2$. With $\alpha=\delta/4$ fix $\lambda$ smaller than half the right-hand coefficient in (20), and discard exceptional labels including those with approximation error above $\lambda n$. A single ball still captures a positive fraction. Its centre has size at least $\alpha n$ and realizes (20). The statement also holds on exchanging rows and symbols. It does not cover arbitrary positive-density marks.

