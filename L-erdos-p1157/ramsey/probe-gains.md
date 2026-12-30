# Conditional uncertainty, four companion colours and two path projections

[JOINT CONSEQUENCE, provisional hand proof] The inputs are [relative activation](../relative-activation.md), [uniform tip power](../uniform-tip-power.md), [power mask removal](../power-mask-removal.md) and [pair charts](../pair-charts.md). We improve the error charge for a fresh matching, use integrated uncertainty in the predictor, allow nonmonochromatic four-cycles in the second rectangle, and retain two extra restrictions in the path count. All estimates are in the half regime of [half cap §7](../half-cap.md). There is no conclusion about either separate centre count.

## 1. Statements

Use an order $n$ partial Latin square $E\subset X\times Y\times Z$, with $(1/2+o(1))n^2$ entries and $N=o(n^3)$ sets of four entries on at most seven vertices. Write $R=1+N/n^2$ and $v_*=n/R$. Use $F,G,H$ for the three projections on $XY,XZ,YZ$, lower case for signs and $P_b:A_b\to B_b$ with inverse $T_b$ for the matching at $b\in Y$. The three cuts to density $1/2$ and all three angle flips hold. The normalizations include undefined choices with weight zero.

For $S\subseteq Y$ write $\rho=|S|/n\ge\rho_0>0$, $G_S$ for the $XZ$ projection using labels in $S$, and
$$
 K(S)=n^{-4}\sum_{b,s\in S}\sum_{p\in A_b\cap A_s,\ z\in B_b\cap B_s}
                 G(T_b z,P_s p)G(T_s z,P_b p).
$$
For $0<e\le e_0=9/50$ put
$$
 V(e)=21+4\log(e_0/e),\qquad
 \Gamma(e)=\frac{21}{20000\,V(e)}(e/e_0)^2 .
$$
Then the following choices give
$$
           R=O(v_*^\gamma)\quad\Longrightarrow\quad
                      \liminf K(S)>0 .                              \tag{1}
$$

* For arbitrary $S$ take $\gamma=\max(6\cdot10^{-18},\Gamma(\rho_0/10))$.
* If $\|G_S-\rho/2\|_\square=o(1)$ in probability units, take $\gamma=\Gamma(e_0)=1/20000$. This includes $S=Y$, and hence **$N=O(n^{2+1/20001})$ suffices for the global unsigned reversal count**.
* More generally one may use $\Gamma(e)$ whenever the initial and subsequent ordered filters in [pair charts §§3–5](../pair-charts.md) are available at tolerance $e$. Section 6 gives $e=1/(8k)$ for $k\ge1$ simultaneously supported row classes in mean, with the precise order of limits below.

The one-active-test multiplicity result of uniform tip power (2) holds at every fixed multiple of $v_*^{6\cdot10^{-18}}$. The two-column density and mask removal results of power mask removal (2)–(3) hold with exponent $3.7\cdot10^{-18}$. In particular its representative and swap results apply on arbitrary negligible-reversal graphs at $R=O(v_*^{3.7\cdot10^{-18}})$. This last assertion gives a conditional action on such a graph. Excluding a dense bipartite graph remains open here.

## 2. Integrated conditional uncertainty

Let a parameter specify a law on $x\in X$ with maximum conditional atom $1/l$, $R/l=o(1)$, and marginal atoms $O(1/n)$. For an independent uniform $z$, let $\theta(z)$ be the conditional probability of $G(x,z)=1$ given the parameter and $z$, and $q=\min(\theta,1-\theta)$. For any set of tests depending on this parameter and $z$ let $D$ be its probability and $A$ the integral of $q$ over it. Then
$$
                     D\le A+\sqrt{6A}+o(1).                         \tag{2}
$$

Split at $\theta\ge1/2$ and write $D_\pm,A_\pm$ for the two contributions. On the positive part, two independent rows given the parameter, mapped by a common fresh uniform label into the indicated set, give
$$
                    (D_+-A_+)^2\le 2A_++o(1).
$$
Indeed the lower bound is Jensen on the single activation probability. Each missing opposite cell costs at most $A_+$ by dropping the other activation and counting its input row independently. The coincident rows cost $1/l$ and distinct double positives cost $O(N/(n^2 l))$ by the pair atoms and the angular charge of [fresh flip (3)](../fresh-flip.md).

