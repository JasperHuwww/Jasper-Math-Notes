# Products on a directed graph of sparse reversals

[PROOF, provisional hand proof] The two-position test in [synchronized support §8](synchronized-support.md) used a rectangle of label pairs. We allow an arbitrary selector. The four-position operator controls products with a positive weight, which suffices for arbitrarily large fixed logarithmic powers. We use a weighted variant of [entropy powers §1](ramsey/entropy-powers.md).

## 1. Statement

Use the half regime, $N=o(n^3)$, $R=1+N/n^2$, and the conventions of synchronized support. At label $j$ the partial matching from rows to symbols is $P_j$ with inverse $T_j$. Its pullback is $M_j w(x)=F(x,j)w(P_j x)$, with zero padding as usual. Use probability Hilbert norms and ordinary matrix products. For $J\subseteq Y$ put
$$
     L_J^{(t)}=\mathbb E_{j\in Y}1_J(j)M_j^{\otimes t},\qquad
     p_J^{(t)}(b)=\#\{i:\sigma_i(L_J^{(t)})>b\}.
$$
Suppose $D$ is a directed binary selector with $\mathbb E_{j,e}D(j,e)K_3(j,e)=o(1)$ and $\mathbb E_{j,e}1_J(j)D(j,e)\ge\delta>0$. Zero its rows outside $J$. Then for every fixed positive integer $q$ there are constants $b,c>0$ with
$$
             p_J^{(4)}(b)\ \ge\ c[\log(2+n/R)]^q .                 \tag{1}
$$
In particular every fixed positive spectral moment divided by any fixed power of this logarithm tends to infinity, by first increasing $q$. The threshold in (1) may depend on $q$.

## 2. A covariance test

For probes $w_\omega$ on $Z^2$ of norm at most one with any probability law on $\omega$, put
$$
 z_\omega=\mathbb E_j 1_J(j)\beta(j,\omega) M_j^{\otimes 2}w_\omega,
                  \qquad |\beta|\le1.
$$
The mean squared distance of these vectors to some common space of dimension at most $s\ge1$ is at most
$$
                     (b+\sqrt{p_J^{(4)}(b)/s})^{1/2}.              \tag{2}
$$
Indeed remove the first $s$ directions of the uncentred covariance of the $z_\omega$, giving residuals $r_\omega$. They have norm at most one and covariance at most $s^{-1}{\rm Id}$ by trace. The tensor squares satisfy the same covariance bound, by bounding the second outer product by the identity. Thus
$$
 \begin{split}
 (\mathbb E_\omega\|r_\omega\|^2)^2
 &\le \mathbb E_{\omega,j}1_J(j)
             \langle r_\omega,M_j^{\otimes 2}w_\omega\rangle^2\\
 &=\mathbb E_\omega\langle r_\omega^{\otimes2},
                   L_J^{(4)}w_\omega^{\otimes2}\rangle
 \ \le\ b+\sqrt{p_J^{(4)}(b)/s}.
 \end{split}
$$
The first step uses $\langle r_\omega,z_\omega\rangle=\|r_\omega\|^2$ and Cauchy. The last projects onto the large left singular directions and uses $\|L_J^{(4)}\|\le1$. The space can depend on both weights and probes.

## 3. The actual amplitudes

Fix $q$, let $\mathbf e$ be uniform on $Y^q$, and set
$$
 \begin{split}
 \beta(j,\mathbf e)&=\prod_i D(j,e_i),\qquad
 d(\mathbf e)=\mathbb E_j\beta(j,\mathbf e),\\
 m(a,\mathbf e)&=\mathbb E_j\beta(j,\mathbf e) F(a,j)
                                   \prod_i H(e_i,P_j a),\\
 w_{\mathbf e}(u,v)&=\prod_i H(e_i,v)g(T_{e_i}v,u).
 \end{split}
$$
Undefined terms are zero. On $x$ with all $P_{e_i}x$ defined, the output of §2 satisfies
$$
 z_{\mathbf e}(x,a)=\frac{(-1)^q}2 m(a,\mathbf e)
                 \prod_i g(a,P_{e_i}x)+o_{L^2(x,a,\mathbf e)}(1). \tag{3}
$$
Apply the scalar swap (1) of synchronized support with $v=P_j a$ for each factor. The substitution has bounded load by injectivity at $j$, the selector contains $D(j,e_i)$, and all other factors are bounded. The extra $F(x,j)$ in the averaged coefficient can be replaced by $1/2$ by cut at fixed $a,\mathbf e$, estimating the error over unrestricted $x$ first. No $H$ has been removed.

We have the following lower tail in the weighted law:
$$
       \lim_{\eta\downarrow0}\limsup_n
           \mathbb E_{a,\mathbf e} d(\mathbf e)1_{m(a,\mathbf e)<\eta}=0.    \tag{4}
