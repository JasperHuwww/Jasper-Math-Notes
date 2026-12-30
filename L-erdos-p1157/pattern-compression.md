# Pattern compression at every positive density

[PROOF, local draft] This connects [negative energy](negative-energy.md), [half walks](half-walks.md) and [centred returns](centred-returns.md). It works directly with arbitrary partial Latin squares. In particular **every one** of the four signed two-pair statistics in §6 of the centred-returns note is necessary at every fixed positive density. The proof uses a negative identity on each matching in cut norm. It gives a compression of a walk, which is weaker than an approximate invariant subspace.

## 1. Statement

Consider a sequence of partial Latin squares with parts of size $n\to\infty$ and at least $\kappa n^2$ edges. Fix an orientation in which the number of ordered boxes, including trivial boxes, is $o(n^3)$. Use $F$ for the row-column occupancy, and $M_s$ for the partial matching from rows to columns at symbol $s$. For fixed $a,b\ge1$ let $W_{a,b}$ be the average matching pullback on ordered distinct rows and columns as in [half-walks §2](half-walks.md), mapping functions on $b$ rows and $a$ columns to functions on $a$ rows and $b$ columns. Undefined moves act by zero. The adjoint is $W_{b,a}$.

**Theorem.** For any fixed finite list of shapes there is a constant $c>0$ depending only on the list and $\kappa$ with the following conclusions. On a suitable subsequence one positive constant, allowed to depend on the subsequence, works for **all** fixed shapes.

* $W_{a,b}$ has at least $2^{ab}$ singular values at least $c^{ab}-o(1)$.
* For $a=b=k$, at least $2^{k^2-1}$ eigenvalues are at least $c^{k^2}-o(1)$ and at least as many are at most $-c^{k^2}+o(1)$. Among the modes associated to permutation matrices one can replace $c^{k^2}$ by $c^k$ in the compression estimate below.
* Write $W=W_{2,2}$ and use the separately symmetric and antisymmetric, separately centred projections $E_{\sigma\tau}$ of [centred-returns §6](centred-returns.md). For each fixed $l\ge1$,
$$
\liminf\mathcal R_l^{\sigma\tau}\ \ge\ m_{\sigma\tau}\,c^{8l},
\qquad (m_{++},m_{+-},m_{-+},m_{--})=(3,1,1,2).
\tag{1}
$$
This holds also with the two-half restriction there. In particular the $++$ and $--$ spaces each support **both** a positive and a negative direction for the one-step quadratic form at a fixed gap from zero. The symmetric space supports at least two positive directions.

Only the single orientation with few boxes is needed. When there are $o(n^3)$ configurations the conclusions hold in every orientation. We prove them using a sequence of predictors chosen after passing to subsequences. All assertions not involving the predictors then follow on the original sequence by the subsequence principle.

## 2. A slowly refined predictor with positive crossed mass

Here the cut norm is normalized by $n^2$, and the $L^p$ norms use uniform probability. For each $n$ choose nested two-sided vertex partitions by the following rule. For $j=1,2,\ldots$, refine the preceding partition until the block-mean predictor $P_j$ satisfies $\|F-P_j\|_{\rm cut}\le1/j$. A witnessing rectangle splits both partitions and increases the squared norm of the predictor by more than $1/j^2$. Thus each fixed stage has at most $K_j$ parts per side, for a bound independent of $n$. Pass to a subsequence on which $\|P_j\|_2^2\to e_j$ for every $j$. For $J(n)\to\infty$ sufficiently slowly the predictor $P=P_{J(n)}$ and residual $Z=F-P$ have
$$
0\le P\le1,\qquad \|Z\|_{\rm cut}=o(1),\qquad
\lim_{j\to\infty}\limsup_n\|P-P_j\|_2=0.
\tag{2}
$$
Indeed ensure $\|P\|_2^2\to\lim_j e_j$ and use nested projections.

