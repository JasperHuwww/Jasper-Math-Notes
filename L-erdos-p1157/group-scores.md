# Scores inside a group of labels at the overlay bound

[PROOF, provisional hand proof for audit] No centre hypothesis. The half regime means a partial Latin square $E\subset X\times Y\times Z$, all parts of size $n$, $|E|/n^2\to1/2$ and $N=o(n^3)$ four-edge sets spanning at most seven points. Use the cut, degree and angle consequences in [half cap §7](half-cap.md), with the priority comparison to Wu–Peng in the handover. Put
$$
 R=1+N/n^2,\qquad v=n/R\to\infty .
$$
Here $F,H$ are the indicators on $XY,YZ$ and $f,h$ their signs. Write $P_s x=z$ for $(x,s,z)\in E$ and $T_s z=x$ for its inverse.

## 1. Statement

Partition $Y$ into $K=o(v)$ nonempty groups. For each group $S$ of size $m$ put
$$
 p_S(x)=m^{-1}\sum_{s\in S}F(x,s),\qquad
 q_S(z)=m^{-1}\sum_{s\in S}H(s,z).
$$
A random group has law $m/n$. In group averages a vertex is uniform and independent of the group. In edge averages choose a uniform actual edge $(x,s,z)$ and take its group $S=S(s)$. Write $p,q$ at the indicated vertices. Define
$$
 u=\mathbb E_{S,x}(2p-1)^2,\qquad w=\mathbb E_{S,z}(2q-1)^2.
$$
The overlay estimates give $2u+w,u+2w\le1+o(1)$. Suppose
$$
                         u+w\longrightarrow2/3.                   \tag{1}
$$
Then the following hold.

* Each of $p,q$ tends to the uniform law on $[0,1]$ in the vertex averages. On actual edges the pair tends to the uniform area law on $p+q\ge1$ inside the unit square.
* At $x$ order the active labels of $S$ by increasing number of other labels in the group missing at their matched $z$. The set of missing labels at that $z$ is, up to $o(m)$ edits on average, the set of preceding active labels at $x$. The statement also holds at $z$ with $x$ in place of $z$.
* For every fixed $\epsilon>0$, both signs have normalized mean-square approximations of error $\le\epsilon$ at rank $O_\epsilon(K^2)$. In fact $K\log(2K)$ cannot be $o(\log v)$. This gives a strict loss in the spectral bound of [multiplicity gap §6](multiplicity-gap.md) at ranks $o(\log\log v)$.

The results concern the extremal energy of **group means**, not equality in the half-density bound alone.

## 2. Defects and the law on edges

Write $D_x=\{s\in S:F(x,s)=1\}$, $D_z=\{s\in S:H(s,z)=1\}$. For an actual edge and a label $d$ uniform in its group, consider
$$
                         (F(x,d),H(d,z)).
$$
The mean probability of $11$ is $b$, that of $00$ is $a$. Let $P=\mathbb E_E p$, $Q=\mathbb E_E q$ where the subscript denotes edge sampling. Exactly
$$
                 a=1-P-Q+b,\qquad
 P=\frac{\mathbb E_{S,x}p^2}{|E|/n^2},\qquad
 Q=\frac{\mathbb E_{S,z}q^2}{|E|/n^2}.                            \tag{2}
$$
In particular $P=(1+u)/2+o(1)$ and $Q=(1+w)/2+o(1)$.

For $s,d$ active at $x$ compare $H(d,P_s x)$ with $H(s,P_d x)$. The number of records with both one for distinct labels is at most $12N$. In the edge and extra-label law these cost $o(1)$. Indeed groups with $m<l=\sqrt{Rn/K}$ have total vertex weight $\le Kl/n=o(1)$, hence also negligible edge weight. Elsewhere the cost is at most $12N/(|E|l)=o(1)$ and repetitions cost at most $1/l$. The same argument applies at $z$. Consequently
$$
                   2b\le P+o(1),\qquad 2b\le Q+o(1).
$$
With $a\ge0$ this proves the two overlay bounds. Under (1) we have $P,Q\to2/3$, $b\to1/3$, $a\to0$, and both inequalities are tight. Thus for two active labels at a common vertex the two crosses are complementary except at negligible cost, including when we restrict both labels to the same group.

Make a tournament on $D_x$. A label $s$ beats $d$ if $H(d,P_s x)=0$ when the two crosses are complementary. Orient all remaining unordered pairs arbitrarily. Its out-neighbour set at $s$ differs from $S\setminus D_{P_s x}$ by $o(m)$ edits in the sense that the edge mean of the number divided by $m$ tends to zero. The cost outside $D_x$ is exactly $a$. The dual tournament exists on $D_z$. For their outdegrees $j_x(s),j_z(s)$,
$$
             j_x(s)/m=1-q+o_{L^1(E)}(1),\qquad
             j_z(s)/m=1-p+o_{L^1(E)}(1).                          \tag{3}
$$

