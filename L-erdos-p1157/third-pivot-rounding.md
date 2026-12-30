# Quadratically weighted rounding of the low vertices

[PROOF, provisional hand proof.] This sharpens the condition for a loss from two to three pivots. It uses [paired centres](ramsey/paired-centres.md), [three centres](ramsey/three-centres.md) and [finite crossed loss](ramsey/finite-crossed-loss.md). The implication for four actual positions uses the new [paired four](ramsey/paired-four.md), conditional on its analytic chain. No positive lower bound on the field parameter is assumed to be known.

## 1. A finite comparison

Let $m$ be odd and divisible by three, $R=\mathbb Z/m$, $V=R^k$, $Z=\bigwedge_R^2 V$, $H=3Z$. Write $P_k$ for the graph on $V\times Z$ with edges
$$
          (r,z)\sim(s,z+r\wedge s)
$$
when $s-r$ is nonzero modulo every prime dividing $m$. Let $a_k$ be its maximum independent fraction, and $\lambda_k$ the corresponding fraction at modulus three in the **same dimension**. Take $k\ge1$. For any independent indicator $U$ on $P_k$, at each low vertex $v=(r,z+H)$ write $E_v=\{t\in H:U(r,z+t)=1\}$, with any fixed representative. Write $x=|E_v|/|H|$,
$$
  F(E_v)=\sum_{\chi\in\widehat H}|\widehat {1_{E_v}}(\chi)|^3,
        \qquad J_2=\mathbb E_v x^2,\quad J_3=\mathbb E_v F(E_v).
$$
We prove
$$
      J_3\le J_2-\frac29\Big[
       J_2-\lambda_k-\frac{(1-9\lambda_k)_+}{2}
                                      (\mathbb E_v x-J_2)\Big]_+ . \tag{1}
$$
In particular for $L_k,K_k$ the maxima of $J_2,J_3$ on independent indicators, respectively, and $b_k=(1-9\lambda_k)_+/2$,
$$
       K_k\le L_k-\frac29[(1+b_k)L_k-\lambda_k-b_k a_k]_+.         \tag{2}
$$
Indeed the right side of (1) is nondecreasing in each of $J_2$ and $\mathbb E_v x$ separately, since $b_k\le1/2$. This works for arbitrary growth in the number or size of the primary factors of $m$.

## 2. A rounding law

The low graph has the same row condition as $P_k$ and increments $r\wedge s\bmod H$. Its maximum independent fraction is exactly $\lambda_k$. The field graph maps to it by lifting each field row to one row of $V$ and keeping the field centre under the canonical quotient identification. At each prime $p>3$ choose an injection from the set of field rows into $\mathbb F_p^k$, possible since $p^k\ge3^k$. Use a uniform random injection at each such prime, and independent uniform choices of all unused higher digits, also at three. Every edge maps to an edge. A uniform field vertex has uniform low image after averaging the choices. This proves the upper bound. Pullback by reduction modulo three proves the lower bound. Moreover the low graph is transitive, by the translations of the horizontal group with central coordinate reduced modulo $H$.

