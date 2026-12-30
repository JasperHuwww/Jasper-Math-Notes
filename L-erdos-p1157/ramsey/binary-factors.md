# Arbitrary orders of binary projective factors

[REDUCTION and partial results, provisional] This continues [cyclic subsquares §5](cyclic-subsquares.md). There is a bounded number of comparison rounds for **every** independent triple in all the binary factors at once, with neither a bound on the number of factors nor an order bound. A stronger density conjecture on the resulting nine-cell alphabet is false (§2). [Parallel fillings](parallel-fillings.md) now gives the fixed-palette result for arbitrary alignments by a different argument. We retain the diagonal cells of individual factors even for the application to unordered Steiner blocks.

## 1. Removing all linearly independent triples in three rounds

Write $b=2^r-1\ge7$, $k=(b+1)/4$, and use the binary Steiner operation $B$ of [cyclic subsquares](cyclic-subsquares.md) on the nonzero vectors. Keep the rectangle convention
$$
      B(x',y)=B(x,y'), \qquad
      (x,y),\ (x',y),\ (x,y'),\ (x',y').
$$
The initial distribution has weight one per ordered rectangle in units of $b^{-3}$. Its four types and counts are

| Type | Number |
| --- | ---: |
| Trivial at a diagonal cell | $b$ |
| Trivial at an off-diagonal cell | $b(b-1)$ |
| Nontrivial with $x,x',y$ in one block | $3b(b-1)$ |
| Linearly independent $x,x',y$ | $b(b-1)(b-3)$ |

In the last line all four inputs are distinct. For the third line use $x\ne x'$ and one of three choices for $y$. The four lines are disjoint and exhaust the $b^3$ possibilities.

Take a codimension-two subspace $H$ and two distinct nonzero cosets $A,C$ modulo $H$. Restriction to $A\times C$ is an additive table on $H$, up to labelling the entries by the third nonzero coset. In it all nonzero steps give independent triples, since $x,x'\in A$ are distinct and $y\in C$ lies outside their span. Its zero steps are off-diagonal trivial rectangles. Average the uniform law of this subsquare over the linear group. This is equivalent to taking all such choices uniformly. By transitivity on ordered independent triples and on ordered off-diagonal cells the resulting law is uniform within each of those two types, with type probabilities $(k-1)/k,1/k$ respectively.

Write $I$ for the current total mass on independent triples and $T$ for the mass on off-diagonal trivial rectangles. The law stays uniform within each type. We can replace an amount $a$ of independent mass by off-diagonal trivial mass whenever
$$
                   0\le a\le \min(I,(k-1)T).                      \tag{1}
$$
Indeed select the preceding mixture with total weight $ak/(k-1)$ and replace its step by zero, leaving the residual law fixed. Its consumption of the two masses is $a,a/(k-1)$, so (1) is precisely what is needed. The update is $I\gets I-a,T\gets T+a$.

Initially $(I+T)/T=b-2=4k-3$. Taking the largest possible $a$ multiplies $T$ by $k$ until the last round, capped at $I+T$. As $k^3\ge 4k-3$ for all $k\ge2$, three rounds suffice. At each round independently draw selection flags and selected subsquares for all coordinates. Conditional on these choices and all unselected rectangles, the selected cells lie in a **single** abelian product, with unchanged starting law. Comparing by [product steps (4)](product-steps.md) transfers any uniform positive success after the round to a uniform positive success before it, for any four tests on the product. Costs do not depend on $k$ or on the number of factors. Coordinate order three can either be left alone here or treated by the ordinary cyclic comparison.

## 2. A nine-cell problem

After the three rounds each off-diagonal trivial rectangle has weight $b-2$, each diagonal trivial rectangle still has weight one, and each nontrivial rectangle in a three-point block still has weight one, in units of $b^{-3}$. No other rectangle remains.

Here is an exact mixture. Sample a uniform unordered block, label it uniformly by $\mathbb F_3$, and use cells $(p,q),(p+g,q),(p,q+g),(p+g,q+g)$ in those coordinates. The law $\mu_b$ gives the following mass **per atom**:

| Condition on $(p,q,g)$ | Mass |
| --- | ---: |
| $g=0$, $p=q$ | $1/(3b^2)$ |
| $g=0$, $p\ne q$ | $(b-1)(b-2)/(6b^2)$ |
| $g\ne0$ | $(b-1)/(6b^2)$ |

