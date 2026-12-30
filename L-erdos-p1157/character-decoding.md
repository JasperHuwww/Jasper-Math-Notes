# Decoding independent bits by one character

[PROOF, provisional hand proof] Use [reflection encoding §1](reflection-encoding.md), with arbitrary finite abelian groups $W,A$, $b_i:W\to A$ homomorphisms, $R_i:A\to W$ any sections, and independent indices $i,k$ with a common distribution. The readings are independent uniform $t,u,v\in A$ and
$$
                 v'=b_k(R_i(t))+b_i(R_k(u))-v .
$$
Let $I$ have density $\rho=1/2-\epsilon>0$, $\epsilon\ge0$, and let $p$ be the probability that all four readings belong to $I$. Put $s_0=\log_2 |W|$.

## 1. Statement

Let $\chi$ be a nontrivial character of $A$ and put $\alpha=\mathbb E_v1_I(v)\chi(v)$, $\kappa=|\alpha|>0$. Then
$$
 \boxed{\quad \epsilon^2+p/\rho^2\ \ge\
                      \frac{\kappa^2}{1024(1+s_0)} .\quad}         \tag{1}
$$
This has no dependence on the exponent of $A$ or the size of the full group of homomorphisms to $A$. At a fixed lower bound on $\kappa$ we get the order $1/(1+s_0)$ for $p$ at deficits up to a sufficiently small multiple of $1/\sqrt{1+s_0}$. In particular this works for all interval tests on cyclic readings, even with arbitrary lifts. For an interval of length $\rho q$ in a cyclic group of order $q$ take the first character, for which $\kappa=\sin(\pi\rho)/(q\sin(\pi/q))\ge \sin(\pi\rho)/\pi$.

For the direct full Latin hosts with $n=M|W|^3/|A|$ this gives $\Omega(n^3/\log n)$ distinct witnesses when $\rho\ge1/2-c/\sqrt{\log n}$ and $\kappa$ has a fixed positive lower bound, with $c$ small in terms of that bound. The upper half is already covered by reflection encoding when $A$ is cyclic. The finer inverse-power transition of [circle deficit §7](circle-deficit.md) uses restrictions on the lifts.

## 2. A finite inequality for character matrices

Let $G$ be a finite abelian group, $w_j\in G$ for $1\le j\le l$, and $\psi_h$ characters of $G$. Choose arbitrary constants $c_h$ of modulus one. Write
$$
             X_{hj}=\frac14|1-c_h\psi_h(w_j)|^2 .
$$
Then
$$
         \sum_h X_{hh}\prod_{j\ne h}(1-X_{hj})
                      \le 2\log((l+1)|G|) .                     \tag{2}
$$
Here and below $\log$ without a subscript is natural. To see this, take independent uniform bits $B_j$ and store
$$
                   T=(\sum B_j,\ \sum B_j w_j).
$$
Receiver $h$ can compute $Y_h=\prod_j(c_h\psi_h(w_j))^{B_j}$ from $T$. Independence gives
$$
        |\mathbb E(2B_h-1)Y_h|^2
               =X_{hh}\prod_{j\ne h}(1-X_{hj}) .
$$
This is at most $\mathbb E|\mathbb E(2B_h-1\mid T)|^2$ by conditioning and Cauchy. A bit of bias $a$ on the sign scale has entropy at most $\log 2-a^2/2$ by two differentiations of binary entropy. Thus the sum of the last bounds over $h$ is at most
$$
    2(l\log 2-\sum_h H(B_h\mid T))
         \le 2(H(B)-H(B\mid T))=2H(T)\le2\log((l+1)|G|).
$$
This proves (2). The elementary product bound $\prod(1-X)\ge1-\sum X$ gives in particular
$$
                 \sum_h X_{hh}\le2\log((l+1)|G|)
                                       +\sum_{h\ne j} X_{hj}.     \tag{3}
$$

## 3. Application

Put $L(a)=\mathbb E_v1_I(v)1_I(a-v)$ and use the phase
$$
                    c=-\overline\alpha/\alpha .
$$
The Fourier coefficient at $\chi$ of $1_I(v)+1_I(a-v)-1$ equals $\alpha+\chi(a)\overline\alpha$. The absolute mean of this function is $2\epsilon+2L(a)$, so
$$
                   \tfrac14|1-c\chi(a)|^2
                          \le (\epsilon+L(a))^2/\kappa^2.         \tag{4}
$$
On the other hand, if $t,u$ are independent uniform in $I$, then
$$
      \mathbb E\tfrac14|1-c\chi(t+u)|^2
               =\tfrac12(1+\kappa^2/\rho^2)\ge\tfrac12 .        \tag{5}
$$
The independent second input in (5) also treats characters of order two.

