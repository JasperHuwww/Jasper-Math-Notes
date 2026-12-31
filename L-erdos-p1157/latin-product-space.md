# Small spaces of products of partial matching matrices

[PROOF, provisional hand proof] The finite statements are elementary. For their BES consequence use the input in [Latin tensor norms](latin-tensor-norms.md), namely [ordinary scarcity §1](ordinary-scarcity.md) with its stated dependencies. In particular any one of the positive lower bounds on the normalized octahedron count below gives superquadratically many actual four-sets, also after any fixed colouring in the sense stated there.

## 1. Two steps in a partial Latin table

Write $M_s$ for the $X$ by $Y$ incidence matrix of the triples with label $s$ in $E$. Set $\delta=|E|/n^2$. Make a matrix $C$ whose $st$ column is the vectorized $M_s^*M_t$, indexed by pairs in $Y^2$. Include repetitions. Then
$$
   \|C\|_F^2=\sum_{x\in X}d_x^2\ge\delta^2n^3,\qquad
   \|C\|_4^4=\sum_{s,t,u,v}|\langle M_s^*M_t,M_u^*M_v\rangle|^2
             =\nu n^5.                                            \tag{1}
$$
In the first equality a row $x$ supplies the middle of a path. There is at most one such path for given endpoints and labels. For the second, $C$ is exactly the matrix $L$ in [Latin tensor norms (1)](latin-tensor-norms.md) with the $X$ coordinate contracted. In particular for every dimension-$r$ subspace $\mathcal A$ of $Y$ by $Y$ matrices and its orthogonal projection $P$,
$$
      {1\over n^3}\sum_{s,t}\|P(M_s^*M_t)\|_F^2
                      \le \sqrt{\nu r/n}.                         \tag{2}
$$
Indeed $\operatorname{tr}(PCC^*)\le\sqrt r\,\|CC^*\|_F$. Thus an exact product span of dimension $r$ forces $\nu\ge\delta^4 n/r$ for $\delta>0$. More generally a dense table with $O(n^2)$ witnesses at even one orientation must lose all but $o(n^3)$ squared energy under **every** $O(n)$-dimensional product approximation. The approximants may have arbitrary complex entries and the subspace may depend on the table.

This holds on every fixed positive-density mark within a host with small product span. Indeed, let $B_s$ denote the host matchings, and $M_s\le B_s$ those of the mark. Test $C$ against the columns $B_s^*B_t$. Their total squared norm is at most $n^3$ and their inner product against $C$ is at least $\delta^2 n^3$ by entrywise domination. If they lie in an $r$-dimensional space, Cauchy and (2) now give
$$
                          \nu\ge\delta^8 n/r .                      \tag{3}
$$
In (3) both $\delta$ and $\nu$ refer to the **mark**. If the total squared distance of these host columns from the space is at most $\epsilon^2 n^3$, replace $\delta^8$ by $(\delta^2-\epsilon)_+^4$, by projecting the host test first. No upper bound on the actual rank of the marked products is needed.

## 2. Arbitrary length and different hosts

For a list $(A_{i,s})_{s=1}^n$ of matrices at each step $1\le i\le k$, $k\ge2$, take all words
$U_{\bf s}=A_{1,s_1}\cdots A_{k,s_k}$ with independent indices. Two designated steps, in their prescribed positions, use incidence matrices from possibly different partial Latin tables $E_1,E_2$, with arbitrary weights of modulus at most one on actual triples. All other matrices may be arbitrary contractions. Even fixed contractions between steps are allowed. For every $r$-dimensional test space and its orthogonal projection $P$,
$$
   {1\over n^{k+1}}\sum_{\bf s}\|P U_{\bf s}\|_F^2
             \le(\nu_1\nu_2)^{1/4}\sqrt{r/n}.                      \tag{4}
$$
There is no loss depending on $k$.

To see this put $L_i=\sum_s A_{i,s}\otimes\bar A_{i,s}$. Expanding both sides gives
$$
 \sum_{{\bf s},{\bf t}}|\operatorname{tr}(U_{\bf s}^*U_{\bf t})|^2
                    =\|L_1\cdots L_k\|_F^2 .
$$
A fixed insertion $J$ appears as $J\otimes\bar J$. The two designated factors have Schatten four norm at most $(\nu_i n^5)^{1/4}$, and the others have operator norm at most $n$. Schatten Hölder bounds the displayed expression by $(\nu_1\nu_2)^{1/2}n^{2k+1}$. Apply the same trace estimate as in (2). The bound remains valid with one designated table at a cost $\nu_2=1$ if the second step comes from another partial Latin table. Two unrestricted lists of contractions could consist entirely of the identity, so the two Schatten bounds are relevant.

One may also take a different test space of dimension at most $r$ for each fixed choice of the other $k-2$ indices. Indeed apply the two-step proof with fixed intermediate and exterior contractions, then average the other indices. This version only requires a uniform bound or a bound on the mean dimension by concavity of the square root.

