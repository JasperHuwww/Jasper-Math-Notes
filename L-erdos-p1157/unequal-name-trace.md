# Keeping a class-number term with unequal fibres

[PROOF, provisional hand proof] The crossed trace and the third-power test come from the parallel Ramsey notes [crossed name trace](ramsey/crossed-name-trace.md) and [crossed name mixing](ramsey/crossed-name-mixing.md). The issue here is that deleting atypical names or rounding all class sizes in the main term may cost much more than the entire class-number gain. We use the three physical shadows together, and condition the rectangle comparison on a commuting pair.

## 1. Statement

Let $X,Y,Z$ have sizes $a,b,c\asymp n$. Take $M\asymp n^2$ triples in a partial Latin table with exact names in a group $G$ of order $m$. In cyclic notation the names multiply to one in order $XYZ$. Put
$$
      k=\#\{\text{conjugacy classes of }G\},\qquad
      \Lambda=\frac{(abc)^4}{M^8}\mathcal N,\qquad
      \delta_X=M/(bc)
$$
and use cyclic variants. Here $\mathcal N$ counts pairs of ordered rectangles having identical physical output arrays, with repetitions. It is the same on all three projections by the cube description. For equal sides, $\Lambda=K/\delta^8$ in the notation of [eight-ten](eight-ten.md). Use the actual number $M$ throughout.

Assume that the three name laws $p_X,p_Y,p_Z$ of uniform physical vertices are $o(1)$ in total variation from uniform on $G$, and that $\max_{X,i} m p_X(i)=O(1)$, with the maximum over all axes. Then for all sufficiently late terms
$$
                             \Lambda\ge m .                        \tag{1}
$$
Under the additional assumptions that all three actual name-pair laws of a uniform entry are $o(1)$ in total variation from uniform on $G^2$ and all three ordered occupied-square counts are $o(n^3)$, take any fixed $0<\delta_0\le\min_X\delta_X$. Then
$$
 \liminf \frac{\Lambda-m}{k}
    \ \ge\ \frac{(\sqrt{1+\delta_0^8/3}-1)^2}{4}.                  \tag{2}
$$
If the sides are equal, the density tends to half, and each shadow has vanishing summed internal cut discrepancy from half as in [scale dichotomy (1)](scale-dichotomy.md), still with the occupied-square hypothesis, then
$$
                          \Lambda\ge m+16+(1-o(1))k .               \tag{3}
$$
In (3) we assume $m=o(n)$. Pair-law convergence follows from the other hypotheses there. The scale of the error is $o(k)$ even for $k=o(m)$. Substituting $1/2$ for the actual density in the normalization need not preserve this precision.

## 2. Support and marginal costs

Fix output $X$ and write $F_X$ for the zero-one shadow on $Y\times Z$. Use counting Euclidean spaces for matrices. Define
$$
 B_X=\frac{\sqrt{bc}}M F_X,\quad
 1+R_X=\|B_X\|_{S_4}^4,\qquad
 C(p)_{ij}=p((ij)^{-1}),\quad
 r_X=\|C(p_X-1/m)\|_{S_4}^4 .
$$
Let $\mathcal P_X$ consist of all physical output words of length four whose names fit a group rectangle. Write $S_X=|\mathcal P_X|$ and $N(w)$ for the number of ordered rectangles reading $w$. We have
$$
     S_X=\frac{a^4}m(1+r_X),\qquad
     T_X=\sum_w N(w)=\frac{M^4}{b^2 c^2}(1+R_X).                  \tag{4}
$$
For the first identity any three consecutive output names have exactly $m$ representations by input names. Sum the four weights in the fourth Schatten trace of $C(p_X)$, whose constant block contributes one. The second identity counts shadow rectangles. In particular with $\mu_X=T_X/S_X$,
$$
  \Lambda=m\frac{(1+R_X)^2}{1+r_X}
          +\frac{(abc)^4}{M^8}\sum_{w\in\mathcal P_X}(N(w)-\mu_X)^2 . \tag{5}
$$
We will use
$$
              \max_X r_X\le (1+o(1))\max_X R_X.                    \tag{6}
$$
Here and below (6) includes the case where the right side is zero.

Write $u,v$ for the unit constants on $Y,Z$. In the displayed orthogonal splitting,
$$
     B_X=uv^*+A v^*+u B^*+D,\qquad u^*A=v^*B=u^*D=Dv=0.
$$
The constant entry is one by normalization. The diagonal blocks of $B_XB_X^*$ or $B_X^*B_X$ give
$$
       \max(\|A\|^2,\|B\|^2)\le R_X/2,\qquad \|D\|_{S_4}^4\le R_X.
