# Three crossed pivots and a Fourier loss on odd fibres

[PROOF, provisional hand proof.] Use the conventions of [ternary descent](ternary-descent.md). All upper bounds below concern the three **crossed** tests on one common mark. There is no assumption of independence between all three central lifts. We do not know that the field threshold is positive.

## 1. Two estimates

Let $a$ be a one-pivot crossed upper bound on the family in question, $L$ an upper bound on the squared fibre moments of the saturated horizontal indicators at each pivot. In particular with any fixed odd derived exponent bound $m>1$ take $a=\Lambda_m$, $L=L_m=\Gamma_2(m)$ by [paired centres §§1–3](paired-centres.md). For odd-order groups one may use unbounded exponents and $L=B_\lambda(a)$ by [ternary descent (8)](ternary-descent.md). Put $\lambda=\chi_{3,1}$ and define
$$
      D_c(a)=\max_{0\le x\le a}
               \left\{x-c\frac{(x-\lambda)_+}{1-2\lambda}\right\},
       \quad
      c_*=\frac34-\frac4{\pi^3}
                     -\sqrt{2}\left(\frac14-\frac2{\pi^2}\right)^{3/2}.
$$
Thus $0.6064<c_*<0.6065$. For a sequence with all three crossed counts vanishing,
$$
        \boxed{\quad \limsup\mathbb E f\le
          \min\left\{L,\ D_{c_*}(a),\
                        \tfrac12(L+D_{2/3}(a))\right\} .\quad}        \tag{1}
$$
In particular whenever $\lambda\ge1/6$ the last entry is at most $(L+\lambda)/2$. For the full family with $3\mid m$ this would give strict loss at the third pivot whenever $L>\lambda$. If $\lambda\ge(1-c_*)/2$ then the second entry is at most $\lambda$, giving equality $\Gamma_3(m)=\lambda$ when $3\mid m$. These implications are conditional. The estimate (1) is unconditional given the indicated input bounds. At $a>\lambda$ the second entry improves the explicit $B_\lambda(a)$ from the two-pivot argument, though it may be larger than $L$.

## 2. A scalar inequality for the absolute Fourier cube

Let $E$ be a subset of a finite abelian group of odd order, $x$ its density and $m_x=\min(x,1-x)$. For normalized Fourier coefficients put $F(E)=\sum_\xi|\widehat {1_E}(\xi)|^3$. We show
$$
        F(E)\le x-c_*m_x,\qquad
        2F(E)\le x^2+x-\tfrac23m_x,\qquad F(E)\le x^2 .             \tag{2}
$$
Set $V=x(1-x)$, $d=|x-1/2|$. Each nontrivial coefficient has magnitude at most
$$
                   \min\left\{m_x,\ 1/3,\ \sqrt{\pi^{-2}+d^2}\right\}. \tag{3}
$$
The first bound follows from complementing. For a character of odd order $n\ge3$ the coefficient is an average of the $n$th roots of unity with weights in $[0,1]$ summing to $nx$. To maximize projection on a fixed direction, use the roots of largest projection, with at most one fractional weight. These are consecutive roots, with the possible fraction at an end. The maximum over all masses comes from a whole consecutive run and is $1/(2n\sin(\pi/(2n)))\le 1/3$, using monotonicity of $\sin(t)/t$.

For $d\le1/(2n)$ we may complement to have $x\le1/2$. Use $(n-1)/2$ whole roots and a fraction $1/2-nd$ of the next. With the next root equal to 1, the sum of those whole roots has real part $-1/2$ and imaginary part of magnitude $\tfrac12\cot(\pi/(2n))$, by geometric summation. The normalized squared length is at most $d^2+1/\pi^2$. For $d\ge1/(2n)$ the square of the maximum over all masses is the sum of the same cotangent term squared after normalization and $1/(4n^2)$. This proves (3).

If $M$ bounds the nontrivial magnitudes, Parseval gives $F(E)\le x^3+MV$. In particular $F(E)\le x^2$, and the deficit from $x^2$ is at least $V(x-1/3)_+$. For $x\le1/2$ this deficit is at least $(x^2-x/3)/2$. For $x\ge1/2$ it is at least $(1-x)(2/3-x)/2$ since $x(x-1/3)\ge(2/3-x)/2$. This proves the second inequality of (2) as well.

