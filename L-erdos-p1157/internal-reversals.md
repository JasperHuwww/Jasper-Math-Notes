# Reversals with all six edges in an arbitrary dense partial Latin square

[PROOF, provisional hand proof] This is an arbitrary-density application of [transposed collisions §1](transposed-collisions.md). No angle flip, half-density hypothesis, or ambient host is used. It allows arbitrary structure in the leading bounded number of singular modes. The price is a condition on an interval of singular ranks, or on the tail of a combinatorial multiplicity in the square.

## 1. Statement

Let $D\subset X\times Y\times Z$ be a partial Latin square on three sets of order $n$, $|D|\ge\delta n^2$ for some fixed $\delta>0$. Use **its own** pair shadows $F,G,H$ on $XY,XZ,YZ$. Let $P_b:A_b\to B_b$ be its matching at $b\in Y$ and $T_b=P_b^{-1}$. Write $\lambda_i=\sigma_i(G/n)$, decreasing. Count
$$
 K(D)=n^{-4}\sum_{p,t}\ \sum_{b,s\in L_{pt}}
                      G(T_b t,P_s p)G(T_s t,P_b p),\qquad
 L_{pt}=\{b:p\in A_b,\ t\in B_b\}.
$$
With $b\ne s$, $p\ne T_b t,T_s t$ the four arms are distinct. A counted record uses two additional edges in $D$, one for each crossed pair. Apart from $O(n^3)$ collisions this gives six distinct edges on at most ten vertices, with bounded multiplicity as an unordered six-set. Indeed the four arms are $(p,b,z),(r,b,t),(p,s,w),(a,s,t)$, the two extra edges cover $(r,w),(a,z)$, and $p,r,a$ and $t,z,w$ are each pairwise distinct by injectivity. The two extra labels cannot be $b,s$. They need not be distinct from one another.

Let $A$ count the two-step paths in [transposed collisions §1](transposed-collisions.md), and define $h_m=n^{-4}\sum A1_{\{A>m\}}$. We claim
$$
 \boxed{\quad h_{m_n}=o(1),\quad
      \lim_{r\to\infty}\limsup_n \sum_{r<i\le m_n}\lambda_i^2=0
               \quad\Longrightarrow\quad \liminf_n K(D)>0 .\quad}       \tag{1}
$$
Here $1\le m_n\le n$ is integral. Another sufficient condition uses just
$$
    m_n=\max(1,\lceil n^{-4}\textstyle\sum A^2\rceil)
       \quad\text{or}\quad m_n=\max(1,\lceil n\nu_D\rceil)
$$
in the spectral hypothesis, **without** the $h_{m_n}$ condition. The latter uses normalized ordered Latin octahedra $\nu_D=\mathcal N_D/n^5$ including repeated coordinates. More generally the same holds whenever $n^{-4}\sum A^2=O(m_n)$. An interval with upper endpoint below the lower endpoint has zero sum.

For instance if $n^{-4}\sum A^2$ is bounded, no hypothesis on the three shadows is needed. If $\mathcal N_D=o(n^5)$, the conclusion holds for a bounded-rank structured part plus a square-root uniformly integrable remainder in the input shadow. More precisely it suffices that $G$ is a sum of a matrix of fixed bounded rank and a matrix whose normalized singular energy up to any $o(n)$ rank is $o(1)$, by singular-value interlacing. The same holds for a structured part uniformly approximable in normalized $L^2$ to each fixed accuracy by bounded rank. All hypotheses are sufficient conditions on a deterministic sequence. This does not give a four-edge configuration.

## 2. A stable lower bound for nonnegative kernels

Use probability $L^p$ norms. Write $K_D(V)$ for the same count with both factors $G$ replaced by $V:X\times Z\to[0,1]$, keeping the eligible arms in $D$. Define
$$
              S_D(W)=n^{-3}\sum_{p,t}\sum_{b\in L_{pt}}W(T_b t,P_b p)
                    =n^{-3}\sum_b\sum_{x\in A_b,z\in B_b}W(x,z).
