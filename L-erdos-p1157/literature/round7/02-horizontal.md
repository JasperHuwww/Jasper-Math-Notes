# Affine restriction, excess and actual square counts

Round 7, 1 January 2027. Local baseline [1208, §§1,6](../../ramsey/horizontal-finite.md), [copies §1](../../horizontal-copies.md) and [audit (A)](../../audits/codex/round7-bottlenecks.md). All transfers below are hand arguments. The one-copy estimate remains an input. Section 2 gives two explicit replacements for the blocked dimension. Section 4 isolates a further, conditional four-position estimate.

## 1. External inputs checked

| Primary text and inspection | Usable statement and limit |
|---|---|
| [Hubička–Konečný–Todorčević, v1, 24 Dec 2026, Thm 1.1 and Obs 2.1, pp. 1–2](https://arxiv.org/pdf/2612.40705#page=2) | The line theorem and its passage to any fixed number of nonempty disjoint variable blocks give existence. Over a field the block indicators are independent directions. See [the declaration check](05-tools.md). The Lean corollary has an existential cutoff. |
| [Shelah, v4, 5 Nov 2026, Def 0.4, Conclusion 1.17, pp. 4,12](https://arxiv.org/pdf/2607.14732v4#page=12) | Reports a Grzegorczyk $\mathcal E^5$ bound for the density subspace numbers. The parameters include the alphabet and dimension. I checked the definition and claim only. |
| [*Density Hales–Jewett and quantitative inverse theorems*, Hexagon 2612.04526v1, Dec 2026, Thm A, pp. 1–2](https://hexagonmath.org/pdf/2612.04526v1#page=1) | Claims $\mathrm{DHJ}(a,\delta)\le E_{C_a}((2/\delta)^{C_a})$ with effective integer $C_a$ for each fixed $a\ge2$, $E_0(t)=t$, $E_{i+1}=\exp E_i$. This gives constant tower height in the reciprocal density at fixed alphabet. I checked the statement and scope, without auditing the 144-page proof. Use the line theorem itself. An integer dilation in Cor. A.1 could vanish mod $p$. |
| [*Maximal line-free sets in $\mathbb F_p^n$*, Thm 1.3 and Cor. 1.4, p. 2](https://arxiv.org/pdf/2310.03382#page=2) | The one-step bound for progression-free sets can certify a line if the upper bound drops strictly below the required size. The displayed three-dimensional estimate is near density one. It gives no useful cutoff there at $p^{-48}/4$. |
| [Zhang, v1, 6 July 2010, Thm 1.8, p. 5](https://arxiv.org/pdf/1007.0797#page=5) | For two vertex-transitive graphs the direct product has the larger independence ratio. Adjacency there requires both coordinate edges. Here the row is shared and only the selected central constraint is imposed. There is no product power theorem of the required form in that statement. |

No claimed effective height is needed for the deductions. Use any valid line bound $L(a,\delta)$ for density **at least** $\delta$ and take $0<\epsilon\le1$, $p$ prime, $M\ge1$.

## 2. [DEDUCTION] Compress the alphabet or quotient one direction at a time

**One step.** Every density-$\epsilon$ subset of dimension at least
$$
 K_*=\max\{M,\lceil L(p^M,\epsilon)/(p-1)\rceil\}
$$
contains an affine $M$-space. Work first in dimension $k=K_*$. Identify the row space with $F=\mathbb F_{p^k}$ and choose a linear injection $J:\mathbb F_p^M\to F$. List an $\mathbb F_p$-basis of $F$ with each element repeated $p-1$ times and truncate to $L=L(p^M,\epsilon)$ terms $a_i$. Every nonempty subsum is nonzero, by the basis property and the multiplicity bound. Pull the set back to words by
$$
             w\longmapsto t+\sum_{i=1}^{L}a_iJ(w_i).
$$
Averaging over uniform $t$ gives the original density, even when many words coincide. For a good $t$ a combinatorial line maps to a translate of $(\sum_{i\in I}a_i)\operatorname{im}J$, of dimension $M$ by invertibility, where $I$ is its variable block. In larger dimensions first take a dense parallel $k$-flat. This map is used only to find rows. The graph embedding below uses an injection on the actual flat.

**Fixed alphabet.** There is a second bound which only calls $L(p,\cdot)$. Define $\epsilon_0=\epsilon$ and for $0\le i<M$ put
$$
 h_i=\left\lceil L(p,\epsilon_i/2)/(p-1)\right\rceil,\quad
 R_i=\frac{p^{h_i}-1}{p-1},\quad
 \epsilon_{i+1}=\min\{\epsilon_i,\epsilon_i p/(2R_i)\},\qquad
 K_\#=\max_{0\le i<M}(i+h_i).
$$
In a space of dimension $d\ge h_i$ partition into translates of one $h_i$-plane. In each fibre delete one point per full affine line of the set. The remainder is line-free and has density below $\epsilon_i/2$ by the one-step argument with $M=1$. At initial density at least $\epsilon_i$ this charges more than $\epsilon_i p^d/2$ original full lines across the fibres. There are just $R_i$ directions in use. In the quotient by a winning direction, of dimension $d-1$, the set of whole cosets has density at least $\epsilon_i p/(2R_i)$, since each coset is one line and there are $p^{d-1}$ cosets. Iterate. A final point lifts under the successive quotient maps to an affine $M$-space entirely in the original set. Starting in dimension $K_\#$ suffices at every step. This counting argument retains all translates in the chosen direction.

**Comparison with §6.** Use the same nonincreasing line bound in density in both recursions. With $\theta_0=\epsilon$, $\ell_i=L(p,\theta_i/2)$ and $\theta_{i+1}=\theta_i/(2(p+1)^{\ell_i})$, induction gives $\epsilon_i\ge\theta_i$ since $R_i\le p^{h_i}\le(p+1)^{\ell_i}$. Thus
$$
 K=\min(K_*,K_\#)\le K_\#\le
 \max_{i<M}(i+\lceil\ell_i/(p-1)\rceil)\le\sum_{i<M}\ell_i .
$$
The last inequality uses $\ell_i\ge1$. With Theorem A this also gives a one-call bound at fixed $p,M$ by substituting $a=p^M$ in $K_*$. The constants may grow badly with $p^M$. No uniform height in $M$ or practical numerical bound at $p\ge10^7$ follows here.

Use this twice if the local one-copy proof checks out. First replace $L(k)$ in [finite §6](../../ramsey/horizontal-finite.md) by $K(p,k,p^{-48}/4)$ inside $M_0=48$, $M_{i+1}=1+K(p,M_i,p^{-48}/4)$, for $\lceil4p^{47}\rceil$ steps. Keep the extra dimension for the kernel of the pencil. Then for the resulting $M$ use $K(p,M,\epsilon)$ at the independent-fibre step of (A). The replacement needs only affine flats, with no prescribed variable blocks.

## 3. [DEDUCTION] What this buys in the shared-row walk

Let $V=\mathbb F_p^m$, $Z=\bigwedge^2V$, $m\ge K$, $0<b<1$ an upper bound on the independence fraction in $H_M$. For a mark $0\le f\le1$ of mean $x$ on $V\times Z^j$ with uniform independent centres, put
$$
 U_h(r,z)=\mathbb E(f\mid r,z_h=z),\quad q=b^{j-1}/j,\quad
 d_h(r)=\mathbb E_z\min(1,U_h(r,z)/q),\quad
 \nu_h=\mathbb E_{r,s\ne r,z} U_h(r,z)U_h(s,z+r\wedge s).
$$
Conditioning on the two retained inputs gives exactly $\nu_j^{\rm step}=j^{-1}\sum_{h=1}^j\nu_h$ for the nonloop walk. The [common sample calculation, (4)–(6)](../../../arithmetic-tensor-geometry/tensor-curve-1157.md) used the probability $P$ of an entirely high random $M$-flat. Counting embeddings inside a larger dense sample pays up to $p^{l(M+1)}$ in the reciprocal probability and gives quadratic excess. Keep its convention of projecting in the ambient space. The [audit](../../audits/codex/round7-bottlenecks.md) instead controls the average row excess on a $K$-sample directly.

Here is the calculation to track the constants. At a row let $a_h=\Pr_z(U_h\ge q)$. Bounding the all-high box by its volume and charging each low coordinate gives
$$
 \mathbb E(f\mid r)\le\prod_h a_h+q\sum_h(d_h-a_h)
 \le\max(\prod_h d_h,q\sum_h d_h)\le b^j+\sum_h(d_h-b)_+.
$$
The middle maximum follows by optimizing over the corners $0\le a_h\le d_h$. For each $h$ pull $\min(1,U_h/q)$ back along
$(u,w)\mapsto(t+Lu,c+t\wedge Lu+(\bigwedge^2 L)w)$
with $L$ a uniform $K$-injection and $t,c$ uniform independent. Each fixed directed edge maps to a uniform nonloop edge. Round vertices independently and delete an endpoint per occupied edge. In the remaining independent set rows of density $>b$ have fraction $<\epsilon$. Otherwise one of the flats of §2, with its centres partitioned by translated exterior-square cosets, gives an $H_M$ copy above $b$. Jensen over $c$ and rounding and the deletion bound give
$$
 \mathbb E_r(d_h-b)_+\le \epsilon+(p^K-1)\nu_h/(2q^2).
$$
Consequently
$$
 \nu_j^{\rm step}\ge\frac{2b^{2j-2}}{j^3(p^K-1)}(x-b^j-j\epsilon)_+,\qquad
 \nu_j^{\rm full}=(1-p^{-m})\nu_j^{\rm step}
              +\frac{p^{-m}}j\sum_h\mathbb E U_h^2 .
$$
For $j=1$ the direct deletion bound $2(x-b)_+/(p^M-1)$ needs only $m\ge M$. For the provisional 1208 application set $x_0=1/(2p)-.0049/p^2$, $Q=p^{M(M+1)/2}$ and $b=(\lceil Qx_0\rceil-1)/Q$. Take $\epsilon=(x_0^j-b^j)/j$ to obtain linear excess at $x_0^j$, or half that slack to get positivity at equality. All constants change with the chosen slack.

**[OBSTRUCTION]** Even $K=M$ as a universal assertion from the sole independence input is false. At $M=m=1$, $Z=0$, the one-copy graph and the shared-row graph are both $K_p$. Mark a single row. Then $x=b=1/p$ and $\nu_j^{\rm step}=0$ although $x>b^j+j\epsilon$ for $j>1$ and sufficiently small $\epsilon$. This leaves the special large $M$ of 1208 open. The [weighted differences example](05-tools.md) also has no full line even though every direction has many representations. A density increment by that method would have to control the original set on actual cosets or give a structured reason for high conditional row densities to persist.

## 4. Actual four positions require a second transfer

**[SOURCE]** [Ziegler, v2, 22 Dec 2026, Thm 1.1, p. 2](https://arxiv.org/pdf/2612.23315v2#page=2) gives a dimension-independent positive correlation depending on a fixed prime and norm threshold for the three dependent directions, with a bilinear phase and three unary factors. The theorem supplies no numerical rate here. [*Polynomial inverse theorems for the Gowers norms over prime fields of high characteristic*, Hexagon 2612.01742v1, Dec 2026, Thm 1.1, p. 2](https://hexagonmath.org/pdf/2612.01742v1#page=2) claims correlation $\ge c_{p,s}\delta^{C_{p,s}}$ for ordinary $U^s$, $s\ge3$, $p>s-1$, against a phase of degree at most $s-1$. This covers the ordinary $U^5$ input at $p\ge5$ on field slices. The two Hexagon numbers here are publisher identifiers. These are statement checks. Neither theorem gives the simultaneous conditional comparison in [coupling §1](../../horizontal-coupling.md).

**[CONDITIONAL] A finite budget for [mixed (9)–(12)](../../horizontal-mixed.md).** At a tested pivot $d$ the square has slots $(x,y),(xg,yg),(xg,y),(x,yg)$ with uniform $x,y,g$. Write
$T=\max_d\sum_{\ell=1}^{q}\mathcal T_d(f_{d,\ell},f_{d,\ell},f,f)$
for the actual quantity in [product §1](../../horizontal-product.md), where $q$ now bounds the number of types. Take a labelled graph $J$ with $n$ vertices, $e>0$ edges and independence ratio $\sigma$. Suppose the restricted construction provides the following finite parameters.

* The first record flag $D_H$ has mean $\beta_0\ge\beta>0$. On a common branch $\mathcal B$ the records agree. The occupied vertex indicators $V_i$ satisfy $\mathbb E1_{\mathcal B}D_HV_i\ge(\sigma+\rho)\beta_0-\epsilon_v$ for each vertex.
* At each edge the four threshold comparisons cost $\rho^{-4}$, with at most $q^2$ choices as in (12). For each choice the four replacements cost at most $4\xi$ in total. The resulting **actual** nonnegative term has mean at most $L T+\epsilon_e$, $L>0$. For example, it suffices that away from exceptional mass $\epsilon_e$ its true slot law has density at most $L$ relative to the ambient pivot law, with the matched type equal and the crossed components bounded by $f$. An arbitrary incidence rule needs its own corresponding actual count.

Delete an endpoint per occupied edge on the common branch. Bounding the flag probability there by $\beta_0$ gives $n(\rho\beta-\epsilon_v)\le e q^2\rho^{-4}(4\xi+\epsilon_e+LT)$, hence
$$
 T\ \ge\ L^{-1}\left(\frac{\rho^4 n}{q^2 e}
                (\rho\beta-\epsilon_v)-4\xi-\epsilon_e\right)_+ .
$$
This specifies exactly where an ambient quantitative estimate must enter. A chosen small subspace may have an enormous density ratio. [Quartic sampling §1](../../quartic-sampling.md) preserves finite lists and transfers uniformly vanishing nonnegative means on primitive squares by slow choice of dimension. It does not bound this ratio uniformly for a prescribed finite excess.

**A measurable conditional test.** Let $E$ contain the projected pattern and **all** ternary pattern inputs. Given $E$, draw two independent remaining inputs with record laws $\pi_a(E),\pi_b(E)$ on at most $R$ labels. Let $C_{ab}$ be their unconditional collision probability using this same $E$. Then
$$
 \mathbb E_E\sum_{h>1}\|\pi_h(E)-\pi_1(E)\|_{\rm TV}
 \le \frac{\sqrt R}{2}\sum_{h>1}
             \sqrt{C_{hh}+C_{11}-2C_{h1}}.
$$
Expand the square of the conditional Euclidean distance and use Cauchy twice. This is a finite list of tests for the matching error in $\epsilon_v$ if protected with the diagonal readings, prescribed offsets and true variables. With uniform ternary $t$, records $t$ and $t+1\bmod3$ have identical unconditional laws but conditional TV one. Independent resampling of the environment in the collision tests would miss this completely. The [tensor-curve and gln comparison](../../../arithmetic-tensor-geometry/tensor-curve-gln.md) suggested keeping the joint input through both evaluations. The required same-environment estimates and the uniform control of $L$ remain open in this transfer.

In particular, encode the labels injectively in $\mathbb Z/R$ and set $Z_{h,k}(E)=\mathbb E[\exp(2\pi i k\Sigma_h/R)\mid E]$. Orthogonality gives a direct version of the [joint character test](../../../arithmetic-tensor-geometry/tensor-curve-gln.md) in §4 of the earlier reading,
$$
 C_{hh}+C_{11}-2C_{h1}
   =R^{-1}\sum_{k=1}^{R-1}\mathbb E_E|Z_{h,k}(E)-Z_{1,k}(E)|^2 .
$$
Each mixed term pairs the record with the conjugate reading at the same input. A uniform $L^2(E)$ error $\tau$ on these $R-1$ coefficients costs at most $\sqrt{R-1}\,\tau/2$ in mean TV per copy. The zero frequency cancels exactly. This identity is elementary and needs no reciprocity assumption.

**Scope of the provisional qualitative chain.** All rows here concern class at most two and fixed $j\le3$.

| Fixed condition | Local prediction for vanishing actual counts | Missing quantitative step |
|---|---|---|
| $\exp G'\mid p$ prime | $\lambda_p^j$ for $p\ge5$ with $\lambda_p=\lambda_p^\infty$, and $\lambda_3^\infty$ at three | Even an effective ordinary inverse bound leaves the dependent box, simultaneous restriction and true marginal costs. |
| $\exp G'\mid D$, $(D,6)=1$ | [Ring product §1](../../horizontal-product-rings.md) gives $b_D^j$, $b_D=\max_{p^k\Vert D}\lambda_{p,k}$ | A primitive step has a unit coordinate. Field compression does not supply the ring restriction or a uniform inverse bound in the precision. |
| $\exp G'\mid3^lD$ with $D>1$ as above | [Mixed §1](../../horizontal-mixed.md) brackets the threshold between $\max(\lambda_{3,1},b_D^j)$ and $\max(\lambda_{3,l},b_D^j)$, equal for $l=1$, with the upper endpoint attained at one pivot | Conditional matching over the ternary inputs, and for several pivots the comparison between ternary precisions. |

The ambient group exponent may grow in these local claims while the derived exponent bound is fixed. None of the numerical conclusions here is uniform as that bound varies. The finite walk estimate alone gives no positive lower bound for $T$.
