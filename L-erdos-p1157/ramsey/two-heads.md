# Two tests of positive adjacent energy

[JOINT PROOF, provisional hand proof] The positive-mass version of [one mask](one-mask.md) uses the **heads** in the directed-pair lemma of [central residuals §§2–4](central-residuals.md). The two tests work at opposite multiplicity scales. The second uses a reflected sign on the symbol side.

## 1. Result

Use the half regime, $N=o(n^3)$ and $K_\sigma^Y=o(1)$ for either fixed sign. Use the triangles, tip, $W$, $X=\sigma g(p,t)$, surviving multiplicity $m$ and original denominator $M_0$ of [one mask §1](one-mask.md). Put $Q=2n^{-1}\sum_{p\in A_b}W$. For $1\le r=r_n\le n$ assume only
$$
           \liminf_n(B_f(r)+B_h(r))>0 .                           \tag{1}
$$
Neither adjacent sign needs a full approximation. Use ceiling and zero padding for all spectral heads. Then
$$
 \boxed{\quad\lim_{\eta\downarrow0}\limsup_n
  \sup_{\mathcal L}\frac1{M_0}\#\{\tau\in\mathcal L:
     B_g(rm)\le\eta\quad\text{or}\quad
                [Q\le\eta\ \text{and}\ B_g(rn/m)\le\eta]\}=0.\quad} \tag{2}
$$
The supremum is over arbitrary lists of surviving occurrences. Their selection precedes the fresh probe.

In particular, suppose $B_g(j)=o(1)$ for $1\le j\le n$. For each fixed $C>0$ the lower event $m\le Cj/r$ has negligible original mass. On every dense list with vanishing mean positive score the surviving multiplicities satisfy in list probability
$$
                    j/r\ll m\ll rn/j,                             \tag{3}
$$
where both ratios tend to infinity in the indicated directions. The second comparison only needs small score on the tested list. Thus if
$$
                       B_g(r\sqrt n)=o(1),                       \tag{4}
$$
no dense small-score list exists. In this case uniformly after arbitrary deletion, for each fixed $C>0$,
$$
  \lim_{\eta\downarrow0}\limsup_n\sup_{\mathcal L}
   M_0^{-1}\#\{\tau\in\mathcal L:
                   Q\le\eta\ \text{or}\ m\le C r\sqrt n\}=0 .     \tag{5}
$$
Indeed use (3) at $j=\lceil r\sqrt n\rceil$ to exclude small scores, then [tip incidence (16)](tip-incidence.md) to exclude the stated multiplicities. In the last step use $B_g(CAj)\le (1+\lceil CA\rceil)B_g(j)$ with $A\to\infty$ sufficiently slowly. If $r\sqrt n$ reaches $n$ on a subsequence then (4) cannot hold. This gives a sufficient scored power condition for any fixed deletion fraction below one. It is not known here that the spectral separation (1), (4) can occur under the vanishing-sign hypothesis.

## 2. A separated band on a directed selection

A common separated rank $k$ has $k(\lambda_{k+1}(f)^2+\lambda_{k+1}(h)^2)=o(1)$. Write $D,L$ for the two heads at $k$, $x=B_f(k)$ and $y=B_h(k)$. More generally take differences of heads between any two common separated ranks and $x,y$ the corresponding energy differences. Write $D_s=D(p,s),L_s=L(s,P_b p)$ on $p\in A_b$. For either arithmetic sign and any set $\mathcal D$ of ordered label pairs of positive lower density,
$$
   \mathbb E_{bs}1_{\mathcal D}(b,s)\,
             \frac2n\sum_{p\in A_b}(D_s\pm L_s)^2=o(1)
            \quad\Longrightarrow\quad x+y=o(1).                   \tag{6}
$$
There is no vanishing-centre assumption in this statement.

