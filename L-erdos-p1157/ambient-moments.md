# Singular moments on an arbitrary containing Latin table

[PROOF, provisional hand proof] The sign comparison in [pattern compression §§3–4](pattern-compression.md) uses the matchings of the mark. The argument below tests the walk of a **separate containing table**, including a full table. It gives a sufficient criterion for cubic BES(7,4) supersaturation on all its dense marks in one prescribed orientation.

## 1. Host criterion

Let $A\subseteq T\subset X\times Y\times Z$ be partial Latin tables of order $n\to\infty$ with $|A|\ge\delta n^2$, $0<\delta\le1/2$. Suppose the number of ordered pairs of cells of $A$ with common $Z$ vertex and both $XY$ crosses in $A$ is $o(n^3)$. Include the diagonal. This assumption follows from $N(A)=o(n^3)$ as in [five crosses §3](five-crosses.md).

For $s\in Z$ let $M_s$ be the matching of $T$ at $s$, from $X$ to $Y$. Write $W^T_{a,b}$ for the average over $s$ of pullback under
$$
      (\mathbf x,\mathbf y)\mapsto
           (M_s^{-1}\mathbf y,M_s\mathbf x)
       \quad\text{from }X^a\times Y^b\text{ to }X^b\times Y^a.
$$
Undefined moves give zero. Use distinct indices within each part and uniform probability inner products. Each map is a partial bijection between spaces of the same size, so the operator norm is at most one. Denote the singular values by $\sigma_j$ in decreasing order. They depend on $a,b,n,T$ only. Put $q=2^{ab}$ and list the sizes of all subsets of $[a]\times[b]$ in increasing order as $d_1,\ldots,d_q$ including repetitions.

On a further subsequence of **every** subsequence, for each
$0<r<\delta/(1-\delta)$ there is $c>0$ such that for every fixed $a,b\ge1$ and $0\le t\le r$,
$$
      \liminf_n\sum_{j=1}^q t^{d_j}\sigma_j
                       \ \ge\ c^{a+b}(1+tr)^{ab}.                \tag{1}
$$
Use $t^0=1$. The subsequence is shared, and $c$ can depend on $r$ and the subsequence but not the shape. Consequently for every real $p\ge2$,
$$
      \liminf_n\sum_{j=1}^q\sigma_j^p
                        \ \ge\ c^{p(a+b)}(1+r^p)^{ab}.           \tag{2}
$$
Indeed use Hölder at $t=r^{p-1}$, with dual sum $(1+r^p)^{ab}$.

In particular define a number using **only the containing tables**
$$
  B_p=\liminf_{k\to\infty}\limsup_{n\to\infty}
       \left(\sum_{j\le 2^{k^2}}\sigma_j(W^T_{k,k})^p\right)^{1/k^2}.
                                                                    \tag{3}
$$
If $B_p<1+(\delta/(1-\delta))^p$ for even one fixed real $p\ge2$, every mark of density at least $\delta$ gives $\Omega(n^3)$ four-cell sets on at most seven vertices with a common-symbol description. Otherwise choose a vanishing-count subsequence, apply (2) there for each fixed $k$, take $k\to\infty$ and finally $r\uparrow\delta/(1-\delta)$. The diagonal costs at most $n^2$ and every nontrivial ordered record specifies such a set with bounded multiplicity. The same proof for densities tending to $1/2$ gives $B_p=2$, the maximum possible value. Thus $B_p<2$ gives a strict half gap with cubic supersaturation on this family. The order of limits in (3) matters.

## 2. A bounded sign test with normalized variance

Write $F$ for the $XY$ shadow of $A$. Take its predictor $P$ as in [pattern compression §2](pattern-compression.md) on a further subsequence, with cut residual $o(1)$ and bounded step approximations of $P$ to every fixed $L^1$ accuracy. Fix
$$
         r<r_0<\delta/(1-\delta),\qquad p_0=r_0/(1+r_0)<\delta.
$$
Set
$$
 m(u)=\max\{\sqrt{u(1-u)},\sqrt{r_0}\max(u,1-u)\},
 \qquad S=(F-P)/m(P),\qquad V=P/m(P).