For the negative set $U$ push the row distribution by a fresh uniform matching $P_y$. At fixed parameter and $y$ let $b_y$ be the resulting mass on symbols, $d_y=|T_y(U\cap B_y)|/n$, and $a_y$ its positive integral on those rows with row denominator $n$. As in relative activation §4,
$$
  \mathbb E b_y=1/2+o(1),\qquad
  \mathbb E b_y d_y=D_-/4+o(1),\qquad
  \mathbb E(b_y d_y-a_y)=A_-/4+o(1).                               \tag{3}
$$
The last equality is the additional saving. By the flip at $y$, the deficit is the integral of
$1_U(z)G(x,z)F(x,y)H(y,z)$ up to $o(1)$, since the free $x,z$ law after dropping $U$ has bounded density. For each fixed $z$ the cut of $F$ allows replacing $F(x,y)$ by $1/2$ in absolute mean over $x$ after averaging against $H(y,z)$. Column degrees of $H$ now give $\mathbb E_y F(x,y)H(y,z)=1/4+o_{L^1(x,z)}(1)$. The same density bound permits this replacement even with the original parameter mark. For the middle equality $d_y=|U|/(2n)+o_{L^1}(1)$ by cut uniformly in $U$, and the averaged $b_y$ is half in parameter mean absolute error by row degrees.

At $b_y\ge\eta>0$ the two-draw bound for the pushed law, multiplied by $1/b_y$, gives
$$
       \mathbb E 1_{b_y\ge\eta}a_y^2/b_y
                         \le 2\mathbb E(b_y d_y-a_y)+o_\eta(1).
$$
Here a missing opposite cell costs at most $b_y(b_y d_y-a_y)$ before weighting. Pushed atoms are at most $1/l$ and averaged atoms at most $1/n$ by injectivity as $y$ varies. Weighted Cauchy, (3) and then $\eta\downarrow0$ give $(D_--A_-)^2\le4 A_-+o(1)$. Add the two inequalities after taking square roots and use Cauchy to obtain (2).

In particular, for fixed $0<s\le1/2$,
$$
 \mathbb E(s-q)_+\le \frac{3s^2}{2(1-s)}+o(1),\qquad
 \Pr(q\le s)\le\frac{6s}{(1-s)^2}+o(1).                            \tag{4}
$$
For the first claim take the set $q\le s$ and maximize $s\sqrt{6A}-(1-s)A$. For the second use $A\le sD$. For fixed $0<\lambda<1/2$, a convex majorant gives
$$
 \mathbb E\left(\frac1{\max(q,\lambda)}-1\right)
                    \le 3+3\log((1-\lambda)/\lambda)+o(1).           \tag{5}
$$
Use $1+4(1/2-q)+\int_\lambda^{1/2}2(s-q)_+\,ds/s^3$, which is $1/q-1$ on $q\ge\lambda$ and its tangent extension below $\lambda$. Bound the first two terms by three and integrate (4) on the fixed compact interval. These bounds apply in every permutation of the parts.


## 3. Keeping the two root colours together

We prove the separation statement of uniform tip power §2 for
$$
             \sigma=1.18\cdot10^{-8}.
$$
Thus the strip $A$ has size $(1/2+o(1))n$, a partial table $C(a,i)$ has distinct entries per column and at most $M=o(v_*)$ repetitions per row, and a positive density of positions with
$$
         g(p,C(a,i))=u_a(p)v_i(p)\quad(p\in A)
                 \quad\text{up to at most }\sigma n\text{ errors}    \tag{6}
$$
is impossible. The signs in (6) can be arbitrary.

Use the first two levels of [relative activation §§2–3](../relative-activation.md) but sum the two colours **before** the second four-cycle. More explicitly, keep the good positions of (6), discarding also symbols whose activation frequency $\Pr_y(T_y c\in A)$ differs from $1/4$ by more than a slow vanishing tolerance. At most $o(n^2)$ entries are lost by cut and column uniqueness. For each column pair $i,j$ write $d$ for the fraction of rows having both positions and $b_y$ for the fraction of these rows with both symbols active, zero if none are available. Let
$$
       \theta_0=2/25,\qquad h_y=\min(1,b_y/\theta_0),
                \qquad\zeta=4249/100000.
