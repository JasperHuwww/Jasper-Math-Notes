# Endpoint laws and large singular modes of the synchronized walk

[PROOF, provisional hand proof] We work in the half regime, $N=o(n^3)$. The support result extends [rectangle residuals §7](rectangle-residuals.md) to all fixed lengths. The rank test uses the same operator as [pair walk spectrum §1](pair-walk-spectrum.md) but different probes. Here the two axes of a probe are the **two positions** of the synchronized walk. Compare the one-vertex laws of [sparse walks](ramsey/sparse-walks.md).

## 1. Endpoint mass

Write $P_j:X\to Z$ for the partial matching of label $j\in Y$, $T_j$ for its inverse. Use a directed graph $D(j,e)$ of label pairs with
$$
                      \mathbb E_{j,e} D(j,e)K_3(j,e)=o(1).
$$
All expectations use full denominators. In particular with $H(e,v)F(x,e)H(j,v)F(x,j)D(j,e)=1$,
$$
                   g(T_j v,P_e x)=-g(T_e v,P_j x)                 \tag{1}
$$
apart from $o(n^4)$ choices. This follows by the two single-cross cuts at each pair of labels as in rectangle residuals (3). The graph need not be symmetric.

Start a path at $(y,r)\in X^2$ and apply the same labels $j_1,\ldots,j_l$ to the two positions, alternating forward and inverse, requiring all evaluations to exist. Denote the states by $(y_i,r_i)$, including $(y_0,r_0)=(y,r)$. Take any fixed $l\ge 1$. For any selected list of paths (each starting state and word used at most once) write
$$
 \begin{split}
 d(\mathbf j)&=\mathbb E_e\prod_{i=1}^l D(j_i,e),\\
 A(\xi,\eta)&=n^{-l}\#\{\text{listed paths from }\xi\text{ to }\eta\}.
 \end{split}
$$
For each fixed $C<\infty$ we claim
$$
       \boxed{\quad n^{-l-2}\sum_{\text{list}}
                  d(\mathbf j)\,1_{\{A(\xi,\eta)\le C/n^2\}}
                         =o(1).\quad}                             \tag{2}
$$
For $l=1$ the count in each nonempty entry is one, so the assertion is vacuous. For $l=2$ one can select one representative per ordered tuple on a given codegree level as in rectangle residuals (14). At greater lengths the statement concerns **mass** and need not bound the full support. The statement also holds starting on $Z^2$ by transposition.

## 2. Activating a path

Suppose a sublist has positive mass with weight $d(\mathbf j)$. Introduce the uniform test $e$, retaining all the $D(j_i,e)$ masks. With positive mass one can simultaneously require
$$
           F(y_i,e)=1\quad(i\ \text{even}), \qquad
           H(e,r_i)=1\quad(i\ \text{odd}).                       \tag{3}
$$
Here and in the proof of (2) we use [moving glue §§3–4](ramsey/moving-glue.md). For independent free position coordinates and an independent test, a partial output whose atoms are at most $C'/n$ conditional on each separate group seen by a mask admits either shadow sign on every restriction of positive full mass. The whole position can be thinned before the tests. The atoms are calculated with zero mass on an undefined position.

Start with positions $(y,r,\mathbf j)$ under product law, always allowing the full list restriction. For the odd $i$ in increasing order insert $H(e,r_i)$. The output $r_i$ is injective in $r$ given the word, and injective in $j_i$ given $r$ and the earlier letters. All previous odd tests use only the latter group, all selector masks only the word. Then insert the even tests, also in increasing order starting with zero. Now each output $y_i$ is injective in $y$ conditional on $(r,\mathbf j)$, which sees all odd tests and selectors. For $i>0$ the output is injective in $j_i$ given $y$ and the earlier letters, the group of the previous even tests. At zero there are no previous even tests. These are atom bounds on the unrestricted product before thinning. All other inputs may be integrated out. This proves (3). In fact every fixed sign choice in (3) works for the activation assertion alone.

On (3) set
$$
 V_e(y_i,r_i)=g(r_i,P_e y_i)\quad(i\text{ even}),\qquad
 W_e(y_i,r_i)=g(T_e r_i,y_i)\quad(i\text{ odd}).