For alternating products from the same unweighted partial table, the total squared norm is at least $\delta^k n^{k+1}$. Each nonzero entry counts one path in the $XY$ shadow, with its unique label sequence, and every such path is counted. Here is a direct proof of the path lower bound. If $\delta>0$, start a simple random walk on the bipartite graph on the required side with probability $d(v)/|E|$. Each path has probability $|E|^{-1}\prod_{i=1}^{k-1}1/d(v_i)$. At each inner position the mean degree in logarithms is at least $\log(\delta n)$ by convexity of $d\log d$ with $0\log0=0$. Jensen applied to the reciprocal path probability gives the claim. Consequently for fixed $k$, exact span dimension $r$ implies $\nu\ge\delta^{2k} n/r$.

For a **full** host a marked version has no length loss. In an alternating word use the actual mark at two consecutive factors and the full host everywhere else. The remaining factors are permutations. The marked products are dominated by their host words. Their normalized squared energy is at least $\delta^2$ by (1), including after fixing all other indices. Thus (3) still holds with the dimension of the host word span, even at growing lengths. One can also just undo the exterior permutations in this consecutive case.

## 3. Algebra and comparison with rank removal

An elementary consequence for a full Latin table uses no analytic norm test on its entries. Fix a reference symbol, normalize its matching to the identity, and let $\mathcal A$ be the complex linear span of all permutations generated by the normalized matchings. If $\dim\mathcal A\le Cn$, every positive-density subtable passes (3). It even suffices to have a linear space of dimension $Cn$ containing just all pair quotients. Signed or approximate restrictions on the host are treated in [realigned projections](latin-realignment.md).

For the generated space, this criterion holds if the normalized matchings lie, after arbitrary invertible left and right changes, in a unital associative matrix algebra of dimension at most $Cn$. Indeed write $B_s=U D_s V$ with $U,V$ invertible and $D_s$ in that algebra. Then $B_o^{-1}B_s=V^{-1}D_o^{-1}D_s V$. All the inverses of invertible elements involved lie in the same algebra by the characteristic polynomial. This implication for a full table uses no bound on the condition numbers. The use of a full reference permutation and of invertible matchings matters for this argument.

The product span and [occupied crossing rank](crossing-rank-removal.md) have different roles. Avoidance would force a **large** product span in every dense subtable by (2), and **zero** occupied crossing rank. Neither fact excludes the other by itself. In particular the two-step matrices here count actual paths even when the opposite cross is unoccupied.

## 4. A dictionary of actual products in the converse direction

There is a converse to (2) with the test space spanned by at most $n$ actual products. Take $m\ge1$ independent uniform ordered label pairs, allowing repeats. Let $P_m$ project onto the span of their products. Then
$$
   \mathbb E\, {1\over n^3}\sum_{s,t}\|P_m(M_s^*M_t)\|_F^2
                       \ge {m\over n+m-1}\,\nu .                  \tag{5}
$$
In particular at $m=n$ the expected captured energy is at least $\nu/2$. For a full group table the exact value at $m=n$ is $1-(1-1/n)^n$ since the products are uniform on $n$ orthogonal matrices of squared norm $n$.

Indeed set $p=\operatorname{vec}(M_s^*M_t)/\sqrt n$ for a uniform pair, $K=\mathbb E pp^*=CC^*/n^3$. Then $\|p\|\le1$, $\operatorname{tr}(K^2)=\nu/n$, and $\|K\|\le1/n$ since $C$ is a sum of $n$ contractions of the form $M\otimes\bar M$ in the other orientation. Write $B=\sum_{i=1}^m p_i p_i^*$ for independent samples. We have
$$
 \mathbb E\operatorname{tr}(KB)=m\operatorname{tr}(K^2),\qquad
 \mathbb E\operatorname{tr}(KB^2)
  \le m\operatorname{tr}(K^2)+m(m-1)\operatorname{tr}(K^3)
  \le m(1+(m-1)/n)\operatorname{tr}(K^2).
$$
Apply Hilbert-Schmidt Cauchy in expectation to $P_m K^{1/2}$ and $BK^{1/2}$, using $P_mB=B$. This proves (5) since the left side equals $\mathbb E\operatorname{tr}(KP_m)$. The zero case is immediate.

Consequently vanishing $\nu$ is equivalent to negligible expected energy for this particular sample of $n$ products, to negligible maximal energy among all lists of $n$ actual products, and to negligible maximal energy among all dimension-$n$ spaces. The equivalence concerns the octahedron statistic. No converse from mere existence of a four-set to nonvanishing $\nu$ is used.

## 5. Checks

[Finite checker](code/check_codex_latin_tensors.py) uses a direct dictionary of rectangle labels for (1) on 573 tables including all masks in the cyclic examples of orders two and three. It checked 3,438 choices of axes, 2,292 longer lists, and expected projections for 373,504 ordered random dictionaries by exact rational arithmetic grouping equal spans. It separately compared 1,793 complex contractions with the rearranged Gram formula in floating point. The 42 offset boards test the block projection and marked lower bounds in [realigned projections §4](latin-realignment.md), including exact minima at three and five. The tests cover these instances only.
