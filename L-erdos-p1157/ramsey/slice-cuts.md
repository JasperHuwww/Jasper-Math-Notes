# Two rectangle tests for a retained list

[JOINT PROOF, provisional hand proof] We work at half density with $N=o(n^3)$ and $K_+=o(1)$ at output part $Y$, as in [cycle bias §1](cycle-bias.md). This is a sufficient condition for the polynomial tail after up to one third deletion. It allows substantial mass on two consecutive omitted arcs. Its hypotheses concern the actual occurrence mask measured against the entire list.

## 1. Statement

Use the original uniform law on occurrences
$$
 \tau=((a,s,t),(r,b,t),(r,s,c)),\qquad F(a,b)=G(a,c)=H(b,c)=0.
$$
Write $M_0=(1/8+o(1))n^3$ for the list size. Use weights $0\le w_\tau\le1$, $p=\mathbb E w$, $e=1-p$, and $m_w$ for the sum of weights at each tip $(a,b,c)$. Set
$$
 S=\mathbb E w Q_\tau,\quad Q_\tau=2\mathbb E_x F(x,b)g(a,P_b x)g(x,c),
 \qquad\theta=\frac{\mathbb E w\log^+m_w}{\log v_*},\qquad
 v_*=\frac n{1+N/n^2}.
$$
The logarithm at zero is taken to be zero. All these expectations use the original denominator.

Each of $a,b,s$ and $t,b,s$ is a key. At $j=a$ or $j=t$ put $W_j(b,s)=w_\tau-p$ on present keys and zero elsewhere. Use separate tables for the two choices of key, even when the parts are identified. Define
$$
 \Delta_a=\mathbb E_a\sup_{|\alpha|,|\beta|\le1}
      |\mathbb E_{b,s} W_a(b,s)\alpha(b)\beta(s)|,
 \qquad
 \Delta_t=\mathbb E_t\sup_{|\alpha|,|\beta|\le1}
      |\mathbb E_{b,s} W_t(b,s)\alpha(b)\beta(s)|.
$$
These are uniform measures on the full parts. Each maximizing rectangle test can depend on the fixed index. Indicator tests give an equivalent vanishing condition by splitting signs and integrating level sets. Use $\Delta_c,\Delta_r$ analogously after transposition.

Suppose $\liminf p\ge p_0\ge 2/3$ and either $\Delta_a+\Delta_t=o(1)$ or $\Delta_c+\Delta_r=o(1)$. Write
$$
 u(p)=2e^2-4e^3/3,\quad z(p)=(2p-1)/3,\quad g_4(z)=2z^2/(4+z),
$$
$$
 \mathcal D(p)=\tfrac12\left[
    p^2/3+e^2-\tfrac35\left(1729/7776+5u(p)/4\right)+g_4(z(p))\right].
$$
Then
$$
 \boxed{\qquad 2.867\sqrt{\theta/p}\ \ge\ \mathcal D(p_0)-o(1).\qquad}      \tag{1}
$$
In particular for a retained list, use its own multiplicities. For every fixed $C>0$ the lower limit of its **original mass** at tips with $m_w>Cv_*^\gamma$ is positive whenever $\gamma\ge0$ and $2.867\sqrt\gamma<\mathcal D(p_0)$. The same holds for the weighted mass with fractional masks. Two choices are
$$
\begin{array}{c|c|c}
 p_0 &\mathcal D(p_0)&\gamma\\ \hline
 3/4&6713/259200&1/12500\\
 2/3&1067/959040&1/7000000 .
\end{array}                                                       \tag{2}
$$
The hypotheses are sufficient only. They are invariant under changing $o(M_0)$ weights. In particular one may use them on a retained list before testing which of its tips are large. There is no assumption on a hypothetical independent thinning at the same density.

## 2. The two products use different keys

Assume $\Delta_a+\Delta_t=o(1)$ and use the fresh uniform $z$, with $\chi=H(b,z)$, $x=T_bz$ on activation and $L=g(a,z)$. As in [square baselines §2](square-baselines.md) put
$$
 X_\tau(x)=\begin{cases}f(x,s)&g(x,t)=1,\\ h(s,z)&g(x,t)=-1,\end{cases}
 \quad B_w(a,z)=\mathbb E_{\tau\mid a}2\chi w_\tau X_\tau(x).
$$
Use zero off activation. In uniform measures on $a,z$ we have
$$
 \boxed{\quad \|B_w-p B_1\|_1\le 8(\Delta_a+\Delta_t)+o(1).\quad}          \tag{3}
$$
Indeed compute the difference with $w-p$ and use $8/n^2$ per occurrence on each row, at a negligible integrated cost by the full row degrees of [hidden centres §2](hidden-centres.md). In $2X=f+h+g(x,t)(f-h)$ the two linear terms vanish in integrated absolute mean by the cuts of $f,h$ at fixed $a,b$, since $s$ occurs at most once and activation maps $z$ injectively to $x$.

