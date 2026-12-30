# A weighted version of the free-word contraction

[AUDIT and PROOF, provisional] The simultaneous perturbation and stack induction are adapted from [Costa v2, Lemma 3.1 and Proposition 3.2, pp. 6–9](https://arxiv.org/pdf/2612.39308v2#page=6). I checked both arguments against the source, including the increase in the number of maps. Below is a standalone variant with explicit constants, different laws in each column, a local load bound instead of a minimum atom, and a phase of the entire clause. The last feature is needed for lattice counts. The untwisted specialization and [product words §7](product-words.md) supply the analytic input (2) of [general hitting](general-hitting.md). No analytic step here has been formalized.

## 1. Statement

In column $j$ let $\nu_j$ be a probability on a finite set $E_j$, $x_{ij}:E_j\to X_{ij}$ for $1\le i\le p$ the letter maps, and $\theta_j:E_j\to S^1$ a phase. For weights $w_j$ define
$$
       P(w)=\sum_{e\in\prod E_j}
             \prod_j w_j(e_j)\theta_j(e_j)
             \prod_{i=1}^p f_i((x_{ij}(e_j))_j),
                     \qquad |f_i|\le1.                             \tag{1}
$$
Tests can be complex. There can be arbitrarily many columns. Delete any unused atoms. Empty products are allowed.

In each column take any finite collection of signed lists $W=(e_l,\epsilon_l)_{l=1}^s$ of length at most $L$, with signs $\pm1$, such that

* $\sum_l\epsilon_l=0$ and each projected signed word freely reduces to the identity,
* $\prod_l\theta_j(e_l)^{\epsilon_l}=1$.

Write $v_W(e)=\sum_{l:e_l=e}\epsilon_l$ and $N_W(e)=|\{l:e_l=e\}|$. With arbitrary complex coefficients let
$$
        w_j=\nu_j+\sum_W c_{j,W}v_W,\qquad
        \sum_W |c_{j,W}|N_W(e)\le \rho\,\nu_j(e)\quad\forall j,e.  \tag{2}
$$
Then $|P(w)|\le1$ for some $\rho=\rho(p,L)>0$ independent of alphabet sizes and all other data. This requires a bound on **occurrences before cancellation**. The aggregate signed change alone is not the load.

For an explicit choice, order the nonempty possible reduced prefix length profiles of length at most $L$ by length then lexicographically, starting at rank one. Each profile is a path from zero to zero with steps $\pm1$ staying nonnegative. Let $D$ be the number of profiles. Empty lists may be dropped. When all profiles have rank at most $d$, take the sufficient radius
$$
   r(p,d)=(L+2)^{-1}12^{-d}\,10^{-p(2^d-1)}\qquad (0\le d\le D).    \tag{3}
$$
Use $r(p,D)$ in general. No optimality is intended. At $p=0$ there is no profile restriction.

## 2. Two elementary bounds

**No remaining maps.** For one column put $b=\sum_e\nu(e)\theta(e)$ and choose a unit $\eta$ with $b=\eta|b|$. For each occurrence set $z_l=\theta(e_l)/\eta$, $u_l=z_l^{\epsilon_l}$. Then $\prod_l u_l=1$. Telescoping the product, and comparing $\bar z-1$ with $-(z-1)$ by $|\bar z+z-2|=|z-1|^2$, gives
$$
 \left|\sum_l\epsilon_l z_l\right|
 \le\sum_l|z_l-1|^2+\sum_{a<l}|z_a-1||z_l-1|
 \le(1+L/2)\sum_l|z_l-1|^2 .
$$
The load in (2) therefore changes $b$ by at most
$(1+L/2)\rho\sum_e\nu(e)|\theta(e)/\eta-1|^2=(L+2)\rho(1-|b|)$.
This proves contraction column by column. It is the point where a phase interaction with nontrivial product on a list would cause trouble.

**Combining classes of lists.** Suppose lists are partitioned into at most $2^a$ classes. Suppose the conclusion holds for each class alone at radius $r\le1$, uniformly in the positive base laws. Then it holds for their union at radius $r10^{-a}$. Split the classes into equal halves, padding by empty classes. On $1/2\le |t|\le2$ replace each coefficient $c$ by
$$
            b_\lambda(t)=\Re c+\Im c\,\frac{t+\lambda^2/t}{1-\lambda^2}
$$
with $\lambda=1/2$ on the first half and $2$ on the second. This equals $c$ at $t=i$, is real on the circle of radius $\lambda$, and has modulus at most $5|c|$ throughout. For a merge of two halves with available radius $r'$ each, start at $r'/10$. On either boundary absorb the real half into the base laws. Total mass stays one, every entry remains at least half the old entry, and the other half uses at most $r'$ times the new law. Apply the maximum principle to the finite Laurent polynomial (1). Repeat for $a$ levels. This works even when every column has different coefficients or empty classes.

## 3. Stack descent

Use induction on $d$ simultaneously for every $p$. At $p=0$ use §2. At $d=0$ with $p>0$ the product has no nonempty perturbations. For each list let $I$ be the nonempty set of projections attaining its largest reduced prefix length profile. Partition all lists by $I$, using at most $2^p$ classes. By §2 and (3) it remains to handle one common $I$ for the active lists in every column with load
$$
                    \rho= r(2p,d-1)/12.
$$
This classification is essential because each test can depend on its entire row. Columns cannot in general be bounded separately by unrelated estimates on their separated tests.

Work in one column and suppress $j$. Group the projections in $I$ into a tuple map $u$. In each list the maps of $I$ have identical stack pushes and pops and therefore a common noncrossing matching. Write $\tau(l)$ for the earlier index of the matched pair containing $l$. Partners have opposite signs and the same $u$-letter. Lift the signed list to pairs $(e_l,e_{\tau(l)})$ in the same $u$-fibre. Its signed matrix $A_W$ has row sums $v_W$, zero column sums, and total mass zero. On the pair alphabet use phase $\theta(e)\overline{\theta(e')}$ and the two copies of each projection outside $I$. The lifted phase product is unchanged, since the second entries cancel in pairs.

For any projection outside $I$, the first word still reduces to the identity. The second does so by the noncrossing matching. At the first disagreement of its original height profile with the maximum it pops while the maximum pushes. Up through this step the projected words on the first and second entries coincide. At earlier pops this follows from equality of the earlier stack actions, and at that step $\tau(l)=l$. Thus **both** profiles are strictly smaller than the original maximum. The transposed list interchanges these two words and inverts the phase product. It too has the required properties. This verifies descent for every new projection even if their number grows.

## 4. A sparse positive matrix

Set $A=\sum_W c_W A_W$. Let $B$ be the sum of the **unsigned** occurrence matrices of the lifted lists with weights $|c_W|$ and put $D_0=B+B^T$. The row sums of $B$ are at most $\rho\nu$ and the column sums at most $2\rho\nu$, since a matched opener is used twice. Define
$$
      K_0=\frac{D_0}{12\rho}+
              \operatorname{diag}\left(\nu-\frac{D_0\mathbf1}{12\rho}\right),
      \qquad K=K_0+A+A^*.                                        \tag{4}
$$
Here $K_0$ is a real probability law on its support with row sums $\nu$. Its off-diagonal row masses are at most $\nu/4$. The Hermitian matrix $K$ has row sums $w$, is supported on common $u$-fibres, and is positive definite since its diagonal dominance margins are at least $(1/2-3\rho)\nu$ on the original alphabet. The lifted lists and their transposes with coefficients $c_W,\overline{c_W}$ have total occurrence load $D_0\le12\rho K_0$ entrywise. Thus (2) applies recursively on the support of $K_0$, with at most $2p$ projections and rank limit $d-1$. No lower bound on the mass of unused pairs is needed.

Now form $C=\bigotimes_j K_j$. Let $U$ be the product of the tests in $I$, and set $\overline F$ equal to the product of all remaining tests times the product of the phases. Then
$$
  P(w)=F^*CU,\qquad U^*CU\le1,\qquad
               |P(w)|^2\le F^*CF .
$$
Indeed $U$ is constant on the supporting fibres, and the row-sum masses $w_j$ have unchanged total in each fibre. In $F^*CF$ the doubled tests are $f_i$ on the first entries and $\bar f_i$ on the seconds, with exactly the pair phase of §3. Induction bounds this last form by one. This proves (3). In particular the conjugates in the two different quadratic forms enter on different factors.

## 5. Consequences and the boundary of the estimate

For a fixed finite set $E$, fixed maps and $\nu$ in a compact subset of positive laws, [signedList](ProductWords.lean) and rational elimination give a finite basis of cancelling directions spanning the complex margin kernel. At any phase trivial on the cancelling words the product functional is bounded by one throughout a uniform polydisc in these directions. This includes the constant phase. Thus the original real-line use of Costa in item 845 works at arbitrary fixed arity. The assertion here with a whole-clause twist is an extra deduction.

There is also a first variation bound. In each column take any complex combination $v_j$ of allowed signed lists with occurrence load at most $\nu_j$. For $W=\prod_i f_i$, $D_j(e)=\mathbb E_\nu[W\mid e_j=e]$ and constant phases, Cauchy's inequality gives
$$
                  \sum_j\left|\sum_e v_j(e)D_j(e)\right|
                       \le 1/r(p,D).                              \tag{5}
$$
Multiply $v_j$ by a unit scalar aligning its derivative and use a common variable in (2). For a finite menu of positive laws with fixed maps and alphabets this bounds the sum over columns of the distances in sup norm of $D_j$ to the additive subspace $\sum_i a_i(x_i(e))$ by a constant depending on the menu. Indeed the dual unit ball of annihilators has uniformly bounded basis coefficients, hence bounded occurrence load relative to the finitely many base laws. The conclusion controls the interaction in the conditional success function. It does not bound the sum of its additive fluctuations.

Uniform contraction cannot be inferred merely from $|w_j-\nu_j|\le c\nu_j$ and unchanged margins on growing alphabets. Take two projections on ordered pairs $(x,x+b)$ modulo $m$, with $x$ uniform and $b=0,1$ equally likely. The signed direction varying the probability of $b=1$ against $b=0$ preserves both margins. The product test $\exp(2\pi i(y-x)/m)$ in one column has expectation $(1+e^{2\pi i/m})/2+z(e^{2\pi i/m}-1)$. For $z=-i\epsilon$ its modulus is $\cos(\pi/m)+2\epsilon\sin(\pi/m)>1$ for large $m$. The necessary word lengths are unbounded here. Likewise a common positive diagonal ratio alone does not give uniform hitting. With $n=m$ columns, a set requiring the sum of the word modulo $m$ in $[0,m/8)$ has fixed positive mass, but hitting both rows requires the binomial shift sum to be within $m/8$ of zero modulo $m$, an event of vanishing probability.
