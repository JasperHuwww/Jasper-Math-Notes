# Row-dependent clipping in the shared-row walk

[PROOF, provisional hand proof with separate geometric inputs in §5.] This independently checks (F) and (K) of [the Round 7 synthesis §4](../audits/codex/round7-synthesis.md), which use [the earlier round-up argument](../audits/codex/round7-bottlenecks.md), [the common sample](../../arithmetic-tensor-geometry/tensor-curve-1157.md) and [the flat bounds](../literature/round7/02-horizontal.md). The new step here is to vary both the clipping threshold and the deletion price with the same row. The resulting uniform coefficient improves the power of the one-copy bound from $2j-2$ to $j-1$. No claim about the full four-slot transfer follows from this graph calculation.

## 1. Sampling and the clipped row

Fix a prime $p$, $j\ge1$, $V=\mathbb F_p^m$ and $Z=\wedge^2V$. Use $H_d$ for the horizontal graph in dimension $d$. Let $0\le f\le1$ on $V\times Z^j$ with density $x$. At a uniform point choose a uniform $h\in[j]$, a uniform different row $s$, and keep $z'_h=z_h+r\wedge s$, with other centres refreshed independently. The walk average of the endpoint product is
$$
 \nu=\frac1j\sum_h\nu_h,\qquad
 \nu_h=\mathbb E_{r,s\ne r,z} U_h(r,z)U_h(s,z+r\wedge s),\qquad
 U_h(r,z)=\mathbb E(f\mid r,z_h=z).
$$
This follows by conditioning on the two rows, the chosen copy and the retained input. These $U_h$ are defined before any restriction. With a fresh row allowed to repeat, the walk average becomes $(1-p^{-m})\nu+p^{-m}j^{-1}\sum_h\mathbb E U_h^2$.

Put $y_r=\mathbb E(f\mid r)^{1/j}$, meaning the $j$th root of the conditional mean. On any nonempty row use $q_r=y_r^{j-1}/j$ and
$$
      v_h(r,z)=\min(1,U_h(r,z)/q_r),\qquad
      u_r=j^{-1}\sum_h\mathbb E_z v_h(r,z).
$$
On an empty row take zero. Then
$$
                         u_r\ge y_r.                               \tag{1}
$$
In fact, for any common threshold $q>0$ on this row write $d_h=\mathbb E v_h$ and $a_h=\Pr(U_h\ge q)$. In the box with all inputs high the contribution is at most $\prod a_h$ by independence under the row measure. Charge the complement by the sum of the low contributions, exactly $q\sum_h(d_h-a_h)$ before removing overlaps. The upper bound is multi-affine in the $a_h\in[0,d_h]$. Its maximum is at most $\max(\prod d_h,q\sum d_h)$ by testing the corners. Thus $y_r^j\le\max(u_r^j,jq u_r)$. At the stated threshold this proves (1).

In dimension $l\le m$ take one common affine injection $u\mapsto t+Lu$, uniform over injections, and independent uniform translates $c_h\in Z$. The one-coordinate map is
$$
          (u,z)\mapsto(t+Lu,c_h+t\wedge Lu+(\wedge^2 L)z).          \tag{2}
$$
Each directed edge has the ambient directed nonloop law **before conditioning**. Indeed $L(v-u)$ is uniform nonzero, $t$ randomizes the start row and $c_h$ randomizes its centre, and the difference of the two centre values is $(t+Lu)\wedge(t+Lv)$. At fixed $t,L$, averaging in $c_h$ gives the full one-centre mean at each sampled row. Round the pulled-back $v_h$ independently at the vertices of each $H_l$ with the indicated Bernoulli probabilities. Two adjacent vertices are distinct, so the probability of selecting both is the product conditional on the map. All applications below sum over copies and never multiply two different copies' chosen fractions.

## 2. Two bounds at the original degree

Suppose $\alpha(H_M)/|H_M|\le b$ where $0<b<1$ and $M\le m$. Let $\beta>b^j$, $\beta\le1$, and $P$ be the probability that a uniform affine $M$-space is entirely in $\{r:y_r^j\ge\beta\}$. Then
$$
       \nu\ge\frac{2 P\beta^{2-2/j}}{j^2(p^M-1)}(\beta^{1/j}-b).      \tag{F}
$$
Use the constant $q=\beta^{1-1/j}/j$. The corner argument yields $u_r\ge\beta^{1/j}$ on those high rows. Alternatively take the row-dependent $q_r$ there and take $v_h=0$ elsewhere. Apply (2) at $l=M$. On each high flat the expected selected density averaged over the copies is at least $\beta^{1/j}$ conditional on the flat map. The selected density is at most $b$ plus the selected edge count divided by $|H_M|$, by deletion. After multiplying by the event indicator drop it only from this nonnegative edge cost. The unconditioned expected cost is at most $(p^M-1)\nu/(2q^2)$. This confirms (F) without a conditional uniform-edge assumption.

