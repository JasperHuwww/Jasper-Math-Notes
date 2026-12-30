# Arbitrary dense subsets of random diagonally cyclic squares

[PROOF, local draft modulo Eberhard–Manners–Mrazović, unrefereed] 2026-12-27. This strengthens the invariant-subset conclusion of §12.30. It uses bounded joint probabilities of a random transversal and a diagram count. There is no union bound over subsets of the square.

## Statement

Take a finite abelian group $G$ of odd order $n\to\infty$ (in particular $\mathbb Z/n$) and choose an orthomorphism $\theta$ uniformly, meaning both $\theta(t)$ and $\theta(t)-t$ are permutations. Put $L(a,c)=a+\theta(c-a)$. For every fixed $\kappa>0$ with probability tending to one **every** subset of at least $\kappa n^2$ cells has at least $c_\kappa n^3$ ordered nontrivial boxes with equal antidiagonal letters. The subset need not be invariant under any translations. The proof gives the (H) hypothesis with high probability.

## 1. A local counting lemma for orthomorphisms

For each fixed $r$ consider prescribed pairs $(u_i,v_i)$ with all $u_i$ distinct, all $v_i$ distinct, and all $v_i-u_i$ distinct. For a uniform orthomorphism $\pi$,
$$
\Pr[\pi(u_i)=v_i\ (1\le i\le r)]=(1+o_r(1))n^{-r}
\tag{1}
$$
uniformly in compatible prescriptions. A violation of distinctness in the images or differences has probability zero for distinct inputs.

Here is a derivation including the effect of deleting values. For $U\subset G$ of size $r$, let $N=n-r$ and let $A_U(\chi)$ be the expectation of $\prod_{i=1}^N\chi_i(x_i)$ for a uniform ordering of $G\setminus U$. Write $A$ for the undeleted coefficient of length $n$. An $m$-sparse character has exactly $m$ nontrivial coordinates. The distance from constants is the minimum such $m$ over all common character shifts.