$$
Then $|S|\le1/\sqrt{r_0}$, $V\ge0$, and $V\ge\sqrt{r_0}$ on $P\ge p_0$. Multiplying a cut-small bounded matrix by a bounded continuous function of $P$ preserves cut smallness, by step approximation. Hence
$$
      \|S\|_{\rm cut}=o(1),\qquad
      \|S^2-P(1-P)/m(P)^2\|_{\rm cut}=o(1).                       \tag{4}
$$
In the second formula use $F^2=F$ entrywise. The predictor of the square is at most one.

For $D\subset[a]\times[b]$ write $u_D(\mathbf x,\mathbf y)=\prod_{ij\in D} S(x_i,y_j)$. The map from $\ell^2([q])$ sending unit vectors to these tests has norm at most $1+o(1)$ for each fixed shape. Off-diagonal Gram entries are $o(1)$ by fixing all coordinates outside one unmatched position and using (4). On the diagonal telescope the squares by the second estimate of (4), leaving an integral at most one. In both tests repetitions of indices cost $o(1)$ for fixed shape. Use the same estimate for the transposed tests $u_{D^t}$ on the output space.

The signed one-move identity is needed **only on the marked domain**. Write $T_s(x,y)=(M_s^{-1}y,M_s x)$ and restrict to pairs where both corresponding matching arms are marked. There
$$
       S(x,y)S(T_s(x,y))+V(x,y)V(T_s(x,y))                       \tag{5}
$$
has cut norm $o(1)$ on average over $s$, with zeros outside the domain. Expand the numerator against $m(P)m(P\circ T_s)$. The both-hit term is negligible in absolute mean by hypothesis. The other two terms are $-(F-P)(P\circ T_s)$ and $-P((F-P)\circ T_s)$. Bounded step approximation and injectivity give the cut estimate uniformly for these terms, also after division by the denominators. In particular any further restriction of the two arms separately is allowed.

## 3. Finding a rectangle on which the bias is large

We can restrict the marked arms to a fixed positive mass so that, writing $d_s$ for the fraction of surviving arms at $s$ and $R_s$ for the resulting product domain in $X\times Y$,
$$
          \mathbb E_{s,x,y}1_{R_s}V(x,y)V(T_s(x,y))
                          \ \ge\ r_1\,\mathbb E_s d_s^2          \tag{6}
$$
for some $r_1>r$. The restriction can be made before the shape is chosen.

Choose $p_0<p_1<p_2<\delta$. Since $\mathbb E P\ge\delta-o(1)$ a positive measure of rows have a positive measure of entries $\ge p_2$, with both positive constants depending only on the gaps. For arbitrarily small fixed $\epsilon>0$ group these rows into boundedly many bins where each row is within $\epsilon$ in mean absolute distance of a common profile. This uses step approximation and dropping a small exceptional set. Take a bin $I$ of positive lower proportion, and $J$ the positions of that profile above $p_1$. Then $|J|/n$ stays bounded below independently of $\epsilon$, and in every row of $I$ at most $\epsilon n/(p_1-p_0)$ entries of $J$ have $P<p_0$. By cut replacement on $I\times J$ there are at least $\gamma|I|n$ marked cells there, with $\gamma>0$ independent of small $\epsilon$.

Keep just these arms. Put $u=|I|/n$. Then $\mathbb E_s d_s^2\ge\gamma^2 u^2$. The total fraction of arm pairs with first cross having $P<p_0$ is at most $u^2\epsilon/(p_1-p_0)$. Choose the two rows in $I$ and the bad column for the first row. The second row and that column determine the matching label. The reverse cross has the same bound. Thus the loss relative to $\mathbb E d_s^2$ can be made arbitrarily small **before** the size of $I$ is known. The two good values give product at least $r_0$. This proves (6).

By (5), the mean over $s$ of
$$
       \mathbb E_{x,y}1_{R_s}\big[-S(x,y)S(T_s(x,y))-r\big]
$$
is bounded below by a positive constant. The terms are bounded and dominated above by $d_s^2/r_0$. Consequently on a fixed positive fraction of labels one has $d_s\ge c_1>0$ and conditional mean $-SS\circ T_s\ge r$ on $R_s$. All constants here precede the choice of shape.