Every off-diagonal cell lies in one block, every diagonal cell lies in $(b-1)/2$ blocks, and every nontrivial rectangle on a block determines that block. This proves the formula since there are $b(b-1)/6$ blocks. The convention for the step follows from the operation $-p-q$. Each of the four marginal laws $\pi_b$ assigns mass $1/(3b)$ to each diagonal cell and $(b-1)/(6b)$ to each other cell. Unconditioning the block makes each cell uniform on the original table.

[FORMER SUFFICIENT CLAIM, false, see below] For $b_i=2^{r_i}-1\ge7$ arbitrary, let $F$ be any subset of $(\mathbb F_3^2)^m$ of density at least $\delta$ in $\bigotimes_i\pi_{b_i}$. Show that all four positions are in $F$ with probability at least $c(\delta)>0$ under $\bigotimes_i\mu_{b_i}$.

Had this claim held, the uniform square bound would follow on every product of binary projective systems. Indeed the conditional density of the original set on the sampled blocks, under the displayed product of marginal laws, has mean equal to its original density. A positive fraction of choices have conditional density at least $\delta/2$, and the three comparisons of §1 then apply. The conclusion would transfer to arbitrary dense block subsets by [cyclic subsquares §5](cyclic-subsquares.md). This was only a sufficient condition. It did not assert that every possible test on the small alphabet is induced simultaneously at different block choices.

[COUNTEREXAMPLE] Take $m=b$, all orders $b$ tending to infinity through the permitted values. Require exactly one diagonal position in the cell word and require its value to be $(0,0)$ in the ternary alphabet. The density is $(1-1/b)^{b-1}/3\to1/(3e)$. But the first and fourth slots have the same diagonal mask, and at the one marked coordinate their values both being $(0,0)$ requires $g=0$. All four slots are then diagonal there. The probability of such a coordinate is at most $b/(3b^2)=1/(3b)$ by the union bound. In fact the exact four-hit probability is $(1-1/b)^{b-1}(1-2/b)^{b-1}/(3b)$, since all other coordinates must have zero step and be off-diagonal. This counterexample uses a common distinguished ternary label within each sampled block. It does not transfer to actual point labels under the random embeddings. See [parallel fillings](parallel-fillings.md) for a solution of the original fixed-palette problem with all alignments.

## 3. What is lost in the last step

A uniform cyclic step on the entire selected block uses as much mass at each diagonal trivial atom as at each nontrivial atom. Their ratio here is $2/(b-1)$. More intrinsically in the original binary system every cyclic subsquare containing a nontrivial rectangle of the third type in §1 must have order three. Its smallest subsquare has order three. In a cyclic table of order $d>3$ containing it, generator steps have smallest order $d$, whereas every nontrivial rectangle in the binary system has smallest order two or three. So the subsquare can only be the original three-point block. Every such block has three diagonal cells, shared with many other blocks. Summing the equal per-atom consumption over the possible blocks, a single parallel mixture with a uniform cyclic step before replacement can handle at most the fraction $2/(b-1)$ of the nontrivial block rectangles if all the available diagonal trivial mass is spent on that round. This explains why the disjoint large cosets in §1 do not finish the argument.

One can track the obstruction directly on the nine-cell problem. Set $d=p-q$. The four differences are $d,d+g,d-g,d$. For a nonzero step exactly one of the first three is zero. For large $b$ a zero at any fixed cell position has probability $1/b$, but all four zeros together have probability $1/b^2$. The total probability of a nonzero step is $3(b-1)/b^2$. No argument ignoring these events coordinate by coordinate is uniform when $\sum_i 1/b_i$ grows.

## 4. A range with varying orders

[PROOF] Suppose for the family of products under consideration
$$
                    \lim_{M\to\infty}\ \sup_{\text{products}}
                    \sum_{i:b_i>M} b_i^{-1}=0 .                  \tag{2}
$$
Then the uniform square bound holds, with constants allowed to depend on the tail modulus. This includes, for instance, uniformly bounded multiplicity at each dimension regardless of the total number of dimensions present. Bounded orders may also be repeated arbitrarily often.

Fix $\delta>0$. Choose $M\ge7$ so the tail sum is at most $\delta/8$. Eliminate factors of size at most $M$ by [cyclic subsquares §§2–3](cyclic-subsquares.md), and use §1 here on the remaining factors. In the resulting law the starting cell of the product is uniform and the chance of any nontrivial step is at most $3\delta/8$ by the union bound. Hence success for a common test is at least $5\delta/8$, and the comparisons prove the assertion. This proof works also if one adjoins any number of bounded-order factors covered by cyclic subsquares.

