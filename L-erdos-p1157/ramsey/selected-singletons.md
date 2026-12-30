# Arbitrary selected letters and stability elsewhere

[PROOF, provisional hand proof for priority independent audit] Extend [bounded overlaps](bounded-overlaps.md). All notation is as there, except that no bound on $\sum_i b_i^{-2}$ is assumed. The mask is still given to the rule in its entirety.

## 1. Statement

For each mask $K$ let $J=J(K)\subseteq K$ be an arbitrary deterministic selection made before seeing any letters. Suppose

* the cost $c(J)=\sum_{i\in J}1/b_i$ is tight under the ordinary mask law, meaning $\lim_{C\to\infty}\limsup_n\Pr(c(J)>C)=0$,
* the bounded fourth weight $W(K,s_K)$ is stable under refreshing letters of $K\setminus J$ independently at a small probability, keeping all other data unchanged. This means that the mean square change tends to zero as the refresh probability goes to zero after the upper limit in $n$.

Define
$$
  c_2(S)=\sum_{i\in S} b_i^{-2},\qquad
  \tau^{(2)}_C(f)=\sup_{\eta:c_2(\operatorname{supp}\eta)\le C}
                         \|f(u,y)\chi_\eta(B(u,y))\|_{\rm op}.
$$
Then along any sequence with growing minimum order and arbitrary multiplicities
$$
 \boxed{\quad L_W\to0\text{ for every such sequence of }W,g,h
  \quad\Longleftrightarrow\quad
      \tau^{(2)}_C(f)\to0\text{ for every fixed }C .\quad}         \tag{1}
$$
All letters on $J$ may be read with arbitrary dependence and no bound on their number. The selection need not be the intersection with any fixed set of bounded expected overlap. At bounded overlap the choice $J=K$ recovers bounded overlaps (2).

For necessity use $W=\chi_\eta(e(x,v))$ at any sequence of frequencies with $c_2(\operatorname{supp}\eta)\le C$. It reads $J=K\cap\operatorname{supp}\eta$, whose expected cost is at most $C$. Apply bounded overlaps §1 with scalar truncation. For sufficiency, any fixed full-word shift $\eta$ with bounded $c_2$ preserves the bounded **first** cost condition needed in singleton noise (2), since a further twist of first cost at most $D$ gives a combined frequency of second cost at most $c_2(\operatorname{supp}\eta)+D/b_*$.

Truncate the weight to zero on $c(J)>C_0$ and use the empty selection there. This preserves stability. By taking $C_0$ large first it suffices to assume $c(J)\le C_0$ surely.

## 2. A measurement local to any submask

For a residual $r$ bounded by two, let $A=A(K)\subseteq K$ be any choice independent of the letters given the mask. Independent extra randomness is allowed. Write $z$ for uniform nonzero letters on $K\setminus A$ and $r_{K,z}$ for the section on $A$. For some **one** subprobability $\pi$ on full frequency words independent of $(K,A)$, and each fixed $C,L$,
$$
\begin{split}
 |L_r|^{12}\le{}&
  4^6\{\Pr(c(A)>C)+7C/L\}+o_{C,L}(1)\\
 &+2^{10}e^{8C}\mathbb E_{\zeta\sim\pi,K,A,z}
  \Big[1_{\{c(A)\le C\}}
      \max_{\xi_A:\operatorname{dist}(\xi_A,\zeta_A)\le L}
                                |\widehat r_{K,z}(\xi_A)|^2\Big].
                                                                    \tag{2}
\end{split}
$$
The integral against $\pi$ is unnormalized. We spell out the changes to bounded overlaps §§2–5.

Use the same middle mask $K$ but restrict the clean positions to $U\subseteq A$ and put $B=A\setminus U$. Given $(K,A)$, each site of $A$ is bad with probability at most $7/b_i$. Thus on $c(A)\le C$ the probability of $|B|>L$ is at most $7C/L$, and the overlap probability of two independent conditional draws of $B$ is at most $49C/b_*$. Freeze the outside path and repeat the compression on $U$ only. The slice error now concerns the section $r_{K,z}$. Its bound is still uniform by diffuse slices §4. In taking this error, the middle letters $z$ outside $A$ have ordinary independent law also conditional on $K,A,B$, and the letters on $B$ are independent of them. These facts follow coordinate by coordinate from the uniform marginals given flags. The error is paid with the pointwise bound on $H_{\rm end}$ as before.

