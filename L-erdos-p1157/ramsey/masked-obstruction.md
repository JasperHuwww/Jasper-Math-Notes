# Four colours can prevent three large neighbourhoods inside one prescribed mask

[Counterexample, provisional, priority independent review]

**Update.** The [one-third construction](third-mask.md) gives a stronger global obstruction. The one here is sharp for the individual-fibre criterion of §6.

## 1. Statement

The four-colour extension asked about in [masked transversals §4](masked-transversals.md) is false. In every binary base dimension $k\ge3$ there is a projective Latin lift with a four-colouring and a set $A$ of **more than one quarter** of its points for which the following holds.

For every actual transversal with two hits in $A$, let $c$ be its colour. At every external base point $h$, **at least one** of the three hits has no partner in $A_h$ in colour $c$. Here any actual partner in $A_h$ is tested, with no restriction on the other point of its spoke. In particular even the weaker event in (1) of that note is empty. This establishes the sharp three-versus-four boundary for the prescribed-mask conclusion at densities up to $1/4$.

This concerns large neighbourhoods inside one prescribed set. It neither contradicts [grouped transversals (12)](grouped-transversals.md), which allows the class to be selected after seeing the transversal and base centre, nor gives a counterexample to the four-colour count of all four-block configurations.

## 2. Split the base into a coset and its directions

Call base points odd or even according to one nonzero binary functional. Let $O$ be the odd points, $d=|O|=2^{k-1}$. Each base line either consists of three even points or is $\{u,v,p\}$ with $u,v$ odd and $p=u+v$ even. Set $b=2^d$.

* An actual point over $u\in O$ has a bit $a_u$ and bits $L_u(w)$ for $w\in O\setminus\{u\}$. Retain precisely the points with $a_u=0$.
* A point over an even $p$ has bits $Y_p(w)$ for all $w\in O$. Do not retain any of these points.

Thus $|A|=db/2$ out of $(2d-1)b$. On all-even lines use any full Latin table with any colouring. For each unordered pair of odd points fix an order, independently of other pairs. Write $f_c(u,v)$ for the bit of $c\in\mathbb F_2^2$ assigned to $u$ by the order of $\{u,v\}$, so $f_c(u,v),f_c(v,u)$ jointly determine $c$.

## 3. A full table without leakage from outside the mask

For $p=u+v$ use the two odd actual inputs to prescribe
$$
          Y_p(u)=L_u(v)+a_v,\qquad Y_p(v)=L_v(u)+a_u.                 \tag{1}
$$
Give the block the unique colour $c$ satisfying
$$
                Y_p(u)=f_c(u,v),\qquad Y_p(v)=f_c(v,u).
$$
For $w\in O\setminus\{u,v\}$ require
$$
  Y_p(w)=1+L_u(w)+L_v(w)+f_c(u,w)+f_c(v,w)+f_c(w,w+p).                 \tag{2}
$$
All operations are in $\mathbb F_2$. The expressions are defined since $p$ is nonzero even and $w+p$ is odd.

For fixed actual input at $u$ and the even point $Y_p$, the colour is known from $Y_p$. Recover $a_v$ from the first equation of (1), $L_v(u)$ from the second and every other bit of $L_v$ from (2). The same recovery holds interchanging $u,v$. Thus the table is Latin on all inputs. In particular the colour of **any** block through this even point and an odd partner over $w$ is specified by the pair of coordinates $Y_p(w),Y_p(w+p)$, regardless of either retention bit.

## 4. Excluding the three neighbourhoods

A transversal with two retained hits has odd inputs $u,v$ with $a_u=a_v=0$ and middle point $Y_p$ where $p=u+v$. Any candidate base centre must be an odd $w$ outside $\{u,v\}$. Suppose first that the hits at $u$ and $v$ both have a colour-$c$ partner in $A_w$. These may be two completely different actual points. By (1) on the respective lines, both partner bits vanish, so
$$
                      L_u(w)=f_c(u,w),\qquad L_v(w)=f_c(v,w).
$$
By (2), $Y_p(w)=1+f_c(w,w+p)$. Thus the even hit cannot have a colour-$c$ partner over $w$, even without any mask restriction. This proves §1.

The loss in the full-link argument of masked transversals §5 can be seen exactly. For fixed $p$ and a fixed odd pair $\{u,v\}$, the whole matching at $Y_p$ has one colour specified by its two selected coordinates. In that colour its portion with both ends retained has size $b/4$, since $a_u=0$ and $L_u(v)=Y_p(u)$ suffice. Accordingly, for each colour the middle support is one quarter of the middle fibre, while its sizes at each outside input within the mask are one half. There is no middle half-size equality.

## 5. Completion and an unmasked check