There is a shorter proof of this range. After the bounded factors, put the tail into the product of the full binary vector spaces. Discard cells diagonal at any remaining coordinate, costing at most $\delta/8$ in original density. The ambient order increases by a factor $\prod(1+1/b_i)\le\exp(\delta/8)$. On the retained cells the product operation agrees exactly with addition. Ordinary abelian removal and averaging over the frozen starting points therefore suffice. The reduction of §§1–2 retains even sets materially supported on coordinate diagonals, which this last argument may lose outside (2).

## 5. A row and its equality mask, for arbitrary Steiner factors

[PROOF, provisional, independent audit wanted] Return to the **original** uniform rectangle law. For this section and §6 the factors may be **any** Steiner triple systems of orders $b_i\ge3$. Ignore singleton factors. Write $h_*=\max_i (b_i-1)^{-1}$. On one factor of order $b$ use lower-case letters and define
$$
      A=[x=y]=[u=v],\qquad C=[x=v],\qquad D=[u=y],
                  \qquad B(u,y)=B(x,v).
$$
Here $x,u,y$ are independent uniform and $v$ is the determined column. The first equality holds by the symmetric inverse property $B(x,B(x,u))=u$ in both directions. Use the same letters $A,C,D$ for the vectors of flags on a product. In upper case the four cells are $(X,Y),(U,Y),(X,V),(U,V)$.

Let a test take the form $F(X,A)$ with values in $\{0,1\}$, of density $\delta$ on the uniform cells. It may read the entire row, the full equality mask and in particular the values at every coordinate of equality. Then its original four-cell probability satisfies
$$
                   Q\ge \delta^4-h_*/4.                          \tag{2a}
$$
This has no dependence on the number of factors or the reciprocal sum of §4. It does not impose a product form on $F$.

To prove it, condition in one factor on $A$. Then $(x,C),(u,D)$ have the same marginal, uniform on the row times a Bernoulli flag of mean $1/b$. Their joint law is exchangeable by the simultaneous reversal of rows and columns. The transition from the first to the second gives a self-adjoint Markov operator. Put $h=1/(b-1)$.

* When $A=1$, we have $C=D=[x=u]$. On flag one the transition is the identity. On flag zero the row moves uniformly to a different row. Its least eigenvalue is $-h$.
* When $A=0$, the column $y$ is uniform away from $x$, and $C=1$ precisely when $u=B(x,y)$. The event $D=1$ is $u=y$, disjoint from $C=1$. Given $x,C=1$, the new row is uniform away from $x$ and $D=0$. Given $x,C=0$, the event $D=1$ has probability $h$ with new row uniform away from $x$. The mass for $D=0,u=x$ is $h$, and for each specified $u\ne x,D=0$ it is $(b-3)h^2$. Thus on functions constant in the row and on each copy of a centred row direction, respectively, the two flag matrices in order $0,1$ are
$$
            \begin{pmatrix}1-h&h\\1&0\end{pmatrix},
      \qquad\begin{pmatrix}2h^2&-h^2\\-h&0\end{pmatrix}.
$$
The first has eigenvalues $1,-h$. The second has eigenvalues $h^2\pm\sqrt{h^4+h^3}$, both at least $-h$.

Condition now on the full vector $A$. The factors remain independent. All eigenvalues have magnitude at most one, so even after taking products the least eigenvalue is at least $-h_*$. The tested function on the two ends of the transition is the **same** Boolean function $J_A(X,C)=F(X,A)F(X,C)$. With $m_A=\mathbb E[J_A\mid A]$, the conditional count is at least $m_A^2-h_*m_A(1-m_A)$. But $A,C$ are independent copies of the mask, also independent of $X$. Hence $\mathbb E_A m_A=\mathbb E_X(\mathbb E_A F(X,A))^2\ge\delta^2$. Jensen gives (2a). The transposed assertion holds as well.

## 6. A common subset of vertices on each mask

[PROOF, provisional] Now allow the test to depend on both endpoints. For each mask $a$ let $S_a$ be any subset of the full product vertex set. Put $I_a=1_{S_a}$ and
$$
                F(X,Y)=I_A(X) I_A(Y),\qquad
                \lambda=\mathbb E_{a,X} I_a(X),
