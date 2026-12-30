# Separating a spectral component in angle and triangle identities

[PROOF, provisional hand draft] Throughout the half regime the three shadows have vanishing cut discrepancy from one half. We use $g$ for the signs on $XZ$, and write an actual edge as $(x,b,t)$ with $b\in Y$. The first two sections require no odd reversal hypothesis until the application of [spectral split](spectral-split.md).

## 1. Separation on every family of matchings

Write $S=\sqrt{gg^\top/n}$. Choose any sequence of cutoffs $L$ such that
$$
          \frac L n\operatorname{tr} S^{>L}=o(1).
                                                                  \tag{1}
$$
This holds in particular at the cutoffs selected in §6 of the cited note. Write $g=P+R$ with $P$ the part above the cutoff and $R$ the rest. In ordinary Euclidean conventions
$$
      \|P\|_*=\sqrt n\operatorname{tr} S^{>L},\qquad
      \|R\|_{\rm op}\le L\sqrt n,\qquad
      \|P\|_* \|R\|_{\rm op}=o(n^2).                              \tag{2}
$$
Here $*$ denotes nuclear norm. Each row or column of each part has Euclidean norm at most $\sqrt n$ by projection on the other side.

Consider any $n$ matrix tests made by adding or subtracting boundedly many copies of $g$ or $g^\top$, each multiplied on either side by test-dependent real matrices of uniformly bounded operator norm. If the mean squared Frobenius norm of the resulting matrices is $o(n^2)$, the same is true with $P$ and with $R$ separately. Indeed in each test every inner product across the two parts is bounded in absolute value by a constant times (2) by nuclear and operator norm duality. Expanding the squared norm gives the claim.

In particular on almost every original angle $(x,b,t),(p,b,u)$ we have
$$
                     P(x,u)\simeq -P(p,t),\qquad
                     R(x,u)\simeq -R(p,t) .                       \tag{3}
$$
Here $\simeq$ for scalars is vanishing error in normalized mean square. At fixed $b$ restrict $g$ to the active rows and symbols and permute the latter by the actual matching, then add the transpose. The test on $g$ is small by the flip, and partial permutations have norm at most one. These assertions hold in the averaged angle law, including if some entries are unbounded.

## 2. Distribution of the components

Any bounded Lipschitz function of $g(x,t)R(x,t)$ is invariant up to vanishing mean error on the diagonal moves in $XZ$ with letters $b\in Y$. Indeed both factors flip by (3) and the original angle rule. On failed original flips one may simply bound the test by its supremum. Consequently the empirical mean of this function in almost every column and almost every row differs from its global mean by $o(1)$ in mean absolute error. To recall the argument, with $A$ the corresponding substochastic symmetric diagonal average and $\beta=1/4$, a bounded approximately invariant test $D$ satisfies $AD=\beta D+o_{L^2}(1)$ by the degree estimates. The operator norm of $A$ on mean-zero row or column tests is $o(1)$ by [reverse words §2](reverse-words.md). Self-adjointness gives the assertion by testing the projections of $D$.

Now assume the hypotheses of [spectral split §6](spectral-split.md), including $K_5=o(1)$ and its (13). Use the chosen subsequence and cutoffs from that section. Its (12) supplies a positive fraction of columns on which $gR$ is near an indicator in normalized mean square, with its density away from zero and one. Indeed the law of the participating symbol is diffuse. Apply the previous paragraph to $\min(1,\operatorname{dist}(gR,\{0,1\}))$ and to $gR$ clipped to $[0,1]$. After further subselection there is a number $0<\lambda<1$ and a matrix
$$
                E=1_{\{gR>1/2\}}
$$
of density $\lambda+o(1)$, with the same density in mean absolute error on rows and columns, such that
$$
             R\simeq E g,\qquad P\simeq(1-E)g                     \tag{4}