For a move at $s$ write $T_s(i,j)=(M_s^{-1}j,M_s i)$ and put zero outside its domain. Define
$$
L_s(i,j)=1_{\mathrm{dom}\, T_s}(i,j)\,P(i,j)P(T_s(i,j)),
\qquad \mathfrak b(P)=\mathbb E_{s,i,j}L_s(i,j).
$$
We can arrange
$$
\liminf_n\mathfrak b(P)\ge c>0 .
\tag{3}
$$
Here $c$ may depend on the subsequence. On each row part $X$ of stage $j$ write $P_j(i,h)=p_X(h)$ for $i\in X$, and $q_X$ for the actual density of $F$ on these rows. Set $r=|X|$. Restrict the sum defining $\mathfrak b$ to both matched rows lying in $X$. For $P_j$ this restricted sum before normalization equals
$$
\sum_s\left(\sum_{i\in X\cap\mathrm{dom}\,M_s}p_X(M_s i)\right)^2
 \ge q_X^4 r^2 n .
$$
The sum of the inner sums is $r\sum_h p_X(h)^2\ge rnq_X^2$, since $P_j$ is a two-sided block average. For $P$ the cost of the change in this restricted sum is at most $2r\sum_{X\times[n]}|P-P_j|$, by the matching property.

Put $b=\kappa/2$ and $\epsilon=b^4/8$. Take $j$ with $\|P-P_j\|_1<\kappa\epsilon/8$ eventually. Rows in parts with $q_X<b$ carry at most $\kappa n^2/2$ occupied cells. Parts with $r<\kappa n/(4K_j)$ carry at most $\kappa n^2/4$. Parts of mean error above $\epsilon$ contain at most $\kappa n^2/8$ cells. Thus a remaining part gives
$$
\liminf_n\mathfrak b(P)\ \ge\ 
(b^4-2\epsilon)\left(\frac{\kappa}{4K_j}\right)^2>0 .
\tag{4}
$$
At this point the positive number need only be uniform along the chosen subsequence. Section 5 explains uniformity for fixed shapes.


## 3. Negative cut identity on the same matchings

For functions on row-column cells write $K_s^T=K\circ T_s$ on the domain and zero otherwise. The superscript here denotes the matching move. We have
$$
\mathbb E_s\| Z Z_s^T + L_s\|_{\rm cut}=o(1).
\tag{5}
$$
Indeed $FF_s^T$ is nonnegative of mean $o(1)$ over $s,i,j$ by the box hypothesis, and
$$
Z Z_s^T + L_s=FF_s^T-ZP_s^T-PZ_s^T.
$$
Both mixed terms have vanishing cut norm on average. For fixed $j$, the function $(P_j)_s^T$ is a linear combination of at most $K_j^2$ rectangle indicators with coefficients in $[0,1]$. Thus the cut error for the first mixed term with $P_j$ is at most $K_j^2\|Z\|_{\rm cut}=o(1)$, **uniformly** in $s$. For the other, $\|Z_s^T\|_{\rm cut}\le\|Z\|_{\rm cut}$ because each matching is an injective partial permutation. Replacing $P_j$ by $P$ costs at most $\|P-P_j\|_1$ in either estimate for every $s$, so (2) proves (5).

This is an identity against rectangles chosen separately at each matching. In particular it upgrades a single global negative Rayleigh quotient to a nonpositive approximation on the specific angles used by the walk. It uses no restrictions or changes to the matching family.

## 4. All pattern coefficients

For a subset $D\subset[a]\times[b]$ write
$$
u_D(\mathbf i,\mathbf j)=\prod_{(p,q)\in D} Z(i_p,j_q)
$$
on distinct row and column tuples, including the empty product. All inner products below are normalized. For fixed shape these functions have norm at most one, and their mutual inner products for distinct $D$ are $o(1)$. Indeed one cell lies in just one pattern. Average that factor first, fixing all other vertices, which leaves bounded separate tests of its two endpoints. The signed cut cost is at most $4\|Z\|_{\rm cut}$. Sampling with replacement differs by $O_{a,b}(1/n)$ throughout.

