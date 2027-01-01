# Entrywise mass comparison on a projected partial Latin table

[PROOF, provisional finite deduction from the one- and two-slot hypotheses of [crossing substitution §§1,4](../crossing-substitution.md).] This strengthens the diffuse-map consequence of BES §12.844. The comparison below is in unhalved $\ell^1$ on all target triples. Arbitrary atoms are allowed on all three parts. The zero-count case only uses a zero count in the chosen orientation.

## 1. Statement

Let $T$ be a partial Latin table of order $N$, with row, column and label variables $x,y,s$. Write $\nu=N1_T$ and $0\le w\le\nu$. All expectations use independent uniform coordinates except at displayed repetitions. Suppose for each subdensity $w$ a kernel $0\le K_w\le C$, $C\ge1$, has the two properties below with $0\le\epsilon\le1$.

* For any real factors $f(x),g(y),h(s)$ bounded in absolute value by one, the integral of $(w-K_w)fgh$ has absolute value at most $\epsilon$.
* For every $[0,1]$ function $p(x,y)$ one may replace $w$ by $K_w$ in both slots of
$$
          \mathbb E w(x,y,s)w(u,v,s)p(x,v)p(u,y)
$$
at cost at most $\epsilon$. The same kernel must work for all tests at this $w$.

The admissibility in crossing substitution gives these hypotheses with $\epsilon=o(1)$ for fixed $C$. Let $\pi$ be any three maps of the respective vertex sets to the three sets of a target partial Latin table $M$. Write $\lambda,\mu,\rho$ for the three pushforwards of the uniform vertex measures. Put $a=\pi_*(w\,d\mathbb P)$, $b=\pi_*(K_w\,d\mathbb P)$ on the target product.