$$
where $a$ has the original mask law independent of the uniform vertex $X$. Then
$$
                Q(F)\ \ge\ (\lambda^4-h_*/4)_+^2-h_*/4.          \tag{3}
$$
The actual density of $F$ is at most $\lambda$, so it can also be used in the lower bound. A larger test containing such a set inherits (3). A set missing a fraction $\epsilon$ of the whole table from this prescribed test loses at most $4\epsilon$. The condition here is a sufficient structure on a test, not a decomposition of all dense tests.

Condition on the common entry $s=B(U,Y)=B(X,V)$, with $\pi=\pi_s$ the coordinatewise involution $\pi_s x=B(x,s)$. Then $X,U$ are independent uniform, $Y=\pi U,V=\pi X$. Given also $A=a$, in each coordinate of $a$ we have $U_i=\pi_i X_i$, and elsewhere $U_i$ is uniform away from $\pi_i X_i$. The mask law is independent of $s$ and of $X$. The product of the four marks factors exactly as $H(X)H(U)$ where
$$
                     H(X)=I_a(X)I_a(\pi X)F(X,\pi X).
$$
It is essential that $H(\pi X)=H(X)$. Write $W=\pi U$. Then $H(U)=H(W)$, so the transition $X\to W$ is now identity on the mask coordinates and uniform away from the starting point on all others. This is self-adjoint with least eigenvalue at least $-h_*$. The product estimate used in §5 and Jensen yield
$$
              Q(F)\ge (\mathbb E_{a,s,X}H(X))^2-h_*/4.            \tag{4}
$$
In this last expectation $X,V=\pi_s X$ are independent uniform vertices, independent of $a$. Let $d$ be their equality mask. Given $d$ the transition from $X$ to $V$ is again identity on $d$ and uniform away from the starting point elsewhere. Apply the same bound to the common Boolean function $I_a I_d$. Since $a,d$ are independent with the same law, we get
$$
 \mathbb E H\ge \mathbb E_{a,d}(\mathbb E_X I_a(X) I_d(X))^2-h_*/4
             \ge (\mathbb E_X(\mathbb E_a I_a(X))^2)^2-h_*/4
             \ge\lambda^4-h_*/4 .
$$
This proves (3). The exchange in (4) would not be justified by merely using unrelated row and column subsets.

For application to an unordered block set, the six orientations can contain the desired test up to a missing global diagonal of density at most $1/\prod b_i$. The trivial rectangles cost another $1/\prod b_i$ and the remaining ones give distinct blocks by [cyclic subsquares §5](cyclic-subsquares.md). For example a fixed palette in which the colour of an oriented off-diagonal cell is determined by the equality mask and the two labels of its endpoints in an arbitrary bounded partition depending on that mask has a cubic count as $\min b_i\to\infty$. At each mask take a largest partition class. Pigeonhole its within-class colour in the measure on masks, using the empty set on the other masks. Classes yielding no actual within-class pair for that mask can be given any colour, since their prescribed test has no off-diagonal cells there. This gives $\lambda\ge 1/(qL)$ for palette size $q$ and at most $L$ parts. In the block version the rule must of course agree on the orientations of a block.

Both §§5–6 persist with extra bounded factors from §1 of [cyclic subsquares](cyclic-subsquares.md) even when the rule varies arbitrarily with their entire cell, provided the indicated structure holds on the other factors at every fixed outside cell. First eliminate the bounded factors by comparison. Then apply the estimates on a positive fraction of the frozen fibres. The inequalities in §§5–6 concern the original large factors and do not require the independent-triple removal of §1.

### An asymmetric test of the proof step

In the Fano table take $s=0$ in zero-based indexing and $\pi=B(\cdot,0)$. Choose the fixed point and one endpoint of each transposition to form $R$, and let $T=\pi R$. Use the full table at mask zero and $R\times T$ at mask one. Thus only the fixed point is included on the diagonal. Condition on $A=1,s=0$. The corresponding $H(x)=1_R(x)1_T(\pi x)F(x,\pi x)$ has mean $4/7$. But $U=\pi X$ and the actual conditional count is $1/7<(4/7)^2-1/24$. This disproves the conditional replacement used in (4) for arbitrary two subsets, even though the resulting table here is symmetric. It says nothing against a bound after averaging or a different choice of subsets on the same table.

