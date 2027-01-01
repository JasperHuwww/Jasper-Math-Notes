# The limiting minimum for four colours on the random three-tag lift

[Provisional local proof modulo the earlier hand arguments, arithmetic removal and the specified finite checks. Independent review requested. No Lean certification or external priority claim.]

## 1. Statement

Use the model of [four-palette §§1,6,8](four-palette.md). The base is the projective binary Steiner system on the $n=2^d-1$ nonzero points. Each point has three physical tags, giving $N=3n$. Prescribe the Latin table on each base line and the part to be relabelled. On these parts apply independent random permutations with uniform single images. Add the intrafibre triples. The four-colouring may depend on the tables. Count unordered sets of four distinct blocks on **exactly seven points**. A sail consists of three spokes with a common hub and a transversal meeting each. The other seven-point sets are called nonsails.

With high probability, subject to $o(N^3)$ monochromatic nonsails, the minimum normalized number of monochromatic sails in the limit is
$$
                 \boxed{\quad\frac{1895}{746496}\quad}.            \tag{1}
$$
In sequence language, the lower bound is this constant minus $o(1)$ in $N^3$ units on the high probability comparison events. A construction attains the limit with $O(N^2)$ monochromatic nonsails. There is no prescribed bound on the number of six-point Pasches. The result does not optimize the unrestricted sum of the two seven-point counts or treat arbitrary hosts.

The deterministic assertion is
$$
             s_\infty=\lim_{d\to\infty}s_d=33+159/512
                               =17055/512,                        \tag{2}
$$
using the finite minimum of four-palette §8. We give the last comparison in full. The finite result of §5 now has an explicit sufficient threshold $d\ge15$ in [finite planes](finite-planes.md). Section 4 there gives a transfer of the numerical bound without invoking induced removal. [Kernel charts](kernel-charts.md) describes the colourings attaining the limiting value.

## 2. A four-space inequality with four shifted indicators

Take an admissible pair $f,B$ from four-palette (7) on $V=\mathbb F_2^d$. Thus $B$ has invertible sum on each line and the four omissions are $f+Bc$ for $c\in G=\mathbb F_2^2$. The owner $\chi(L)$ of a line is the colour with zero omission sum there. For each three-space $W$ let $k_c$ count the lines it owns in colour $c$, $J_c=1_{k_c=7}$, $J=\sum_c J_c$, and $T=1_{\exists c:\ k_c=4}$. Set
$$
          R=1-J-T,\qquad F_c=J_c-R/8,\qquad A=S-33 .
$$
Here $R$ includes the planes with $k_c=3$ but no $k_d=4$. It is a single common indicator for all four functions. We have $A\ge T$ by four-palette §5.

On a four-space $U$, let $m=\sum J$, $r=\sum R$, $A_U=\sum A$, using all fifteen planes. Use the marks of [shared lines §1](shared-lines.md). A plane $W$ is marked at its line $L$ when $k_{\chi(L)}(W)=4$. On ordered pairs of distinct planes let $h$ count both marked at their common line and $g$ count the first having $J=1$ and the second marked there. Write
$$
 \begin{split}
 D_U&=\sum_{\{W,W'\}\subset U}\sum_c(F_c(W)-F_c(W'))^2\\
    &=m(15-m)+mr/4+r(15-r)/16.
 \end{split}
$$
The sum uses unordered pairs. Two indicator-one planes in $U$ always have the same owner because they share a line. The four vectors of values, according to the owner, are coordinate vectors at $J=1$. At $T=1$ the vector is zero and at $R=1$ all entries are $-1/8$. Thus the squared distances for pairs of types $JT,JR,TR$ are $1,84/64,4/64$, respectively. This proves the identity.

The finite comparison is
$$
       D_U+\tfrac{83}{320}(h-g)
            \ \le\ \tfrac{637}{120}A_U+\tfrac{37}{60}(15-m).      \tag{3}
$$
If $m=0$, then $h\le8\sum T$, $r(15-r)\le14\sum T$ and $(8\cdot83/320+14/16)<637/120$. For $m>0$ the two implementations below check (3) after normalization.