For the first inequality it suffices to treat $x\le1/2$, since the nontrivial absolute coefficients are unchanged under complementation and
$$
           (1-x)-(1-x)^3-(x-x^3)=x(1-x)(1-2x)\ge0 .
$$
For $x\le1/3$ use $F(E)\le x^2$. For $1/3\le x\le9/20$ use $M=1/3$, so $(x-F(E))/x\ge(1-x)(2/3+x)\ge737/1200$. The last minimum is attained at $9/20$.

For $0\le d\le1/20$ put $b=\pi^{-2}+d^2$. We have $2b\le V\le4b$. Nontrivial frequencies occur in disjoint conjugate pairs with equal magnitudes. The sum of the squared magnitudes of one representative per pair is $V/2$, and each square is at most $b$. By convexity of the power $3/2$ the largest possible sum of the cubes fills one pair to that cap and places the rest in another pair. Thus
$$
         F(E)\le x^3+2b^{3/2}+(V-2b)^{3/2}/\sqrt2 .                \tag{4}
$$
At $d=0$ the right side equals $(1-c_*)/2$. The last term is nonincreasing with $d$ and $2b^{3/2}$ grows by at most $d^2$, since $3\sqrt b<1$. Meanwhile $x-x^3-c_*x$ grows from its value at $1/2$ by
$$
                  (c_*-1/4)d-\tfrac32 d^2+d^3\ \ge\ d^2 .
$$
This concludes (2). There is no assertion of optimality of the numerical coefficient.

## 3. Averaging over a common mark

Use the saturated indicators of [ternary descent §2](ternary-descent.md). At each fixed projected cell and residue the three events are subsets $E_C,E_A,E_B$ of the same uniform fibre group $H=3Z$ after translations. By [paired centres (2)–(3)](paired-centres.md) the conditional law has two independent inputs and the third is an affine combination of them with unit coefficients. The same holds after including abelian factors of even order in the projected data. Expand the third indicator in characters. The absolute joint probability is at most
$$
               \prod_d F(E_d)^{1/3}\le \frac13\sum_d F(E_d)         \tag{5}
$$
by Hölder, since unit coefficients permute the characters. Equation (5) holds separately at every projected cell. The three functions can have unrelated private dependence on the cell and on their own conserved parameters.

Each $x_d=|E_d|/|H|$ has the law of the appropriate single-pivot fibre mean. Along any subsequence with the relevant means converging put $\mu_d=\lim\mathbb E x_d\le a$. By [ternary descent (7)](ternary-descent.md),
$$
              \liminf\mathbb E m_{x_d}\ge
                       (\mu_d-\lambda)_+/(1-2\lambda).
$$
Use (2) for each term in (5), average, then use the squared-moment bound and pay the $o(1)$ mass outside the three indicators. This proves (1).

The $L$ term can be sharp only if the conditional joint mass nearly attains the pair bound on average. For example, on any sequence attaining $L$, (5) and $x^2-F(E)\ge x(1-x)(x-1/3)_+$ force vanishing probability of each fixed compact subinterval of $(1/3,1)$ at each pivot. This conclusion requires no a priori comparison of $L$ with $\lambda$.

## 4. Stability of the Fourier bound and the third pivot at modulus nine

Use the notation $S_3(m)$ of [finite crossed loss](finite-crossed-loss.md). The following coset assertion is uniform over all finite abelian groups. If $x^2-F(E)=o(1)$ along a sequence, then $E$ has normalized symmetric difference $o(1)$ from the empty set or a single coset of a subgroup.

It suffices by subsequences to keep $x\ge\eta>0$. Each magnitude $v_\xi=|\widehat {1_E}(\xi)|$ is at most $x$ and
$$
                  \sum_\xi v_\xi^2(x-v_\xi)=o(1).                  \tag{6}
