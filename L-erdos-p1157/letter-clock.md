# A single vector per vertex for simultaneous logarithmic examples

[PROOF, provisional hand proof] The parallel [clock stars](ramsey/clock-stars.md) argument supplies the clock polynomial and the three pair readings. Its essential new feature is a correction by constant vectors, outside the model of [letter address §7](letter-address.md). Here is an independent check of the raw mechanism, a compression to one vector, and a leading-order calculation. Claims about the leading coefficient below concern this compressed construction alone.

## 1. Table and statement

Use $q=2^k\to\infty$ and a field $E$ of that size. The cyclic roles are $X,Y,Z$. A vertex in part $U$ consists of
$$
     h_U,s_U\in E,\qquad v_U\in\mathbb F_2^E,\qquad
                b_{UV}\in\mathbb F_2\ \ (V\ne U),\quad b_{UU}=0 .
$$
The order is $n_0=4q^2 2^q$. Write $x,y,z$ for the three clocks. Impose
$$
       x+y+z=0,\qquad s_X+s_Y+s_Z=y^3 z,\qquad
             (i_X,i_Y,i_Z)=(s_X+y,s_Y+z,s_Z+x).
$$
Use $V_{UV}=v_U+b_{UV}\mathbf 1$ and $a_{UV}=V_{UV}(i_V)$. Require
$$
 \begin{split}
   a_{XX}+a_{YY}+a_{ZZ}&=0,\\
   a_{XY}+a_{YX}+a_{XX}=a_{YZ}+a_{ZY}+a_{YY}
                      &=a_{ZX}+a_{XZ}+a_{ZZ}=t .                 \tag{1}
 \end{split}
$$
This bit $t$ is the colour. Use the **same mask** $M=1_{\{i_X,i_Y,i_Z\}}$ in all three columns. Overlaps count once, including a triple overlap. Complete the equations by
$$
 V_{XX}+V_{YX}+V_{ZX}=D_X\mathbf 1+M,\qquad
 D_X=1+a_{XY}+a_{XZ}+a_{ZZ},                                    \tag{2}
$$
and its two cyclic rotations.

Given two letters, their clocks and slots give all scalar data. Equation (1) determines the three active bits of the missing vertex, first its diagonal. The three vector equalities hold at their own addresses by (1) since $M(i_U)=1$. For a missing $U$, use the vector equality in column $U$ to recover $v_U$ with the correct diagonal bit. Its two other active bits give the offsets $b_{UV}$. The other two vector equalities are automatic, since their residuals differ from the first by constant vectors and vanish at their respective addresses. This proves unique Latin completion even at colliding addresses. A free off-diagonal offset on either member of a pair makes the colour fair at all fixed scalar data with the other member fixed. Thus both colours are half-regular. Also
$$
                           D_X+D_Y+D_Z=1+t.                       \tag{3}
$$

For any fixed $b>0$ we may take an ignored direct product with $l>b+1$ fixed copies of the clock and slot table and a cyclic addition table of order $q-1$. For either colour on the product, $n=n_0 q^{2l}(q-1)$, $K(\log n)^b=o(n)$ and $\log_2 K=q+O_b(\log q)$ when $l$ is chosen just above the threshold. On each of the three output axes the success of [letter pages](letter-pages.md) satisfies
$$
                  1024\,q S_0=78+O(1/q).                         \tag{4}
$$
In particular the maximum over the three directions can have logarithmic order. The proof of the order does not require the coefficient calculation in §§4–6. There are cubic unrestricted monochromatic four-sets on exactly seven vertices.

## 2. Clock check

Sample a full key and two iid full starts, then require the eight cells to have colour $t$ for the raw pair law. Denote the latter mass by $M_0\ge2^{-8}$. The two outputs have the same clock, the sum of the key clocks. Their slots are each the sum of the key slots plus the mixed rectangle difference of $y^3z$. In the two other clocks the increments $a,d$ are independent uniform (the two consecutive key clock differences in some order). The initial clock sum is fixed by the first key and one initial clock is uniform. Set $P_a(u)=au^2+a^2u+a^3$.

* On $X$ and $Z$, take $y$ as the first variable. The mixed difference is $dP_a(y)$ since $y^3 z=y^4+y^3 x$. Unless $ad=0$ its linear part over $\mathbb F_2$ has kernel $\{0,a\}$.
* On $Y$ take $x,z$. The difference is $dP_a(x+z)+(z+d)ad(a+d)$, bijective in $z$ off $ad(a+d)=0$.

