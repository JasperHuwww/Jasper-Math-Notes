# A simultaneous sublinear rank on all three shadows

[PROOF, provisional hand proof for independent audit] Under the assumptions on the half regime and the quadratic count in [rectangle centres §1](rectangle-centres.md), if a centre bit vanishes, a **single** sublinear rank must carry positive energy on every positive-area rectangle of every sign matrix. Here the rank is fixed before the choice of axes, the size tolerance and the rectangle. The energy lower bound can depend on that tolerance and on the sequence.

This quantifier requires a further argument. On its own, the absence of a flat rectangle does not allow an exchange of the rank and rectangle limits. The proof uses the localization in [rectangle centres](rectangle-centres.md) and an information estimate adapted from [partner rectangles §5](ramsey/partner-rectangles.md) and [near-linear lists §§3–4](ramsey/near-linear-lists.md). We sacrifice the exponent so that a single noiseless information estimate suffices. The resulting criterion is conditional and gives no strict density gap.

## 1. Statement and scales

Use $B_L(k)=\sum_{j\le k}\sigma_j(L/n)^2$, with zero padding. Suppose $\min(K_+,K_-)=o(1)$ for output $Y$ with input sign $g$ and adjacent signs $f,h$. There is an integer sequence $k=k_n=o(n)$ such that for every fixed $\delta>0$ up to one,
$$
      \liminf_n\ \min_{L\in\{f,g,h\}}
       \ \min_{\substack{R\text{ a rectangle on the axes of }L\\
                   \text{both sizes}\ \ge\delta n}} B_{1_R L}(k)>0 .       \tag{1}
$$
This also holds if the output varying with the order witnesses the vanishing minimum over all six statistics. Use the fixed-output argument on each subsequence of the finite partition by output.

Here is a sufficient choice on both adjacent axes. In the notation of rectangle centres put
$$
     M_* = n^{-3}\sum_\omega m(\omega)^2,\quad
     D_4=\sum_j\sigma_j(g/n)^4 .
$$
Let $A=A_n\to\infty$ with
$$
    A\le n^{1/24000},\qquad A^{10050}M_*/n=o(1),\qquad
                  A^4 D_4=o(1).                                  \tag{2}
$$
Before choosing $A$, fix $\eta_n\downarrow0$ sufficiently slowly that
$$
         \sup_{|J|\ge\delta n}
         \Pr_{b,s}(|d^J_{bs}+d^J_{sb}|>\eta_n)=o(1)
$$
for every fixed $\delta>0$, also after exchanging $X,Z$. Here $d^J_{bs}$ uses denominator $|J|/2$ as in rectangle centres §6. This is possible by the uniform mean skew of [strip supply (5)](strip-supply.md), with a countable diagonal. Require in addition to (2), for every fixed $\delta>0$ and all $J\subseteq X,S\subseteq Y$ with both sizes at least $\delta n$,
$$
 n^{-3}\#\{\tau:b,s\in S,\ d^J_{bs}\ge-\eta_n,\ m_S\le A^4\}
                              =o(1)                               \tag{3}
$$
uniformly. Here $m_S$ counts all representations with both labels in $S$. Require the same after exchanging $X,Z$ for the second adjacent axis.

All these requirements can be met simultaneously. Indeed $M_*=o(n)$ by [octahedron diamonds (6)](ramsey/octahedron-diamonds.md), and $D_4=o(1)$ by cut. With any fixed multiplicity bound in place of $A^4$, (3) holds **without a spectral hypothesis**, by the column-mask part of [strip supply §3](strip-supply.md). Its proof uses only bounded multiplicity in the table and the column mask on $A_b\cap J$. There is no need to require $r\in J$. Uniformity follows by choosing contrary sets at each order. Now take $A$ sufficiently slowly by a second diagonal. In particular the favourable-order tolerance in (3) is independent of the multiplicity threshold.

For these choices $k=\lfloor n/A^2\rfloor$ suffices for $f,h$ in (1). For $g$ take the maximum with the ranks supplied by [local centres §2 (4)](local-centres.md) on the two subsequences selected by the smaller sign. All three ranks remain sublinear. Monotonicity then gives (1).

## 2. A window comparison at the moving scale

Suppose along a subsequence some fixed positive-area rectangles on $f$ have $B_{1_R f}(\lfloor n/A^2\rfloor)=o(1)$ and fix the vanishing sign. Apply [rectangle centres §§2–3](rectangle-centres.md) using this rank alone. All the mask arguments use contraction or a bounded linear combination of contractions in the norm $\sqrt{B_L(k)}$ at the chosen rank. On the enlarged rectangle of that proof we can now discard a part of normalized Frobenius norm $o(1)$ leaving ordinary operator norm at most
$$
                            w=\sqrt n A .
