# Repeated walks acting on two copies of an input

[PROOF, provisional hand proof] This continues [triangle overlays §7](triangle-overlays.md) and [link matchings §7](link-matchings.md). We give a spectral obstruction for any positive mass of near-extreme ordered pairs, including graphs with no triangles. For triangles under the high first-load assumption we can use a smaller operator restricted to any graph retaining a positive mass of triangles. Its trace at the second power gives the old count. The new estimate uses its number of singular values above a **fixed** small constant and also applies at every fixed higher power. We do not show that the required modes are absent in general.

## 1. Definitions

Work at half density with $N=o(n^3)$ as in [half cap §7](half-cap.md). Let $P_j:A_j\to B_j$ be the matching at $j\in Y$ from $X$ to $Z$ and use the signs $f=2F-1,h=2H-1$. Write $f_k(x)=f(x,k)$, $h_k(z)=h(k,z)$. Norms of vectors use probability measure. The matrix of a partial permutation will act by the ordinary sum, with zero padding, so its operator norm is at most one. Define
$$
      (M_j v)(x)=1_{A_j}(x)v(P_j x),\qquad
      L_J=n^{-1}\sum_{j\in J} M_j^{\otimes2}.
$$
The pair spaces are the full $X^2,Z^2$, including diagonal pairs. For symmetric $0\le D(i,j)\le1$ let
$$
  L_D^Z=n^{-2}\sum_{i,j}D(i,j)(M_i^*M_j)^{\otimes2},
 \qquad
  L_D^X=n^{-2}\sum_{i,j}D(i,j)(M_i M_j^*)^{\otimes2}.
$$
These are self-adjoint contractions, possibly indefinite. In a sum of tensor products the same letters are used on both copies. Write $p_L(\epsilon)$ for the number of singular values of $L$ strictly exceeding $\epsilon$. For a sign matrix $u$ put $T_u(r)=\sum_{d>r}\sigma_d(u/n)^2$, extending by zero after $n$.

**Conclusion A.** Let $J\subseteq Y$. Suppose there are $\Omega(n^2)$ pairs $(j,k)$ with $j\in J$ such that, choosing the sign separately for each pair,
$$
        f_k(x)=\pm h_k(P_j x)
             \quad\text{for all but }o(n)\text{ points of } A_j.    \tag{1}
$$
The tolerance is uniform or can first be made uniform by discarding a negligible mass. For every $r=r_n\to\infty$ with $p_{L_J}(\epsilon)=o(r)$ for each fixed $\epsilon>0$,
$$
                           T_f(r)+T_h(r)=o(1).                     \tag{2}
$$
This is simultaneous on both whole matrices even for a hypothesis restricted to parts of the two label ranges. In particular $p_{L_J}(\epsilon)$ must diverge for some fixed $\epsilon>0$ by the cuts. A family $B$ of near-extreme pairs in (12) of link matchings has (1) on its pairs of positive density, since $w_{jk}+w_{kj}=1/2+o(1)$ in mean.

**Conclusion B.** Suppose $D$ is the adjacency matrix from triangle overlays §1 with $\Omega(n^3)$ ordered triangles. For every $r\to\infty$ with $p_{L_D^Z}(\epsilon)=o(r)$ for each fixed $\epsilon>0$, we have (2). The same holds using just $L_D^X$. The graph can be thinned beforehand in any way preserving positive triangle density.

In fact one fixed spectral threshold suffices in A or B, as specified in §3. Independently of the pair-operator hypothesis, if the selected density has lower limit at least $\alpha>0$, at most $\lfloor 1/\alpha\rfloor$ multiplicative windows of ranks are needed for the spectra up to any fixed positive loss (§8). The finite trace tests in §9 apply to any partial Latin square.

## 2. A finite projection inequality

Take any finite family of partial injections $Q_w$ from an input set to an output set, both of order $n$, written as pullback matrices. Give them nonnegative weights $p_w$ of sum at most one, and let $L=\sum_w p_w Q_w^{\otimes2}$. Let $u_k$ be the input-side functions on the domain of the maps and $v_k$ functions on their range, indexed by $k\in[n]$, all of norm at most one. Assume
$$
              \|\mathbb E_k |u_k\rangle\langle u_k|\|_{\rm op}
                     \le\lambda^2 .
