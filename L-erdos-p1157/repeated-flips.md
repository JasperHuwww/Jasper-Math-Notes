# Repeated independent matchings for a posterior sign

[PROOF, provisional hand proof for independent audit] The one-matching argument of [fresh flip §2](fresh-flip.md) and [flipped activation §1](ramsey/flipped-activation.md) incurs a factor two on the negative tail. Here the number of times a matching can be sampled depends on the maximum posterior mass or on the information used. We keep the entire list of draws as data **before** the test coordinate is chosen. This gives the constant of [symmetric prediction](symmetric-prediction.md) without a symmetry or spectral hypothesis on the prediction.

## 1. Statement

Use the half regime, $f=2F-1$ on $X\times Y$ and the $z$-matching $M_z$ from [symmetric prediction §1](symmetric-prediction.md). Write $R_0=1+N/n^2$ and $v=n/R_0\to\infty$. Draw a label $s\in Y$ and data $U$ jointly, and independently draw $i\in X$ uniformly. Assume the marginal $\pi(s)\le C/n$ with $C$ fixed. Use finite data spaces of unrestricted size. Put
$$
     \mu_u(s)=\Pr(s\mid U=u),\qquad W(u,i)=\sum_s\mu_u(s) f(i,s).
$$
For an integer $k\ge1$ assume one of the following.

1. $\mu_U(s)\le A_n/n$ with $A_n^k=o(v)$, allowing an exceptional event of probability $o(1)$ in the **joint** law.
2. $I(s;U)=o(\log v)$, which implies the first condition for each fixed $k$.

For $0\le t\le1$ let $h_t(w)=(1+w)(w-t)_+$. Then
$$
 \boxed{\quad \mathbb E h_t(W)\le(1-t)^2/2+o(1),\qquad
       (1-2^{-k})\,\mathbb E h_t(-W)\le(1-t)^2/2+o(1).\quad}     \tag{1}
$$
Under condition 2 the multiplier in the second inequality may be replaced by one. The error in (1) is uniform by the common Lipschitz bound in $t$.

Set
$$
 c_k=1+(1-2^{-k})^{-1},\quad a_k=2\exp(-1/c_k)-1,\quad
 C_k=1-c_k(1-a_k)^2/2 .
$$
Allow $k=\infty$ in condition 2, so $C_\infty=C_*=.380727513\ldots$. We get
$$
             \mathbb E_U\big(\|W(U,\cdot)\|_2^2-C_k\big)_+=o(1).   \tag{2}
$$
Indeed adding (1) bounds the hinge of $|W|$ by $c_k(1-t)^2/2+o(1)$. Integration against the positive measure for $\psi_{a_k}$ of [symmetric prediction §3](symmetric-prediction.md) gives
$$
      \mathbb E W^2\le c_k\int_{a_k}^1\frac{x^2}{1+x}\,dx+o(1)=C_k+o(1).
$$
Conditioning on a positive mass of data values leaves the posteriors unchanged and the marginal bound valid up to a fixed factor. This proves (2). The same proof gives the convex comparisons of (6) there with density $c_k/(1+x)$ on $[a_k,1]$ in the limit.

For the implication in condition 2, the expected logarithm of $n\mu_U(s)$ in the joint law is $I(s;U)+D(\pi\|\mathrm{Unif})\le I(s;U)+\log C$. Its negative part has bounded expectation by $x\log(1/x)\le1/\mathrm e$ on $[0,1]$. Apply Markov at $(\log v)/(2k)$. To handle a joint exceptional event in condition 1, discard data where the conditional exception is above $1/2$, then condition the whole remaining law on nonexceptional atoms. The law changes by $o(1)$ in total variation, the posterior cap increases by at most two and the marginal cap by a bounded factor. The mean absolute change of the posterior means at common data is $o(1)$ with the original weights. This reduction will be used tacitly.

## 2. Positive activation

We use the first inequality of (1) for any law with the indicated marginal cap and posterior atoms $o(1/R_0)$. At fixed $u$ write $p(i)=\sum_s\mu_u(s) F(i,s)$ and $I=\{i:2p(i)-1>t\}$. At a fresh uniform $z$, two independent labels from $\mu_u$ both land in $I$ via $M_z^{-1}$ with average probability at least $(\mathbb E_i1_I p)^2$ by Jensen. The two opposite tests must include a miss except on a set of $o(1)$ probability averaged over data. Indeed if the maximum conditional atom is $\lambda$, repetitions cost $\lambda$ and distinct double positives cost at most $12CN\lambda/n^2$ because the unconditional pair atoms are at most $C\lambda/n$. The two miss terms together cost at most $2\mathbb E_i 1_I p(1-p)$ by dropping the second activation and using Latin injectivity. Linearizing the square at $(1-t)/2$ proves the assertion, as in [symmetric prediction §2](symmetric-prediction.md). No independence of two labels before conditioning on the data is used.