$$
Write $H_q(i,j)$ for availability of a row $a$ with $C(a,i)=q$ and companion $c=C(a,j)$ defined. The activated version is $h_y H_q$ times activation of $q,c$. Its mean is at least $(1/16-\theta_0/4-o(1))\mathbb E H_q$ by Jensen on the activated row degrees and $b_y h_y\ge b_y-\theta_0/4$. Retain slots whose mean activated value over $y$ is at least $\zeta H_q$. The unactivated and activated arrays on them are $D_q,D_{yq}$. With $\mathcal C$ the probability four-cycle count and $\mathcal R=\mathbb E_q\mathcal C(D_q)$,
$$
       \mathcal R\gg1,\qquad
       \mathbb E_{y,q}\mathcal C(D_{yq})\ge(64\zeta^4-o(1))\mathcal R .  \tag{7}
$$
Indeed the mean retained mass is positive and the activated matrices have support in $y$ of measure at most $1/4+o(1)$ at each retained $q$. Jensen for the fourth power of the Schatten 4-norm gives the inverse cube of that measure.

Colour every activated slot by $J_y(q,c)=g(T_y q,c)g(T_y c,q)$. For any nonnegative weighted bipartite graph $B$ with binary edge colours, use the four-cycle measure with replacement. Let the penalty $P$ be two on monochromatic cycles, one on the three-to-one splits, and zero otherwise. Then
$$
                            \int P\ge\tfrac12\mathcal C(B).          \tag{8}
$$
For colours $\epsilon_i=\pm1$ in the four slots, $P=(3+\sum_{i<j}\epsilon_i\epsilon_j-\prod_i\epsilon_i)/4$. Write $L$ for the signed weight matrix. The two kinds of adjacent pair sums are the squared Frobenius norms of $LB^\top$ and $L^\top B$ up to the common denominator. Each opposite pair sum is $\operatorname{tr}((LB^\top)^2)$ with that denominator and is bounded in absolute value by the first of those norms squared. Hence the pair contribution is nonnegative, proving (8).

For a cycle of $D_{yq}$ choose independently a uniformly active lower row for each of its four slots, giving four rectangles as in uniform tip power §2.2. The four companions $c_b$ themselves form a rectangle. For every unordered pair of slots $b,d$ the product over the sixteen cross pairs of the two rectangles is $+1$ if all 32 evaluations of (6) are correct. The twelve factors involving lower slots are $-1$ up to negligible aggregate error. The root-root factor is one. Thus
$$
                    J_y(c_b,c_d)=\epsilon_b\epsilon_d              \tag{9}
$$
unless an evaluation failed. On distinct companions the two cross signs cannot both be positive outside negligible error. These error bounds apply to **all six** pairs. Indeed the prior atom bounds are $1/n^2$ for a pair involving a lower slot in opposite rectangles and $M/n^2$ for two companions, by the three placements of uniform tip power §2.2 after relabelling. The latter bound pays only for coincidences and double positives. As in relative activation §3 first discard $d(i,j)<\eta$ at cost at most $4\eta$ and use the bounded density losses from the one or two lower rows actually queried, then send $\eta$ to zero.

At each $T_y c_b$ four correct evaluations of (6) force the product over the companions to be one. The diagonal is positive, so among the other three signs an **odd** number are positive. If all checks succeed, the total number of off-diagonal positives is therefore even. But by (9) it is exactly the number of unlike-colour pairs, which is three for a three-to-one split. Thus that split needs at least one failure. In the monochromatic case all four rows require a positive off-diagonal unless their row check fails, and any such positive requires a failed comparison on its pair. At least two failed checks are needed since a comparison can affect only its two endpoints. This proves that $P$ is a lower bound for the number of failed checks outside the negligible exceptions.

An evaluation involving $j=0,1,2$ lower rows costs at most $\sigma\theta_0^{-j}\mathcal R$ in the full integral. Fix the needed prior rows before choosing $y$, use injectivity of $y\mapsto T_y c$ for the tested symbol, and use $h_y/b_y\le1/\theta_0$ when changing to active rows. Other rows integrate out with factor at most one. Each comparison has $8,16,8$ evaluations at these three costs. The four row checks add sixteen top evaluations. Combining (7)–(9) gives
$$
       32\zeta^4\mathcal R\le
           [48(1+1/\theta_0)^2+16]\sigma\mathcal R+o(1),
$$
contrary to the strict inequality of constants. This proves (6)'s scarcity and applies via the same weighted thinning as power mask removal §2.


## 4. The three prediction bounds

