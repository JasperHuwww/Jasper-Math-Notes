# Actual paths in two cyclic orders

[PROOF, provisional hand proof] We work in the half regime with $N=o(n^3)$ as in [pair centres §1](pair-centres.md). We use the angular flips in the three orientations, the cut bounds, and the symbol switching $\chi$ of [universal switching (2)](../universal-switching.md). Write $P_i x=t$ and $T_i t=x$ at a real cell, and $M_t x=i$. Paths below always require real letters in traversal order. We do not complete any matching.

## 1. A spread statement without a reversal hypothesis

Fix any sets $S\subset Y$ of density $\rho$ bounded below. Draw $t\in Z$ and $a,b,d\in Y$ independently and uniformly. Require all three labels in $S$. Use the paths
$$
 t\xrightarrow{b} r\xrightarrow{a} z\xrightarrow{d} x,\qquad
 t\xrightarrow{a} y\xrightarrow{d} w\xrightarrow{b} p,             \tag{1}
$$
where $x,p,r,y$ are rows. Require also
$$
       \chi(y,a,t)=\chi(r,b,t),\qquad
              F(y,b)=G(y,z)=H(b,z)=0 .                            \tag{2}
$$
Define $C(x,p)$ to be the number of these records divided by $n^3$. It is doubly substochastic since given the three labels either endpoint recovers $t$ injectively. With the full denominator, uniformly over sets $J$ of at most $Ln$ ordered row pairs for fixed $L$,
$$
     \boxed{\quad \frac1n\sum_{x,p}C(x,p)\ge \rho^3/1536-o(1),
           \qquad \frac1n\sum_{(x,p)\in J} C(x,p)=o(1).\quad}     \tag{3}
$$

**Lower bound.** Use triangles $(y,a,t),(r,b,t),(r,a,z)$ satisfying (2) with $a,b\in S$. At each triangle draw a test $d\in S$ with $F(y,d)=1$, so $w=P_d y$. The two bits to test are
$$
                           H(d,z),\qquad H(b,w).                    \tag{4}
$$
The mass of tests over $d$ is $\rho/2+o(1)$ and each positive bit has mass $\rho/4+o(1)$, with errors in absolute mean over triangles in the full denominator. For the first bit use the cut of $H$ on the available labels at fixed $y$ as $z$ varies. For the second use its cut on their injective image $P_d y$ as $b$ varies. The test-domain size uses the cut of $F$. Both $(y,z)$ and $(y,b)$ have at most $n$ lifts to triangles, since specifying $a$ fixes the rest. Consequently double positives have half the mass of equal bits up to $o(1)$. Double positives give exactly (1) on this list.

Apply the cycle observation of [centre split §3](../centre-split.md) with the axes permuted. At $t$ take the labels $i\in S$ with $T_i t$ real, divided into their two $\chi$ classes. Within each class orient $i\to j$ when $F(T_j t,i)=1$, and write $z_{ij}=P_i T_j t$. The exceptional pairs and those for which the three hole tests fail for the directed arc cost $o(n^3)$ over $t$ by the three angle flips, hence $o(n^4)$ cycle triples. On a class of size $m$ the count of ordered directed cycles is $m^3/8+o(n^3)$ before deletion. Indeed replace the three indicators separately by $1/2$ by the cut of $F$ at fixed third vertex, using injectivity. Sum over classes and $t$. By convexity and the degree count on $S$, the cycle mass is at least $(\rho/2)^3/(4\cdot8)-o(1)=\rho^3/256-o(1)$.

For an ordered cycle $d\to a\to b\to d$, the bits (4) are $H(d,z_{ab})$ and $H(b,z_{da})$. Each rotation is a valid test and the product of the three comparisons in sign form is one. At least one of the three rotations has equal bits. The ordered cycle is recovered from the test, so equality mass is at least $\rho^3/768-o(1)$. This proves the claimed lower bound. Unlike the two-orientation count in centre split, only the cycles at $t$ are needed. All three labels, including the test label, are thereby in $S$.

**Excluding a linear number of pairs.** For each $(x,p)\in J$ and $d\in Y$ consider the type-minus move
$$
                  (y,a)\longmapsto
           \big(T_a P_d x,\ M_{P_d y}p\big)=(r,b).               \tag{5}
$$
Require real entries, the input and output to have the same symbol, and the other marks in (1)–(2). Each coordinate is a partial injection in the opposite variable. A prescribed input and output fix $t$ and $z$. Choosing $d$ fixes $x=T_d z$ and $p=T_b P_d y$, hence there are at most $n$ indices with this arc. There are at most $Ln^2$ moves. Pad by empty moves to $\lceil (L+1)n^2\rceil$ and use the uniform law. The arc probability is $O(1/n)$, so [universal switching (2)–(3)](../universal-switching.md) forces opposite signs outside $o(n^4)$ uses. These moves count each path on $J$ once. This contradicts the equal-sign mark on any positive mass and gives the second part of (3). The switching signs are fixed before $J$ is chosen. No degree constraint on $J$ is needed.

