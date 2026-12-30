# A common spectral interval forced by a missing double mark

[Provisional hand proof] The inputs are [marked sign arrays §§1–5](marked-sign-arrays.md), [local discrepancy §5](local-discrepancy.md) at the scale justified in [angular rectangles §6](angular-rectangles.md), and the matched spectral projection argument of [one product §2](ramsey/one-product.md). The main estimate in §2 below holds at any density and without flip assumptions.

## 1. Statement

Use the half regime with $N=o(n^3)$ and $K(S)=o(1)$ on a dense square, and fix extracted supports $L,L'$ as in marked sign arrays. Put $R=1+N/n^2$ and let $d=\mathbb E L$, $d'=\mathbb E L'$. They are bounded away from zero. For any matrix $M$ with $n$ rows and $n$ columns put
$$
       \lambda_j(M)=\sigma_j(M/n),\qquad \lambda_j=0\quad(j>n).
$$
We call $M_1,M_2,M_3$ concentrated on a common interval along a subsequence if for fixed $C\ge1,\eta>0$ and integers $r=r_n\ge1$ each satisfies
$$
               \sum_{r\le j\le Cr}\lambda_j(M_i)^2\ge\eta .       \tag{1}
$$
This captures a positive part of each energy. It does not require bounded tails after $Cr$. Equivalently after adjusting constants one has $\sqrt r\,\lambda_r(M_i)\ge c>0$ for all three at a common rank, using decreasing order and enlarging the interval to the left for the reverse implication.

Write the three axes of an actual edge as $p,z,b$ and use a separate test label $s$. Take indicators $U(e)$ on edges and $D(b,s)$ on label pairs. Assume
$$
 \liminf n^{-3}\sum_{e,s}U(e)D(b,s)>0,\qquad
 n^{-3}\sum_{e,s} U(e)D(b,s)L(p,s)L'(z,s)=o(1).                  \tag{2}
$$
Then after passing to a subsequence the following three matrices satisfy (1), with $r=R^{o(1)}$:
$$
           L-d,\qquad L'-d',\qquad D^0(b,s)=D(b,s)-\mathbb E_i D(i,s).
                                                                    \tag{3}
