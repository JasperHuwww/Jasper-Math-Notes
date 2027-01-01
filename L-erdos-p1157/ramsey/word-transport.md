# Predicting a long matching word from a different axis

[PROOF, provisional, priority independent review] We combine the directed entropy estimate of [letter entropy (4)](../letter-entropy.md) with the cross-axis signs of [page blocks §§1–3](page-blocks.md). A vanishing *fraction* of corrupted answers is enough here. Agreement on the whole word would be too expensive at the lengths we use.

## 1. Statement

Use the raw page matrices $A_X,A_Y,A_Z$ on the three parts, scaled as in [shared pin §1](shared-pin.md), with
$$
     m_X=\sum A_X/n,\qquad P_X=A_X/(n m_X),\qquad
     r_X=\operatorname{tr} A_X^2,\qquad I_X=I_{P_X}(x;s)
$$
in bits. The sum in $m_X$ is over all entries. Write $S_0(Z)=\mathbb E_D S(\lambda_D)$ for the raw one-shift success in the $Z$ direction and $w_Z=\mathbb E_z|d_z-1/2|$ for the mean absolute degree error there. Assume
$$
             v=\Delta+S_0+S_1=o(1),\qquad u=S_2+S_*=o(1).
$$
The conclusions in §§1–3 use neither a bound on actual four-sets nor the seven-slot success. For **any two different axes** $Z,X$,
$$
  \boxed{\quad I_X\to\infty,\qquad
     \liminf I_X\big(S_0(Z)+w_Z/2\big)\ \ge\ 1/1024 .\quad}        \tag{1}
$$
In particular at $w_Z I_X=o(1)$ this is the coefficient for $S_0(Z)$ alone. Here $I_X\le\log_2(r_X/m_X^2)$ by Jensen against uniform product measure, and $m_X\to1/256$ by [page blocks §3](page-blocks.md). The entropy bound of [letter entropy §6](../letter-entropy.md) used the log of the ordinary cube statistic $K$. Our capacity in (1) can be on a **different part**, and is measured before either label of the tested matching is read. We only claim this transfer when relative signs are predictable.

## 2. A prediction lemma on one table

Use any probability $p$ on $Z$. Define
$$
 \begin{split}
   d_p&=\sum_z p_z d_z,\quad s=S(p),\\
   e&=\frac1n\sum_{(x,y,z)\in T,a}p_zp_a1_{\{G(x,a)=H(y,a)\}} .
 \end{split}
$$
Draw a library $\mathcal L$ of $k$ iid letters from $p$. Read $R_X(x)$ with bits $G(x,a)$ and $R_Y(y)$ with bits $1-H(y,a)$. All entropies of these words below are conditional on the library, i.e. averaged over its realization. Denote by $H_0$ the entropy when choosing a uniform input on $X\sqcup Y$, and by $H_X,H_Y$ those for separate uniform inputs. The directed prefix bound [letter entropy (4)](../letter-entropy.md) and Jensen give, for $d_p>0$,
$$
       H_0 \ge 2d_p\sum_{j=0}^{k-1}(1-e/d_p)^j-\sqrt{2k\ln2}.
                                                                    \tag{2}
$$
In that bound an edge is sampled with mass $p_z/(n d_p)$, and its conditional disagreement probability has mean $e/d_p$. Repeated letters are included, so $e>0$ when $d_p>0$.

Along $d_p\to1/2,\ e\to0$, we have $s\le e$ and both marginals of this actual edge law tend to uniform in total variation. Indeed the squared norms of the two centered degree profiles sum to $2s-e-(d_p-1/2)$ by [letter pin (3)](../letter-pin.md). Each marginal density is the corresponding profile before centering divided by $d_p$. At coupled endpoints in the edge law the expected fraction of different bits is $e/d_p$. The matching response convention matters for this assertion. The entropy of the vector of differences is at most $k h_2(e/d_p)$ by subadditivity and concavity. Thus
$$
              H_X,H_Y\ \ge H_0-1-o(k)
                                                                    \tag{3}