Choose an indicator-one plane, name its owner zero by translation, and subtract a linear map from $f$ so that it vanishes on that plane and one outside generator. By the affine line-matrix lemma of four-palette §5 the inside matrices on lines are constant or split according to incidence with one point. Make the value off its pencil the identity by an output change. Any coordinate changes used are invertible and preserve the score and all incidence statistics. We can realize the line matrices with point matrices identity except at that pencil point, by putting the other matrix there. The discrepancy on points has zero sum on all inside lines, so can be removed by a linear shear. The matrix at the outside generator can be set to zero as well.

* [First checker](check_shared_lines.cpp). Use point 1 and one representative from each conjugacy class for the inside choice. As in palette variance §1, the numbers of compatible matrix extensions are $636,188,188$. For each use all $4^7$ outside offsets with the chosen generator fixed. Scores come from the single-colour $(k,z)$ table. The calculation of $h$ uses all four colours, including marks owned by a colour different from zero. The calculation of $g$ uses the common owner of the $m$ planes.
* [Second checker](verify_shifted_planes.cpp). Use point 7, all six choices without conjugacy reduction, and shear to zero on the four basis elements. At each new point try all 16 matrices, checking every completed line. Score each restriction by counting linear maps avoiding the seven actual omissions, independently of the score table. For each plane normal choose an exterior coordinate vector and set its image to zero to enumerate the 64 linear maps once. At each of the 35 lines with its actual owner, count the marked planes and indicator planes directly among the three incident planes. If these counts are $t,j$, add $t(t-1)$ to $h$ and $tj$ to $g$. This implementation visits 25,821,184 normalized cases including repetitions.

Both give 1,791 profiles and precisely the following equality profiles in the order $(m,A_U,\sum T,g,h)$,
$$
  (1,2,2,0,0),\quad (4,8,8,32,32),\quad (8,7,7,56,0),
                          \quad(15,0,0,0,0).
$$
The first checker also tests the earlier (unshifted) shared-lines price. Its reported gaps for (3) use the scale 960. The second uses the squared distances directly. These are separate local implementations, not independent reviews of the full proof.


## 3. Averaging the comparison

Pass to convergent subsequences for all the bounded statistics below. All displays in this section use limits. Take
$$
      p_c=\mathbb E J_c,\quad p=\sum p_c,\quad
      v=p-\sum p_c^2,\quad \rho=\mathbb E R,\quad a=\mathbb E A .
