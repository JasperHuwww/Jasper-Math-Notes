# Missing pivots in a group chart

[PROOF, provisional hand proof for priority review] I obtain a relative form of the group half gap. There is **no ambient size hypothesis**. The mechanism below concerns the missing vertices in an injective chart. For arbitrary input maps first use [chart compression](chart-compression.md) and [row images](row-images.md). Only the case of almost full label images needs the two-colour theorem [group colours](group-colours.md).

## 1. Statement

There is an absolute $\xi>0$ with the following property for all sufficiently large $n$. Let $E$ be a partial Latin table on three sets of size $n$, having at least $(1/2-\xi)n^2$ cells. Suppose there are maps into a group, with at least one of the three maps injective, satisfying
$$
                           a_x b_y=c_z
$$
on all but at most $\xi n^2$ cells. Then $E$ contains at least $\xi n^3$ unordered four-sets spanning at most seven points. The group is arbitrary. It suffices that the injection hold after deleting $\xi n$ vertices of its axis, at the expense of changing the absolute constant.

If false take a sequence with errors tending to zero. Discard the errors, and rearrange with inversions so the injective axis is the output. By [half cap §§1,7](half-cap.md) we have the subcubic half setting, including the three cuts and the three active flips. By [chart compression §5](chart-compression.md), including the use there of [row images §§2–3](row-images.md), we can discard negligible sets, use an injective chart in a finite group $L$ of order $m=O(n)$, and identify the physical parts with subsets of $L$. Normalize their relation to
$$
                                xyz=1.
$$
Write $X,Y,Z$ for the three subset indicators and suppose $n/m\to p\in[1/2,1]$. Each has density $p+o(1)$ and its convolution operator differs by $o(1)$ in operator norm from $p$ times the uniform projection. This is unaffected by inversion. If $p=1$ use [group gap](group-gap.md). In the rest of the proof $d=1-p>0$.

All averages below are in full group probability units. Put $F(x,y)=2\,1_E(x,y)-X(x)Y(y)$ with the cell understood to include its third label. Thus $F$ is zero off the physical pairs and a sign on them. Its cut norm is $o(1)$. The same conventions apply in the other two orientations.

## 2. Transfer to every complementary pair in the physical rectangle

Put $u=xh,\ v=hy,\ s=uy=xv$ for independent uniform $x,y,h$. The four slots are
$$
                   A=(x,y),\quad B=(u,y),\quad
                   C=(x,v),\quad D=(u,v).
$$
We count only boxes with $X(x)X(u)Y(y)Y(v)=1$. No condition on $Z(s^{-1})$ is imposed. Call $B,C$ the matched slots. Then in full probability, with error $o(1)$,
$$
             F_B=F_C\quad\Longrightarrow\quad F_A=-F_D             \tag{1}
$$
on these boxes. The case $F_B=F_C=1$ is the usual active flip. Here is why the other case holds even though a negative slot need not have an available third vertex.

First the all-positive and all-negative counts differ by $o(1)$. In the odd expansion, linear terms are negligible. For a matched slot the weight of the other matched slot being physical is
$$
    r(s)=\mathbb E_x X(x)Y(x^{-1}s)=p^2+o_{L^2(s)}(1)
$$
by convolution uniformity. For a cross at $(x,y)$ the corresponding weight is $\mathbb E_u X(u)Y(x^{-1}uy)=p^2+o_{L^2(x,y)}(1)$. Indeed at fixed $x$, substitute $w=x^{-1}u$ and use the small centred convolution norm of $Y$ on the bounded coefficient $X(xw)$. The signs have vanishing mean. For cubics with both matched slots, freeze $s$ and remove the sign at the single cross by its ordinary cut against the two matched signs. In every cubic the three signs already carry all four vertex masks.

For the other two cubics we claim
$$
        \mathbb E_{u,y,x} F(u,y) H(u,x^{-1}uy) J(x,y)=o(1)         \tag{2}
