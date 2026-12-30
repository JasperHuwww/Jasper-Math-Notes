# A gap above every fixed power of the logarithm

**Later result.** [Weighted descent (2)](weighted-descent.md) removes the lower multiplicity cutoff under two active tests. Its scale is $\log(n/R)$. Section 2 below is an input to that argument.

**Update.** [Fresh flip](fresh-flip.md) now rules out the joint hypotheses $K_3^Y=o(1)$ and $N=O(n^2)$ at half density. The conditional arguments below are retained for their methods. Statements at arbitrary density or with weaker count hypotheses have separate scope.

[PROOF, provisional hand proof for audit] This note concerns the number of representations of an outer triple by loose triangles. The small-rank obstruction in §2 works for any dense partial Latin square. The application uses the half regime and a vanishing three-step statistic. It does not depend on [filtered descent](filtered-descent.md) or on the marked-pivot result.

## 1. Statements

Use the half regime with $N=o(n^3)$ four-edge sets on at most seven points and $K_3^Y=o(1)$. Choose uniformly a triangle with missing outer pairs
$$
             (a,s,t),\quad(r,b,t),\quad(r,s,c).
$$
Let $m=m(a,b,c)$ be the total number of representations of its outer triple. Write $R=1+N/n^2$. For **every** fixed $C>0$,
$$
      \lim_{T\to\infty}\limsup_n
           \Pr_\tau(TR\le m\le(\log n)^C)=0.                       \tag{1}
$$
In particular, when $N=O(n^2)$,
$$
           \frac{m}{(\log n)^C}\ \longrightarrow\ \infty
                        \quad\text{in triangle probability}.       \tag{2}
$$
Indeed $m\to\infty$ in probability by [three reversals §3](three-reversals.md), so for each fixed $T$ the lower end of (1) costs $o(1)$. Apply (1) at a slightly larger exponent for the ratio in (2). The same implication holds whenever $m/R\to\infty$ in probability.

The law weights each outer triple by its multiplicity. For example (2) implies that for every fixed $C$ there are $\Omega(n^3(\log n)^C)$ ordered pairs of different representations of the same outer triple, by summing $m(m-1)$. It does not give a lower bound at a uniformly sampled triple of holes.

## 2. A small-rank obstruction on real cells

Let $F$ be the $XY$ indicator of an arbitrary partial Latin square with $N=o(n^3)$. Set $v_n=n/(1+N/n^2)\to\infty$. Suppose $0\le D\le1$ has $\mathbb E D(1-F)=o(1)$ and admits approximants of rank $o(\log v_n)$ at normalized $L^2$ error $o(1)$. Then
$$
                              \mathbb E D=o(1).                   \tag{3}
$$
There is no cut hypothesis here. The proof uses the common-input estimate in [overlay moments §5](ramsey/overlay-moments.md).

Otherwise on a subsequence $\mathbb E D\ge\delta>0$. A fixed positive fraction of rows $x$ have mean at least $\delta/2$, approximation errors uniformly $o(1)$ in normalized row norm and uniform leakage $\mathbb E_y D(x,y)(1-F(x,y))=o(1)$. Their approximating rows lie in a ball of radius two in dimension $r=o(\log v_n)$. For any fixed $\eta>0$ cover them by at most $(1+4/\eta)^r=v_n^{o(1)}$ balls of radius $\eta$, by comparing volumes of disjoint balls of radius $\eta/2$. Group the retained rows by one covering ball each. In each nonempty group choose a representative $x_0$ and put
$$
             J=\{y:D(x_0,y)\ge\delta/4\},\qquad d=|J|/n\ge\delta/4.
$$
Every retained row $x$ of the group misses at most $(8\eta/\delta+o(1))n$ elements of $J$ in its actual $F$-neighbourhood. Indeed $\|D^x-D^{x_0}\|_1\le 2\eta+o(1)$ and $D^x$ has small leakage.

Draw a group proportional to its size and then two independent rows inside it. Treat the row matchings from $Z$ to $Y$ as maps and restrict outputs to $J$. Their mean normalized size in the group is $u\ge d-8\eta/\delta-o(1)$. The expected fraction of common inputs is at least $u^2$. At any common input with at least one missing cross, at least one output lies in $J$ but is missed by the other row. Injectivity bounds the expected fraction of these inputs by $2(d-u)$. Charge all repetitions and all common inputs with two positive crosses on distinct rows to an error. For any fixed $\eta$ the mean error tends to zero as follows.