For $D'\subset[b]\times[a]$ the key identity is
$$
\langle u_D,W_{a,b}u_{D'}\rangle =
\begin{cases}
o(1) & D'\ne D^t,\\
(-1)^{|D|} b_D+o(1)&D'=D^t ,
\end{cases}
\tag{6}
$$
where
$$
b_D=\mathbb E_{s,\mathbf i,\mathbf j}
 1_{\mathrm{all\ moves\ defined}}\prod_{(p,q)\in D} L_s(i_p,j_q)
$$
with independent sampling on all indices. For the first case, fix $s$. An unmatched factor is $Z$ or $Z_s^T$ on a cell and all other factors, including the domain indicators, split upon fixing the other coordinates. Both cut norms tend to zero uniformly. In the second case each occupied position contributes $ZZ_s^T$. Replace these products by $-L_s$ one by one using (5), fixing the other coordinates at each step. The total error is at most $4|D|\mathbb E_s\|ZZ_s^T+L_s\|_{\rm cut}+O_{a,b}(1/n)$. This proves (6).

In (6) the amplitudes have the lower bound
$$
b_D\ge\mathbb E_s t(K_{a,b},L_s)
 \ge\mathbb E_s(\mathbb E_{i,j} L_s(i,j))^{ab}
 \ge \mathfrak b(P)^{ab}.
\tag{7}
$$
Here $t(K_{a,b},L)$ is the independent average of the product over all $ab$ cells. Adding missing factors can only decrease the product, and the full product enforces the domain. For the second inequality first average the columns independently and use Jensen on the $b$-th power, then average the rows and apply Jensen on the $a$-th power. For a permutation pattern on $k$ rows and columns the $k$ factors are independent conditional on $s$, already enforcing the domain. This gives the sharper $\mathfrak b(P)^k$ bound. The amplitudes are invariant under row and column position permutations, and $b_D=b_{D^t}$ with the reversed shape, by the matching bijection.

## 5. Spectral consequences and quantifiers

Along the subsequence of §2 take $0<c<1$ strictly below the liminf in (3). Equations (6)–(7) and contraction show that each $u_D$ has norm bounded away from zero at each fixed shape. Normalize, then orthogonalize, changing the normalized vectors by $o(1)$ since the Gram matrix tends to the identity. The matrix of the walk between the two resulting subspaces is a signed transpose permutation with absolute coefficients at least $c^{ab}$, up to $o(1)$ in operator norm for each fixed shape. Division by the original norms cannot shrink a coefficient since both norms are at most one. The min-max principle gives the singular value assertion.

At square shape every two-cycle $D\leftrightarrow D^t$ gives one positive and one negative direction of this compression. For self-transpose patterns the sign is $(-1)^{|D|}$, and toggling a fixed diagonal position pairs the two signs. Thus the split is exactly even. The same calculation gives the sharper compression estimate for the subspace generated by permutation patterns, since it is closed under transposition. No assertion about invariance under the full walk is needed.

For $a=b=2$ keep the seven patterns meeting every vertex. They are $o(1)$ in normalized $L^2$ from their projections by $E=P_{\rm pair}\otimes P_{\rm pair}$ of [centred-returns §2](centred-returns.md). Indeed averaging any one coordinate involves one or two factors of $Z$. The mean square of the one-factor average tends to zero by the cut bound on line biases. For two factors it is bounded by the four-cycle density of $Z$ up to $O(1/n)$, which tends to zero by the same cut bound. Apply the projection argument of (7) of that note. These projected vectors can be orthonormalized **equivariantly** for the position swaps, by multiplying by the inverse square root of the normalized Gram matrix, which commutes with the swaps. Alternatively first take the signed sums of each orbit and orthogonalize within each type. The norms and $b_D$ are identical throughout each orbit.

The two matching patterns give one $++$ and one $--$ vector with positive quadratic form. The full rectangle gives a second positive $++$ vector. The orbit of the four patterns missing a corner gives one vector of each type. The two swaps on the missing corner are exchanged by transposition, and the sign in (6) is negative. Thus the $++$ and $--$ sums here both have negative quadratic form, while $+-$ and $-+$ are exchanged up to a sign. All these coefficients have absolute values at least $c^4-o(1)$. The matching vectors have the stronger $c^2-o(1)$ estimate.

Consequently $m_{\sigma\tau}$ orthonormal vectors $g$ of each indicated type have $\|Wg\|_2\ge c^4-o(1)$. By Jensen, $\|W^l g\|_2\ge\|Wg\|_2^l$. Replacing $W^l$ by the internally reduced $V_l$ of [centred-returns §2](centred-returns.md) costs $O_l(1/n)$ in operator norm. Summing squares gives (1) for both variants. In fact one can use $c^{4l}$ instead of $c^{8l}$ for the one matching contribution in each of $++$ and $--$.

For any fixed finite list of shapes one may choose the gap uniformly in $\kappa$ and the list. Indeed the assertions on each shape reduce to a finite list of strictly positive lower bounds for singular values, ordered positive and negative eigenvalues, and the one-step norms and quadratic forms on the indicated orthonormal families in the four types. The existence of such families with a prescribed lower bound is an assertion about the finite matrix alone. If the minimum achievable gap over this list could tend to zero with $n\to\infty$ and box density tending to zero, apply §§2–5 to that sequence and obtain a positive gap along a subsequence, a contradiction. Taking $c$ smaller than this gap if necessary gives the stated powers. The bounds for every fixed $l$ use the same one-step gap. This does not give a single uniform constant over all shapes on all sequences, since the stage $j$ in (4) can depend on the limiting energy profile.

## 6. Constant projection densities

If $F$ has vanishing cut discrepancy from a constant $\delta>0$, take $P=\delta$ directly in the proof. Let $d_s$ be the size of the $s$-matching divided by $n$. Then
$$
\|u_D\|_2^2=(\delta(1-\delta))^{|D|}+o(1),
\qquad b_D=\delta^{2|D|}\mathbb E_s d_s^{a+b}.
$$
The first formula follows by cut telescoping the identity $Z^2=(1-2\delta)Z+\delta(1-\delta)$. The second follows by counting the matching domains. Thus the normalized compression has coefficient
$$
\mathbb E_s d_s^{a+b}\left(-\frac{\delta}{1-\delta}\right)^{|D|}+o(1)
\tag{8}
$$
on the transpose pattern. At $\delta=1/2$ and concentrated degrees this recovers the sign and amplitude of the half-density calculation. At smaller densities the coefficient depends on the number of selected entries. The normalization is well-defined by the half cap or directly from the two cross marginals. No conclusion that the orthogonal component of the image is small follows from (8) alone.

In particular, at pair shape put $\rho=\delta/(1-\delta)$, $\beta=\lim\mathbb E_s d_s^4$ on a subsequence. The four lower bounds for length $2l$ in order $++,+-,-+,--$, divided by $\beta^{2l}$, are
$$
\rho^{4l}+\rho^{6l}+\rho^{8l},\quad
\rho^{6l},\quad \rho^{6l},\quad \rho^{4l}+\rho^{6l}.
$$
There is a strictly negative centred symmetric direction already at the three-corner term. The test in [centred-returns §6](centred-returns.md) by itself did not distinguish signs of the one-step spectrum.

## 7. Scope

This proof works for the walk of the **actual** partial square. In a separate host with a sparse marked set it applies to the partial matchings of the marks. Arbitrary host returns need not retain the same sign information. The ordinary vertex predictor in (2) is crucial to the mixed terms of (5). Allowing extra nonrectangular compatible colours in that identity requires a separate argument. The resulting many directions do not themselves contradict the dimension of the spaces or prove general BES(7,4).

