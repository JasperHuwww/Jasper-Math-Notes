# A second positive eigenvalue test on a single closed mask

[PROOF, provisional hand proof] This removes the three-unary discrepancy and the lower cut bound on tags from the local spectral test in [invariant tags §6](invariant-tags.md). It works on an arbitrary partial Latin host. The matched arms used to define the operator may themselves be restricted. All bounds below use the original part size. There is no lower bound on an individual matching domain.

## 1. Local statement

On three parts of size $n$ choose the orientation and a partial Latin table with matchings $M_s:D_s\to I_s$. We may take any subtable of the original host here. On $D_s\times I_s$ put $T_s(x,y)=(M_s^{-1}y,M_s x)$ and extend the pullback by zero. Use uniform probability on all parts and all ordered tuples, allowing repetitions. For a cell function $f$ write $f_s=T_s f$ and let $h_f$ be the product of $f$ on the four corners of an ordered rectangle. On rectangles, the simultaneous move sends rows $(x,x')$ and columns $(y,y')$ to rows $(M_s^{-1}y,M_s^{-1}y')$ and columns $(M_s x,M_s x')$. Write $W$ for its mean pullback, including the zero convention. It is self-adjoint and contractive, and commutes with the projection onto functions symmetric separately in the rows and columns.

Let $A$ be a Boolean mask of the full board, allowed to contain holes. Define
$$
 \zeta=\mathbb E_{s,x,y} 1_{D_s\times I_s}(x,y)|A(x,y)-A_s(x,y)|.
$$
The sector consists of rectangles with $h_A=1$. Let $\lambda$ be the second largest positive eigenvalue, padded by zero, of $W$ compressed to separately symmetric functions supported on this sector. Before compression use $1_{\mathcal V} W1_{\mathcal V}$, with $\nu=\Pr(\mathcal V^c)$ on rectangles. The natural choice retains distinct rows and distinct columns, so $\nu\le2/n$. Other deletions of vanishing mass are allowed. The estimates also hold without deletion, but then even the full mask of a dense table necessarily has two positive modes. The double-repeat sector and the no-repeat sector are disjoint and invariant. Testing their normalized indicators gives respectively $\mathbb E_s d_s^2$ and $\mathbb E_s (|D_s|(|D_s|-1)/(n(n-1)))^2$.

**Theorem.** If $\zeta+\lambda+\nu=o(1)$, every subset $F$ of at least $\kappa n^2$ occupied cells inside $A$, for fixed $\kappa>0$, gives $\Omega_\kappa(n^3)$ ordered four-edge configurations at this pivot on **exactly seven vertices**. The estimates in §§2–4 give finite sufficient conditions. One may cover the occupied cells, up to $o(n^2)$ exceptions, by boundedly many such tests with different masks, subtables and pivot choices. An occupied cell is covered only when retained in the corresponding subtable and mask. The masks need not be disjoint.

In particular for a closed mask in the sense of [closed masks §1](closed-mask-inverse.md), use just the host triples inside the mask as the subtable. Closure gives $\zeta=0$ there. For invariant tags one can instead use the entire host in every test. These choices give different matrices.

## 2. A two-dimensional comparison

For real $|k|\le A$ put $u=\|k\|_{\rm cut}$, the maximum absolute rectangle sum divided by $n^2$. Then
$$
 0\le L(k,k)=\langle h_k,W h_k\rangle
 \ \le\ 2\lambda+4u+4\zeta+4\nu.                         \tag{1}
$$
In fact $L(k,k)=\mathbb E_s\|k k_s\|_\square^4$, the mean real rectangular fourth power, by expanding the four corners. Also $\langle h_A,W h_A\rangle\ge L(k,k)$ by entrywise domination. For the off-diagonal entry replace $h_{A_s}$ on a defined move by $h_A$ at mean cost at most $4\zeta$. As $h_k h_A=h_k$, the remaining expression is the mean of $h_k$ restricted to two rows in $D_s$ and two columns in $I_s$. Fix one row and one column, leaving a cut test of $k$ of cost at most $4u$. Each of these three matrix entries changes by at most $2\nu$ under the optional restriction, by bounded functions and subprobability marginals.