There is no atom at zero in any subsequential vertex limit of $p$ or $q$. Otherwise some fixed positive mass would have $p\le\eta_n$ for $\eta_n\downarrow0$, after a subsequence and discarding the groups below $l$. Use the common missing set lemma [fresh flip §2](fresh-flip.md) with the parameter $S$, the set of all such $x$ at $S$ and the uniform law on $S$. Condition the group law on $m\ge l$, so the marginal label atoms are at most $2/n$ and $R/l=o(1)$. The occupied mass tends to zero, contrary to that lemma. Permute parts for $q$.

## 3. Convex comparison and its equality case

Pass to a subsequence giving all the marginal limits. Write $\mu_p,\mu_q$ for the vertex laws, $\nu_p,\nu_q$ for the edge laws. The latter are $2t\,d\mu_p(t)$ and $2t\,d\mu_q(t)$. In particular for $\nu=(\nu_p+\nu_q)/2$,
$$
                           \int t^{-1}\,d\nu(t)=2.                \tag{4}
$$
This uses the zero-atom exclusion **before** division. No inverse moment at finite $n$ needs uniform integrability.

In a tournament of order $d$, the increasing score list $j_1,\ldots,j_d$ satisfies $\sum_{i\le k} j_i\ge k(k-1)/2$ by counting internal edges, with equality at $k=d$. It follows that its mean against every convex function is at most the corresponding mean on $0,\ldots,d-1$. Indeed the sum of $(t-j_i)_+$ is the maximum over $k$ of $kt-\sum_{i\le k}j_i$, and piecewise linear interpolation suffices. Apply this at $x$ to $\phi(1-j_i/m)$ for continuous convex $\phi$ on $[0,1]$. Conditional on $S,x$ in the edge law the label is uniform in $D_x$. Replacing $(i-1)/m$ by $pU$ for an independent uniform $U$ on $[0,1]$ costs at most the modulus of continuity at $1/m$ by coupling consecutive intervals. Hence (3) and its dual give, with $\preceq$ denoting comparison on all continuous convex functions,
$$
 \nu_q\preceq T\nu_p,\qquad \nu_p\preceq T\nu_q,\qquad
 \nu\preceq T\nu,\qquad T\lambda=\mathcal L(1-U X),\ X\sim\lambda. \tag{5}
$$
The map preserves this comparison by affinity at fixed $U$. Iteration tends to the law $\beta$ of density $2t$ on $[0,1]$. Indeed $\beta$ is invariant by integrating $2x/x$ from $1-t$ to $1$, and coupling two iterates with the same uniforms contracts the expected absolute difference by $1/2$ each step. Thus $\nu\preceq\beta$.

In (4) the right side is exactly the inverse moment of $\beta$. For $x>0$,
$$
             1/x=2-x+\int_0^1 (t-x)_+\,2t^{-3}\,dt .
$$
The means agree, so the nonnegative continuous differences of the hinge expectations vanish throughout $(0,1)$. Hence $\nu=\beta$. Both inequalities for the separate marginals in (5) are equalities, since their summed differences vanish for each convex test. Applying $T^2$ gives $\nu_p=\nu_q=\beta$. Dividing yields the uniform vertex laws.


## 4. Ordering and threshold profiles