## 3. A list of trials with a common new input

Choose a uniform $x\in X$ and put $d(x)=\sum_s\pi(s)F(x,s)$. The $F$ cut implies $d=1/2+o_{L^1}(1)$ since $n\pi(s)\le C$. Restrict $x$ to $d(x)\ge1/4$ and normalize, changing its marginal by $o(1)$. Given $x$, do the following independently $k$ times.

* Sample $(s,u)$ from its original joint law conditioned on $F(x,s)=1$.
* Record $(z,u)$ where $M_z x=s$. Do not record $s$.

Write $V=((z_j,u_j))_{j=1}^k$ for the resulting data. Conditional on $x$, its law is bounded by $(4A_n)^k$ times the reference probability $\mathcal R=(\mathrm{Unif}_Z\otimes\mathcal L(U))^{\otimes k}$. In fact each specified $x,z$ admits at most one $s$, and the density for one trial is $n\mu_u(M_z x)/d(x)$ on defined positions. Let $L(v')=\Pr(V=v')/\mathcal R(v')$. Discard data of likelihood $L<\delta_n$ where $\delta_n\downarrow0$ slowly enough that $(4A_n)^k=o(\delta_n v)$. They have probability at most $\delta_n$. The posterior atoms for $x$ given the remaining data are at most
$$
                      \frac{2(4A_n)^k}{n\delta_n}=o(1/R_0).
$$
The marginal atoms remain $O(1/n)$. Thus §2 applies to the new posterior $W'(V,y)=\mathbb E[f(x,y)\mid V,y]$ at a fresh independent uniform $y\in Y$, with axes exchanged. Discarding data does not alter this conditional expectation on the other data.

Trial $j$ hits when $H(y,z_j)=1$. At fixed $x,y$ its probability is
$$
     \alpha(x,y)=d(x)^{-1}
            \sum_{s:F(x,s)=1}\pi(s)H(y,z(x,s))
                         =1/2+o_{L^1(x,y)}(1),                   \tag{3}
$$
where $z(x,s)$ denotes the symbol. This follows by the cut of $H$ at each fixed $x$, since the weights on $z$ are bounded by $4C/n$ and sum to one. We work before discarding the low-likelihood data whenever we use the conditional independence of the trials.

## 4. The law at the first hit

Let $J$ be the first hit, with $J=\infty$ on failure. On a hit put $i=M_{z_J}^{-1}y$ and $T=-W(u_J,i)$, both known from $(V,y)$. For every bounded test $\Phi$ of $(u,i,f(x,y))$ with absolute value at most one, even one changing with $n$,
$$
  \mathbb E 1_{J\le k}\Phi(u_J,i,f(x,y))
       =(1-2^{-k})\mathbb E\Phi(U,i,-f(i,s))+o(1),              \tag{4}
$$
where the right side uses the original independent probe and label-data law. Here are the details.

For a fixed trial $j$ first integrate over the previous trials at fixed $x,y$. The factor $(1-\alpha(x,y))^{j-1}$ can be replaced by $2^{1-j}$ in mean by (3). For this one trial return to the full uniform $x$ sum and replace $1_{\{d(x)\ge1/4\}}/(\Pr(d\ge1/4)d(x))$ by $2$, at cost $o(1)$ since the remaining mass is bounded by $d(x)$. On a hit change variables
$$
             (x,y,z,s)\ \mapsto\ (i,s,z),\qquad
                  x=M_z^{-1}s,\quad y=M_z i .
$$
The angle rule replaces $f(x,y)$ by $-f(i,s)$ at cost $o(1)$ since before the change the $(x,s,y)$ atoms are bounded by $2C/n^3$ after integrating $u$. The factor remaining at each $i,s$ relative to the original law is
$$
              2\mathbb E_z G(i,z)H(s,z)=1/2+o_{L^1(i,s)}(1)
$$
by the two cuts and bounded label marginal. Thus trial $j$ contributes the original test with factor $2^{-j}$. This proves (4) without conditioning on a rare individual $i,s$.

Choose a bounded subgradient $h'_t$ on $[-1,1]$, with either admissible value at a corner. Conditional Jensen in its tangent form gives
$$
 \mathbb E h_t(W')\ \ge\
    \mathbb E 1_{J\le k}\left[h_t(T)+h'_t(T)(f(x,y)-T)\right]
       =(1-2^{-k})\mathbb E h_t(-W)+o(1).
$$
Indeed the event and $T$ are measurable before taking the conditional expectation. For the last equality use (4) and then condition on $(U,i)$ in the original law. Apply §2 to $W'$ to finish (1). The event of no hit is discarded only for this nonnegative hinge.

## 5. Deterministic partitions

For a partition of $Y$ into $K=o(v^{1/k})$ sets and a uniform label, use $U=S(s)$. Taking $A_n$ with $K=o(A_n)$ and $A_n^k=o(v)$ loses at most $K/A_n$ of the labels. Hence (1)–(2) hold. In particular every partition into $v^{o(1)}$ sets gives mean-square energy at most $C_*+o(1)$ at a single incident sign. This no longer needs a row partition on the opposite axis or a symmetric conditional law. For singular heads at rank $o(\log v)$ it gives an alternative proof of (1) of symmetric prediction by the one-sided vector covering of [multiplicity gap §6](multiplicity-gap.md).

There is also a transfer preserving the original partition energy up to the factor $1-2^{-k}$. In (4) take the quadratic tangent in place of $h_t$. The new history uses $k$ actual symbols and group indices. For the uniform prior it can be implemented with only $(2K+1)^{O(k)}$ row classes as follows. Draw a fixed list of $l$ independent uniform symbols, publicly, without reference to $x$. At $x$ store for each symbol either absence or the group of $M_z x$. Use the first index with both $x,y$ matched. Its success probability is $1-(3/4)^l+o(1)$ by the cuts. After averaging the public list the conditional test identity (4) has this factor instead, by the same change of variables with $s$ now uniform. Some fixed list gives a row partition of size at most $(K+1)^l$ with energy at least $(1-(3/4)^l)\mathbb E W^2-o(1)$. For $K=v^{o(1)}$ we may let $l$ grow sufficiently slowly and retain all the energy up to $o(1)$. For fixed $k$ the conditional trials of §3 have the better hit rate. The public-list assertion with $l=O(k)$ only invokes the quadratic energy comparison, which requires no atom cap on the new data.

## 6. Different costs in the successive trials

The negative hinge argument permits different experiments for successive trials. For fixed $k$ take priors and posteriors $(s_j,U_j)$ as in §1, each with a marginal atom bound $C/n$ and a joint-exception posterior bound $A_{j,n}/n$. Assume $\prod_{j=1}^k A_{j,n}=o(v)$. Write $W_j$ for their respective posterior means. Then
$$
      \sum_{j=1}^k 2^{-j}\mathbb E h_t(-W_j)\le(1-t)^2/2+o(1).
                                                                    \tag{5}
$$
In §3 retain the common set of $x$ with all $d_j(x)\ge1/4$. The joint domination is now by $4^k\prod A_{j,n}$ against the product reference. In §4 replace the product of the preceding failure probabilities by $2^{1-j}$ using (3) for each trial, then use its own prior in the last change of variables. Testing a different tangent at each hit is allowed since the hit index is observed. These give (5).

Here is a useful time allocation. Suppose that a number $\theta$ uniform on $[0,\tau]$, independent of the label, is included in $U$, and that for every fixed $\kappa>0$
$$
                \Pr\big(\mu_U(s)>v^{\theta+\kappa}/n\big)=o(1).
                                                                    \tag{6}
$$
For $\tau<2/3$ the **mean** $\mathbb E W^2$ is at most $C_*+o(1)$. In contrast to (2), we do not claim a conditional excess estimate at $C_*$ for this entire interval.

Indeed for $u$ uniform on $[0,1]$ use
$$
     \theta_1=\tau(1+u)/2,\qquad
     \theta_j=\tau(2-u)/2^j\quad(j\ge2).
$$
They sum to $3\tau/2$ and $\theta_j$ is uniform on the interval $[\tau 2^{-j},\tau 2^{1-j}]$. With probabilities $2^{-j}$ these laws mix to the uniform law on $[0,\tau]$. For any fixed $k$, divide $[0,1]$ into a fixed number of equal subintervals so that on each, $\sum_{j\le k}\sup\theta_j+k\kappa<1$ for sufficiently small fixed $\kappa>0$. In a subinterval use the law of the original experiment conditional on its time lying in the image subinterval for each $j$. These are events of fixed positive probability in the data. The label marginal is unchanged, and (6) supplies the atom bounds in (5). Use independent trials given the new input $x$ on each subinterval. Only the subinterval index is shared, not the precise value of $u$. Average (5) over subintervals and send $k$ to infinity. This gives the full negative hinge of (1). The positive one follows from §2. The integration of §1 proves the mean assertion.

One can use only finite experiments here. If selecting a time reveals a finite prefix by a stopping rule, conditioning on the prefix and any reported interval for the time leaves the posterior unchanged provided selection of that prefix at a given time depends only on the prefix. All the above arguments then use probabilities of the corresponding time intervals.

## 7. Checks

[DATA] [First-hit checks](code/check_codex_repeated_flips.py) enumerate 33,948 observed first hits and 5,408 failures on small tables, with different joint laws and nonuniform priors across the trials. The 54 exact disintegrations retain the preceding failure terms, the prior normalization, the wrong angle sign and the final two-shadow codegree correction. All four corrections are nonzero in some tests. The rational time-bin example is in [the scalar checks](code/check_codex_symmetric_prediction.py). These are finite calculations only.