$$
for arbitrary bounded tests. To see the normalization, work first with the actual retained parts in the base, padded to the original order $n$ by zero-degree vertices. Complete their group labels injectively to $n$ on each axis, possible since $p<1$. For any irreducible unitary representation $\pi$ take the kernel $T(y,u)=\pi(uy)$ in the transposed convention. The required matrix relation on the marked pairs is exact since $xy=s(uv)^{-1}s$. The proof of [group gap §2](group-gap.md) gives $o(1)$ signed operator norm uniformly in $\pi$. For bounded degrees [matrix flips (3)](matrix-flips.md) uses only the actual marked partial table. For growing degrees the averaging proof there in group gap uses the same partial matchings and shadows. The unsigned norm bound is now $(m/n)/\dim\pi$ by restriction from the full group and normalization. The padded signs can be set to zero afterwards at $o(1)$ operator cost by scalar Hilbert–Schmidt domination. Decomposing the full regular representation on the **fibre** $L$ before restoring inversion gives (2) exactly as in group gap §2. Passing from base averages of size $n$ to size $m$ only decreases the normalization factor. Use (2) and interchange the two matched slots.

The all-positive count is $o(1)$ by the four-set hypothesis, allowing $O(m^2)$ repetitions. Thus so is the all-negative count. At fixed $s$ the negative matched slots form a partial matching. On its square the sum of the two cross signs has integral $o(1)$ in full units by the cut of $F$, uniformly in $s$. Both-negative crosses have negligible mass on average, so both-positive crosses also have negligible mass there. This proves (1).

## 3. Two switching operators

Use the self-adjoint operators
$$
 \begin{split}
 K f(x,y)&=\mathbb E_h f(xh,hy),\\
 K_W f(x,y)&=\mathbb E_h W(xhy) f(xh,hy),
                 \qquad W(s)=1-Z(s^{-1}).
 \end{split}
$$
The involution at fixed $s$ sends $(x,y)$ to $(s y^{-1},x^{-1}s)$. The mean of $W$ tends to $d$. Two consequences of (1) are
$$
 \begin{split}
 \langle F,KF\rangle&\le -p^3 d+o(1),                            \tag{3}\\
 |K_W F|&\le dp^2+o_{L^2}(1),\qquad
                XY K_W F=-dp^2 F+o_{L^2}(1).                     \tag{4}
 \end{split}
$$
Indeed on every physical box satisfying (1), $F_A F_D+F_B F_C\le0$. If a vertex is missing, both products are zero. The second product averages to the mean square of the signed matching density at $s$. This density is $p Z(s^{-1})-p^2+o_{L^2(s)}(1)$ by the symbol degrees and $r(s)$, giving (3).

For (4), the absolute majorant is
$$
           \mathbb E_s W(s) X(s y^{-1})Y(x^{-1}s)
                         =dp^2+o_{L^2(x,y)}(1).
$$
For each $x$ remove $X-p$ by its convolution estimate in $y$, then $Y-p$ by its convolution estimate in $x$. The required orientations of the kernel are obtained by inversion or adjoint. For $X(x)Y(y)=1$ every summand of positive weight in this majorant has **two negative matched slots**, so (1) gives the signed identity. Boundedness upgrades mean error to $L^2$.

## 4. Low degrees of an unweighted switch

For a fixed integer $b\ge2$ write $g$ for the projection of $F$ to the negative eigenspaces of $K$ with representation degrees at most $b$. Write
$$
          t=\|g\|_2^2,\qquad l=-\langle g,Kg\rangle,\qquad
                         0\le l\le t/2.
$$
We detail the spectral facts and the estimates with only one mask in order to track all multiplicities.

In the basis $\pi(x)_{ij}\overline{\rho(y)_{kl}}$, irreducibles taken from one list, the image under $K$ is zero unless $\pi=\rho$. In that case it is
$$
           (\dim\pi)^{-1}\pi(x)_{ik}\overline{\pi(y)_{jl}}.
$$
This follows by averaging the two entries at $h$ by Schur orthogonality. Thus on each matched block $K$ interchanges $j,k$ divided by the degree. There is no negative eigenvalue in degree one. The projection is real on real functions since conjugate spaces occur together. In particular
$$
                       l\ge p^3d-1/(b+1)-o(1)                     \tag{5}
$$
by (3). The degree-two negative space is invariant pointwise under the simultaneous substitutions $(x,y)\mapsto(xa,a^{-1}y)$ for $a\in L'$, the derived subgroup. Indeed the alternating tensor in $j,k$ transforms by $\det\pi(a)$, which is one on $L'$. Averaging over left translation of $x$ alone by $L'$ annihilates this space, since a degree-two irreducible has no $L'$-fixed vector.