For a fixed tournament use the same increasing order and $r_i=i-1$. Put $B_k=\sum_{i\le k}(j_i-r_i)$, the number of wins by an earlier member of the prefix against a later member outside it. Then
$$
 \begin{split}
 \sum_i(r_i^2-j_i^2)
      &=\sum_i(r_i-j_i)^2+2\sum_{k<d}B_k(j_{k+1}-j_k)\\
      &=-\sum_i(r_i-j_i)^2+2\sum_{i<i',\,i\ {\rm beats}\ i'}(i'-i).
 \end{split}                                                     \tag{6}
$$
These are two summations by parts, expanding around $j_i$ and $r_i$ respectively and using $\sum_{k<d}B_k=\sum_{i<i',\,i\ {\rm beats}\ i'}(i'-i)$. In particular both the sum of squared deviations and the sum of reversed lengths are at most the score gap on the left. The edge average of the left side divided by $dm^2$ tends to zero by equality for the quadratic test in (5), using (3). Thus $j_i/m-r_i/m=o_{L^2(E)}(1)$. Edges in the last sum of length $\ge\delta m$ are negligible after division by $dm$, in the same average, for each fixed $\delta>0$. Shorter edges cost at most $\delta$ after that division. Each reversed edge edits two out-neighbour sets. Together with §2 this gives precisely the prefix assertion of §1, even with arbitrary tie breaking.

Moreover in the edge law we can couple $1-q$ to $pU$ with $o(1)$ mean absolute error, where $U$ is uniform independent of $S,x$. Choose $U$ uniformly in the interval of length $1/d$ belonging to the index $i$ of the edge in its tournament. This shows the joint area assertion by the density $2p$ and the conditional density $1/p$ for $q\in[1-p,1]$.

## 5. Compression by sampling the opposite endpoints

For each group $S$ sample $L_S=\lceil C n/m\rceil$ independent uniform vertices $z$ with replacement. For each such $z$ use its order of $D_z$ from §4 and store subsets of $S$ given by complements of prefixes at spacings $\lceil\delta m\rceil$, including both ends. Include also a default empty set. These are possible approximations to the active sets of rows on $S$. At a row $x$ use the first sampled $z$ joined to $x$ by a label in $S$, or the default in the absence of a hit. For a hit choose the stored set closest to the appropriate prefix complement.

The probability of no hit is $\le\exp(-Cp)$. Rows with $p<\delta$ may use the default at cost at most $\delta$ in normalized Hamming distance. Else the first hit conditional on success is uniform among the $mp$ edges of the group at $x$. The vertex average of the conditional prefix error on these rows is at most $1/\delta$ times the edge mean error, by size biasing. Rounding the prefix costs $\le\delta+1/m$. Thus for fixed small $\delta$ and then large $C$ one can obtain arbitrarily small fixed mean Hamming error. In averaging the rounding term use $\mathbb E_S 1/m=K/n$. Exactly the same construction applies to the other sign.

Discard groups $m<\delta n/K$ at additional cost $\le\delta$. Each remaining group uses at most $C_\delta K$ different rows for fixed accuracy, so the approximating full array has rank at most $C_\delta K^2$ by adding the zero-padded group restrictions. Passing to signs multiplies mean squared error by four. If $K\log(2K)=o(\log v)$, the number of different full rows is at most $(C_\delta K+1)^K=v^{o(1)}$. This is impossible even at a sufficiently small fixed Hamming error. Indeed group the original rows by the approximating rows and use those positive sets as $J$ in the common-input comparison of [multiplicity gap §2](multiplicity-gap.md). If the mean error is at most $\epsilon$, the mean restricted matching density is at least $1/2-\epsilon-o(1)$, and the mean missing fraction on $J$ is at most $\epsilon$. The same-group pair errors vanish as in §2 above. Cauchy gives
$$
                        (1/2-\epsilon)^2\le2\epsilon+o(1),
$$
false for $\epsilon=1/32$. This proves the claimed obstruction. There is no assumption of independence between the approximations on different groups.

## 6. Consequences for singular values

Let $B_f(i)=\sum_{j\le i}\sigma_j(f/n)^2$ and use the same notation on other signs. For $r_f,r_h=o(\log v)$ choose the simultaneous covering partition from [multiplicity gap §6](multiplicity-gap.md) with mesh $\eta_n\to0$ sufficiently slowly. It has $K\le (1+2/\eta_n)^{r_f+r_h}=v^{o(1)}$, with $u\ge B_f(r_f)-4\eta_n^2$ and $w\ge B_h(r_h)-4\eta_n^2$. Consequently
$$
 \begin{split}
 r_f,r_h=o(\log\log v)&\quad\Longrightarrow\quad
      \limsup_n [ B_f(r_f)+B_h(r_h)]<2/3,                         \tag{7}\\
 B_f(r_f)+B_h(r_h)\to2/3&\quad\Longrightarrow\quad
  \exists j=v^{o(1)}:\quad B_f(j),B_h(j)\to1 .
 \end{split}
$$
For the first line take $K=(\log v)^{o(1)}$ on a putative saturating subsequence. For the second, apply §5 at each fixed accuracy and take a slow diagonal. By summing the three pairwise bounds, the total over all three signs at ranks $o(\log\log v)$ has upper limit strictly below one.

At saturation on the $o(\log v)$ scales, denote the restored leading matrices of $f,h$ by $D_f,D_h$. In normalized mean square,
$$
                  D_f=2p-1+o_{L^2}(1),\qquad D_h=2q-1+o_{L^2}(1). \tag{8}
$$
Indeed $u,w\to1/3$ by the two overlay inequalities and the lower bounds for the projected group means. Each head energy must also tend to $1/3$. The variance lost on averaging the projected vectors is $o(1)$, and the remaining perpendicular part of the unprojected group means therefore has vanishing energy. Each of these approximations still holds on actual edges by injectivity of each pair projection.

## 7. A simultaneous equality law

If at ranks $o(\log v)$ the sum of all three head energies tends to one, each pair saturates. On a uniform actual edge set
$$
    P_f=(1+D_f(x,s))/2,\quad P_h=(1+D_h(s,z))/2,\quad
    P_g=(1+D_g(x,z))/2.
$$
Every pair has the triangular law of §4 in the limit by (8), using the partition on its own shared axis. Its variances tend to $1/18$ and covariance to $-1/36$, by integration and the $L^2$ approximation by bounded variables. Each mean tends to $2/3$. Consequently
$$
                 P_f+P_h+P_g=2+o_{L^2(E)}(1).                   \tag{9}
$$
The joint limiting law is uniform on the simplex with this sum and coordinates between zero and one. This necessary condition alone does not contradict the angle equations. Neither (7) nor (9) gives a strict upper bound on the density of the partial square.

