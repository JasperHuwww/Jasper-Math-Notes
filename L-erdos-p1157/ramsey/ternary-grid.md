# An angular obstruction on a ternary grid

[PROOF, provisional hand proof for independent review] Sections 1–4 rederive [ternary gap](ternary-gap.md), item 791, with a strengthened finite error inequality. The global statement for unordered blocks is weaker than [projective gap](projective-gap.md). The extensions here are the relative estimates and growing layers in §§5–6. It does not require the stronger half-regime endpoint results. It uses [half cap §1](../half-cap.md), [product steps §2](product-steps.md) and [binary factors §1](binary-factors.md).

## 1. Statement

Let $B$ be the coordinate product of any list of binary projective Steiner tables, of orders $b=2^r-1\ge3$, $n=\prod b$. Mark any subset $F$ of its ordered triples $(x,y,B(x,y))$. Write $\delta=|F|/n^2$. No symmetry of $F$ is required. For each of the three choices of common axis $s$, view the other two axes as the rows and columns. Test the cells
$$
          (x,y),\quad (u,y),\quad (x,v),\quad (u,v)
$$
where the middle two have common label $s$. Take the uniform law on the $n^3$ ordered outcomes, including the trivial ones. Write $Q_i$ for the probability of pattern $1111$ and $D_i$ for that of $0110$ in orientation $i$.

There are absolute constants $\epsilon,c>0$ such that
$$
           \delta\ge 1/2-\epsilon\quad\Longrightarrow\quad
                      \max_i Q_i\ge c.                            \tag{1}
$$
In particular $\Delta_{\rm bl}\le\Delta_{\rm all}<1/2$ in [one diagonal §4](one-diagonal.md), with no condition on the reciprocal tail. Above a fixed threshold strictly below half the unordered blocks there are $\Omega(n^3)$ distinct four-block sets spanning at most seven points. Indeed take all six orderings of each selected block, reducing the density by a factor $1-1/n$, and if necessary halve $\epsilon$ in that statement. By [cyclic subsquares §5](cyclic-subsquares.md), at most $n^2$ trivial outcomes are lost and the number of ordered descriptions per set is bounded. For invariant marks only one orientation needs to be **measured**, since the three counts agree by symmetry.

This does not prove (1) with a prescribed single orientation on a nonsymmetric mark. Neither a uniform positive-density theorem nor a strict gap on general Latin hosts follows. The [fixed-palette result](parallel-fillings.md) allows many smaller colours when they jointly cover nearly the full table. Here only the density of one subset is used.

## 2. A finite obstruction

Use the nine points of
$$
                 H=\{(i,j,k)\in\mathbb F_3^3:i+j+k=0\}.
$$
Each axis has three fibres of size three. Each unordered pair of distinct points sharing that axis determines the two crosses, by exchanging their other coordinates and completing in $H$. This gives nine tests per axis, with the given pair as middle cells. A test fails if the middle pair is marked and the two crosses have **equal** bits, i.e. the failure types are $1111$ and $0110$.

**Lemma.** A subset with no failures has at most three points.

Partition $H$ into fibres of $i-j$. Within one fibre the three points differ in every coordinate. Two points $p,q$ in different fibres share exactly one axis. Their crosses are two points in the remaining fibre, the omitted point being $-p-q$. This follows first for common $k$ by writing the pair as $(x+1,y),(x,y+1)$ in the first two coordinates, in either order. For the other choices use $i-j=j-k=k-i$ on $H$.

If two fibres are nonempty the third must therefore be nonempty as well. In this case each size is one or two. Two fibres of size two are impossible. Their negative sumset fills the third fibre, by pigeonhole in a set of size three. But in a fibre of size one every omitted point must be unmarked, and in a fibre of size two every omitted point must be marked. Neither permits the whole fibre as omissions. Finally suppose one fibre has two and the others have singletons $q,r$. Then $p=-q-r$ is marked in the doubleton, so $p,q$ omit the marked singleton $r$, a contradiction. This proves the lemma, including the case of a mark in a single fibre.