Discard groups of size below $L_n=R\sqrt{v_n}$. They have total probability at most $O_\delta(v_n^{o(1)}L_n/n)=o(1)$. For the others the two row atoms are at most $O_\delta(1/(n L_n))$ jointly and repetitions cost at most $1/L_n$. The sum of both-positive counts over distinct row pairs is $O(N)$ by the actual angle count. Thus the normalized cost is $O_\delta(N/(n^2 L_n))=o(1)$. This gives
$$
                    \mathbb E u^2\le 2\mathbb E(d-u)+o(1),
$$
contradicting $d\ge\delta/4$ for a sufficiently small fixed $\eta$. This proves (3). In particular no positive mass is needed on any prescribed shape of real cells. Every bounded nonnegative weight concentrated there and of positive mean requires at least logarithmic rank at vanishing error.

At half density the conclusion also holds for a weight concentrated on **missing** cells. Apply $A$ of [rotation weights §1](rotation-weights.md). Mean is multiplied by $1/4$ up to $o(1)$, leakage to missing cells tends to zero by the angle flip, and rank $o(\log v_n)$ approximability is preserved. For this last point, truncate the averaged approximations of rank $r$ at $\lceil\sqrt{(r+1)\log v_n}\rceil$ directions. The normalized nuclear norm before truncation is $O(\sqrt{r+1})$, giving vanishing tail error.

## 3. Small multiplicity gives a small-rank minorant

Suppose (1) fails. Along a subsequence take $T_n\to\infty$ such that a family $\mathcal T$ of $\Omega(n^3)$ triangles satisfies
$$
            T_n R\le m\le M,\qquad M=\lceil(\log n)^C\rceil.      \tag{4}
$$
In particular $R=o(M)$ on this subsequence and $\log v_n\sim\log n$. Use $B_\omega=\{p\in A_b:g(p,c)\ne g(a,P_b p)\}$ as in [variable tests](variable-tests.md). Three details of its proof are spelled out to allow the extra configurations and to change the rank scale.

**First**, (1) of that note holds in normalized mean over $\mathcal T$ and (4) there holds for any law on this family with atoms $O(n^{-3})$. To see this keep all representations of the outer triples in (4), a condition on the outer triple alone. The comparison errors have total $o(n^4)$ by [reverse words (6)](reverse-words.md). The uniform cut estimate before deleting discrepancies in [variable tests §2](variable-tests.md) only uses the bound of one occurrence per $a,b,s$. In resampling two labels at the same outer triple the normalized error is now $O(R/(T_n R))=o(1)$ since $m\ge T_n R$. All other steps are unchanged.

**Second**, the total number of discrepancy records on $\mathcal T$ is $\Omega(n^4)$. Indeed $MR/n=o(1)$, so [activation cap (1)](ramsey/activation-cap.md) puts
$$
                Q=\frac2n\sum_{p\in A_b}g(p,c)g(a,P_b p)
                            \le 7/9+o(1)
$$
outside vanishing triangle mass there. The degree estimate gives $|B_\omega|/n=(1-Q)/4+o(1)$ in mean. Alternatively the localized activation argument of [simultaneous weights §4](ramsey/simultaneous-weights.md) works with the same error $O(MR/n)$.

**Third**, [variable tests (5)](variable-tests.md) holds on this family for tests with $\|L_b/n\|_{\rm op}\le M^{-\alpha}$ for any fixed $\alpha>0$. In the proof the selected $s$ law at each hole has bounded density relative to uniform, hence the centring error is $O(M^{-\alpha})$. For projections of rank $l=\lfloor M^\alpha\rfloor$ at the output $c$, the mean squared projected norm of the first unit-ball vector is $O(l M^{-2\alpha})=o(1)$ using the atoms on $b,s,c$. To run [tensor descent §§3–5](tensor-descent.md), the initial coefficient budget in (6) of that note can be taken to be $k_0=\lceil M^2\rceil$ although there may be $n$ symbols. Indeed in the selected law write $p_H(c)$ for the conditional output law at $H=(a,b)$ and $\pi(c)$ for its marginal. One has $p_H(c)\le C_\xi M/n$ by (4) and the dense lists. The coefficients $L(H,c)=p_H(c)/\pi(c)$ on the support of $\pi$ represent any conditional mean exactly with
$$
          \mathbb E_H\sum_c \pi(c)L(H,c)^2
            \le (C_\xi M/n)\sum_{c:\pi(c)>0}
                          \mathbb E_H p_H(c)/\pi(c)\le C_\xi M.
