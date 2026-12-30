# Testing two resampled columns against one adjacent sign

[PROOF, provisional hand proof] Use a full half-density sequence of partial Latin squares with $N=o(n^3)$ as in [reverse words §§3–5](reverse-words.md). This comparison uses the **bounded** predictor of [tip predictor](tip-predictor.md). The two symbols at a resampled hole may have an arbitrary joint distribution. In particular we do not use independence of those two symbols after forgetting the hole.

## 1. Statement

Let $r=r_n\to\infty$ with $r\le n$, and assume
$$
          \min(B_f(r),B_h(r))=o(1),\qquad
          B_A(r)=\sum_{j\le\lceil r\rceil}\sigma_j(A/n)^2 .
                                                                    \tag{1}
$$
This is a hypothesis on one adjacent sign. Suppose $K_3^Y=o(1)$ globally, with both centre signs counted. For any list of distinct triangles
$$
                  (a,s,t),\quad (i,b,t),\quad (i,s,c)
$$
with all three outer pairs missing, write $m$ for its own multiplicity at $(a,b,c)$. Then
$$
       \boxed{\quad \lim_{\theta\downarrow0}\limsup_n
            n^{-3}\#\{\tau\text{ on the list}:m\le r^\theta\}=0.\quad}
                                                                    \tag{2}
$$
All fixed label marks and arbitrary selections are allowed. The global assumption on reversals is used again **after** the list is used to approximate the input matrix. The result is not asserted from reversal smallness on the selected pairs alone.

In particular put $R=1+N/n^2$ and let $M=n^{-3}\sum m^2$ on any list of mass bounded below. A sufficient condition for $\liminf K_3^Y>0$ is
$$
         \min(B_f(r),B_h(r))=o(1),\quad
         R=r^{o(1)},\quad RM=o(n).                               \tag{3}
$$
There is no hypothesis on singular values of $g$. Here and below $r^{o(1)}$ for a number at least one means that its logarithm is $o(\log r)$. For example take $r=n^\alpha$ with fixed $0<\alpha<1$, $N\le n^{2+o(1)}$, and $M=O(n^{1-\gamma})$ for some fixed $\gamma>0$. By [prism overlap (2)](prism-overlap.md), the last condition in (3) follows also from $\mathcal N_E=o(n^5/R^2)$ for the ordered rectangle-pair count.

## 2. Bounded vector approximants

Suppose (2) fails. On a subsequence take a positive-mass list with maximum multiplicity $r^{o(1)}$, keeping all occurrences at its selected roots. We may assume $B_f(r)=o(1)$ after exchanging the two input parts if needed. By the two active tests of [reverse words (6)](reverse-words.md), the hypotheses of tip predictor hold. Its list moment is $r^{o(1)}$. In particular there are real vector factorizations
$$
 D(p,c)=\langle u_p,v_c\rangle,\qquad
 |D|\le1,\quad \max_c\|v_c\|\le1,\quad
 \max_p\|u_p\|\le L=r^{o(1)},\qquad
        \mathbb E_{p,c}|g(p,c)-D(p,c)|^2=o(1).                   \tag{4}
$$
Indeed use the expected-majority polynomial in tip predictor §4 at each fixed accuracy. A degree $d$ polynomial with coefficients $a_j$ has a factorization with product of length bounds at most $\sum_{j=0}^d |a_j|(2M/\delta)^{j/2}$ by taking a direct sum of scaled tensor powers, with $M$ the list moment there and $\delta$ its mass lower bound. At each fixed accuracy this is $r^{o(1)}$. A slow diagonal and rescaling give (4). A rank estimate without control of the entries would require an additional argument.

Write $f=f_0+f_1$ with $f_0$ the first $\lceil r\rceil$ singular terms. In normalized norms,
$$
             \|f_0\|_2=o(1),\qquad \|f_1\|_{\rm op}\le r^{-1/2}.
$$
Hence pairing $f$ with any matrix of entries bounded by one and normalized nuclear norm at most $1+L^2$ costs $o(1)$, uniformly. All pairings below use independent uniform coordinates before the displayed restrictions.

## 3. Recovering agreement on the full triangle law

Return to **all** triangles. For fixed $a,b$ and participating $s$ write $c_s=c(a,b,s)$, which is uniquely determined by the three edges. Set
$$
       Z_{ab}(p,s)=1_{A_b}(p)1_{\{s\text{ participates}\}}
                    \frac{1-D(p,c_s)g(a,P_b p)}2.
$$
This matrix has entries in $[0,1]$ and normalized nuclear norm at most $(1+L)/2$ by (4), for every $a,b$. Composing $v_c$ with $c_s$ preserves the pointwise length bound even if $c_s$ repeats. Its mean absolute error from the indicator of active disagreement tends to zero after averaging $a,b$. In fact each $c$ occurs at most $n^2$ times among the triangles by the key $b,c,s$. The first active test in reverse words (6) thus gives
$$
       \mathbb E_{a,b,p,s} Z_{ab}(p,s)F(p,s)=o(1).
$$
The pairing with $f(p,s)$ vanishes by §2, so the mass of $Z_{ab}$ vanishes. We obtain agreement on all of $A_b$ in triangle mean, including tests with neither auxiliary activation.

## 4. From the active rows to all rows

Choose a uniform $XY$ hole $a,b$ with at least $n/8$ choices and draw independently twice at that hole, getting $c,c'$ as in [five reversals §4](five-reversals.md). This law on a single triangle is dominated by a constant times full-denominator counting. Consequently
$$
        \mathbb E_{b,c,c',p}F(p,b)\frac{1-g(p,c)g(p,c')}2=o(1).   \tag{5}