### Finite checks

[DATA] [check_binary_factors.py](check_binary_factors.py), seed 1157771. The checks enumerated 1,182 codimension-two charts and verified the final mixture on 33,509 ordered rectangles in the binary systems of orders 7, 15 and 31. The transition tests included 46,901 ordered rectangles across seven systems, including two Bose systems, and 15,928 matrix entries including zero entries. The common-subset test checked 1,836,891 factorizations on 43 assignments of jointly dependent masks, the intermediate conditional squares in (2a) and (4), and the asymmetric obstruction above. These checks use exact integers and fractions. They do not test the false claim of §2.

## 7. Arbitrary joint colours of projected unordered blocks

[PROOF, provisional] This consequence of the **reduced** law is specific to the projective case in §§1–3. There is no order, reciprocal-sum or factor-count restriction. At coordinate $i$ project an unordered block of the product system onto that factor. Its image is either a whole unordered block or a singleton. Record the entire projected block in the former case, and the same marker $*$ for every singleton in the latter case. Call the resulting tuple $R$. For every fixed $\delta>0$, any family of at least a $\delta$ fraction of the blocks selected by an arbitrary function of $R$ has $\Omega_\delta(n^3)$ four-block sets on at most seven points, where $n$ is the product order. In particular any fixed palette depending in this way works. Each allowed function can mix all coordinates. This is a restriction on the colours, even though no independence or regularity of that function is required.

Indeed, the record of a pair of distinct product vertices is given by the same rule, using their unique block, and it agrees on all six orientations. Exclude the all-marker tuple for the diagonal. It suffices to prove a uniform square bound for any common test on these records of density at least $\epsilon$ on ordered cells. The block density assumption gives this for $\epsilon=\delta/2$ at order at least two.

First eliminate all factors below a fixed size $M\ge7$ by [cyclic subsquares §3](cyclic-subsquares.md), then use the three rounds of §1 on the remaining factors. Freeze the small starting cells and condition on the whole list of sampled three-point blocks in §2 on the large factors. These blocks are fixed across all four positions in each coordinate. On each resulting fibre the test is a common Boolean function $f$ of **only the mask**. Whenever the cell is off-diagonal in a coordinate its block is precisely the sampled block there. The probability of passing the test at a single slot, averaged over the conditioning, is still at least $\epsilon$.

In the notation of §2 set $A=[p=q]$, $C=[p=q+g]$, $D=[p+g=q]$. The last cell has the same mask $A$ as the first. The triple of bits has mass $1/b^2$ at $(1,1,1)$, mass $(b-1)/b^2$ at each singleton pattern, and the remaining mass at $(0,0,0)$. Thus each two bits are independent Bernoulli of mean $1/b$. Conditional on $A=1$ the transition from $C$ to $D$ is the identity. Conditional on $A=0$ it has the first flag matrix in §5 with least eigenvalue $-1/(b-1)$. This calculation uses just the three bits and holds after conditioning on the sampled block. It does not import the row calculation of §5.

On one fibre let $\rho$ be its density under the independent mask law. Conditional on the entire vector $A$ the product transition still has least eigenvalue at least $-1/(M-1)$ and the same marginal mask law. Thus
$$
 \mathbb E[f(A) f(C) f(D)]\ge
             \rho\left(\rho^2-\frac{\rho(1-\rho)}{M-1}\right).
$$
The fourth mark equals $f(A)$ already. Average over the fibres to get at least $\epsilon^3-1/(4(M-1))$ by Jensen. Take $M$ so that this is at least $\epsilon^3/2$. Apply the comparisons backwards and pass to actual unordered blocks as in [cyclic subsquares §5](cyclic-subsquares.md). This proves the assertion.

The proof also permits arbitrary recorded data at any factors of bounded order by including them in the first stage, as long as the original test agrees on all orientations for the block application. For large factors the two omissions are essential to this particular reduction. We do not retain which point a singleton is, or how the three distinct projected vertices are aligned with the three full vertices across different factors. In particular, conditional on a sampled block, a test requiring the singleton to be one specified member of that block may distinguish the first and fourth positions. Given $A=1$ their points are different with probability $1-1/b$. Their transition on those three members has eigenvalue $1/b-(1-1/b)/2$ on the centred subspace. This does not tend to zero. The observation only limits the conditional argument.

## 8. Retaining the actual singleton points

