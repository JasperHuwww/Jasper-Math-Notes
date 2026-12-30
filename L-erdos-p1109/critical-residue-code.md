# Recovering integer vertices, sums and differences at the energy error scale

> **Later status.** The [growing-band bound](growing-rank-gap.md) now excludes the nested near-size hypothesis used here. The conditional coding argument is retained for reuse. It is not an input to that bound.

Local proof draft. The collaboration thread proposed the entropy bounds for rare erroneous predictions, the comparison on the projected equation, and extra information given a subset of the four histories. We give a common proof, with an explicit symbol for the error description and a conditional estimate for both full endpoints of a random edge.

## 1. Notation and claims

Use the hypothetical regime and the extended increasing list in [two full shifts, §§1, 7–8](two-full-shifts.md). Let $L=\log(2N)$, $\ell=\log L$, $n=L/\ell$, $m=8/11$, and
$$
 \Delta=L/\ell^2=n/\ell .
$$
Here $0<t<1/2$ is fixed, $\beta=\beta_t$, $\alpha=(3-\beta)/4$, and $X$ denotes the integer vertex of law $\mu$. The law $\Pi$ on $X_1+X_2=X_3+X_4$ is the normalized product of $\mu^\alpha$ on that equation. We have $H_\Pi(\mathbf X)=(3-\beta)H_\mu(X)+F_B(\beta)$, where $B$ is its positive support and $F_B(\beta)=(\Psi(b(t))+o(1))\Delta$. Our notation for restriction to a subset of the list is
$$
 Y_J(x)=(x\bmod p^2)_{p\in J},\qquad \mathbf Y_J=(Y_J(X_i))_{1\le i\le4}.
$$
The full list determines $X$ exactly. We produce a sublist $D$ of the same size as the information-bearing list to within $o(\Delta)$ added primes. For every fixed $t\le x<y\le1/2$ it has $(m(y-x)+o(1))n$ members in $(xL,yL]$. Write $Z=Y_D$ and $\mathbf Z=\mathbf Y_D$. Then
$$
 \begin{split}
 H_\mu(X\mid Z(X))&=o(\Delta),\\
 H_\Pi(X_1-X_3\mid Z(X_1-X_3))+
 H_\Pi(X_1+X_2\mid Z(X_1+X_2))&=o(\Delta). \tag{1}
 \end{split}
$$
In each case an additional integer of entropy $o(\Delta)$ suffices for exact recovery. Further, for every deterministic subset $J\subseteq D$ and each slot $i$,
$$
 I_\Pi(X_i;\mathbf Y_J\mid Y_J(X_i))=o(\Delta). \tag{2}
$$
All estimates here are at the smaller scale $\Delta$, needed to retain saturation of $F_B$ when restricting to an event. A conditional entropy estimate by itself need not make the most likely value a successful prediction with probability tending to one.

## 2. A small conditional entropy at the point steps

Use the notation $H_p^*,d_p,\gamma_p,V_p$ of [the local entropy comparison](two-full-shifts.md) for the extended increasing order. In particular
$$
 \sum_p\gamma_p=o(\Delta),\qquad
 d_p=(3-\beta_p)H_p^*+4K_0 b_p^*-H_{4,p}, \tag{3}
$$
where $H_{4,p}$ is the entropy of the four residues at this step given the four preceding histories. Include every type (i) prime and all primes with $\gamma_p\ge\tau$ in $D$, for a sufficiently small fixed $\tau>0$. There are $o(\Delta)$ additional primes by (3). For any remaining step, take a fixed mode of the row $\eta=\mathcal L(Y_p\mid V_p)$ for each own history. Let $E$ be the event of a mistake and $u=\Pr(E)\le C\gamma_p$ by [§2.2 there](two-full-shifts.md). Put $H=H_p^*$. We claim
$$
 H_{4,p}\le O(u)+18 u^{2\alpha-1}H . \tag{4}