$$
The successive values negate by (1). For each step fix the other $l-1$ letters. The row on the first track at the even end and the symbol on the second at the odd end recover the starting state by partial injections once the step letter is given. Thus each error has at most $n^{l-1}$ lifts. With the full denominator $n^{l+3}$ the final value therefore equals $(-1)^l V_e(y,r)$ outside negligible mass.

## 3. Recovering a last letter

If (2) fails, use the sublist in its indicator and apply §2. Consider first even $l$. Fix the terminal first row $x=y_l$. Use product inputs $y,r$ and the prefix $\mathbf b=(j_1,\ldots,j_{l-1})$. Recover $j_l$ by $P_{j_l}x=y_{l-1}$ and output $a=r_l=T_{j_l}r_{l-1}$. These free coordinates together with $x$ recover the whole path and preserve the original denominator. Use the independent test $P_e x$, recovering $e$ on its domain. On a positive mass the predicted output sign is $g(r,P_e y)$.

The input groups for the masks, apart from the test, have the following bounds.

* Given $(y,r)$, which sees the predicted sign, any $a$ has mass at most $C/n$ by (2)'s cutoff, since there are $n^{l-1}$ possible prefixes and each surviving endpoint has at most $C n^{l-2}$ paths.
* Given $(y,\mathbf b)$, which sees the even tests and the entire word, the output is injective in $r$.
* Given $(r,\mathbf b)$, which sees all odd tests, the output is injective in $y$. Indeed $y$ changes $y_{l-1}$ injectively and hence changes $j_l$ injectively at fixed $x$. Applying the resulting inverse letter to the fixed $r_{l-1}$ is again injective.

For odd $l$ fix instead the terminal second symbol $v=r_l$. Recover $j_l$ from $P_{j_l}r_{l-1}=v$ and output $u=y_l=P_{j_l}y_{l-1}$ with independent test $T_e v$. The predicted sign is $-g(r,P_e y)$. The first atom bound is unchanged. Given $(r,\mathbf b)$ the word is determined, all odd tests are seen and the output is injective in $y$. Given $(y,\mathbf b)$ all even tests are seen and the output is injective in $r$ through the last letter. The recovered test index in both cases is a partial injection, with all unused test points discarded.

Choose the fixed terminal coordinate with positive remaining mass and negligible error, possible by the full-denominator estimates. Split by the predicted sign. On a positive part, moving glue gives positive mass with the wrong output sign, a contradiction. This proves (2).

## 4. Neighbourhood walks

Put $C_e=\{j:D(j,e)=1\}$. Define $M_j$ to be the partial permutation with $(M_j v)(x)=v(P_j x)$ and zero elsewhere. For $J\subseteq Y$ put
$$
          L_J=n^{-1}\sum_{j\in J}M_j^{\otimes 2},\qquad
          A_{J,2h}=(L_J L_J^*)^h,\qquad A_{J,2h+1}=A_{J,2h}L_J .
$$
These are ordinary matrices with ordinary products, including pairs of equal vertices. Then
$$
 \mathbb E_e n^{-2}\sum_{\xi,\eta}
       A_{C_e,l}(\xi,\eta)\,
             1_{\{A_{C_e,l}(\xi,\eta)\le C/n^2\}}=o(1)            \tag{4}
$$
for every fixed $l,C$. Indeed apply (2) with the full path list and a larger fixed cutoff $B$. The uniformly light entries cost $o(1)$ on averaging the neighbourhoods. There are at most $n^4/B$ remaining endpoint pairs since the full matrix has row sums at most one. For each $e$ these contribute at most $C/B$ to (4). Send $B$ to infinity. The same proof allows any path selections depending separately on $e$ within its neighbourhood, even after the endpoint pairs are seen.

In particular on neighbourhoods of density at least $\delta>0$ the sums $\sum_i\sigma_i(L_{C_e})^p$ tend to infinity in probability for every fixed $p>0$, even after deleting boundedly many terms. To see this take $l=2h$ with $4h\ge p$. The total mass of $L_J$ in units of $n^2$ is $|J|/(4n)+o(1)$ by the degree cuts. Jensen on the spectral measure at the constant vector gives total mass at least $(\delta/4-o(1))^{2h}$ for $A_{J,2h}$. By (4) all but negligible mass in probability is on entries above $C/n^2$, hence the sum of their squares is at least $C((\delta/4)^{2h}-o(1))$ in probability. Use the identity $\|A_{J,2h}\|_{\mathrm{HS}}^2=\sum_i\sigma_i(L_J)^{4h}$ and contractivity. The statement in probability means that for every fixed upper bound, the fraction of all $e$ satisfying the density condition but failing that bound tends to zero.