## 2. A sparse law if the unsigned count vanishes

Suppose now that $K(S)=\mathbb E_{a,b}1_S(a)1_S(b) K_3(a,b)=o(1)$. Then
$$
          \frac1n\sum_{x,p} C(x,p)1_{\{C(x,p)\le L/n\}}=o(1)
                            \quad (L\text{ fixed}).                \tag{6}
$$
Consequently in the occurrence law of (1)–(2) the **integer** multiplicity at fixed $(x,p)$ is $\omega(n^2)$ and $o(n^3)$ in probability. For the upper tail use (3) on pairs with $C(x,p)\ge\epsilon$. The lower bound on total mass permits normalization.

Here are the signs. Write $W_i$ for the partial involution $P_i\sqcup T_i$ between the row and symbol sets, and $\gamma(u,v)=g(u,v)$ on a row and symbol, with arguments swapped if needed. One real step on both ends negates $\gamma$ by the angular flip. For a block of two real steps, taking $i,j$ on the first end and $j,i$ on the other also negates $\gamma$,
$$
        \gamma(u,v)=-\gamma(W_jW_i u,W_iW_j v).                  \tag{7}
$$
Apply [square synchronization (3)](../square-synchronization.md) at the intermediate vertices $W_i u,W_j v$ and the two labels. Both labels are incident to both vertices. The intermediate pair recovers $u,v$ at fixed labels. The negligible error here uses $ij\in S^2$ and both single-cross cut estimates. More generally the relation is valid on any symmetric label graph of negligible total unsigned reversal mass.

Compare each of (1) to the same test traversal $(a,b,d)$ from a free row to a symbol $q$. The first comparison takes a swapped pair followed by a single, the second takes a single followed by a swapped pair. Both preserve the initial sign. Thus, except on $o(1)$ mass in the five free variables,
$$
                         g(x,q)=g(p,q)                            \tag{8}
$$
whenever the test can be traversed backwards from $q$. For fixed letters each tested pair of preimages has at most one lift to the free $t,q$. The two labels used for any swap are independent before restriction, as is each single letter. This proves the error charge without conditioning on a successful path.

Now apply [sparse walks §1](sparse-walks.md) on the transposed host with initial row $x$, parameter $(a,b,d)$, output $p$ and mask the domain of the reversed test at $q$. This is a partial injection in $x$ for fixed letters. The mask has mean $1/8+o_{L^1}(1)$ over all letter triples. Indeed the current test set is sent injectively to a set in the other part, and the cut on $F$ or $H$ gives half its size in mean absolute error over the next independent letter. No conditioning on the endpoint restriction is necessary. This proves (6).

In particular a sufficient test for positive $\liminf K(S)$ is bounded $\sum_{x,p} C(x,p)^2$ along the sequence. By Cauchy and (3), the latter sum must diverge on a contrary subsequence by concentration on $o(n^2)$ pairs. The upper and lower bounds above do not exclude an intermediate multiplicity. They concern cyclic orders, not the two opposite orders defining the target reversal.


## 3. Other word pairs and simultaneous extensions