Two estimates for fixed $b$ are
$$
 \begin{split}
 \langle Xg,g\rangle,\ \langle Yg,g\rangle &=pt+o(1),\\
 \langle g,K_W F\rangle&=-dl+o(1),\\
 \langle Xg,K_W F\rangle,\ \langle Yg,K_W F\rangle &=-dpl+o(1).
 \end{split}                                                     \tag{6}
$$
In a line with two expressions the estimate holds for each. First, multiplication by $X$ compressed to any single $x$-type of degree at most $b$ is $p I+o_{\rm op}(1)$ uniformly in the type. This follows by testing $X-p$ on products of two normalized matrix coefficients, using its small convolution norm on the tensor product representation. The dimension is bounded in that single block. Pairing $Xg$ with $g$ or $KF$ uses only these diagonal blocks, since orthogonality in $y$ forces the same $x$-type. Sum the errors by Cauchy. There is no bound required on the number of types. This proves the first line for $X$ and $\langle Xg,KF\rangle=-pl+o(1)$. The same argument applies to $Y$.

Next, $K_W-dK$ has $o(1)$ operator norm on inputs of $y$-degree at most $b$, **with unrestricted $x$ dependence**. Indeed for input $a(u)\overline{\pi(v)_{ij}}$ the output at $(x,y)$ is
$$
    \sum_k\overline{\pi(x^{-1})_{ik}}\,
                 \mathbb E_u a(u)(W(uy)-d)\overline{\pi(uy)_{kj}}.
$$
Each kernel in the expectation has $o(1)$ operator norm by convolution uniformity of $W$ tested in tensor products with $\bar\pi$. For example, on any unitary representation $\tau$ the corresponding multiplier is a block of the multiplier of $W-d$ on $\tau\otimes\bar\pi$. The $x$ output types of distinct input irreducibles are orthogonal, so the estimate sums in squares with only a $b$-dependent cost. The version for bounded $x$-degree follows by interchanging and inverting the variables, which replaces $W(s)$ by $W(s^{-1})$. Apply self-adjointness, testing on $g,Xg,Yg$ in turn. This proves (6). In particular no estimate on $K_W-dK$ at the doubly masked test $XYg$ has been assumed.

## 5. The rectangle where both vertices are missing

The term with **both** masks follows from (4) directly,
$$
                     \langle XYg,K_W F\rangle=-dp^2 t+o(1).
$$
Subtract the two single-mask terms in (6) from the unmasked term and add this double-mask term. We get
$$
      \langle (1-X)(1-Y)g,K_W F\rangle
                       =-d\{p^2t-(2p-1)l\}+o(1).
$$
The squared mass of $g$ on this rectangle is at most $dt+o(1)$ by the first line of (6), and its area is $d^2+o(1)$. By (4) and Cauchy, dividing by the fixed positive $d$,
$$
      \underbrace{\big(p^2-(2p-1)/2\big)}_{c_p}\,t
                 \ \le\ p^2t-(2p-1)l
                 \ \le\ p^2 d\sqrt{dt}+o(1).                     \tag{7}
$$
This is where $p\ge1/2$ is used. First pass to limits at each fixed $b$, then let $b\to\infty$ in (5),(7). We obtain
$$
               2p^3 d\le t_\infty\le p^4d^3/c_p^2,\qquad
                   c_p=(p^2+d^2)/2\le d\sqrt{p/2}.                 \tag{8}
$$
Here a diagonal subsequence to take the successive limits of $t,l$ suffices. For $p>1/2$ the left side in the last inequality strictly increases from $1/4$ and the right side strictly decreases from $1/4$. This excludes that whole interval.

## 6. The endpoint and the other orientations

At $p=d=1/2$, (8) gives $t_\infty=1/8=p^3$ and $l_\infty=t_\infty/2$. For degrees at least three every negative eigenvalue is at least $-1/3$. Thus all the limiting negative mass is already in degree two, since $t/2-l$ charges the negative mass from degrees three through $b$ with coefficient at least $1/6$. From now on take $g$ only in degree two. Then
$$
            \|g\|^2=p^3+o(1),\qquad Xg=p F+o_{L^2}(1),
                    \qquad Yg=p F+o_{L^2}(1).                    \tag{9}