$$
For $u=0$ this is immediate. Otherwise condition on the four pasts. They determine the prediction tuple. When that tuple violates the residue equation, at least one error occurs, so this set of pasts has probability at most $4u$. There one can specify the pattern of errors at bounded cost. On all other pasts a single error is impossible. The probability of any errors on these pasts is at most $6u^{2\alpha}$ by the original four-indicator inequality on each pair of vertex error events. A flag for this case costs at most $h_2(6u^{2\alpha})=o(u)$ on average by Jensen, taking the flag to be zero on the previously handled pasts. After this flag, specifying the pattern costs $O(u)$. These calculations bound conditional entropy in nats, without any integer rounding of code lengths.

For each erroneous slot put $S_i=-\log\eta_i(Y_p(X_i))$ using its own predictive row, and put $S_i=0$ for correct slots. When there is an error, specify at bounded cost the index of an erroneous slot of largest surprisal. Record all other erroneous values. The omitted one follows from the additive equation. Conditional on the histories, pattern and index, the entropy of the recorded values is at most the expected sum of their surprisals, by comparison to the product of their own rows. This works even though the recorded set is chosen adaptively. The sum is at most three times the second-largest $S_i$. For $z\ge0$, the probability this second-largest value exceeds $z$ is at most $6\Pr(S_1>z)^{2\alpha}$ by the same two-slot inequality. Its integral is at most $6u^{2\alpha-1}H$ since $\mathbb E S_1\le H$. This proves (4).

Take $\tau$ small enough to absorb the last term of (4) into $(3-\beta_p)H$ in (3). We obtain
$$
 \sum_{p\notin D} H_p^*\ll\sum_{p\notin D}\gamma_p=o(\Delta). \tag{5}
$$
The full-list injection and the chain rule, revealing $D$ first, give the first assertion of (1). For a finite variable $W$ given data $Y$, let $U$ be the rank starting at one of its value in decreasing order of conditional mass, resolving ties deterministically. Then $W$ is a function of $Y,U$ and
$$
 H(U)\le 2\mathbb E\log U+\log\!\sum_{k\ge1} k^{-2}
 \le 2H(W\mid Y)+O(1).
$$
The first bound uses a reference probability proportional to $k^{-2}$ and the second uses $k\Pr(W=w\mid Y)\le1$ at rank $k$. Thus $X$ itself can be recovered with the claimed residual entropy. For instance a single rank of mass $\exp(-o(\Delta))$ or more gives an injective restriction of $Z$ still attaining $\Psi(b(t))$ by [one-slot restriction](nested-prime-laws.md).

## 3. Comparing with the entire equation on the product

Write $G=\prod_{p\in D}\mathbb Z/p^2$, $\lambda=\mathcal L(Z(X))$ and
$$
 g(z)=\lambda(z)^\alpha\prod_{p\in D} w_p(z_p),\qquad
 C_G=\mathcal E_G(g).
$$
The weights $w_p$ are the penalties in [prefix entropy, §2](prefix-entropy.md), extended to the appended primes as in [two full shifts, §8](two-full-shifts.md). Then
$$
 \log C_G\le\sum_{p\in D}(\beta-\beta_p)_+\log(p^2)
      \le F_B(\beta)+o(\Delta). \tag{6}
$$
Indeed at the local exponent $\beta_p$ the weighted optimum is at most one by the same argument as prefix (4), also for appended primes since $\log p=\ell+O(1)$. At $\beta$ the norm comparison costs at most the displayed positive-part term. Tensorize by first fixing all but one coordinate of the four labels, using Fourier Hölder on the four slices and bounding each by its individual weighted optimum times the fourth power of the unweighted row norm. Iterate on the row norms. The resulting total unweighted input norm is one. For the second inequality use $\ell^2(\beta-\beta_p)=a\log(p/(tL))+o(1)$ and the limiting count in every interval from [the prefix law](prefix-entropy.md). Type (i) in the fixed-cutoff classification gives the same proportions since the sum of $\gamma_p$ is $o(n/\ell)$ and the conditional entropies on either type divided by $2\ell$ tend to one or zero outside $o(n)$ primes. The appended list costs $o(n)/\ell=o(\Delta)$. After normalization by $\Delta$ the sum tends to $2ma\int_t^{1/2}\log(x/t)\,dx=\Psi(b(t))$.