$$
For $W=G$ this is the density with full denominator of graph triangles of the three shadows. The actual triples furnish $\delta n^2$ edge-disjoint triangles. Graph triangle removal gives $S_D(G)\ge c_\delta>0$ for large $n$.

Let $\mathcal P$ be a partition of $X$ into $q$ classes, and let $W\in[0,1]$ be constant in its first variable on each class. For $0<\eta<1$, $0<\xi<1$ and arbitrary $V\in[0,1]$,
$$
  \boxed{\quad K_D(V)\ge\frac{\eta\xi}{q}
   \left[(S_D(W)-\eta-\xi)_+^2-
                       \frac{2}{\eta}\|V-W\|_1\right].\quad}             \tag{2}
$$
The critical point is that the tolerance on $\|V-W\|_1$ **inside** the brackets is independent of the number and relative sizes of the classes.

At fixed $p,t$ abbreviate $x_b=T_b t,\ z_b=P_b p$. For a class $C$ let $L_C=\{b\in L_{pt}:x_b\in C\}$, $l_C=|L_C|$. Discard classes of size below $\xi n/q$ and lists with $l_C<\eta|C|$. The discarded diagonal mass in $S_D(W)$ is at most $\xi+\eta$ by injectivity of $b\mapsto x_b$. Give a pair $b,s\in L_C$ on a retained list weight $1/(n^3 l_C)$, summed over $p,t,C$. This is a subprobability. As $x_b,x_s$ are in the same class,
$$
             W(x_b,z_s)W(x_s,z_b)=W(x_s,z_s)W(x_b,z_b).
$$
The weighted sum is at least $(S_D(W)-\eta-\xi)_+^2$ by Cauchy on the list means with masses $l_C/n^3$.

Under this same weighted law **each crossed pair has atom at most $1/(\eta n^2)$**. For $(x_b,z_s)=(x,z)$, its class $C$ is fixed. Choose $s$ in at most $n$ ways. This fixes $p=T_s z$. There are at most $|C|$ choices for $t$ since $x_s\in C$. Then $x,t$ fix $b$ by linearity. Multiply by $1/(n^3\eta |C|)$ and use symmetry for the other cross. Therefore changing the two factors from $W$ to $V$ costs at most $2\|V-W\|_1/\eta$. Dominate every record weight by $q/(\eta\xi n^4)$ using the retained class sizes. Nonnegativity gives (2).

## 3. Two resolutions of the row partition

We give details to separate the size of the first partition from the accuracy needed in the second. For a row partition write $\Pi$ for the orthogonal projection which averages rows on each class, and $B_U(m)=\sum_{i\le m}\sigma_i(U/n)^2$. Given the spectral assumption in (1), for each fixed $\epsilon>0$ there is a partition with a number of parts bounded in terms of $\epsilon$ and the sequence such that
$$
     B_{G-\Pi G}(m_n)^{1/2}\le\epsilon                           \tag{3}
$$
for all large $n$. Indeed choose $r$ with the spectral interval energy below $\epsilon^2/16$ for large $n$. Choose $R\ge r$ with $r/(R+1)\le\epsilon^2/16$, and $R'\ge R$ with $R/(R'+1)\le\epsilon^2/16$. The energy in ranks $R'+1,\ldots,R'+m_n$ is at most $\epsilon^2/8$. When $m_n<R$, this follows from $\lambda_{R'+1}^2\le 1/(R'+1)$. Otherwise bound by the larger sum on $r+1,\ldots,r+m_n$, then use the interval estimate and $r\lambda_{m_n+1}^2\le r/(R+1)$. The first $R'$ singular terms together have each row of normalized norm at most one by projection on right singular vectors. Partition these rows by a fixed $\epsilon/4$-net on the unit ball of their at most $R'$ dimensional space. The projection error of this head in normalized Frobenius norm is at most $\epsilon/2$. Apply contraction of the rank-$m_n$ norm under $1-\Pi$ to the tail and use the triangle inequality. The same works for any refinement of the partition.