Take $l$ independent samples $i_j,t_j,u_j$ with readings uniform in $I$. In $G=W\times\widehat W$ use
$$
 \begin{aligned}
           w_j&=(R_{i_j}(t_j),\chi\circ b_{i_j}),\\
       \psi_h(w,\xi)&=\chi(b_{i_h}(w))\,\xi(R_{i_h}(u_h)).
 \end{aligned}
$$
These are genuine characters and $|G|=|W|^2$. The arguments are the desired sums in (4) off the diagonal, and $t_h+u_h$ on it. Use $c_h=c$ for every $h$. By $0\le L\le 1/2$ the expectation of an off-diagonal entry is at most $(2\epsilon^2+p/\rho^2)/\kappa^2$. Taking expectations in (3) and dividing by $l$ gives
$$
       \tfrac12\le \frac{2\log((l+1)|W|^2)}l
                         +(l-1)\frac{2\epsilon^2+p/\rho^2}{\kappa^2}.
$$
With $l=\lceil 128(1+s_0)\rceil$ the first term is at most $1/4$ since $\log(l+1)\le\log 130+s_0$. This proves (1).

The smallness of $\kappa$ is a real limitation of (4). The hypothesis of a large character cannot be dropped from this proof by Parseval alone.

## 4. A limitation of a variance substitute

There is a tempting extension of the bounded-exponent method of reflection encoding. For $l$ generators $z_j$ take independent uniform bits $B_j$ and try to replace the full subgroup variance in (6) there by
$$
            V=\mathbb E_v\operatorname{Var}_{B}
                                      f(v+\sum B_j z_j).
$$
A bound of $V$ by a constant times $\sqrt l$ times the common hole density, plus the total double-hit errors, **fails** even with zero errors.

Take $q$ a large multiple of $16$, $l=q/8$, $A=(\mathbb Z/q)^l$, and $z_j=e_j$. For $v$ represented by its entries in $[0,q-1]$ set
$$
         f(v)=1_{\{\sum v_i>l(q-1)/2\}},\qquad
                              a_0=(q-1,\ldots,q-1).
$$
The reflection at $a_0$ reverses the centered sum. The hole of size $2\epsilon$ consists exactly of the central level. Every shift by $e_j$ increases the sum by at most one. Since the centered sums are integers, $L(a_0)=L(a_0+e_j)=0$ for every $j$.

The central level has mass $O(1/(q\sqrt l))$. Indeed, expose all but the highest bit of the first $l-1$ letters, by taking each uniformly in $[0,q/2-1]$ and leaving an independent addition of either $0$ or $q/2$. For the last letter to be able to complete the sum, only two consecutive values of the binomial count of additions are possible. Their total probability is $O(1/\sqrt l)$ by the central binomial estimate. The last uniform letter then has exactly one choice.

With probability bounded below exactly one letter equals $q-1$, by the formula $(l/q)(1-1/q)^{l-1}$. Given its position the other letters are independent uniform on $[0,q-2]$. With probability at least $c/\sqrt l$ their sum is within $q/8$ of its own mean. For this, the law is symmetric unimodal since each uniform convolution preserves symmetry and unimodality by differencing consecutive window sums. Chebyshev puts at least half the mass within $q\sqrt l$ of the mean, and a centered subinterval of radius $q/8$ captures at least a constant times $1/\sqrt l$ of that mass by unimodality.

On this event the original centered sum is within $q/8$ of $(q-l)/2$. The new centered sum is positive if the unique maximum stays fixed and negative if it wraps, regardless of the other bits since $l=q/8$. Thus $V\ge c'/\sqrt l$. The proposed upper bound would be $O(\epsilon\sqrt l)=O(1/q)$. This also rules out a linear estimate by the mean square root of the number of forward rises. The example concerns one list of shifts. A subsequent [recursive majority argument](ramsey/directed-sums.md) §§5–6 also obstructs a nonlinear estimate forcing $V=o(1)$ as $\epsilon\sqrt l\to0$. Neither row example gives a family of rare-hit encodings.

## 5. Checks

[DATA] [Checker](code/check_codex_character_decoding.py) tested (4) and (5) at 19238 nonzero Fourier coefficients of marks on cyclic alphabets through order eleven, including 662 characters of order two counted with the marks. It enumerated the complete bit distributions of 693 character matrices on products of two cyclic groups, including repeated columns and offsets outside the character image. It compared each correlation with the product formula and the conditional bias sum with twice the entropy. The estimates are hand proofs, without formal verification.

## 6. A rowwise obstruction without a large character

The second independent reading can also be used on the sending side. Suppose
$$
          \max_{\chi\ne1}|\mathbb E_{t\in I}\chi(t)|\le 1/2.     \tag{6}