Here are details on how the same calculation enters three different hypotheses. In each case suppose the indicated low-density or low-multiplicity part at some fixed multiple of $v_*^\gamma$ has positive mass. Normalize that part after the usual trims. Use the actual marginal $\mu$ of the input $a$ and $\pi=.99\mu+.01\,{\rm Unif}$. The atoms of $\pi$ are $O(1/n)$ with constant allowed to depend on the trimmed mass.

1. For a list of triangles $(a,s,t),(x,b,t),(x,s,c)$ use $X=g(a,z)$ and $Y=1_{B_b}(z)g(T_b z,c)$ at a fresh uniform symbol $z$ (here $Y$ denotes an observation). Use the hypothesis $XY=1$ on $B_b\cap B_s$ up to vanishing full error from uniform tip power (1). The comparison with the baseline $1_{B_b}h(s,z)$ has positive mismatch probability at least $s_0-o(1)$ for $s_0=\sigma$ by §3 applied to the table $(a,s)\mapsto c$ at fixed $b$, as in uniform tip power §2.3. Own multiplicity is the number of occurrences at $(a,b,c)$.
2. In the two-column setting of power mask removal §1 first truncate both marginal densities and split by the scalar $\xi$. Use $X=g(p,a)$ and $Y=1_A(p)\xi g(p,c)$ at a fresh uniform row $p$. The baseline is $1_A(p)f(p,s)$. Again the positive mismatch probability is at least $\sigma-o(1)$, by the thinning of its §2 and §3 above, since $v_*^\gamma=o(v_*)$. Here the cutoff is on the density of $(a,c)$ before normalization.
3. For the directed test of pair charts §2 use case 1 with $s_0=e/8$. Indeed at $d_{bs}\le1-e$ there are at least $(e/8-o(1))n$ positions with $F(T_b z,s)=1,H(s,z)=0$ on $B_b$, up to mean errors. Both active tests hold on the indicated triangles if $K(S)=o(1)$. This gives the positive mismatch directly on every positive-mass thinning by the load of at most $n$ per label pair.

In every case the negative mismatch has vanishing mass. Use $m=\lfloor1.44\log v_*\rfloor$ independent uniform probes. At each step take $\nu$ to be the conditional mean of $X$ under $\pi$ given all probe coordinates and previous signs, and write
$$
      q=(1-|\nu|)/2,\qquad B=(X-\nu)/(2\max(q,\lambda)).
$$
The current symbol or row is independent of the history before its sign is read. There are at most $v_*^{.999}$ histories since $1.44\log 2<.999$. Discard histories of prior mass below $v_*^{-.9995}$ at vanishing total loss. The remaining conditional atoms are $O(v_*^{.9995}/n)=o(1/R)$ and their averaged marginal atoms remain $O(1/n)$. Thus (4)–(5) apply uniformly in the step, using any fixed prefix of probe coordinates. The discarded part costs $o(1)$ at each fixed $\lambda$.

We have $B X\ge 1-(1-q/\lambda)_+$, $B X\ge0$, and the conditional mean of $B^2$ under $\pi$ is $q(1-q)/\max(q,\lambda)^2$. Dominate the actual law of the input and probes by $1/.99$ times the prior. Pairing $BX$ with the baseline costs $o(1)$ by cut as in pair charts §2 and power mask removal §3. Explicitly at fixed $a,b$ and fixed previous coordinates the first baseline tests $h(s,z)$ against a bounded function of $z$ and the sublist on $s$ given by the key $(a,b,s)$. The second uses fixed $a$ and bounded weights on $s$ by marginal truncation. Thus in the actual law,
$$
 \begin{split}
 \mathbb E BY&\ge L-o(1),\qquad
       L=2\left(s_0-\frac{3\lambda}{2\cdot .99(1-\lambda)}\right),\\
 \mathbb E(BY)^2&\le c_0\,[3+3\log(1/\lambda)]/.99+o(1).
 \end{split}                                                       \tag{10}
$$
In cases 1 and 3, $c_0=1/2$ by replacing $H(b,z)$ against $B^2$ at fixed $a$ and previous coordinates. The number of occurrences for each $a,b$ is at most $n$, hence the cut applies in the full denominator. In case 2 keep $c_0=1$ because the strip need not be random.