Thus on all three parts the uncoloured equality probability of the two output slots is exactly
$$
              1-(1-1/q)^2(1-2/q)=4/q-5/q^2+2/q^3.               \tag{5}
$$
The exceptional probabilities on $Y$ use $q+2(q-1)$ ordered increment pairs with $ad(a+d)=0$. An important point is that slot equality is decided by clocks alone, leaving all key and start slots independent uniform.

## 3. Cancellation, size and weighted hits

Write the shifted part as $X$ by cyclically renaming roles in (1)–(3), retaining the original clock rule. For one realized pair in a colour, cancellation around each rectangle gives
$$
       V'_{XU}+V_{XU}=c_U\mathbf 1+e,\qquad
       c_X+c_Y+c_Z=0,\qquad e=\sum_{\text{eight cells}} M .
$$
The sum of constants is zero by (3). The common error $e$ has support of size at most 24. Take an independent uniform fresh $Y$, determine the true $Z$, and consider the other two pair readings at $X'$. The same experiment can start at $Z$. With $i'=s'_X+y$, the XOR of those readings is exactly
$$
     1+M(i')+e(i')+e(i_Y)+e(i_Z).                                \tag{6}
$$
Here $M$ is the mask of the fresh true entry. Indeed the three original bits at $i'$ add to $D_X+M(i')$ and the remaining unprimed terms add to $1+D_X$. This identity does not require a fixed colour of the new entry. Each of the three addresses in the errors is individually uniform. The first uses the fresh clock and the other two use the fresh slot with the clocks fixed. For unequal slots the event $M(i')=1$ costs at most $2/q$. It follows already that $S_0\le 78/q$ by (5), conditional on no requirements on the fresh pair. This coarse bound holds in the original order of parts and in both cyclic rotations.

An endpoint can have at most $q\cdot 8(1+q)^{24}$ possible partners, by the formula for $V'_{XU}$ and the common clock. Each clock and slot factor multiplies this bound by at most $q$. The odd cyclic factor gives a deterministic output from the key. Cauchy on the raw endpoint measure gives $K\ge r_X\gg n/(8q^{1+l}(1+q)^{24})$ using $M_0\ge2^{-8}$. On the other hand $K/n$, the raw mass of equal outputs, is at most $(4/q)^{l+1}$ by (5). This proves the size claims and allows us to exclude repeats at cost $o(1/q)$.

The actual hit lower bound from [clock stars §5](ramsey/clock-stars.md) also passes to this construction. In the two-draw measure $\Pi$ of [letter witness](letter-witness.md) group by the principal slot of the shifted output. The mass of two equal slots is at least $2^{-16}/q$ by Cauchy on the $q$ classes and on the conditioning. On equal slots $M(i')=1$. In either direction of (6), the loss due to the three errors on this event is at most $(72/q)(4/q)$ by (5) and the projection to the two outputs and a uniform pivot. Off both losses the other two readings agree in each direction and one is already a true match, giving both crosses. Thus $H_*\ge 2^{-16}/q-O(q^{-2})$ even after removing repeats by the chosen product. It is at most $S_0$. These lower and upper estimates do not require any assertion about several transported steps.

## 4. The eight colours before the fresh test

Continue to call the output part $X$ cyclically. We have, including all repeats,
$$
  M_0=2^{-8}+O(q^{-1}),\qquad
  \Pr(\text{eight prescribed colours},\ s_X=s'_X)
                 \le \frac{7}{256 q}+O(q^{-2}) .                 \tag{7}
$$
In this formula all eight colours are the one chosen colour. Expose all clocks and slots first, and then the three key vectors and their offsets. The two starting vectors with offsets are still independent uniform. On a given page at every step the current passive vector is the starting vector plus known key vectors, a known mask and a constant vector. That constant and the offsets so far are determined by previously queried coordinates of the starting vector and its offsets, by the solution in §1. In particular no earlier operation uses any fresh coordinate to determine those constants. At each of the first three steps the colour reads the current vector at the current $X$ address, and possibly also at its own passive address. This gives a new fair bit if the $X$ address avoids previous addresses on this page and the current passive addresses.

At fixed clocks the two $Y$ slots and the two $Z$ slots on one page are independent uniform, by inverting the path from the three key slots and the starting slot. Their four single-coordinate forms and their four pair sums (for the $X$ slots), up to constants, are all distinct. Thus the first-three conditions fail on probability $O(1/q)$ uniformly in the clocks. At the fourth step use the $YZ$ reading. It reads $v_Y(i_Z)+v_Z(i_Y)+v_Y(i_Y)$ plus offsets. Both passive vectors have the same starting vector term, so only the term at $i_Z$ survives from that vector. The $Z$ vertex in this step occurs once earlier on the page. Provided its two $X$ clocks differ, its two addresses are different. All other collisions with the last $i_Z$ again cost $O(1/q)$ by the distinct forms. Thus with this clock condition the two pages give eight independent bits outside scalar failures of probability $O(1/q)$, even conditioning on all key data. Without the condition we can still use six independent bits. The probability of the exceptional clock equality is $1/q$ since it sets one rectangle increment to zero. The same increment is used in both pages. This exceptional event implies equal closing slots. Apply (5), using that all these events are decided by clocks alone, to obtain (7) from $3\cdot 2^{-8}+2^{-6}=7/256$.

Without any clock conditions, the probability of a collision among the 24 old addresses is $O(1/q)$. Within one page use the preceding forms and the two increments for a repeated passive letter. Between the two pages each passive slot involves its own independent starting slot while the $X$ slots only involve key slots and clocks. For the $X$ addresses across pages at different corners the key-slot forms differ. At the same corner use the two independent starting clocks in the additive shift. Thus $|\operatorname{supp}e|=24$ outside a set of mass $O(1/q)$.

## 5. The fresh test and unrestricted hits

At unequal slots the bit $M(i')$ is the union of the two events $i'=i_Y,i'=i_Z$. For fixed old data the five events contributing to a zero XOR in (6) thus have sum of probabilities
$$
                        \frac{2+3|\operatorname{supp}e|}{q}.
$$
Their pair intersections cost $O(1/q^2)$ except on a set of old clocks of probability $O(1/q)$. Indeed $i'$ is a translate of the fresh clock $y$ and $i_Y$ is uniform independently of that clock, with
$$
              i_Y+i_Z=s_X+f(x,y,z)+y,\qquad z=x+y ,
$$
where $f$ is the original clock polynomial in the cyclically renamed coordinates. At fixed $x$, the right side is a nonconstant polynomial in $y$ of degree at most four, except possibly when the fixed clock is the original $Y$ clock with cube one. In the other two roles it has degree four or is a cubic plus a linear term (linear alone when the cubic disappears). Thus two prescribed values of $i_Y,i_Z$ have probability at most $4/q^2$ off the exception. Intersecting one of the two equalities with a prescribed address value either prescribes $i'$ and one fresh slot, or prescribes $i'$ plus the displayed polynomial, which has at most four roots after substituting $i'=s'_X+y$ and the prescribed value for the remaining address. In the latter calculation a linear polynomial can cancel $y$. Exclude also the at most one fixed clock per role making this linear cancellation possible. The intersection of the two equalities uses the displayed polynomial at zero. The old exceptional clocks have mass $O(1/q)$ by the uncoloured marginal bound, and the sum of the five probabilities is at most $74/q$ even there.

For unequal slots the actual colour and the $X'Y$ reading are independent fair bits conditional on the old data and fresh scalars. They use coordinates $i_X\ne i'$ of the fresh $Y$ vector with the same offset. Therefore a zero XOR contributes a factor $1/4$. The previous paragraph and (7) give exactly
$$
                 \frac{74}{1024q}+O(q^{-2})
$$
from unequal slots. Equal slots contribute at most half their mass in (7), using only fairness of the fresh match. Together these estimates give the interval $[74,88]$ up to $O(1/q)$ in (4). Section 6 computes the remaining contribution.

Finally, at a fixed pivot part, named $Z$ after rotation, sample a uniform pivot and two independent $X$ letters and solve the two $Y$ matches. The four pair readings include both crosses. Outside probability $O(1/q)$ the following coordinates on each input $X_a$ are distinct from the three active addresses of its matched entry. They are the two addresses used on that vector at the cross with $Y_b$, namely $s_{X_a}+y_b$ and $s_{Y_b}+z$. For the first compare $y_a,y_b$ and use the fresh clock of the other input against the other old addresses. For the second use the independent slot of $X_b$ given the clocks and the pivot. These two new addresses on the same input are distinct except on a further $O(1/q)$ event. A matched colour uses $v_{X_a}$ only at the pivot address in the $ZX$ reading. By §1 the solved $Y_a$ vector at any new coordinate depends on the corresponding $X_a$ bit plus terms fixed by the pivot, the scalar data, offsets and matched active coordinates. To see the independence of the two cross bits, use the bit of $v_{X_a}$ at $s_{Y_b}+z$ in each cross. It enters the opposite cross through $Y_a$ only if this address equals $s_{X_b}+y_a$, which costs $O(1/q)$ by the uniform pivot slot given the clocks and both input slots. Off these exceptions the two bits are independent of both original readings and of each other's cross. Thus each prescribed colour occurs in all four roles with probability $1/16+O(1/q)$. In the ignored odd cyclic factor, with probability $1-1/(q-1)$ the two inputs differ, giving distinct matched partners and both new labels distinct from the original pivot and each other by invertibility of two. This yields $(1/16+O(1/q))n^3$ ordered monochromatic hits on exactly seven vertices in the product for each pivot orientation and prescribed colour.

## 6. The equal-slot coefficient

Keep the corner order $Y_0 Z_0,Y_1 Z_0,Y_1 Z_1,Y_0 Z_1$, with $Y_0$ the independent starting letter and $X$ the output. Denote the three addresses at corner $i$ by $I_i,J_i,K_i$ respectively, $1\le i\le4$. Use the following four possible patterns of coincidences on the equal-slot event, up to mass $O(q^{-2})$.

* All 24 addresses are distinct.
* The two starting clocks agree. Across the two pages the corresponding $I_i$ agree.
* In each page the two $J$ addresses of each common $Y$ vertex agree.
* In each page the two $K$ addresses of each common $Z$ vertex agree.

Indeed the three causes of forced coincidences are zero difference of starting clocks and the two zero increments. Any two causes have joint probability $1/q^2$. Every address collision outside these forced identifications has probability $O(1/q)$ conditional on the clocks by the distinct slot forms used in §4. Equality of output slots depends only on clocks and costs $O(1/q)$, proving the exception bound.

For each pattern the eight colours and $c_Z$ are independent fair bits conditional on the scalar data. The following minor gives a short binary certificate. Use the four colours on one page as a column of four bits ordered from the first to the fourth corner. Vary only the indicated coordinate of a base vector, leaving its offsets fixed. The following changes affect only the indicated page among the two colour lists.
$$
\begin{array}{c|c|c}
\text{vector}&\text{coordinate}&\text{four differences in order}\\ \hline
 v_{Y_0}& I_1&1001\\
 v_{Y_0}& I_2&0101\\
 v_{Y_0}& I_3&0011\\
 v_{Y_0}& K_1\quad(K_1\ne K_2)&0111\\
 v_{\text{first key}}&J_1\quad(K_1=K_2)&1110
\end{array}
$$
Use the first three rows and just one of the last two. The last row uses a shared key, but its tested coordinate occurs only on the indicated page. The first three span the even vectors and the fourth chosen difference is odd. Finally flipping the first start at $I_4$ preserves all colours and changes $c_Z$ by one. Indeed it affects no earlier active bits, and at the last corner changes $a_{ZX}$ in $D_Z=1+a_{ZX}+a_{ZY}+a_{YY}$ without changing the two other terms.

For a reproducible substitution rule to check the table, work on differences and omit all scalar masks. With missing part $U$ and the next two cyclic parts $V,W$, calculate in order
$$
 \tau=a_{VW}+a_{WV}+a_{VV},\quad
 d=a_{VV}+a_{WW},\quad
 e=\tau+a_{VU}+d,\quad f=\tau+a_{WU}+a_{WW}.
$$
Set $v_U=V_{VU}+V_{WU}+(e+f+a_{WW})\mathbf1$, $b_{UV}=e+v_U(i_V)$, $b_{UW}=f+v_U(i_W)$. Apply with $U=Z,Y,Z,X$ in the four corners, starting with the single indicated flip and zeros elsewhere. In the $K_1\ne K_2$ row one also has $K_3\ne K_4$; the only possible within-page identifications there concern the $J$ addresses. The minor is unchanged by them. This is a calculation with input differences on a fixed scalar cell, independent of translations in the completion rule.

At equal slots the second $XY$ reading differs from the original by $c_X+c_Y=c_Z$ outside the address errors. The two shifted readings agree there by (6). The fresh match has the specified colour with probability $1/2$. The total error on equal slots is $O(q^{-2})$ by (5) and the uniform fresh-address estimate. Therefore the equal-slot term is
$$
           (4/q)\,2^{-9}\,2^{-1}+O(q^{-2}).
$$
Adding the unequal-slot term proves (4). In particular
$$
     \lim (\log_2 K) S_0=\frac{78}{1024}=\frac{39}{512}
$$
for both colours and every orientation. The [general regular-case lower estimate](letter-entropy.md) is $1/1024$. No optimality of the new coefficient is claimed.
