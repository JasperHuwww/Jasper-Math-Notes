# Products of arbitrary single-letter tests on the fourth mask

[PROOF, provisional hand proof for priority independent audit] This extends [singleton noise](singleton-noise.md) beyond noise-stable actual-letter tests. Use the same binary projective setting, growing minimum order and arbitrary multiplicities. All tests are real and bounded by one in absolute value.

## 1. Statement

Let $a(K,s_K)$ satisfy the stability condition (1) of singleton noise, with arbitrary dependence on the full mask. At each position take any one-letter function $\phi_i$ of absolute value at most one, fixed independently of the mask. Then
$$
       \tau(f)\to0\quad\Longrightarrow\quad
       L_W(f,g,h)\to0,\qquad
       W(K,s_K)=a(K,s_K)\prod_{i\in K}\phi_i(s_i).                 \tag{1}
$$
This is also necessary for vanishing on the whole class, by the character example and scalar truncation in fourth mask §7. Here $\tau$ uses **unrestricted** twists. Even $a=1$ allows all character corrections. The assertion includes all product tests on the alphabet consisting of one symbol for a missing letter and the $b_i$ available actual letters. Use the factors at missing letters in the mask part of $a$.

It suffices to prove sufficiency for signs $\phi_i$. For general functions independently round every value to a sign with that expectation and apply the sign version uniformly. For fixed $f,g,h,a$ a failing sequence would have deterministic sign realizations also failing.

Write
$$
    p_i=\min_{\sigma\in\{\pm1\},\eta_i}
          \Pr_{z\in P_i}\{\phi_i(z)\ne \sigma\chi_{\eta_i}(z)\},
       \qquad M=\sum_i p_i/b_i.
$$
If $M$ is bounded, use one minimizing choice at each site. Modular signs $\sigma_i$ can be absorbed in the mask weight. Remove the characters as in singleton noise §6, leaving the product of the remaining signs, of individual discrepancy $p_i$ from one. The probability that this product changes when the observed letters are refreshed independently at rate $q$ is at most $2q M$ by the union bound. Hence after demodulation the weight is stable, by stability of $a$ and the triangle inequality. This proves (1) on such subsequences. In this case it suffices to assume the bounded-cost twist criterion for $f\chi_\eta(B(u,y))$ at the chosen $\eta$.

We show that on subsequences with $M\to\infty$ the integral vanishes with **no** condition on $f$. Every sequence admits a further subsequence of one of these two kinds.

## 2. A local compression and the one-error case

Take order $b\ge 2^{14}$ and a sign $\phi$ on the $b$ nonzero vectors. Write $p$ for its discrepancy as above. Work on uniform ordered triples of distinct letters $(w,w+r,w+t)$. Let $P$ denote projection to the two differences $(r,t)$, $T_0$ the move conditioned on neither of the last two letters being flagged, and $D_2^\phi$ the exceptional second move multiplied by $\phi(w+r)$. This last move is an isometry. By fourth mask (3),
$$
       \|T_0-P\|\le\lambda=2/(b-2).
$$
For fixed $t$, the operator $P D_2^\phi P$ on its difference space has kernel matrix
$$
        A_{r,w}=1_{r\ne w}\phi(r+w)/(b-2),\qquad
                         r,w\in V\setminus\{0,t\}.
$$
Here the displayed entries are ordinary matrix entries, so their row sum in absolute value is one. Indeed the new differences are $(w,t)$ and the basepoint is uniform outside $\{0,r,t\}$.

We claim
$$
                     \|P D_2^\phi P\|\le1-p.                     \tag{2}
$$
For $p\ge2/b$, extend $\phi$ by zero at zero. The full convolution matrix on $V$ before division by $b-2$ has norm $b(1-2p)$ by the character basis. Taking a principal submatrix and dividing gives (2) since $b(1-2p)\le(b-2)(1-p)$. For $p=0$ use contraction.

If $p=1/b$, conjugate by the minimizing character and multiply by the minimizing global sign. The result is the normalized complete off-diagonal matrix minus $2S/(b-2)$ where $S$ is the partial matching $r\mapsto r+z$ for one nonzero error letter $z$, omitting forbidden endpoints. At most two of the $b-1$ allowed vertices lose a partner. Thus the unit constant $e$ satisfies $\langle e,S e\rangle\ge1-2/(b-1)$ and $\|S\|\le1$. For any real unit vector $v=\alpha e+d$, $d\perp e$, if $\|d\|\ge1/5$ the upper quadratic form is at most $1-1/25+2/(b-2)$. Otherwise
$$
         \langle v,Sv\rangle\ge (24/25)(1-2/(b-1))-2/5-1/25
                       \ge 1/2.