One can also use the finite inequality $m\le3+d+q$ where $m$ is the number of marks and $d,q$ count the failures of types $0110,1111$ among the 27 tests. See [the checker](check_ternary_grid.py) for exhaustive verification. Only the lemma and the elementary bound $m\le9$ are needed for (1).

## 3. One random image for all tests

On one binary factor use the six types of [one diagonal §1](one-diagonal.md). Replace all linearly independent outcomes $J$ by uniform off-diagonal constant outcomes $O$, with all other masses unchanged. In units $1/b^2$, the new type masses are
$$
            (T,O,A,D,C,J)=(1,(b-1)(b-2),b-1,b-1,b-1,0).          \tag{2}
$$
All conditional distributions within types are uniform. At $b=3$ this is the original distribution. Use the independent product of these laws. Write $\widetilde Q_i,\widetilde D_i$ for the corresponding probabilities. For either pattern separately and any axis,
$$
             Q_i=o(1)\implies\widetilde Q_i=o(1),\qquad
             D_i=o(1)\implies\widetilde D_i=o(1).                  \tag{3}
$$
Indeed [binary factors §1](binary-factors.md) uses at most three simultaneous replacements. In each, condition on the selected additive subsquares and the outside coordinates. The four tests in [product steps (4)](product-steps.md) can be different, in particular two of them may be complements. The abelian input is the tetrahedral removal consequence of [Tao, Corollary 1.14](https://arxiv.org/pdf/math/0503572v2#page=6), as detailed there. There is no factor-count loss.

Independently on each factor draw a **map on the entire grid** $H$.

* With probability $1/b^2$ take a common uniform diagonal triple.
* With probability $(b-1)(b-2)/b^2$ take a common uniform ordered off-diagonal triple.
* With probability $3(b-1)/b^2$ choose a uniform block with a uniform bijective labelling $\phi:\mathbb F_3\to\text{block}$ and an independent uniform $t\in\mathbb F_3$. Map $(i,j,k)$ to
$$
                        (\phi(i),\phi(j+t),\phi(k-t)).
$$

This is a map to triples of the factor since zero-sum letters are either all equal or all distinct. On the active branch every point is diagonal with probability $1/3$. Thus the total diagonal probability is $1/b$, and uniformity within the two classes gives the uniform single-cell marginal.

For **each fixed test** in **each orientation**, the active branch preserves the shared axis and both crosses. In the corresponding row and column coordinates the two middle cells are a nontrivial matched pair. As $t$ varies the row minus column at the first corner runs over all three residues since the shifts have distinct slopes $0,1,-1$. Thus the diagonal positions are respectively the outer pair, the first middle or the second middle, in some order. Within each case the random labelling gives the uniform ordered pair of distinct row letters, which determines the outcome. This proves (2) for the image of the test. The ordering of the two middle cells is immaterial, and even for a fixed ordering the asserted within-type laws hold. Unselected factors are constant for the entire grid, which is essential when several orientations are tested together. No injectivity of the random map is needed.

## 4. Proof and dependence of the gap

Suppose $\max_i Q_i=o(1)$ and $\delta\ge1/2-o(1)$. The orders tend to infinity by trivial outcomes. By half cap in each orientation, $\delta=1/2+o(1)$ and $F$ has vanishing cut discrepancy from $1/2$ in that orientation. In particular $D_i=o(1)$, by the rectangle of marked arms at each label and symmetry between crosses. Equivalently use [invariant signs (15)](invariant-signs.md) with $W=1$.

Pull $F$ back by the single map of §3. By (3) and a union bound, with probability $1-o(1)$ the pullback has no failures. By §2 its expected size is at most $3+o(1)$, whereas the marginal gives $9\delta=9/2+o(1)$. This proves (1) by contradiction.

For a quantitative variant, let $\Phi(u)=(u/2)c_{\rm ab}(u/2)$ for any positive nondecreasing abelian bound as in product steps (4), with $\Phi(0)=0$ and $c_{\rm ab}\le1$. The finite inequality in §2 gives
$$
         \delta-1/3\le\sum_i(\widetilde Q_i+\widetilde D_i).
$$
If $\delta\ge5/12$ and all $Q_i=o(1)$, some $\widetilde D_i\ge1/40$ eventually. Before the replacements $D_i\ge\Phi^{\circ3}(1/40)$. But [invariant signs §4](invariant-signs.md) gives $D_i\le\delta-2\delta^2+o(1)$, even away from equality. Since $\delta-2\delta^2\le1/2-\delta$ for $0\le\delta\le1/2$, this bounds the limiting density away from half. This quantitative variant uses the finite enumeration. No useful numerical removal constant is claimed.


## 5. Uniform strict gap inside every positive family of masks

[PROOF, provisional] The loss below half can be made **independent** of the mass of the mask family, provided this mass is bounded away from zero along the sequence. Let $M$ be the set of coordinates where the two input letters agree, equivalently where the three letters agree. Put
$$
          \eta(M)=\mathbb E(F\mid M),\qquad
          \gamma=\tfrac12\Phi^{\circ3}(1/40)>0 .
$$
For arbitrary binary products with $\max_iQ_i=o(1)$,
$$
        \mathbb E_M\big(\eta(M)-(1/2-\gamma)\big)_+=o(1).          \tag{4}
$$
This is stronger than the global density estimate. The error need not be small relative to the probability of one rare mask. The same proof with a smaller absolute argument to $\Phi$ uses only the hand lemma in §2.

First suppose the minimum order tends to infinity. Take any family of masks with indicator $W$ and $w=\mathbb E W$ bounded below by a positive constant. Write $B=FW$, $\rho=\mathbb E B/w$. In each orientation, $W$ is invariant under the outer move, $\|W-w\|_{\rm cut}=o(1)$ on every projection, and
$$
          \sup_{R,C}\mathbb E 1_R1_C(B-w/2)=o(1)
$$
by [invariant signs §§6–7](invariant-signs.md). For $U=B,W$ let $R_s^U$ be the two middle hits of $U$, a rectangle, and $q_U=\mathbb E_s R_s^U$. In the original law let $E$ be the event of all four masks in the family. By invariance it tests the two middles and just one outer cell. We have
$$
 \|q_W-w^2\|_1=o(1),\qquad
 \Pr(E)=w^3+o(1),\qquad
 \mathbb E B q_W=w^3\rho+o(1).                                  \tag{5}
$$
For the first identity write $q_W(x,y)=\mathbb E_s W_1(x,s)W_2(y,s)$ with the other two projections. Freeze $y$ and test against either sign set of the error in $x$ to replace $W_1$ by $w$ in $L^1$, then use the degree error of $W_2$. The remaining identities follow immediately.

The conditional loss on any axis satisfies
$$
 \begin{split}
 \Pr(0110,E)
   &=\mathbb E q_B(W-2B)+Q_i(B)\\
   &\le\mathbb E q_W(w-2B)+o(1)
     = w^3(1-2\rho)+o(1).                                       \tag{6}
 \end{split}
$$
The equality expands the two missing outer cells, using the symmetry exchanging the two outers and the identity of their masks. First replace $W$ by $w$ against the rectangle mixture $q_B$. The difference $q_W-q_B$ is a nonnegative mixture of at most two rectangles per label, by subtracting nested products one factor at a time. Its pairing with $w-2B$ is at least $-o(1)$ by the one-sided cap. Finally use (5). In particular the loss in (6) scales with $w^3$, even for small fixed $w$.

There are two conditioning checks.

1. In the replacements of §3 each selected additive subsquare has **all** its cells off-diagonal. The masks of the four positions are determined by the selection flags and outside data, and unchanged on replacing the selected steps. Thus we can compare under the conditional law given $E$, with the **same** function $\Phi$ at each round. The conditional starting coordinates of the selected subsquares remain independent uniform, and the event has the same probability before and after each round. Also the conditional law of the first cell given $E$ is preserved because that cell is unchanged.
2. In the grid image all three points of the same $i-j$ fibre have the same mask. At an active coordinate it is exactly the fibre $i-j=t$ which is diagonal. Every test uses all three fibres, one twice. Thus the event $E$ is the **same** restriction of the grid map for every test, namely that all nine images are in $W$. Every point occurs as a first outer cell of a test. By (5) and the first check the expected size of the pullback given this restriction is $9\rho+o(1)$.

It follows that the conditional version of the finite inequality in §4 gives
$$
       \rho-1/3\le\sum_i(\widetilde Q_i\mid E)
                    +\sum_i(\widetilde D_i\mid E)+o(1),
$$
where the notation denotes probabilities of the indicated patterns under the modified law conditioned on $E$. Each first summand is $o(1)$ by (3) conditionally and (5). On a subsequence with $\rho\ge5/12$ some second summand is at least $1/40$ eventually. Thus (6) and the three conditional comparisons imply $1-2\rho\ge2\gamma-o(1)$. Since $\gamma\le 1/80$, this proves the required upper bound for all such families. Taking the masks of positive excess proves (4). In this argument, if only the hand lemma is used, replace the finite inequality by $m\le3+6(d+q)$, and $1/40$ by $1/240$ throughout.

To include bounded factors, freeze all factors below a slowly growing cutoff at a common uniform cell, using [cyclic subsquares §§2–5](cyclic-subsquares.md) in each orientation. For each fixed cutoff the mean of the three remaining counts tends to zero, so a diagonal choice of cutoff retains this fact. The same frozen cell in triple notation is uniform in every orientation. Apply the result just proved to the tail conditional on the frozen cells. The mean positive excess tends to zero, since otherwise one could select a sequence of sections with positive excess and vanishing counts. A bounded tail order causes no problem, since a nonempty mark there has success bounded below. Finally average over the frozen cells conditional on their masks, using convexity of the positive part. This gives (4) without any minimum-order assumption.

## 6. Consequences for finite tests

Fix any $h\ge1$. With $\beta_h,\iota_h$ as in [one diagonal §4](one-diagonal.md),
$$
    \limsup_{\min(a,L)\to\infty}\iota_h(a,L)
     \le\limsup_{\min(a,L)\to\infty}\beta_h(a,L)
     \le 1/2-\gamma .                                             \tag{7}
$$
At $L=ha$ extend the mark by zero. The probability of a common diagonal somewhere in any orientation is at most $h/a$. Thus each $Q_i=o(1)$. The layer has limiting probability $h^h e^{-h}/h!$, so (4) gives the bound. Apply monotonicity of $\beta_h$ in both parameters, and $\iota_h\le\beta_h$. The constant in (7) is independent of fixed $h$. No rate uniform in growing $h$ follows by this use of (4).


There is a separate way to pass to growing $h$. For $\lambda=\alpha$ or $\beta$,
$$
             \lambda_h(a,L)\le\lambda_1(a,\lfloor L/h\rfloor).
                                                                    \tag{8}
$$
Repeat each input coordinate $h$ times, applying an independent uniform linear automorphism to each copy. Fill the remaining fewer than $h$ coordinates with independent uniform common off-diagonal cells and uniformly permute the output coordinates. Each fixed input cell with one equality has uniform image in the layer with $h$ equalities. This uses transitivity on diagonal and off-diagonal cells separately and independence of the automorphisms, even for repeated copies. Every no-$T$ test remains a no-$T$ test in the same orientation. Indeed copies preserve the table, and after any global permutation of axes the fillers are still constant off-diagonal triples. Taking the expected density proves (8). No invariance of the pullback is needed for either ratio. In particular
$$
 \limsup_{\min(a,L/h)\to\infty}\beta_h(a,L)\le1/2-\gamma,\qquad
 \limsup_{\min(a,L/h)\to\infty}\alpha_h(a,L)\le1/2 .                \tag{9}
$$
The second bound uses [invariant signs (10)](invariant-signs.md). The first also applies to $\iota$ by inclusion. This is a finite-test transfer independent of how small the mass of the $h$-th layer is.