$$
Indeed the lower diagonal block is $AA^*+DD^*$ and its squared Frobenius norm is at least that of $DD^*$. Put $w_0=\max R_X^{1/4}$, $t_0=\max r_X^{1/4}$. For the actual name law $q_Y$ of a random entry, summing $A/\sqrt b$ over fibres gives $q_Y-p_Y$. Hence by the size bound
$$
        \|C(q_Y-p_Y)\|_{S_4}\le\sqrt m\|q_Y-p_Y\|_2=O(w_0^2),
$$
also on the other axes.

## 3. Averaging at a fixed product

Compress $B_X$ between normalized indicators of the input name fibres, inserting zero vectors for empty classes. This contraction $\mathcal C$ does not increase any singular value. On the resulting matrices use
$$
 \mathcal L(H)_{ij}=\mathbb E_{g\in G}
   \sqrt{m p_Y(ig)}\, H_{ig,g^{-1}j}\,\sqrt{m p_Z(g^{-1}j)} .
$$
Thus $\mathcal L\mathcal C(B_X)=C(q_X)$ exactly, by summing the physical mass along a product fibre.

The operator-norm bound for $\mathcal L$ is one. Test between two unit vectors and use Cauchy over $g$ on the norms of the two translated, weighted vectors. Each has mean square one. For the squared Frobenius norm, Cauchy on each orbit gives the factor
$$
      \max_{h} m\sum_{ij=h}p_Y(i)p_Z(j)\le1+o(1),
$$
since $m\sum_i(p_Y(i)-1/m)^2=o(1)$ and likewise on $Z$. These bounds give a factor $1+o(1)$ on the Schatten fourth norm. To see it directly, clip the singular values of $H$ at $s\ge0$. The image of the clipped matrix has norm at most $s$. Thus the sum of $(\sigma-s)_+^2$ over the singular values of the image is at most $(1+o(1))$ times the same sum for $H$, by the Frobenius bound on the remainder and the singular value perturbation inequality. Multiply by $12s$ and integrate to recover fourth powers.

Finally $\mathcal L\mathcal C(uv^*)$ uses the law of the inverse of the product of independent names. Its difference from the constant matrix has fourth norm $o(t_0)$. Indeed up to permutations or transposition a convolution matrix has entries $p(i^{-1}j)$, for which products implement convolution. The centered product uses two centered matrices, one of fourth norm at most $t_0$ and the other of operator norm at most the $\ell^1$ distance to uniform. With §2 this gives
$$
           t_0\le (1+o(1))w_0+O(w_0^2)+o(t_0).
$$
Also $t_0=o(1)$ by the size and total variation bounds. This proves (6) by considering subsequences where $w_0$ tends to zero or stays bounded away from zero. At an axis maximizing $R_X$, the first term of (5) is at least $m$ eventually, proving (1).

## 4. Crossing excess at any positive density

Keep an axis maximizing $R_X$, passing to a fixed choice on a subsequence. Use the crossing adjacency $A$ on $Y\times Z$, joining $(y,z),(y',z')$ when $(y,z')$ and $(y',z)$ are present with equal physical output. Its ordered mass is at least $M^2/a$ by the output degrees. Its fourth trace is
$$
          \mathcal N_{\rm tr}=\sum_w N(w)N(w^{\mathsf T}),
$$
by reading alternate row and column coordinates of a four-step closed walk. Here $w^{\mathsf T}$ interchanges the off-diagonal positions.

Drop pairs of names where either input size is outside a relative $o(1)$ window about its mean, with the window chosen so only $o(m)$ names on each side are atypical. This removes $o(n^2)$ positions and $o(n^3)$ ordered edges since degrees are $O(n)$. Pad each pair of names, including the dropped pairs, to the same size $L=(1+o(1))bc/m^2$ with isolates. One can use the largest retained block size. Extend $F_X$ by zero in this new board, denoting the resulting occupancy by $F$. Its block means are $\delta_X+o(1)$ in mean absolute error over $G^2$, by the pair-law hypothesis. Write $A_0$ for the modified adjacency divided by $\alpha=M^2/(abc)$.

Let $P$ move $(i,j)$ to $(is,sj)$ with uniform $s$ and then choose a uniform position in the target block. On every allowed pair $P^3$ has entry $k/(m^2 L)$ and $\operatorname{tr}P^4=k$. Indeed three steps $s,t,u$ realizing a specified step $g$ require $stu=uts=g$. Eliminating $t$ leaves a commuting pair after writing $s=gx,u=gy$, and there are $mk$ such pairs. All actual edges are allowed by the common output. Hence
$$
 \operatorname{tr}(A_0 P^3)\ge(1-o(1))k,\qquad
 \operatorname{tr}((A_0-P)\operatorname{diag}(F)P^3\operatorname{diag}(F))
               =(-\delta_X^2+o(1))k.
