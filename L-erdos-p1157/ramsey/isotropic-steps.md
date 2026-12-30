# An audit and sharper isotropic step laws

[PROOF, provisional, independent audit wanted] This checks [round 4, small subgroups](../audits/codex/round4-small-subgroups.md) and gives two further sufficient conditions for cubic square counting. The correction to the whole-support assertion in [round 4 deductions §1](../audits/codex/round4-deductions.md) is valid. In the random example, the difference between the largest possible size and one dimension less is material.

## 1. Assertions

Fix an odd prime $p$. Let $V=\mathbb F_p^m$, $Z=\mathbb F_p^k$, and let $\beta:\bigwedge^2V\to Z$ be linear. Use the group
$$
      (x,z)(y,w)=(x+y,z+w+\beta(x,y)/2),\qquad N=p^{m+k}.
$$
The cocycle identity follows by bilinearity, powers are scalar multiples, and the commutator is $(0,\beta(x,y))$. Write $U$ for an isotropic subspace of $V$, so its full preimage $U\times Z$ is abelian. Every abelian subgroup is contained in such a full preimage by taking its image in $V$.

* For a uniform random $\beta$ with $m=k^2$, with probability tending to one the maximum isotropic dimension is $2k-3$. The union of **all** subspaces attaining this maximum has uniform measure $o(1)$ in $V$. However, take a uniform isotropic subspace of dimension $2k-4$ and a uniform point of its full preimage. This law on the group has total variation distance $o(1)$ from uniform, with probability tending to one in $\beta$.
* For a deterministic family put $R=\min_{\lambda\in Z^*\setminus\{0\}}\mathrm{rank}(\lambda\beta)$ with $k\ge1$. If $R/k\to\infty$ there is a law on abelian subgroups giving a uniform element within $o(1)$ total variation of uniform on the group. The quantitative estimate in §4 needs only a sum of rank weights.

Both conclusions imply $\Omega_\delta(N^3)$ matched squares on **exactly seven** points in every subset of density at least $\delta$ in the multiplication table for large orders. Neither hypothesis holds for all groups of class two.

## 2. First-vector and coefficient audit

Every $t$-space has the same number of ordered bases, and every $t$-space containing a given $x\ne0$ has the same number of bases beginning at $x$. To see the second assertion, choose the remaining vectors successively outside the spans of sizes $p,p^2,\ldots,p^{t-1}$. These counts do not involve $\beta$. Thus the conditional fractions in the source audit can equally be taken on the respective Grassmannians with uniform measures. For a fixed $t$-space the probability of isotropy over the random map is $\rho=p^{-k\binom t2}$, by extending a basis of its exterior square.

Let $F_x$ be the fraction of $t$-spaces through $x$ which are isotropic. Put $\varepsilon=\mathbb E_{x\ne0}|F_x/\rho-1|$. For $\varepsilon<1$ we have $\bar F=\mathbb E F_x\ge\rho(1-\varepsilon)>0$. The first vector of a uniformly chosen isotropic frame has relative density $F_x/\bar F$ with respect to the uniform nonzero vector. Its total variation distance from that measure is
$$
      \frac{\mathbb E|F_x-\bar F|}{2\bar F}
                   \le\frac{\varepsilon}{1-\varepsilon}.          \tag{1}
$$
This compares **relative** errors. For every fixed nonzero coefficient vector $a$ the random point with coefficients $a$ in that frame has this same law. Indeed the change of basis with first column $a$ permutes the allowed frames, with no change in their probabilities. The zero coefficient has probability $p^{-t}$. The discrepancy of the zero probabilities from uniform on $V$ is $p^{-t}-p^{-m}$. Therefore the total variation error is at most that discrepancy plus (1). The independent uniform central coordinate does not change it.

The original second moment uses just the event of a larger intersection and a worst-case factor $1/\rho$. In the quotient by the fixed line the expected number of nonzero vectors in the intersection is $(p^{t-1}-1)^2/(p^{m-1}-1)$, by the inclusion probability of an individual nonzero vector. This times $1/\rho$ indeed tends to zero at $t=\lfloor k^{1/4}\rfloor$. Thus the earlier argument passes, including the use of Markov for the average over $x$. No independence between different $x$ is needed.

## 3. Near the maximum dimension

The number of $r$-spaces in an $n$-space is between $p^{r(n-r)}$ and $C_p p^{r(n-r)}$, where $C_p=\prod_{j\ge1}(1-p^{-j})^{-1}<\infty$. Count ordered bases and divide by the number of ordered bases in dimension $r$. The bounds follow by pairing the numerator and denominator factors in the resulting product.

Let $D$ be a fixed subspace of dimension $d=0$ or $1$. Write $F_D$ for the fraction of $t$-spaces through $D$ which are isotropic. For two independent such spaces $U,U'$ put $J=\dim(U\cap U')$. For $j\ge d$,
$$
      \Pr(J\ge j)\le C_p^2 p^{-(j-d)(m-2t+j)}.                   \tag{2}
$$
In $V/D$ choose a $(j-d)$-space in $U/D$ and require $U'/D$ to contain it. The two exponents in the union bound are $(j-d)(t-j)$ and $-(j-d)(m-t)$.