For $D=1_{J\times I}$ with both sets dense the result holds on $J$ without averaging. A distinct obstruction at a **fixed** singular threshold is given next.

## 5. A fixed singular threshold

For a letter set $J$ and $t=2,4$ let
$$
      L_J^{(t)}=\mathbb E_{j\in Y}1_J(j) M_j^{\otimes t},\qquad
      p_J^{(t)}(b)=\#\{i:\sigma_i(L_J^{(t)})>b\}.
$$
Thus $L_J^{(2)}=L_J$. With $B_g(r)=\sum_{i\le\lceil r\rceil}\sigma_i(g/n)^2$, the following are consequences of the small count hypothesis in §1. All ranks are capped at $n$ when testing $g$.

* On any rectangle $J\times I$ contained in $D$, with $|J|/n\ge\rho>0$ and $|I|/n$ bounded below, take $t=2$, $0<b<\rho/8$.
* For any $J$ with $\mathbb E_{j,e}1_J(j)D(j,e)\ge\delta>0$ take $t=4$, $0<b<\delta/64$. Here there need not be any positive rectangle contained in $D$.

In either case for every $A_n\to\infty$,
$$
            \boxed{\quad B_g\big(A_n(1+p_J^{(t)}(b))\big)
                                       =1-o(1).\quad}             \tag{5}
$$
In particular for each fixed $0<\epsilon<1$ one has $p_J^{(t)}(b)=\Omega(d_\epsilon)$ with $d_\epsilon=\min\{i:B_g(i)\ge1-\epsilon\}\to\infty$. The implicit lower bound follows by a contrary subsequence and a sufficiently slow $A_n$.

For example, if $\liminf n^{-2}\#D>0$, then for some fixed $b>0$ the four-position conclusion holds on $J=Y$. One can also apply it in probability to $J=C_{e_0}$ with $|C_{e_0}|\ge\gamma n$ for fixed $\gamma>0$, choosing $b$ according to the allowed exceptional proportion. Indeed, labels $j$ of outgoing degree below $\theta n$ have expected intersection at most $\theta n$ with $C_{e_0}$. Except for a fraction $2\theta/\gamma$, at least $\gamma n/2$ labels of the neighbourhood have degree at least $\theta n$, so take $\delta=\gamma\theta/2$. This last argument does not give a two-position threshold on arbitrary neighbourhoods.

### 5.1. Residuals on a pair of labels

Suppose (5) fails. Choose a separated rank $k$ with $1+p_J^{(t)}(b)=o(k)$ below the indicated budget, exactly as in [rectangle residuals §5](rectangle-residuals.md). Write $U=g-g^{[k]}$ on the entry scale, $\tau=1-B_g(k)$ bounded below, $\lambda=\sigma_{k+1}(g/n)$, so $\sqrt k\lambda=o(1)$. Each row and column of $U$ has probability norm at most one. For each probe $e$ define the matrices
$$
      V_e(x,a)=F(x,e) U(a,P_e x),\qquad
      W_e(u,v)=H(e,v) U(T_e v,u),
$$
with missing values padded by zero. Use probability vector inner products on both pair spaces. The column and row energy spread of $U$ from [adaptive triangles §2](adaptive-triangles.md) gives
$$
               \|V_e\|_2^2,\ \|W_e\|_2^2
                         =\tau/2+o_{L^1(e)}(1),                 \tag{6}
$$
since the column and row sums are restricted to $B_e,A_e$ respectively, of typical density $1/2$. Both norms are at most one. We claim
$$
       c_{je}=\langle V_e,M_j^{\otimes2} W_e\rangle,\qquad
           \mathbb E_{j,e}D(j,e)|c_{je}+\tau/16|=o(1).            \tag{7}
$$
Indeed in this product put $a=T_j v$, $u=P_j x$. On the active rectangle (1) holds also for $U$ up to vanishing full mean square, by the rank versus operator argument of [rectangle residuals §2](rectangle-residuals.md) on the selected label pairs. Cauchy therefore replaces the product by $-U(a,P_e x)^2$ there.

For completeness the remaining normalized square sum is $\tau/16+o_{L^1(j,e)}(1)$ **before** imposing $D$. At fixed $j,e$ it is the average of $U^2$ on the rectangle
$$
       \{a\in A_j:P_j a\in B_e\}\ \times\ P_e(A_e\cap A_j).