[PROOF, provisional, independent audit wanted] The conclusion of §7 holds with $R$ replaced by the **tuple of the actual unordered images of the block**, including the identity of every singleton. In particular every fixed colouring of this tuple gives the cubic lower bound, even if all factor orders and their number vary. The only omitted information about a block is the alignment of the three vertices across the nonconstant projections.

Use the same comparisons and original ordered density $\epsilon$ as in §7. Here the diagonal test can again be set to zero using the event that all projections are singletons. The following sampling is for the records of the four positions after §1, and does not purport to generate the full oriented cells.

* At each large factor of size $b$, first sample whether all three bits are one, with probability $1/b^2$. If yes, all four records are a single common uniform point. Freeze the coordinate and its value.
* At every other large factor sample a uniform block $L$ and an ordered pair $r,s$ of distinct uniform members of $L$, independently of the remaining bits. The three bits $A,C,D$ are mutually exclusive, with probability $p=1/(b+1)$ for each singleton pattern and $1-3p$ for none. This is the law from §7 conditional on not all one.
* An unmarked bit here means that its position records $L$. When $A=1$ the first and fourth records are the singletons $r,s$, respectively. When $C=1$ or $D=1$ the corresponding middle record is the singleton $r$. These are the correct joint distributions: at nonzero step there are six equiprobable choices for each singleton pattern in a block, giving a uniform ordered distinct pair for $A$ and a uniform member for either other bit. The two middle positions never need a singleton simultaneously on this branch.

Freeze the small starting cells, the first bullet, and then all $L,r,s$. For a mask $a$ on the remaining coordinates define $f_r(a)$ by using $r_i$ on coordinates in $a$ and $L_i$ elsewhere. Define $f_s$ likewise using the other chosen point. The frozen coordinates are included identically in all evaluations. On this fibre the required product is
$$
      f_r(A)f_s(A)f_r(C)f_r(D)\ \ge\ g(A)g(C)g(D),
                  \qquad g(a)=f_r(a)f_s(a).                       \tag{5}
$$
This avoids treating the two different singletons at $A$ as equal.

Let $\rho$ be the mean of $g$ on the independent mask law with probabilities $p_i=1/(b_i+1)$ on the remaining coordinates. Then
$$
                 \mathbb E\rho\ge \epsilon^2-1/(4(M-1)).          \tag{6}
$$
To see this, condition only on the small cells, the first bullet, the mask $a$ and the blocks $L_i$ **outside** $a$. Inside $a$, integrate the block choices too. An ordered distinct pair in a uniform block is an ordered uniform distinct pair from the whole vertex set, since a pair determines its block uniquely. Consequently the two tests on these points are the same Boolean function on two copies of the vertex product coupled by independent off-diagonal uniform transitions. Its mean square lower bound costs at most $1/(4(M-1))$ by the spectrum used in §6. The mean of the single test after removing the conditioning is the original density, since the four cell marginals were preserved. Jensen proves (6). The averaging over the blocks at the marked coordinates is essential. The negative eigenvalue at the end of §7 would otherwise be of constant order.

For clarity, the following norm calculation controls the three disjoint masks under the conditioning of (5). For a single bit of probability $p$, its conditional expectation given the other two is $p/(1-2p)$ if both are zero and zero otherwise. The squared norm of conditional expectation on the centred one-dimensional space, after division by the original variance, is
$$
             \frac{2p^2}{(1-p)(1-2p)}=\frac{2}{b(b-1)}.
$$
For one bit given one other bit the norm is $p/(1-p)=1/b$. On the respective product spaces the norm on centred functions is bounded by the largest individual norm. Indeed expand in the orthonormal basis of products of constants and normalized centred single-bit functions. Their images with different nonempty supports are orthogonal, and each image norm is the product of the corresponding single-bit norms. Hence, using Cauchy and variance at most $1/4$ for each Boolean test,
$$
  \mathbb E[g(A)g(C)g(D)]\ge
    \rho^3-\tfrac14\left(\sqrt{\frac{2}{M(M-1)}}+\frac1M\right).      \tag{7}
$$
First separate $A$ from $(C,D)$ and then $C$ from $D$. This remains valid with no unfrozen coordinates.

Average (5)–(7) and use Jensen. For $M$ sufficiently large depending on $\epsilon$ only, the lower bound
$$
 \left(\epsilon^2-\frac1{4(M-1)}\right)_+^3
        -\tfrac14\left(\sqrt{\frac{2}{M(M-1)}}+\frac1M\right)