By choosing a basis for the intersection and extending on the two sides, one sees
$\bigwedge^2U\cap\bigwedge^2U'=\bigwedge^2(U\cap U')$.
Extend the combined independent list to a basis of $V$ and compare the two lists of wedge pairs. The joint probability of isotropy over $\beta$ is therefore exactly $\rho^2p^{k\binom J2}$. Consequently
$$
   \mathbb E_\beta (F_D/\rho-1)^2
     \le C_p^2\sum_{j=2}^t p^{-(j-d)(m-2t+j)+k\binom j2}.        \tag{3}
$$
This handles both the denominator and the planted first-vector count.

For $m=k^2$ the exponent is convex in $j$ once $k>2$, so it is bounded by the larger endpoint value. At $j=2$ it is $-(2-d)(k^2-2t+2)+k$. At $j=t$ it is
$$
    \begin{cases}
       -t(m-t-k(t-1)/2)=-3t,& d=0,\quad t=2k-3,\\
       -(t-1)(m-t-kt/2)=-4(t-1),& d=1,\quad t=2k-4.
    \end{cases}
$$
Thus the sum tends to zero in both cases. With $d=0$ this proves existence at $t=2k-3$ with high probability. With $d=1$ the estimate is uniform over the chosen line. Take the average over nonzero $x$, Cauchy and Markov, then use §2 to obtain the asserted step law at $t=2k-4$.

For $r=2k-2$ the expected number of isotropic $r$-spaces is at most
$$
       C_p p^{r(m-r-k(r-1)/2)}=C_p p^{r(2-k/2)}=o(1).
$$
This excludes that and every larger dimension with high probability. At $t=2k-3$ the expected number is at most $C_p p^{3t}$. The expected fraction of points covered by **all** of them is at most $C_p p^{4t-m}=o(1)$. Markov finishes the proof. In particular with high probability every law concentrated on maximum-order abelian subgroups gives a step at total variation distance $1-o(1)$ from uniform. Reducing the order of the subgroups by a factor $p$ suffices for the successful law above.

## 4. A deterministic sufficient condition

Define
$$
      \sigma=\sum_{\lambda\ne0}p^{-\mathrm{rank}(\lambda\beta)},
          \qquad e_t=\sigma\sum_{i=0}^{t-1}p^{2ik}.               \tag{4}
$$
Whenever $e_t<1$, there is a subgroup mixture with step error at most $p^{-t}+e_t$. This estimate is for a **fixed** $\beta$.

Draw a first vector uniformly from $V$, including zero, and thereafter draw each new vector uniformly from
$$
             W_i=\{v:\beta(v_j,v)=0\ (1\le j\le i)\}.
$$
At each prefix insist that the $ik$ functionals $\lambda_a\beta(v_j,\cdot)$, with $\lambda_1,\ldots,\lambda_k$ a fixed basis of $Z^*$, are independent. Treat a loss of independence as failure. Up to failure the codimension of $W_i$ is $ik$, and the dimension of the span $L_i$ of the functionals is $ik$.

At the next step failure implies that for some $\lambda\ne0$ the linear map $v\mapsto\lambda\beta(v,\cdot)$ takes the chosen vector into $L_i$. Its preimage of $L_i$ in the whole space has at most $p^{m-\mathrm{rank}(\lambda\beta)+ik}$ elements. Divide by $|W_i|=p^{m-ik}$ and sum. The conditional failure chance is at most $p^{2ik}\sigma$. Thus the total failure chance is at most $e_t$.

Conditional on success the law on frames is uniform, since each surviving tuple had probability $\prod_{i=0}^{t-1}p^{-(m-ik)}$. The terminal independence of all functionals implies independence of the $v_j$ and includes all prefix tests. It is invariant under invertible changes of the frame basis, as is isotropy. Thus the conditional law of every fixed nonzero linear combination is the conditional first-vector law. This law is within $e_t$ of uniform on $V$ by conditioning the original uniform first draw on success. Adding the zero coefficient and the independent central coordinate proves the estimate. In particular
$$
                       e_t\le t\,p^{(2t-1)k-R}.                  \tag{5}
$$
For $R/k\to\infty$ one can take $t=\lfloor R/(4k)\rfloor$ eventually. The argument is distributional and does not require the group of automorphisms preserving $\beta$ to be transitive on any set of nonzero vectors.

## 5. Counting transfer

For a fixed abelian subgroup $H$, two independent uniform starts and a uniform step in $H$, condition the starts on two left cosets of $H$. A fraction at least $\delta/2$ of the resulting pairs have relative density at least $\delta/2$. The abelian input of [abelian steps §1](../abelian-steps.md) gives a common positive lower bound for the average square test, including the identity. Averaging over $H$ retains the bound. The square test at fixed step takes values in $[0,1]$, so the transfer to a uniform group step costs at most the total variation error. Equivalently a law $\nu$ of error $\eta$ satisfies $\nu\{\nu(g)>A/N\}\le\eta/(1-1/A)$ for $A>1$, verifying (3) there. Remove the identity at cost $1/N$ under the uniform law. Every remaining step has odd prime order, so its two rows, two columns and three entries are all distinct within their respective parts. The multiplicity of an unordered set is bounded by the number of orderings of its four cells.

## 6. Finite checks

[DATA] [check_isotropic_steps.py](check_isotropic_steps.py) used integer and rational arithmetic over $\mathbb F_3$. It checked 2,970 fraction tests, 19,023 ordered subspace pairs, 144 point laws, 1,072 prefixes, 24 coefficient tests and 193,920 admissible pairs. It also checked the endpoint comparisons in §3 on 188,784 exponents for $6\le k\le309$. The small cases test the counting formulae, not the limiting probabilities.
