# A rank increase from tensor squares and row packing

[PROOF, provisional hand proof] The following uses neither a sparse dictionary nor a single-scale assumption on the original vectors. Compare [tensor packing §§2–4](tensor-packing.md). Only two approximations to the **same square** are needed. The first finds pairs with macroscopic inner products after projection off the old head. The second is contracted against one member of each pair. The average Hilbert-Schmidt norm of these contractions controls the size of the cover. The distinction between the two approximation errors matters.

## 1. A finite bound

Take $n$ unit vectors $v_i$ in a real Hilbert space, and put $w_i=v_i^{\otimes h}$ for any integer $h\ge1$. For a positive integer $s$ let
$$
     T_h(s)=\min_{\dim V\le s}\mathbb E_i
              \operatorname{dist}(w_i,V)^2 .
$$
This is the tail past $s$ of the eigenvalues of the covariance $\mathbb E_i |w_i\rangle\langle w_i|$, or of the matrix
$n^{-1}[\langle v_i,v_j\rangle^h]_{ij}$ in the ordinary basis. Define $T_{2h}$ the same way. Work in the finite span of the vectors whenever necessary.

For $0<t,\eta\le1$, integers $1\le s\le k\le l$, suppose
$$
 \begin{split}
   T_h(s)&\ge t,\qquad T_{2h}(k)\le t^2/8,\\
   T_{2h}(l)&\le t\eta^2\gamma^2/512,\qquad
                  \gamma^2=\frac{t^4 s}{128 k}.
 \end{split}                                                    \tag{1}
$$
Then at least $tn/4$ of the original $v_i$ are covered in norm by balls of radius $\eta$ with centres drawn from the vectors, in number at most
$$
             \boxed{\quad \frac{256 k}{t^4}(1+8/\eta)^D,\qquad
                D=\left\lceil
                    \frac{512 l}{t s\eta^2\gamma^2}
                   \right\rceil .\quad}                          \tag{2}
$$
Thus the bound is at most $C_{t,\eta}k\exp(C_{t,\eta}kl/s^2)$. No constant depends on $h$.

### 1.1. Correlated pairs after removing a common head

Let $Q$ be projection off a leading $s$-dimensional subspace of the $w_i$, and $u_i=Qw_i$. Then
$$
       \mathbb E_i\|u_i\|^2\ge t,\qquad
       C=\mathbb E_i|u_i\rangle\langle u_i|\preceq s^{-1}{\rm Id}.
$$
The second bound follows by the eigenvalue order and total trace one. In particular
$\mathbb E_{i,j}\langle u_i,u_j\rangle^2=\operatorname{tr} C^2\le1/s$.

Let $B$ be any set of indices missing at most $tn/2$. In full probability units,
$\mathbb E_i1_B(i)\|u_i\|^4\ge t^2/4$ by Cauchy. Project the first approximation of (1) by $Q\otimes Q$. The $u_i^{\otimes2}$ are approximated to mean squared error at most $t^2/8$ by a subspace of dimension at most $k$. Consequently their covariance with weight $1_B(i)$ has trace at least $t^2/8$ on that subspace. By Hilbert-Schmidt Cauchy,
$$
    \mathbb E_{i,j}1_B(i)1_B(j)\langle u_i,u_j\rangle^4
                                \ge \frac{t^4}{64 k}.
$$
Pairs with $|\langle u_i,u_j\rangle|<\gamma$ contribute at most $\gamma^2/s$. Since the integrand is at most one, the remaining pairs inside $B$ have mass at least $t^4/(128k)$.

### 1.2. Contracting the more accurate approximation

Write $P$ for an orthogonal projection attaining $T_{2h}(l)$. For each $j$ consider the map from the doubled tensor space to the single tensor space
$$
                  A_j=(\langle u_j|\otimes{\rm Id})P .
$$
Its mean squared Hilbert-Schmidt norm is
$$
       \mathbb E_j\|A_j\|_{\rm HS}^2
                 =\operatorname{tr} P(C\otimes{\rm Id})P
                 \le l/s .                                      \tag{3}
$$
Discard indices with $\|A_j\|_{\rm HS}^2>8l/(ts)$, and indices with
$\|(1-P)w_i^{\otimes2}\|>\eta\gamma/8$. The union costs at most $tn/4$ by (1).

At a remaining $j$ retain the output singular space of $A_j$ above $\eta\gamma/8$, of dimension at most $D$. For any remaining $i$ with $|\langle u_i,u_j\rangle|\ge\gamma$,
$$
        \left\|A_j w_i^{\otimes2}-
                   \langle u_j,u_i\rangle w_i\right\|
                         \le\eta\gamma/8.