$$
The outer product acts with the probability inner product. Then
$$
   \mathbb E_k \sum_w p_w |\langle u_k,Q_w v_k\rangle|^2
       \le \epsilon+\lambda
           \left(\sum_{\sigma_d(L)>\epsilon}\sigma_d(L)^2\right)^{1/2}
       \le \epsilon+\lambda\sqrt{p_L(\epsilon)}.                  \tag{3}
$$
Indeed expand each square as a pairing of two tensor squares against $L$. Its singular tail has operator norm at most $\epsilon$. The remaining operator pairs against
$\mathbb E_k |u_k^{\otimes2}\rangle\langle v_k^{\otimes2}|$,
whose squared Hilbert-Schmidt norm is
$$
   \mathbb E_{k,k'}\langle u_k,u_{k'}\rangle^2
                          \langle v_k,v_{k'}\rangle^2
       \le \mathbb E_{k,k'}\langle u_k,u_{k'}\rangle^2
       \le \lambda^2.
$$
The last inequality uses trace at most one of the covariance. This proves (3). It also holds with the covariance condition on the other side. One can insert arbitrary weights of absolute value at most one depending on $(w,k)$ in a **first** moment, at the price of taking the square root of (3) by Cauchy. There is no insertion of such weights into the operator used to measure the spectrum.

## 3. A fixed spectral threshold suffices

In A let the selected pair count divided by $n^2$ have lower limit at least $\alpha>0$. In B use the corresponding ordered triangle density with denominator $n^3$. **It suffices to check a single fixed $\epsilon<\alpha/4$ in A, or $\epsilon<\alpha/16$ in B**, with $\epsilon>0$. In B the same argument works if the selected triangles are a sublist of density at least $\alpha$ subject to the column or row transport used below. The operator need only include their label pairs.

Suppose $p_L(\epsilon)=o(r)$. Choose $l\le r$ with $1+p_L(\epsilon)=o(l)$ and
$$
      \sqrt l \max\{\sigma_{l+1}(f/n),\sigma_{l+1}(h/n)\}=o(1).
                                                                    \tag{4}
$$
Indeed use the dyadic interval from $\sqrt{(1+p_L(\epsilon))r}$ to $r$. The sum of $l$ times the two squared next singular values over these dyadic ranks is bounded by an absolute constant by disjoint preceding blocks. Write $D_f,D_h$ for the heads and $R_f,R_h$ for the residuals, all on the original entry scale. Each row or column of each matrix has probability norm at most one by projection on the opposite side. The [projected angle lemma (4)](ramsey/one-product.md) uses just the subcubic regime and (4). It gives, for either residual, squared norm $T_u(l)+o(1)$ in mean absolute error across its rows and separately across its columns. Equivalently its inner product with the original vector on each such fibre is exactly its squared norm and is asymptotically constant in this sense.

### 3.1. Inheritance on the selected rectangles

For fixed $j$ in A take the matrix on $X\times Y$ with columns indexed by $k$, restricted to selected $k$ at that $j$ and rows in $A_j$. Compare $f_k$ with $s_{jk} M_j h_k$ there, where $s_{jk}=\pm1$ is the sign in (1). The difference has normalized squared Frobenius norm $o(1)$ in mean over $j$, using the full denominator $n^2$. The same holds for the two heads. In fact their difference $C$ has rank at most $2l$ after masking, since the sign and probe selection act on columns only. Pair $C$ with the full difference minus the residual difference. With Frobenius norm divided by $n$ we obtain
$$
     \|C\|_2 \le \|\text{full difference}\|_2+
       \sqrt{2l}\left(\sigma_{l+1}(f/n)+\sigma_{l+1}(h/n)\right).
$$
This follows by nuclear/operator duality since restrictions and partial permutations contract the operator norm. Subtract to obtain the residual comparison as well.

For B, at fixed $i,j$ take the domain of $Q=M_i^*M_j$ in $Z$, namely the $P_i x$ for $x\in A_i\cap A_j$. By [triangle overlays (5)](triangle-overlays.md) on the selected probes $k$,
$$
            h_k(P_i x)=-h_k(P_j x)                                \tag{5}
$$
up to negligible total error with denominator $n^4$. The same argument applies to two copies of $h^\top$, now with a single domain restriction and a single column restriction at each $i,j$. Thus (5) holds in squared mean for $R_h$ as well. Swapping the two parts uses $M_i M_j^*$ and $f$.

### 3.2. Energy on partial domains

In A use $u_k=R_f(\cdot,k)$, $v_k=R_h(k,\cdot)$. On the selected pairs the squared norm of $u_k$ restricted to $A_j$ equals $T_f(l)/2+o(1)$ in mean absolute error. To see this replace $u_k^2$ by $u_k f_k$ in any average against a bounded weight of $j,k$ and $1_{A_j}$. At fixed $j$ the weighted head has rank at most $l$ and norm at most one. Testing it against $R_f$ costs at most $\sqrt l\,\sigma_{l+1}(f/n)=o(1)$. Now remove $F(x,j)$ at factor $1/2$ by the cut estimate at each fixed $k$, using the bounded probability $L^2$ norm of $u_k f_k$ and vanishing operator norm of $f/n$. Use the projected angle lemma. The sign of any deviation can be included in the weight so this proves the absolute-mean assertion. Likewise the norm squared of the restricted $v_k$ on $B_j$ is $T_h(l)/2+o(1)$.

The residual comparison in §3.1 implies equality of the last two norms up to mean errors. In particular
$$
                       T_f(l)=T_h(l)+o(1).                         \tag{6}
$$
This identity holds at **any** common separated rank (4) under A, without a bound on $p_L$. We also have
$|\langle u_k,M_jv_k\rangle|=T_f(l)/2+o(1)$ on the selected pairs in the same sense.

In B use $u_k=v_k=R_h(k,\cdot)$. The corresponding domain norm squared is $T_h(l)/4+o(1)$ in mean absolute error over the selected triples. Indeed the replacement of the square by $u_k h_k$ works with the restricted row set $\{P_i x:x\in A_i\cap A_j\}$ at fixed $i,j$. Remove the $F(x,j)$ mask at fixed $i,k$ by cut, reindex by $P_i x$, then remove $H(i,t)$ at fixed $j,k$, again by cut. The probe norm on each restricted matching is bounded by one throughout. Thus
$|\langle u_k,Qv_k\rangle|=T_h(l)/4+o(1)$ there.

### 3.3. Completing the comparison

Use (3) with the specified letters or letter pairs and weights $1/n$ or $D(i,j)/n^2$. The covariance bound has $\lambda=\sigma_{l+1}(f/n)$ or $\sigma_{l+1}(h/n)$ as appropriate. The singular head costs at most $\lambda\sqrt{p_L(\epsilon)}=o(1)$. In the proof of (3) keep the factor
$\mathbb E_k\|u_k\|_2^2\|v_k\|_2^2$ on the $\epsilon$ term. It equals $T^2+o(1)$ by row and column spread and (6), with $T=T_f(l)$ in A or $T=T_h(l)$ in B. Keeping only the selected pairs or triples on the nonnegative left side gives
$$
       (\alpha/4)T^2\le\epsilon T^2+o(1)
       \quad\text{or}\quad
       (\alpha/16)T^2\le\epsilon T^2+o(1)
$$
respectively. This proves the claims by monotonicity of the tail. For B with the other orientation interchange $X,Z$. Bounded $p_L(\epsilon)$ on a subsequence is impossible, since the cuts allow $r$ diverging so slowly that the corresponding head still has vanishing energy.

## 4. Simultaneous transfer also in B

On any selected triangle $i,j,k$ the product identity of triangle overlays gives
$$
          f_k(x)=-f_j(x)h_j(P_i x)\,h_k(P_i x)
                    \quad (x\in A_i)                              \tag{7}
$$
apart from $o(n^4)$ errors in the whole family. This holds on the **whole** matching at $i$, not just on $A_i\cap A_j$. At fixed $i,j$ the sign multiplying $h_k$ is a row sign independent of $k$, and the selected $k$'s form a column restriction. Thus (7) survives any common separated singular cutoff in normalized squared mean by the argument of §3.1. In §3.2 remove $F(x,i)$ or $H(i,t)$ at fixed $j,k$ after reindexing if necessary. Consequently (6) holds in B as well. If a tail is small at a rank $r\gg1+p_{L_D^Z}(\epsilon)$ via §3, the same cutoff $l\le r$ works for the other tail. Either paired operator suffices for both signs in B.

The following common formulation will be useful. Take **any fixed finite list** of common separated cutoffs, including the zero and full heads if desired. Let $a_{bk}(x),b_{bk}(t)$ denote the $k$-th columns of the successive differences of the heads of $f,h^\top$, respectively, for the bands indexed by $b$. For each $k$ the different bands in either part are pairwise orthogonal. Their squared norms are $\mu_b+o_{L^1(k)}(1)$, where $\mu_b$ is the band energy of $f$, possibly depending on $n$. The corresponding $h$ energy differs by $o(1)$.

In both A and B there is a relation $I\subseteq Y\times Y$ on pairs $(i,k)$, of density at least $\alpha-o(1)$ (or any fixed positive lower bound smaller than the selected density), such that
$$
  n^{-3}\sum_{(i,k)\in I}\sum_{x\in A_i}
        |a_{bk}(x)-s_{ik}(x)b_{bk}(P_i x)|^2=o(1)
                              \quad\text{for every }b .            \tag{8}
$$
Here $s_{ik}(x)=f_k(x)h_k(P_i x)$ can be used in both cases. In A, $I$ is the selected family with the label of the edge first, and one can equally use its prescribed constant signs. In B, initially average the squared errors over the $j$ witnessing each pair in (7). The row signs in (7) agree with $s_{ik}(x)$ except at the original sign errors. To avoid any bounded-entry assumption, first keep the row signs in (7) when applying §3.1. To justify changing them we prove uniform integrability on the sampled incidences below. Alternatively choose one $j$ minimizing the sum of errors over the finite list of bands and the original signs, and keep $s_{ik}(x)=-f_j(x)h_j(P_i x)$ throughout (8). This alternative requires no change of row signs and suffices for §5. In forming $I$ discard pairs with fewer than $\gamma_n n$ witnesses for a sufficiently slowly vanishing $\gamma_n$. The deleted triple mass is at most $\gamma_n$, and the selected mean errors are bounded by the triple errors divided by $\gamma_n$. The analogous selection in A needs no witness. These selections may depend on the specified cutoffs.

## 5. A bound on the number of separated energy bands

Suppose along a subsequence that $q$ of the above bands have energies bounded below by positive constants. Then
$$
                      q\le 2/\alpha.                               \tag{9}
$$
More precisely, for $d_k=n^{-1}|\{i:(i,k)\in I\}|$ the excess $(d_k-2/q)_+$ vanishes in $L^1(k)$. This latter assertion only needs (8) with arbitrary signs common to the bands and the norm and orthogonality conclusions above.

For fixed $k$ use the operator
$$
       C_k=n^{-1}\sum_{i:(i,k)\in I}\operatorname{diag}(s_{ik})M_i .
$$
Its unnormalized matrix entries have modulus zero or $1/n$ since the matchings have disjoint support. In particular
$$
          \|C_k\|_{\rm HS}^2=n^{-2}\sum_{i:(i,k)\in I}|A_i|
                            =d_k/2+o(1)                             \tag{10}
$$
uniformly in $k$ by the degree error. The input and output degrees of its absolute value have root mean square deviation $o(1)$ from $d_k/2$, uniformly in $k$, by the operator bounds on $f/n,h/n$.

For each selected band,
$$
              \langle a_{bk},C_k b_{bk}\rangle
                         =(d_k/2)\mu_b+o_{L^1(k)}(1).              \tag{11}
$$
Indeed replace the signed second factor by the first on the edges using (8) and Cauchy. To remove the resulting domain mask from $a_{bk}^2$, at fixed $i$ and with any column weights as in §3.2 replace the square by $a_{bk} f_k$. This costs $o(1)$. Explicitly pair the discarded head below the band against the band using the rank at the lower cutoff and the operator bound on the band. Pair the discarded tail above the band against the band using the upper cutoff and the tail operator bound. Here “below” and “above” refer to increasing singular **indices**. Both errors vanish by (4) and the masked matrices have the same rank bounds. Now the cut of $F$ at each $k$ suffices as before, and unmasked orthogonality gives (11).

After dividing by the two vector norms in (11), we have $q$ pairings equal to $d_k/2+o(1)$ in mean outside negligible exceptions. For typical $k$ both families are orthonormal. Their corresponding rank-one operators are orthonormal in Hilbert-Schmidt norm, so (10) and Bessel give $q d_k^2/4\le d_k/2+o(1)$ in mean positive excess. This proves (9).

## 6. Changing signs and a finite support consequence

The possible concentration of band entries on small sets requires care. For every set $R$ of pairs $(x,k)$, (8) with the original selected signs gives
$$
     \mathbb E_{x,k} 1_R D_k(x)a_{bk}(x)^2
            \le 2 |R|/n^2 + o(1),\qquad
             D_k(x)=n^{-1}\sum_{i:(i,k)\in I}F(x,i).              \tag{12}
$$
In fact replace the square using $(a_{bk}-s_{ik} b_{bk})^2$ and $b_{bk}^2$ with coefficients two. The error is negligible. At fixed $x,k$ all the $P_i x$ are different and $\|b_{bk}\|_2\le1$. This proves (12), also with the other part exchanged. Taking $R=\{|a_{bk}|>M\}$ gives an upper bound $2/M^2+o(1)$ on the sampled tail. Thus a change on $o(n^3)$ incidences costs $o(1)$ in (8), as asserted.

For each fixed $c>0$ the unweighted band entries on $d_k\ge c$ have the following stronger property:
$$
       \mathbb E_{x,k}1_{\{d_k\ge c\}} (|a_{bk}(x)|-4/c)_+^2=o(1).
                                                                    \tag{13}
$$
Indeed $D_k$ has vanishing $L^2$ deviation from $d_k/2$ uniformly in $k$. On $D_k>d_k/2+\eta$ the weighted integral in (12) is negligible for each fixed $\eta>0$. Hence $\mathbb E_{x,k} (D_k-d_k/2)_+ a_{bk}^2=o(1)$, by sending $\eta$ to zero. The same holds for the negative part by the domain-mask calculation in (11) and the band norms. Thus the region $D_k<c/4$ at $d_k\ge c$ carries negligible unweighted energy. On its complement use
$\mathbb E_k\|C_k b_{bk}-D_k a_{bk}\|_2^2=o(1)$ by (8) and Jensen. Each entry of $C_k b_{bk}$ is at most one by the entry bound and the column norm. This proves (13), with the dual statement for $b_{bk}$.

There is also a joint finite support assertion. Include the full signs and form
$$
       A_k(x)=(f_k(x)a_{bk}(x))_b,\qquad
       B_k(t)=(h_k(t)b_{bk}(t))_b .
$$
For typical $k$ with $d_k\ge c$, apart from $o(n)$ points on either side these two vectors lie within $o(1)$ of a **common list of at most $\lfloor 2/c\rfloor$ values** depending on $k$. Indeed (8) after the change of signs gives equality up to $o(1)$ in Euclidean distance on all but $o(n^2)$ incidences for typical $k$, since the list of bands is finite. Typical rows have at least $(c/2-o(1))n$ good neighbours by the cut degree bound. Take a maximal family of these row vectors pairwise more than twice the vanishing tolerance apart. Their good neighbourhoods are disjoint, giving the stated bound after integer rounding. Typical symbol vertices have a good neighbour among the typical rows as well. This gives distance at most three times the tolerance there. By (13) the approximation also works in averaged squared norm with bounded centres on the retained $k$'s (choose representatives among the points satisfying the bounds up to one). The centres are not asserted to agree for different $k$.

## 7. A single finite law and the stronger bound

Pass to a subsequence on which the band energies converge, still writing $\mu_b$ for their limits. With the vectors $A_k(x),B_k(t)$ of §6, there is a further subsequence and a **single probability measure** $\pi$ on the finite-dimensional value space such that

* both empirical laws tend to $\pi$, including convergence of second moments,
* the same convergence holds in probability on individual rows and individual columns of the two arrays,
* each atom has mass at least $\alpha$ and the measure is purely atomic.

Consequently, if $q$ of the bands have positive limiting energies, then
$$
                          q\le |\operatorname{supp}\pi|
                                 \le \lfloor1/\alpha\rfloor .       \tag{14}
$$
This strengthens (9). The list here includes all selected bands, with no bound assumed on the ratios of their energies. All estimates are for a fixed finite number of bands.

### 7.1. Spreading the laws

Let $\Phi$ be bounded and Lipschitz. Each coordinate of $A$ is invariant in mean absolute error under the matched transposition at $t$ on $X\times Y$. Indeed the projected angle proof of [one product §2](ramsey/one-product.md) applies to either endpoint of the band. Subtract the two invariances there for the products of the full sign and the head. Thus $Z(x,k)=\Phi(A_k(x))$ is invariant in the same sense. For clarity write $N_t$ for the partial map $x\mapsto k$ at $t$. Test invariance by a row weight $|\phi|\le1$. The original weight on the cell $(x,k)$ is $\phi(x)\mathbb E_tG(x,t)H(k,t)$, while the transposed weight is
$$
             \mathbb E_tG(x,t)H(k,t)\phi(N_t^{-1}k).
$$
The former equals $\phi(x)/4$ up to vanishing $L^1(x,k)$, the latter $\mathbb E\phi/4$ with the same error. For the latter remove $G$ at fixed $k$ by cut, then reindex $t$ to obtain $\tfrac12\mathbb E_y F(y,k)\phi(y)$ and use cut again. The errors are uniform in $\phi$. Hence
$$
   \mathbb E_x\left|\mathbb E_k Z(x,k)-\mathbb E_{y,l}Z(y,l)\right|=o(1).
$$
The column version follows by interchanging the matched parts. The same proof applies to $B$ with the third part as pivot. Multiplying $Z$ by the original sign instead gives anti-invariance, so its full mean and the $L^1$ norms of its row and column means tend to zero. In particular the original sign is asymptotically fair conditional on each atom below.

The full laws are tight by the vector norm bounds. Along a common weakly convergent subsequence the conditional laws on both axes thus converge weakly in probability to the respective full laws. One may use a countable convergence-determining set of tests, or finite nets on compact sets followed by the second moment bound. Fix $0<c<\alpha$. A positive fraction of $k$ have $d_k\ge c$. Choose one such typical $k$ for each $n$ on which the conditional laws converge, the band norms have their predicted limits, the good-edge conclusion of §6 holds and (13) has vanishing conditional error on both sides. By §6 the two laws there concentrate on a common bounded list of at most $\lfloor 2/c\rfloor$ points. Extract limiting list values and merge coincident ones. The mass at each limiting point is equal on both sides. Indeed the typical degrees are $d_k/2+o(1)$ on both sides in $L^1$, and all but $o(n^2)$ incidences have the same nearest limiting value on both ends. Count incidences from either side, using $d_k\ge c$. This proves that the two full laws have a common finite limit $\pi$.

On those chosen $k$ the bound (13) precludes loss of second moments. Thus
$$
     \int v_bv_{b'}\,d\pi(v)=1_{\{b=b'\}}\mu_b,\qquad
     \int v_b\,d\pi(v)=\mu_b .                                     \tag{15}