The same proof gives (6) for the following kernels, with each record counted once per choice of auxiliary labels and initial endpoint, and the kernel normalized by $n^{\#\text{letters}}$.

* Take a fixed test word of independent slots. On each of two paths starting at the same vertex in the opposite part, partition the test word into singles and disjoint adjacent pairs. Traverse singles as they stand and reverse each pair. The partitions on the two paths may be different. Keep arbitrary marks on these records, requiring each swapped pair to belong to a symmetric graph $D$ with $\mathbb E 1_D K_3=o(1)$. Each block negates $\gamma$. The ratio of the two signs is fixed by the parity of the difference in the two numbers of blocks.
* One may replace a single endpoint letter $b$ paired with an actual test step $p\mapsto P_b p$ by the virtual step $c\mapsto a=T_s P_b T_s c$ on the triangles of [sparse walks (2)–(3)](sparse-walks.md), with an independent fresh slot $s$. Require $F(p,s)=1$ on the test. This block now preserves $\gamma$. The reversed virtual step and reversed test satisfy exactly the same identity, with activation at the row end. These are separate rules, not extensions by arbitrary values.
* One may append the same fresh real steps on the two paths, or concatenate any fixed number of the resulting endpoint transitions (and their inverses) on the same axis, with fresh letters. For concatenation compare each transition at the same terminal test coordinate and intersect the masks. In particular (6) applies to all products of $C,C^\top$ of fixed length.

In each case the fixed-letter maps between endpoints are partial injections. The previous prefix maps on the two sides of each sign test are injective separately, charging an error against the full independent inputs and the slots of just that block. For the masks, traverse each test word backwards. Every fresh test letter halves the available set up to vanishing absolute mean error by the two cuts. Insert each fresh activation at its prescribed row using the cut of $F$. For concatenation start with the mask surviving the previous group of letters in the terminal test coordinate, then traverse the next group backwards. This verifies the mask lower bound and sign tests of sparse walks §1. A fixed sequence of independent slots allows numerical coincidences of their values. Reusing the same random variable in different slots would require a separate check.

For example, (3) and (6) imply that **every** fixed positive singular-value power sum of $C$ diverges even after deleting finitely many leading terms. Indeed $CC^\top$ is positive semidefinite and substochastic with average row sum at least $(\rho^3/1536-o(1))^2$. Apply the proof of [sparse walks §3](sparse-walks.md) to its powers. No such conclusion follows just from one side of (3).


Every product containing $C$ or $C^\top$ in this construction also gives $o(1)$ mass to any $O(n)$ endpoint pairs. Fix all other letters. Pull those pairs back through the prefix and suffix partial injections, reversing the designated transition if needed, and apply the uniform assertion in (3). In particular for every fixed $h\ge1$ the kernels $(CC^\top)^h$ have positive mass, satisfy both endpoint restrictions under the contrary hypothesis, and have ordinary trace $o(n)$. Equivalently $\sum_j\sigma_j(C)^{2h}$ diverges but is $o(n)$. This excludes a bounded number of directions as well as a positive fraction of singular values bounded below.

## 4. A separate obstruction using only real swaps

[PROOF of an upper bound, no matching lower bound] Take independent $t\in Z$, $x\in X$ and letters $i,j,k,l,o\in Y$. Denote the endpoint after traversing a string $A$ from $t$ by $t_A$, and use $x_B$ from $x$. Require two real closures
$$
                x_{joi}=x_d,\qquad x_{kol}=x_e
$$
where $d,e$ are determined by the two actual edges at $x$. Require $i,j,k,l,o,d,e\in S$. In a state $A\mid B$ evaluate $\gamma(t_A,x_B)$, requiring both histories to be real. Impose every displayed state below. Each arrow incurs one negation, up to a scalar swap error,
$$
\begin{array}{ll}
 d\mid e\ \to\ e\mid d,\\
 d\mid kol\ \to\ l\mid kod\ \to\ lod\mid k\ \to\ lok\mid d,\\
 e\mid joi\ \to\ i\mid joe\ \to\ ioe\mid j\ \to\ ioj\mid e .
\end{array}                                                       \tag{9}
$$
With the two closures this forces $lok\mid joi$ and $ioj\mid kol$ to have opposite signs. But the following eight comparisons force equal signs,
$$
\begin{split}
 ioj\mid kol &\to iol\mid koj\to ioloj\mid k
             \to iolok\mid j\to iol\mid jok\\
             &\to i\mid jokol\to l\mid jokoi\to loi\mid jok
             \to lok\mid joi .                                    \tag{10}
\end{split}
$$
The only two moves are exchanging final letters and transferring a final pair in the same traversal order to the other history. The former is the scalar comparison at the preceding endpoints. For the latter the two compared states differ by applying the two letters in opposite orders to the respective endpoints, using (7). No cancellation or invented edge is needed, including at the two repeated uses of $o$.

Here are the loads with the full $n^7$ normalization. For (10) fix all five letters. The two vertices of every scalar comparison are reached separately by partial injections of $t,x$, and the compared letters are distinct slots of the five. The second row of (9) uses $t,x,d,k,o,l$. Their law is dominated by uniform before the new path tests. Given these variables, $j$ determines $i$ since the path through $j,o$ must end at $P_d x$. Similarly use $t,x,e,j,o,i$ in the third row. Given $t,x,d,e$, choosing $o,j,k$ determines $i,l$, proving the same for the first row. The real closures themselves are imposed before these projection bounds. At a scalar comparison the failures are the two double signs, of total measure $2K(S)+o(1)$ by the cut of $G$. Consequently the normalized mass of this template is at most
$$
                            30 K(S)+o(1).                         \tag{11}
$$
A positive lower bound for this particular template would suffice. The requirements already include both $x_{jok},x_{koj}$ and both $t_{iol},t_{loi}$, hence simultaneous opposite-order real paths on the other two axes. The count from [two-path count §1](../two-path-count.md) does not give the needed histories. The cyclic orders in §1 do not supply them either.


## 5. Finite checks

[DATA] [Integer checks](check_sparse_walks.py), using seeds 1157303 for the imported partial boards and 1157314 for marks, passed 194 hosts. These include two full cyclic squares at orders three and four to allow all the histories in §4. The checks include 7,694 path pairs, 1,054 distinct endpoint records, 195 ordered cycles with all the relevant hole marks, and 43,584 masked tests of (8) with flip and swap errors retained. The script also checks both forms of the 15 arrows in §4, the four projection loads and the odd error count on 54,354 closed diagrams, allowing repeated letter values. No positive lower bound at large orders is inferred.