$$
on any sequence with $k\to\infty$. To see this explicitly, changing an input by coupling error $\beta$ costs at most $h_2(\beta)+k\beta$ in either direction. The two endpoint entropies differ by at most $k h_2(e/d_p)$ before that change. Finally $H_0\le 1+(H_X+H_Y)/2$.

Now take a pair law $P$ on $X\times X$, independent of the library, whose first marginal tends to uniform in total variation. Suppose
$$
        \alpha=\Pr_{(x,t)\sim P,\ a,b\sim p}
             [g(x,a)g(t,a)g(x,b)g(t,b)=-1]=o(1),
                      \qquad g=2G-1 ,
$$
where $a,b$ are independent. If the probability of a disagreement at one letter conditional on $x,t$ is $l$, its two-letter error is $2l(1-l)\ge\min(l,1-l)$. Transmit one bit telling whether to complement $R_X(t)$, then the remaining corrections. The entropy conditional on $t$ and the library is at most $1+k h_2(\alpha)$ for small $\alpha$. Since the first marginal tends to uniform, data processing gives
$$
        H_X\le I_P(x;t)+1+k h_2(\alpha)+o(k).
$$
Combine this with (2)–(3), put $k=\lceil C/e\rceil$ for fixed $C>0$, multiply by $e$, and then let $C$ increase. We get
$$
             \liminf e I_P(x;t)\ \ge\ 1/2 .                       \tag{4}
$$
The same result holds for predicting the $X$ word by any second variable with the stipulated two-letter relative error, including a $Y$ input. It does not require the pair to carry an actual edge. The library must be independent of the pair under the conditioning used. No estimate here uses a union bound over the $k$ separate disagreements.

## 3. Averaging the key

Let $D$ be a uniform page key on $Z$, with mass $b_D$ and $p=\lambda_D/b_D$ on positive masses. By the inputs in [page blocks (1)](page-blocks.md), $b_D\to1/16$ in probability. On keys with $b_D\ge1/32$ we have $d_p\to1/2$ and $e\to0$ in probability by the single marginal bound, $w_Z=o(1)$, $S_0(Z)=o(1)$ and the signed identity. For $P=P_X$, the expected two-letter error weighted by $b_D^2$ is $\eta(A_X,A_Z)/m_X=o(1)$ by [transported overlap §2](../transported-overlap.md). Its first marginal tends to uniform by [page blocks §3](page-blocks.md). Hence (4) applies uniformly outside a vanishing fraction of keys, by selecting slowly decreasing tolerances and using a countersequence if necessary. This already forces $I_X\to\infty$. Since $b_D\le 1$, the mean of $b_D^2$ on the retained keys tends to $1/256$. Finally,
$$
  \mathbb E b_D^2 e\le 2 S_0(Z)+
        \mathbb E b_D\sum_z\lambda_D(z)(1/2-d_z)_+
              \le 2 S_0(Z)+ w_Z .
$$
This proves (1). The coefficient also holds with the actual weighted negative correction in this display in place of $w_Z$. For the qualitative conclusion $(S_0(Z)+w_Z)\log(2+r_X)\gg1$, no rate of decay for the other errors is needed.

## 4. Quantiles and restricted predictions

The proof of (4) has a useful version for a probability law $Q$ whose first marginal is at most $1/(\tau n)$ pointwise for a fixed $0<\tau\le1$. Require the same independence of the library, $d_p\to1/2,\ e\to0$, and two-letter relative error $o(1)$ on $Q$. Then
$$
     \liminf e I_Q\ \ge\
       \Gamma(\tau):=\frac{\tau+(1-\tau)\ln(1-\tau)}{2\tau}
                       \ \ge\ \tau/4 .                            \tag{5}
$$
Use the continuous value at one. Indeed uniform input is a mixture of the first marginal with weight $\tau$ and another law. Thus
$$
          H_X\le1+\tau(I_Q+1+o(k))+(1-\tau)k .
