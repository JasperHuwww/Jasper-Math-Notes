# Observing both endpoints in succession

[PROOF, provisional hand proof for independent audit] This extends [noisy anchors §§2–5](../noisy-anchors.md). That argument replaced the coordinate signs of [partner rectangles](partner-rectangles.md) by weak observations of one endpoint with adaptive stopping. We make **two** successive observations of this kind, first at one endpoint and then at the other. The extra estimate needed is for the conditional probability of the first endpoint **given the other endpoint** after the first experiment. There is also a version with the weaker tail assumption of [wider scales](wider-scales.md).

## 1. Statement

Use the half regime, the triangle lists and $Q$ of [partner rectangles §1](partner-rectangles.md). Write $R=1+N/n^2=O(n^\nu)$ with $\nu\ge0$. Use parameters
$$
      0\le\psi<1/6,\qquad h_0=1/2+\psi,\qquad
      \mu=\max(2\psi,\nu),\qquad 0\le\nu<h_0 .
$$
Suppose one adjacent sign has uniformly integrable squared singular values at scale $n^{h_0}$, as in [wider scales (5)](wider-scales.md). One positive strip suffices. For $\tau\ge0$ put
$$
                    t=h_0-\tau,\qquad 2t>h_0+\mu .
$$
For each fixed $C>0$ the following holds, with only $o(n^3)$ occurrences above any fixed positive excess, using the multiplicity **in the chosen family**:
$$
 \boxed{\quad m_0\le Cn^{1-t}\quad\Longrightarrow\quad
     |Q|\le L+(1-L)\sqrt{\frac{\tau}{2h_0-3\tau-2\mu}}+o(1),
                      \qquad L=449/1000 .\quad}                  \tag{1}
$$
This upper comparison requires no centre condition. For $\psi=\nu=0$ the upper bound is strictly below $1/2$ at $\tau=1/120$. For $\psi=1/242,\nu=0$ it is also strictly below $1/2$ at $\tau=1/121$. See §6 for the different consequences.

## 2. Inputs and initial conditional probabilities

For either endpoint sign vector sampled with marginal atoms $O(1/n)$, with the pair of label and sample having atoms $O(1/n^2)$, its squared conditional mean norm on the actual matching is at most $L+o(1)$ in probability provided conditional atoms are $o(n^{-\mu})$ uniformly. Norms on this matching use its own probability measure and $|A_b|/n=1/2+o(1)$ uniformly. This is [noisy anchors §2 (3)](../noisy-anchors.md), with the following checks.

* The full norm uses the two activation tests, with the eight chords in that note, and only needs the conditional atom times $R$ to vanish.
* The transfer of the square to the matching uses the partner estimates of [wider scales §4](wider-scales.md) with $w=n^{h_0}$. These use [diffuse rows §§1,4,6](../diffuse-rows.md) and $R=O(w)$. The triple atom cost for conditional bound $u$ is $O(n^{2\psi}u)$ and vanishes. An estimate in expectation passes to one in probability by conditioning on any contrary set of data of fixed positive mass.
* It suffices to have the bound on conditional atoms after removing a subprobability of total mass $o(1)$. Discard data losing more than half their conditional mass, then renormalize on each remaining datum. Conditional means change by $o(1)$ in averaged norm, and both marginal bounds hold up to constant factors. In particular we may remove exceptional pairs of **hidden** endpoints when checking a conditional atom estimate. The observation process itself is not run under a pruned law.

Assume $\lambda Q\ge q>L$ on positive mass at the given multiplicities for some sign $\lambda$ and $q<1$. Apply [noisy anchors §3](../noisy-anchors.md) with the support bound $O(n^{h_0})$ instead of $O(\sqrt n)$. The row partner estimate used for this is the one above. Briefly, sample the edge $a,c$ at $b$ according to multiplicity after pruning low weighted degrees, resample $a'$ independently at $b,c$, and keep the event that the two row vectors have inner product at least $q^2/2$. Condition also on $D=(b,a)$ having probability of this event at least a sufficiently small fixed constant. Write $U=a',V=c$. Use the vectors $u_i(p)=g(i,P_bp)$ and $v_j(p)=\lambda g(p,j)$ on $p\in A_b$. As in that argument,
$$
 \begin{split}
 \langle u_U,v_V\rangle&\ge q-o(1)\quad\text{uniformly on the support},\\
 |\operatorname{supp}(U\mid D)|&=O(n^{h_0}),\qquad
 I(U;V\mid D)\le \tau\log n+O(1),\\
 \max_{i,j}\Pr(U=i,V=j\mid D)&=O(n^{-2t}).                       \tag{2}
 \end{split}
$$
Here logs are natural. The two pair marginals with $b$ have atoms $O(n^{-2})$. The initial transitions before the event have atom bounds $O(n^{-t})$ by minimum weighted degree $\Omega(n)$ and maximum weight $O(n^{1-t})$. For entropy use $H(U\mid D)\le h_0\log n+O(1)$ and $H(U\mid D,V)\ge t\log n-O(1)$ by the retention calculation in [partner rectangles §4](partner-rectangles.md).