Use the constants in the following table. Here $V$ bounds the bracket divided by $.99$ in (10), and $\log(1+w)\ge w-Cw^2$ for $|w|\le t/\lambda$. The last inequality follows by the power series, with worst ratio at $-t/\lambda$.

| Case | $s_0$ | $\lambda/s_0$ | $t/s_0$ | $C$ | $V$ | $\gamma$ |
|---|---|---|---|---|---|---|
| 1 | $\sigma$ | $.09$ | $.03$ | $.65$ | $66$ | $6\cdot10^{-18}$ |
| 2 | $\sigma$ | $.075$ | $.02$ | $.62$ | $67$ | $3.7\cdot10^{-18}$ |
| 3 | $e/8$ | $.14$ | $.07\cdot21/V(e)$ | $.78$ | $V(e)$ | $\Gamma(e)$ |

In all cases
$$
                        1.44 t(L-Ct c_0 V)>\gamma.                 \tag{11}
$$
For the last row check $e=e_0$, since the logarithm in (10) increases by $3\log(e_0/e)/.99$, $tV/s_0$ is fixed, and $L/s_0$ can only increase as $e$ decreases. The factors $1+tBY$ are positive. Their product integrates to one under $\pi$ at fixed terminal data $(b,c)$ or $c$, respectively, for each fixed probe sequence, by successive conditional centering. Its expectation under the retained law is $O(v_*^\gamma)$ by the cutoff and the uniform component of $\pi$. But Jensen on its logarithm gives exponent at least the left side of (11) minus $o(1)$, a contradiction.

This proves both small-mass conclusions and their directed analogue. If $R=O(v_*^\gamma)$, choose a slow cutoff so the internal label has conditional atoms $o(1/R)$ at the retained tips or column pairs. Its unconditional marginal has atoms $O(1/n)$. [Fresh flip (5)](../fresh-flip.md) removes the activation on the discrepancy set. This yields the unmasked triangle comparison on the directed good pairs in case 3. Case 1 on an entire square gives (1) at its exponent by [three-input paths](three-input-paths.md). Case 2 gives the masked-column conclusion including the parameter version by the same fibre selection. The representative and swap deductions in power mask removal §§4–5 use both 1 and 2, hence the smaller exponent.


## 5. Retaining two more tests in the path loss

Use the cell notation of [pair charts §3](../pair-charts.md). Write $p=e/(2-e)$, $L(b,s)=1_{\{d_{bs}\le1-e\}}$, with
$d_{bs}=(2/n)\sum_{r\in A_b} f(r,s)h(s,P_b r)$. For clarity, $d_{bs}=-d_{sb}+o_{L^1}(1)$ and the four local type counts (2) there hold with full errors. The cut of $d$ is small by testing $h$ at fixed row. Thus its (3) and first-slot estimate hold throughout $0<e\le e_0$, as they use only the threshold and these properties.

At fixed $x,y,r$ the first slot consists of $xju,you,rov$ with $H(j,v)=1$, $F(x,o)=0$ and $L(j,o)=1$. All labels lie in $S$. Use the same slot again with $d,i,z,t$ in place of $j,o,u,v$. Impose $H(o,z)=0$ by cut between the slots. By pair charts (6) the retained mass in units $n^5$ is at least
$$
                            \rho^4(1-p)^2/2048-o(1).              \tag{12}
$$
The only two losses to charge are failures of $L(i,o)$ or $L(o,d)$. The corresponding projections to $(y,i,o)$ and $(x,d,o)$ each cost at most $\rho^2p/8+o(1)$ in units $n^3$ as in pair charts. The first uses type $10$ at $y,i$ against $o$, the second type $00$ at $x,d$ against $o$ and skew. We retain additional conditions in bounding their lifts.

**The $r$ coordinate in both losses.** In addition to $F(r,i)F(r,o)$ retain $H(d,P_i r)$. Then
$$
      \mathbb E_r F(r,i)F(r,o)H(d,P_i r)=1/8+o_{L^1(i,o,d)}(1).      \tag{13}
$$
Indeed at fixed $i,o$ use the cut of $H$ and injectivity in $r$, then use the common-degree estimate for $F$. This estimate is legitimate even after fixing all four cells before choosing $r$. Given $i,o,d$ and $z$, invert the two matchings at $z$ to recover $y,x$. Now $o,y$ give $u$ and $x,u$ give $j$. Thus the pre-$r$ load per triple is at most $n$. We drop $H(j,P_o r)$ when using (13).