$$
The set $B$ of characters with $v_\xi\ge x/2$ has bounded size. All its magnitudes are $x-o(1)$ uniformly, and the total squared mass outside it is $o(1)$. For a uniform point in $E$, each character in $B$ is within $o(1)$ in mean square of a unit constant by the magnitude of its conditional mean. Thus all quotients of two such characters have magnitude $x-o(1)$ on the normalized indicator, proving $B$ is a subgroup eventually. Parseval gives $|B|x=1+o(1)$. If two independent points are uniform in $E$, the probability they lie in the same coset of the annihilator of $B$ is
$$
                        \frac1{|B|}\sum_{\xi\in B}v_\xi^2/x^2
                                    =1-o(1).
$$
Hence one such coset contains almost all of $E$, and its density is $1/|B|=x+o(1)$. This proves the assertion. The averaged version over a field of fibres follows by Markov and the uniform sequential conclusion.

At $m=9$ write $L=L_9$. Then
$$
       \boxed{\quad S_3(9)=L\quad\Longleftrightarrow\quad
                    \Gamma_3(9)=L.\quad}                           \tag{7}
$$
Indeed the reverse implication uses $\Gamma_3\le S_3\le L$. For the forward one take independent indicators maximizing $J_3$ on the finite primitive graphs. Their $J_2$ tend to $L$ also. Apply the averaged assertion just proved at fixed row and residue. On almost all the mass each fibre is approximated by a coset or the empty set. In (3) of [paired centres](paired-centres.md) the relation in any fibre is $t_C+t_A+t_B=0$ on $3Z$, since $9Z=0$. If all three sets on a fibre are the same coset, membership of the first two automatically implies membership of the third because the fibre group has exponent three. For the empty set the analogous probability is zero. Thus using the same actual maximizing indicator at all three normalized readings gives mean $J_2+o(1)$: the comparison with the cosets costs at most three times the mean symmetric difference in the triple probability, and at most twice that difference in the pair probability. There is no need to change the actual horizontal indicators or prove independence for the rounded sets. Each tested crossed probability is $o(1)$, proving (7).

Under the analytic inputs of [paired four](paired-four.md), the two claims in (7) are also equivalent to $\Delta_3(9)=L$. In fact for **every** fixed odd $m$, $\Delta_3(m)=L_m$ implies $\Gamma_3(m)=L_m$. The two-pivot relative bound at $L_m$ gives the [linear crossed loss](../horizontal-factorization.md) at every tested pivot, by using a tested pair containing it. Take a diagonal sequence at that endpoint. The converse follows by inclusion. More generally (8) of finite crossed loss for $j=3$ holds with $\sigma$ replaced by $\min(\sigma,L_m)$, using both relative bounds.

The coset construction in (7) uses the exponent of $3Z$ and the vanishing of the affine error $9w$. Already at $m=27$, for $w=1$ the three lifts all equal to $w$ do not satisfy $z_C+4z_A+4z_B=0$. No higher-precision equivalence with $S_3$ is asserted.

## 5. Checks

[Checker](check_finite_crossed_loss.py), seed 11571168. A rational enclosure by the alternating arctangent series gives $0.6064<c_*<0.6065$. All 43,690 subsets of cyclic groups of odd orders through 15 passed the numerical Fourier inequalities. There were 82 nonempty equality cases at $F(E)=x^2$, precisely cosets by an independent closure test. Of 900 affine triple tests, 361 exceeded the product of means. The tests of the finite inequalities do not verify the limiting conclusions.

**Subsequent comparison.** [Third-pivot rounding §§1–4](../third-pivot-rounding.md) uses the finite low graph and the density $18s$ on $[0,1/3]$ in place of uniform thresholds. I checked the injection from field rows to the other prime rows, the piecewise integral and the sign of the pointwise estimate at $2/3$. For fixed $3\mid m$ it gives
$$
      S_3(m)\le L_m-\tfrac29[(1+b)L_m-\lambda-b\Lambda_m]_+,
                   \qquad b=(1-9\lambda)_+/2 .
$$
Thus the sufficient condition $\lambda\ge1/6$ in §1 for strict loss if $L_m>\lambda$ improves to $\lambda\ge1/9$. This does not supply a lower bound for $\lambda$. The bound with $c_*$ remains a different comparison.