Take a Euclidean unit pair of coefficients making the linear combination of $h_A,h_k$ orthogonal to a top positive eigenvector of the compressed operator, with no constraint if none exists. The combination has squared norm at most two, and quadratic form at most $2\lambda$. Its quadratic form is at least $L(k,k)-2\nu-(4u+4\zeta+2\nu)$, even if the combination vanishes. This proves (1). In particular $h_A$ need not be an approximate eigenvector.

Use
$$
 N(f,G,g)=\mathbb E_{s,x,z}1_{D_s}(x)1_{D_s}(z)
 G(x,M_s x)G(z,M_s z) f(x,M_s z)g(z,M_s x).
$$
For real $|G|\le1$, two Cauchy inequalities at each $s$ followed by Jensen give
$$
                 |N(k,G,k)|^4\le L(k,k).                 \tag{2}
$$
Indeed, the two matched weights test $k k_s$ by a row factor and a column factor. Only a quadratic diagonal estimate is needed below.

## 3. One row partition for both densities

Identify $F$ with its indicator, so $F\le A$. Set $\tau=\kappa/4$, $\delta=\tau^5/16$. For a row partition and a part $X$ put
$$
  q_X(y)=\mathbb E_{x\in X} A(x,y),\quad
  p_X(y)=\mathbb E_{x\in X} F(x,y)/q_X(y),
$$
using zero at a zero denominator. Write $q(x,y)=q_X(y)$ and $P(x,y)=A(x,y)p_X(y)$ on that part. These are projections onto the row part and exact column, with the additional bit $A$ for the second projection.

For any positive decreasing $\epsilon(m)$ there are nested row partitions with coarse size $m\le M(\kappa,\epsilon)$ and fine projections $q',P'$ such that
$$
 \|F-P'\|_{\rm cut},\ \|A-q'\|_{\rm cut}\le\epsilon(m),
 \qquad \|P-P'\|_1+\|q-q'\|_1\le\delta\tau.                \tag{3}
$$
For a stage starting at size $m$, split by a witnessing row set until both cut tests pass. Each split raises the sum of squared projection norms by at least $\epsilon(m)^2$, since the witnessing rectangle becomes measurable. This costs at most $\lceil 2/\epsilon(m)^2\rceil$ doublings in that stage. A stage failing the last bound raises the same sum by more than $(\delta\tau)^2/2$. Start at one part and allow $\lfloor4/(\delta\tau)^2\rfloor+1$ stages. The resulting size bound is independent of the host.

Choose a coarse part $X$ of mass $a\ge\tau/m$, with mean $F$ at least $2\tau$ and
$$
       \mathbb E 1_X (|P-P'|+|q-q'|)\le\delta a .
$$
Indeed the three exclusions cost respectively strictly less than $\tau$, at most $2\tau$ and at most $\tau$ of marked mass. Retain as matched test $G$ just the cells of $F$ in rows $X$ and columns with $p_X q_X\ge\tau$. This leaves mean at least $\tau a$, so $B=N(1,G,1)\ge\tau^2 a^2$ by Jensen over the pivots.

## 4. Counting and removing the equal labels

Both crossed cells lie in rows $X$ and in retained columns, so each has $p_X,q_X\ge\tau$ there. In a sum against the two $G$ factors, either crossed position has marginal bounded by $a$ times uniform on the board. Indeed at a specified crossed position there are at most $an$ choices of the other row, each determining the pivot. Thus
$$
\begin{aligned}
 N(P,G,P)&\ge \tau^2 ( N(A,G,1)-\zeta )\\
          &\ge \tau^2(\tau B-\epsilon(m)-\delta a^2-\zeta).