$$
The upper quadratic form then loses at least $1/(b-2)$. The bottom eigenvalue in either case is at least $-3/(b-2)$. This proves (2) in the remaining case. The third exceptional move has the identical estimate with the roles of the differences exchanged.

## 3. Three steps

For either flagged exceptional move, say the second,
$$
                    \|T_0 D_2^\phi T_0\|\le1-p/16.                \tag{3}
$$
For $p=0$ use contraction. For $p>0$ we have $\lambda\le\sqrt p/16$ by $p\ge1/b$ and the order assumption. Take a unit vector $v$ and $z=T_0 v$. If $\|z\|\le 1-p/16$ we are done. Otherwise $\|(1-P)z\|\le\lambda$, hence $\|Pz\|\ge 3/4$. For $y=D_2^\phi z$ we get by (2) and isometry
$$
  d=\|(1-P)y\|
      \ge \sqrt{1-(1-p)^2}\,\|Pz\|-\lambda
      \ge \sqrt p/2 .
$$
Since $T_0$ is a contraction and has norm at most $\lambda$ on the complement of $P$,
$$
 \|T_0 y\|^2
       \le(\|P y\|+\lambda d)^2
       \le1-d^2+2\lambda d+\lambda^2 d^2
       \le1-d^2/2\le1-p/8.
$$
Use $\sqrt{1-p/8}\le1-p/16$. The relative gain even when $p=1/b$ is the reason for using both outside moves.

## 4. Tensor bound with a mask scalar

First take $a$ depending only on the masks. In the doubled walk of fourth mask (4) condition on the equality pattern word. The operator $N$ is an average over flags of a scalar of absolute value at most one times a tensor of local contractions. A single flag on a distinct triple gives precisely $D_2^\phi$ or $D_3^\phi$, since the distinguished letter is fixed. With zero flags we have $T_0$. All other patterns may use the trivial contraction. The operator is self-adjoint by reversal.

In $N^3$ condition on the three independent flag words. In each distinct coordinate the path with flags zero, second only, zero has probability $(1-2/b_i)^2/b_i\ge1/(2b_i)$. Its norm is at most $1-p_i/16$ by (3). All other paths have norm at most one. Bound the operator norm of the average by the mean of the tensor norms. Independence across positions now gives
$$
              \|N\|^3\le\exp\left(-\sum_{i\ {\rm distinct}}
                                      p_i/(32b_i)\right).          \tag{4}
$$
No independence of the mask scalar was used. The triple patterns themselves are independent across positions with probability at least $1/2$ of being distinct in each. Using $1-e^{-x}\ge x/2$ for $0\le x\le1$ and the conditional norm bounds of one on the doubled fields, we obtain
$$
                       |L_W|^2\le e^{-M/384}.                     \tag{5}
$$
This estimate assumes the order lower bound in §2. It contains no asymptotic constant and does not use a hypothesis on $f$.

## 5. Stable amplitudes

For arbitrary stable $a$, erase observed letters in an independent blue set of rate $q$ **from the amplitude alone** by conditional averaging. Denote the result by $a_{\rm red}$. Averaged over the colors, the pairing error is at most
$$
             \left(\mathbb E_{\rm colors}\|a-a_{\rm red}\|_2^2
                  \right)^{1/2}.
$$
It is arbitrarily small at small fixed $q$ by the assumption on $a$. Freeze all red coordinates of the original experiment. On blue positions apply (5) with the remaining scalar depending only on the blue mask. Its bound tends to zero in mean over the colors if $M\to\infty$, since the blue cost has expectation $q M$ and variance at most $q M/b_*$. This completes (1).

The position signs in (1) were fixed before seeing $K$. Allowing them to depend on the full mask requires synchronizing the selected characters. A partial reduction is given below.


## 6. Mask-dependent choices, partial reduction

Let the signs be $\phi_{K,i}$, chosen deterministically given the entire mask. Write $p_i(K)$ for the minimum discrepancy as in §1 and $P(K)=\sum_{i\in K} p_i(K)$. At arbitrary lengths one may discard the contribution of the masks with $P(K)>T$ with an error tending to zero as $T\to\infty$ after the minimum order grows. Here $a$ may again be any stable amplitude as in §1.

First take $a$ a mask scalar and restrict it to these masks. In §4 fix the **middle step's** first mask $K$ and the pattern word. Still average over the other flags. On each $i\in K$ with three distinct letters the middle step must be the second-only move. Both outside moves have zero flags there independently with joint probability at least $1/2$. Condition on all flags when forming the tensor and use the trivial norm bound at the other sites. This gives
$$
          \|N\|^3\le\mathbb E_K 1_{P(K)>T}
                  \exp\left(-\sum_{i\in K\ {\rm distinct}}p_i(K)/32\right)