$$
The budget $k_0$ absorbs the fixed selection constant for all sufficiently large $n$. Thus the number of reductions $k\mapsto\lceil k/\sqrt l\rceil$ is bounded in terms of $\alpha$ alone. The small fixed failure probability can still be chosen before selecting the lists. This proves the claimed change of scale.

Apply [variable tests §5.1](variable-tests.md) now with target the entire array of discrepancies restricted to $\mathcal T$, of mass bounded below by the second step. It gives weights
$$
        0\le T_b(p,s)\le n^{-1}\#\{\tau\in\mathcal T:
                         b,s\text{ specified},\ p\in B_\omega\}
$$
of positive mean bounded away from zero, vanishing on $F(p,s)=1$, approximable in normalized mean square by rank $M^{o(1)}$ per $b$. For clarity, at any fixed mean square norm bound $C_0$ for the dual test, the approximation error is at most $1/\sqrt{C_0}$ using rank at most $C_0^2 M^{2\alpha}$. The positive mass bound is independent of $C_0,\alpha$. Let $C_0$ increase and $\alpha$ decrease sufficiently slowly. The omission of the negligible comparison errors is justified by Cauchy–Schwarz exactly as in that proof.

Average in $b$ using the nuclear norm estimate in [variable tests §6](variable-tests.md), this time truncating at the per-block rank times $\lceil\log M\rceil$. The averaged weight has positive mean and is concentrated on the missing cells. Its approximating rank is $M^{o(1)}=(\log n)^{o(1)}=o(\log v_n)$. This contradicts §2, proving (1).

## 4. Scope

For $N=O(n^2)$, the combination with [unweighted shadows](unweighted-shadows.md) puts the rank required for vanishing-error approximation of either incident sign between $\Omega(\log n)$ and $n^{o(1)}$. The upper bound has no prescribed subpolynomial rate. The lower bound (2) is on $m$, not on the number of four-edge configurations. Both bounds are conditional on the short reversal hypothesis.


## 5. Even a one-sided sign test needs logarithmic rank

In §2 one may replace the mean-square hypothesis by the following one. Let $D$ itself be the indicator of the positive entries of a real matrix of rank $r=o(\log v_n)$. There is no bound on its nonzero margins. Then $\mathbb E D(1-F)=o(1)$ still implies (3). Equivalently a rank this small cannot have its positive entries identify a positive density of actual cells with only $o(n^2)$ false positives, even if it is allowed to miss an arbitrary proportion of the other actual cells.

In fact for each fixed $\eta>0$ the rows of $D$ have a cover in normalized Hamming distance $\eta$ of size $v_n^{o(1)}$. If there are at least $m_0=\lfloor v_n^\rho\rfloor$ mutually separated rows for some fixed $\rho>0$, sample $l=\lceil 3\log(m_0)/\eta\rceil$ independent columns. The expected number of coinciding pairs among these $m_0$ row restrictions is less than one for large $n$. On any given sample the number of patterns is at most $\sum_{j=0}^r\binom lj$. Indeed they are signs of scalar products with $l$ fixed vectors in dimension $r$. On any $r+1$ positions choose a nonzero linear dependence with a positive coefficient. Demanding positive values at positive coefficients and nonpositive values at the others is impossible. The pattern bound follows by induction on $l$ since restrictions realizing both last bits cannot realize all patterns on any $r$ earlier positions. The sum is at most $(el/r)^r$ for $1\le r\le l$, by weighting the binomial expansion at $r/l$. This is $\exp(o(l))$ since $r/l\to0$, a contradiction. Take a maximal separated family. In the proof of §2 this cover now gives a representative with $D$-distance at most $2\eta$, so exactly the same common-input count applies.

## 6. A bound on the low-dimensional part of the spectrum

Continue at half density with $N=o(n^3)$, without assuming anything about $K_3^Y$. For each of the three signs $J=f,g,h$ let
$$
                  u_J=\sum_{i\le r_J}\sigma_i(J/n)^2
                  \qquad(r_J=o(\log v_n)).