$$
Indeed $\langle u_j,w_i\rangle=\langle u_j,u_i\rangle$. The distance of $A_j w_i^{\otimes2}$ from the retained space is also at most $\eta\gamma/8$. Thus $w_i$ has distance at most $\eta/4$ from that space.

### 1.3. Completing the cover

The projections in this unit ball have an $\eta/4$-net of size at most $(1+8/\eta)^D$ by volume. Two $w_i$ assigned to one net point have distance at most $\eta$. For odd $h$ the original vectors in this cell are also at distance at most $\eta$, by $\langle v_i,v_{i'}\rangle^h\ge1-\eta^2/2>0$. For even $h\ge2$ they have absolute inner products at least $(1-\eta^2/2)^{1/h}\ge1/\sqrt2$. Split by the sign against one original representative of the cell. Within each side mutual inner products are nonnegative by Cauchy on the orthogonal complement of this representative. Hence again distances are at most $\eta$ on each side. Choose one actual centre from each nonempty side.

Until $tn/4$ indices have been covered, the remaining good indices omit at most $tn/2$. Apply §1.1 on these indices. There is a remaining $j$ having at least $t^4 n/(128k)$ remaining neighbours, counting $j$ itself if applicable. Apply §1.2 and the preceding net, then delete these neighbours. The groups are disjoint, so there are at most $128k/t^4$ groups. This proves (2).

## 2. A consequence for every shadow in the half regime

Let $v_i$ be the rows of a sign shadow, restricted to an arbitrary column set of density at least $\kappa>0$ with probability normalization there. Use the half regime with $N=o(n^3)$ and $R=1+N/n^2$. Both orientations of any of the three shadows work. Take $\eta=\kappa/100$.

If (1) holds, then
$$
                  n/R\le C_{t,\kappa}\, k
                       \exp(C_{t,\kappa} k l/s^2).               \tag{4}
$$
This holds for all large orders for fixed $t,\kappa$, even for moving $h$. Indeed all but $o(n)$ rows have at least $\kappa n/3$ occupied positions in this strip by cut. Among the covered typical rows of §1 choose a maximal family with mutual distances at least $\kappa/20$. It has size at most the number of balls in (2), since $2\eta<\kappa/20$. The packing proof of [tensor packing §4](tensor-packing.md) gives size at least $c_{t,\kappa} n/R$. For clarity assign the covered typical rows to this family. Within each class of size $m$ every row misses at most $(\kappa/20)^2 n/4$ of the occupied positions of its centre inside the strip. Regard the row as a matching from the remaining part into the column part, restricted to these centre positions. Summing common input counts over ordered pairs in the class gives at least $m^2 n(\kappa/3-(\kappa/20)^2/4)^2$ by Cauchy. By injectivity at most $m^2 n(\kappa/20)^2/2$ tests lose one of the opposite outputs. Across the disjoint classes this leaves at most $12N+n^2$ successful tests including repeats, by [fresh flip (3)](fresh-flip.md) in the corresponding orientation. Since $\sum m\ge tn/8$ eventually, Cauchy bounds the number of classes from below as claimed.

Say $T_j$ is tight at scale $s$ if
$$
                 \lim_{C\to\infty}\limsup_n T_j(\lceil Cs\rceil)=0.
$$
This is equivalent to vanishing tails at every rank $A_ns$ with $A_n\to\infty$. A consequence of (4) is
$$
       \boxed{\quad sR=o(n),\quad T_{2h}\text{ tight at }s
            \quad\Longrightarrow\quad
               T_h(\lceil c s\rceil)=o(1)\text{ for every fixed }c>0.\quad} \tag{5}
$$
Indeed use $s'=\max(1,\lceil cs\rceil)$ in (1). On a contrary subsequence choose $t>0$. First choose $k=\lceil C s'\rceil$ for $T_{2h}(k)\le t^2/8$. Now $\gamma$ is bounded below. Only then choose $l=\lceil C's'\rceil\ge k$ to meet the last tolerance. Equation (4) would give $n/R=O(s')$. This proves (5). By a diagonal choice, if $s\to\infty$ the conclusion allows a vanishing fraction of $s$ as rank. The proof does not give tightness at any specified smaller power of $s$.

A finite-rate version follows by taking $k=l$. For $s\le k$ and $T_h(s)\ge t$, as long as $k\exp(C_{t,\kappa}(k/s)^2)=o(n/R)$, one must have
$$
                         T_{2h}(k)> \frac{t^5\eta^2}{65536}
                                                    \frac{s}{k}  \tag{6}
$$
eventually. The constant in the growth hypothesis is that of (4). In particular one may take $k/s=o(\sqrt{\log(n/(sR))})$ when $sR=o(n)$. This last lower bound may vanish.

## 3. Application to the paired walk

Use the hypotheses and notation of [synchronized support §8](synchronized-support.md) with $J\times I$ contained in the negligible-reversal set, both sides dense. Suppose
$$
     sR=o(n),\qquad
          p_J^{(2)}(b)=O_b(s)\quad\text{for every fixed }b>0.    \tag{7}
$$
The second bound holds, for example, for $s$ at least one plus any one fixed positive spectral moment of $L_J$.

* On the strip $Z_x$ of that note take the row vectors of $g$. Their $T_h(\lceil cs\rceil)$ have mean $o(1)$ over $x$ for every fixed $c>0$ and every fixed $h\ge1$, ignoring atypically small strips. The analogous statement holds on column strips by transposition.
* If (16) of that note holds for degree $2h$, the same conclusion holds on the **whole** set of symbols. In particular with $I=Y$ this holds for every fixed $h$, simultaneously at some rank $o(s)$.
* Even for $I\ne Y$ the degree-one conclusion $B_g(\lceil cs\rceil)\to1$ holds on the full sign. This only uses that almost all symbols are in at least $\alpha n/4$ of the strips $Z_x$, by the cut of $H$ with $\alpha=|I|/n$.

For the first assertion the proof of (15) there in fact gives tightness **in mean** of $T_{2h}$ at $s$ by (7), with the strip normalization costing a bounded factor. To apply (5), if a positive fraction had $T_h(\lceil cs\rceil)\ge t$, choose $k$ first to ensure the first approximation on all but a small fraction of these strips by Markov, then $l$ for the second with the constants now fixed. Both estimates hold on some strip, contradicting (4). The full version uses the proof of (16) there in exactly the same order. For the last assertion sample a fixed $m$ rows $x$ independently, taking at each symbol the first available strip and using zero if none is available. The missed fraction is at most $(1-\alpha/4)^m+o(1)$ in expectation. Approximate each strip at rank $\lceil cs/(2m)\rceil$ by the first assertion and then send $m$ to infinity. Here $s\to\infty$ under (7) by [synchronized support (5)](synchronized-support.md) and cut of $g$.

In particular for every fixed $0<\epsilon<1$, $d_\epsilon=\min\{j:B_g(j)\ge1-\epsilon\}$ is $o(s)$ under (7). Thus if $d_\epsilon R=o(n)$, the large singular counts $p_J^{(2)}(b)$ **cannot** all be $O_b(d_\epsilon)$. More precisely
$$
   \lim_{b\downarrow0}\liminf_n
                 \frac{p_J^{(2)}(b)}{d_\epsilon}=\infty.         \tag{7a}
$$
Otherwise a diagonal sequence with $b_n\downarrow0$ and bounded ratio gives (7) at $s=d_\epsilon$. Every fixed positive moment of $L_J$ must then be $\omega(d_\epsilon)$ by the same argument. For $R=o(\sqrt n)$ and $K(S)=o(1)$ one has $d_\epsilon=O_\epsilon(R)$ by [label profiles](ramsey/label-profiles.md), hence the hypothesis on $d_\epsilon R$ for every $J\subseteq S$ of density bounded below, taking $I=S$.

These statements do not prove a reversal lower bound without additional information on the spectra. For example, growth of the effective ranks by unbounded factors from one fixed degree to the next is consistent with all of (5) if all ranks are still far below $n/R$.

## 4. A quantitative moment test for a rectangle

We give a rate in terms of actual shadow operator norms. The rate does not rely on a quantitative removal lemma. For dense $J,I$ bounded below in relative size by $\delta>0$ define
$$
 \begin{split}
 \kappa_{JI}&=\mathbb E_{j,e}1_J(j)1_I(e)K_3(j,e),\\
 E_*&=\kappa_{JI}+\|g/n\|_{\rm op}
                  +\|f/n\|_{\rm op}^2+\|h/n\|_{\rm op}^2,\\
 P_p&=\sum_i\sigma_i(L_J)^p\qquad (p>0).
 \end{split}
$$
In this section $h$ in $E_*$ denotes the shadow sign on $YZ$. We need only degrees one and two of the tensor. Fix $0<\epsilon<1$, $d=d_\epsilon$. We claim
$$
   \boxed{\quad 1+P_p/d\ \gg_{\epsilon,\delta,p}\
            \min\left(E_*^{-1},
                 [\log(2+n/(dR))]^{2/(4+p)}\right).\quad}        \tag{8}
$$
For $p=4$, $P_4$ is the number of ordered pairs of rectangles with the same four labels from $J$ as entries, divided by $n^4$. Thus the logarithmic exponent in this case is $1/4$. The estimate is applicable whether or not $\kappa_{JI}$ tends to zero. A slow decay of the three shadow errors can limit its gain.

### 4.1. Strip estimates with errors

Call $x$ typical if $|Z_x|\ge\delta n/4$, with $Z_x$ from synchronized support §8. The exceptional fraction is $o(1)$ by the cut of $F$. For typical $x$ let $T_{j,x}$ denote the corresponding row-vector tails with probability on $Z_x$. Uniformly for $0<b\le1$,
$$
          \mathbb E_x1_{\rm typ} T_{2,x}(p_J^{(2)}(b))
                                \le C_\delta(E_*+b^2),           \tag{9}
$$
allowing zero ranks. To verify this retain the errors in synchronized support (17). For a label pair the eligible $x,v$ form a rectangle. Each single sign has integral at most $\|g/n\|_{\rm op}$ in absolute value there after separate injections. The indicator of two equal signs is twice the indicator of two positive signs minus half their sign sum. Hence in full units the swap error on $J\times I$ is at most $2\kappa_{JI}+\|g/n\|_{\rm op}$. In the product of two signs use a union bound, applying Jensen to the letter average first. For the coefficient of (17), the squared error from each insertion of $1/2$ for a factor $H$ is bounded by $\|h/n\|_{\rm op}^2/4$ before adding the errors, since $j\mapsto P_j a$ is injective and the remaining weight is bounded by one independently of the replaced test label. For the two $F$ factors the same calculation at fixed other row gives $\|f/n\|_{\rm op}^2/4$. The squared error of the output truncation is at most $b^2$. The coefficient to divide by is $|J|/(16n)\ge\delta/16$, and restriction normalization costs at most $(4/\delta)^2$ at typical rows. The squared triangle inequality gives (9).

In the other direction there are constants $a,t>0$ depending only on $\epsilon,\delta$ such that at $s=\lfloor a d\rfloor$ at least a fraction $t$ of all $x$ are typical and satisfy
$$
                               T_{1,x}(s)\ge t .                  \tag{10}
$$
Indeed $d\to\infty$ by cut. Almost every symbol lies in at least $\delta n/4$ typical strips by the cut of $H$. Choose a fixed $m$ with $(1-\delta/4)^m<\epsilon/4$ and $a=1/(2m)$. Use the first successful typical strip in an independent sample of $m$ rows for each symbol. The expected full error of the combined rank-$ms$ approximation to $g$ is at most $\epsilon/4+o(1)+m\mathbb E_x1_{\rm typ}T_{1,x}(s)$. Since $ms<d$, every such error exceeds $\epsilon$. This proves (10), for instance with $t=\epsilon/(4m)$.

### 4.2. Two thresholds on the walk

Put $M=1+P_p/d$. We may assume $E_*$ is less than a sufficiently small constant or (8) follows at once. In (1) use the $t,s$ of (10) and $\eta=\delta/400$. Choose a small fixed $b_0$ so that by (9) all but a fraction $t/4$ of the typical strips (measured on all $x$) satisfy the first upper bound of (1) at
$$
                k=\max(s,p_J^{(2)}(b_0))\ll d M .
$$
Allow floors and ceilings throughout. If $E_*>c s/k$ for a small fixed $c>0$, then $M\gg E_*^{-1}$. Otherwise take $b_1^2=c s/k$ with $c\le b_0^2$. At
$$
                 l=\max(k,p_J^{(2)}(b_1))
                    \le k+P_p b_1^{-p}\ll d M^{1+p/2}
$$
the mean upper bound in (9) is at most $2C_\delta c s/k$. Choosing $c$ small enough depending only on $t,\delta,b_0$, the second tolerance $t\eta^2\gamma^2/512$ in (1) now fails on fewer than a fraction $t/4$ of all $x$ among typical strips. Thus both approximation bounds hold on a strip satisfying (10). Apply (4) with strip density at least $\delta/4$ to get
$$
             n/(dR)\ \le\ C M\exp(C M^{2+p/2}) .
$$
This gives (8). For example when $dR=o(n)$ and $\kappa_{JI}\to0$ the right side of (8) as a lower bound for $M$ diverges, recovering the moment assertion after (7a).

## 5. Iteration up to every exponent below one

The two-rank form (4) gives more than (8) if one keeps all fixed degrees in the strip identity. For every fixed $p>0$, $0<\zeta<1$, $A>0$ the stronger bound is
$$
     \boxed{\quad 1+P_p/d\ \gg_{\epsilon,\delta,p,\zeta,A}\
       \min\left(E_*^{-A},
                   [\log(2+n/(dR))]^{1-\zeta}\right).\quad}      \tag{11}
$$
In particular for $p=4$ the loss in the exponent $1/4$ of the two-degree argument is not necessary. There is still an error term. The proof does not give a linear logarithm.

For any fixed positive integer $h$, (9) holds with $T_{h,x}$ in place of $T_{2,x}$ and a constant depending also on $h$. Indeed in (17) of synchronized support use $h$ swaps, $h$ removals of $H$, two of $F$, and coefficient $|J|/(2^{h+2}n)$. Restriction normalization costs at most $(4/\delta)^h$. These errors are all **squared** errors after averaging over typical strips, and the bound is uniform for moving $b$.

Suppose (11) fails on a sequence. Write $L=\log(2+n/(dR))$, $M=1+P_p/d$ as before. We have
$$
             M=o(L^{1-\zeta}),\quad M=o(E_*^{-A}),\quad
             L\to\infty,\quad E_*\to0 .
$$
Also $M\to\infty$ by (8). Fix $\lambda>0$ so small that
$$
       \lambda<1/A,\quad 2\lambda<1,\quad
          (1-\zeta)(1+\lambda(1+p/2))<1 .
$$
Put $z=M^\lambda$. Thus $z\to\infty$,
$$
                z E_*=o(1),\qquad z^2+M z^{1+p/2}=o(L).          \tag{12}
$$
Choose a fixed integer $q$ with $q\lambda>1$. Start with $s_0=s,\ t_0=t$ of (10), and set
$$
      h_i=2^i,\qquad s_{i+1}=\lceil z s_i\rceil,\qquad
                  t_{i+1}=t_i^2/8\quad (0\le i<q).
$$
All $s_i$ are between a fixed positive multiple of $d$ and $d$ times a fixed power of $L$, so $\log(n/(s_i R))=L-O(\log L)$.

We show at each stage that, outside a set of strips of arbitrarily small fixed proportion,
$$
           T_{h_i,x}(s_i)\ge t_i\quad\Longrightarrow\quad
                      T_{h_{i+1},x}(s_{i+1})>t_{i+1}.             \tag{13}
$$
To that end put $k=s_{i+1}$ and $b^2=c_i/z$ for a sufficiently small fixed $c_i>0$. Use $l=\max(k,p_J^{(2)}(b))$, which satisfies
$$
               \frac{kl}{s_i^2}\ \ll_{i,c_i}\ z^2+M z^{1+p/2}
                                      =o(L).
$$
The second tolerance of (1) at $t_i,\eta=\delta/400,s_i,k$ is bounded below by a fixed positive constant times $1/z$. The mean error at $l$ in degree $h_{i+1}$ is at most $C_{i,\delta}(E_*+c_i/z)$. Thus the second tolerance holds off the desired exceptional set by choosing $c_i$ small enough and using (12). If (13) were false there, the first tolerance would hold too. But (4) gives $\log(n/(kR))\le O_{i,\delta,t}(1+kl/s_i^2)=o(L)$, a contradiction.

Take the exceptional proportion below $t/(2q)$ at every step. By (10) a fraction at least $t/2$ of the strips now have $T_{h_q,x}(s_q)\ge t_q>0$. Yet $s_q/(d M)\to\infty$, so for every fixed $b>0$ we have $p_J^{(2)}(b)\le P_p b^{-p}=o(s_q)$. Apply the degree-$h_q$ estimate first at fixed $b$ and then let it decrease. The mean tail at $s_q$ is zero in the limit, a contradiction. Both $q$ and the largest degree were fixed before testing any sequence of strip estimates.

## 6. Finite checks

[DATA] [Rational tests](code/check_codex_tensor_slices.py) used unit character vectors on binary groups of orders $4,8,16$ with nonuniform measures, through degree four before doubling. The tensor coordinates compress exactly by summing the group arguments. The script checked 192 choices of spectral cutoffs including 60 nonzero final losses, 14,093 retained pairs and 3,840 contractions with 2,472 nonzero error charges. Separate partial Latin tables gave 15,101 pointwise sign identities and 57,305 expansions of the four removals for degree two. These checks do not certify the limiting implications.