$$
in normalized Frobenius norm. Indeed the distance to the rounded vector tends to zero in probability, hence in mean absolute value by the uniform second moment bound. The identity $\langle R,g\rangle=\|R\|_2^2$ upgrades this to normalized mean square by expanding $\|R-Eg\|_2^2$. The support $E$ is approximately invariant on diagonal steps in $XZ$ by (3)–(4) and the bounded multiplicities of the two crossed positions. Both $Eg$ and $(1-E)g$ flip. Their global means tend to zero by the degree estimate and symmetry of the move law. In particular a positive fraction of $XZ$ holes have $E=0$.

## 3. Almost all holes have many nearly saturated neighbours

Return to $XY$ holes $a,b$ and the lists $\mathcal S=S_{ab}$ in [product columns](product-columns.md). Ignore holes with fewer than $n/8$ choices. Write $w=Z_\cdot(a,b)$. Split each list into
$$
      T=\{s:m(a,b,c_s)\le\eta_j n\},\qquad U=\mathcal S\setminus T
$$
at exactly the scales of [spectral split §6](spectral-split.md), so $L^2\eta_j\to0$. On $U$ one has $g_{c_s}\simeq w$ in the total sampling law. The proof of [split lists §§3–4](ramsey/split-lists.md) also gives on **all** holes with $|T|\ge n/16$,
$$
     q_T(p)=w(p)\mathbb E_{s\in T}g(p,c_s)
        \quad\text{is near }\{0,1\}\text{ in mean distance}.       \tag{5}
$$
For clarity this argument does not require $U$ to have positive size. In the estimate (4) there impose $|T|\ge n/16$ and $s,s'\in T$. The signed mean of the mixed product tends to zero. At each such hole the two averages are $q_T$ and $1-q_T+o_{L^1}(1)$ after multiplying each by $w$, by the mask identity using the cut estimate on $T$. Since the negative part of $q_T$ tends to zero in mean and $q_T\le1$, this proves (5) with the weight $(|T|/|\mathcal S|)^2$ bounded below.

We claim
$$
        \lim_{\rho\downarrow0}\limsup_n
            \Pr_{\rm hole}(|U|<\rho n)=0 .                        \tag{6}
$$
Otherwise along a further subsequence restrict to a set $\mathcal B$ of $\Omega(n^2)$ holes with $|U|=o(n)$ uniformly and $|\mathcal S|\ge n/8$. On this set (5) holds and the full average differs by $o(1)$ from the $T$ average. By [product columns (2)](product-columns.md), $q_T$ is therefore close to one on the active tests $F(p,b)=1$ in mean over the sample. On these tests $w(p)=g(a,L(p,b))$ up to negligible exceptions. Hence
$$
     g(a,L(p,b))\simeq \frac1{|T|}\sum_{s\in T}g(p,c_s)
        \qquad ((a,b)\in\mathcal B,\ F(p,b)=1).                    \tag{7}
$$
For fixed $b$ the left is a restriction and partial rearrangement of $g$. The right is the transpose of a restriction of $g$ times a matrix of label weights indexed by $a,c$. Each row of weights has sum at most one and each column has sum at most $16$, since the numerator across $a$ is at most $\sum_a m(a,b,c)\le n$. Thus these are tests of §1, and (7) holds also for $R$.

The average of $R$ on the right has normalized squared norm on all $p$ at most $16 L^2\eta_j=o(1)$ at each such hole by the maximum symbol mass and the low operator bound. But on the left,
$$
   \frac1n\sum_{p:F(p,b)=1} R(a,L(p,b))^2
       =\frac1n\sum_t H(b,t)E(a,t)+o_{L^1(a,b)}(1)
       =\lambda/2+o_{L^1(a,b)}(1).
$$
Here (4) allows squaring with an $L^1$ error by Cauchy–Schwarz. The last equality uses cut discrepancy in $H$ tested on the set given by $a$, and the row densities in §2. This contradicts the positive proportion of holes and proves (6).
