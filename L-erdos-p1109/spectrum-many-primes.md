# Simultaneously rich splittings at up to fourteen distinct primes

> Historical hypothesis. For the stated range of $u,v$ and the full squarefree-sum condition, the large-set hypothesis here is ruled out asymptotically by [the three-prime proof](upper-eight-eleven.md). The route out of §5 was to take $k=3$, freeze exactly two labels and sum with the cubic weights. The exact threshold $j=2k/3$ already gives boundedly many products at fixed nonzero integer.

Local draft, 2026-12-27. This extends [the semiprime test](spectrum-products.md), including odd numbers of factors on each side. The arithmetic hypothesis remains that a single squarefree-sum set $A\subseteq [1,N]$ of size $M\ge N X^{-1+v}$ exists, $X=\lfloor N^{1/(15/4-u)}\rfloor$, $0<u<1/100$ and $0<v<4u/15$. Put $B_0=4u-3v$. The size estimate for the individual dictionaries below is weaker than for two factors. The point is the number of simultaneous splittings of the same integer relation.

## 1. The conclusion

Fix $2\le k\le7$. Take primes $p$ in $P=(X^{1/k}/2,X^{1/k}]\cap\mathbb P$. There are symmetric dictionaries of labelled fractions $x=(p,a)$, $\theta_x=a/p^2$ with $p\nmid a$, at most $X^{2B_0+o(1)}$ per prime. Each label carries a sign $s_x=\operatorname{sgn}(\operatorname{Im}F(\theta_x))$ and a positive weight $w_x$, where $F(\theta)=M^{-1}\sum_{n\in A}e(n\theta)$. The weights are even under reflection, the signs odd, and
$$
 \sum_{x\text{ at }p} w_x^2\le1,\qquad
 |\operatorname{Im}F(\theta_x)|\ge w_x\ge X^{-B_0-o(1)}. \tag{1}
$$
There is a family $\mathcal E$ of ordered $2k$-tuples on **distinct** primes of total product weight at least $X^{1+v-o(1)}$. For each tuple put
$$
 L=\prod_{i=1}^{2k}p_i^2,\qquad
 \Delta=L\left(\sum_i\theta_i-\operatorname{nint}\left(\sum_i\theta_i\right)\right).
$$
Then
$$
 X^{1/4+3v/4-o(1)}\le|\Delta|\le X^{1/4+u},\qquad
 \Delta\equiv a_i\prod_{j\ne i} p_j^2\bmod p_i^2\quad\text{for every }i,\qquad
 \prod_i s_i=(-1)^k. \tag{2}
$$
For each choice of $k$ slots $I$ and any occurring assignment to those slots we have
$$
 \sum_{\text{completions in }\mathcal E}\prod_{j\notin I} w_j
       \ge X^{v-o(1)}\prod_{i\in I} w_i . \tag{3}
$$
In the ambient dictionaries the $k$-term sum on **every** $I$ has between $X^{v-o(1)}$ and $X^{(4u-v)/2+o(1)}$ neighbours within $2/N$, counted as unordered sets of $k$ labels on distinct primes. For the lower bound one may require equal product of signs. Distinct such neighbours have mutually disjoint underlying prime sets. There are $\binom{14}7/2=1716$ complementary splittings for $k=7$. The first and second halves are special in the proof, since they also satisfy a large joint Fourier test up to reflection. The intermediate splittings need not satisfy that extra test.

## 2. Positive local scores for odd as well as even $k$

Let $b_{p,a}=\operatorname{Im}F(a/p^2)$ and $D_p^2=\sum_{a=1}^{p^2-1}b_{p,a}^2\ge1$. Start with all nonzero numerators, using $w_{p,a}=|b_{p,a}|/D_p$. Put
$$
 g_p(n)=-i\sum_{a\ne0}(b_{p,a}/D_p)e(an/p^2)
 = {p^2\over 2D_p}\big(\nu_p(n)-\nu_p(-n)\big),
$$
where $\nu_p$ is the distribution of a uniformly sampled member of $A$ modulo $p^2$. The formula follows by Fourier inversion. For $n\in A$ the second term is zero. In particular $g_p(n)\ge0$ on $A$ and $\mathbb E_A g_p=D_p\ge1$. Positivity holds **before** any truncation. It need not survive truncation.

Also $\sup_{n\in A}g_p(n)=o(|P|)$ uniformly. Indeed each residue class is a progression of length at most $\lceil N/p^2\rceil$ inside the interval. Use [the progression density estimate](spectrum-progressions.md), §1, to get
$$
 p^2\|\nu_p\|_\infty\ll
 {N\over M}(N/p^2)^{-4/15+o(1)}
 \le X^{8/(15k)+4u/15-v+o(1)}=o(X^{1/k}/\log X).
$$
For the ceiling, one may take a progression of length $\lfloor N/p^2\rfloor$ and pay one extra point. The estimate uses the full squarefree-sum hypothesis at the smaller progression scale.