For any fixed small $\xi>0$, at the actual hidden endpoints we have, outside probability $o(1)$,
$$
        \Pr(U\mid D,V)=O(n^{-t+\xi}),\qquad
        \Pr(V\mid D,U)=O(n^{-2t+h_0+\xi}).                       \tag{3}
$$
These are evaluations of conditional mass functions at the random outcomes. For the first bound discard original $(D,V)$ where the retention event given them has probability below $n^{-\xi}$. They have retained mass $O(n^{-\xi})$. For the second discard $U$ where its conditional mass given $D$ is below $n^{-h_0-\xi}$, with the same order of cost by the support bound, and divide the joint atom bound in (2) by that conditional mass.

## 3. A phase with the other endpoint kept hidden

We describe a phase for either ordering of the two endpoints. Call the one being observed $X$, its sign vector $x_X$, the other $Y'$ and its sign vector $y_{Y'}$. Let $D_0$ include all public history at the start. Fix noise parameter $0<\epsilon<1/2$ and a positive target $s\log n$. Use precisely [noisy anchors §4](../noisy-anchors.md). Given public history $\mathcal H$, set
$$
          \bar x=\mathbb E(x_X\mid\mathcal H),\quad A=\|\bar x\|^2,
          \qquad c_\epsilon=\epsilon^2/(2(1-\epsilon^2)).
$$
At each active step draw a uniform matching coordinate $p$ and a noisy sign $z$ with probabilities $(1+\epsilon z x_X(p))/2$, adding both to the history. Charge $c_\epsilon(1-A)$, stop at the target, and pad with dummy observations through
$T=\lceil 2s\log n/(c_\epsilon(1-L))\rceil$. At every deterministic prefix $H$ of this phase, uniformly in the step index, the public likelihood ratio at the true endpoint satisfies
$$
       \Lambda_X(H)=\Pr(H\mid D_0,X)/\Pr(H\mid D_0)
                                  \le n^{s+\xi}                   \tag{4}
$$
outside probability $o(1)$. The proof there needs no atom hypothesis for this part. In particular the experiment may start at a random posterior from an earlier phase. For clarity, the expected log increment conditional also on $X$ is at most $c_\epsilon\|x_X-\bar x\|^2$. The centred martingale has variance $O_\epsilon(T)$. The posterior-mean square increments imply $\sum_j\mathbb E1_{\rm active}\|\Sigma_j\|_{\rm HS}^2\le\epsilon^{-2}$ for the conditional covariance operators. The expected accumulated absolute error in replacing $\langle x_X,\bar x\rangle$ by $A$ is at most $T^{3/4}\epsilon^{-1/2}=o(\log n)$, and the charge overshoots by at most $c_\epsilon$. This proves (4).

