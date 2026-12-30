# Probe-dependent medians and deletion at a fixed positive fraction

[JOINT PROOF, provisional] This improves the full-list conclusion of [row tilts](row-tilts.md). The shift may depend on the probe because a cut argument controls any such centring. Choose a median separately at each probe. The top half then has exactly half of each column, which gives a second-moment bound for the weighted diamond term. We also let a mask suppress any part of the list and charge the omitted baseline in the original row law.

## 1. Statement

Use the half regime, $N=o(n^3)$, $v_*=n/(1+N/n^2)\to\infty$ and either one sign with $K_\sigma=o(1)$ as in [hidden centres §§1–2](hidden-centres.md). In the uniform law on all triangles $\tau$ with outer holes $\omega=(a,b,c)$ allow arbitrary weights $0\le w_\tau\le1$. Write $m_w(\omega)=\sum_{\tau\mapsto\omega}w_\tau$,
$$
 p_a=\mathbb E[w_\tau\mid a],\quad
 S_a=\mathbb E[w_\tau Q_\tau\mid a],\quad
 \theta_a=\mathbb E[w_\tau\log^+ m_w(\omega)\mid a]/\log v_* .
$$
Use natural logarithms and $\log^+ x=\log\max(1,x)$, with zeros for the three statistics on empty rows. The expectations condition on the **original** row in the full list. With $D_a,D'_z$ as in hidden centres (3), we have
$$
 \boxed{\quad
 \mathbb E_a\left[S_a-.30D_a-.15-.60(1-p_a)
                           -2.867\sqrt{p_a\theta_a}\right]_+=o(1).\quad} \tag{1}
$$
This holds for the original row marginal or uniform rows. It also holds with the outer symbol and its corresponding bias. Put $p=\mathbb E w_\tau$ and $\theta=\mathbb E_a\theta_a$ in the original law. Then
$$
 \boxed{\quad \mathbb E w_\tau Q_\tau
                 \le .30+.60(1-p)+2.867\sqrt{p\theta}+o(1).\quad}   \tag{2}
$$
No product cut, spectral, or quadratic configuration hypothesis is imposed. The gain over the earlier bound is in the constant term and in the explicit allowance for fixed-size deletions. The information coefficient is slightly larger, so the two inequalities can be used separately.

Under $K_+=o(1)$ define
$$
        \beta(\delta)=
          \left(\frac{1/30-1.6\delta}{2.867(1-\delta)}\right)^2
                  \qquad(0\le\delta<1/48).
$$
For each such fixed $\delta$, each $0\le\beta<\beta(\delta)$, and each fixed $C>0$, after **any deletion** of at most a $\delta$ fraction of the full triangle list, a positive proportion of the survivors have their **own** remaining multiplicity above $C v_*^\beta$. For example one can take
$$
  (\delta,\beta)=(0,1/7400),\qquad (1/100,1/27000),\qquad
                              (1/50,1/4500000).                  \tag{3}
$$
Only the first sign has the cycle lower bound used in (3). We have no corresponding unconditional-in-spectrum conclusion at a quarter deletion.

## 2. A median on each symbol column

Take any random message $u$ with a conditional row law satisfying the two atom bounds of [hidden centres §3](hidden-centres.md). Thus the largest row atom given $u$ is uniformly $o(1/R)$ for $R=1+N/n^2$, and the averaged atoms are $O(1/n)$. With a fresh independent uniform symbol $z$, write
$$
     L=g(a,z),\qquad \nu=\mathbb E[L\mid u,z],\qquad
                                   \bar\nu_z=\mathbb E_u\nu.
$$
The cut estimate on $g$ against the bounded density of the averaged row law gives $\mathbb E_z|\bar\nu_z|=o(1)$. Choose $\xi_z$ a median of $\nu(\cdot,z)$ under the message law. Let $s=+1$ on the top half and $s=-1$ on the bottom half, splitting ties by independent auxiliary randomness. Thus $\mathbb E[s\mid z]=0$ and $s(\nu-\xi_z)\ge0$. This tie splitting can also be implemented by adjoining an independent uniform mark to each message before the probe. It does not change any posterior.