$$
Now $A$ can have arbitrary order and exponent. For a base index $i$ define
$$
          g_i=\min_{\chi\ne1}\mathbb E_k
                    (1-|\mathbb E_{t\in I}\chi(b_i(R_k(t)))|^2).
$$
The minimum is taken **separately at each receiver**. For integers $l\ge1$,
$$
       \mathbb E_i (1-g_i/2)^{l-1}
                           \le \frac{16\log |W|}{3l}.            \tag{7}
$$
Consequently for $0<x\le1$,
$$
                    \Pr_i\{g_i\le x\}\le 12x\log |W| .          \tag{8}
$$

To prove this choose a minimizing character $\chi_i$ for each receiver. In (2) use just $G=W$, $c_h=1$, and take
$$
           w_j=R_{i_j}(t_j)-R_{i_j}(u_j),
                     \qquad \psi_h=\chi_{i_h}\circ b_{i_h}
$$
for the independent samples of §3. Since no phase offsets are needed we omit the subset size, so the right side is $2\log |W|$. Given $i_h=i$ the diagonal term $X_{hh}$ has expectation $(1-|\mathbb E_{t\in I}\chi_i(t)|^2)/2\ge 3/8$ by (6). The other entries in its row are independent of it and of one another, with common expectation $g_i/2$. This gives (7). For (8) use $l=\lfloor 1/x\rfloor+1$ and $(1-x/2)^{l-1}\ge1/2$ by Bernoulli's inequality.

For each receiver $i$ and **every** $u\in I$, write $\nu_{i,u}$ for the law on $A$ of the reflection centre
$$
                  a=b_i(R_k(t))+b_k(R_i(u))
$$
for random $k$ and independent uniform $t\in I$. For a probability law $\nu$ put
$$
              g(\nu)=\min_{\chi\ne1}(1-|\mathbb E_\nu\chi|^2),
                          \qquad L(\nu)=\mathbb E_\nu L(a).
$$
Here $g$ is the spectral gap of convolution by the difference of two independent draws from $\nu$, by character orthogonality. We have
$$
             g(\nu_{i,u})\ge g_i,\qquad
             \mathbb E_{i,u} L(\nu_{i,u})=p/\rho^2 .              \tag{9}
$$
The first inequality is Cauchy in $k$, since the term depending on $u$ contributes just a phase at each fixed $k$. Thus $g(\nu_{i,u})\ge 1/(48(1+s_0))$ for every $u$ on a set of receivers of mass at least $3/4$. We may take at least one such pair $i,u$ with $L(\nu_{i,u})\le2p/\rho^2$.

In particular, writing $x_0=1/(48(1+s_0))$, there is a probability law supported on
$$
                \{a:L(a)\le 16p/(\rho^2 x_0)\}
$$
with gap at least $x_0/2$. Indeed condition the last chosen law on this set, discarding probability at most $x_0/8$ by Markov if $p>0$, and zero otherwise. The squared character means change by at most four times the discarded probability. A set of proposed centres lying in one coset of a proper subgroup cannot have this property. This excludes the cyclic row law of [directed sums §6](ramsey/directed-sums.md) as a typical full list of centres under (6), by the character of its two-point factor.

## 7. A sufficient analytic bound

The following question would suffice for the small-deficit extension in the entire reflection model. Does an absolute $C$ satisfy
$$
                  g(\nu)\le C\big(\epsilon^2+L(\nu)\big)          \tag{10}
$$
for finite abelian groups, all marks with $1/4\le\rho=1/2-\epsilon\le1/2$ satisfying (6), and all probability laws $\nu$? If so, (8)–(9) give $\epsilon^2+p/\rho^2\gg 1/(1+s_0)$. When (6) fails the same conclusion already follows from (1), since $\kappa>\rho/2$. The new question involves only one set and one law, with no sections or Latin host. For a single coefficient of size $\kappa>0$, (4) and the variance formula already give $g(\nu)\le 4(2\epsilon^2+L(\nu))/\kappa^2$.

For comparison, a direct spectral bound uses the mean square of $f(v)+f(a-v)-1$ with $a$ drawn from $\nu$. For each nontrivial $\chi$ the expected squared modulus of its coefficient is at least $g(\nu)|\widehat f(\chi)|^2$ by variance in $a$. Hence
$$
          \rho(1-\rho)g(\nu)\le 2\epsilon+2L(\nu)-4\epsilon^2.
$$
This has linear dependence on the deficit. Equation (10) is left as a question.

## 8. Symmetry about one good centre

Suppose $\nu$ is symmetric about $b$, meaning that $2b-a$ has the same law as $a$. We have the uniform bound
$$
                 g(\nu)\ll\epsilon^2+L(\nu)+L(b)
                      \qquad(1/4\le\rho\le1/2).                  \tag{11}