$$
These are exactly the limiting identities from orthogonal projection. For either full law its total second moment already tends to the sum of the $\mu_b$, hence there is no loss there either. In particular the squared distance to the finite limiting support has expectation $o(1)$ globally, by truncation. This also upgrades the conditional convergence in probability to include second moments by Markov's inequality. If the bands partition all indices then $\sum_b v_b=1$ on this support.

### 7.2. Counting edges between the atoms

Assign each vector to the nearest point of the limiting support, breaking ties in a fixed order. For an atom of mass $p>0$ denote its two sets at probe $k$ by $X_k,Z_k$. Their relative sizes are both $p+o_{L^1(k)}(1)$. By (8) with the actual signs, the number of selected incidences between different atoms is $o(n^3)$, since the finite list has positive separation when it has more than one point. At probe $k$ the normalized number of selected incidences starting in $X_k$ equals $pd_k/2+o_{L^1(k)}(1)$ by the uniform degree estimate of §5. They are distinct $XZ$ pairs by the Latin property. The total available between $X_k,Z_k$ is only $p^2/2+o_{L^1(k)}(1)$ in the same units, by cut of $G$. Consequently
$$
                            \mathbb E_k(d_k-p)_+=o(1).
$$
This gives $p\ge\alpha$ for every atom. The diagonal second moment matrix in (15) has rank $q$, proving (14). The use of $G$ here is essential to the factor of two over the disjoint neighbourhood estimate.