$$
Otherwise take a sublist on $a,\mathbf e$ of positive $d$-mass with $m$ uniformly tending to zero. Introduce $j$ with $\beta=1$. At fixed $\mathbf e$ the list restricts $a$ and $\beta$ restricts $j$ separately, so we can retain $F(a,j)=1$ by cut. Insert the $H(e_i,P_j a)=1$ one at a time by [moving glue](ramsey/moving-glue.md). Freeze the other $e$'s. The position is $(a,j)\mapsto P_j a$, the test is $e_i$, the sublist sees $(a,e_i)$ and the selector sees $(j,e_i)$. Earlier $H$ tests are position marks. Both conditional atom bounds hold by the partial Latin property. The positive-mass implication is uniform after freezing, by taking a contrary sequence of fibres of mass bounded below. This contradicts the small $m$.

For $x,j_0$ let $I=I_{x,j_0}=\{e:F(x,e)D(j_0,e)=1\}$. The mean relative size is at least $\delta/2-o(1)$ by cut, so a positive fraction have $|I|\ge\alpha n$, say $\alpha=\delta/4$. Let $v_a(e)=g(a,P_e x)$ on this strip. Given any small $\xi>0$, choose $\eta>0$ by (4), **then** $b$ small and $C$ large. On some such strip there is a space $V$ of dimension $\le s=\lceil C(1+p_J^{(4)}(b))\rceil$ with
$$
 \Pr_{a\in X,\mathbf e\in I^q}(m(a,\mathbf e)<\eta)\le\xi,\qquad
 \mathbb E_a {\rm dist}(m(a,\cdot)v_a^{\otimes q},V)^2\le\xi\eta^2.   \tag{5}
$$
Indeed in full units, dropping the $F(x,e_i)$ and summing $j_0$ in the first error gives the weight $d$. For the second error take the rank-$s$ approximation in (2), evaluate at $x$, multiply by $2(-1)^q$, restrict columns and use (3). At each $x$ its row space has dimension at most $s$. Both errors are first estimated in mean, with restriction costing at most $\alpha^{-q}$ on the large strips. Now use Markov.

## 4. Entropy with a lower tail on amplitudes

Fix $\theta>0$ and $q$. Suppose $N_0$ sign vectors on a common finite probability space have pairwise $L^2$ distance at least $\theta$. Each has an amplitude $B_i\in[0,1]$ on the $q$-fold product. Suppose the mean fraction with $B_i<\eta$ is at most $\gamma$, and the mean squared distance of $B_i v_i^{\otimes q}$ to a space $V$ is at most $\gamma\eta^2$. Both means use uniform $i$. For $\gamma$ sufficiently small depending **only** on $q,\theta$, and $N_0$ large,
$$
                  \dim V\gg_{q,\theta}\eta^2(\log N_0)^q.         \tag{6}
$$

Sample $m_0=\lceil 16\theta^{-2}\log(2N_0)\rceil$ independent positions. With probability above $3/4$ no two strings coincide, by the union bound. Evaluate all approximants and targets on the $L=\binom{m_0}q$ increasing subsets of sampled **indices**, retaining repeated values of the sampled positions. Each subset has the product law. By Markov we can simultaneously separate the strings and keep both mean errors at most eight times their original bounds. The evaluated space has dimension at most $\dim V$.

Let $X$ be the uniform random string in this sample and $b_j=X_j-\mathbb E[X_j\mid X_{<j}]$. For increasing $q$-sets $I$ write $X_I,b_I$ for products. The uncentred covariance of the vector $(b_I)_I$ is at most the identity in Euclidean coordinates. Group any linear combination by the last index. Different last indices give orthogonal terms by conditioning on the past, and the conditional second moment of the last $b_j$ is at most one. Induct on $q$, starting with the empty product.