$$
If the second assertion in (2) holds only after inserting one specified pair of signs $\chi=(u,v)$, the conclusion holds for **some** choice of one matrix from each of
$$
     \{L-d,fL\},\qquad \{L'-d',h^\top L'\},\qquad \{D^0\}.         \tag{4}
$$
Here $h(s,z)=2H(s,z)-1$. If any one of the chosen matrices is cut-small, the common rank tends to infinity. In particular this is automatic for a signed choice in (4).

The interval obstruction (3) uses only the unsigned marks. In consequence if
$$
            \sup_{1\le r\le n}\sqrt r\,
            \min(\lambda_r(L-d),\lambda_r(L'-d'))=o(1),             \tag{5}
$$
then the full four-direction conclusion of [marked sign arrays (4)](marked-sign-arrays.md) holds. Indeed a positive mass of small least singular values on $u_b\ge\rho$ would give (2) by (7) there, choosing $D$ to select these pairs. This also gives its (8) for all bounded pair coefficients under (5). The same test applies to a given sequence of selectors in (2) if the minimum in (5) includes $D^0$. For absence of just one sign pair use (4) instead. These conditions are sufficient, and are not assumed to be automatic in a hypothetical small-count sequence.

## 2. A trilinear estimate and simultaneous column energies

Take any partial Latin system of order $n$ with an arbitrary weight $|U|\le1$ on its edges. For three matrices $P,Q,T$ define
$$
       \mathcal T(P,Q,T)=n^{-3}\sum_{(p,b,z)\in E,s}
                        U(p,b,z) P(p,s)Q(z,s)T(b,s).
$$
Use the probability $L^2$ norm on any full axis or product. For fixed $b$ the $(p,z)$ form a partial matching. Pull $P$ to the $z$ side along it, multiplying by $U$ and padding with zeros. This preserves the rank upper bound. Multiply its columns by $T(b,s)$ and pair against $Q$. Nuclear norm versus operator norm, followed by Cauchy over $b$, gives
$$
 |\mathcal T(P,Q,T)|\le \sqrt{\operatorname{rank} P}\,\lambda_1(Q)
        \left(\mathbb E_s\|P(:,s)\|_2^2\|T(:,s)\|_2^2\right)^{1/2}.
                                                                    \tag{6}
$$
Indeed in the squared norm one may drop the matching restriction and $|U|^2$. The roles of the three matrices can be permuted freely. Any column indicator may be put in the last factor.

Let $P,Q,T$ now have column norms at most one. For each matrix $P$ let $P_i$ retain the singular indices $2^i\le j<2^{i+1}$ in a fixed singular basis, and put $a_i(s)=\|P_i(:,s)\|_2$. Define $b_j(s),c_k(s)$ for $Q,T$ analogously. These three sequences have squared sums at most one at each $s$ by orthogonal projection. We claim that if $|\mathcal T(P,Q,T)|$ is bounded below, there exist fixed $H<\infty$ and $\delta>0$ such that at least $\delta n$ columns have
$$
   \exists i,j,k:\quad
    \max(i,j,k)-\min(i,j,k)\le H,\qquad
                  \min(a_i(s),b_j(s),c_k(s))\ge\delta .            \tag{7}
$$
The indices may initially vary with $s$.

For a proof set $q_j=2^{j/2}\lambda_{2^j}(Q)$. Then $\sum q_j^2\le3$ by using the preceding interval for $j\ge1$. With $i\le k\le j$, (6) bounds the absolute contribution of the three intervals by
$$
             2^{-(j-i)/2}q_j\big(\mathbb E_s a_i(s)^2c_k(s)^2\big)^{1/2}.
                                                                    \tag{8}
$$
For each fixed pair of offsets $j-i,k-i$ the sum over $i$ costs at most $\sqrt3\,2^{-(j-i)/2}$ by Cauchy. Summing over the six possible orders, the whole tail with width above $H$ costs at most
$6\sqrt3\sum_{d>H}(d+1)2^{-d/2}$. Choose $H$ first to make this small.

For the bounded offsets split the columns separately in each term. On those with at least one of the three norms below $\delta$, take that factor last in (6). The other two indices differ by at most $H$, so the prefactor is at most $2^{H/2}$ times the corresponding $q_j$ defined for the second factor. The remaining column norm in the expectation has squared sum at most one over the translated bands. Thus the sum of these errors is $O_H(\delta)$, by the same Cauchy argument for each order and each choice of a small factor. On all remaining terms the columns belong to the common exceptional set of (7). If its relative size is $\omega$, (8) summed for each bounded offset costs at most $\sqrt{3\omega}$ since $\sum_i a_i(s)^2\le1$. This proves (7) by first choosing $\delta$ small and then reducing it further for the column count.

## 3. From moving column indices to one common interval

Suppose $P$ is a bounded matrix with the following property, for every subsequence and every varying $l\ge1$ with $\sqrt l\,\lambda_{l+1}(P)=o(1)$:
$$
         \mathbb E_s\left|\sum_{j\le l}\|P^{(j)}(:,s)\|_2^2
                      -\sum_{j\le l}\lambda_j(P)^2\right|=o(1).
                                                                    \tag{9}
$$
Here $P^{(j)}$ denotes one singular term, and $l=0$ is allowed with both sums zero. Suppose the hypotheses of (7) hold and $P$ has (9). We will show that **all three** matrices satisfy (1) on a further subsequence. Only one matrix needs (9).

Write $\mu_i=\mathbb E a_i^2$ and take $0<\epsilon<\delta^2/2$. Mark the first dyadic index at which $\sum_{u\le i}\mu_u$ reaches each positive integer multiple of $\epsilon$ that is attained, deleting duplicates. There are at most $1/\epsilon$ marked indices. Every interval of unmarked indices has mass at most $\epsilon$. For clarity cap the indices by $I=\lfloor\log_2 n\rfloor$.

A positive fraction of the witnesses in (7) must have $i$ within **bounded** distance of one of these indices, at least along a subsequence. Otherwise for every fixed distance the proportion with any such witness goes to zero. Choose a distance $H_n\to\infty$ slowly with this still true. Split the remaining witnesses by the unmarked interval containing $i$, and select one interval containing witnesses on a fixed positive fraction of all columns. If there is a marked index just to its left choose a boundary $m$ among the first $\lfloor H_n/2\rfloor$ dyadic indices of the interval with $\mu_m=o(1)$. Put the lower cutoff at $l_-=2^{m+1}-1$. At an open left end take $l_-=0$. At an internal right end use a boundary $m'$ in the last $\lfloor H_n/2\rfloor$ indices with $\mu_{m'}=o(1)$ and put $l_+=2^{m'+1}-1$. At an open right end take $l_+=n$. The witnesses force enough room for both choices. Both internal cutoffs satisfy (9)'s gap condition since $l\lambda_{l+1}^2\le2\mu_m$ at a full dyadic boundary. Thus the column squared mass between the cutoffs is at most $\epsilon+o_{L^1}(1)$ by (9). But on the selected columns it is at least $\delta^2$, a contradiction.

Consequently boundedly many possible indices $i$ near the marked ones capture a positive fraction along a subsequence. Take one such $i=i_n$ and two fixed offsets $j-i,k-i$ capturing a positive fraction by (7). The three dyadic intervals have positive total energy in each respective matrix and fit in (1). This proves the claimed upgrade.

## 4. Angular spread and the missing test

Each of the first four possible matrices in (4) satisfies (9). We include the details since it would be inappropriate to assume (9) for the selector. For $P=L-d$ or $fL$ the defined angular transpose at symbol $t$ carries $P$ to $\epsilon P$ in mean square over $t$ and the two free variables, with $\epsilon=+1$ or $-1$ respectively. This is [angular support (2)](ramsey/angular-support.md) and the ordinary flip. The transposed host gives the other two matrices.

Let $B$ be the first $l$ terms of $P$. On the matching at $t$ write $P_t(x,y)=P(x,M_t y)$ on pairs of active rows and zero elsewhere, with $M_t y$ the label of $(y,t)$. Define $B_t$ similarly. Then
$$
     \|B_t-\epsilon B_t^\top\|_2
          \le\|P_t-\epsilon P_t^\top\|_2+2\sqrt{2l}\lambda_{l+1}(P).
$$
Pair the difference with itself and replace one copy by the full difference, using rank at most $2l$ against the two restricted residuals. Thus $J=P B$ entrywise is angularly invariant in mean absolute error by Cauchy, with $\|J\|_2\le1$. Test by any bounded column mark $\phi$ on labels. The marginal angular weight at $x,s$ is
$\mathbb E_tG(x,t)H(s,t)=1/4+o_{L^2}(1)$, and after the move the weight is
$$
       \mathbb E_tG(x,t)H(s,t)\phi(M_t x)
                  =\tfrac14\mathbb E\phi+o_{L^2(x,s)}(1)
$$
uniformly for $|\phi|\le1$. Indeed first use the centred operator norm of $H$ for each fixed $x$, then the cut of $F$ on the resulting $\mathbb E_i F(x,i)\phi(i)$. Hence the column means of $J$ differ from its global mean by $o(1)$ in $L^1$. As $B$ is a left orthogonal projection of $P$, these means are exactly the two quantities in (9).

We now prove (3) and (4). In the unsigned case put
$X=L$, $Z=L'$, and for a prescribed pair put
$$
       X=L1_{\{f=u\}},\qquad Z=L'1_{\{h^\top=v\}} .
$$
Let their constant parts be $x_0=d,z_0=d'$ in the first case, $d/2,d'/2$ in the second. Use $D_0(s)=\mathbb E_b D(b,s)$. The hypothesis is $\mathcal T(X,Z,D)=o(1)$. Replacing **any one** factor by its indicated part gives positive lower limit:

* For either $X$ or $Z$ use [marked sign arrays (1)](marked-sign-arrays.md), dropping unneeded signs. Both constants stay positive.
* For $D$ use a fixed positive level of $D_0$ of positive density, and [local discrepancy (8) and §5](local-discrepancy.md) with the edge mark $U$. The initial mass in (2) forces both the mark and the level set to be dense. The needed input at subcubic count is [angular rectangles §6](angular-rectangles.md).

Pass to a subsequence so that the operator norms of every candidate in (3) or (4) converge. If each of the three slots has at least one candidate of positive limiting operator norm, take these three candidates and $r=1$. Otherwise every candidate in one slot has vanishing operator norm. Thus its difference from its indicated part is cut-small. Subtract the part in this slot first. The resulting trilinear expression has absolute value bounded below. Subtract the parts in the other two slots too, costing $o(1)$. To see this, whenever one of those other factors is independent of its own vertex, fix the remaining third vertex. Along the resulting matching use the cut of the first difference between its own vertex and $s$. The weights are a function of its vertex from $U$ on that matching and a bounded function of $s$ from the other two slots. This proof includes $D_0$ varying with $s$.

The three differences are now respectively $L-d,L'-d',D^0$ or the corresponding linear combinations from (4). Expand and select a triple with absolute value bounded below along a further subsequence. Apply §§2–3 using (9) for the first factor. This proves (1). All four angular candidates admit approximations of rank $R^{o(1)}$ in mean square by angular support. Since the interval in (1) captures a fixed positive energy, its left endpoint cannot exceed such an approximating rank eventually. This gives the stated scale.

## 5. Scope of the test

For example, (5) holds if either centred support has vanishing maximum energy in any dyadic band. It also holds if their positive-energy bands are separated by a diverging rank ratio. For a varying selector, (3) detects a necessary intermediate band when $D^0$ is cut-small, even if neither support is cut-small after centring. In contrast, if all three have compact components, the rank-one interval is already possible. Nothing here forces the supports in (3) to satisfy (5), or proves that $K(S)$ is positive in the entire subcubic regime.

## 6. The full tensor space under (5)

The argument of [tensor responses §§2–5](ramsey/tensor-responses.md) gives a further consequence. At (5), the minimum in its (2) may run over **every** Euclidean unit array, of dimension $4^h$ for $h$ fresh labels. Its (3) follows with arbitrary bounded coefficients satisfying the indicated positive energy condition. Here the hypotheses on extracted supports are on the subsequence being tested.

Indeed, besides the four side tests in that proof we have four tests $Q X_v$ where $Q=1_{A_b}L(p,s)L'(P_b p,s)$ and $X_v$ is the corner indicator. All eight admit the rank approximation used to choose the starting cutoff there. Also, for each $\gamma>0$, the minimum of $\int_{P\times C}Q$ over $P\subseteq A_b,C\subseteq Y$ of sizes at least $\gamma n$ stays away from zero in probability over $b$. Otherwise selecting offending rectangles at each $b$ gives exactly (2) here, contrary to (5).

Keep these additional minima when choosing a typical $b$ in §4 there. The head replacement in its (7) holds also against $QX_v$, by the same rank versus operator estimate. If the limiting coefficient vector has a strictly alternating value, all four coordinates are bounded away from zero with fixed individual signs in a relatively open rectangle. Restrict to a smaller rectangle of positive limiting measure with null boundaries as in that proof. Use each test $QX_v$ with the sign of its coordinate. Summing the four lower bounds gives a positive constant times the integral of $Q$ there, up to $o(1)$, a contradiction. Thus there are no strictly alternating values on the limiting support. The side argument there now forces the zero vector throughout the support. No assumption on the finite coefficient vectors was needed. Removal of one head at a time therefore works with completely unrestricted arrays. In this application (5) need only control the **sum** of the four joint pattern weights, not their separate lower tails.

## 7. Finite accounting

[DATA] [Integer checks](code/check_codex_matching_scales.py) used Walsh outer products with known singular bases and varying nonconstant selectors on the test columns. They checked 13,440 inequalities (6) on 40 boards in all six orders, with 7,608 nonzero tests. Another 2,000 partitions supplied 10,540 unmarked intervals and 4,174 boundary checks. These are finite norm and indexing checks. They do not prove the passage to the limit.

## 8. Subsequent strengthening

[Escaping bands §§1–5](ramsey/escaping-bands.md) removes the fixed-rank alternative of §4 even in the unsigned case. Integrating a step-approximable factor along a matching reduces to an inner product of two bounded vectors on each of finitely many column classes, up to a uniformly small error outside a few columns. A positive contribution then survives the other angular factor by rectangle positivity. Subtract the cut limits and apply the interval test to the residuals. Thus §6 also applies if (5) holds only along diverging ranks. Section 7 of that note requires positive rectangle mass of multiplicity at least a constant times the common rank on the marked subtable, in each orientation.