$$
The second formula uses the occupied-square hypothesis for $A_0$ and the mean absolute block estimate at both ends of a uniform step for $P$. By trace Hölder, with $\|P^3\|_{S_{4/3}}=k^{3/4}$, this forces $\|A_0-P\|_{S_4}^4\ge(\delta_X^8-o(1))k$. The trace remainder in [crossed name mixing §1](ramsey/crossed-name-mixing.md) now gives
$$
 \frac{\mathcal N_{\rm tr}}{\alpha^4}\ge\operatorname{tr}A_0^4
              \ge(1+\delta_X^8/3-o(1))k .                        \tag{7}
$$
Explicitly, in a diagonal basis for $Z_0=A_0-P$, subtract $\operatorname{tr}P^4+4\operatorname{tr}(Z_0P^3)$ from $\operatorname{tr}(P+Z_0)^4$. For each eigenvalue $z$ of $Z_0$ and corresponding diagonal element $p$ of $P$ the contribution is $6z^2(p+z/3)^2+z^4/3$. The off-diagonal coefficients are nonnegative by $z_i^2+z_j^2+z_i z_j\ge0$.

## 5. Restricting the variance

Let $\mathcal I$ consist of words in $\mathcal P_X$ with transpose also in $\mathcal P_X$. Then
$$
                          |\mathcal I|=(1+o(1)) k a^4/m^2 .        \tag{8}
$$
Indeed, inverting all output names, the array is $(d,e,f,f d^{-1}e)$ in reading order. Its transpose is legal precisely when $d^{-1}e$ commutes with $d^{-1}f$. There are $m^2 k$ name arrays, each coordinate marginal uniform by common left translation. Thus for the physical count the mean product of the four factors $mp_X$ on this law is $1+o(1)$ by boundedness and telescoping. This avoids an absolute $o(m^3)$ error in counting name arrays.

By Cauchy, $\sum_{\mathcal I}N(w)^2\ge\mathcal N_{\rm tr}$. Apply the reverse triangle inequality on this restricted set in (5). By (4), (7) and (8) the variance term there is at least
$$
 k\left(\sqrt{1+\delta_X^8/3-o(1)}
             -(1+o(1))\frac{1+R_X}{1+r_X}\right)_+^2 .
$$
Let $\eta=\sqrt{1+\delta_0^8/3}-1$. If $R_X\le\eta/2$, this proves (2) by (6). Otherwise the first term of (5) alone exceeds $m(1+\eta/2)$ eventually, since $r_X=o(1)$, and $m\ge k$. This proves (2) at the stated precision without a rate of convergence to equal sizes.

## 6. The half case

Here $a=b=c=n$, $M/n^2\to1/2$. Use the actual $M$ in (5) for the maximizing orientation, as before. In the lower-order estimates we may now use $\alpha=(1/4+o(1))n$ and $R_X=o(1)$ by the shadow cut bound. We need the following two estimates:
$$
 \frac{\mathcal N_{\rm tr}}{\alpha^4}\ge 16+2k-o(1+k),
 \qquad
       T_{\mathcal I}:=\sum_{w\in\mathcal I}N(w)
                     =(1/16+o(1))\,\frac{k}m n^4 .              \tag{9}
$$

For the first, the ordered crossing mass is $(1/4+o(1))n^3$ by the degree cuts on another projection. Its part with positive first end is $(1/8+o(1))n^3$ by testing the shadow cut between the two supports of each physical letter. The double positives cost $o(n^3)$. Retain only edges with opposite occupancy signs, and only name pairs with both signs of size $(1/2+o(1))n^2/m^2$. The lost atypical pairs again cost $o(n^3)$ edges. Use two sign types over every name pair and equal padding to size $L=(1/2+o(1))n^2/m^2$ per type. As in [crossed name trace (2)–(4)](ramsey/crossed-name-trace.md), keep also the diagonal in the fourth trace. Here are the details in the present normalization. Write $A_1$ for the retained adjacency divided by $\alpha$, and $P_1$ for the corresponding uniform walk reversing the sign and sampling over its new block. Then
$$
 \operatorname{tr}P_1^4=2k,\qquad
 \operatorname{tr}(A_1 P_1^3)=(2+o(1))k,\qquad
 \operatorname{tr}(A_1^2)=(4+o(1))n .
