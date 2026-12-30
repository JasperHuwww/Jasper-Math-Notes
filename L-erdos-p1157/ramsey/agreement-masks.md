# Synchronizing local predictions on random masks

[PROOF, provisional hand proof for priority review] A combinatorial lemma for [singleton products](singleton-products.md). It converts bounded-size adversarial tests to a common prediction. The cost in the conclusion uses the mask probabilities, even when their sum or the expected intersection of two masks is unbounded.

## 1. Statement

Let $K$ be a random subset of a finite index set, with independent inclusion probabilities $p_i>0$. At each $i\in K$ a label $\eta_i(K)$ in a finite nonempty alphabet is assigned deterministically. Let $\pi$ be any probability law on complete labelings $\zeta$, independent of $K$. Fix $\delta,\rho>0$ and an integer $D\ge0$. There is an integer $m=m(\delta,D)$ with the following property.

Suppose a family $\mathcal F$ of masks of probability at least $\rho$ satisfies, for **every** $K\in\mathcal F$ and every $A\subseteq K$ with $|A|\le m$,
$$
        \Pr_{\zeta\sim\pi}\big\{
            |\{i\in A:\zeta_i\ne\eta_i(K)\}|\le D\big\}\ge\delta .
                                                                    \tag{1}
$$
Then some fixed complete labeling $\xi$ satisfies
$$
      \Pr_K\left\{K\in\mathcal F,\ 
          \sum_{i\in K:\xi_i\ne\eta_i(K)}p_i\le C\right\}\ge \gamma
                                                                    \tag{2}
$$
for $C<\infty,\gamma>0$ depending only on $\delta,\rho,D$. No upper bound on the alphabet sizes is used. We may suppose $\delta,\rho\le1$.

## 2. Nearly deterministic local predictions under a bounded change of measure

Choose $d\ge\max(2D+1,16/\delta)$ and $k>16d/\delta$, both integers, and $m\ge4k$. Fix $K\in\mathcal F$. For any numbers $0\le t_i\le1$ on $K$ with $\sum_i t_i\le k$, sample $A$ by independent inclusion at probabilities $t_i$. The chance of $|A|>m$ is at most $1/4$. Thus the joint probability of at most $D$ disagreements on $A$ is at least $3\delta/4$. For a fixed labeling with $\sum_i t_i 1_{\zeta_i\ne\eta_i(K)}>d$, this success probability is at most $4/d\le\delta/4$ by variance at most the mean. Hence the set of labelings with weighted error at most $d$ has $\pi$-mass at least $\delta/2$.

Put $B=2/\delta$. There is a density $q_K$ on labelings relative to $\pi$, of mean one and between zero and $B$, such that
$$
             \sup_t\sum_{i\in K} t_i
               \mathbb E_\pi q_K(\zeta)1_{\zeta_i\ne\eta_i(K)}
                                  \le d .                          \tag{3}
$$
Indeed for every $t$ the conditional law on the preceding success set is admissible. Apply finite minimax to the two compact polytopes of $t$ and of densities with the stated bounds, with the displayed bilinear payoff. Equivalently, if no density met all the finitely many inequalities at vertices of the $t$ polytope, separate the compact convex payoff vectors from the orthant of vectors bounded above by $d$. The separating coefficients must be nonnegative and may be normalized to sum to one. Their mixture of the vertices would contradict the preceding success set.

Except at fewer than $k$ sites of $K$, the error of this density at a single site is at most $\delta/16$, by testing a set of $k$ sites in (3). Therefore for $K,K'\in\mathcal F$ with
$$
                         \langle q_K,q_{K'}\rangle_\pi\ge1/2
$$
the predictions disagree on at most $2k$ sites of $K\cap K'$. Otherwise some common site outside both exception lists has distinct predictions. Every labeling must then err for at least one of the masks, giving inner product at most $2B\delta/16=1/4$.

## 3. A dense family with high pairwise agreement

Restrict to a family $\mathcal G\subseteq\mathcal F$ of probability at least a constant $\rho_0>0$ so that two independent masks from its conditional law have inner product at least $1/2$ with probability at least $99/100$. Here are details of the dimension-free selection.

Under the current family let $Q=q_K$ in the real Hilbert space $L^2(\pi)$ and $\mu=\mathbb E Q$. We have $\|\mu\|^2\ge1$, $\|Q\|^2\le B$. If the conclusion fails, the scalar $\langle Q,Q'\rangle$ for an independent copy has variance at least $1/400$, since its mean is $\|\mu\|^2$. Writing $T$ for the covariance matrix of $Q$, this variance is
$$
                 2\langle \mu,T\mu\rangle+\operatorname{tr}(T^2)
                              \le 3B\|T\| .
$$
This follows by expanding the two independent centered copies. There is a unit vector $v$ for which the centered scalar $X=\langle v,Q-\mu\rangle$ has second moment at least $a=1/(1200 B)$ and $|X|\le2\sqrt B$. Hence $\mathbb E X_+=\mathbb E |X|/2\ge a/(4\sqrt B)$. Both parts of the partition at zero have probability at least $a/(8B)$. The mean squared norm of the two new conditional means, weighted by the two probabilities, is at least $\|\mu\|^2+a^2/(16B)$ by their displacements along $v$. Pass to a child with at least this squared mean norm. It retains a fixed fraction. The squared norm is bounded by $B$, so only boundedly many iterations are possible. Starting at probability $\rho$ gives the asserted $\rho_0$.

## 4. One complete labeling

At each site take a most frequent label among masks in $\mathcal G$ containing that site, choosing arbitrarily if there are none. Call the result $\xi$. Fix $K\in\mathcal G$ and let $E$ be its disagreements with $\xi$, of cost $r=\sum_{i\in E}p_i$. For a fresh unconditioned mask $K'$, $X=|E\cap K'|$ has mean $r$ and variance at most $r$. On conditioning $K'\in\mathcal G$ its mean differs from $r$ by at most $\sqrt{r/\rho_0}$ and its second moment is at most $(r+\sqrt{r/\rho_0})^2$ by the same centered estimate.

Let $Y$ count actual disagreements on $E\cap K'$. Given $K'\in\mathcal G$ we have $\mathbb E Y\ge\mathbb E X/2$ by the modal choice at each site, since any other specified label has conditional probability at most half among masks containing the site. If $r\ge\max(100/\rho_0,40k)$ then
$$
        \mathbb E Y\ge .45 r,\qquad
        \mathbb E Y^2\le 1.21 r^2,\qquad 2k\le .05 r .
$$
Thus $\Pr(Y>2k)\ge .4^2/1.21>1/10$ by Cauchy. By §§2–3 the mean of this probability over $K$ in the family is at most $1/100$. At least nine tenths of the family have cost below the stated threshold. This proves (2). In particular the conditioning on a positive subfamily has not been replaced by independent per-site conditioning.