There is one more independence issue in (2). After removing the other five scalar factors and the slice error, the maximum over extensions still uses $z$ and the norms still use the outside terminal state. Integrate the last transition flags on $K\setminus A$ **before** averaging that state. There is no restriction on these flags, since cleanliness and the discarded paths use only the patterns and outside flags on $A$. In the reversed last move, given the terminal triple at such a position, the label is uniform, so its second letter one step earlier is uniform by the Latin property. Conditioning on the middle step's first flag does not affect that law since the probability of this flag is constant over the pattern. With that flag present the middle distinguished letter is precisely this earlier second letter, since it is fixed by the exceptional move. Hence the vector $z$ has independent ordinary letters even given the terminal state and the patterns. This calculation uses the remaining **unweighted** path measure.

We may now use the completed effects of bounded overlaps (10) on $U$ as in that proof and bound extensions by the whole ball on $A$. After removing the bad-site cutoff for this nonnegative bound, the distribution $\pi$ is just the average of (10) over the original patterns, independent of $K,A$. This proves (2). In particular another choice of $A$ need not be predicted from the measured word.

## 3. A predetermined set with bounded expected overlap

First suppose $J=K\cap I$ where $I$ is deterministic and $\sum_{i\in I}b_i^{-2}\le M$. In (2) take $A=K\cap I$ and use $\Pr(c(A)>C)\le M/C$. Bound the frequency integral by a supremum of the mean over $K,z$. Use the energy-increment argument of bounded overlaps §6, beginning with both the mask and **all** the letters on $K\setminus I$. A selected bit at each step has the form $\chi_{\xi(K,z)}(s_A)$, with $\xi(K,z)$ at Hamming distance at most $L$ from the restriction to $A$ of one fixed full word $\zeta$. A residual with large expected maximum in (2) permits this refinement by choosing a maximizing word at each $(K,z)$. As before the energy gain is at least the expected squared coefficient. At any fixed accuracy this gives a bounded number $m$ of bits, bounded conditional expectation part and residual of absolute value at most two with small expected maximum uniformly in the full word. Use the maximum without the cutoff $c(A)\le C$ when refining.

The bits may use the outside letters in a highly discontinuous way. To handle this, apply a common independent letter noise operator on $K\setminus I$ at fixed small probability $q>0$ to the entire decomposition of $W$. By assumption the resulting change in $W$ costs little in the original pairing. The expected maximum in (2) on the residual cannot increase by Jensen, since the averaging acts on $z$ alone. The conditional expectation part has a Walsh expansion on its $m$ bits with coefficients depending on $(K,z)$, bounded by one. In each term remove the single character correction formed by the sum of the fixed words **restricted to $I$ and extended by zero off $I$**. It is independent of the letters being averaged. What remains before noise uses at most $mL$ actual positions of $A$ at each fixed $K,z$, hence has letter degree at most $mL$ in $A$. This degree bound persists under averaging over $z$. On $K\setminus I$ the averaged term has squared spectral mass above degree $d$ at most $(1-q)^{2d}$. Consequently the remaining term has the stability property of singleton noise (1) on all letters. That note's (2) now applies because the shift is supported on $I$ and $c_2(I)\le M$, using §1 above. This proves the predetermined case.

For general $J(K)$ the operation of zero extension from $J$ in this argument would depend on the mask, so it need not give a single twist of $f$. The following extra sampling handles that issue.


## 4. Independent additional probes

By smoothing the original weight on $K\setminus J$ with small fixed probability $q>0$ at arbitrarily small cost, we can assume it is of the form $W=\mathcal N_q^{K\setminus J}W_0$ with $|W_0|\le1$. Here the superscript denotes the sites on which to apply independent letter refreshes. Define the deterministic numbers and set
$$
     \rho_i=\Pr(i\in J\mid i\in K),\qquad
     \sum_i \rho_i/b_i^2=\mathbb E c(J)\le C_0,\qquad
     I=\{i:\rho_i>\alpha\}.
$$
Thus $\sum_{i\in I}b_i^{-2}\le C_0/\alpha$. Call the other positions light. For a further fixed $t>0$ the term $\mathcal N_t^{J\setminus I}W$ is stable outside $I$: at each mask its smoothing probability there is at least $\min(t,q)$, so its degree tail outside $I$ is bounded as in §3. It contributes $o(1)$ by that section. It remains to estimate
$$
                    r=(1-\mathcal N_t^{J\setminus I})W .