$$
Cauchy gives $\operatorname{tr}(A_1^2P_1^2)\ge(2-o(1))k$. Its diagonal part is $\operatorname{tr}(A_1^2)/(mL)=O(m/n)=o(1)$. Cauchy on the off-diagonal entries now gives at least $(2-o(1))k$ for the sum of their squares in $A_1^2$. The diagonal squares add at least $(16-o(1))$ since there are $(1+o(1))n^2$ positions. This gives the first estimate.

For the second, sample uniform group inputs $i,i',j,j'$ conditional on the product rectangle also fitting after transposition. The probability of this event is $k/m$. Each of its four input pairs is still exactly uniform on $G^2$. Indeed simultaneously multiplying both row names on the left and both column names on the right preserves the condition and is transitive on each pair. Weight this conditional expectation by
$$
                (mp_Y(i))(mp_Y(i'))(mp_Z(j))(mp_Z(j')) .
$$
The weight is bounded and differs from one by $o(1)$ in mean. Empty classes have weight zero. At uniform independent physical inputs within their four classes, replace the four occupation factors in turn by $1/2$. For each replacement, fixing the other row and column leaves a product test of one variable on each side. Its error, averaged with the weight, is $o(1)$ by the uniform pair marginal and the summed internal cut bound. Indeed the two class factors at the replaced position precisely convert the conditional cut error to the physical normalization, and the remaining two factors are bounded. This works even for repeated names because physical inputs are sampled independently with replacement. It proves the second estimate of (9).

In (5) use the full square on $\mathcal I$. Its normalized contribution is at least
$$
   \alpha^{-4}\big(\mathcal N_{\rm tr}
           -2\mu_X T_{\mathcal I}+\mu_X^2|\mathcal I|\big)
             \ \ge\ 16+2k-2k+k-o(1+k)
$$
by (4), (8), (9) and $\mu_X=(1/16+o(1))m$. Since $k\ge1$, this and (6) prove (3).

## 7. Scope of the applications

Under [terminal quadrangles §6](terminal-quadrangles.md) at a putative positive free extremum with its minimum degree floor and $K=o(n)$, the terminal group satisfies (2). In the near-half case there with $K(1+N/n^2)=o(n)$ for $N$ witnesses, (3) holds as well. In both applications the name laws and pair laws come from that result. For the individual upper bound on class size, every vertex has $\Omega(n)$ incident entries with typical partners on both sides, since the total exceptional populations are $o(n)$ and links are matchings. For a fixed name there are at most $m$ such partner name pairs, each allowing $O(n^2/m^2)$ physical pairs. This bounds the fibre size by $O(n/m)$, uniformly even for exceptional names. The internal cut input at half follows from [scale dichotomy](scale-dichotomy.md) for the terminal names themselves.

For arbitrary charts one may apply the inequalities to the exact subtable after deleting name errors if the stated assumptions hold there. The normalization must then use its own entry count. Passing from this subtable to a larger one is monotone for the unnormalized $\mathcal N$ only. Neither the class-number term nor the additive 16 excludes growing ordinary counts or even the trivial group at fixed positive excess.

## 8. Half with only the common cut estimate

There is a useful version requiring no size condition on the half case of [polynomial proofs §5](polynomial-proofs.md). Use its terminal group with the same minimum degree floor. The first estimate of (9) holds exactly as above. The only internal estimate used for that part is the distribution of **sign counts** on the name pairs, supplied by the actual pair law. Thus even without separate cuts,
$$
             \Lambda\ \ge\
                m+\big(\sqrt{16+2k}-\sqrt k\big)^2-o(k).           \tag{10}
$$
This follows by the reverse triangle inequality of §5, using $R_X=o(1)$ from the ordinary cut at half. For growing $k$ this keeps at least $(3-2\sqrt2-o(1))k$ beyond $m$. If $\liminf k/m>0$ the full (3) follows from the common cut estimate alone. Indeed [saturated names §3](saturated-names.md) gives mean absolute rectangle error $o(1)$ over the four input names by freezing the two other physical inputs. Conditioning on transposability then costs only $O(1)$. The same proof applies to the actual exact group reading with its typical sizes. The stronger independent cuts suffice even for $k/m\to0$, by §6.

The [finite checks](code/check_codex_unequal.py) include a negative control for (6) on a single specified axis. Split one output of a full group table of order at least two by giving the identity pair its own output vertex with the old name. The input shadow is full, so $R_X=0$, whereas $r_X>0$ on this output axis. Thus even the zero case cannot be proved from that one shadow by itself.