$$
Replace $U^2$ by $Ug$ at cost $\sqrt k\lambda$ by pairing the two projections with separate row and column weights. For fixed $e,a$ replace $F(x,j)$ by $1/2$ in the $x$ average against $F(x,e)(Ug)(a,P_e x)$. Its row norm is at most one, so the error in mean absolute value over $j$ is at most $\|f/n\|_{\rm op}=o(1)$. Then replace $H(e,z)$ by $1/2$ in the $z=P_e x$ average by the same argument over $e$ at fixed $a$. The row average of $Ug$ is $\tau+o_{L^1(a)}(1)$ by orthogonality and energy spread. The remaining set of $a$ has density $|B_j\cap B_e|/n=1/4+o_{L^1(j,e)}(1)$, proving the claim.

### 5.2. The projection budget

For any unit vector $Z$ on $X^2$ we have
$$
                        \mathbb E_e|\langle Z,V_e\rangle|^2
                                     \le \lambda^2.              \tag{8}
$$
Apply Jensen over $x$, then use the injective map $e\mapsto P_e x$ at each $x$ to bound the inner sum by $\lambda^2\|Z(x,\cdot)\|_2^2$. The same covariance bound holds for $V_e^{\otimes2}$ on $X^4$. Indeed in the positive semidefinite order the outer product of this tensor square with itself is at most $|V_e\rangle\langle V_e|\otimes {\rm Id}$ because $\|V_e\|\le1$. For any orthogonal projection of rank $p$ on the appropriate range space the mean squared length captured is thus at most $p\lambda^2$.

Let $p=p_J^{(t)}(b)$. The contribution of the large singular modes of $L_J^{(t)}$ to the tested pairing, averaged in $e$ with any weights of absolute value at most one, is therefore bounded by $\sqrt p\,\lambda=o(1)$. Here the input probes are $W_e$ or $W_e^{\otimes2}$ and the output probes $V_e$ or $V_e^{\otimes2}$. The whole operator has norm at most one. For $t=2$ take weights $1_I$. Equations (6) and (7) now give
$$
       \frac{|I|}{n}\frac{\rho\tau}{16}
       \ \le\ \left|\mathbb E_{j,e}1_J(j)1_I(e)c_{je}\right|+o(1)
       \ \le\ b\frac{|I|}{n}\frac{\tau}{2}+o(1).
$$
For $t=4$ the identity on the **same letter** gives the square $c_{je}^2$. Take all $e$ and use nonnegativity to drop the unselected part only in the lower bound. Then
$$
           \frac{\delta\tau^2}{256}
              \ \le\ \mathbb E_{j,e}1_J(j)c_{je}^2+o(1)
              \ \le\ b\,\frac{\tau^2}{4}+o(1).
$$
Both estimates are impossible at the stated thresholds. This proves (5). The proofs use negligibility of the bad swaps only on $D$ and do not claim that a near-extremal total count follows from the indicated singular spectrum.

## 6. A positive fraction of the paths must have many copies

The count in (5) alone gives a lower bound on higher moments. There is also a frequency statement which is not an immediate consequence of those moments. Use the same two cases $t=2,4$ of §5 and put $A=L_J^{(t)}$. Let $A_l$ take $l$ alternating steps starting at $X^t$, so $A_1=A,\ A_2=AA^*$ and so on. With $0<\epsilon<1$ fixed and $d=d_\epsilon$, there is $c>0$ depending on the fixed length and the lower bounds such that
$$
     \boxed{\quad n^{-t}\sum_{\xi,\eta}
                  A_l(\xi,\eta)\,1_{\{n^t A_l(\xi,\eta)\ge c d\}}
                           \ge c.\quad}                           \tag{9}
$$
This holds for all sufficiently large orders, also starting at $Z^t$. For $t=2$ this means a positive proportion of the walks have at least $c d n^{l-2}$ paths with precisely the same two end states. All counts include the original path. For $l<t$ the conclusion itself follows from integrality and density.

### 6.1. A positivity to mass argument