For $0<\tau\le1$, let $M_\tau$ be the subtable of $M$ consisting of triples whose three coordinate atoms are all at most $\tau$ in their respective measures. Given a label $k$ write $\mathcal B_k(M_\tau)$ for the ordered pairs of **distinct** successful rows at that label in $M_\tau$, requiring both crosses there as well. Define
$$
    W_X=\sum_k\rho_k\sum_{(i,i')\in\mathcal B_k(M_\tau)}
                                  \lambda_i\lambda_{i'} .
$$
Use $W_Y$ with the corresponding ordered column pairs and weights $\mu$. Put $W_\tau=\min(W_X,W_Y)$. Then
$$
 \boxed{\quad
   \sum_{e\in M}|a_e-b_e|
      \le \frac{3\epsilon}{\tau}+C\tau+(C^2\tau)^{1/5}
             +\left[C^2\big(W_\tau+(7+2C^3)\epsilon\big)\right]^{1/6}.
       \quad}                                                      \tag{1}
$$
In particular at $Q_Z^\circ(M)=0$ the left hand side is $O_C(\epsilon^{1/6})$ uniformly in **all** maps and targets, taking $\tau=\epsilon^{5/6}$ or sending $\tau$ to zero at zero error. Thus for arbitrary $D\subset M$,
$$
    a(D)\le C\sum_{(i,j,k)\in D}\lambda_i\mu_j\rho_k
                    +O_C(\epsilon^{1/6}).                          \tag{2}
$$
At zero count, if any one of the three coordinate measures, even just the label measure, has largest atom tending to zero, then $a(M)\to0$ provided $\epsilon\to0$. Indeed the product mass of a partial Latin table is at most the smallest of the three largest atoms, by conditioning on each other pair. A prescribed single diffuse label map thus suffices without assuming diffuse endpoints. A conclusion in the other direction also holds for any chosen comparison kernel by (1).

## 2. Heavy coordinates

Partition $M\setminus M_\tau$ by its first heavy coordinate in a fixed ordering, then by the name of that coordinate. There are at most $3/\tau$ parts. At a fixed name the allowed pairs of the other two names form a partial matching. An arbitrary signed weight $\psi$ of modulus at most one on this matching, zero outside, is an average of products of two real unit-bounded functions of the individual names. Indeed put independent fair signs on the names of one side. At a matched name on the second side use its partner's sign multiplied by the desired weight, and at unmatched names use zero. Averaging proves the assertion. Pull back these two factors and the indicator of the fixed name to the original sets. The one-slot error is at most $\epsilon$ per part, even for the sign of $a_e-b_e$ chosen separately at each triple. This proves the first term of (1). For $M_\tau$, product mass is at most $\tau$ by fixing any two names, so $b(M_\tau)\le C\tau$.

## 3. The light coordinates

Use $w'=w1_{\{\pi\in M_\tau\}}$ and its **own** comparison $K=K_{w'}$. No consistency with $K_w$ is assumed. Let $\gamma=\mathbb E w'$ and $p(x,y)=\mathbb E_s w'(x,y,s)\in[0,1]$ by the Latin property. Set $P(x,y)=\mathbb E_s K(x,y,s)$. For the two-slot expression $Q(w')$ of §1, the hypotheses imply
$$
 Q(w')\ \ge\ \mathbb E K(x,y,s)K(u,v,s)P(x,v)P(u,y)
                    -(1+2C^3)\epsilon
            \ \ge\ C^{-2}\gamma^6-(7+2C^3)\epsilon .              \tag{3}
$$
For the first inequality compare the two slots, then replace crosses one at a time. With the other variables fixed, their other factors split into a product of an $x$ factor, a $v$ factor and a constant, or the analogous pair. Their bounds multiply to at most $C^3$. The one-slot estimate with label factor one controls $p-P$. For the second inequality average with the term exchanging $y,v$ and take the geometric mean. At fixed $s$ this gives the four-cycle integral of $\sqrt{K_sP}$, at least the fourth power of its mean by two Cauchy inequalities. Average in $s$, use $\sqrt K\ge K/\sqrt C$ and Jensen on $P^{3/2}$ as in [independent profiles §4](../independent-profiles.md). This gives $C^{-2}(\mathbb E K)^6$. Since $\gamma\le1$ and $\mathbb E K\ge(\gamma-\epsilon)_+$, the loss is at most $6\epsilon$.

All four positions contributing to $Q(w')$ project into $M_\tau$. Repetitions in the target cost at most $\tau\gamma$, by first choosing a weighted arm and bounding the conditional mass of a second arm with the same row name by the size of that fibre. For distinct projected rows drop all requirements except the label and the two row names of a successful pair, using the pointwise one-endpoint bound on $w'$. This costs at most $W_X$, or $W_Y$ by the same argument with columns. Thus
$$
              \gamma^6\le C^2\tau\gamma+
                             C^2\left(W_\tau+(7+2C^3)\epsilon\right).
$$
For $x^6\le ax+b$ with $x,a,b\ge0$, one has $x\le a^{1/5}+b^{1/6}$ by expanding the sixth power or dividing into the two ranges about $a^{1/5}$. Hence $\gamma$ is at most the last two terms of (1). Adding $b(M_\tau)$ and the heavy error proves (1).

## 4. Scope

For sparse nonzero counts, only successful pairs on the all-light subtable enter $W_\tau$. If its weighted count tends to zero as $\tau\downarrow0$ after taking a limsup over the instances, (1) gives the same qualitative entrywise comparison. In particular localized successes on finitely many fixed positive-mass names do not affect that conclusion. Unweighted subcubic counts alone need not control a normalized restriction to small fibres supporting all successes. The comparison remains qualitative in $N$ without a supplied rate for $\epsilon$. It does not force a good transposition in [crossing single §1](../crossing-single.md).

[Exact arithmetic checks](check_projection_mass.py) include 22,183 map triples with integer-weighted arms and 20,671 signed matching tests. These check the factorization, light-tail product mass and the two separate upper charges for repeated and distinct names. The kernel comparison assumptions are inputs.