**[LIT] Inputs.** In [Eberhard, Manners and Mrazović, Additive triples of bijections](https://arxiv.org/pdf/1510.05987), Theorems 1.2–1.3 and §7 (especially pp. 19–21, combining Theorem 5.1 and Proposition 6.1), divide Fourier coefficients by $n!/n^n$ to use the expectation convention. The consequences needed here are
$$
\sum_{\chi} A(\chi)^3=(e^{-1/2}+o(1))n,\qquad
\sum_{\chi:\,m\text{-sparse}}|A(\chi)|^3\le C e^{-c_0m}
\quad(0\le m\le\epsilon_0 n).
$$
The second follows by taking $\epsilon_0$ small in their $\exp(O(m^{3/2}/\sqrt n+\sqrt m))2^{-m/2}$ bound. For distance at least $\epsilon_0 n$ their medium- and high-entropy **absolute** bounds are exponentially small: multiplicities with no class larger than $(1-\epsilon_0)n$ have multinomial entropy bounded below by a positive constant. The same estimates apply over odd abelian groups as in their Theorem 1.3. The sign convention on characters is immaterial, and $A$ is real by negation symmetry. Consequently for any fixed $B$ one can take $M=\lceil K_B\log n\rceil$ with
$$
\sum_{\operatorname{dist}(\chi,\mathrm{const})>M}|A(\chi)|^3=O(n^{-B}).
$$
Indeed the sparse tail costs at most $n$ choices of common shift.

**[PROOF] Large distance after deletion.** Condition the last $r$ positions of an undeleted ordering to take the elements of $U$ in a prescribed order. Fourier expansion of these conditions gives
$$
|A_U(\chi)|\le \frac{(n)_r}{n^r}\sum_{\eta\in\widehat G^r}|A(\chi,\eta)| ,
$$
where $(n)_r$ is a falling factorial. Appending coordinates cannot decrease distance from constants. Cubing and summing thus costs at most $n^{2r}$ in the last tail bound. Choose $B>2r+2$. This works uniformly in $U$.

**[PROOF] Small distance after deletion.** Shift the majority character to the identity. For a fixed support $I$ of size $m\le M$ use the coefficient of $\prod_{i\in I} t_i$ in
$$
\prod_{x\in G}\left(1+\sum_{i\in I}\chi_i(x)t_i\right)
\prod_{x\in U}\left(1+\sum_{i\in I}\chi_i(x)t_i\right)^{-1}.
$$
The coefficient counts injective assignments avoiding $U$, with the character weights. Writing $b_J$ for the corresponding squarefree coefficient in the second product gives
$$
A_U(\chi)=\sum_{J\subset I} b_J\frac{(n)_{m-|J|}}{(N)_m}
 A(\chi_{I\setminus J},1,\ldots,1).
$$
Here $b_\varnothing=1$, and $|b_J|\le j!\binom{r+j-1}{j}$ for $j=|J|>0$ by assigning ordered lists to the $r$ inverse factors. Positions in $A$ are padded to length $n$. The factor at $j=0$ is $1+O_r(M/n)$ and the ratio at $j>0$ is at most $2(2/n)^j$ for large $n$.

On the set of all $m$-sparse characters of length $N$ use counting $\ell^3$ norm. For the sum with a given $j>0$, the cube of the norm is bounded by
$$
\binom mj^2
\left(2(2/n)^j j!\binom{r+j-1}{j}\right)^3
\binom Nj n^j C e^{-c_0(m-j)} .
$$
Indeed first use the cube-of-a-sum bound over $J\subset I$, then choose $J$ from $N$ coordinates and assign its characters freely. The remaining support sum embeds in the full sparse sum. The cube root is at most $O(1)(C_r(M+1)^2 n^{-1/3})^j$ by the elementary factorial bounds. Summing over $m\le M$ and $j$ is $o(1)$. Thus on the **whole** union of these sparse layers $A_U$ differs from the padded $A$ in $\ell^3$ by $o(1)$ and has bounded $\ell^3$ norm. The sum of the padded $A^3$ differs from the full sparse sum by $o(1)$, since on layer $m$ the retained fraction is $\binom{N}{m}/\binom{n}{m}=1-O_r(M/n)$ by permutation invariance.

**[PROOF] Finish (1).** For three deleted lists $U,V,W$ satisfying $\sum U+\sum V+\sum W=0$, a common character shift contributes phase one to $A_U A_V A_W$ because $\sum G=0$. Each vector within distance $M$ has a unique majority character. The two estimates and Hölder therefore give
$$
\sum_{\chi\in\widehat G^N}A_U(\chi) A_V(\chi) A_W(\chi)
=(e^{-1/2}+o_r(1))n.
$$
By Fourier inversion, the number of ordered triples of orderings of the complements adding to zero coordinatewise is this sum times $(N!)^3/n^N$. Use the deleted lists $u_i,v_i-u_i,-v_i$. Every orthomorphism with the prescriptions occurs $N!$ times. Divide by the total number $(e^{-1/2}+o(1))(n!)^2/n^{n-1}$ of orthomorphisms. The ratio is $(1+o_r(1))n^r/(n)_r^2$, proving (1).

## 2. A translated matching diagram

The matching for symbol $s$ is precisely
$$
(x,y)=(s+u,s+\pi(u)),\qquad \pi(u)=u+\theta^{-1}(-u).
$$
The map $\theta\mapsto\pi$ is a bijection on orthomorphisms since $\pi(u)-u=\theta^{-1}(-u)$ and $\pi(u)=t-\theta(t)$ for $u=-\theta(t)$. Thus (1) applies.

Use $W=\mathbb E_s T_s^{\otimes2}$ from [Theorem Q](theorem-Q.md), on the invariant set $U$ of ordered cell pairs with distinct rows and distinct columns. Put $T=\operatorname{tr}(W^{10}|_U)$. It is at least one. As in [the fixed-exponent argument](fixed-exponents.md), $n^{10}T$ counts four closed tracks with a common ten-letter word, two starting in each orientation. At a given time the two tracks of the same orientation occupy different positions, by bijectivity. We first keep only cyclically nonbacktracking words, i.e. $s_t\ne s_{t+1}$ including the wraparound. We do **not** condition the distribution of $\pi$.

Partition the forty edge occurrences by equal offset pairs $(u,\pi(u))$. Suppose there are $k$ classes. For an upper bound introduce variables $a_j,b_j$ for the two offsets of each class and $s_0,\ldots,s_9$ for the word. Distinct classes must have distinct first coordinates, distinct second coordinates and distinct differences. Ignore incompatible assignments. For each compatible assignment the probability is $(1+o(1))n^{-k}$ by (1), uniformly since $k\le40$. The data determine all track vertices.

Form a multigraph with $2k$ vertices, one for each $a_j,b_j$. Every track junction, between times $t$ and $t+1$, equates two translated coordinates of the same type and contributes an edge
$$
v-v'=s_{t+1}-s_t .
$$
All $2k$ vertices occur since every occurrence has two endpoints. Loops are impossible by nonbacktracking. If the number of connected components is $h$, then $h\le k$. Given the word at most $n^h$ assignments remain, by following spanning trees. Hence any partition with $h<k$ contributes $O(n^{-1})$ to the normalized expected trace.

If $h=k$, each component consists of two vertices with parallel edges allowed. If $k<40$, some class repeats, so there is a parallel pair. For junctions at distinct times the equations impose
$s_{t+1}-s_t=\pm(s_{t'+1}-s_{t'})$. This costs a factor $1/n$ even for composite order since one variable has coefficient $\pm1$. At the same time and same coordinate type there are only two tracks, of the same orientation. Parallel edges in the same direction would identify their positions, excluded by $U$. Oppositely directed parallel edges would give $2(s_{t+1}-s_t)=0$, excluded by odd order and nonbacktracking. Thus every repeated-class partition contributes $O(n^{-1})$ or zero.

There are only constantly many partitions. For the one with $k=40$ we have at most $n^{10+40}$ assignments and probability at most $(1+o(1))n^{-40}$. Consequently the nonbacktracking contribution has expectation at most $1+o(1)$.

## 3. Restoring backtracks and supersaturation

For each adjacent equality of symbols the two identical involutions cancel. Cyclically rotate the trace if necessary. Summing the repeated letter costs $n$, hence the total omitted part is at most
$$
10 n^{-1}\operatorname{tr}(W^8|_U)\le 10 n^{-1/5} T^{4/5}
$$
by Hölder over at most $n^4$ eigenvalues. By concavity,
$\mathbb E T\le 1+o(1)+10 n^{-1/5}(\mathbb E T)^{4/5}$.
Since $\mathbb E T\ge1$ this gives $\mathbb E T=1+o(1)$. Markov on $T-1$ gives $T=1+o(1)$ in probability. Self-adjointness bounds the nonconstant spectral norm on $U$ by $(T-1)^{1/10}$. The discarded pairs have density at most $2/n$. The box contraction in §3 of [fixed-exponents.md](fixed-exponents.md) and [one-part counting](one-part-counting.md) prove the statement.

**Scope.** The trace argument uses only the one-sided upper half of (1) up to forty prescriptions. It does not imply a bound for an adversarial fixed orthomorphism. The use of odd order in the diagram is explicit, independently of its use in the Fourier estimates.