\end{aligned}                                                    \tag{4}
$$
For the last inequality use $A-q'$ against the matched rectangle for each $s$ and then replace $q'$ by $q$. The first inequality uses the agreement of the two crossed mask bits.

Set $Z=F-P'$. For $N(Z,G,P)$, replace the moved mask by the initial one at cost $\zeta$. It absorbs into $Z$. Since both rows are in the same part, the remaining $p_X(M_s x)$ is a unary test at fixed pivot. Thus $|N(Z,G,P)|\le 4\epsilon(m)+\zeta$. By (3) and the marginal bound, substituting $P+Z$ for $F$ on the two crosses costs at most $3\delta a^2$, using $|P+Z|\le2$. Now (1)–(4) give
$$
 N(F,G,F)\ \ge\ (\tau^5-4\delta)a^2-9\epsilon(m)-3\zeta
             -(2\lambda+4\epsilon(m)+4\zeta+4\nu)^{1/4}.       \tag{5}
$$
Choose $\epsilon(m)>0$ with $9\epsilon(m)+(4\epsilon(m))^{1/4}\le(\tau^5/4)(\tau/m)^2$. This gives a positive uniform lower bound apart from the host errors.

Finally multiply $F$ by independent fair signs on the actual labels, giving $k$. The expected value of $N(k,G,k)$ is the mass of equal crossed labels, including all trivial pairs. The expected rectangular fourth power of $k$ is at most $4/n$, since an axis repetition or a diagonal label coincidence is necessary, and at most one label occurrence is possible on any row or column. Therefore $\mathbb E\|k\|_{\rm cut}\le (4/n)^{1/4}$. By (1)–(2) the equal-label mass is at most
$$
       (2\lambda+4(4/n)^{1/4}+4\zeta+4\nu)^{1/4}.               \tag{6}
$$
With unequal crossed labels the two rows, two columns and three labels give seven distinct vertices. Passing to unordered four-sets costs only a bounded factor. This proves the theorem.

## 5. A square estimate for two different inputs

A useful consequence of the same min-max argument avoids the random sign polarization in [invariant tags §6](invariant-tags.md) when working with a positive eigenvalue test. Let $B(u,v)=\langle u,Wv\rangle$ and $a_0=B(h_A,h_A)>0$. For any separately symmetric real $|h|\le h_A$,
$$
 B(h,h)\ \le\ 2e+2 B(h,h_A)^2/a_0,\qquad e=\lambda+2\nu ,
 \qquad 2e\le a_0/2.                                           \tag{7}
$$
Indeed subtract $t h_A$ to be perpendicular to a top positive eigenvector after compression. Such a choice exists because $a_0-2\nu>\lambda$ gives a nonzero projection of $h_A$. The resulting form before the optional restriction is at most $e(1+|t|)^2$. Move the square term to the right and optimize the resulting quadratic, using $a_0-2e\ge a_0/2$.

For $|k|,|l|\le A$ use $h=(h_k+h_l)/2$. All three entries $L(k,k), L(k,l), L(l,l)$ are nonnegative by the rectangular fourth powers. Write $b(k)=\|k\|_\square^4$ and let $\|k\|_{\rm op}$ be the matrix operator norm in probability normalization. We obtain
$$
 L(k,l)\le 4e+\frac4{a_0}
           \left(\frac{b(k)+b(l)}2+4\zeta\right)^2 .             \tag{8}
$$
Here $|B(h_k,h_A)|\le b(k)+4\zeta$ as in §2, because a row and column restriction cannot increase the fourth Schatten norm. For example, restricting columns decreases the row Gram in positive semidefinite order and hence decreases the trace of its square. Use the other Gram for restricting rows.

In particular, for the full mask $A=1$ write $\beta$ for the host density and $d_s=|D_s|/n$, so $a_0=\mathbb E_s d_s^4\ge\beta^4$. Put $l=k_s$ for each $s$ and average (8). Then
$$
 \|Wh_k\|_2^2=\mathbb E_s L(k,k_s)
       \le 4e+4 b(k)^2/a_0.                                     \tag{9}