Each $X_j b_j$ is nonnegative, and is at least one on a prediction mistake using the sign of the conditional mean, breaking ties towards $+1$. The mistake set determines the string successively. At most $u^{-cm_0}(1+u)^{m_0}$ strings have at most $cm_0$ mistakes for $0<u<1$. Choose $u$ small, then $c$ small, in terms of $\theta$. Since $\log N_0\gg_\theta m_0$, at least half the strings have at least $cm_0$ mistakes. Thus $\mathbb E\sum_I X_I b_I\ge c'L$ for a fixed $c'>0$ depending on $\theta,q$. For the sampled amplitudes we get
$$
      \mathbb E\sum_I B_I X_I b_I\ \ge\
                     \eta(c'-8\gamma\,2^q)L .
$$
Here $|b_I|\le 2^q$ and the terms on bad positions are nonnegative. Replacing the target by its orthogonal projection onto the evaluated space costs at most $\sqrt{8\gamma}\eta L$ by Cauchy and the covariance bound. The remaining pairing is at most $\sqrt{L\dim V}$ by projecting the test as well. This proves (6). In particular the required bad fraction can be fixed before the amplitude threshold is known.

## 5. Conclusion

Use $\theta=\alpha/20$, choose $\gamma$ as in §4 and $\xi<\gamma/8$ in (5). Discard rows violating either bound of (5) at individual tolerance $\gamma$ in place of $\xi$. More than half the rows remain. These $v_a$ are rows of $g$ on a permuted symbol strip of density at least $\alpha$. The packing argument of [tensor slices §2](tensor-slices.md) gives a separated family of size $\gg_\alpha n/R$ among them. Both individual estimates persist, so (6) proves (1), absorbing the additive one since $n/R\to\infty$.

## 6. A sufficient condition for removing the weight

If for every fixed $q$ one has
$$
             m(a,\mathbf e)=2^{-q-1}d(\mathbf e)+o_{L^1}(1),     \tag{7}
$$
then the sign powers themselves have a strip approximation. A sufficient condition for (7) is the absence, for $D$ and the sign $h^\top$ on $Z\times Y$, of common ranks
$$
       r\to\infty,\qquad r=O(1+n\nu),\qquad
       \sqrt r\min\{\lambda_r(D),\lambda_r(h^\top)\}\gg1           \tag{8}
$$
along any subsequence. Here $\lambda_r(A)=\sigma_r(A/n)$ and $\nu$ is the normalized octahedron count of [uniform crosses §1](uniform-crosses.md). In particular a selector uniformly approximable in normalized $L^2$ by bounded-rank matrices suffices, by the tail between ranks $\lfloor r/2\rfloor$ and $r$.

Indeed expand $H$ one term at a time, freezing the other probes and dualizing the integrated error by a sign $w(a,e_i)$. A nonvanishing error gives a nonvanishing test
$$
       n^{-3}\sum_{(a,j,v)\in E,e}
                    U(a,j,v)w(a,e)D(j,e)h(e,v)
$$
with $|U|\le1$. In [uniform crosses §2](uniform-crosses.md) use the single contributing band of $h^\top$. Keep the other two dyadic ranks within a fixed factor of that band as in [matching scales §§2–3](matching-scales.md). One contributing triple forces the same singular bound for $D$ by its band norm. Neither its angular symmetry nor a reindexing is required. The repeated-rectangle bound there supplies the cutoff in (8). Finally remove $F(a,j)$ by cut at fixed $\mathbf e$, giving (7).

Suppose $p_J^{(4)}(b)=O_b(s)$ for every fixed $b>0$. By (2), (3), (7) the unweighted degree-$q$ strip tails are tight at scale $s$ in mean over $(x,j_0)$ on strips of any given positive minimum density. Indeed omit $d<\eta$ at full mean cost at most $\eta$ on summing $j_0$, then divide columns by $d$ on the remainder. For fixed $\eta$ first take $b$ small and the rank a sufficiently large constant times $s$. Then let $\eta$ decrease. Restriction normalization only costs a fixed factor. When $sR=o(n)$, (5) of tensor slices now gives vanishing tails at each rank $\lceil cs\rceil$, $c>0$, for every fixed degree on those strips in mean, by its two successive threshold choices.

In degree one this implies $B_g(\lceil cs\rceil)\to1$ on the full sign. In fact the set of labels $e$ with $\mathbb E_{j_0}D(j_0,e)\ge\delta/2$ has relative size at least $\delta/2$. By cut of $H$, for almost every symbol $z$ at least $\delta n/8$ of these labels contain it. Hence a random strip $(x,j_0)$ covers each such $z$ with probability at least $\delta^2/16$ by counting $x=T_e z$. Use a fixed number $m_1$ of independent strips, taking the first success at each symbol. Ignoring strips of relative size below $\alpha_0$ adds at most $m_1\alpha_0$ to the expected missed fraction. Use rank $\lceil cs/(2m_1)\rceil$ on each retained strip, then let $\alpha_0$ decrease and $m_1$ increase. We have $s\to\infty$ by (1).

Consequently if (8) is absent and $d_\epsilon R=o(n)$, then
$$
       \lim_{b\downarrow0}\liminf_n p_J^{(4)}(b)/d_\epsilon=\infty,
       \qquad d_\epsilon=\min\{j:B_g(j)\ge1-\epsilon\}.             \tag{9}
$$
Otherwise a diagonal subsequence gives the preceding hypotheses with $s=d_\epsilon$, contradicting minimality at $c=1/2$. Transposing rows and symbols allows $f$ in the spectral test instead. This argument for (9) uses an extra hypothesis. The positive-amplitude proof of (1) does not require (7).

## 7. Subsequent result and checks

[Masked contractions](masked-contractions.md) removes the extra hypothesis for (9). It does not derive (7).

[DATA] [Integer and rational checks](code/check_codex_weighted_walk_products.py) on 40 boards included 98,307 directed product probes with 46,120 repeated-index cases, 33,442 positive swap budgets and 37,157 nonzero $F$ terms. On 297 codes they checked 918 exact Bessel matrix bounds and 2,754 weighted pairings. These checks do not prove the asymptotic statements.