In A there is also a signed version. Let $d_k^\pm$ be the two degrees split by the prescribed sign in (1). From the positive half of $X_k$ the corresponding incidences must go to the prescribed half of $Z_k$. These sets have relative sizes $p/2+o_{L^1(k)}(1)$ by §7.1. Applying the same cuts to each label set gives
$\mathbb E_k(d_k^\pm-p/2)_+=o(1)$.
Thus the bound on each atom may be raised to twice either limiting mean signed degree. No such fixed sign was assumed in B.

The nearest-atom marks on the two whole arrays are asymptotically invariant under their respective transpositions, by §7.1 and positive separation. They are compatible finite colours in [compact colours §8](compact-colours.md), allowing the original sign on each atom to be tested even against arbitrary rectangles. This does not imply the atom marks themselves are constant.

## 8. Multiplicative windows for the singular ranks

Let $q_0=\lfloor1/\alpha\rfloor$. For each $\eta>0$ there is $C<\infty$ such that, for all sufficiently large $n$, at most $q_0$ intervals of rank indices $[a,Ca]$ capture all but $\eta$ of the **combined** squared singular mass of $f/n,h/n$. The endpoints $a$ may depend on $n$. There is no uniform bound on the overall ratio of the first and last endpoints.

Otherwise take $C\to\infty$ along a contrary sequence. Give index $i$ weight $\sigma_i(f/n)^2+\sigma_i(h/n)^2$. Take $\delta=\eta/(2(q_0+1))$. Starting at the first unprocessed index, let $a$ be the first index at which the accumulated weight since that start reaches $\delta$. Skip to the first index strictly beyond $Ca$ and repeat. If the procedure cannot choose $q_0+1$ starts $a$, the chosen intervals leave at most $(q_0+1)\delta$ outside their union, a contradiction. For each of the first $q_0$ intervals choose a common separated cutoff inside it by the dyadic argument of §3. These cutoffs, preceded by zero and followed by $n$, leave at least $\delta$ combined weight in each of $q_0+1$ successive bands. By (6) and §4 both signs have positive limiting energy in each band on a subsequence. This contradicts (14).