Here is a useful general test. Let $A$ be nonnegative and doubly substochastic between two finite sets of equal size $m$. Let $v_e,w_e$ be probes on the output and input with
$$
 \|v_e\|_2,\ \|w_e\|_2\le 1,\qquad
 \sup_{\xi,\eta}\mathbb E_e|v_e(\xi)w_e(\eta)|\le 1,\qquad
 \mathbb E_e|\langle Z,v_e\rangle|^2\le\lambda^2\|Z\|_2^2.
                                                                    \tag{10}
$$
All norms here use probability on their own sets. Suppose for weights $|\beta_e|\le1$ that
$$
            |\mathbb E_e\beta_e\langle v_e,A w_e\rangle|
                                      \ge \gamma>0 .
$$
For fixed $l$ choose a positive integer $h$ with $2h+1\ge l$. For an integer $B\ge1$ put
$$
       Q(s)=s[1-(1-s^2)^B]^h=\sum_{i\ge h}q_i s^{2i+1}.
$$
On $[0,1]$ one has $|Q(s)-s|\le hs(1-s^2)^B\le h/\sqrt{2B+1}$. Choose $B$ so this is below $\gamma/2$. Apply the polynomial on the singular values, i.e. replace $A$ by $\sum q_i A_{2i+1}$. At least one of the tested odd lengths $2i+1$ now has absolute pairing at least $\gamma'=\gamma/(2\sum |q_i|)$.

Split $A_l$ at entries $M/m$, with positive $M$. The light matrix has ordinary squared Hilbert-Schmidt norm at most $M$, since the entry sum is at most $m$. Propagate it through the remaining steps by multiplication on the right, which cannot increase that norm. By (10), Cauchy bounds the absolute contribution of this propagated part by $\sqrt M\lambda$. In detail, the expected squared norm of its adjoint applied to $v_e$ is bounded by the squared Hilbert-Schmidt norm times $\lambda^2$. The remaining part propagates nonnegatively, with total sum no larger than before propagation. By the pointwise condition in (10), its absolute pairing is at most its initial sum divided by $m$. Consequently
$$
            m^{-1}\sum_{A_l(\xi,\eta)>M/m} A_l(\xi,\eta)
                                \ge \gamma'-\sqrt M\lambda .     \tag{11}
$$
An unweighted trace argument could lose this mass information.

### 6.2. Applying the test

Suppose (9) fails. On a subsequence take $M\ge1$ with $M=o(d)$ and mass above $M/n^t$ tending to zero. This follows by diagonalizing the failed constants, since $d\to\infty$ by cut. Choose a separated rank $M\ll k<d$ with $M/k\to0$, as in §5. Use $U,\tau,\lambda$ of §5 with $\tau\ge\epsilon$. Denote the probes in (6) by $V_e[U],W_e[U]$ and likewise for $g$.

In (7) one may replace $W_e[U]$ by $W_e[g]$. Indeed pair the residual in the first factor with the added rank-$k$ term on the other side. At fixed $j,e$ both arguments are separate partial injections on $x,v$, so this costs at most $\sqrt k\lambda$ uniformly. For $t=2$ use $v_e=V_e[U], w_e=W_e[g]$ and $\beta_e=1_I(e)$. For $t=4$ take their tensor squares and $\beta_e=1$. The pairing in the second case is a square averaged over labels, as in §5.2. In either case it has magnitude bounded below. The covariance condition holds by (8), and $|W_e[g]|\le1$. The crucial pointwise condition holds even for the tensor square because for every $(x,a)$
$$
             \mathbb E_e V_e[U](x,a)^2
                  \le\mathbb E_z U(a,z)^2\le1
$$
by injectivity, and two such factors are covered by Cauchy in $e$. This asymmetric choice avoids a fourth moment assumption on $U$. Equation (11) gives a contradiction since $\sqrt M\lambda=o(1)$. For the reverse orientation apply the same proof to the transposed host, interchanging the two positions of the pair states if needed.

## 7. Arbitrary thinning on the two-position graph

Assume the first case of §5 with $J\times I\subseteq D$ and put $\alpha=|I|/n$. Retain **any** dense set of single transitions of $L_J$, specified by a binary mark $B(x,a,j)$ supported on $j\in J$, $x,a\in A_j$, of mean $\theta$ bounded below in units $n^3$. Let $A$ now be the thinned matrix, keeping the normalization $1/n$ on retained entries. Then (9) holds for walks in this matrix with their **own** multiplicities, provided
$$
                1-\epsilon<\liminf\alpha .                       \tag{12}