Across any low edge $x(v)+x(v')\le1$ because the two fibres are related by a matching, preserving uniform measure. For $0<s<1/2$ retain all vertices with $x>1-s$, and on $s\le x\le1-s$ retain a uniform translate of a maximum low independent set. This is independent by the edge inequality. At every vertex the retention probability, averaged also over $s$ with density $18s$ on $[0,1/3]$, is
$$
 w_\lambda(x)=
 \begin{cases}
     9\lambda x^2 &0\le x\le 1/3,\\
     \lambda &1/3\le x\le 2/3,\\
     1-9(1-\lambda)(1-x)^2 &2/3\le x\le 1 ,
 \end{cases}                                                       \tag{3}
$$
with $\lambda=\lambda_k$. Thus $\mathbb E w_{\lambda_k}(x)\le\lambda_k$. This choice of distribution is based on the squared density of an index-three coset in an odd fibre.

## 3. Pointwise inequality

For any set $E$ in an odd abelian group of density $x$, Parseval and the Fourier bound $|\widehat{1_E}(\chi)|\le \min(x,1/3)$ for $\chi\ne1$ imply
$$
             F(E)\le x^2-x(1-x)(x-1/3)_+ .                         \tag{4}
$$
For the $1/3$ bound, project the character sum onto its own direction. Over all subsets this projection is maximized by taking the roots in a semicircle. At odd order $n\ge3$ their normalized vector sum has length $1/(2n\sin(\pi/(2n)))\le1/3$. This also allows partially filled fibres over a root. The trivial group causes no exception.

Write $w_*=w_{1/9}$. Then
$$
       x(1-x)(x-1/3)_+\ \ge\ \frac29(x^2-w_*(x)).                   \tag{5}
$$
It is equality up to $1/3$. In the middle divide by $x-1/3$ at interior points. The resulting difference $x(1-x)-(2/9)(x+1/3)$ is concave, nonnegative at $1/3$ and zero at $2/3$. Above $2/3$ divide by $1-x$ for $x<1$. The remaining inequality is $x(x-1/3)\ge(2/9)(7-9x)$, true by equality at $2/3$ and monotonicity. At $x=1$ the original inequality is equality. The coefficient $2/9$ in (5) with this $w_*$ cannot be raised even in the resulting Fourier estimate. A complement of an index-three subgroup attains equality at $x=2/3$ in both (4) and (5).

For any $\lambda\in[0,1]$,
$$
     w_*(x)-w_\lambda(x)\le
                       \tfrac12(1-9\lambda)_+ x(1-x).               \tag{6}
$$
For $\lambda<1/9$ the left side divided by $1-9\lambda$ is respectively $x^2,1/9,(1-x)^2$ in the three intervals, each at most $x(1-x)/2$. For larger $\lambda$ use monotonicity. Combine (4)–(6), integrate (3), and also use $J_3\le J_2$. This proves (1).

## 4. A conditional strict gap for actual four-mark counts

For fixed $m$ let $a,\lambda,L,K$ be the corresponding limits of $a_k,\lambda_k,L_k,K_k$, and $b=(1-9\lambda)_+/2$. Existence of the limits for the moments and the crossed upper bound are from [finite crossed loss §§1–2](ramsey/finite-crossed-loss.md). For $a_k$ restriction to the first $k$ coordinates and a uniform left translation prove monotonicity. Thus
$$
    \Gamma_3(m)\le K\le L-\frac29[(1+b)L-\lambda-ba]_+ .           \tag{7}
$$
This strengthens the range of the earlier sufficient condition $\lambda\ge1/6$ in [three centres §1](ramsey/three-centres.md), retaining that note's other bounds separately. In particular **if $\lambda\ge1/9$ and $L>\lambda$**, then $\Gamma_3(m)<L$. The same follows whenever $(1+b)L>\lambda+ba$, with no prescribed lower bound on $\lambda$. At $\lambda=0$ this test requires $3L>a$.

For the four-mark assertion use the relative two-pivot cap at $L$ in [paired four](ramsey/paired-four.md) and assume the ordinary unrefined four-mark counts vanish at all three pivots. At any one pivot, include it in a prescribed pair. The proof of [horizontal factorization (1)](horizontal-factorization.md) gives $\mathcal C_d(f)\le2(L-\mathbb E f)+o(1)$ at that pivot. This uses only ordinary plus tests and row and column tests among the relative tests. For any fixed $k$ put
$$
       B_k=L_k-\frac29[(1+b_k)L_k-\lambda_k-b_k a_k]_+,\quad
       s_k=(L-B_k)_+,\quad D_k=m^k\prod_{p\mid m}(1-p^{-k}).
$$
Then [finite crossed loss (1)](ramsey/finite-crossed-loss.md), with (2) here, gives
$$
 \Delta_3(m)\le
      L-\left(\frac{2s_k}{\sqrt{9D_k+4s_k}+3\sqrt{D_k}}\right)^2 .  \tag{8}
$$
Indeed a limiting deficit $y$ satisfies $y+3\sqrt{D_k y}\ge s_k$. If the bracket in (7) is strictly positive, some finite $k$ gives $s_k>0$. Hence $\Delta_3(m)<\Delta_2(m)=L$ under the same condition. This is a qualitative gain if no such finite dimension is specified. If $L=\lambda$ the elementary field example at all three pivots and the paired upper bound give equality at $\lambda$.

The proof of (8) needs the **relative** paired theorem, including its external inverse and removal dependencies. No extra finite matching constraints are allowed in the linear crossed loss used here. The exact value of $\lambda$ is unresolved, as is whether any strict separation of the two-pivot and field thresholds occurs.

## 5. Checks of the transfer

[Arithmetic checker](code/check_codex_third_rounding.py) tested 49,555 rational points for (5)–(6), 31,200 pairs under the CRT injection and all 520 fibre indicators on the elementary groups of orders three and nine. It verified the prime-field cap on the nonconstant coefficient magnitudes and Parseval by integer arithmetic. These tests are separate from the analytic inputs for (8).

I also checked the following points in the [vertical cubic](ramsey/vertical-cubics.md) and [paired four](ramsey/paired-four.md) arguments by hand.

* At each new bit in the trilinear cut, equal image size in both choices forces equality of the two new columns because the unchanged columns span the enlarged image and projection to the old image is injective there. The lower bound on expected log image size therefore holds even over composite moduli. Pull back the finite-index conditions on the entire fibre square by **both** the diagonal and the vertical map. Taking a bounded-index direct summand after these pullbacks ensures both required annihilations.
* On the second subcoset the separated decomposition of the cubic concerns the **translated** fibre square. Its reference points need not agree across different cosets. Subtracting the diagonal value from the value at $(x+3k,x)$ cancels the second function and any choices of coset phase. This gives a joint cubic and degree at most two at fixed $k$ by one difference. Extending by projection preserves the relation. The same cut on kernel directions in the ordinary projected inverse of vertical cubics §6 needs a subgroup in the covering group before the direct summand in the target, as used there.
* For the two laws, only the changes of the diagonal **extra** readings need to lie in $3K$. Their difference is $2(e_{i,1}-e_{i,2})$, and applying the exterior map to an actual multiple of three supplies the required preimage in $K$. Comparing laws directly leaves a common multiplier of $w$ in every fixed-record test. At least one of the ordinary kernel directions fixes $w$. Thus this multiplier causes no additional factors in partner freezing. The comparison with the additive model concerns only the ordinary flag, so no $K$-invariance of an arbitrary quotient unary is assumed.
* In the conditional discrepancy test, the restricted fourth change can be applied first to the product of all record phases on the extra sum, after ordinary unaries have been assigned to one of the three full directions. Every translated phase in that product has the stated mixed difference identity. The resulting three remaining differences kill its quadratic derivative. The fine-to-coarse error is charged first against the bounded record test. Expansion costs then depend only on the coarse size. For the second smoothing of the squared profile the single-cell weight and the event used across the graph involve only the original ordinary atoms and this second coarse factor. This is why its size bound can be fixed independently of the first factor's fine tolerance.
* Finally on the overlap branch, conditioned on an agreed record the two samples are independent by construction. The two full marginals are retained when integrating the designated edge and dropping the overlap event. This justifies applying a single-pivot edge cost even though on the other copy that edge may have a substituted label. No joint pointwise bound on the actual two laws given the same central tuple is needed.

I found no gap in those steps under the stated inputs. This is a local review, not a verification of the full chain of cited preprints.