One can also take multiplicative windows for the singular values themselves. In a rank interval $[a,Ca]$ the singular values are at most $1/\sqrt a$, and those smaller than $1/(R\sqrt a)$ have total squared mass at most $2C/R^2$ for the two signs. First decrease the uncovered tolerance and then take $R$ large. This does not identify any one scale. In particular a single band containing essentially all the energy is still possible.

## 9. Longer repeated walks and a fourth moment test

For a fixed word $w$ in the labels let $c(w)$ count starting points on the indicated side giving a fully defined closed walk, alternating $P_j$ and $P_j^{-1}$. These are ordinary walks. Backtracking, repeated labels and repeated vertices are allowed. For each fixed $m\ge1$ put
$$
      R_m(L)=\operatorname{tr}[(L^*L)^m].
$$
In the units of §1, without normalizing the trace,
$$
\begin{aligned}
 R_m(L_J)&=n^{-2m}\sum_{w\in J^{2m}} c(w)^2,\\
 R_m(L_D^Z)&=n^{-4m}\sum_{w\in Y^{4m}}
          \left(\prod_{a=1}^{2m}D(w_{2a-1},w_{2a})\right)c(w)^2 .
\end{aligned}                                                       \tag{16}
$$
In both lines start on $Z$ with an inverse step. For $L_D^X$ start on $X$ with a forward step. Indeed expand the trace, using self-adjointness in the second line. In each term the two copies use identical letters, and the trace of the tensor square is the square of the one-copy trace. For instance the first line at $m=2$ counts repeated ordered Latin rectangles with all four labels in $J$, including degeneracies. In the second line at $m=1$ the two opposite label pairs must belong to $D$ when $D$ is a graph. Thus $p_L(\epsilon)\le\epsilon^{-2m}R_m(L)$. Bounded $R_m$ at even one fixed $m$ excludes the corresponding conclusion's hypothesis. Smaller trace at longer length can be used in (2) in place of the old rectangle count.