$$
It holds for every fixed $\epsilon>0$ below one if $G_I$ meets every dense rectangle as in [rectangle fractions §1](ramsey/rectangle-fractions.md). In particular this stronger version works for all labels with global negligible reversal count.

To check the needed pairing in §6.2 use exactly the two-position mixed probes there. Put $w(x,a)=\mathbb E_j B(x,a,j)$. By (1) and Cauchy, with $J_U=Ug$ entrywise, the pairing is
$$
 \begin{split}
 \mathbb E_e1_I(e)\langle V_e[U], A W_e[g]\rangle
    &=-\mathbb E_{x,a,j,e} B(x,a,j)1_I(e)F(x,e)
                              H(e,P_j a)J_U(a,P_e x)+o(1)\\
    &=-\tfrac12\mathbb E_{x,a,z}w(x,a)G_I(x,z)J_U(a,z)+o(1)\\
    &=-\tfrac12\mathbb E_{x,a,z}w(x,a)G_I(x,z)U(a,z)^2+o(1).      \tag{13}
 \end{split}
$$
For the second line fix $x,a$ and use the cut operator estimate on $H-1/2$ pulled back by $j\mapsto P_j a$. The other vector on $e$ has norm at most one by injectivity at $x$. For the third line keep $x$ fixed for the rank estimate. The same replacement is valid with the head $D_k=g^{[k]}$ in place of $U$. By domination $G_I\le G$,
$$
    \mathbb E w G_I D_k^2\le\mathbb E w G D_k^2
                         =\theta B_g(k)/2+o(1).
$$
Indeed replace $D_k^2$ by $gD_k$, use the cut operator bound on $G-1/2$ at fixed $a$, and then row energy spread. Also $\mathbb E w G_I=\theta\alpha/2+o(1)$ by the degree cuts. The triangle inequality in the weighted norm for $g=U+D_k$ gives a fixed positive lower bound on $\mathbb E w G_I U^2$ under (12). Alternatively for a positive fraction of $a$ both $\mathbb E_x w(x,a)$ and $\mathbb E_z |U(a,z)|$ are bounded below, the latter by the row mean of $Ug$. Thresholding these two functions gives two dense sets by their norm bounds. The stated dense rectangle assumption therefore gives the same positive lower bound. Now (11) applies as in §6.2. For the other starting side transpose both the host and the marked matrix, using the same hypothesis on $G_I$.

In particular, under (12), in the full $J$ walk for each fixed $l$ and every $\eta>0$ there is $c>0$ such that all but $\eta n^3$ of the eligible first transitions have at least $c n^{l-1}$ continuations to endpoint pairs of full multiplicity at least $c d n^{l-2}$. Indeed otherwise take a contrary sequence with $c\downarrow0$ and use exactly the exceptional transitions as $B$ in every step, in reverse on the even steps. Their own multiplicities cannot exceed the full ones. This contradicts (9). The same holds for any specified step by the same restriction on the whole walk and reversing the indicated transition if required. This argument does not assert such a bound after specifying every other letter of a walk.

## 8. Products at a shared vertex

Here take $D\supseteq J\times I$ with both sides dense as in §5. Put $\rho=|J|/n$, $\alpha=|I|/n$. Let $r=r_n$ satisfy
$$
                      p_J^{(2)}(b)=o(r)
             \qquad\text{for every fixed }b>0.                   \tag{14}
$$
This is stronger than the hypothesis at a single threshold in §5, but controls **all fixed products at the same rank**. Write $T_r$ for the squared probability Frobenius error of the best rank-$r$ approximation, rounding up. At each $x$ put $Z_x=\{P_e x:e\in I,\ x\in A_e\}$. For every fixed $h\ge1$ we have
$$
 \mathbb E_x T_r\left(
      \left[\prod_{i=1}^h 1_{Z_x}(z_i)g(a,z_i)\right]_
                                 {a\mid(z_1,\ldots,z_h)}
                       \right)=o(1).                              \tag{15}
$$
The denominator for this matrix is $n^{h+1}$. On typical $x$ the set $Z_x$ has size $(\alpha/2+o(1))n$. Transposing gives a statement on columns with the same rank. If
$$
     \lim_{\eta\downarrow0}\limsup_n
        \Pr_{\mathbf z}\left[\mathbb E_x\prod_{i=1}^hG_I(x,z_i)
                                               \le\eta\right]=0,  \tag{16}