$$
For any bounded real function $F$ of a plane,
$$
 \frac12\mathbb E(F(W)-F(W'))^2\ \ge\ \frac47\operatorname{Var}F  \tag{4}
$$
where $W,W'$ are ordered distinct planes in a uniform four-space. To recall the argument, represent them using a common pair of generators and independent third generators. Set the function to zero when its three arguments are dependent. The function on triples of independent uniform draws is invariant under invertible binary changes of basis. On each nonzero Fourier orbit of rank $j$ the fraction with third frequency zero is $(2^{3-j}-1)/7\le3/7$. Hence conditioning on the first two generators keeps at most $3/7$ of the variance. Removing degeneracies of the four draws incurs only $o(1)$ before taking limits.

Apply (4) to each shifted function and sum. There are 105 unordered pairs per four-space. Since $J_cR=0$,
$$
 \mathbb E D_U\ge120\sum_c\operatorname{Var}F_c
      =120\big[v+p\rho/4+\rho(1-\rho)/16\big].                     \tag{5}
$$
In particular the mixed term has a **positive** sign. The last term includes the four uses of the same shift.

Given a uniform line $L$ let $P_L$ and $Q_L$ be the conditional probabilities of $J=1$ and of being marked respectively, in a uniform incident plane. Two independent extensions through $L$ agree with probability $o(1)$. Conditional on being distinct they give the ordered-pair law used above. Applying (4) to the original $J_c$ and using that different owners cannot share a line gives
$$
   \mathbb E P_L^2\le p-4v/7.
$$
The two terms with marks use ordered pairs, so
$$
          \mathbb E(h-g)=210\,\mathbb E(Q_L^2-P_LQ_L)
                      \ge-\tfrac{210}{4}(p-4v/7).                 \tag{6}
$$
No conditional independence of the marks and the owners in a *single* plane is used. Combining (3), (5) and (6),
$$
 \frac{637}{8}a\ \ge\
 120\big[v+p\rho/4+\rho(1-\rho)/16\big]
  -\frac{210\cdot83}{4\cdot320}(p-4v/7)-\frac{37}4(1-p).           \tag{7}
$$

## 4. A low score forces a spanning seed

Assume $a\le .311$. By [one column §3](one-column.md) and [plane repair §6](plane-repair.md),
$$
              p\ge1/2-5a/9>.327,\qquad v\le a .
$$
Suppose each $p_c\le .30$. Then $v\ge .70p$, so $p<1/2$. Convexity at the cap gives $v\ge p-.30^2-(p-.30)^2$. Also $\rho\ge1-p-a\ge .689-p$ because $A\ge T$. The right side in (7) increases with $v$ and with $\rho$ on this range, the latter by $p/4-1/16>0$. Substitute both lower bounds. The resulting lower bound for $a$ is a concave quadratic in $p$. At $.327$ and $.5$ its respective values are
$$
             793482349/2548000000,\qquad 4552007/9100000,
$$
both strictly above $.311$. The [rational checker](check_shifted_bounds.py) verifies the comparisons, the squared distances and the normalization.

Consequently some $p_c>.30$. Apply the single-map result of [plane repair §§1–5](plane-repair.md) to that particular omission. Its cost in (1) there is at most $a$. The repaired omission differs from a linear map on at most $.133+o(1)$ of the points. In the absence of a spanning seed in any column, [matrix seeds §§1–4](matrix-seeds.md) gives
$$
                         a\ge62377/200000>.311,
$$
again impossible. Here a spanning seed means a four-space in one nonzero column with two line colours and no monochromatic plane, whose special extension directions span the whole quotient. A special five-space has no monochromatic plane in that column. The term refers to the line sums of the column, not the physical block colours.

This proves that on any sequence without a spanning seed and in growing dimension the liminf of the score excess is **strictly greater** than $.311$. Otherwise take a convergent subsequence witnessing a smaller or equal limit, including the other bounded statistics. In particular for all sufficiently large finite dimensions every admissible pair with mean excess at most $.311$ has a spanning seed. The explicit finite audit is given separately in [finite planes](finite-planes.md).

## 5. Sharpness, finite equality and the host

Apply [spanning columns §§1–4](spanning-columns.md). In dimension $d$ let $p_i^{\rm rk}$ be the probability that a uniform plane projects to rank $i$ under a fixed surjection onto a four-space. The spanning comparison gives
$$
          \mathbb E A\ge12(p_0^{\rm rk}+p_1^{\rm rk}).
$$
The right hand side tends to $12(1+15\cdot7)/16^3=159/512$, below $.311$. Thus in every sufficiently large dimension,
$$
                     s_d=33+12(p_0^{\rm rk}+p_1^{\rm rk}).         \tag{8}
$$
Indeed the high-score case already exceeds this quantity, and the low-score case has a spanning seed. Use the same field example as in four-palette §9 to attain it. In $G=\mathbb F_4$ take $f=0$ and let $B$ be multiplication by the pullback of $1+u(t_1t_2+t_3t_4)$ at nonzero $t$ in the quotient and $u$ at zero, with $u^2+u+1=0$. Planes of ranks zero and one score 45. Rank two has the pencil of the kernel point different from the other lines and rank three restricts the nonsingular polar form to a nonzero form. Both score 33. This also follows from the construction check in four-palette §9. The exact equality classification and linear stability in the normalized deterministic problem are inherited from spanning columns. The reduction from the random host uses qualitative approximation and does not give a linear error rate there.

For the host, four-palette §§1–5,8 reduce the joint membership tests, up to $o(N^2)$ block edits and the stated chart changes, to an admissible pair for counting. Four-palette §6 converts the score to unordered sail density by $1/(6\cdot3^7)$. Conversely the field example with identity charts gives a partition avoiding the seven-point nonsails among transversal blocks, and the intrafibre contribution is negligible. This proves (1) conditional on those earlier transfer inputs. Nothing here requires simultaneous identity charts for the actual unedited colouring.

**Review dependencies.** The new argument through (7) uses the finite four-space check and Fourier projection. The remaining deterministic dependencies are the plane table, one-column collision inequality, the earlier unshifted variance estimate for $v\le a$, single-map repair, matrix-seed comparison, and the full spanning-column argument including its coupled offset certificates. The host reduction additionally uses bounded-fibre comparison, Pasch gluing, global alignment and arithmetic removal. Verification of (3) alone does not certify these steps.