In arguing by contradiction one may assume $m_n\to\infty$. Otherwise first pass to a subsequence on which $K(D)\to0$ and all fixed $\lambda_i^2$ converge to $a_i$, with $\sum_i a_i\le1$. Enlarge $m_n$ to the maximum of itself and a slowly growing $d_n$ with $\sum_{i\le d_n}|\lambda_i^2-a_i|=o(1)$. The interval assumption survives by summability of the $a_i$. Both allowed multiplicity conditions are monotone under this enlargement.

Fix $c=c_\delta\le1$ from §2. Choose $\eta=\xi=c/8$, and fix $\epsilon>0$ with $\epsilon<c/4$ and $2\epsilon/\eta<c^2/8$. Take a first partition as in (3), with number of classes at most a fixed $q_0$, and set $W=\Pi G$. Then $S_D(W)\ge3c/4$, since each rectangle $A_b\times B_b$ tests the residual at cost at most its normalized operator norm. For **any** refinement $\Pi'$ of bounded size put $V=\Pi'G$. Then
$$
      \|V-W\|_1\le\|\Pi'(G-\Pi G)\|_2\le\epsilon
$$
eventually, since its rank is at most the size of the refinement and this is eventually at most $m_n$. Both $V,W$ lie in $[0,1]$. Thus (2) gives
$$
                 K_D(V)\ge c_0=\eta\xi c^2/(8q_0)>0.             \tag{4}
$$
This bound survives arbitrarily accurate **fixed** second refinements.

## 4. Inserting the actual shadow

Take $\zeta>0$ sufficiently small after $c_0$ and choose a bounded refinement with $B_{G-V}(m_n)^{1/2}\le\zeta$ by (3). Write $G-V=U_0+U_1$ for the split at $m_n$. In replacing the two crossed factors one at a time, the other factor stays bounded by one. The $U_0$ part costs at most $\zeta$ per position since under the unweighted eligible law each crossed cell occurs at most $n^2$ times by prescribing $b,s$. The remaining part has normalized row norms at most one by projection on right singular vectors of $G-V$, and
$$
                     D_4(U_1)\le\zeta^2/m_n
$$
by the bound on its top singular value and $\|G-V\|_2\le1$. By [transposed collisions (1)](transposed-collisions.md), in the first version the cost per slot is at most $\sqrt{h_{m_n}+\zeta}$. In the second version it is at most $C^{1/4}\sqrt{\zeta}$ if $n^{-4}\sum A^2\le C m_n$. Swap $b,s$ to change slots. In either version this contradicts (4) and $K(D)\to0$ by choosing $\zeta$ small enough. This proves (1).

The diagonal mass in (2) came from an edge-disjoint packing, so the argument also works with a different zero-one input target containing the $XZ$ projection of $D$, using its own singular values. It is the nonnegative coarse projection and the conditional atom bound that allow the leading singular terms to have arbitrary structure. The argument does not assert that every dense partial Latin square has the required interval of low energy.


## 5. Exact span ten, hereditary statements and checks

Let $\Gamma$ be the symmetric zero-one matrix indexed by $X\times Y$ with an entry at $(a,b),(r,s)$ if $P_b r=P_s a$ with both defined. Loops are allowed. The array $A$ in §1 is $\Gamma^2$ with its four indices regrouped. Therefore
$$
     \operatorname{tr}\Gamma^2\le n^3,\qquad
     \operatorname{tr}\Gamma^4=\sum A^2 .
$$
The records counted in $n^4 K(D)$ where the two additional labels coincide are **exactly** the closed three-step walks of $\Gamma$ with a specified start. Indeed for a common label $k$ use the three vertices $(a,b),(r,s),(p,k)$ in this order. The equalities along the edges are $P_b r=P_s a$, $P_s p=P_k r$ and $P_k a=P_b p$. Conversely these equalities recover the entire record. Thus their number is at most
$$
                  \sqrt{n^3\textstyle\sum A^2}