One padding bit per point, with the three padding bits summing to zero, gives new fibre size $b'=2^{d+1}$. Since $d+1$ is odd, [Steiner stars §1](steiner-stars.md) completes these transversal systems by filling each enlarged fibre with a common extra point. Keep both padding values of the retained points and omit the extra point. Their fraction among the $(2d-1)b'+1$ points is still greater than $1/4$. The obstruction concerns transversal blocks and external base centres only. For a direct check on the scope, an unmasked colour-$c$ neighbourhood at an odd hit on a spoke to another odd fibre always has size $b/4$ before padding. One bit of the partner and one independent address of its list prescribe the two required values. The arbitrary third-point rule is not needed in this count.


## 6. A matching positive threshold in the individual fibres

[Proof modulo finite vector Ramsey, provisional, priority independent review]

Suppose for some fixed $\epsilon,\gamma>0$ at least $\gamma M$ base points have $|A_p|/b\ge 1/2+\epsilon$. Then the full conclusion of [masked transversals (1)](masked-transversals.md) holds with **four** colours, including the requirement of a retained opposite point on the middle spoke, with a constant depending on $\epsilon,\gamma$. Sections 1–4 show that the strict excess over $1/2$ cannot be omitted even for $\gamma=1/2$. This gives the conclusion at every total density bounded strictly above $1/2$. The total density in §1 is only asymptotic to $1/4$.

### 6.1. The outside inputs

Suppose otherwise. Apply the affine selection of masked transversals §2 with the new set of available base points. Work in a growing reduced binary space, adding the chosen affine origin to each odd point as in §5 there. All odd points have masks of a common limiting proportion $\alpha\ge1/2+\epsilon$, uniformly by recording their sizes. All individual masked-transversal success probabilities tend uniformly to zero at a cutoff $\theta\downarrow0$. Throughout, use only odd-even-odd lines, in reduced order. On any such line $B$ generate the uniform masked transversal by independent inputs in the two odd masks. Its density relative to the original block law is bounded by 4.

For an odd hit use the threshold support in colour $c$ towards the mask at the other odd point. For an even hit use the support counting blocks of colour $c$ with both odd points retained. Use cutoff $\theta b$ for each. The two outside roles each have limiting support sizes $1/2$ in their respective masks and each colour has probability $1/4$ on the masked input pair. This follows by applying masked transversals §3 to four colours and keeping equality in its last estimate. In particular both outside averages there equal $1/2$ almost surely. We also need row $b$ of [grouped transversals (2)](grouped-transversals.md), on the same long-prefix transversal as row $a$, tagging the first bit with the affine origin. All those centres are odd. The identical argument of masked transversals §3 applies because the marked sublists are as proved in grouped transversals §2, with no change to the domination at the middle. In every reduced span the first-bit tag is the first coordinate, including on the sublists. Again equality gives half averages at both outside roles. No equality is asserted for the middle average.

Consequently, conditional on the mask at a fixed odd hit, two same-colour support signs $F=2I-1$ on any two different incident lines have inner product $o(1)$ if both use the same role $i\in\{1,3\}$. In detail, the two types $(1;D_0,D_2)$ for role 1 and $(3;D_0,D_6)$ for role 3 in [heavy transversals §4](heavy-transversals.md) have this property by the second moments in rows $b,a$ respectively. Hold one line fixed and replicate the other by adding separate unit tails to its other generator, keeping the hit and the fixed line unchanged. For role 1 the generator is the second reduced row and for role 3 it is the first. Each pair of replicas has the respective type just listed, and the original comparison type with the fixed line is preserved by the identity on the first three columns. All tags are preserved. Cauchy with the mean of arbitrarily many replicas now gives the assertion, uniformly since there are finitely many comparison types.

By the two-input rectangle argument of [grouped transversals §7](grouped-transversals.md), at each odd hit the active colours towards the opposite mask form a two-element set except on a set of masked measure $o(1)$. Two positive-mass patterns at opposite roles have intersection size one. Thus one outside role $i_*$ uses only one complementary pair in the limit. On every line at that role the four signs have the form $\pm\beta$ up to vanishing probability for one fixed balanced four-sign vector $\beta$. The point of this observation is that two signs at this same role are opposite in the actual colour exactly when they are opposite in the reference colour, outside a negligible set.

### 6.2. Ordering the lines through the same middle point

In dimension $n$ take the even point $p=e_n$. Its lines with odd ends are indexed by binary prefixes of length $n-1$ beginning in 1. Each prefix gives its two possible extensions $u,u+p$, ordered by the last bit. Take the family $\mathcal B$ of all these lines, of size $m=2^{n-2}$. For any two different lines every pair of hits, one odd point from each line, is compared at the same first differing prefix bit. The endpoint with bit 0 there has role 1 on their joining line and the endpoint with bit 1 has role 3. Thus **each unordered pair** can be oriented $(B,D)$ so that for either odd endpoint $h$ of $D$, both odd endpoints of $B$ have role $i_*$ on their respective lines to $h$. This uses the same $i_*$ for all pairs.