$$
In particular (10) holds if $L(b)\ll L(\nu)$. We make this last condition explicit because a centre of symmetry need not itself be in the support.

Let $\sigma$ be the law of $z=a-b$, symmetric under negation, and let $P$ average translations with the lazy law $\pi=(\delta_0+\sigma)/2$. Its eigenvalues on nonconstant characters are in $[0,1-g(\nu)/4]$, since $\sqrt{1-g}\le1-g/2$. Suppose $g=g(\nu)>0$ and take $l=\lceil 4/g\rceil$. For $f=1_I$,
$$
  (1-e^{-1})\rho(1-\rho)
       \le \langle f,(I-P^l)f\rangle
       =\sum_{r=0}^{l-1}\langle f,(I-P)P^r f\rangle .
$$
For $F=P^r f$ each summand equals
$$
       \tfrac12\mathbb E_{v,z\sim\sigma}
         1_{\{f(v)=0,\,f(v+z)=1\}}\big(F(v+z)-F(v)\big),
$$
with $v$ uniform. This is the symmetric difference formula for the inner product, using the equality of the two directed contributions.

There is a pointwise gradient estimate
$$
             \mathbb E_{z\sim\sigma}|F(v+z)-F(v)|^2
                                    \le \frac{4}{r+1}.
$$
Indeed, for fixed $v$ use $f(v+u_1+\cdots+u_{r+1})$ with independent $\pi$-distributed shifts. The $r+1$ centered single-coordinate conditional means are orthogonal with the same variance $\operatorname{Var}_{u\sim\pi}F(v+u)$, hence that variance is at most $1/(r+1)$. Twice the variance is the mean squared difference on two independent lazy shifts. The two cases of one shift sampled from $\sigma$ and the other fixed at zero have combined probability $1/2$, giving the estimate.

As in reflection encoding §6, every rise starts either in the common set $f(v)=f(b-v)=0$, of mass $2\epsilon+L(b)$, or at a double hit for $b+z$, of mean mass at most $L(\nu)$. Use the gradient bound on the common set and $|F(v+z)-F(v)|\le1$ on the errors. We obtain
$$
         (1-e^{-1})\rho(1-\rho)
               \le 2\sqrt l(2\epsilon+L(b))+\tfrac l2 L(\nu).
$$
Since $l\le5/g$ and $0\le L(b)\le1$, this proves (11).

Thus (1) with an absolute constant in place of its $\kappa$-dependent bound holds for all marks of density at least $1/4$ and at most half if, for example, every $\nu_{i,u}$ in (9) is symmetric about a centre $b_{i,u}$ with $\mathbb E L(b_{i,u})\ll p/\rho^2$. To see this, average (11) and apply (8)–(9) under (6), and otherwise use (1) directly. Even the symmetry hypothesis can be weakened to a bound on the cost of the reflected law. Symmetrize $\nu$ with its reflection about $b$. The gap of the mixture is at least $g(\nu)$ by convexity of squared modulus. This replaces $L(\nu)$ on the right of (11) by $\mathbb E_\nu(L(a)+L(2b-a))/2$ without changing the conclusion.

## 9. A bound by individual orders

A second sufficient condition follows by using the subgroup proof on a random list. For a fixed $b\in A$ write $r(a)$ for the order of $a-b$. Then
$$
 g(\nu)\ll (2\epsilon+L(b))^2\,\mathbb E_\nu r(a)^2
                            +\mathbb E_\nu r(a)L(a)               \tag{12}
$$
in the same density range. In fact for each nontrivial $\chi$ the probability of $\chi(a-b)\ne1$ is at least $g(\nu)/4$ by
$\mathbb E|\chi(a-b)-1|^2\ge g(\nu)$. For $l=\lceil4/g(\nu)\rceil$ independent samples the subgroup $H$ of their translated values thus kills each nonconstant Fourier mode under coset averaging with probability at least $1-e^{-1}$. On average $\|f-E_H f\|_2^2\ge(1-e^{-1})\rho(1-\rho)$. Now apply [directed sums (2)](ramsey/directed-sums.md) to the same list and take the expectation. The upper bound is
$$
       (2\epsilon+L(b))\sqrt{l\,\mathbb E_\nu r(a)^2}
                                      + l\,\mathbb E_\nu r(a)L(a).
$$
This proves (12), with zero gap trivial. At bounded exponent one can take $L(b)\le L(\nu)$, proving (10) with an order-dependent constant. The direct application of §6 avoids a factor involving $|\operatorname{Hom}(W,A)|$ even for bounded exponents and growing generator numbers.

[DATA] The checker also tested 8168 lazy cyclic laws through order thirteen for the exact directed inner product, seven pointwise gradient bounds per site and the linear spectral estimate of §7.