**The first remaining projection.** At $y,i,o$ retain
$$
               \mathbb E_x G_S(x,u)G_S(x,z)(1-F(x,o)),
                        \qquad u=P_o y,\quad z=P_i y.              \tag{14}
$$
The full law of $u,z,o$ is subuniform because $o,u$ recover $y$ and $y,z$ recover $i$. Dropping the second $G_S$ gives $\rho/4+o_{L^1(u,o)}(1)$ by the cut of $F$ and $G_S$ column degrees. Under the additional cut assumption on $G_S$, at each $o,u$ first replace $G_S(x,z)$ by $\rho/2$ in absolute mean over $z$ by the cut. This gives $\rho^2/8$ up to vanishing mean error.

**The second remaining projection.** At $x,d,o$ retain
$$
                 \mathbb E_y F(y,o)G_S(x,P_o y)G_S(y,z),
                              \qquad z=P_d x .                     \tag{15}
$$
Dropping $G_S(x,P_o y)$ gives $\rho/4+o_{L^1(o,z)}(1)$ by the same two degree tests. Under the cut assumption use the second calculation of pair charts (8) to obtain $\rho^2/8$ up to vanishing mean error. Explicitly at fixed $o,x$ replace $G_S(y,z)$ against the other two factors and then use $\mathbb E_u H(o,u)G_S(x,u)=\rho/4+o_{L^1(o,x)}(1)$. Here $o,x,z$ determine $d$ on the domain.

The total loss in (12) is therefore at most
$$
  \rho^3 p/128+o(1)\quad\text{in general},\qquad
  \rho^4 p/256+o(1)\quad\text{with the extra cut}.                   \tag{16}
$$
For $e=\rho_0/10$ one has $p\le \rho/19$, so $(1-p)^2\ge(18/19)^2>16/19$. Under the extra cut take $e=e_0$, so $p=9/91$ and $(1-p)^2>8p$. This leaves a positive mass before duplication in both cases. The chart insertions of pair charts §4 require only $1/(2-e)<1$ on a positive rectangle for a directed filter, and use no estimate on $G_S$. The remaining steps and the odd chain there apply without change. This proves (1).

## 6. The mean number of row classes present at a symbol

Use the projection notation of [relative pair charts §§1–3](../relative-pair-charts.md), including its cut approximation (1) with row partitions $\mathcal P_b$, and take a subsequence with $\rho\to\rho_\infty>0$. Each fixed depth has boundedly many classes. Put $B=G_S$, $m_C=|C|/n$, $p_C(u)=\mathbb E_{x\in C}B(x,u)$, and $b_C(u)=m_C p_C(u)$. Let $\mathcal L_b$ be its probability law of $you$ sampled uniformly among cells of $E_S$ followed by $xju$ uniformly in $E_S$ at the same symbol and in the same row class $C$. All iterated upper limits below take $n$ first, then depth $b$. Write $p=e/(2-e)$, $s_e=\sqrt{2p}$ as before. If $R=O(v_*^{\Gamma(e)})$ and $K(S)=o(1)$ then
$$
 \begin{split}
 \limsup_b\limsup_n\Pr_{\mathcal L_b}[F(x,o)=0,\ L(j,o)=1]&\le s_e,\\
 \limsup_b\limsup_n\mathbb E_{\mathcal L_b}|f(x,o)+d_{jo}|&\le e+4s_e .
 \end{split}                                                       \tag{17}
$$

To see this retain the original weight $w_C(u)=1_{\{p_C(u)\ge\delta\}}/p_C(u)$ with zero on omitted symbols. Use class means for $x,y$ and weights $m_C$ on classes. The bound (4) there is still $a^2/32-o(1)$, where $a$ is the one-slot mass with $F(x,o)=0,L(j,o)=1$ before $r$. The $r$ cost in each projection is now at most $1/8+o(1)$ in the integrated sense, by (13) with $b,\delta$ fixed. The remaining projection factors are each at most $1/2$ up to vanishing integrated positive excess.