$$
For $k=\lceil C/e\rceil$, (2)–(3) give numerator $(1-\exp(-2C))/2-(1-\tau)C$ after multiplying by $e$. Optimize at $2C=-\ln(1-\tau)$ or pass to infinity at one. The final inequality follows by expanding the logarithm or integrating $-\ln(1-t)\ge t$.

For example, under §§1–3 let $0<\tau<1$ and let $M_n$ be any upper threshold such that $nA_X(x,t)\le M_n$ on at least $\tau$ of the probability law $P_X$. Then
$$
    \liminf\ (2S_0(Z)+w_Z)\log_2(2+M_n)\ \ge\ \Gamma(\tau)/256 .  \tag{6}
$$
Discard rows whose marginal density in $P_X$ exceeds $1+o(1)$, with tolerances chosen so the lost mass is $o(1)$. Normalize the restriction to the remaining low entries. Its first marginal satisfies the hypothesis at any fixed $\tau'<\tau$, and its point mass is at most $O_\tau(M_n/n^2)$. Thus $I_Q\le\log_2(2+M_n)+O_\tau(1)$. The average of the two-letter error is still $o(1)$ by domination, so the proof in §3 gives (6) by letting $\tau'\uparrow\tau$. In particular the lower information in (1) cannot come solely from an exceptional small set of heavy pairs.

## 5. Low information gives the other sign law

Now assume only $S_0+w+\Delta=o(1)$ instead of small $v,u$. In fact $w=o(1)$ follows from the qualitative part of [transported degree §3](../transported-degree.md) with $S_0+\Delta=o(1)$. We still have the key mass, one-letter marginal and cut limits by [letter pages §3](../letter-pages.md). Take axes $X,Y$ and use $Y$ as query labels with input $X$. If
$$
              (S_0(Y)+w_Y)(1+I_X)=o(1),                           \tag{7}
$$
then the sign matrix $f=2F-1$ on independent $X,Y$ page keys $D,E$ satisfies
$$
 \mathbb E_{D,E}\sum_{x,s,y,t}
     \lambda_D(x)\lambda_D(s)\lambda_E(y)\lambda_E(t)
                   f(x,y)f(s,y)f(x,t)f(s,t)=o(1).                 \tag{8}
$$
The summand after averaging draws at given keys is a nonnegative box fourth power. Thus in the pair of keys the shadow tends to density one half in cut norm in mean, including tests chosen after seeing **both** keys. Equation (8) says that the raw negative mass is $(m_Xm_Y)/2+o(1)$. This contrasts with the predictable regime of (1). Neither branch is claimed to cover every value of the information.

Here is a proof. For a law $p$ on $Y$ as in §2 let $l(x,t)$ be the chance of a mismatch between the responses at $x,t$ to a random matching letter, and $P=P_X$. Along any sequence with $d_p\to1/2$ and $e(1+I_X)\to0$, choose $k$ so $1+I_X=o(k)$ and $ke=o(1)$. Equations (2)–(3) give $H_X=k-o(k)$. Given $t$ one can transmit the response at $x$ for entropy cost at most $1+k h_2(\mathbb E_P\min(l,1-l))$ by the complement correction. The first marginal of $P_X$ still tends to uniform. Hence $\mathbb E_P|1-2l|\to0$ and so $\mathbb E_P(1-2l)^2\to0$. Use $p=\lambda_E/b_E$ on the $Y$ keys with $b_E\ge1/32$. The premises hold in probability by (7), Markov and $\mathbb E b_E^2 e\le 2S_0(Y)+w_Y$. Multiplying the last squared correlation by $m_X b_E^2$ and averaging is exactly (8). Two applications of Cauchy bound every absolute bilinear test against factors of magnitude at most one by the fourth root of that key pair's box expression. This proves the claimed uniformity.

## 6. Applications to fifteen and seventeen slots