$$
Indeed $\langle Xg,F\rangle=t$ because $XF=F$, and (6) gives $\|Xg\|^2=pt+o(1)$ while $\|F\|^2=p^2+o(1)$. The same calculation works on the other side.

Put $\xi=2X-1,\eta=2Y-1,\zeta=2Z-1$ and $z=(xy)^{-1}$. On physical pairs almost all available products are marked. In fact the available mass is $p^3+o(1)$ by convolution uniformity, which equals the marked mass $p^2/2+o(1)$ at this endpoint. Consequently
$$
                          F=XY\zeta(z)+o_{L^2}(1).                \tag{10}
$$
As in the first part of (6), we have
$$
       \langle Xg,\zeta(z)\rangle=p\langle g,\zeta(z)\rangle+o(1).
$$
To check the types, a coefficient of a function of $xy$ expands into entries of $\pi(x)$ times entries of $\pi(y)$. The $y$ pairing with $g$ leaves only the dual type of its $x$-type. If that dual is inequivalent to the original type, one must bound the **off-diagonal** $x$ block of $X-p$ between this pair of types. This follows by the same tensor-product argument for any two bounded degrees. The assignment to the dual is a bijection, so the Cauchy summation still applies. By (9),(10) the left side is $p^3+o(1)$ and hence $\langle g,\zeta(z)\rangle=p^2+o(1)$.

It follows that
$$
    g(x,y)=p\{XY+(1-X)(1-Y)\}\zeta(z)+o_{L^2}(1)
          =\frac p2\{\zeta(z)+\xi(x)\eta(y)\zeta(z)\}+o_{L^2}(1).
                                                                    \tag{11}
$$
For clarity, on the two mixed rectangles $g$ is negligible by (9). On the missing rectangle the squared norm remaining is $p^3-p^4+o(1)=p^4+o(1)$ and the pairing with $\zeta(z)$ is $p^2-p^3+o(1)=p^3+o(1)$. Its area is $p^2+o(1)$, proving (11) by expanding the squared error.

Write $T(x,y)=\xi(x)\eta(y)\zeta((xy)^{-1})$. From (11) and the paired invariance in §4, $T$ is almost invariant in $L^2$ under $(x,y)\mapsto(xa,a^{-1}y)$ for every $a\in L'$, uniformly. Indeed $\zeta(z)$ is unchanged. Apply this same assertion in the cyclic orientation $(z,x)$ with remaining label $y$. This time $(z,x)\mapsto(za,a^{-1}x)$ just translates $x$ on the left at fixed $y$. The law of $(z,x)$ is uniform when $(x,y)$ is uniform. Thus $T$ differs by $o(1)$ in $L^2$ from its average over left translations of $x$ by $L'$. But this average is orthogonal to $g$ by §4, whereas (11) gives
$$
                    \langle g,T\rangle=p/2+o(1),
$$
since the mean of $\xi(x)\eta(y)$ tends to zero. This last contradiction proves §1.

[CHECKPOINT] The non-full case uses two pivot conventions, as well as all three shadow cuts, and the active sign identities. No three-term recurrence theorem is used. The result requires a chart with one almost injective map. It imposes no bound on the other two multiplicities in the initial representation. Constant maps on all three parts would give a vacuous representation. The argument does not construct an injective axis in a general partial Latin table.

## 7. Checks and the metric version

[DATA] [Finite checker](code/check_codex_missing_pivots.py) checked 25,368 switch identities and 247,376 box samples, keeping missing vertices and the finite sign errors in (1). It also checked the spectrum on seven groups by integer projections, including 90 projections to eigenvalue $-1/2$ and 88,760 tests of the paired derived action. Examples include the quaternion group and $S_3\times C_3$, so the degree-two tests include non-real twists. The scalar comparison in (8) was checked at 5,001 rational values of $p$. These checks do not certify the limiting transfers or the earlier group-colour argument.

[Metric compression §§1–6](metric-compression.md) gives the same conclusion with approximate products in any group with a bi-invariant metric and a fixed separation on just one axis. Its §8 gives a consequence purely on the cell set.