$$
Indeed at most $\lfloor n/A^2\rfloor$ singular values exceed $w$. Use its notation $C,D,U,C_b,\rho,\lambda,\Delta,X_j,Y_j,Z_j$.

Here are the changes to the estimates of §§4–5 there.
* The partner counts in (6) become $O(w)$, and the bound for $1_C f(\cdot,b)$ becomes $O(A^2)$. In the proof of (7) of that note take $u w=o(1)$, so the truncation cost tends to zero. In the change of variables for the columns discard weights below $\sqrt{uw}$ and in the greedy deletion take sets of size $\omega(w)$. Neither step affects the window error.
* For (8) use a maximum conditional atom $u=o(A^{-2})$ on **both** ends. The activation estimates require only $u=o(1)$ at quadratic count. In the mask test for the high leaves there are $O(n w)$ high sample pairs and $O(w)$ possible labels per pair, since $A^2\le w$. Each triple has atom $O(u/n^2)$ including all fixed leaf refinements. Thus the loss is $O(A^2u)=o(1)$ for any fixed trimming allowances. In particular with $\lambda$ sufficiently small one can use
$$
             L_0=15/32+1/1000                                    \tag{4}
$$
as an upper bound on the conditional squared norms on $C_b$ in probability. This holds for arbitrary data satisfying those atom and diffuse pair marginal conditions. It also holds with an $o(1)$ error in expectation if the conditional atom requirement holds after removing a subprobability of total mass $o(1)$ from the joint law, before normalizing the conditional laws. Drop data losing more than half, renormalize with a factor at most two on the rest, and use boundedness of the mean vectors. All marginal constants here are fixed independently of $n$.

## 3. Supply and the two windows

Use the proof of [rectangle centres §§6–7](rectangle-centres.md), replacing $l_n$ there by the threshold $m_S>A^4$. On the smaller lists the mean absolute full comparison with original denominator costs at most $2\sqrt{A^4 D_4}=o(1)$ by [centre split (3a)](centre-split.md) and Cauchy. Thus the baseline exhaustion and the balance on the smaller lists in (14) there are still valid. On the larger lists the Bessel test at a root costs $O(A/\sqrt{m_S})=o(1)$ for fixed windows plus the discarded part in the diffuse marginal. The signs in (12) and (14) follow. Favourable orders use $d^J_{bs}\ge-\eta_n$ with (3), and skew selects at least one such order off negligible mass on the two fixed windows. In the strict bound of §6 only the positive tail needs the multiplicity input. The negative tail follows by skew. Both directions of (15) are unchanged.

Consequently (13) there holds at every small fixed tolerance, and after binning as in (16) we have a positive family $\mathcal T$ with
$$
  Q_C\ge0.499,\quad |Q_C-q|\le0.001,\quad q\in[1/2,1],\quad
                    m_0\le n/A^{10050}.                          \tag{5}
$$
Here $m_0$ is the family's own multiplicity. For the upper cutoff discard even the **full** larger lists at cost at most $n^3 A^{10050}M_*/n=o(n^3)$ by (2).

## 4. The residual anchor with noiseless observations

Let a positive subfamily of (5) have its own multiplicities at most $M\le n/A^{10050}$. In the sampling of [adjacent centres §3](adjacent-centres.md), trim to minimum weighted degree $\alpha n$ at each endpoint in each surviving graph at $b$. With data $D_0=(b,a)$ take endpoints $i,c$ by first drawing $c$ at $b,a$, then drawing $i$ at $b,c$ according to the same edge weights. Both transitions have atom bounds $O(M/n)$ and the pair marginals with $b$ are diffuse. We claim an event
$$
                     i\in S_{D_0},\qquad
                 |S_{D_0}|\le C A^2 n/M                          \tag{6}
$$
cannot have probability bounded below for any fixed $C$. The set can depend arbitrarily on $b,a$.

Condition on a contrary event, still with diffuse pair marginals. Measure entropy in bits. Then
$$
                      I(i;c\mid D_0)\le 2\log_2 A+O(1).           \tag{7}
$$
The first conditional entropy is bounded by the logarithm of the support size in (6). The second, conditioning also on $c$, is at least $\log_2(n/M)-O(1)$, since the original conditional atoms are $O(M/n)$ and the conditioning loss is bounded by the mean of $e\log_2(1/e)$ divided by the event probability, where $e=\Pr_{\rm old}(i\in S_{D_0}\mid D_0,c)$.