$$

Use (2) with $A=J\cup P$, where $P$ samples each light position of $K$ independently with probability $\rho_i$, using fresh coins. We have $\mathbb E c(A)\le2C_0$ uniformly in $\alpha,t$. Fix $C,L$ large to control the first line of (2). For any $\xi_A$ and fixed $K,A,z$,
$$
 |\widehat r_{K,z}(\xi_A)|\le
 \min\left(2t\,|\operatorname{supp}\xi_A\cap(J\setminus I)|,\
             2e^{-q|\operatorname{supp}\xi_A\cap(P\setminus J)|/2}\right).
                                                                    \tag{3}
$$
Indeed the whole set $J\setminus I$ is in $A$, so its noise can be moved by self-adjointness onto the character. It changes this sign by at most twice the probability of hitting an active site. For the other bound, all positions in $P\setminus J$ have already been smoothed at rate $q$. On an active position a character has nonzero-alphabet mean $-1/b_i$, so its smoothed sup norm is at most $1-q/2$. This gives the bound by moving that part of the noise onto the character. Positions frozen in $z$ cause no difficulty since the other averages leave the tests bounded.

Fix any full frequency word $\zeta$ before choosing $K,A$. Write
$$
   T(\zeta)=\sum_{i\notin I:\zeta_i\ne0}\rho_i/b_i .
$$
The number $X$ of active positions of $\zeta$ in $J\setminus I$ has this mean. The number $Y$ in $P$ has the same mean and variance at most $T(\zeta)$, since the original mask bits and the new coins give independent product sampling. The number $Z$ in $P\cap J$ has mean $\sum_{i\notin I:\zeta_i\ne0}\rho_i^2/b_i\le\alpha T(\zeta)$. No independence between $X,Y,Z$ is needed.

* If $T(\zeta)>R$, except with probability at most $4/R+4\alpha$ one has $Y\ge T(\zeta)/2$ and $Z\le T(\zeta)/4$. Every frequency in the ball of (2) thus has at least $R/4-L$ nonzero positions in $P\setminus J$. The second bound of (3) applies.
* If $T(\zeta)\le R$, except with probability at most $R/D$ we have $X\le D$. Every frequency in the same ball has at most $D+L$ nonzero positions in $J\setminus I$. Use the first bound of (3).

Consequently the expectation in (2) is at most
$$
     4(4/R+4\alpha+R/D)+4e^{-q(R/4-L)}+4t^2(D+L)^2.               \tag{4}
$$
For each fixed $C,L,q$ take $R$ large, $\alpha$ small, $D$ large and $t$ small. The bound is uniform in the full frequency and therefore survives integration against $\pi$. The cost cutoff in (2) was independent of all four choices. This proves (1).

## 5. Example and boundary

Take $b^4$ positions of order $b$ and choose the first $b$ observed positions after an arbitrary deterministic ordering computed from the mask, or all if fewer. Their cost is at most one. Arbitrary functions of those letters may be multiplied by a bounded amplitude stable under letter noise on the remaining positions. The expected full overlap is $b^2$. The conclusion applies even when the ordering changes completely with the mask. No claim is made for choosing which positions are exceptional based on previously read **letters** in this theorem. For bounded adaptive query count see singleton queries §§3–5.

The second cost in (1) is essential. On $b^2$ equal positions use $f=\chi_\eta(B(u,y))$ nontrivial at all positions. This passes every bounded first-cost test by binary cubic §8, yet a fourth correction of expected selected cost one gives a pairing equal to one. On $b^3$ equal positions the same example passes every bounded second-cost test since at least $b^3-Cb^2$ nontrivial positions remain after each such twist, each with kernel norm at most $1-c/b$ by the same calculation. Thus all selected tests in (1) vanish while an unrestricted singleton weight still gives one. These examples separate the three tests even with identical factors in each product.

Under the stronger assumption $\tau(f)\to0$ one may additionally multiply the permitted weight by a fixed character correction of arbitrary cost, by absorption into the three fields. Allowing every actual letter at unbounded total overlap with no stability or selection condition is still unresolved by this argument.