$$
by Frobenius Cauchy. If $\sum A^2=o(n^5)$, the conclusion of (1) gives $\Omega(n^4)$ six-sets on **exactly ten** vertices with edge intersection graph $K_{3,3}$ minus one edge. To see the graph, put the edges at $(p,b),(a,s),(r,k)$ on one side and those at $(p,s),(r,b),(a,l)$ on the other, with $k,l$ the labels of the two extra edges at rows $r,a$ respectively. The only disjoint cross pair is the pair of extra edges. Coinciding extra labels cannot be ignored in general, as in an abelian addition table the two labels are identically equal.

In particular, suppose a host partial Latin square has $\sum A^2=O(n^4)$, or just $\mathcal N=O(n^4)$ which implies it. Then **every** fixed positive-density subset contains $\Omega(n^4)$ such six-sets on exactly ten vertices with all six edges in that subset. Indeed the path counts decrease under taking subsets and the spectral interval is vacuous for a bounded endpoint. A contrary sequence of subsets contradicts (1). The three choices of projection may have different transposed counts, whereas the ordinary octahedron bound works for all three choices. Each of these ten-vertex supports is itself $(7,4)$-free, since four of its edges have at most four pair intersections. This is a limitation on using just the count for BES.

[DATA] [check_codex_internal_reversals.py](code/check_codex_internal_reversals.py) tested the resampling inequality by integer arithmetic on 11,981 systems including all partial Latin squares of orders at most three. It checked the diagonal identity, the two atom bounds by symmetry, the change in each weighted product and the final lower bound. Of 677,386 sampled ordered pairs, 448,398 were off the diagonal. There were 2,992 positive brackets and 3,283 nonzero perturbations of the row-averaged target. The test identified 1,047,650 closed three-step walks including degeneracies. The first 11,957 systems had no ten-point records, as expected from the abelian examples. Adding 24 full and thinned dihedral group tables produced 41,032 ten-point records. These checks do not certify the graph removal or limiting arguments.


## 6. The extra-label test at half density

[CHECK, local] This records the endpoint of the attempted passage from §5 to four edges. Take the six edges
$$
          (p,b,z),(r,b,t),(p,s,w),(a,s,t),(r,k,w),(a,l,z)
$$
on ten distinct vertices, in the half-density host with $N=o(n^3)$. Use the host signs $f,g,h$ on $XY,XZ,YZ$. Outside $o(n^4)$ ordered records, the eight angle flips give exactly
$$
 \begin{split}
 f(p,l)&=-f(a,b)=f(r,s)=-f(p,k),\\
 h(k,t)&=-h(b,w)=h(s,z)=-h(l,t),\\
 g(p,t)&=-g(r,z)=-g(a,w).
 \end{split}
$$
The first line uses the pivots $z,t,w$, the second $r,p,a$, the third $b,s$. Each exceptional oriented angle has at most $n$ lifts per placement. At $z,r,b$ specify $s$, and at $w,a,s$ specify $b$. At $p$ specify $t$ and at $t$ specify $p$. All other variables follow by linearity.

In particular the proposed product $f(p,k)f(p,l)$ equals $-1$ already from the three old flips. In the composition estimate $l$ depends on $(a,z)$, but $f(p,l)$ also depends on the free row $p$. Treating this as a fixed input matrix in that estimate is unjustified. Substituting $-f(a,b)$ on actual records simply recovers the angle identity. The same issue occurs in the dual test.

[DATA] Independent enumeration in this notation reproduced the local obstruction in [the parallel six-edge check](ramsey/check_wp_six.py). Among $2^{11}$ assignments to the distinct crossed pairs, exactly eight satisfy the flips, one for each choice of $f(p,l),h(k,t),g(p,t)$. Adding a distinct fresh third vertex for each positive pair leaves all eight extensions linear with every four edges spanning at least eight vertices. This is a local check only. A further argument would have to constrain how *different* records share the completing edges, or supply another global restriction.