For
$$
       T=\lceil 10000\log_2 A\rceil
$$
successive steps draw a uniform coordinate $p$ of $C_b$ independently given $b$, and expose $g(i,P_b p)$, with the coordinate public. At each prefix the conditional laws of both endpoints satisfy the requirement of (4) after deleting negligible total mass. Indeed first drop data with original event probability given $D_0$ below $1/A$, at cost $O(1/A)$ in the retained law. The two atoms at this datum are at most $O(AM/n)$, since both original marginals have the transition bound. Given all coordinate choices, the first $j$ answers have at most $2^j$ transcripts. Discard transcripts of conditional probability below $1/(A2^j)$, losing at most $1/A$. On the rest the posterior atoms are at most
$$
                      O(A^2 2^T M/n)=O(A^{-48}).
$$
The bounds are uniform over step number. The deletion is used just to bound posterior means on the original experiment. It does not change the chain rule.

By (7) and the chain rule there is a step at which the bit has conditional mutual information with $c$, given the preceding history and fresh coordinate, at most $(2\log_2 A+O(1))/T$. The coordinates themselves cost zero. At that step write $\overline u,\overline v$ for the conditional means before the coordinate, of the two vectors $g(i,P_b\,\cdot),g(\cdot,c)$. The expected inner product differs from $\mathbb E\langle\overline u,\overline v\rangle$ by at most
$$
               \sqrt{2\ln 2\,(2\log_2 A+O(1))/T}
                          \le\sqrt{4\ln 2/10000}+o(1).
$$
Indeed use the Bernoulli Pinsker inequality for the conditional bit given $c$ against its law given history and coordinate, multiply the mean shift by a sign and apply Cauchy. The inequality for a Bernoulli parameter is obtained by the lower bound four for the second derivative of relative entropy in natural units. The mean term is at most $L_0+o(1)$ by (4) and Cauchy. Their sum is below $0.487$, whereas every endpoint pair has original comparison at least $0.499-o(1)$ by (5) and $2|C_b|/|C|=1+o(1)$. This proves (6)'s impossibility.

Apply the Jensen step of [rectangle centres §8](rectangle-centres.md). With $R=g$, any positive family at own multiplicity $M\le C'w$ gives a positive event with $O(w)$ choices by the window partner bound after small deletions. This is allowed in (6), since $w M/n=O(A^2)$. Thus $m_0/w\to\infty$ in occurrence probability. For the second application, take the median $M$ of $m_0$ and work on the lower half. At each fixed $J_0\ge1$ a nonnegligible residual comparison at rank $\lfloor M/(J_0 A^2)\rfloor$ gives such an event with $O_{J_0}(A^2 n/M)$ choices by Bessel on the residual. As before the Jensen event uses the auxiliary residual, and the information inequality uses the **original signs**. This proves negligible residual comparison at each such rank.

## 5. Conclusion

Since $M/w\to\infty$ and $w/A^2\to\infty$, the separated dyadic rank of [rectangle centres (17)](rectangle-centres.md) can be taken to satisfy $l=o(M/A^2)$, $l\to\infty$. The entire comparison of energies in §9 there works unchanged. The smaller-list comparison uses (4) at conditional atom $O(M/n)$, so its lower bound is $(q-0.001)^2\le L_0 B$ in the limit. On the upper lists the errors for the mixed mean and the domain correction become $O(w/M)$ and $O(A^2/M)$ at fixed tolerance. The projected test costs $O_\rho(A\sqrt{l/M})$ plus the discarded Frobenius part. Thus the same Gram argument yields
$$
          \frac{(q-0.001)^2}{L_0}\le B
                        \le \frac32-\frac1{2(q+0.001)} .
$$
At $q=1/2$ the gap in the wrong direction is larger than $1/40$ and increases thereafter. This proves the adjacent assertion and hence (1).

Condition (3) uses a qualitative diagonal. No polynomial rank bound for general adjacent shadows is claimed. The spectral hypothesis being ruled out on a given rectangle is a vanishing normalized squared sum of the **first** $k$ singular values. A positive conclusion at this rank need not imply that the entire energy lies there.


[DATA] [check_codex_rectangle_centres.py](code/check_codex_rectangle_centres.py) checks the last two scalar margins in rational arithmetic and ran 250 finite information experiments with 3,610 transcript cells and 3,750 discarded-mass bounds. The information identities use numerical tolerances. The finite computations do not check the asymptotic threshold selection.


[Continuation] [Prism ranks](prism-ranks.md) supplies a common rank depending only on the prism moment, removing (3) and the extra fourth-moment rate by a new small-list argument.