$$
The identity follows from $h_{k_s}=T_s^{\otimes 2}h_k$ with the zero convention. The comparison uses only restrictions, permutations and transposition. For a general mask with $a_0$ bounded below, truncate $k_s$ to $A k_s$ before applying (8). The mean $L^1$ error is at most $\zeta$, so both the mixed fourth power and $b(k_s)$ change by at most $4\zeta$ on average, by telescoping. This gives the analogue of (9) with an additional $O_{a_0}(\zeta)$ error. If $a_0$ tends to zero, $|Wh_k|\le Wh_A$ and $\|Wh_A\|_2^2\le a_0+4\zeta$ by boundedness and agreement on defined moves.

These estimates concern real inputs. The diagonal replacement bound for one real cross follows as in [Theorem Q, Lemma 2](theorem-Q.md). For completeness, if the other cross and matched tests are unit bounded, Cauchy on the starting cell kills the other cross. For each pair $s,t$ the remaining weights are unary in the two coordinates, testing $k_s k_t$. The eighth power of the original average is thus at most $\mathbb E_{s,t} b(k_s k_t)=\|Wh_k\|_2^2$. This works on partial matching domains. In the full-mask case, for $\beta$ bounded below the single-cross error is
$$
                  O_\beta(e^{1/8}+\|k\|_{\rm op}^{1/2})           \tag{10}
$$
by $b(k)\le\|k\|_{\rm op}^2\|k\|_2^2$.

## 6. The global positive eigenvalue test forces a weighted product law

Take $A=1$ throughout the rest of the note. Assume $\beta\ge\beta_0>0$ and $e\to0$. Use the following three densities of probability measures with respect to the uniform laws, retaining zero-degree vertices:
$$
 r(x)=\frac{\mathbb E_s d_s^3 1_{D_s}(x)}{a_0},\qquad
 c(y)=\frac{\mathbb E_s d_s^3 1_{I_s}(y)}{a_0},\qquad
 t(s)=d_s/\beta .
$$
For real $|f|,|g|\le1$ let $C_s(f,g)=\mathbb E_x1_{D_s}(x) f(x)g(M_s x)$. Then
$$
 \mathbb E_s |C_s(f,g)-d_s\,\mathbb E(rf)\,\mathbb E(cg)|
                     \ll_{\beta_0} e^{1/4}.                    \tag{11}
$$
In particular this implies the three-unary product estimate with these weights. The first two weights differ in $L^1$ from the normalized ordinary degrees by $O_{\beta_0}(e^{1/4})$, on taking a constant opposite test. For a full table all weights equal one.