Under §5 including (7), keep the $X$ key as the one giving a punctured cube and the $Y$ key as the one providing its shift. Let $S_*(X,Y)$ be the raw success in [transported overlap §1](../transported-overlap.md) in that ordering. Then
$$
         S_*(X,Y)=2^{-18}+o(1),\qquad
         p_{17}^{\rm all}(X,Y)=2^{-20}+o(1).                      \tag{9}
$$
Both include actual targets. They also hold for missing targets if $r_Y=o(n)$ for the first and $\sqrt{r_Xr_Y}=o(n)$ for the second.

For the first, $D,E$ denote the independent keys, $y$ has raw law $\lambda_E$ and $z=P_D y$ when defined. The two remaining free draws $s,t$ have laws $\lambda_D,\lambda_E$. In
$$
            F(s,t)G(s,z)H(t,z)
$$
replace $F$ by $1/2$ at cost $o(1)$ using (8), since for each $D,E,y$ the other two factors are separate tests. The average of $G(s,z)$ on its raw law may be replaced by $b_D/2$ with $o(1)$ error by the signed degree estimate at $D$ and the marginal domination of $z$ by uniform at fixed $D$ after integrating $E,y$. Likewise replace the $H$ average by $b_E/2$ since for fixed $E$ the final matching letter of $D$ is fresh and gives a marginal dominated by uniform. Both signed degree errors use the original averages before these restrictions. The two masses tend to $1/16$, and
$$
 \mathbb E_{D,E}\sum_y\lambda_E(y)1_{\{P_D y\ {\rm defined}\}}
                       =1/(16\cdot8)+o(1)
$$
by the one-letter marginal limit and three-step shadow path count. This gives $2^{-18}$ without any $S_2$ estimate. Closing at an actual target costs $r_Y/n$ by [transported overlap §5](../transported-overlap.md). The projection squared sum is at most $r_Y/n^3$ there by using $\|A_Y\|_F$ in place of $\sqrt K$. Thus when $r_Y=o(n)$ one obtains $\gg n^3/r_Y$ distinct missing three-owner targets with $\gg n^6$ ordered length-fifteen assignments each. Indeed a specified ordered assignment has weight $n^{-9}$, so deleting targets below a small constant times $n^6$ costs at most that constant. This last assertion permits repeated vertices within the diagram.

For the second, the two substitutions in [page blocks (6)](page-blocks.md) hold using just $S_0+w=o(1)$. They leave the four factors
$$
                F(x,y)(1-F(s,y))(1-F(x,t))F(s,t)
$$
on the four independent page draws at the two keys. Replace each by $1/2$ in turn by the cut conclusion of (8), fixing the two inputs outside the edge being replaced. The product mass tends to $2^{-16}$, which gives the second constant. The same proof allows an arbitrary bounded test of the base $(x,y)$ provided $F(x,y)$ itself is kept to the end. Consequently the rooted count in [page blocks (8)](page-blocks.md) has constant $2^{-19}$ here, under the stated actual-target bound. That bound is the trace estimate of page blocks §3.

In particular, when the indicated actual-target and degree errors are small, a vanishing mass at fifteen in this orientation already forces $(S_0(Y)+w_Y)(1+I_X)$ bounded away from zero. The opposite limit $2^{-19}$ at seventeen in page blocks §3 used almost perfect relative agreement. Here the agreement rate of two independent output pairs tends to one half.

## 7. A simultaneous partition for actual edges and punctures

Return to $v+u=o(1)$ and put $\rho=\sqrt v+u$. We use the two operators $L_z^\pm$ of [transported spectrum (1)](../transported-spectrum.md) on $X\sqcup Y$. Their forms sum the same-part Dirichlet forms for $A_X,A_Y$, the ordinary cross-part Dirichlet form for $P_z(x,y)=G_7(x,y,z)/n^3$ and the matching term
$\sum T(x,y,z)(b_x\mp b_y)^2$. Write $S_7$ for the raw seven-slot test there. For fixed $0<\epsilon<1$ and any prescribed integer
$$
                  2\le k\le c_\epsilon/\rho