Test against any $|\Phi(a,z)|\le1$. In the first product relabel $z=P_b x$. The integral with the factor 8 removed is
$$
 \mathbb E_{a,x}\mathbb E_{b,s} W_a(b,s)
      \big[F(x,b)\Phi(a,P_b x)\big]\big[f(x,s)g(x,P_s a)\big].
$$
For the second product keep $z$ and change the key to $t,b,s$. At each $s$, $a\mapsto t=P_s a$ is injective where used. Before the subtraction the integral without the factor 8 is
$$
 \mathbb E_{t,z}\mathbb E_{b,s} W_t(b,s)
       \big[H(b,z)g(T_b z,t)\big]\big[\Phi(T_s t,z)h(s,z)\big].
$$
All brackets have modulus at most one with unused terms set to zero. This proves (3). No estimate of the cut norm of a product of two general matrices with small cut norm is used.

Let $d_{ij}$ be the clipped skew input bias in [vertex signs §2](vertex-signs.md), and $D_a=\mathbb E_j |d_{aj}|$, $D_X=\mathbb E_a D_a$. Use primes for the transpose with $D_Z=\mathbb E_z D'_z$. By (3) and [hidden centres (3)](hidden-centres.md),
$$
             |B_w(a,z)|\le p(D_a+D'_z)/2+o_{L^1}(1).
$$
The majorant has a finite list of row approximants at any fixed accuracy, by binning $D_a$. With $f_4(z)=z-g_4(z)$, this gives
$$
 \boxed{\quad S\le \frac p2\big(.60D_X+f_4(D_Z)\big)
                        +2.867\sqrt{p\theta}+o(1).\quad}             \tag{4}
$$
For precision, in [joint profiles §1 (2)](joint-profiles.md) replace the majorant (1) there by the one just obtained. The comparison $L\mathbb E_{\tau\mid a}wY\ge B_w$ with $Y=2\chi g(x,c)$ is unchanged by bounded domination. On a violating row bin, the retained row proportion is bounded below, the law is weighted by $w$, and the terminal conditional law at the row is unchanged after selecting the light posterior. All integrated errors, including the one in (3), remain negligible at fixed bin, posterior and opposite-branch cutoffs. The row majorant is divided by the row retention and multiplied back on returning to original denominators. In this application use [label cycles (9)](label-cycles.md) on the constant one and on $D'_z$ in the same bin. They pay $.60$ and $f_4(D_Z)$ respectively for the two median integrals. The complementary tilt and averaging are exactly as in joint profiles (2). The scalar $p$ in front of both terms is the original global fraction. This does not estimate the cost of the omissions on a separately optimized posterior.

## 3. What the symbol rectangles give in the two directions

Use the original cycles, conditional agreement probabilities $q_X,q_Z$ and three signs of [cycle bias §2](cycle-bias.md). Write $S_O=\mathbb E w q_O$ for $O=X,Z$. Then
$$
     2S=S_X+S_Z+o(1),\qquad q_Z\ge |d'_{tc}|-o_{L^1}(1).
$$
We record two distinct uses of $\Delta_t$. No analogous assumption will be made at $r$.

**Preserving the transposed bias.** By [angle Gram (2)](angle-gram.md) on the transposed cells with common coordinate $t$,
$$
 -d'_{tc}=\mathbb E_z u'_{tb}(z)u'_{ts}(z)+o_{L^1(\tau)}(1),
 \qquad u'_{tb}(z)=h(b,z)g(T_b t,z).
$$
Indeed the cross cell at the other two endpoints is $(r,s,c)$. Each fixed positive integer power of the displayed Gram entry is an integral of bounded product tests in $b,s$ at $t$, using independent copies of $z$. A constant is also such a test. Approximate absolute value uniformly on $[-1,1]$ by a fixed polynomial before passing to the limit. This shows
$$
           \mathbb E w|d'_{tc}|=p\,\mathbb E|d'_{tc}|+o(1)
                                  =pD_Z+o(1).                     \tag{5}
$$
The second equality uses the cancellation of the skew tilt in the full law of [cycle bias §2.1](cycle-bias.md). In particular $S_Z\ge p D_Z-o(1)$.

**Counting paths in both orientations.** Put $D=1-w$. With subscripts $1,2,3$ on consecutive arcs of a uniform cycle, use
$$
 H_O=\mathbb E D_1D_2,\qquad J_O=\mathbb E D_1D_2D_3 .
$$
At a symbol $t$ in orientation $X$ the actual arc matrix on active labels is precisely the support of the key $t,b,s$ up to the negligible angle errors. Thus the omitted matrix differs in cut from $e$ times the full arc matrix by $o(n^2)$ in mean over $t$. Telescoping the product on two or three arcs of a cycle works by freezing the third vertex of the replaced arc. This gives
$$
       H_X=e^2+o(1),\qquad J_X=e^3+o(1).
$$
In addition, the outgoing omitted fraction is $e+o_{L^1}(1)$ over actual cells. Indeed use the all-ones test on $s$ and the signs of row sums on $b$ at each $t$. The sum of absolute degree errors is $o(n^3)$ and full outdegrees are $n/4+o(n)$ in cell mean. These outgoing fractions are **identical** in the other orientation by the common middle cell. Replacing the closing arc by its cut value in the $Z$ orientation as in [cycle transport §2](cycle-transport.md) therefore yields
$$
        H_Z=e^2+o(1),\qquad J_Z\le H_Z .
$$
Here we only need the mean incoming omitted fraction $e+o(1)$ by degree concentration. Expand the product of the three retained weights to obtain
$$
  \mathbb E_Z w_1w_2w_3=1-3e+3H_Z-J_Z+o(1)
             \ge 1-3e+2e^2-o(1)=p(2p-1)-o(1).
$$
Each cycle has at least one agreement, and the product is at most the weight of each agreeing arc. Rotate to deduce $S_Z\ge p z(p)-o(1)$. Together with (5), since $f_4$ and $g_4$ are increasing,
$$
 \boxed{\quad S_Z/p-f_4(D_Z)\ge g_4(z(p))-o(1).\quad}               \tag{6}
$$

## 4. Paying for monochrome cycles in the first direction

Let $I$ indicate that the three signs in the $X$ cycle coincide, $\pi=\mathbb E I$, $\epsilon=2\pi/3$. In this section the terms *retained* and *omitted* on fractional masks refer to independent Bernoulli decisions for the three displayed slots conditional on their weights. This only evaluates a multilinear expression on a given cycle. Let $A$ count retained agreements and $B$ count omitted slots.

The total number of agreements is $1+2I$. Consequently
$$
        A\ge 1+2I-B,\qquad
        A\ge 1_{\{B=0\}}+I-1_{\{B=3\}}.
$$
For the second inequality, a monochrome cycle with one or two omissions still contributes at least one retained agreement. Since $\mathbb E A=3S_X+o(1)$, §3 gives
$$
 S_X\ge\max\left(p-2/3+\epsilon,\ 
                     (p^3-e^3)/3+\epsilon/2\right)-o(1).            \tag{7}
$$
The two lines meet at $\epsilon=u(p)$. The second term uses the actual frequency of three omitted arcs.

For the opposing charge use [vertex signs (2)](vertex-signs.md). With $c^2=\mathbb E_i c_i^2$ in that note, Jensen gives
$$
    D_X\le (1+c)/6+\epsilon+o(1),\qquad
    c^2\le D_X/3+7\epsilon/6+o(1).
$$
Hence $c\le (1+\sqrt{73+1944\epsilon})/36+o(1)$. Using $\sqrt{x}\le(324+x)/36$ gives
$$
                D_X\le 1729/7776+5\epsilon/4+o(1).
$$
For $p\in[2/3,1]$ the number $3p/4$ lies between the two slopes in (7). Thus the minimum after subtracting $.60p$ times the affine bound for $D_X$ occurs at the intersection. Since $(p-2/3+u(p))/p=p^2/3+e^2$,
$$
 \boxed{\quad S_X/p-.60D_X\ge p^2/3+e^2
                      -.60(1729/7776+5u(p)/4)-o(1).\quad}          \tag{8}
$$
The right side before the error increases with $p$, its derivative being $2p/3+e(3p-2)$. The bound in (6) also increases. Add (6) and (8) and apply (4) to get (1), using continuity at the endpoints. All vanishing errors allow $p\ge p_0-o(1)$ by subsequences. For the other pair of rectangle tests transpose the argument.

## 5. Consequences and scope

If the mass of retained occurrences at tips above $Cv_*^\gamma$ tends to zero on a subsequence, zero those weights. This changes each discrepancy by $o(1)$, including the change in centring, and the new $\theta/p$ is at most $\gamma+o(1)$. This contradicts (1). Discarding the entire large-tip tail first is useful since $\log n/\log v_*$ need not be bounded.

For either strict choice in (2), a fixed small positive tolerance on the smaller of the two sums of discrepancies is allowed by a diagonal argument. In particular if a sequence of masks with $p\ge p_0-o(1)$ has vanishing mass above the indicated threshold then **each** of the two sums has positive lower limit. This applies also to the fractional all-tip cap $w=\min(1,\lfloor Cv_*^\gamma\rfloor/m)$ if its density meets the hypothesis. It forces correlation with products of two single-label tests allowed to depend on a common index. These tests are on occurrences and need not be label sets independent of the matching.

The path-free case of [common cuts](common-cuts.md) at a quarter has $H_X+H_Z=o(1)$, whereas the present assumptions there give $H_X+H_Z=1/8+o(1)$. Neither argument excludes intermediate path masses or unbalanced high-rank masks just from the size of the deletion. No lower bound for the other centre sign or strict half-density gap follows here.

## 6. Checks

[DATA] [Finite checks](check_slice_cuts.py), seed 1157502, used 162 nonempty partial boards, 1,143 arcs, 5,005 activations, 5,421 first and 5,257 second product comparisons with the exact signed cut, 3,240 Gram powers and 648 cycle telescopes. The score checks include 64 local cases and 4,004 rational affine tests. The squared slacks $d^2/\gamma-2.867^2$ in (2) are $69173538269/419904000000$ and $1998537954587/4491004500000$ in order. The finite computations keep the linear corrections and do not test vanishing cut errors or the posterior limit.