To prove (11), first take $\mathbb E(rf)=0$. On rectangles let $U_f=(f(x)+f(x'))/2$, $R_f=f(x)f(x')$, and $J_g=g(y)g(y')$. Conditional on a defined move the two rows and two columns are independent uniform on their respective domains for fixed $s$. Thus
$$
 B(U_f,1)=0,\qquad
 B(U_f,U_f)=B(R_f,1)=\mathbb E_s d_s^2 C_s(f,1)^2\le 2e
$$
by (7). For $\mathbb E(cg)=0$ the analogous column argument gives $B(J_g,1)\le2e$. The two diagonal entries $B(R_f,R_f)$ and $B(J_g,J_g)$ are averages of fourth powers of $C_s(f,1)$ and $C_s(1,g)$ respectively. The mixed entry is
$$
       B(R_f,J_g)=\mathbb E_s d_s^2 C_s(f,g)^2 .
$$
Apply (7) to $(R_f+J_g)/2$ for the two centred tests. Nonnegativity of the diagonal entries gives $B(R_f,J_g)=O_{\beta_0}(e)$. Since $|C_s(f,g)|\le d_s$, this controls the fourth moment of $C_s(f,g)$. The one-sided terms have the same control. Now centre arbitrary $f,g$ and rescale to unit bounds. This proves (11).

## 7. A quantitative sixth power on a partial host

For a mark $F$ of density $\delta$ on the whole board, let $Q_7$ be the number of ordered boxes with all four positions in $F$ and distinct crossed labels divided by $n^3$. Write $\eta=e+1/n$. Then for small enough $\eta$,
$$
 Q_7\ \ge\
 \frac{\delta^6}{\beta^2(\mathbb E t^{2/3})^3}
       -O_{\beta_0}\left((\log(1/\eta))^{-1/4}\right).
                                                               \tag{12}
$$
In particular the coefficient of $\delta^6$ is at least $\beta^{-2}$. The assumptions concern just one positive eigenvalue of the full-mask compression (and the optional deletion). No additional product-discrepancy condition is imposed.

Use [tagged rate §1](tagged-rate.md) on $F$ for parameter $C/\sqrt{\log(1/\eta)}$, with $C$ large enough that there are at most $K=\eta^{-1/32}$ parts on each side. Its size condition follows from $n\ge1/\eta$. Write $P$ for the block average. Replace both crosses by $P$ at a total cost of the order of the error in (12), by (10). The equal-label subtraction is smaller by (6).

On a pair of parts $X,Y$ let $H_s(X,Y)$ be the actual normalized mass of matched marked cells at $s$ on $X,Y$, divided by the product of the uniform part masses. More precisely the numerator is $C_s(1_X,1_Y F_s^{\rm arm})$ where $F_s^{\rm arm}(y)=F(M_s^{-1}y,y)$ on $I_s$. Regard $H_s$ as a step function. Then $\mathbb E_s H_s=P$ by Latin uniqueness. At each individual $s$ the two matched draws are independent, with the indicated subprobability masses. Thus the replaced count is exactly
$$
 \mathbb E_{s,x,y,u,v} H_s(x,y)H_s(u,v)P(x,v)P(u,y).          \tag{13}
$$
Replace $H_s$ from above by clipping it at $d_s r_X c_Y$, with $r_X,c_Y$ the two part averages of $r,c$. The total removed mass is $O_{\beta_0}(K^2 e^{1/4})$ by (11) applied to the unmarked host in each block. Also clip $P$ down to the average of these new $H_s$. All factors in (13) are nonnegative, so it suffices to lower bound the new integral.

Write the new functions as $H_s=\beta t(s) r_X c_Y W_s$ and $P=\beta r_X c_Y p$ with $0\le W_s\le1$ and $p=\mathbb E_s t(s)W_s$. Use zero on zero denominators. Let $\omega$ be the product probability with densities $r_X,c_Y$ on the row and column parts, and set $b_s=\mathbb E_\omega W_s\sqrt p$. At fixed $s$, exchange $y,v$ in (13) and take the geometric mean of the two integrands. By Cauchy the integral can only decrease. The result is a four-cycle integral of $\sqrt{H_sP}$, at least the fourth power of its mean by two more Cauchy inequalities. Since $\sqrt{W_s}\ge W_s$, (13) after clipping is at least $\beta^4\mathbb E_s t^2 b_s^4$. Finally
$$
  (\mathbb E_\omega p)^{3/2}
 \le \mathbb E_\omega p^{3/2}
 = \mathbb E_s t b_s
 \le (\mathbb E_s t^2 b_s^4)^{1/4} (\mathbb E_s t^{2/3})^{3/4}.
$$
The clipped density is $\beta\mathbb E_\omega p\ge\delta-O_{\beta_0}(K^2 e^{1/4})$. Since $0\le t\le 1/\beta$, $\mathbb E t^{2/3}\ge\beta^{1/3}$. Absorb the clipping loss into the error to finish (12).

For arbitrary $\beta$ the denominator in (12) also accounts for padding on the pivot part. If $d_s$ is constant on a fraction $\gamma$ of the pivots and zero elsewhere, $(\mathbb E t^{2/3})^3=\gamma$. For a full host and the full mark the main term is one. No sharpness is asserted for an arbitrary mark.