Put $w_z^*=\mathbb E_u|\nu-\xi_z|=\mathbb E_u s\nu$, $m=\mathbb E_z w_z^*$ and $h=\mathbb E_z(w_z^*)^2$. Both moments are bounded by one. We claim
$$
              m\le.6+o(1),\qquad
              \mathbb E_z w_z^* D'_z\le.30+o(1).                  \tag{4}
$$
On the top half the conditional mean of $\nu$ at $z$ is $w_z^*+\bar\nu_z$. Apply the **first** activation inequality of hidden centres (6) to this top event, with $\vartheta=(1+\nu)/2$. Its mass is $1/2$ and $\int_{\rm top}\vartheta=(1+m)/4+o(1)$. Jensen in each column gives
$$
   (1+m)^2/16 \le \tfrac12\int_{\rm top}(1-\nu^2)+o(1)
                  \le (1-h)/4+o(1).
$$
Together with $h\ge m^2$ this gives $m\le.6+o(1)$.

For the other assertion use the simultaneous random cut domination of [diamond transfer (6)](diamond-transfer.md) as in hidden centres §4, testing each ordered pair of distinct sampled symbols by the weight of the first. On a tuple denote the empirical first two moments of the weights by $m_0,h_0$. For a realized cut of side proportion $t\le1/2$, the ordered weighted separation fraction with the full tuple denominator is at most
$$
 2t(1-t)m_0+(1-2t)\sqrt{t(1-t)(h_0-m_0^2)}
                            \le (m_0+\sqrt{h_0})/4 .
$$
Indeed subtract the mean weight in the smaller side sum and use Cauchy. For the last inequality put $v=1-2t$ and use the unit vector $(1-2v^2,2v\sqrt{1-v^2})$. Average first at fixed tuple size and then send that size to infinity. Distinct indices contribute the factor $1-1/\text{size}$ on the left. The empirical moments converge in mean by boundedness. The resulting upper bound is at most
$$
     \big(m+\sqrt{1-(1+m)^2/4}\big)/4+o(1)\le .30+o(1)
$$
by monotonicity on $[0,.6]$. This proves (4).

## 3. The tilt coefficient with a moving shift

Set $p_-=\Pr(L=-s\mid u,z,s)=(1-s\nu)/2$ and $q=\min(p_-,1-p_-)$. With $\psi$ as in [row tilts (9)](row-tilts.md), for each fixed $0<\lambda<1/10$,
$$
        \mathbb E 1_{\{q\ge\lambda\}}(1-s\xi_z)\psi(p_-)
                               \le 1.4335+o(1).                   \tag{5}
$$
The previous majorant was used only for $p_-\le.64$. Here the branch can have any probability. Define, for $0\le y<1$,
$$
 K(y)=\sqrt{\log((1+y)/(1-y))/y},\qquad K(0)=\sqrt2,\qquad
           b=4/5,\quad c_*=K(b),\quad A=3/20 .
$$
This $K$ is a scalar function, independent of the two centre counts. It is increasing and convex, since it is $\sqrt2$ times the $L^2([0,1],dt)$ norm of $(1-y^2t^2)^{-1/2}$, a nonnegative increasing convex function of $y$ at each $t$. Write
$$
     k=(1-s\xi_z)(1+s\nu)/2.
$$
The integrand before cutoff is $kK(|\nu|)$. We have
$$
  (1-\nu^2)/2\le k\le 1+|\nu|,\qquad
        \mathbb E k=(1+m-\mathbb E_z\xi_z\bar\nu_z)/2\le.8+o(1).
$$
The first bound uses $s\xi_z\le s\nu$, and the expectation uses balancing separately in every column.

Use the following convex residual on $0\le y<1$:
$$
     J(y)=
       \begin{cases}
           A(y-b),& y\le b,\\
           (1+y)(K(y)-c_*),& y>b .
       \end{cases}