For a uniform actual middle point $y$ over $p$ let
$$
     d_B^c(y)=b^{-1}\#\{\text{blocks in colour }c\text{ over }B
                        \text{ through }y\text{ with both ends retained}\},
     \qquad W_B^c=1_{\{d_B^c\ge\theta\}}.
$$
Uniformly in $B,c$, we have
$$
        \mathbb E_y d_B^c=\alpha^2/4+o(1),\qquad
        \mathbb E_y(d_B^c-\alpha/2)_+=o(1).                         \tag{3}
$$
The first follows from the quarter mass with masked inputs. For the second, the matching at $y$ uses every first input once. At most $(\alpha/2+o(1))b$ of those inputs are in the first masked support. The normalized count of colour-$c$ pairs in the masks outside that support costs at most $\theta$ in mean over $y$. This estimate does not require the matching to take the first mask into the other mask.

### 6.3. An upper bound from the two ends of the second line

For an oriented pair $(B,D)$, let $X,Z$ denote the independent masked outside inputs on $B$, $Y$ the resulting middle point and $C$ the true colour. We claim in mean over these oriented pairs that
$$
                         \mathbb E W_D^C(Y)\le1/4+o(1).              \tag{4}
$$
For each odd endpoint $h$ of $D$ write $F_X^c(h),F_Z^c(h)$ for the signs at the outside inputs towards the mask over $h$. On $C=c,W_D^c(Y)=1$, the case of two positive signs has probability $o(1)$ by the failure of the required conclusion and bounded domination. We show that the case of two negative signs also has probability $o(1)$ in mean.

For fixed $B,c$ and one choice of endpoint of every outgoing $D$, work first under the independent law of a masked $X$ and an **unrestricted** $Y$. There is one common event $E$ that the remaining input $Z$ is retained and the actual colour on $B$ is $c$. The functions
$$
                            F_X^c(h) W_D^c(Y)
$$
have pairwise inner products $o(1)$ for distinct outgoing $D$ by §6.1 and independence. For any choices of signs in front of these functions, the squared norm of their sum is at most $m+o(m^2)$. Choosing the signs of the inner products against $1_E$ and applying Cauchy gives
$$
           \sum_{D:\,B\to D}
             \left|\mathbb E[1_E F_X^c(h) W_D^c(Y)]\right|=o(m).
$$
This avoids dividing by the possibly small outdegree. To return to the masked block law divide by the other mask proportion, bounded below. Repeat with $Z$ as input and for the other choice of $h$. Thus the signed individual means on the indicated event are negligible in absolute value on average. For two signs the difference between the positive-positive and negative-negative indicators is half their sum. This proves the claimed exclusion of two negative signs.

Consequently on $W_D^C(Y)=1$ both choices $h,h+p$ give opposite signs at the outside inputs except with probability $o(1)$ in mean. Replace the actual colour by the reference colour as in §6.1. For each of $X$ and $Z$ the pair of reference signs towards $h,h+p$ is asymptotically uniform by the half sizes and orthogonality in §6.1. The lines at a given outside hit are distinct since $p$ is not that hit. The two pairs of signs are independent across the two masked inputs before testing $C$ or $W$. Their probability of being coordinatewise opposite tends to $1/4$. This proves (4).

### 6.4. The symmetric lower charge

For each oriented pair the exact mean on the left of (4) is
$$
               \frac{\sum_c\mathbb E_y[d_B^c(y)W_D^c(y)]}
                    {(|A_u|/b)(|A_{u+p}|/b)}
$$
where $u,u+p$ are the ends of $B$. Here the denominator tends uniformly to $\alpha^2$. By (3), $W_D^c\ge 2d_D^c/\alpha$ up to a nonnegative error of mean $o(1)$, also accounting for values below the cutoff. Thus the mean over the oriented pairs is at least
$$
          \frac{2}{\alpha^3}\sum_c\mathbb E_{\{B,D\},y}
                                d_B^c(y)d_D^c(y)-o(1).
$$
This expression is symmetric in the two lines, so its average uses every unordered pair exactly once. Allowing equality of the lines costs $O(1/m)$. Jensen at the middle point and then (3) bound the last display below by
$$
                         \frac{2}{\alpha^3}\,4(\alpha^2/4)^2-o(1)
                                  =\alpha/2-o(1).
$$
With (4) this implies $\alpha\le1/2$, a contradiction. This proves the positive threshold.

## 7. Checks

The [checker](check_masked_obstruction.py) uses all 64 choices of the odd-pair orders at base dimension three. It checks all 98,304 odd input pairs and both inverse directions, 49,152 queries with an unretained output, and 49,152 tests of retained outside inputs and an external odd centre. A further 8,000 sampled larger input pairs check the formula and obstruction. These finite checks address the counterexample. The positive threshold uses the limiting argument in §6.