* In its (5) at each $C,u,z$ retain $1-F(x,o)$ and replace it by $1/2$ **before** the two $B$ replacements. Indeed the sign of the error tests $o$ against a fixed row weight by cut on $F$. The triples $u,z,o$ have bounded density at fixed positive class size since they recover $y,i,o$. Classes of vanishing size at a fixed depth cost $o(1)$ by bounded weights and the class mass convention. The remaining two replacements use the original order of limits in that note, with inputs $u,z$ subuniform at fixed $y$.
* In its (6) after both replacements the residual integrand is bounded by $F(y,o)$, whose mean in $y\in C$ is $1/2+o_{L^1(o)}(1)$ for fixed classes of positive limiting size. In replacing $B(x,P_o y)$ by its compact approximation it is important to average $o$ before paying its $L^1$ error, as in the cited proof.

Consequently $a^2/32\le 2(1/8)(1/2)\rho_\infty^2 p/8+o(1)$, giving $a\le\rho_\infty s_e/2+o(1)$. Send $\delta$ to zero after the two limits and divide by $\rho_\infty/2$. Exchange the slots for the positive orientation, using skew at each fixed depth and cutoff. This proves (17).

Here is a support criterion avoiding a uniform lower bound on $b_C(u)$. Suppose for some real $k\ge1$,
$$
  \lim_{\delta\downarrow0}\limsup_b\limsup_n
        \mathbb E_u\#\{C\in\mathcal P_b:p_C(u)\ge\delta\}\le k .      \tag{18}
$$
In (18) one may discard classes of limiting mass zero at each fixed depth. Then (1) holds with $\gamma=\Gamma(1/(8k))$. A fixed partition of at most $k$ classes satisfying the cut hypothesis in relative pair charts §4 is a special case. Alternatively (18) allows many classes if few are present at any given symbol on average.

Indeed integrate over the unweighted slots $xju,you$ with row agreement of class and cutoff, using denominator $n^3$. Their contribution to $\mathcal L_b$ is the density $(2+o(1))/(\rho b_C(u))$. Over all such slots the integral of $b_C(u)^{-2}$ equals exactly the mean number of retained classes per symbol since there are $n^2 b_C(u)^2$ slots at $(C,u)$. With the restriction $F(x,o)=0$ it is half that integral up to $o(1)$ by symmetry and the angle flip at the fixed depth and cutoff, after omitting negligible classes. The unweighted mass also satisfying $L(j,o)=0$ is at most $\rho^2p/8+o(1)$ by pair charts (2)–(3). Hence Cauchy gives
$$
 \limsup_b\limsup_n
    \Pr_{\mathcal L_b}[F(x,o)=0,\ L(j,o)=0]\le\sqrt{kp}/2.            \tag{19}
$$
Here the omitted small-$p_C$ part has probability $O(\delta/\rho_\infty)$ by the first-cell law. The negative orientation has probability $1/2+o(1)$ in the same iterated sense. Combining (17) and (19) requires $1\le(2\sqrt2+\sqrt{k})\sqrt p$. At $e=1/(8k)$ this contradicts $(2\sqrt2+\sqrt{k})^2<16k-1$ for every $k\ge1$. The argument extends through subsequences whenever the approximations and (18) are available on every contrary subsequence. It leaves unrestricted diffuse row factors open.

## 7. Boundaries

The condition on $G_S$ is automatic for $S=Y$ by the host cut of $G$. No such inference is made on smaller squares. A separate chart search in [C++](search_path_probes.cpp) and [Python](search_path_probes.py) allowed the extra tests $H(o,P_i c)$ and $F(T_j Q,o)$ among others. In the tested menu it recovered a schedule with the three initial marks, but did not replace any one of them with the other two fixed. The search uses only sufficient syntactic tests and is not an impossibility proof. It is not used in (1). The unresolved question for these estimates is whether one can take an absolute directed tolerance on every label square. A different question is whether every dense graph of labels has positive unsigned reversal mass.

[DATA] [Finite checks](check_probe_gains.py), seed 1157390. Rational lower exponents $6.5190\cdot10^{-18}$, $3.7772\cdot10^{-18}$ and $5.1086\cdot10^{-5}$ (rounded down) exceeded the three targets. The logarithm tests use a positive Taylor lower bound on the exponential and an upper geometric remainder for the negative log. The checks include 20,100 uncertainty inequalities, all 11,664 parity assignments with no double positives, 160 signed weighted cycle matrices, 27,183 ordered pairs of slots on 110 partial squares, 7,519 and 9,883 projection checks, 880 class weight and 880 fresh matching tests, and 1,000 integer support margins. The finite computations keep the relevant angular errors. They do not prove the cut limits, the power argument, or existence of a half-regime host.