$$
the following holds on at least $(1-\epsilon)n$ labels $z$ for sufficiently small $\rho$, with constants independent of $k$.

* On the original vertices there is a partition common to both operators into $2^{k-1}$ possibly empty cells. On each part the cell masses have total variation distance at most $1/32$ from uniform over the cells. The total weight of edges crossing cells in the four unsigned terms is $O_\epsilon(k\rho)n$. All matching and punctured weights use **the actual $z$**.
* There are $\gg 2^k$ eigenvalues of $L_z^+$ at most $C_\epsilon k\rho$. No smallness of $S_7$ is required. There are also $\gg 2^k$ eigenvalues of $L_z^-$ at most $C_\epsilon(k\rho+S_7)$. The two test subspaces have bases on the same disjoint sets, with a single sign function multiplying one basis to give the other.

Thus for a fixed sufficiently small positive spectral threshold the positive multiplicity is at least $\exp(c'_\epsilon/\rho)$, with dependence on the threshold understood. The negative assertion at such a threshold requires a correspondingly small $S_7$. This is a threshold-dependent estimate. At threshold of order $\rho$ the $c_\epsilon/v$ bound in the cited note can be better.

**Proof.** Take a uniform $Z$ key $D$ of mass at least $1/32$ (put zero weight on the others for now) and choose $z,a_1,\ldots,a_k$ independently from $p_D=\lambda_D/b_D$. Give $x$ its vector $(g(x,a_j))_j$, and $y$ its vector $(h(y,a_j))_j$. Identify each vector with its negative to define the cells. The same partition results if all bits on $Y$ are complemented. Write $e_D=S(p_D)+(1/2-d_{p_D})_+$. In the restricted expectation $\mathbb E e_D\ll v$ by the degree bound and the raw marginal. Thus by [signature slices (1)](signature-slices.md) the two total variation errors have sum of expectations $O(k^2v+\sqrt{kv})$.

The following charges concern the unnormalized forms divided by $n$. All pairs of different draws from $p_D$ can be compared to raw pairs at cost at most $32^2$, even with a test depending on both letters. For an $A_X$ transition, differing cells require a change of some $g(x,a_1)g(x,a_j)$, costing $O(k\eta(A_X,A_Z))=O(k\rho)$ in mean. Similarly for $A_Y$. An actual $z$ edge has opposite signs at each $a_j$ except for mean mass $O(v)$ per coordinate. A puncture at $z$ satisfies
$$
               g(x,a_j)h(y,a_j)=-f(x,y)
$$
outside mass $O(\sqrt v+S_*)$ per coordinate by the shifted test [transported overlap §2](../transported-overlap.md) in the appropriate rotation. The common right side, whether positive or negative, gives equality of the two cells. Summing proves the mean crossing estimate. In particular it uses no requirement at the unshifted puncture.

For the negative operator define the common sign function
$$
        \sigma(x)=g(x,z)g(x,a_1),\qquad \sigma(y)=h(y,z)h(y,a_1).
$$
The mean of its negative-operator energy divided by $n$ is $O(\rho+S_7)$ by [transported spectrum §2](../transported-spectrum.md). The single $S_7$ payment here is sufficient for the whole partition. Markov's inequality and the choice of $c_\epsilon$ give all required estimates at once except on joint probability at most $\epsilon/2$. Integrating the good-key draws of $z$ gives a subprobability within $o(1)$ of uniform, by the page marginal and key mass limits (compare $p_D$ to $16\lambda_D$). Thus the requisite simultaneous choices exist at each of at least $(1-\epsilon)n$ physical labels.

For clarity let $m=2^{k-1}$. On each side at most $m/16$ cells have size below $n/(2m)$. For the positive operator sum the energies of the cell indicators. Each crossing edge pays twice and all other edges pay zero, using undirected weights in the forms. For the negative operator use the indicators times $\sigma$. Each crossing again costs twice, and on internal edges the total is bounded by the energy of $\sigma$. Hence after discarding a further small fixed fraction of cells, the remaining $\gg m$ common cells have size at least $n/m$ in the union and the two individual Rayleigh quotients are respectively $O_\epsilon(k\rho)$ and $O_\epsilon(k\rho+S_7)$. For any linear combination the quotient is bounded by twice the largest individual bound: on crossing edges use $(a\pm b)^2\le2(a^2+b^2)$ and on internal edges only one coefficient occurs. The two min-max claims follow.

## 8. Several fixed physical labels in the same partition

More generally sample any prescribed $h$ labels independently at $D$ before drawing the $k$ auxiliary labels, with $h$ even allowed to grow. Use the same forms with the two cross-part terms averaged over these $h$ labels. The positive estimate in §7 holds with the same constants on a fraction at least $1-\epsilon$ of the sampled lists under this conditional-key law: each averaged crossing term has the same expectation as before. One can also just average over the entire key law $p_D$ for a fraction at least $1-\epsilon$ of keys. The partition need not distinguish different physical letters with the same word. In this version the positive estimate controls the averaged edge mass, with no assertion for a prescribed exceptional member.

For the within-matching consequence apply this construction to the actual entries $(x,y,z)$ of §7. Assign them the cell of $x$. Two entries succeeding one another under $A_X$ restricted to that matching have the same cell except on total weight $O_\epsilon(k\rho)n$. For the $A_Y$ restriction the same follows by charging the two real edges that change cell, using the row and column sums. The argument works for each successive step of a prescribed path in the two restrictions, giving loss $O_\epsilon(l k\rho)n$ at length $l$ without any independence on the matching. It need not survive renormalization on rare paths.

## 9. Powers before the information test

There is a stationary-walk version of (1). For $A=A_X$ put $d_i^A=\sum_j A(i,j)$, $D_A=\operatorname{diag}(d_i^A)$, $R_A=D_A^{-1/2}A D_A^{-1/2}$, with zeros on isolated vertices. The transition $D_A^{-1}A$ has stationary law $\pi_i=d_i^A/(n m_X)$ and stationary one-step pair $P_X$. For any positive integer $l$, let $P_X^{[l]}$ denote the actual joint law of the two ends of the stationary $l$-step walk. Suppose
$$
                     l\,\eta(A_X,A_Z)=o(1).
$$
Under the hypotheses of (1) the same conclusion holds with $I_X$ replaced by $I(P_X^{[l]})$, and hence
$$
  \liminf (S_0(Z)+w_Z/2)\log_2\operatorname{tr}R_A^{2l}
                           \ \ge\ 1/1024 .                         \tag{10}
$$
Indeed at two fixed library letters the sign products telescope on every walk. The two-letter relative error of its ends is at most the sum of step errors. Every step has the original pair law, so averaging over keys still gives a vanishing bound. The first marginal remains unchanged. For the last inequality use Jensen relative to the stationary product. The ratio's second moment under that product is precisely the squared Frobenius norm of $R_A^l$, by detailed balance. This is a restriction on a **power** with the actual degrees, not the $l$th power of a one-step bound. No uniformity of entry masses along conditioned paths is required.

For example, (10) is still effective when only a small fraction of the one-step squared norm persists under many steps. On the other hand a high trace can receive contributions from numerous low eigenvalues. The small-eigenvalue spaces in §7 follow by a separate argument.

## 10. Checks

[DATA] [Local checker](check_word_transport.py) ran on 544 tables and 1,632 axis orientations. It tested the box reshaping, shifted puncture return and projection by integer counts. Totals with repetitions included 576,921,311 closed records and 60,952,835 missing successes. There were 4,734 numerical entropy comparisons and 4,896 path error comparisons. These do not certify the asymptotic statements.