$$
is positive. The comparisons and the unordered-block argument finish the proof. Only this last estimate needs the large-factor cutoff. The ignored alignment may encode an arbitrary permutation in each nonconstant coordinate relative to the first nonconstant one. The argument does not identify a general colouring with a colouring of the projected sets.

## 9. Alignment data and a resampling criterion

[PROOF, provisional] The following goes beyond the unordered projections of §8. Let $F$ be any Boolean test of a uniform ordered cell of a binary product. In particular one may take all six orientations of each chosen block and reject diagonal cells. Given the cell, independently at each coordinate of order $b_i\ge M$ where the two vertices are distinct, with probability $2/b_i$ replace the ordered pair by a uniform one of the six ordered pairs on its own three-point block. Otherwise leave it fixed. Keep all singleton coordinates and all smaller coordinates. Denote the probability that the test value changes by $\xi_M(F)$.

If a class of tests satisfies
$$
                        \lim_{M\to\infty}\sup_F \xi_M(F)=0,       \tag{8}
$$
then it has the uniform square bound at every fixed positive density. In fact for some fixed $M\ge7$ it suffices to have four times the disagreement probability strictly below the final displayed lower bound of §8 by a fixed positive margin. The cost is deducted **after** the comparisons have simplified the law, before transferring back to the original law.

To check the coupling, draw the actual reduced rectangles of §2 on the large factors, freezing the small starting cells. At a large coordinate also choose one background ordering of the block. When $g=0,p\ne q$ choose the common actual ordered cell as the background. In every other case sample an independent uniform ordered cell of the block. At all four positions keep the actual singleton if present and use the background if the record is a block. This modified four-position law is exactly the law on records of §8 with one independent uniform background ordering at every large block. Indeed on the only branch using a common actual cell, that ordered cell is uniform conditional on the block and the branch. For the proof of (6), the extra ordering can be sampled by an independent uniform permutation of the block in a fixed canonical order. These independent permutations do not reveal any block in a coordinate marked as a singleton. The proof of §8 works for this modified law without change.

Consider one of the four positions. Its original cell is uniform on the product. Conditional on the cell being off-diagonal in a coordinate, the probability of a nonzero step there is exactly
$$
          \frac{2(b-1)/b^2}{1-1/b}=\frac2b .
$$
This remains the probability given the actual ordered pair by the uniform labelling of the sampled block. The two nonzero-step singleton patterns **other** than the one marking the chosen position give the numerator, including for the last position. On this event the background is a fresh uniform ordered pair, and otherwise it is the same at that position. The choices have independent conditional laws across coordinates. Thus the original and modified cells at the chosen position have precisely the coupling of (8). No independence between different positions is needed. A union bound loses at most $4\xi_M(F)$, proving the assertion.

For example, after seeing all projected unordered sets, a rule may adaptively ask for the ordered pair in selected nonconstant coordinates. The rule can condition its next choice on all previous answers. Let $J$ be the set it inspects on a uniform cell. Coupling to the unmodified computation up to the first changed answer gives
$$
                \xi_M(F)\le 2\mathbb E\sum_{i\in J:\ b_i\ge M}1/b_i .
$$
This follows by conditioning on the whole original cell, when the original path is fixed. It includes a uniformly bounded number of such inspections and arbitrarily many inspections on bounded factors. For a rule on unordered product blocks, one can take one inspected nonconstant coordinate to name the three vertices and read the relative permutations in the other inspected coordinates. Alternatively use any orientation-invariant rule on these answers. No inspection is needed to read the actual singleton values. For a fixed number of colours the bound on the probability of any colour change also bounds the indicator error for each individual colour.

The argument covers more than (2) when only limited alignment data are used. It supplies no uniform control of (8) for an arbitrary function sensitive to many small changes in the alignments.

[DATA] [check_projected_blocks.py](check_projected_blocks.py), seed 1157775, compared the full joint modified four-position law with the sampled-record construction on all 197 blocks of the order 7, 15 and 31 binary systems. It counted 31,914 background choices and checked all 28,368 nonconstant one-slot transition probabilities including unchanged answers, plus the diagonal transitions. The two separation inequalities in (7) were checked exactly on 320 pairs of functions covering 333,056 weighted mask atoms. This tests the finite coupling and examples of the tensor bound.