$$
Here $p$ alone is drawn independently of the resampling law. The single symbol marginals are $O(1/n)$, so replacing both columns by (4) costs $o(1)$ in mean, using boundedness. The label marginal also satisfies $\Pr(b)\le C_0/n$ with an absolute constant $C_0$.

For each $b$ with positive mass use the vector
$$
                  w_b=\mathbb E[v_c\otimes v_{c'}\mid b].
$$
Set it to zero otherwise. Its norm is at most one regardless of the pair law. Hence
$$
       Z(p,b)=\frac{n\Pr(b)}{2C_0}
                    \bigl(1-\langle u_p\otimes u_p,w_b\rangle\bigr)
$$
has entries in $[0,1]$ and normalized nuclear norm at most $(1+L^2)/2$. Pair with $f(p,b)$ by §2. By (5) its pairing with $F(p,b)$ vanishes as well, so $\mathbb E Z=o(1)$. Returning to the original signs gives
$$
                \mathbb E_{b,c,c'}d_{\rm Ham}(g_c,g_{c'})=o(1)
$$
in normalized Hamming distance. This contradicts [five reversals (5)](five-reversals.md), proving (2).

## 5. Multiplicity consequences

If $R=r^{o(1)}$, (2) implies $m/R\to\infty$ in occurrence measure. The two fresh-matching steps of [adaptive triangles §7](adaptive-triangles.md) give
$$
     Q\to1,\qquad
     \lim_{\eta\downarrow0}\limsup_n n^{-3}
                  \#\{\tau:mR/n\le\eta\}=0.                      \tag{6}
$$
Equivalently the last assertion follows by combining (2) with the excluded interval [tip predictor (7)](tip-predictor.md). A positive-mass list then has $RM=\Omega(n)$, which proves (3) by subsequences. More generally, if $RM=o(n)$ and $K_3^Y=o(1)$, then for **each** of the two adjacent signs some fixed power of $1+R$ carries a positive fraction of its energy in liminf. Otherwise pass to a subsequence with a diverging exponent and vanishing energy up to that power, and apply (3) with that rank. It cannot reach $n$ on this subsequence.

The last comparison uses a result about five-step reversals. The effect of that result is to exclude global coincidence after resampling. The proof does not turn a six-edge reversal into four edges on seven vertices.

## 6. Checks

[DATA] [Integer tests](code/check_codex_predictor_dispersion.py) with deliberately correlated pair weights on 72 partial Latin squares verified 37,861 conditional masks, 2,670 nonempty joint keys and 8,064 averaged tensor entries, with 2,198 repeated columns beyond first uses. The tests cover the finite identities with exact scaling and both signs of the entrywise approximations. The asymptotic contradiction uses the cited hand proofs.
