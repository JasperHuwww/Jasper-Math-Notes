# Reducing simultaneous weighted matchings to one marked edge

**Scope.** [Common pruning](common-pruning.md) removes the invariant good-set gap from the counting applications. [Partial profiles](partial-profiles.md) gives the corresponding partial-base hypotheses and normalization.

[PROOF, provisional] This is a finite transfer on arbitrary Latin bases. In the application below the weight can have large correlations with the common letter. Only its deviation from the letter profile needs to pass a single-cell test.

## 1. Notation and two hypotheses

Use an order-$m$ Latin base $B:X\times Y\to S$ with matching $H_s$. Use probability norms, allowing complex tests. Let $z$ consist of two independent uniform rows and two independent uniform columns, and write $\tau_s z$ for their matched vertices, in the same slot order. We identify the target with a rectangle by a fixed swap when needed. Write $e_\nu(z,s)$ for the actual base cell at slot $\nu$, with both endpoints put in row-column order.

Assume $m\to\infty$ and
* the average of these four-coordinate moves on a common good set of measure $1-o(1)$ has norm $o(1)$ off constants, with the corresponding good set on the target and a bijection for each move,
* on two independent tuples $z,z'$ and **one common letter** the discrepancy
$$
 \eta=\sup_{|U|,|V|\le1}\left|
 \mathbb E_{s,z,z'}U(z,z')V(\tau_s z,\tau_s z')-\mathbb E U\,\mathbb E V
                           \right|                                \tag{1}
$$
tends to zero. The means on the right use independent coordinates.

The hypotheses follow from [many tracks](many-tracks.md) with $a=b=2,4$ respectively. For the second one only bounded inputs are needed. Both are unweighted tests. Write
$$
       \mathcal D(a)=\sup_{|u|,|v|,|w|\le1}
             |\mathbb E_{i,j} a(i,j)u(i)v(j)w(B(i,j))| .
$$
For the base itself we will use (Q), i.e. the difference between this three-vertex test on the uniform edges and on independent vertices tends to zero without $a$. It follows already from the first hypothesis, by [all scalar assignments §2](all-scalar-assignments.md).

## 2. A product with one pseudorandom factor

For unit-bounded scalar weights $a_\nu$ on the edges and $d$ on the letters put
$$
 \mathcal A(F,G)=\mathbb E_{s,z}d(s) F(z) G(\tau_s z)
                                       \prod_{\nu=1}^4 a_\nu(e_\nu).
$$
For unit-bounded $F,G$ and $0<\lambda\le1$,
$$
 |\mathcal A(F,G)|\le 3\sqrt\lambda+
              12\eta^{1/4}\lambda^{-2}+
              \lambda^{-4}\min_\nu\mathcal D(a_\nu).               \tag{2}
$$
The remaining factors are arbitrary. They can depend on both endpoints of their own move. The same proof allows any number of slots with the corresponding doubled discrepancy.

Indeed split the tuple into one specified vertex $x$ and all others $Z$. Use a normalized singular value decomposition in that split, separately on $F,G$. For a unit-bounded matrix $F$ let $F_0$ consist of the singular values $\sigma\ge\lambda$ and $F_1$ of the rest. The two singular functions of a retained value have sup norms at most $1/\sigma$, by their equations. At each row the sum of $\sigma^2$ times the squared row functions is at most one by the section norm, and likewise at each column. Thus $\|F_0\|_\infty\le1/\lambda$, $\|F_1\|_\infty\le2/\lambda$. Both have squared $L^2$ norm at most one. For
$$
    \Box f=f(x,Z)\overline{f(x',Z)f(x,Z')} f(x',Z')
$$
the mean is the sum of fourth powers of singular values. Thus $\mathbb E\Box F_1\le\lambda^2$.

In any term $f,g$ with at least one tail, fix $s$. All the weights separate between $x,Z$. The box inequality bounds the fourth power of the absolute pairing by the box mean of $f\cdot(g\circ \tau_s)$ in this split. Averaging over $s$ gives at most
$$
        \mathbb E\Box f\,\mathbb E\Box g+(2/\lambda)^8\eta
                     \le\lambda^2+(2/\lambda)^8\eta .
$$
Here the four arguments of the box use two independent copies of **every** coordinate, exactly (1). Taking fourth roots and summing the three terms gives the first two costs of (2).

In the head-head term expand both singular sums. For each pair, the expectation in $Z$ of the two remaining singular functions times the other weights has modulus at most one at each $s$, by Cauchy and bijectivity. Absorb it and $d$ into the letter test. The singular coefficients pay the sup bounds on the two functions of the specified vertex. The resulting single-edge pairing is at most $\mathcal D(a_\nu)$, also if the initial vertex is a column. Each head contains at most $\lambda^{-2}$ terms. This proves (2).

## 3. From bounded tests to a norm statement

If any one $\mathcal D(a_\nu)=o(1)$, the weighted operator on the four-coordinate **good set** has norm $o(1)$, uniformly in the other weights. Indeed extend bounded inputs by zero for (2), and use uniform probability on the good set after dividing by its mass. For unit $L^2$ inputs, truncate at fixed height $K$. The tails have absolute mean at most $1/K$. Pair each tail with a full input or its truncation using domination by the nonnegative unweighted average on the good set. Its gap gives cost at most $1/K+o(1)$ per side. First take the sequence limit at fixed $K$, using (2) with arbitrarily small fixed $\lambda$, then let $K$ grow.

There is also a weighted estimate for the **unmarked** crossing. For unit-bounded $F,G$ centre $F$ at its mean. By Cauchy in $s$,
$$
 \left|\mathbb E_s d(s)\big(\mathbb E_z F(z)G(\tau_s z)
                              -\mathbb E F\,\mathbb E G\big)\right|
                    \le 2\sqrt\eta .                              \tag{3}
$$
Indeed square the centred inner pairing and apply (1) on the two copies with conjugations. This includes arbitrary correlation of the weight with the letter. For the good-set operator the same truncation gives
$$
       \sup_{|d|\le1}\|\mathbb E_s d(s)\tau_s^*-(\mathbb E d)\Pi\|
                          =o(1),                                  \tag{4}
$$
where $\Pi$ averages the good input to a constant and $\tau_s^*$ denotes pullback. To handle the good-set restriction in (3), a zero extension changes the predicted term after renormalization by at most the exceptional proportion. The tails of the constant projection cost at most $1/K$ per side.

## 4. Letter profiles

Suppose for each slot there is a function $\mu_\nu(s)$ of modulus at most one, with
$$
        \mathcal D(a_\nu-\mu_\nu\circ B)=o(1).
$$
By telescoping, applying §3 after division of each residual by two, and using (4) on the final product, the operator of §2 on the good set differs in norm by $o(1)$ from
$$
                     \left(\mathbb E_s d(s)\prod_\nu\mu_\nu(s)\right)\Pi .
                                                                    \tag{5}
$$
All bounds are uniform over any family with uniform errors. In particular (5) may be used on orthogonal Fourier blocks without summing errors. A profile can always be replaced by the true conditional edge mean given $s$, with at most doubled discrepancy, by using constant endpoint tests. This criterion does not require the profiles to be small or to take nearly unit values.

For example with all the other slots unmarked, testing $F,G$ on just the selected coordinate and using $d$ arbitrary recovers the single-edge discrepancy from the corresponding uniform operator estimate up to the omitted mass. The special utility of (2) is the freedom to mark the remaining moves as well.