$$
Then for every two different signs
$$
                          2u_J+u_{J'}\le1+o(1).                  \tag{11}
$$
In particular at most $1/2+o(1)$ of each squared mass, and at most $1+o(1)$ across all three, can occur on these scales.

For $f,h$ partition their common part $Y$ by approximating the projections of $f_s,h^s$ onto the leading singular spaces on the opposite sides. These are unit-ball vectors in dimensions $r_f,r_h$ in the uniform norms. Use product covers of radius $\eta$ for a fixed $\eta>0$. There are $v_n^{o(1)}$ parts. In each part take the actual sign means $\bar f,\bar h$ of its vectors, before projection. For a random part selected proportionally to size,
$$
            \mathbb E\|\bar f\|_2^2\ge u_f-4\eta^2,\qquad
            \mathbb E\|\bar h\|_2^2\ge u_h-4\eta^2 .
$$
This follows by subtracting within-part projection variances and using contraction of projection on the means.

Sample two independent labels in this part. The expected normalized numbers of common endpoints on the two sides are $(1+\mathbb E\|\bar f\|_2^2)/4+o(1)$ and $(1+\mathbb E\|\bar h\|_2^2)/4+o(1)$ by expansion and the marginal degree bounds. For two distinct labels with common counts $P,Q$, twice the first count plus the second is at most the sum of the two matching sizes plus the number of common second endpoints with both crosses positive. Indeed the $2P$ edges have a common first endpoint, and every common second endpoint needs an edge outside these unless both crosses are occupied. This is the overlay bound of [activation cap §4](ramsey/activation-cap.md) with its error retained. The mean normalized cost of repetitions and exceptional crosses is $o(1)$ by the group-size argument of §2. The mean sum of the sizes divided by $n$ tends to one. Thus $2u_f+u_h\le1+12\eta^2+o(1)$. Send $\eta$ to zero and permute the parts.

Combining with [unweighted shadows](unweighted-shadows.md) at $N=O(n^2)$ and $K_3^Y=o(1)$, **each** incident sign has squared mass at least $1/2-o(1)$ between any $o(\log n)$ cutoff and any fixed positive power of $n$. Together they have at least $4/3-o(1)$ in this range. This states a spectral restriction on the remaining case.


## 7. A finite count for arbitrary density

The sign test in §5 gives a direct criterion with no asymptotic assumptions. Suppose $0<\delta\le1$ and the positive entries of a real rank-$r$ matrix give the indicator $D$ with
$$
     \mathbb E D\ge\delta,\qquad
                  \mathbb E D(1-F)\le\delta^3/1024.
$$
For **any** partial Latin square,
$$
       12N+n^2\ \ge\
         \frac{\delta^4}{128}
               \left(\frac{\delta^2}{640e}\right)^{2r} n^3 .     \tag{12}
$$
In particular at bounded rank and fixed density this gives a cubic lower bound for sufficiently large $n$. An identical estimate applies to a threshold with nonzero constant after increasing the rank by one.

Retain rows of $D$ with density at least $\delta/2$ and with at most $\delta^2 n/64$ false positives each. At least $\delta n/4$ rows survive, since the low-density rows contribute at most $\delta/2$ to the mean and the second deletion costs at most $\delta n/16$ rows. Cover these rows by Hamming balls with centres among them and radius $\eta=\delta^2/128$. For a maximal separated set of size $m_0\ge2$ the proof in §5 gives a sample of size $l=\lceil 3\log(m_0)/\eta\rceil\le5\log(m_0)/\eta$ distinguishing the rows. If $r>l$ use $\log m_0<r\eta/3$. Otherwise $z=\log(m_0)/r$ satisfies $z\le\log(5ez/\eta)$ by the binomial bound, whence $z\le2\log(5e/\eta)$ by $\log z\le z/2$. Consequently $m_0\le(640e/\delta^2)^{2r}$ including the singleton case.

Group rows by a covering centre. In a group of size $q$ take $J$ to be the positive set of its centre, of density at least $\delta/2$. Each row misses at most $3\delta^2 n/128$ elements of $J$ in its actual matching. Restrict outputs to $J$ as in §2. Among ordered pairs of rows in this group the total count of common inputs with both opposite crosses occupied, here including repetitions, is at least
$$
        n q^2\big((\delta/2-3\delta^2/128)^2-6\delta^2/128\big)
                     \ge n q^2\delta^2/8 .
$$
Each repetition costs at most $n$ inputs. For distinct rows each such input gives an actual box. Its four edges admit at most twelve choices for the ordered pair at the common input, which determines the record. Sum over groups, charge repetitions by $n^2$, and use $\sum q^2\ge\delta^2 n^2/(16m_0)$. This proves (12).