Let $\Pi_G$ be the probability proportional to $\prod_i g(z_i)$ on the group equation. By (1) for vertices, $H_\Pi(\mathbf X\mid\mathbf Z)\le4H_\mu(X\mid Z(X))=o(\Delta)$. Consequently
$$
 \begin{aligned}
 D_{\rm KL}(\mathcal L_\Pi(\mathbf Z)\Vert\Pi_G)
  &=(3-\beta)H(\lambda)+4K_0\sum_{p\in D} b_p^*
       +\log C_G-H_\Pi(\mathbf Z)\\
  &=o(\Delta). \tag{7}
 \end{aligned}
$$
Here (6) gives the upper bound and nonnegativity gives the reverse. In particular $\log C_G=F_B(\beta)+o(\Delta)$.

Under $\Pi_G$, conditional on $g_0=z_1-z_3=z_4-z_2$, the two starts $z_3,z_2$ are independent with the same conditional law. The chain rule for (7) therefore implies
$$
 I_\Pi(Z(X_3);Z(X_2)\mid Z(X_1-X_3))=o(\Delta).
$$
Put $h=X_1-X_3$. Either start together with $Z(h)$ gives both residues of its edge, so $H(h\mid Z(X_i),Z(h))\le2H_\mu(X\mid Z(X))$ for $i=2,3$. Use
$$
 H(W\mid C)\le I(A;B\mid C)+H(W\mid A,C)+H(W\mid B,C),
$$
by expanding $I(A;W,B\mid C)$ in two orders. This proves the difference claim in (1). Given $z_1+z_2=z_3+z_4$, the two first slots of the two pairs are similarly independent under $\Pi_G$, giving the sum claim. Rank encoding applies to these variables as well.

## 4. Every deterministic sublist

Order the complete list with $J\subseteq D$ first, then $D\setminus J$, then its complement, allowing arbitrary permutations inside the parts. The sum of **positive** changes of entropy increments on $D$ is at most the original $\sum_{p\in D} I(Y_p;V_p)=o(n)$. This uses [the type (i) bound](two-full-shifts.md) and pays $O(\ell)$ on each of $o(\Delta)$ extra primes. The sum of the **new** increments on the complement is just $H(X\mid Z(X))=o(\Delta)$. Thus the total positive change is $o(n)$. Since the sum of changes is zero and $\beta-\beta_p=O_t(\ell^{-2})$, identity (7) of [prefix entropy](prefix-entropy.md) gives $\sum d_p=o(\Delta)$ in the new order too, uniformly in $J$.

Fix a step and the four preceding histories. Replace the reference rows in the local array of that identity by the four actual one-slot conditional marginals given **all** the histories. Its mass is still at most one by local Fourier Hölder. Subtract the new log comparison from the old and average. This gives
$$
 \alpha_p\sum_{i=1}^4 I(Y_p(X_i);\text{four pasts}\mid\text{own past of slot }i)
 \le d_p.
$$
Summing on just the steps after $J$ bounds the desired information (2) by the chain rule and the full-list injection. For instance we also have
$$
 I_\Pi(X_1,X_3;\mathbf Y_J\mid Y_J(X_1),Y_J(X_3))
 \le I_\Pi(X_1;X_3\mid\mathbf Y_J)+o(\Delta).
$$
This follows by expanding the two conditional pair entropies, bounding the initial one by the two individual entropies, and using (2). The extra mutual information on the right is not discarded. No independence of arbitrary pairs from the remaining histories follows just from (2).