Here are the changes in the proof of [central residuals §§2–4](central-residuals.md). For heads and bands, the angular flips follow by subtraction of the corresponding tail identities. The own means and individual restricted quadratic norms are the indicated energies up to vanishing absolute errors as there. For the squares subtract the tail identities and discard the band against the higher tail. More explicitly, on the matching at $b$ the pairing between two disjoint spectral ranges separated by a common cut $k'$ tends to zero in absolute pair mean, on the same side or between sides. At fixed $b$ and arbitrary column weights in $s$, the earlier range has rank at most $k'$ and bounded normalized Frobenius norm. The later one has probability operator norm at most $\max_{J=f,h}\lambda_{k'+1}(J)$. Restriction to $A_b$ and reindexing by the matching preserve these bounds.

The mixed product $2n^{-1}\sum_{p\in A_b}D_s L_s$ is therefore skew in $b,s$ up to vanishing absolute mean error. Subtract the tail product at the higher cut from the tail product at the lower cut and drop the two cross terms just bounded. Use the full signs as the tails at zero. Thus the plus squared norm in (6) at $b,s$ equals the minus squared norm at $s,b$ up to vanishing absolute mean. A minus hypothesis is first transposed. For the plus hypothesis use $(p,b,z),(j,s,z),(p,s,u)$ as in central residuals (6). The reversed comparison on the two $s$-edges and the two flips give $D(p,b)+L(b,z)\simeq-D_s-L_s$ on the tested patterns. The marked own-edge insertion by [moving glue §§1,3](moving-glue.md) gives (6) by the same own-mean argument. This also proves the version for weights $0\le w_{bs}\le1$ of positive lower mean by taking a fixed positive level.

## 3. Two ways to test the heads against a tip

Consider a contrary dense selection for either event in (2), along $\eta\to0$. For the first take $U$ its largest surviving multiplicity. For the second take $T$ its smallest. The respective assumptions are
$$
  B_g(rU)=o(1),\qquad\text{or}\qquad
                   B_g(rn/T)=o(1)\ \text{and}\ Q\le\eta .
$$
In the first case [tip incidence (16)](tip-incidence.md) gives vanishing mean positive score too, by choosing a slowly divergent multiplier. In both cases choose a common separated $k\ge r$ with $B_g(kU)=o(1)$ or $B_g(kn/T)=o(1)$ respectively. This is possible by dyadic subdivision up to a sufficiently slow diverging multiple of $r$, since the mass of a head enlarged by a factor $A$ grows by at most $\lceil A\rceil$. Use the actual heads $D,L$ at this $k$.

Use integral notation for summing the selected triangles and their matching probes with denominator $n^4$. At fixed $a,b$ give the matrix of probes $p$ and selected columns $s$ its full $n$ by $n$ normalization. No label repeats at this key. In the first case we have
$$
                       \int (D_s+L_s)W=o(1).                      \tag{7}
$$
Indeed test either head times $g(a,P_b p)$ against $g(p,c)$ where $c$ is the output for $s$. The test has rank at most $k$ and norm at most one. For clarity write $J$ for the column selection matrix whose columns are unit vectors at these $c$ or zero. Then $JJ^\top\preceq U\,{\rm Id}$. For any rank $k$ probe-side orthogonal projection $P$,
$$
          \|P g J/n\|_{\rm Frob}^2\le
                        U B_g(k).
$$
This last estimate alone is **insufficient** if $U$ grows. Instead partition $g$ at rank $kU$. Its leading part after this repeated selection need not have small norm at a fixed $a,b$. However its mean squared norm over $a,b$ is at most $B_g(kU)$ by the key $b,s,c$, since for each fixed $b,c$ at most $n$ choices of $s$ occur. For the tail use the pointwise rank test $\sqrt{kU}\lambda_{kU+1}(g)\le\sqrt{B_g(kU)}$. Cauchy over the selected heads and tests proves (7). No incorrect pointwise bound on a repeated leading matrix is needed.

In the second case we have instead
$$
                       \int (D_s-L_s)XW=o(1).                     \tag{8}
$$
Indeed at $a,b$ there are at most $n/T$ distinct outputs $c$ by the surviving counts before selection. Thus $W$ has rank at most $n/T$ on the selected columns. Multiplication by either head yields rank at most $kn/T$ and normalized norm at most one since $W$ is a sign on the support. Test against $g(p,t)$ using the injection $t=P_s a$. The pairing has absolute value at most $\sqrt{B_g(kn/T)}$ by projecting onto the column space of the test after reindexing.

## 4. Cancellation and conclusion

On the selected list, with $f_s=f(p,s)$ and $h_s=h(s,P_b p)$, the baseline and small score give
$$
       W=\tfrac12(f_s+h_s)+\tfrac12 X(f_s-h_s),\qquad
       XW=\tfrac12(f_s-h_s)+\tfrac12 X(f_s+h_s)
$$
apart from $o(n^4)$ tests. These errors are harmless against either head by Cauchy. At fixed $b,s$ the values $t$ in the selection are distinct. The parts involving $X$ on the right integrate to $o(1)$ against either head by the cut of $g$ in operator form. The other vector is a head column or row multiplied by bounded entries, so has bounded normalized norm.

Thus (7) or (8) gives $\int (D_s\pm L_s)(f_s\pm h_s)=o(1)$ with the matching arithmetic sign. The cross terms with the two tails vanish by the rank bound from §2 using the selection density at each $b,s$ as weight. The remaining integrand is $(D_s\pm L_s)^2$. The weights are bounded by one and have positive lower mean by the key $b,s,t$. Apply (6) to obtain $B_f(k)+B_h(k)=o(1)$, contradicting (1). This proves (2). Formula (3) follows by monotonicity and the constant-factor bound on increasing a head. The argument works on arbitrary subsequences, as needed for uniformity.


## 5. A scale selected from the adjacent spectra

There is no need to specify $r$ in advance. For each fixed $0<\delta<2$ let $r_\delta$ be the first integer rank with $B_f(r_\delta)+B_h(r_\delta)\ge\delta$. Formula (2) holds there, and hence at any larger rank, even one chosen differently by each surviving occurrence. In the converse direction, on any dense small-score list,
$$
             \liminf_n B_g(r_\delta\sqrt n)>0                    \tag{9}
$$
for every fixed $\delta>0$ in this range. Indeed on a contrary subsequence at least half the list has $m\le\sqrt n$ or at least half has $m\ge\sqrt n$. The respective event in (2) gives a contradiction after removing occurrences with nonnegligible positive scores. The same argument excludes any subsequence with a dense small-score list and $B_g(r_\delta\sqrt n)\to0$. This implication concerns a positive amount at the stated rank, not full energy there.

[DATA] [Checks](check_two_heads.py), seed 559, passed on 114 boards. The calculations include 2,688 own-band sums, 18,096 differences of tail products with exact mixed corrections, 40,723 central identities for the bands, 5,308 repeated-column tail bounds, 312 averaged leading-norm bounds, 4,824 projected large-multiplicity estimates and 97,744 reflected predictor values. The finite computations use numerical projections, with the asymptotic directed-pair lemma and the removal input still required.