A variant also sees partially high flats. For $0<z\le1$ let $Y_r=y_r1_{y_r\ge z}$. Then
$$
      \nu\ge\frac{2z^{2j-2}}{j^2(p^M-1)}
               \mathbb E_{\mathcal F}\left(\mathbb E_{r\in\mathcal F}Y_r-b\right)_+ . \tag{3}
$$
Use the adaptive values on rows with $y_r\ge z$ and zero otherwise. Apply the same deletion inequality conditional on the map and take the positive part before averaging. Taking $z=\beta^{1/j}$ includes the entire contribution in (F). A high average on every flat is not required.

## 3. Weighted deletion and the stronger uniform estimate

Suppose $K\ge M$, $m\ge K$, and every set of row density at least $\epsilon$ in $\mathbb F_p^K$ contains an affine $M$-space. Write $D_K=p^K-1$. We obtain
$$
 \boxed{\quad \nu \ge
      \frac{2 b^{j-1}}{j^3D_K}
       \big(x-b^j-(1-b^j)\epsilon\big)_+ .\quad}                    \tag{4}
$$
For $j=1$ the ordinary bound at $M$ is preferable. For $j>1$ this strictly improves the coefficient in (K) whenever the latter is positive.

Every independent set in $H_K$ has row density above $b$ on fewer than an $\epsilon$ fraction of rows. Otherwise a whole affine $M$-space consists of such rows. The full fibres there partition into translates of the graph on its direction space, contradicting the independence bound in one of the translates.

Set $v_h=0$ on $y_r\le b$. On the other rows use (1). Give each vertex at row $r$ the price
$$
   w_r=1_{y_r>b}\sum_{a=0}^{j-1}b^a y_r^{j-1-a}.
$$
Thus $w_r\le C_b=(1-b^j)/(1-b)$ and on priced rows $w_r\le j y_r^{j-1}$. We have pointwise
$$
                 y_r^j-b^j\le w_r(u_r-b).
$$
Use (2) with $l=K$. After rounding, delete the cheaper endpoint of every selected edge, counting a repeated deletion only once. The remaining independent set has weighted mean row excess above $b$ at most $C_b(1-b)\epsilon$ even for prices chosen using the ambient mark. On edges with two priced rows the expected cost before counting repeated deletions is bounded using
$$
    \frac{\min(w_r,w_s)}{q_rq_s}
       \le \frac{j^3}{\max(y_r,y_s)^{j-1}}\le \frac{j^3}{b^{j-1}} .
$$
Edges with an unpriced endpoint cost zero. After averaging all maps, rounding and copies, the mean selected weighted excess is exactly $\mathbb E w_r(u_r-b)$. Therefore
$$
 x-b^j \le (1-b^j)\epsilon+\frac{D_K j^3}{2b^{j-1}}\nu .
$$
This proves (4). In fact the inverse power of $\max(y_r,y_s)$ can stay inside the edge average with both rows high.

For comparison the audit's (K) has coefficient $2b^{2j-2}/(j^2 C_b D_K)$. It is valid by (4) since $C_b\ge j b^{j-1}$. Directly, clip at $b^{j-1}/j$ everywhere, use $y_r^j\le b^j+C_b(u_r-b)_+$ by the corner estimate and chord, then apply Jensen to the rounded row excesses before deletion. This last proof does not obtain the amplification factor $C_b/(j b^{j-1})$. At $j=3$ and $b\sim 1/(2p)$ the factor is asymptotic to $4p^2/3$.

The proof of (4) needs only a conditional one-row averaging law, the edge transport and the exceptional-row bound in the sampled graph. In particular it works for fractional marks. Pointwise independence of centres under the **mark-conditioned** law was never used. Taking $K=M$ without the row hypothesis can fail, as in [Round 7 horizontal §3](../literature/round7/02-horizontal.md) with $M=1$.


## 4. Checking and using both flat dimensions