There is a direct finite estimate even without any near-extreme set or angle hypothesis. For the notation of (3) define
$$
 P=\mathbb E_k\sum_w p_w|\langle u_k,Q_w v_k\rangle|^2,\qquad
 L_u=\mathbb E_{k,k'}\langle u_k,u_{k'}\rangle^4
$$
and similarly $L_v$. Then
$$
                   P^{2m}\le R_m(L)\sqrt{L_uL_v}.                 \tag{17}
$$
In fact let $U_k=u_k^{\otimes2}$ and $V_k=v_k^{\otimes2}$. Apply the singular value decomposition and Cauchy to bound $P$ by the geometric mean of $\mathbb E_k\langle U_k,|L^*|U_k\rangle$ and $\mathbb E_k\langle V_k,|L|V_k\rangle$. Raise the first to $m$ and use convexity, including the missing mass at zero as $\|U_k\|\le1$. This gives at most
$$
 \operatorname{tr}\left(|L^*|^m\mathbb E_k|U_k\rangle\langle U_k|\right)
              \le \sqrt{R_m(L)L_u}.
$$
The second bound uses $L_v$. This proves (17).

In particular for $J=Y$, $u_k=f_k$, $v_k=h_k$ this $P$ equals one quarter of the mean square of $2\mathbb E_x F(x,j) f_k(x) h_k(P_j x)$ over ordered pairs $j,k$. The two fourth moments vanish under cut discrepancy, since each is bounded by the mean square of the same correlations and hence by the squared normalized operator norm of the sign. Thus positive bias energy alone forces diverging normalized squared repetitions at every fixed even length. When both fourth moments are $O(1/n)$ the repeated walk count is $\Omega_m(n^{2m+1})$ in the first line of (16) for any fixed positive lower bound on $P$. The constant may decay with $m$. Neither trace assertion makes independent labels into the labels of an actual closed walk.

[DATA] [check_codex_pair_walk_spectrum.py](code/check_codex_pair_walk_spectrum.py) checked (16) and (17) together in 47,897 cases on 11,837 hosts, including all partial Latin squares up to order three. The two counts used ordered-pair matrices and independent enumeration of single-vertex walks. There were 45,813 nonzero closure tests and 45,741 nonzero fourth moment tests. Repetition and diagonal terms were included.

**Continuation.** [Band quotient](band-quotient.md) uses symmetry to turn the finite law into an equal-size block partition and restricts to one multiplicative scale. [Crossed spectrum](ramsey/crossed-spectrum.md) of the parallel thread uses the absence of abundant grids to make the sublinear rank conclusion unconditional under A or B, even when the ordinary repeated-walk trace estimate alone is weak.
