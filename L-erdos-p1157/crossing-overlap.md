# Pairwise overlap suffices for (H) on the image

[PROOF, provisional hand proof] We sharpen [crossing descent](crossing-descent.md) when the fine densities are large. We use its notation. All statements apply on arbitrary subsequences. The examples in [crossing coded](crossing-coded.md) give sharpness at the half threshold.

## 1. A two-arm condition

Fix the coarse pivot axis $i$, and abbreviate $p_e(t)=d_{e,i}(t)$. At each pivot $s$, for two arms $e,e'$ incident there put
$$
                     P_s(e,e')=\mathbb E_t p_e(t)p_{e'}(t).
$$
Suppose the fine table satisfies (H) at this axis. Any sequence $D\subset M$ satisfying
$$
 \lim_{\tau\downarrow0}\limsup_n
   n^{-3}\sum_s\#\{e,e'\in D_s:P_s(e,e')\le\tau\}=0                \tag{1}
$$
has (H) at this axis. In particular it suffices to have overlap for pairs. An intersection of four supports of fine labels is not required.

For real unit-bounded arrays $f,g$ on the coarse cells let $H_s$ be the matrix on arms of $D_s$ in [descent §2](crossing-descent.md), padded with zeros to order $n$. Denote by $c(A)$ the cut norm with two real tests bounded by one and denominator $n^2$. If $|A|\le1$ then $b(A)\le c(A)\le b(A)^{1/4}$, by freezing the two other indices in the box and by Cauchy. The cut norm of $\operatorname{diag}(p)A\operatorname{diag}(p)$ is bounded by the fourth root of the box integral with weight $p$ on each variable. Apply the cut estimate to $\operatorname{diag}(\sqrt p)A\operatorname{diag}(\sqrt p)$ and absorb the remaining factors into the two tests. By convexity and the fine calculation of [descent §2](crossing-descent.md),
$$
               \mathbb E_s c(H_s\circ P_s)
                            \le L_T(f^\uparrow,g^\uparrow)^{1/4}.
$$
Here $\circ$ is entrywise multiplication. Restricting to the arms of $D_s$ costs nothing by box monotonicity.

Entrywise multiplication by $P_s$ contracts the cut norm, since it is an average of products of two unit-bounded unary factors. Expand $1-(1-P_s)^k$ as a polynomial entrywise, for a positive integer $k$. The absolute coefficient sum is $2^k-1$, with zero constant coefficient. Applying the cut estimate after one factor of $P_s$ gives
$$
 L_D(f,g)\le (2^k-1)L_T(f^\uparrow,g^\uparrow)^{1/4}
      +e^{-k\tau}+n^{-3}\sum_s\#\{e,e'\in D_s:P_s(e,e')\le\tau\}.
                                                                    \tag{2}
$$
Use (2) for $g=f$ of vanishing box power. Take the order limit first, then $k\to\infty$ at fixed $\tau>0$, then $\tau\downarrow0$. This gives the claim by the one-step criterion.

In particular $P_s(e,e')\ge d_e+d_{e'}-1$. If $d_e\ge1/2+\epsilon$ on all entries, for any fixed $\epsilon>0$, **the full image $M$** has (H) at every orientation where $T$ does. The same holds after ignoring $o(n^2)$ exceptions. There is a failure example with $d_e=1/2$ identically, even with (H) on all fine axes and a full coarse table.

## 2. A single sample on each exceptional arm

Suppose now that
$$
              \inf_{e\in M} d_e\ \ge\ \delta >
                           (3-\sqrt5)/2.                          \tag{3}
$$
At any nonempty set of prescribed orientations with fine (H), there is a **single** $D$ with coarse (H) at all those orientations with
$$
                    |D|\ge\sum_{e\in M}d_e-o(n^2).                 \tag{4}
$$
In (3) one may discard any exceptional entries before starting. The bound also holds when some $d_e$ tend to $1/2$ from below. In fact one can retain all entries not flagged below. At density $1/2$ in every cell, (4) is sharp even if all three orientations are requested, by [crossing coded §§1–4](crossing-coded.md) with one coded axis and two tags.

Choose $1-\delta<c<\sqrt\delta$ and a fixed $\xi>0$ small enough that
$c+\delta-\xi>1$ and $c^2+2\xi<\delta$. Flag an arm at an axis if the fraction of fine values where $p_e(t)\ge\xi$ is at most $c$. This fraction is always at least $d_e-\xi$. By pair injectivity an arm flagged at two axes would have density at most $c^2+2\xi$, impossible. On any pair of arms at a pivot where at least one is unflagged, the overlap is at least $\xi^2(c+\delta-\xi-1)>0$.

At each prescribed pivot vertex sample one independent uniform $t_s$. For an entry flagged at such a vertex retain it with probability $p_e(t_s)$, independently given the samples. Retain all other entries. This specifies one subtable because there is at most one flag per entry. The mass has normalized variance $O(1/n)$ by counting pairs sharing a vertex. For two distinct flagged arms the probability of joint retention is $P_s(e,e')$. Thus the expected normalized bad-pair count in (1) is at most $\tau+1/n$ for small $\tau$. The variance is $O(1/n)$ since at a given orientation only the pairs with two flags at the same pivot enter that count, and the pivot samples are independent. By concentration and a slow diagonal over fixed thresholds, there is a realization with (1) at all the prescribed axes and the asserted mass. If exact marginals $d_e$ are wanted for a fixed list of weighted tests, thin the unflagged entries independently. This preserves (1).

## 3. At the endpoint

Suppose all densities are at least $1/2-o(1)$ and the full image fails (H) at a prescribed orientation where the fine table has (H). Along a subsequence there are $\Omega(n^3)$ pairs of arms at common pivots whose two fine degree functions are within $o(1)$ in normalized $L^1$ of the indicators of complementary sets each of measure $1/2+o(1)$. Indeed the negation of (1) gives a positive fraction along a diagonal of thresholds tending to zero. For these pairs the nonnegative sum
$$
       \mathbb E_t\big(p_e p_{e'}+(1-p_e)(1-p_{e'})\big)
                          =1-d_e-d_{e'}+2P_s(e,e')
$$
is $o(1)$. At a value of $t$ where $p_e\ge1/2$ the integrand bounds each of $p_{e'}$ and $1-p_e$ up to a factor two, and on the complementary values it bounds each of $1-p_{e'}$ and $p_e$ up to the same factor. The mean densities force the stated sizes.

Moreover, at either of the other axes of such an entry its normalized degree function is within $o(1)$ in $L^1$ of the constant $1/2$. For the portion of the fine table supported on its half set at the exceptional axis each other degree is at most the fraction in that set, by pair injectivity. This bound is attained in mean up to $o(1)$, and the omitted portion has negligible mass. These are necessary local conditions for failure. Small overlap by itself need not witness failure.