$$
It is increasing, with convex second piece and right derivative at the join exceeding $A$ by the secant bound on $K$. For $0\le y\le b$ the chord check in §6 gives
$$
          (1-y^2)(c_*-K(y))/2\ge A(b-y).
$$
Consequently $kK(|\nu|)\le c_* k+J(|\nu|)$ on the cutoff. Continue $J$ by its tangent past $1-2\lambda$. The continued residual is nonnegative on the omitted interval, so the same upper bound with the continuation also works for the integrand with its indicator, including at the endpoints. Its even extension is convex with bounded slopes. By [row tilts (10)](row-tilts.md), the integral of the continuation is at most
$$
          \int_0^1 J(|H_0'(x)|)\,dx+o(1),\qquad
 H_0(x)=\min\{f_2(x),f_4(1-x)\},\qquad f_j(x)=x(j-x)/(j+x).
$$
The signed partial-integral comparison there uses only the atom assumptions and is independent of the shift. Section 6 bounds $.8c_*$ plus this integral by $716681/500000<1.4335$. This proves (5).


## 4. Weights and the suppressed part of the baseline

To prove (1) suppose that a fixed positive mass of rows violates its pointwise upper bound by some fixed $\epsilon>0$. Work under the original occurrence marginal, asymptotically uniform by [hidden centres §2](hidden-centres.md). Discard rows with fewer than $n^2/16$ occurrences, at cost $o(1)$. Since $S_a\le2p_a$, the violating rows have $p_a$ bounded away from zero and $\theta_a/p_a$ bounded above. On dividing the violated inequality by $p_a$, the score in the retained row law exceeds
$$
      A_a+.15B_a+2.867\sqrt{\theta_a/p_a}+\epsilon,\quad
      A_a=\frac{.30D_a+.60(1-p_a)}{p_a},\qquad B_a=1/p_a .
$$
Bin by $D_a,p_a,\theta_a/p_a$ to sufficiently small fixed mesh. Pass to a bin with positive mass, writing $D^+$ for the upper endpoint of $D_a$, $p^->0$ for the lower endpoint of $p_a$ and $\Theta$ for the upper endpoint of $\theta_a/p_a$. Throughout the bin,
$$
     S_a/p_a >
       \frac{.30D^++ .15+.60(1-p^-)}{p^-}
                 +2.867\sqrt\Theta+\epsilon/2 .                  \tag{6}
$$

Choose the law on this bin proportional to $w_\tau$. The total raw weight $l$ is $\Omega(n^3)$. Set the channel input to $a$ and its output to $(b,c)$. The law of $(a,b,c)$ on the retained rows has density $n^3m_w/l$ against uniform product. Its relative entropy against uniform product bounds the mutual information above, giving $I(a;b,c)\le\Theta\log v_*+O(1)$. Indeed the conditional expectation of $\log^+ m_w$ on the retained row is $(\theta_a/p_a)\log v_*$.

Apply [posterior probes (3)–(5)](../posterior-probes.md) with $0<\alpha<1$, threshold $v_*^\alpha$, penalty $\gamma>\Theta/\alpha$, heavy tolerance $\eta>0$ and bonus greater than $\gamma\log(2)/\eta$. As in row tilts §2, condition once on an unrewarded message and a light row, an event of positive lower probability. The resulting posterior atoms are $O(v_*^\alpha/n)=o(1/R)$ and their averaged atoms $O(1/n)$. Every tilt of the **original posterior** at an unrewarded message contracts relative entropy to the terminal alphabet by factor at most $\gamma$. The retained terminal and triangle laws given the row are unchanged by this conditioning. All symbols and medians below use the light law of messages obtained this way.

Use a fresh symbol $z$, $\chi=H(b,z)$ and $Y=2\chi g(T_b z,c)$, with zero at inactivity. In the retained row law let $y(a,z)$ denote the output mean. The signed comparison of hidden centres §2 gives
$$
   L y(a,z)\ \ge\
   -\frac{(D_a+D'_z)/2+1-p_a}{p_a}-\operatorname{err}(a,z),
                  \qquad \mathbb E|\operatorname{err}|=o(1).      \tag{7}
$$
In detail use the comparison $LY\ge 2\chi X_\tau(T_b z)$ of that note up to its integrated error. In the original law the conditional mean of the right side is bounded below by $-(D_a+D'_z)/2$ up to vanishing integrated error. After inserting the mask, the subtracted part costs at most
$$
       \mathbb E[2\chi(1-w_\tau)\mid a,z]=1-p_a+o_{L^1}(1).
$$
Indeed at each remaining row every label $b$ has atom at most $16/n$ in the original row law, using the key $a,b,s$. Use the cut of $H$ on these weighted label atoms. Only then divide by $p_a\ge p^-$. Bounded domination transfers the original error to the bin and light law. Directly asserting the original baseline for the masked list would miss the deletion term.

We also have $\mathbb E[\xi_z Y]=o(1)$ for **any** shifts in $[-1,1]$ depending only on the fresh symbol, including the medians in §2. For each fixed $b$, use the cut of $g$ on the row test $1_{A_b}(x)\xi_{P_b x}$, optimizing the column weights on $c$. The marginal of $(b,c)$ in the conditioned law has atoms $O(1/n^2)$ by the key $b,c,s$ and bounded domination. Thus $\mathbb E(L-\xi_z)Y$ is the retained score mean up to $o(1)$, and (6) still lower bounds it up to that error.

For the upper bound use the identity at every $(u,z,s)$ on $q\ge\lambda$,
$$
 \mathbb E[(L-\xi_z)Y\mid u,z,s]
       =(\nu-\xi_z)y_{-s}+s(1-s\xi_z)(1-p_-)(y_s-y_{-s}),
$$
where $y_j$ is the conditional output mean on the sign $L=j$. By (7) the first term costs in mean at most
$$
    \frac1{p^-}\mathbb E w_z^*
               \big((D^++D'_z)/2+1-p^-\big)+o(1)
      \le \frac{.30D^++ .15+.60(1-p^-)}{p^-}+o(1).
$$
Here conditional errors cost a factor at most $1/\lambda$, and the nonnegative majorant permits dropping the cutoff.

For the second term apply the complementary tilt of [row tilts §3](row-tilts.md) at the current probe and sign. To recall the normalization, if the original posterior has heavy mass $r<\eta$, keep it unchanged and change $p_-$ on the light part to $t=1-p_-$, or to $p_-+\kappa$ if $|1-2p_-|<\kappa$. The input divergence is $(1-r)\mathrm{kl}(t\Vert p_-)$ and the change in mean output is $(1-r)(t-p_-)(y_{-s}-y_s)$. Original and tilted activation probabilities are $1/2+o_{L^1}(1)$ by the cut of $H$, since at every retained row the $b$ atoms are at most $16/(np^-)$ and the tilt density is at most $1/\lambda$ at cutoff. The output divergence therefore pays the square of the change divided by four up to integrated error, by mapping the terminal data to the ternary output and using Pinsker on the active part. The argument works on either branch irrespective of the shift. Since $|1-s\xi_z|\le2$, (5) bounds the mean cost after the order limit and then $\kappa\downarrow0$ by $2.867\sqrt{\gamma/(1-\eta)}$. The omitted probes cost at most $4(7\lambda+o(1))$ by hidden centres (7). Send $\lambda,\eta$ down to zero, $\gamma$ down to $\Theta/\alpha$ and $\alpha$ up to one. This contradicts (6).

This proves (1), since its positive part is bounded by two. With $\mathbb E_a D_a\le1/2+o(1)$ from diamond transfer (7), Cauchy on the square root gives (2).

## 5. A cap on the number of copies charged at any tip

Use $K_+=o(1)$. By [centre split (1)](../centre-split.md) the original mean score is at least $1/3-o(1)$. Also $Q_\tau\le1+o(1)$ off $o(n^3)$ occurrences, by the degree bound on the middle matching. Let $T=Cv_*^\beta$ and take $w_\tau=\min(1,T/m(\omega))$. This leaves exactly $\min(m,T)$ units at each tip. With $e_T=1-p$ we have
$$
 \theta\le (1-e_T)(\beta+o(1)),\quad
 \mathbb E w_\tau Q_\tau\ge1/3-e_T-o(1),\qquad
 e_T=\frac{\sum_\omega(m(\omega)-T)_+}{\#\{\tau\}} .
$$
Hence whenever $2.867\sqrt\beta<1/30$,
$$
        \boxed{\quad e_T\ge
             \frac{1/30-2.867\sqrt\beta}{1.6-2.867\sqrt\beta}
                           -o(1).\quad}                           \tag{8}
$$
For any fixed cap this lower bound is $1/48-o(1)$. After any deletion of a $\delta$ fraction the numerator defining $e_T$ drops by at most the number deleted. Thus (8) gives the assertions in §1. The guarantee is uniform in the deletion, and it measures actual excess over the cap even when a tip has only slightly more copies than the cap. One can retain the omitted score instead of bounding it by one to get
$$
 \mathbb E (1-w_\tau)(Q_\tau+.60-2.867\sqrt\beta)
                  \ge 1/30-2.867\sqrt\beta-o(1).
$$

For every fixed $\beta<\beta(\delta)$, applying (8) at a slightly larger exponent gives uniformly for the surviving lists
$$
              n^{-3}\sum_\omega m_{\rm retained}(\omega)^2
                                           =\omega(v_*^\beta).
$$
The count in [entropy centres §7](entropy-centres.md) therefore applies to this explicit deletion range, for six edges and every size from nine up to $v_*^\beta$ at positive $\beta$. The symbol $\omega$ on the right denotes little omega. In particular $M=O(v_*^{1/7400})$ for the full multiplicity second moment rules out vanishing $K_+$ on any subsequence satisfying this moment bound. No claim is made for seven or eight edges from this counting argument.


## 6. Numerical certificate

[DATA] [Rational certificate and tests](check_median_tilts.py) gives $1.65726<c_*<1.65727$. For the lower bound use $\log 9=4\operatorname{atanh}(1/2)$ and twenty positive terms. For a proposed upper bound $y$ on $K(x)$ at rational $0<x<1$ check
$$
      \sum_{j=0}^{40}\frac{(xy^2)^j}{j!}>\frac{1+x}{1-x}.
$$
At zero compare squares. On each cell $[l,r]$ of width $.01$ in $[0,.8]$ bound $1-y^2$ below by $1-r^2$ and $c_*-K(y)$ below by the chord of its lower estimates at the endpoints. At $.8$ use zero exactly. Both factors are nonnegative, so the two rational endpoint checks per cell in the script prove the inequality used in §3.

For the residual integral use $H_0'(x)=f_2'(x)$ on the first piece and $-f_4'(1-x)$ on the second. The junction lies in $(.605,.606)$ by row tilts §5. Integrate both pieces from their respective outer endpoints with mesh $1/2000$. The cells meeting the uncertain junction use the larger of zero and the two endpoint upper bounds, so even partial cells of negative integrand cause no loss. On all other full cells use the larger endpoint bound by monotonicity of $f'_j$ and convexity of the even residual. On either first cell $0<x<1/2000$ we have $v=f_j'(x)\ge.8$ and $1-v\ge x/2$. Thus the mean of $K(v)$ there is at most
$\sqrt{(5/4)(\log(8000)+1)}<71/20$
by Jensen and the same exponential check. Use twice its excess over the lower estimate of $c_*$ to bound the mean residual. The resulting total including $.8 c_*$ rounded upwards is $716681/500000$.

The finite checks used seed 1157421, including 180 median laws with 156 split atoms, 2,046 tilt terms, 416 weighted cut comparisons and 360 cap and deletion tests. These computations check scalar bounds and finite identities. They are not a formal verification of the information, cut or limiting arguments.