## 4. A nonnegative test of the host

On an arbitrary defined host move between two arrays $U,U'$ test by
$$
      K_t(U,U')=\prod_{i,j}
             (1-tS(x_i,y_j)S(x'_j,y'_i)).
$$
Every factor is nonnegative, since $t\le r<r_0$. Write $\mathcal M_t$ for its integral over the host move law in the full denominator. Expanding gives
$$
       \mathcal M_t=\sum_D(-t)^{|D|}
             \langle u_D,W^T_{a,b}u_{D^t}\rangle
        \ \le\ (1+o(1))\sum_{j=1}^q t^{d_j}\sigma_j .            \tag{7}
$$
Indeed the $q$-dimensional matrix of pairings is obtained by composing $W^T$ on either side with the two test maps of §2 or their adjoints. Its $j$-th singular value is at most $(1+o(1))\sigma_j$ by rank approximation. Apply the singular value trace inequality against the diagonal weights. No positivity of this matrix is assumed.

For a lower bound drop all moves except on the labels and restricted arms at the end of §3. Given such a label, sample the $a$ rows and $b$ columns independently in the corresponding restricted sets. The single-position nonnegative kernel has mean at least $1+tr$. Two applications of Jensen give mean product at least $(1+tr)^{ab}$ on the whole array: first integrate all columns given the rows and apply convexity to the $b$-th power, then apply convexity to the $a$-th power. For fixed shape the cost of excluding repetitions is $o(1)$. The restricted arrays have mass $d_s^{a+b}+o(1)$. Including the positive fraction of labels in the constant gives
$$
                        \mathcal M_t\ge c^{a+b}(1+tr)^{ab}-o(1).
$$
Together with (7) this proves (1).

In particular the host need not have sparse angles or agree with the mark on most cells. Comparing compressions entry by entry in a signed basis would not justify dropping the additional moves. Positivity is used before taking the signed expansion.

## 5. Constant cut density and an explicit rate

If $\|F-\delta\|_{\rm cut}=o(1)$ for $0<\delta\le1/2$, set $\rho=\delta/(1-\delta)$, $P=\delta$, $S=(F-\delta)/\sqrt{\delta(1-\delta)}$. For each label use all marked arms. Let $d_s$ be their density. In place of (6), the unnormalized integral of $-SS\circ T_s$ on $R_s$ is $\rho d_s^2$ up to an error negligible in absolute label mean. This follows directly by expanding the two linear terms and the both-hit term. For fixed shape the labels with $d_s$ small can be dropped, with their contribution to the proposed lower bound at most a constant times $\sup d_s^{a+b}$ on that set. Thus (1) holds at $r=\rho$ and $0\le t\le\rho$ with prefactor $\liminf\mathbb E_s d_s^{a+b}\ge\delta^{a+b}$. In (2) use $\delta^{p(a+b)}$.

At density $1/2$ this gives
$$
              \liminf_n\sum_{j\le 2^{ab}}\sigma_j
                            \ \ge\ 2^{ab-a-b}.                    \tag{8}
$$
In the subcubic half setting the cut input follows from [half cap §7](half-cap.md). For example, with $a=b=k$ at least $2^{k^2-2k-1}-o(1)$ singular values of the **containing** walk are at least $2^{-2k-1}$, since each is at most one. For the marked walk itself [half walks §2](half-walks.md) gives the more precise two-sided spectral statement.

These are sufficient host tests. No upper estimate below the threshold of (3) for general Latin squares has been proved here.

## 6. Local density and finite tests

In (1) one can use any positive lower bound $\delta\le1/2$ on the density **inside a rectangle** of row and column proportions bounded below. Indeed the only use of global marked density in §3 was to find a positive proportion of rows with a positive proportion of entries of $P$ above $p_2$. Cut replacement on the given rectangle suffices. Thus if $B_p<2$, put
$$
      d_*=\frac{(B_p-1)_+^{1/p}}{1+(B_p-1)_+^{1/p}} .
$$
For any mark with $o(n^3)$ marked reciprocal crossings, uniformly in $U,V$,
$$
                     |A\cap (U\times V\times Z)|
                          \le d_* |U||V|+o(n^2).                  \tag{9}
$$
Positive excess on the full scale would supply such rectangles of positive lower proportions and density strictly between $d_*$ and $1/2$ as a lower bound, contradicting (3).

For a finite check of (7) use arbitrary real $S$ with $t\|S\|_\infty^2\le1$. With $G_1,G_2$ the two exact Gram matrices of the tests, replace $1+o(1)$ there by $\sqrt{\|G_1\|_{\rm op}\|G_2\|_{\rm op}}$. The expansion and the domination of any subset of the moves hold without asymptotics. On restricted matchings the Jensen comparison with replacement is exact for each single-position mean.

[DATA] [Finite tests](code/check_codex_ambient_moments.py) checked the integer expansion and mark domination at 39,042 moves and 416 rational Jensen bounds. There were also 42 floating point trace comparisons with the actual Gram correction, no reliance on a numerical eigenvalue in the argument. These tests do not establish the asymptotic cut estimates.

## 7. A family of tests small across every split

For an $a$ by $b$ pattern $D$ write $D^{(2)}$ for the $2a$ by $2b$ pattern obtained by replacing every vertex with two copies and every edge with the complete two-by-two square. The choice of $S$ as in §§2–4 and one constant $c>0$ depending on the subsequence and $r$ give, for every fixed $D$ with $|D|\ge ab/4$,
$$
 \liminf_n
  \left\langle u_{D^{(2)}},W^T_{2a,2b} u_{(D^{(2)})^t}\right\rangle
                   \ \ge\ c^{2a+2b} r^{4|D|}.                    \tag{10}
$$
This time there is no weighted sum or absolute value. The following two restrictions justify going from the host to the mark.

For a fixed label $s$ the contribution up to $o(1)$ is the product integral over independent variables of the signed kernel
$C_s(x,y)=S(x,y)S(T_s(x,y))$
on $D^{(2)}$, with each vertex restricted to its host matching domain. Repetitions cost $o(1)$ for fixed shape. Freeze the rows and integrate the columns. Each original column vertex gives a square of an integral because its two copies have identical neighborhoods. Thus we may **restrict the rows** to the smaller marked domain in §3, decreasing the integral. Now freeze the columns and integrate the rows in those restricted sets. Again each vertex gives a square. Thus we may also restrict the columns. In particular any label contribution in the independent convention is nonnegative.

On the restricted domains replace $C_s$ by $-V(V\circ T_s)$ using (5), with average error $o(1)$ by ordinary cut telescoping. There are an even number of factors. In §3 make the relative bad fraction so small that on a positive proportion of labels with $d_s\ge c_1$ the relative fraction of pairs with $V(V\circ T_s)<r_0$ is at most $\eta$, for a fixed sufficiently small $\eta>0$. This alone supplies the lower bound for each fixed shape by union bound if $\eta$ is chosen depending on the shape, but would lose uniformity in $c$. Instead use the following estimate. On the restricted domain write $L_s$ for the good-pair indicator. Lower bound by requiring the indicator on **all** pairs, including nonedges. Thus
$$
   \int\prod_{ij\in D^{(2)}} V(x_i,y_j)V(T_s(x_i,y_j))
      \ \ge\ r_0^{4|D|}\, t(K_{2a,2b},L_s)
      \ \ge\ r_0^{4|D|}(1-\eta)^{4ab}                            \tag{11}
$$
in conditional units, by Jensen. For $|D|\ge ab/4$ this implies (10) with $\eta$ chosen so $(1-\eta)^4 r_0\ge r$. No general inequality comparing a sparse bipartite graph to the corresponding power of its edge density is needed. In the constant cut case of §5, $V$ is constant, so (10) holds for every $D$ with $r=\rho$ and $c=\delta$.

## 8. Removing tests that factor across a split

For connected $D$ using every vertex, $u_{D^{(2)}}$ has vanishing pairing with **every** bounded product across **any** nontrivial bipartition of its $2a+2b$ variables, uniformly over the product tests. Indeed there is an edge of $D^{(2)}$ across that split. Freeze all variables except its endpoints. No other factor reads both, so (4) applies. This holds for arbitrary fixed linear combinations and for both test maps. It also holds with the two factors in the unit balls of probability $L^2$: truncate each at a fixed constant and use boundedness of the test array, followed by the independent product measure on the two variable groups. Repetitions may first be included, using extension by zero in each factor for internal coincidences. Cross coincidences cost $o(1)$ by Cauchy on the product, since the functions are on disjoint variables.

Here is a precise consequence. For $p\ge1$ fixed and $k\ge2$ let $\mathcal D_k$ be the set of connected patterns on the $k$ by $k$ positions using all vertices, with $|D|\ge\gamma k^2$ where $\gamma=r^{4p}/(2(1+r^{4p}))$. In (11) use $(1-\eta)^{1/\gamma}r_0\ge r$ to obtain (10) on this family. For fixed $k$ the test maps on the two sides restricted to $\mathcal D_k$ have norm at most $1+o(1)$, with distinct tests mutually orthogonal up to $o(1)$. Write $R_k$ for any sum of a bounded number (depending on $k$) of operators of the following type.

* Its norm is bounded independently of $n$.
* Its range or the range of its adjoint is spanned by a bounded orthonormal list of functions each factoring across some nontrivial split, with the factors bounded in $L^2$. The split may vary between list members.

Then
$$
 \liminf_n\sum_{j\le 2^{k^2}}\sigma_j(W^T_{2k,2k}-R_k)^p
          \ \ge\ c^{4kp}\sum_{D\in\mathcal D_k}r^{4p|D|}.         \tag{12}
$$
Indeed $R_k$ contributes $o(1)$ to each tested pairing. For the matrix of the remaining pairings the $\ell^p$ sum on its diagonal is bounded by the sum of the $p$-th powers of its singular values. This follows by averaging diagonal sign conjugations and using the triangle inequality for the Schatten norm. Apply rank approximation as in (7).

The sum on the right without the prefactor is $(1-o_k(1))(1+r^{4p})^{k^2}$. Normalize by this last power to get independent edge probability $2\gamma$. Chebyshev gives the size requirement, and with probability tending to one every two rows have a common column and every column is nonempty, by the union bound. Thus even a host description permitting such separated directions has to account for exponential growth on tests which are small across every split.

There is also a version with unbounded rank for the discarded part. In the **with-replacement** convention on the whole product let $\Pi$ project onto the tensor product of the mean-zero subspaces in every single coordinate. The proof of (12) applies directly to $\Pi W^T_{2k,2k}\Pi$ in this convention: the norm of the conditional expectation of each test given all coordinates but one tends to zero by the split estimate, and the coordinate projections commute. Passing from distinct to unrestricted indices in the pairings themselves costs $o(1)$ because the unprojected tests are bounded and the operators are averages of partial permutations. No assertion identifying the singular spectra of the two sampling conventions is used.

## 9. Full rate on mean-zero coordinate spaces

Here the shapes will be comparable rectangles. Work with replacement. Let $W_{i,j}[w]$ average the host pullbacks with extra weight $w_s$ at each label and denominator $n$. Define
$$
   M_{i,j,p}(n)=
   \sup_{w}\sum_{\ell\le 2^{ij}}
        \sigma_\ell(\Pi W_{i,j}[w]\Pi)^p,                         \tag{13}
$$
where the supremum need only use $w_s=(|M_s|/n)^m$ with a nonnegative integer $m$ and $0^0=1$, and $|M_s|$ denotes the **host** matching size. On a full host use just $w=1$. The two coordinate projections $\Pi$ are for the appropriate shapes. This criterion loses no factor of four in the exponent.

In the setting of §1, fix $p\ge2$ and let $0<r<\delta/(1-\delta)$. Write $p'=p/(p-1)$, $b=1+r^p$, and
$$
                 \theta=\frac{\log b}{2(\log 2+(p-1)\log b)} .
$$
Then
$$
 \liminf_{k\to\infty}
   \max_{\theta k\le i,j\le k}
        \left(\limsup_{n\to\infty} M_{i,j,p}(n)\right)^{1/(ij)}
                            \ \ge\ b.                            \tag{14}
$$

To prove this, use the test in §4 on shape $k,k$ with $t=r^{p-1}$. In the expansion, group the patterns by their precise sets of nonisolated row and column vertices. For sizes $i,j$ the ignored coordinates contribute exactly the label weight $(|M_s|/n)^{2k-i-j}$, independently of everything else given $s$. This is where the with-replacement convention is useful. On the remaining coordinates every test has a factor incident to each vertex. The single-variable split estimate of §8 applies, so one may insert the projections $\Pi$ at cost $o(1)$ for fixed $k$. No connectedness is needed. Apply Hölder as in §1 to each group, bounding its dual sum by the one over all subsets of the reduced shape. Including the empty pattern, (7) now gives
$$
 c^{2k} b^{k^2}\le
  1+\sum_{1\le i,j\le k}\binom ki\binom kj\,
      b^{ij/p'}\left(\limsup_n M_{i,j,p}(n)\right)^{1/p}.          \tag{15}
$$
As in §1, the lower bound is obtained along a subsequence common to all fixed shapes, and the limsups on the right can use the whole sequence.

Every unweighted summand after removing the binomial coefficients is at most $(2 b^{p-1})^{ij/p}$. Thus the total for $ij\le\theta k^2$ is at most $4^k b^{k^2/(2p)}$. If the maximum in (14) were at most $b-\epsilon$ infinitely often, the other terms would sum to at most
$4^k\max(1,(b^{p-1}(b-\epsilon))^{1/p})^{k^2}$ there, contradicting (15). This proves (14).

At the half endpoint the parameters $r$ may tend to one **after** taking limits. For example, with $p=2$ one may replace the lower shape cutoff by $k/5$ for $r$ sufficiently close to one. The maximum in (14) must then tend to two. Failure of this requirement implies a strict half gap in the specified orientation. The rectangular argument by itself does not give the same rate on the single sequence of square shapes.

## 10. Padding back to squares

There is nevertheless a square criterion in the with-replacement convention. It uses vectors supported mainly on repeated coordinates, so it is distinct from §9. In (13) use only the shapes $k,k$. Then
$$
      \liminf_{k\to\infty}
        \left(\limsup_n M_{k,k,p}(n)\right)^{1/k^2}
                   \ \ge\ 1+\left(\frac{\delta}{1-\delta}\right)^p .
                                                                    \tag{16}
$$
In a full table this uses just the one unweighted centered operator for each $k$.

For $u\ge2$ fixed take on $u$ copies of a part the unit vector
$f_u=n^{(u-1)/2}1_{\{x_1=\cdots=x_u\}}$ and normalize its projection onto the product mean-zero space to get $g_u$. Averaging out any one coordinate of $f_u$ has squared norm $1/n$. Thus $\|g_u-f_u\|_2=O_u(n^{-1/2})$. For every host matching of density $d_s^T=|M_s|/n$, the pairing of the two such vectors on its simultaneous $u$-fold pullback is
$$
                              d_s^T+O_u(n^{-1/2}).
$$
Indeed it equals $d_s^T$ on $f_u$, and each partial pullback is a contraction. This estimate includes empty matchings.

Start the expansion in (15) at shape $k-2,k-2$ with the extra label weight $(d_s^T)^2$. The lower bound only loses a constant, since on the selected labels $d_s^T\ge c_1$. For any group of nonisolated coordinates of shape $i,j$, the reduced operator has weight $(d_s^T)^{2(k-2)-i-j+2}$. Embed the two reduced mean-zero spaces isometrically by tensoring with $g_{k-i},g_{k-j}$ on the unused positions, in the transposed order on the other side. The two padding pairings supply the last two powers up to $o(1)$ in operator norm for fixed $k$. The other $2(k-2)-i-j$ powers are an allowed weight in (13) on the square. Thus in (15) with starting side $k-2$ replace every moment inside the sum by the upper bound $\limsup_n M_{k,k,p}(n)$ using rank approximation. The sum of the binomial coefficients is at most $4^{k-2}$ and $b^{ij/p'}\le b^{(k-2)^2/p'}$. Taking roots first in the resulting inequality and then sending $r$ to the endpoint gives (16). This argument uses no identification of the spectra on tuples with and without repetitions.