$$
we may drop all the $1_{Z_x}$ in (15). In particular $I=Y$ works by the cut of $G$. On all labels, where $K(Y)=o(1)$, one can take $r=o(n)$ in (14) since $\sum_i\sigma_i(L_Y)^4=o(n)$ by the ordinary octahedron estimate of [octahedron diamonds §1](ramsey/octahedron-diamonds.md). More generally $r$ may dominate any one fixed positive spectral moment of $L_J$ by a factor tending to infinity. These are simultaneous statements at each fixed degree. They imply no uniform control at growing degree.

**Proof.** Write $V_{\mathbf e}$ for the pointwise product of $V_{e_i}[g]$ and $W_{\mathbf e}$ for the product of $W_{e_i}[g]$. Average the $h$ letters independently with the original full denominator, keeping $\mathbf e\in I^h$. For $\prod_i F(x,e_i)=1$,
$$
  (L_J W_{\mathbf e})(x,a)
      =(-1)^h V_{\mathbf e}(x,a)
          \mathbb E_j 1_J(j) F(x,j)F(a,j)\prod_i H(e_i,P_j a)
          +o_{L^2}(1).                                           \tag{17}
$$
Each swap error in (1) lifts with bounded normalized load by fixing $j$ and changing $a$ to $v=P_j a$. All factors are bounded. The coefficient on the right is $\rho\,2^{-h-2}+o_{L^2}(1)$ on the full product. Indeed remove each $H(e_i,P_j a)$ by its cut operator bound at fixed $x,a$ and other letters, using $j\mapsto P_j a$ injective. The remaining two-star estimate follows by the cut of $F$. Restrict the error afterwards.

Replace $L_J$ by a rank-$p_J^{(2)}(b)$ truncation leaving operator error at most $b$. Each $W_{\mathbf e}$ has norm at most one. For **fixed $x$**, evaluation in $x$ of the truncated output has rank at most $p_J^{(2)}(b)$ across $a\mid\mathbf e$, and restricting to active $\mathbf e\in I^h$ is just a column filter at this $x$. Average the error over $x$ before using the operator bound. Now $e_i\mapsto P_{e_i}x$ on this domain simply relabels the columns, including zero padding. Thus the mean error in (15) at that rank is at most $(2^{h+2}b/\rho)^2+o(1)$, by the triangle inequality in $L^2$ before squaring. First fix $b$ and then let it decrease.

Under (16) sample $m$ independent $x$ and on each column tuple take the first successful approximation, using zero if none succeeds. The rank is at most $m p_J^{(2)}(b)$, irrespective of how a first success is assigned to the columns. The expected error is at most $m$ times the previous bound plus the expected uncovered fraction, which is at most $\Pr[\mathbb E_x\prod_i G_I(x,z_i)\le\eta]+(1-\eta)^m$. For a given tolerance choose $\eta,m$ first, then $b$, and use (14) to fit the budget. This proves the unmasked assertion. No product of the ranks is involved.

Equivalently, on the full product the singular energies in question are the eigenvalues of the $n\times n$ positive semidefinite matrix
$$
                  n^{-1}\left[\left(\mathbb E_z
                          g(a,z)g(a',z)\right)^h\right]_{a,a'} .
$$
Here the power is entrywise. Pairwise small inner products alone do not rule out sublinear effective rank for each fixed power.

## 9. Finite accounting and extensions

[DATA] [Integer checks](code/check_codex_synchronized_support.py) in both orientations on 30 tables covered 365,121 paths of lengths up to six, including repeats. There were 409,868 active path-test records, 287,662 with nonzero terminal error. The script checked the two terminal injections, charge per swap, neighbourhood walks and 564 threshold splits. It also checked 1,284 squares in §5.2. A second 30 tables gave 630 prefix propagations for §6, the signed regrouping in §7 and 67,464 products of degrees one to three in §8. The tests retain all swap errors. No spectral limit or removal argument is verified by them.

The parallel [commuting residuals (10)](ramsey/commuting-residuals.md) improves (12) in the case $I=S$ and $J\subseteq S$ with $K(S)=o(1)$. If $\rho_*$ denotes the supremal attainable limiting density of such a square, $1-\epsilon<\liminf |S|/(n\rho_*)$ suffices by the last expression of (13). This does not address (16) for higher products. For a finite restriction on their ranks see [tensor slices](tensor-slices.md).
