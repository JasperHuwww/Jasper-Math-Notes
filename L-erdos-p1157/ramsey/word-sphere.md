# Fixed palettes on products of the original star words

[Proof modulo Borsuk–Ulam, provisional, priority independent review] For the product model of [star tails §§4–6](../star-tails.md) an arbitrary fixed number of colours covering **every** binary word has a polynomial lower bound in the total base size. This contrasts with the stretched exponential examples for two disjoint marks leaving a small uncovered fraction. It is not a bound for unrestricted colourings of the vertices or triples, or for other product laws.

## 1. An antipodal pair count for any colouring of a cube

Fix $c\ge2$ colours and write $d=c-1$. Given $k$ binary signs, write $x^J$ for the word equal to $x$ on $J$ and opposite outside $J$. For any colouring $g$ on the cube put
$$
                     b_J(g)=\Pr_x[g(x)=g(x^J)]
$$
with $x$ uniform. Then
$$
      1\le \sum_{j=0}^{\min(d,k)}
             2^{j+1}\left(\sum_{a=0}^{d-j}\binom{k-j}{a}\right)
                        \sum_{|J|=j} b_J(g).
\tag{1}
$$
This includes the zero-dimensional cube. We use only the ordinary continuous [Borsuk–Ulam theorem](https://arxiv.org/abs/2610.33781) in dimension $d$. In a closed cover of $S^d$ by $d+1$ sets, one contains an antipodal pair. Indeed apply the theorem to the $d$ distances to the first sets (constant one for an empty set). If the two equal vectors have any zero, the corresponding set works. Otherwise both points belong to the last set.

Identify $S^d$ with real polynomials of degree at most $d$ and unit coefficient norm. For each sign word $x$ take the closed set where $x_i P(i)\ge0$ at $1\le i\le k$. The unions by colour give such a closed cover. Thus two words of the same colour fit $P$ and $-P$ respectively. Their set $J$ of agreements has size $j\le d$ since these are roots of $P$. The **set of possible ordered word pairs** with this fixed $J$ has cardinality at most the coefficient in (1). Indeed divide by $\prod_{i\in J}(X-i)$, leaving a nonzero polynomial of degree at most $d-j$. Outside $J$, after multiplying the first signs by the known divisor signs, the resulting sequence has at most $d-j$ changes. At residual zeros arbitrary prescribed signs are allowed, as a small perturbation interpolating the desired nonzero values on those zeros preserves all other signs. There are at most two choices of starting sign and the displayed binomial sum choices of changes. On $J$ there are $2^j$ choices. This proves the claimed bound, also if the remaining list is empty.

Apply the cover argument after multiplying **both words coordinatewise by the same uniform sign vector** in the input to $g$. For each possible ordered pair, the chance of equality of colours is precisely $b_J(g)$. The number of successes is at least one for every translation. Taking expectations gives (1).

## 2. Arbitrary amounts of independent resampling

Let $m_i\ge1$ be real parameters, $S=\sum_{i=1}^k m_i$, $k\ge1$. Draw $D$ uniformly and in each coordinate of $D'$ independently take the opposite sign, except that with probability $1/m_i$ use an independent uniform sign instead. For any full $c$-colouring $f$,
$$
                     \beta=\Pr[f(D)=f(D')]\ge C_c S^{-(c-1)}
\tag{2}
$$
for a positive constant depending only on $c$. The case $c=1$ is immediate.

Let $I$ be the set resampled, of law $\mu$, and let $\beta_I$ denote the conditional agreement probability for that particular resampling set. Define $g_I$ on the remaining coordinates by the most frequent colour over the $I$-cube, breaking ties deterministically. For $J$ disjoint from $I$,
$$
                      b_J(g_I)\le c^2 2^{|J|}\beta_{I\cup J}.
\tag{3}
$$
Indeed when resampling $I\cup J$ the chance that the two words agree on all of $J$ is $2^{-|J|}$. Conditional on this, outside $I$ the base words are uniform and related exactly by $x\mapsto x^J$. Equality of the two majority colours gives chance at least $1/c^2$ of the actual colours both being that colour by independent resampling on $I$.

Apply (1) on the remaining coordinates, insert (3), and average over $I$. At fixed $I'=I\cup J$ and fixed $j$, the coefficient from the probability weights is bounded by
$$
      \sum_{\substack{J\subseteq I'\\ |J|=j}}
                \mu(I'\setminus J)
       =\mu(I')\sum_{\substack{J\subseteq I'\\ |J|=j}}
                     \prod_{i\in J}(m_i-1)
       \le \mu(I')S^j .
$$
This identity holds also at $m_i=1$ with zero summands. The remaining face count is $O_c((1+k)^{d-j})$. Hence $1\le O_c(S^d)\sum_{I'}\mu(I')\beta_{I'}$, proving (2).

## 3. From crossed colours to an actual square

Take the direct product of the original [three-star tables](../three-stars.md) at integer base orders $m_i$. At any fixed pivot let $D,D'$ denote the crossed colour words and $A,B$ the matched words. For the full colouring $f$ read on the words, put
$$
              Q=\Pr[f(A)=f(B)=f(D)=f(D')].
$$
The crossed pair has the law of §2. For each colour class write $\beta_j$ for the probability of both crosses in that class. By [star tails §6](../star-tails.md), the probability of all four in that class is at least $\beta_j^4$. Thus
$$
              Q\ge\sum_j\beta_j^4\ge c^{-3}\beta^4
                      \ge C'_c S^{-4(c-1)} .
\tag{4}
$$
Since $S\le\log_2 n$ at product order $n$, repetitions cost only $1/n$ and a fixed four-set is read in at most a constant number of ways. This gives $\Omega_c(n^3/(\log n)^{4(c-1)})$ actual monochromatic four-sets, at any fixed pivot. Independent additional factors ignored in the colouring leave the statement valid.

For completeness here is my check of the conditional step. In a coordinate with different matched base cells the three words $A,B,D$ give independent fair bits and $D'$ is the opposite of $D$. In a common base cell $A,B,D$ are again fair independent and the fourth is their binary sum. This follows by conditioning on the actual pivot and the two base inputs in the three-star equations. The matched readings use separate free incident entries and one cross uses an additional independent entry. Thus for $m_i\ge2$ an agreement of crossed bits forces the matched bits equal, with a fresh fair value. On a disagreement the matched bits have uniform marginals and correlation $-1/(2m_i-1)$, of absolute value at most $1/3$.

Use the two-point inequality (7) of the peer note with $a=2/3$. In the mean-one case the single-bit proof bounds the power mean of $1\pm x$ by $\sqrt{1-(1-a)x^2}$ since $\tanh((1-a)\operatorname{arctanh}x)\ge(1-a)x$. This follows by concavity, and comparison of the two logarithmic derivatives gives the indicated direction. The product of the two bounds is at most $1-(1-a)xy$ by squaring. Conditioning one coordinate at a time gives the tensor statement.

For order-one coordinates let $u$ be the crossed difference there, also the matched difference. Condition on $u$ and the crossed agreement set on the other coordinates. The two crossed words are $(d,z,x),(d+u,z,\bar x)$ for independent uniform portions, with $z$ on the agreements. For the indicator $F$ of a class let $w(d,z)=\mathbb E_x F(d,z,x)$ and let $b$ be the conditional probability of two crossed hits. Then $b^2\le\mathbb E_{d,z}w(d,z)w(d+u,z)$ by bounding the joint probability at fixed $d,z$ by the geometric mean and applying Cauchy. Conditional on the full crossed words, the matched words have the same difference in the first portion with a fresh uniform starting word, fresh common agreement bits, and the bounded correlations above on the last portion. The matched success probability is therefore at least $\mathbb E_{d,z}(w(d,z)w(d+u,z))^{3/2}\ge b^3$. Average after multiplying by both crossed indicators to obtain the asserted fourth power. When all $m_i\ge2$, the simpler estimate for a class of density $\rho_j$ is $\rho_j^3\beta_j$. In particular if all nonempty classes have a uniform density floor, (4) improves to exponent $c-1$ on this restricted family.

The proof of (2) uses actual coverage of every word. Applying it to two opposite tails with a middle interval omitted would discard the term that can carry the antipodal collision. The exponents in (2) and (4) are only sufficient. The peer estimate for two colours is stronger.


## 4. A nearly half-dense mark and the scale of the omitted middle

[Proof, provisional] There is an absolute $c_0>0$ such that a **single** mark of density
$$
                 \rho\ge\tfrac12-c_0 S^{-1/4}
$$
in the word model has crossed probability $\beta\gg S^{-5/4}$, and four-position probability $Q\gg S^{-5/4}$. Here $\beta,Q$ refer to that mark alone. Two disjoint marks covering all but at most $2c_0 S^{-1/4}$ of the words therefore have the same polynomial obstruction. The proof uses an elementary vertex-boundary estimate and a random grouping of coordinates. It does not use §1.

First, the closed one-step neighbourhood of a set of density $a$ in an $n$-cube has density at least
$$
                        a+a(1-a)/\sqrt n\qquad (n\ge1).
\tag{5}
$$
For $n=1$ this is direct. Split along the last axis into densities $a\pm u$ with $u\ge0$. Both neighbourhood sections contain a copy of the larger section, giving gain at least $u$. If $u<a(1-a)/\sqrt n$ then $u^2\le a(1-a)/(4n)$. Induction inside each section gives gain at least $(a(1-a)-u^2)/\sqrt{n-1}\ge a(1-a)/\sqrt n$, proving (5). For a set inside the even half of an $\ell$-cube, the open one-step neighbourhood in the odd half obeys (5) with $n=\ell-1$ and relative densities. Project away the final bit. Each half is in bijection with the smaller cube and the final bit flip gives the self step.

Use binary addition and put $p_i=1/(2m_i)$, $\ell=\lceil 2\sqrt S\rceil$. Call axes with $m_i>\ell$ heavy. Their number is at most $S/\ell\le\ell/4$. Assign each heavy axis to a distinct bucket in $[\ell]$. For every other axis, independently assign it to each bucket with probability $1/(2\ell)$, leaving it unassigned with probability $1/2$. Here an axis has at most one bucket. The resulting linear map $T$ from the bucket cube to the word cube copies the indicated bucket bit to each assigned axis, with zero elsewhere. Choose independently a uniform translation $x$ of the word cube. For the indicator $F$ of the mark consider the set
$$
                   \mathcal A=\{u\text{ even}: F(x+Tu)=1\}.
$$
Write $a$ for its density within its half. Then
$$
        \mathbb E a=\rho,\qquad
        \mathbb E a(1-a)\ge\tfrac12\rho(1-\rho).                 \tag{6}
$$
Indeed the second moment is the mean correlation at $Tz$ for uniform even $z$, by translating the first point. Every nontrivial binary character supported on heavy axes alone averages to zero on this law, since its set of buckets is nonempty and proper. For a character meeting $j\ge1$ other axes, averaging first over their assignments gives a factor $(1-|z|/\ell)^j$ where $|z|$ is Hamming weight. Its mean absolute value is at most $1/2$, since each bit of a uniform even word is fair for $\ell\ge2$. Parseval gives (6).

Fix for the moment any offset $w$ in the word cube and take the odd half set $\mathcal B$ defined by $F(x+w+Tv)=1$. Its mean relative density is also $\rho$. The fraction of odd points of $\mathcal B$ adjacent to at least one point of $\mathcal A$ is at least the sum of the two relative densities minus one plus $a(1-a)/\sqrt{\ell-1}$. Each such point supplies an edge. On sampling a uniform even point and a uniform bucket flip, the mean probability that both tests pass is therefore at least
$$
         \ell^{-1}\left(2\rho-1+
                     \frac{\rho(1-\rho)}{2\sqrt{\ell-1}}\right).
\tag{7}
$$
For example $c_0=1/100$ makes this $\gg\ell^{-3/2}$. The expression in parentheses increases with $\rho$, and $\ell\le3\sqrt S$.

Take $w$ to be the all-ones vector plus an independent random adjustment on nonheavy axes. Write $a_0=1/(2\ell)$ and choose the adjustment on axis $i$ with probability $(p_i-a_0)/(1-2a_0)$ there. Given the chosen bucket, the resulting move relative to the antipode has independent bit probabilities $p_i$ on nonheavy axes, since the assignment choices were independent. The first sampled word is uniform independently of the move by the uniform $x$. The heavy move is empty or flips one specific axis, each specific flip having probability $1/\ell$. Under the desired independent law on those axes, the empty move has probability at least $1-\sum_{\rm heavy}p_i\ge7/8$, and each particular single flip has probability at least $7/(16m_i)$. Thus the sampled law is dominated by $O(1+S/\ell)$ times the desired one. Dividing (7) by this bound proves $\beta\gg S^{-5/4}$.

To pass to $Q$, let $U$ be the order-one axes in §3 and let $\rho_0$ be the sectional mean of $F$ over them as a function of all other coordinates. The crossed words are independent on $U$. Applying Cauchy to the two centred sectional means gives
$$
           \beta\ge 2\rho^2-\mathbb E\rho_0^2,\qquad
           \rho-\mathbb E\rho_0^2\le\beta+\rho(1-2\rho).
$$
For each agreement set and difference in §3, the mean square of the portion of $w(d,z)$ centred in $d$ is at most $\rho-\mathbb E\rho_0^2$ by Jensen. Hence $\mathbb E w(d,z)w(d+u,z)\ge \rho^2-\beta-\rho(1-2\rho)$, by centring and Cauchy. For $\beta<1/10$ and $\rho\ge0.49$ this is bounded below by an absolute positive constant. The same conditional argument as in §3 gives $Q\gg\beta$. When $\beta\ge1/10$ use $Q\ge\beta^4$.

The exponent $1/4$ locates a change of behaviour at the level of powers of $S$. At any fixed $\theta<1/4$, $\theta>0$, the parameters of [star tails §2](../star-tails.md) can have omitted mass $O(S^{-\theta})$ and $Q\le\exp(-\Omega(S^{(1-4\theta)/3}))$ for the two marks together. In fact set $\epsilon=l^{-3\theta/(1-4\theta)}$ there and let $l\to\infty$. Then $S=km\asymp l^3/\epsilon^4$ and the estimates follow. This comparison does not fix a sharp constant or the transition within subpower factors.