The additional identity, on possible outcomes, is
$$
  \frac{\Pr(X\mid D_0,Y',H)}{\Pr(X\mid D_0,Y')}
       =\Lambda_X(H)\,\frac{\Pr(H\mid D_0)}{\Pr(H\mid D_0,Y')}.  \tag{5}
$$
The observations are conditionally independent of $Y'$ given $D_0,X$, including the stopping decisions because the latter are functions of the public trajectory. For any fixed $D_0,Y'$ the conditional expectation of the **second factor** on the right is at most one by summing over possible histories. Thus it exceeds $n^\xi$ with probability at most $n^{-\xi}$. Combining with (4) proves that the ratio on the left is at most $n^{s+2\xi}$ off probability $o(1)$. This calculation does not assume the hidden endpoints remain independent given the public history.

## 4. Two targets and preservation of both marginals

Choose fixed positive targets
$$
                s_1<t-\mu,\qquad s_2<2t-h_0-\mu,
$$
and take $3\xi$ smaller than both slacks. Observe $U$ in phase one and $V$ in phase two, each through its fixed padded horizon. At any deterministic prefix of phase one the conditional atom of $U$ given $D,V$ and that prefix is $O(n^{-t+s_1+3\xi})$ outside probability $o(1)$ by (3) and (5). The conditional atom of $V$ given $D,U$ and that prefix is unchanged from (3).

At any deterministic prefix of phase two, the conditional atom of $U$ given $V$ and all public history is unchanged from the end of phase one. The new observations depend on $V$ and the public history only. The conditional atom of $V$ given $U$ and all public history is $O(n^{-2t+h_0+s_2+3\xi})$ outside probability $o(1)$ by (5) with $D_0$ now containing phase one. The exceptional probabilities are uniform over deterministic step indices. There is no conditioning of the experiment on passing a likelihood test.

In either phase these estimates give the needed public atom hypothesis for §2. Explicitly at a public history, restrict the joint endpoint measure to pairs passing the two bounds. For each fixed value of the opposite endpoint, the retained conditional point probability is bounded by the stated threshold before renormalization. Averaging over that opposite endpoint gives the same bound on the retained public subprobability for each value of the endpoint being tested. The discarded mass is negligible in expectation. Hence, for $B=\|\mathbb E(y_{Y'}\mid\mathcal H)\|^2$, at every deterministic step,
$$
                   A,B\le L+o(1)\quad\text{in probability},       \tag{6}
$$
uniformly in the step index. The unconditional pair marginals with $b$ are unchanged throughout.

## 5. Information accounting

Let $\rho=((q-L)/(1-L))^2$. On an active step the drop in the conditional mutual information of the two endpoints is the information in the observation about the **unobserved** endpoint, since the observation depends only on the observed endpoint given public history. More precisely apply the chain rule with the observed endpoint augmented by the observation. The Bernoulli lower bound in [noisy anchors §5](../noisy-anchors.md) bounds the drop in expectation from below by the expected active part of $\epsilon^2 J/2$ where
$$
        J=\mathbb E(\|\mathbb E(x_X\mid Y',\mathcal H)-\bar x\|^2
                                                     \mid\mathcal H).
$$
Indeed the mean-sign relative entropy has second derivative at least one, and the observation coordinate is fresh and uniform. Since the edge inner product lower bound is pointwise,
$$
      q-o(1)\le\sqrt{AB}+\sqrt{J(1-B)} .
$$
Using $\sqrt{AB}+\sqrt{\rho(1-A)(1-B)}
\le\sqrt\rho+(1-\sqrt\rho)(A+B)/2$ and (6) gives $J\ge\rho(1-A)-o(1)$ in mean negative-part error. Each phase reaches its target with probability $1-o(1)$, since otherwise the sum of $(A-L)_+$ over its horizon would be at least $T(1-L)/2$ on the failure event, contrary to (6) in expectation. The information drops telescope through both phases even though the direction changes. Nonnegativity of the remaining information gives
$$
       \tau\log n+O(1)\ge I(U;V\mid D)
         \ge (1-\epsilon^2)\rho(s_1+s_2)\log n-o(\log n).
$$
Send $\epsilon$ down and the targets up to obtain
$\tau\ge\rho(3t-h_0-2\mu)$, proving (1).

## 6. Consequences and limits

For $\psi=0$, assume $K_\sigma=o(1)$ and $N=O(n^2)$. At $\tau=1/120$ one has
$$
            \frac{\tau}{1-3\tau}=\frac1{117}
                                  <(51/551)^2.
$$
Thus the upper comparison is strictly below $1/2$. By [partner rectangles §6](partner-rectangles.md), on any dense set of output labels and with both labels there, all but negligible favourable occurrences exceed every fixed multiple of $n^{61/120}$ in restricted multiplicity. In particular $M_S=\omega(n^{61/120})$. The same conclusion holds with the original $\nu$ condition if $1-3\tau$ is replaced in the strict ratio test by $1-3\tau-2\nu$ and $2t>h_0+\nu$. The full-list lower comparison and bounded-multiplicity exclusion used here only require subcubic $N$.

At $\psi=1/242$, $\nu=0$, $\tau=1/121$ the denominator in (1) is $1-4/121$, so the squared ratio is again $1/117$. For $N=O(n^2)$ and a vanishing bit, the proof of [wider scales §5](wider-scales.md) using (1) here instead of (6) there gives positive triangle mass at multiplicity above any fixed multiple of $n^{1/2+1/242}=n^{61/121}$ in each dense output restriction. This time the statement is about positive mass, without claiming it for every favourable order.

In each case let $p$ denote the corresponding exponent, $61/120$ or $61/121$. By [mixed incidence §1](mixed-incidence.md) the number of $e$-sets spanning at most $e+3$ vertices is
$$
                    \omega\left(n^{3+p(\lfloor e/3\rfloor-1)}\right)
$$
for $e=6$ and fixed $e\ge9$. For $e=7,8$ the same conclusion follows if also the signed cut norm on a positive strip of the adjacent sign is $O(n^{p-1})$. In the second case that cut condition alone already supplies the tail condition at $n^{61/121}$. Apply [wider scales §6](wider-scales.md) with the new parameters. Its input strip uses polynomial head decay, and the proof works unchanged since $1/4<1-61/121$. The first case uses [partner rectangles §6](partner-rectangles.md), with the strip rate at the new multiplicity scale in the extension lemma. A cut bound of $O(n^{-1/2})$ on the strip supplies both hypotheses of the first case.

These are conditional large-multiplicity and larger-configuration results. They neither prove positivity at both centre signs without a further restriction nor settle the strict half gap.


[DATA] [check_two_phase.py](check_two_phase.py) checks 25 weighted laws, 419 individual phases, 1,895 observation steps, 668 early stops, 91,087 likelihood comparisons and 8,026 joint terminal histories. In each phase it checks posterior invariance at the fixed endpoint, (5), the inverse likelihood mean, the one-step entropy inequality and information telescoping. It also checks telescoping over the change of endpoint. These tests are numerical, with exponent arithmetic checked separately using rational numbers. The limit arguments require the hand proofs.