Write $G=\sum_{p\in P}g_p$. On the subset where $G\ge |P|/2$, the $k$th power $G^k$ is supported up to relative error $o(1)$ on products of distinct primes. Indeed sample $k$ times independently with probabilities $g_p/G$ and bound repeated choices by $\binom k2\max_p g_p/G=o(1)$. The integral of $G$ on this subset with the original probability measure is at least $|P|/2$. Jensen or Hölder therefore gives
$$
 \sum_{p_1<\cdots<p_k\in P} \mathbb E_A\prod_{j=1}^k g_{p_j}
                  \gg_k |P|^k. \tag{4}
$$
This avoids applying Jensen to an odd power of a possibly signed truncated score. There is also an elementary variant using the exponent $3/4$ in the progression bound since $1/16+1/(2k)+u/4-v<1/k$ for $k\le7$.

## 3. Retaining signs, magnitudes and disjointness

The local sum for a labelled $k$-set $J$ is $\alpha_J=\sum_{x\in J}\theta_x$ modulo 1. Write $w_J=\prod_{x\in J} w_x$ and $s_J=\prod_{x\in J}s_x$. Expanding (4) gives
$$
 \sum_J w_J s_J\operatorname{Re}\big((-i)^k F(\alpha_J)\big)
      \gg_k |P|^k,\qquad \sum_J w_J^2\le |P|^k. \tag{5}
$$
The second bound holds by summing first over labels in each prime set. Apply [the composite pool bound (4)](spectrum-products.md) to all $k$-prime products in the band. With Cauchy–Schwarz the loss outside the pools is $o(|P|^k)$. All tuples having some $p\mid a_p$ may be discarded, since their reduced denominators are at most $2 X^{2-1/k}$, so their mutual separation exceeds $1/N$ for large $N$ by
$$
 4-2/k < 15/4-u .
$$
Their squared mass is $O(N/M)$. This inequality is one reason to stop at $k=7$.

The retained count is at most $X^{1+B_0+o(1)}$. Delete terms with $w_J<X^{-B_0-o(1)}$ by count, and terms with $|\operatorname{Re}((-i)^k F(\alpha_J))|<X^{-B_0/2-o(1)}$ by Cauchy–Schwarz, using sufficient slack as in the preceding note. Each deletion costs $o(|P|^k)$. Every factor in a surviving term has weight at least $X^{-B_0-o(1)}$ since the other weights are at most one. These individual threshold sets give the symmetric dictionaries and (1). Discard negative contributions to (5).

Group the positive terms by bin and product of signs. As in [the semiprime argument §6](spectrum-products.md), the sum of the squared group weights is at least a constant times $|P|^{2k} M/N$. The identical pairs of terms cost $O(|P|^k)$, negligible. Different $k$-sets with a common prime have frequencies either identical, in which case all labels agree by CRT, or separated by at least $(4 X^{4-2/k})^{-1}$. Thus even a $4/N$ window contains pairwise disjoint $k$-sets for large $N$. This is the second use of $k\le7$. Negate the labels of the second term of each distinct pair and order the slots using a fixed order in each half. The total product weight so obtained is $\gg_k X^{1+v}/(\log X)^{2k}$, and the sign condition in (2) follows from the reflection of $k$ labels.

## 4. Simultaneous pruning

Each choice of $k$ of the $2k$ slots now gives two $k$-sets of frequencies within $1/N$ after reflecting the complement. Their products of signs are equal. Forgetting the slot orders has bounded multiplicity depending only on $k$. The count of $k$-sets uses [the composite four-cluster estimate](spectrum-products.md), §1, and $\sum_J w_J^2\le X$. Therefore all three deletions in the semiprime proof are valid with constants depending on $k$.

More explicitly, a side having fewer than $T$ neighbours of its colour at radius $2/N$ costs $O_k(TX)$ by bounding the degree on **both** sides of the comparison at radius $1/N$. More than $H$ ambient neighbours costs $O_k(X^{1+4u+o(1)}/H^2)$ by squaring the count on a bounded number of adjacent bins. Finally $|\Delta|\le D$ implies distance at most $2^{4k}D/X^4$ in any of the splittings, since $L\ge X^4/2^{4k}$. At that resolution the squared bin-weight sum is $O_k(TX+D^4 X^{o(1)}/T^2)$ by separating occupancies at $T$. Choose $T=X^{v-o(1)}$, $H=X^{(4u-v)/2+o(1)}$, $D=X^{1/4+3v/4-o(1)}$, with the slack for $D$ larger than that for $T$. These deletions preserve a positive proportion of the weight. The upper bound and congruences of (2) follow from the original distance and the exact sum. Iteratively deleting a fixed labelled side with too small a weighted completion sum costs in total at most $O_k(TX)$, again by summing $w_J^2$. This gives (3) and finishes the argument.

## 5. What can be counted without new input?

For a fixed label and one fixed nonzero $\Delta$ in (2), the product of the other $2k-1$ primes lies in at most two residue classes modulo the fixed prime square. More generally, fixing $j$ labels gives at most $2^j$ residue classes for the product of the other primes modulo $\prod_{i\le j}p_i^2$. Its size is $O(X^{(2k-j)/k})$, so for $j>2k/3$ this limits the remaining prime sets to $O_k(1)$ at each $\Delta$. The remaining labels are recovered by reduction of (2) at the remaining primes. The count still costs up to $Y$ values of $\Delta$, too much compared with $X^v$ completions. A proof must go beyond solving the divisibilities one fixed side at a time.