Use any valid line length $L(a,\delta)$ for [density Hales–Jewett, Theorem 1.4](https://arxiv.org/pdf/0910.3926#page=2), nonincreasing in density. The following two reductions are from [Round 7 horizontal §2](../literature/round7/02-horizontal.md). Neither needs an effective inverse theorem.

For finding an affine $k$-space inside a set of density at least $\delta$ one may take
$$
 K_*=\max\{k,\lceil L(p^k,\delta)/(p-1)\rceil\}.
$$
Identify the ambient space of that dimension with the field of size $p^{K_*}$. Fix an injection $J$ linear over $\mathbb F_p$ from the $k$-space. Use a list of basis elements $a_i$, each repeated at most $p-1$ times, of length $L(p^k,\delta)$. The word map $w\mapsto t+\sum_i a_iJ(w_i)$ has a pullback of density at least $\delta$ for some translation by averaging. A combinatorial line maps to a translate of the image of $J$ scaled by a nonzero subsum of the $a_i$. Every nonempty subsum is nonzero by the multiplicity constraint. Thus the image has the required dimension even if the whole word map is far from injective.

Alternatively let $\delta_0=\delta$ and for $0\le i<k$ take
$$
 h_i=\left\lceil L(p,\delta_i/2)/(p-1)\right\rceil,\quad
 R_i=(p^{h_i}-1)/(p-1),\quad
 \delta_{i+1}=\min(\delta_i,\delta_i p/(2R_i)),\quad
 K_\#=\max_{i<k}(i+h_i).
$$
At step $i$ there are at least $h_i$ dimensions left. Partition into parallel $h_i$-spaces. Delete one point from each original full line in each part. The resulting set in each part has density below $\delta_i/2$ by the first construction at dimension one. In ambient dimension $d$ the list of original full lines has size at least $\delta_i p^d/2$ even with redundant deletions. Use a most frequent direction among the $R_i$ available. The density of full cosets in the quotient is at least $\delta_i p/(2R_i)$. A point after $k$ steps lifts successively to the desired full flat. If a lower bound exceeds one, the corresponding starting parameters were impossible. Larger dimensions permit restriction to a dense parallel slice.

Write $B(k,\delta)=\min(K_*,K_\#)$. For the same line lengths, $K_\#$ is at most the original block sum of [horizontal finite §6](horizontal-finite.md) with initial density $\delta$. Indeed each new density is at least its counterpart there by induction, since $R_i\le (p+1)^{L(p,\delta_i/2)}$. Hence $h_i$ is at most the old block length at stage $i$, and the $i$ preceding lengths have sum at least $i$. Use $B$ at both stages below.

## 5. A finite threshold with room for the second sampling

For prime $p\ge10^7$ write $r=1/p$ and
$$
 b=r/2-.004998r^2,\qquad x_0=r/2-.0049r^2,\qquad \theta=r^{48}/4 .
$$
First, the finite alternative [horizontal finite (1)](horizontal-finite.md) remains valid at $b$ in place of $x_0$. Here are the changes to the estimates. Use $c=.004998$ in that proof. The bounds in §§2–4 still hold. In (4) it suffices that
$$
 .99(1+r-r^2)/((1-r)(1-r^2))+c <1.01 ,
$$
and in (5), (8) use $.5+c(1+r^2)C+2r^{44}<.51$ and $.51+c+2r<.52$. In §5 of that proof use
$$
     C(U+aV)\le C(.5+cr+2r^2+.52r)<.500001
$$
instead of $.51$, retaining the old lower bound. Thus $1.02c$ is replaced by $1.000002c$. The final scaled upper bound is at most $1.000002c-.005+12\cdot10^{-7}<0$. The $1.03r^2$ term remains sufficient. This sharpening uses the same local geometric hypotheses as 1208.

Define
$$
 M_0=48,\quad M_{i+1}=1+B(M_i,\theta),\qquad
 I=\left\lfloor\frac{r-b}{\theta}\right\rfloor+1,\qquad M=M_I.
$$
The extra dimension supplies the kernel of a pencil covector. At density at least $b$ an independent set in dimension $M_i$ for $i>0$ has, by the finite alternative, a conditional density on rows inside hyperplane cosets of variance greater than $r^{48}$. In one coset a fraction greater than $\theta$ of rows exceeds the original density by $\theta$. Restrict to a full affine $M_{i-1}$-space of those rows and then a translated horizontal group of at least the average density there, as in horizontal finite §6. After $I$ steps density would exceed $r$ in dimension 48. Thus $\alpha(H_M)/|H_M|< b$.

For $1\le j\le3$ take $K=B(M,\theta)$, so $K<M_{I+1}$. Then (4) holds for every $m\ge K$ with this $b$ and $\epsilon=\theta$. In particular
$$
 \nu\ \ge\
 \frac{2 b^{j-1}}{j^3(p^K-1)}
       \left(x-x_0^j+.00002r^4\right)_+ .                          \tag{5}
$$
Indeed $x_0^j-b^j\ge .000098r^2(.49r)^2$ and $\theta$ is smaller than the available margin. This avoids using an exponentially tiny integer rounding gap to set the second sampling density. The upper bounds on dimensions remain enormous. For other fixed $j$ the bound (4) still applies with $K=B(M,\epsilon)$ chosen for the desired slack.

For the limiting single-centre graph, the sharpened trial yields $\lambda_p^\infty<b$ by restriction to the fixed finite $H_M$. Consequently, under the separate actual-mark inputs of [horizontal product §1](../horizontal-product.md), at $j$ specified pivots and derived exponent dividing $p$ in class-at-most-two tables, one may take $\lfloor(2p)^j(1+.009996j/p)\rfloor$ colours, or allow any blank fraction up to $1-(1-.009996/p)^j$ with $(2p)^j$ colours. This last assertion uses the single-centre improvement alone. The shared-row bound (5) has a different role in [horizontal copies](../horizontal-copies.md). It does not supply the actual four-position law.


## 6. Scope of the checks

[Finite checks](check_horizontal_row_weights.py) include 66,316 rationally scaled nonempty masks, the endpoint constants in §5 and 60 rational marks for $p=2,3$, $j=2,3$ in dimension two. In the latter test use $M=1$, $K=2$, and the enumerated largest line-free size to set $\epsilon$. Direct summation over the two refreshed lists agrees with projection. The price inequalities and (3) and (4) are tested including positive excess. These checks do not certify the geometric or analytic inputs.