$$
on the given patterns. The middle $K$ is independent of the patterns. On averaging patterns the right side is at most $e^{-T/64}+6/b_*$ since at most $3/b_*$ of the cost is lost in expectation as a fraction of the cost on $K$. Use Jensen and the conditional norm bounds of one for the original fields.

For a stable amplitude, erase blue letters from the amplitude as in §5 and freeze red data. In the estimate on blue coordinates the signs may use the frozen red mask. Conditional on $K$ before freezing, for $P(K)>T$ the probability over the colors that the blue discrepancy is below $qT/2$ is at most $4/(qT)$ by variance at most $qP(K)$. Discard these masks with that cost in the original bounded pairing. Use the preceding estimate at threshold $qT/2$ for the others. First choose small fixed $q$ then large $T$.

On $P(K)\le T$ the weight is a stable amplitude times $\chi_{\eta(K)}(s_K)$, with frequencies now allowed to depend on the mask. Indeed the remaining discrepancy product changes with probability at most $2qT$ under letter noise. This reduces mask-dependent products to mask-dependent characters with a stable amplitude. For bounded $\sum_i b_i^{-2}$ [bounded overlaps](bounded-overlaps.md) handles even arbitrary amplitudes. The reduction here is for lengths beyond that hypothesis.


## 7. Synchronization and removal of the fixed-sign restriction

[PROOF, provisional, strengthening §§1,6] The signs or bounded single-letter functions in (1) may in fact depend on the entire mask. No bound on $\sum_i b_i^{-2}$ is needed. By §6 and independent rounding at each mask it suffices to treat
$$
      W(K,s_K)=a(K,s_K)\chi_{\eta(K)}(s_K)
$$
with arbitrary mask-dependent frequencies and stable bounded amplitude. We use [selected singletons (1)–(2)](selected-singletons.md) and [agreement masks](agreement-masks.md). The earlier §6 does not use this argument.

By a small initial change in mean absolute value, assume $a$ is obtained from a bounded amplitude by letter smoothing at fixed probability $q>0$ on $K$. For every $A\subseteq K$, even after freezing the other letters to $z$, its modulated section satisfies
$$
            |\widehat W_{K,z}(\theta_A)|
                    \le e^{-q\,\operatorname{dist}(\theta_A,\eta(K)_A)/2}.
                                                                    \tag{6}
$$
Indeed the character on the frozen positions is a scalar and on the others use the second estimate of selected singletons (3).

Fix a target error. In selected singletons (2) use $C=1$ and fix $L$ sufficiently large. Choose $\delta,\rho>0$ sufficiently small and $D>L$ sufficiently large that $2^{10}e^8(\rho+\delta+e^{-q(D-L)})$ is as small as needed for the twelfth power estimate. Let $m$ be from agreement masks §1 for $\delta,D$. Eventually every set of size at most $m$ has reciprocal cost at most one. Let $\pi$ be the law in selected singletons (2), completed arbitrarily to a probability. It depends only on the original doubled input field and the pattern distribution, **not** on the mask or the selected sites.

Call a mask good if for every $A\subseteq K$ of size at most $m$ the $\pi$ probability of at most $D$ disagreements with $\eta(K)$ there is at least $\delta$. While good masks of mass at least $\rho$ remain, apply agreement masks (2) to them, with $p_i=1/b_i$. Remove a family of mass at least $\gamma$ on which a fixed full word $\xi$ agrees with $\eta(K)$ except at sites of cost bounded by the constant in that lemma. Only boundedly many families are removed. Each contributes $o(1)$: absorb $\chi_\xi(e(x,v))$ into the other three tests, leaving arbitrary signs on the discrepancy positions times the smoothed amplitude and the mask indicator of the family. The discrepancy positions are selected by the mask and have bounded cost on the family. Use the empty set elsewhere. This is precisely selected singletons (1), since the unrestricted twist norm of the shifted first test still tends to zero.

For every bad mask choose a witnessing $A$ of size at most $m$, and take the empty set on the remaining good masks. Apply selected singletons (2) to the weight restricted to the remaining masks. This restriction does not change the available law $\pi$. The expected squared maximum is at most $\rho+\delta+e^{-q(D-L)}$ by (6) and the triangle inequality for Hamming distance. Thus the remaining contribution is small. This proves the claimed extension.

As a result, under growing minimum order with no restriction on multiplicities, vanishing against all stable amplitudes times **mask-dependent products** of arbitrary one-letter tests is equivalent to the unrestricted twist criterion. This does not yet include arbitrary joint functions of all letters. In particular a general Walsh expansion may have unbounded sum of absolute coefficients.

