# Putting the loop letter first

[PROOF and obstruction for a stronger choice] Use the path and coefficients of [double loop](double-loop.md). Here a reading at vertex $i$ means $X_i$ or $Y_i$. For a face $e=(s,t)$ call $X_i$ its reading at $i$ if $i$ and $s$ have the same parity, and $Y_i$ otherwise. We work with consecutive representatives on a segment. We make no parity identification across the zero vertex.

## 1. A local cancellation

For a loop letter $c$ and an ordinary letter $a$ on $e$, the pinned formula $[ac]X_i=J_i^s(a,c)$ gives
$$
                  [ca]D_i=0
$$
on the reading $D_i$ of $e$. Indeed for $i$ of the same parity as $s$ the formula is $(a_i-a_s)c_i$. Apply the shuffle, or interchange rows and columns for the other parity by $J^s+J^t$. Further, in the notation of double loop (3),
$$
              U_i(ca)=-p_i l_i^c,\qquad
              p_i=a_{p_{s\bmod 2}(i)}-a_s .
$$
This follows by the two-letter shuffle in $1-U_i$ and double loop (4).

Take an ordinary pair $e=(v,t),f=(s,v)$ with letters $a,d$. Use the primitive of parity circuit (2). For $Z_i=[ad]X_i$ it gives $\Delta Z_i=p_i\Delta d_i$ using the parity of $v$. By the shuffle, $\Delta[da]X_i=(d_{p_{s\bmod2}(i)}-d_s)\Delta a_i$. Consequently
$$
          \Delta G_i(cad)=l_i^c(\Delta Z_i-p_i\Delta d_i)=0,
                 \qquad \Delta G_i(cda)=0 .                     \tag{1}
$$
The initial terms vanish by the loop omission. Thus it is consistent to prescribe **both** leading-loop coefficients to be zero on both readings everywhere, through weight three. They are two independent Lie coordinates, and their raw sequences have zero $K$ pairing by the signed mask sum. At a pin each reading already omits the corresponding ordinary letter below degree three, so the two zero coefficients give precisely its mixed omission. This prescription on a dual pair uses no corrections away from the segment.

Under these prescriptions, for a further distinct loop letter $b$ one has
$$
                       \Delta G_i(cadb)=0                        \tag{2}
$$
edge by edge. Indeed $U_i(cad)=-l_i^c(Z_{i+1}-p_i X_{i+1}(d))$, where we use $X_i(w)=[w]X_i$. Formula (3) of double loop divides the desired expression into $l_i^c$ times
$$
 \Delta X_i(adb)-p_i\Delta X_i(db)
                         -(Z_{i+1}-p_i X_{i+1}(d))\Delta b_i .
$$
The shuffle with $X_i(bda)=0$ gives $X_i(adb)=b_i Z_i-X_i(a)X_i(bd)$. Substitute this and $X_i(db)=b_i X_i(d)-X_i(bd)$. The expression becomes
$$
 b_i(\Delta Z_i-p_i\Delta d_i)
 -(X_{i+1}(a)-p_i) X_{i+1}(bd)+(X_i(a)-p_i)X_i(bd)=0.
$$
At each endpoint either the $a$ value is $p_i$ or the $d$ face uses its row reading there, giving $X(bd)=0$. This is a separate cancellation for the indicated order, without asserting that this stronger choice already solves all other orders.

## 2. Why extending the same choice to arbitrary pairs fails

For two arbitrary ordinary letters $a,b$ try to impose $[cba]=0$ on the reading of the $a$ face and $[cab]=0$ on the reading of the $b$ face at every vertex, for every loop letter $c$. This is impossible even if one allows arbitrary middle coefficients for $a,b$ subject to the lower pins. Use the first tile of the order in [double loop §9](double-loop.md), and faces with respective rows $1,4$, for example $(1,2),(4,5)$. Let $a$ read the third local bit and $b$ the first. At vertex 1 the row omits $a$ and the proposed rule on the $b$ face gives $[cab]Y_1=0$. At vertex 4 the row omits $b$ and the rule on the $a$ face gives $[cba]Y_4=0$. Hence $G_1(cab)=G_4(cba)=0$.

Set $Z_i=[ab]X_i$ and $p_i=a_{p_1(i)}-a_1$. Since the two source parities are opposite, the two expressions in (1) now have equal and opposite increments, by the shuffle. They start at zero. Thus $G_4(cab)=0$ as well. In particular
$$
                  \sum_{i=1}^{3}l_i^c(\Delta Z_i-p_i\Delta b_i)=0
$$
for all $c$. The three rows of coefficients of the first three local loop directions are $(1,1,0),(1,1,1),(0,1,1)$, a unimodular matrix. It follows that $\Delta Z_i=p_i\Delta b_i$ on all three edges. But $Z_1=Z_4=0$ by the two row omissions, whereas
$$
              \sum_{i=1}^3 p_i\Delta b_i=(a_3-a_1)(b_4-b_2)=-1.
$$
The contradiction holds also modulo two. It rules out a particular extension of the **pointwise** rule in §1. It is not a negative result on the actual simultaneous top comparisons, which involve sums against available directions.


## 3. Exact internal-order defect

[PROOF, provisional] In the weight-four component with a single loop input the pointwise condition has a useful averaged replacement. As in double loop use $e=(v,t), f=(s,v)$ with letters $a,d$. Put $b$ on a third ordinary face $g=(r,h)$ and $c$ on the loop. The four letters here are distinct. All arbitrary lower motions below satisfy the face pins through degree three and the prescribed ordinary-loop pair formula (1) of double loop. The formulas use $1\le v<n$, with the indicated consecutive representatives for $s,t$.

For a face with row $u$ let $D_i^u$ denote its reading as in §1, and write $\epsilon_i^u=(-1)^{i-u}$. We claim
$$
 \boxed{G_v(abcd)=
   \sum_{0<i<v} K_i^d\epsilon_i^v\,D_i^v(cba)
      -\sum_{0<i<s} K_i^a\epsilon_i^s\,D_i^s(bcd).}              \tag{3}
$$
In particular all ordinary pairs can be tested independently for a **sufficient** condition on every such internal order. For each pair $(e,g)$ ask that the two sums
$$
      \sum_{0<i<v}K_i^\lambda\epsilon_i^v D_i^v(cba),\qquad
      \sum_{0<i<v}K_i^\lambda\epsilon_i^v D_i^v(bca)              \tag{4}
$$
vanish for every terminal direction $\lambda$. Ask this with either ordinary face first. Equation (3) then vanishes, and the same holds for $G_v(acbd)$ by Lie reversal and exchanging the two paths so the incoming face becomes outgoing. To justify the path exchange, the row at $v$ after exchange is the column reading there. For an original face $(s,v)$ its reading at $i$ is **unchanged** after exchanging row and column and taking new row $v$, since the parity changes too. The new upper limit in (4) differs by one. The extra summand, if present, is zero by omission on that actual face at the corresponding vertex. The new $K$ changes sign. Thus the same two tests suffice. The mixed component at $v$ is a Lie component because each reading omits an entire participating face at lower weights.

For the proof put
$$
 \begin{split}
 U&=a_v+a_t,\quad L^z=z_s+z_v,\quad B_i=X_i(bc)=J_i^r(b,c),\\
 H_i&=U_i(ab),\quad u_i=U_i(b)=l_i^b-b_r-b_h,\\
 P_i^*&=X_i(abc),\qquad W_i^*=(d_i-d_s)B_i-X_i(bcd).
 \end{split}
$$
The analogue of double loop (6) is
$$
 G_v(abcd)=\sum_{0<i<v} K_i^d P_i^*+\sum_{0<i<s} K_i^a W_i^*
   +\sum_{i<v}\left((l_i^a-L^a)(l_i^d-L^d)\Delta B_i
                        +(H_i+(L^a-U)u_i)\Delta J_i^v(d,c)\right).
                                                                  \tag{5}
$$
Indeed in double loop §2 the derivation of (5) there uses only $\Delta G_i(bc)=u_i\Delta c_i$ and $U_i(bc)=B_i+B_{i+1}-G_i(bc)-u_i c_{i+1}$, giving that pin formula with $u_i$ in place of $l_i^b$. In the top coefficient keep $\Delta G_i(abc)=(l_i^a-U)\Delta B_i+H_i\Delta c_i$. The terms regroup as stated. No initial term containing $c$ is allowed. At this stage $H_i$ comes from the actual ordinary-pair correction, with no pointwise rule imposed on it.

Define comparison lists $\bar P_i,\bar W_i$ by forcing the indicated third-order coefficients $D_i^v(cba),D_i^s(bcd)$ to zero, **separately** for this computation. In detail the three-letter shuffle gives
$$
 \begin{split}
 \bar P_i&=\begin{cases}
  X_i(a)X_i(bc)-X_i(c)X_i(ba)&i\equiv v,\\
  G_i(abc)-Y_i(a)Y_i(bc)+Y_i(c)Y_i(ba)&i\not\equiv v ,
 \end{cases}\\
 \bar W_i&=(d_i-d_s) B_i-1_{i-s\ {\rm odd}}G_i(bcd).
 \end{split}                                                     \tag{6}
$$
Then $P_i^*-\bar P_i=\epsilon_i^v D_i^v(cba)$ and $W_i^*-\bar W_i=-\epsilon_i^s D_i^s(bcd)$. We show that substituting (6) into the right side of (5) gives zero. Section 2 explains why the comparison lists need not be realized as actual simultaneous coefficients.

## 4. Checking the comparison lists

Write $x_j=a_{p_{t\bmod2}(j)}$ and $D_j=H_j-(a_t-x_j)u_j$. Then $H_j+(L^a-U)u_j=(a_s-x_j)u_j+D_j$. The part without $D$ in the last sum of (5) is precisely (7) of double loop with $u_j$ replacing $l_j^b$. The summand at the edge between $s,v$ vanishes for this part. We need only the formal prefix recurrence there, with no terminal condition. Its two prefix lists at $0<i<v$ and $0<i<s$ respectively are
$$
 \begin{split}
 P_i^0&=J_i^v(a,B)+1_{i-v\ {\rm odd}}
                   \sum_{j<i}(a_i-x_j)u_j\Delta c_j ,\\
 W_i^0&=J_i^s(d,B)-1_{i-s\ {\rm odd}}
                         \sum_{j<i} u_j\Delta J_j^i(d,c).        \tag{7}
 \end{split}
$$
Here $J(a,B)$ uses the list $B$ as the second input. We detail the extraction. In a prefix ending at $m$, to read the coefficient of $K_i^z$ set
$$
                 z_j=1_{j>i,\ j-i\ {\rm odd}}.
$$
This has precisely the desired single unit difference and vanishes at zero and one. The first term of each line of (7) follows by the interval expansion of $J$ as in double loop §7.1. In the first line the other contribution is the alternating sum on edges $k<v$ with sign $(-1)^{v-k}$ of
$$
          \sum_{j<k}(x_k-x_j)u_j\Delta J_j^{p_{v\bmod2}(k)}(z,c).
$$
All terms not using the selected source value $z_{p_{v\bmod2}(k)}$ vanish by pairing equal endpoints in $\sum_{j<k<v}(-1)^{v-k}(x_k-x_j)$ for fixed $j$. The selected value is zero unless $i-v$ is odd and $k\ge i$. In that case the surviving alternating tail starts at $k=i$ for $j<i$, contributing $(a_i-x_j)u_j\Delta c_j$. For $j\ge i$ the whole paired sum again vanishes. For the second line the step probe is on the other factor, the difference of selected $a$ values. It is zero unless $i-s$ is odd and $j<i\le k<s$. In the sum on $k$ the repeated probe endpoints of the $J$ terms cancel, leaving just $-\Delta J_j^i(d,c)$. This establishes (7) by the same formal elimination as double loop §4. The alternating vertex probe vanishes there for the same reasons, independent of the list $u$.

For the remaining term $\sum_{j<v}D_j\Delta J_j^v(d,c)$ of (5), correct the first prefix list by
$$
 P_i^1=1_{i-v\ {\rm odd}}\sum_{j<i} D_j\Delta c_j+
                                 c_i\sum_{i\le j<v}(-1)^{j-v}D_j .
$$
This is its negative coefficient on the same step probe: before $i$ the $J$ value is $-1_{i-v\ {\rm odd}}c_j$, and from $i$ on it is $-1_{j-v\ {\rm odd}}c_i$. Again it vanishes on the alternating probe.

We finish by identifying these lists algebraically. First
$$
               \sum_{i\le j<v}(-1)^{j-v}D_j=-D_i^v(ba).         \tag{8}
$$
Here the superscript distinguishes the path reading from the scalar $D_j$. In fact $D_j=(-1)^{j-v}(D_{j+1}^v(ba)-D_j^v(ba))$, by the label formula for $H_j$ and the two-letter shuffle. For example for $j\equiv v$, writing $Z_j=X_j(ab)$ gives
$$
 D_j= Z_j+Z_{j+1}-G_j(ab)
       -(a_j-a_v)(b_{j+1}-b_r)+(a_{j+1}-a_t)(b_j-b_h).
$$
Replace $G_j(ab)$ by $G_{j+1}(ab)-(l_j^a-U)\Delta b_j$ and group the two products to obtain $Y_{j+1}(ba)-X_j(ba)$. For opposite parity the same expansion gives $Y_j(ba)-X_{j+1}(ba)$. Alternation telescopes, using $X_v(ba)=0$. This proves (8).

Substitute (8) into $P_i^0+P_i^1$. For $i\equiv v$ the result immediately agrees with (6). Otherwise combine the two inner sums as
$$
      \sum_{j<i}H_j\Delta c_j+(a_i-a_t)G_i(bc)
$$
and use the formula for $\Delta G_j(abc)$ below (5) to get the second case of (6). For $W_i^0$, when $i-s$ is odd use
$$
 G_i(bcd)=(d_i-d_s)B_i+\sum_{j<i}u_j\Delta J_j^i(d,c)
                        -\sum_{j<i}(l_j^d-d_s-d_i)\Delta B_j .
$$
This is double loop (5) before the column pin substitution, obtained since (1) at opposite-parity sources $i,s$ sums to $\sum_{k<j}(l_k^d-d_i-d_s)\Delta c_k$. It yields $\bar W_i$. At equal parity the expression is already $(d_i-d_s)B_i$. Thus both lists in (6) have been identified, proving (3).


## 5. Compatibility with the double-loop orders

[PROOF, provisional] At a dual pair use $X_i(cad)=X_i(cda)=Y_i(cad)=Y_i(cda)=0$ throughout as in §1. This choice simultaneously solves the two-loop positions of [double loop §§7–9](double-loop.md). Here is a shorter calculation which also avoids any need for kernel restoration for those two orders.

Consider $adbc$. Set $B_i=X_i(bc)=0$ by double loop §7.1. Put $m_j=p_{v\bmod2}(j)$ and $k_j=p_{s\bmod2}(j)$. Equation (7) of this note with $u_j=l_j^b$ and residual $D_j=0$ gives the absolute prefix of the already chosen motion at the incoming face:
$$
 X_i(dbc)= 1_{i-v\ {\rm even}}
            \sum_{j<i}(d_i-d_{m_j})l_j^b\Delta c_j\quad(0\le i\le v).
$$
For $i=s+1$ use the same expression by the pin (4) of double loop. Define $Z'_i=Y_i(ad)$, so $\Delta Z'_i=(a_{k_i}-a_t)\Delta d_i$ and $Z'_v=0$. Now
$$
             U_j(adb)=l_j^b Z'_{m_j}.
$$
Indeed $1-U_j=Y_{m_j}X_{k_j}^{-1}$ by either reading of the matched label. The coefficients on $adb,db$ of this inverse factor vanish by word reversal and the zero readings on $bda,bd$. At $Y_{m_j}$ we have $Y_{m_j}(bd)=0$, hence $Y_{m_j}(adb)=-b_{m_j}Z'_{m_j}$ by the shuffle and $Y_{m_j}(bda)=0$. This proves the identity.

The coefficient of $l_j^b\Delta c_j$ in $\sum_{i<v} U_i(a)\Delta X_i(dbc)$ is
$$
    (a_{v-1}-a_t)(d_v-d_{m_j})
     -\sum_{\substack{j<i<v\\i\equiv v\ (2)}} K_i^a(d_i-d_{m_j})
    =\sum_{i=m_j}^{v-1}(a_{k_i}-a_t)\Delta d_i=-Z'_{m_j}.
$$
The equality follows by summing on the successive vertices of parity $v$. If $m_j=j+1$ the first term of the inner sum is zero. Thus both terms of the top recurrence cancel. Use the same computation with the two paths exchanged for $dabc$. The lower primitive and $J$ are preserved and the required incoming first-letter prefix after exchange follows directly from (7). Indeed the sum of the two opposite-reading formulas for a given ordinary face is precisely (4) of double loop: if the row is $s$ and the column is $v$, then the change in the pure loop list on exchanging is $S_i=\sum_{j<i}l_j^b\Delta c_j$. Adding $J_i^v(d,S)$ to $G_i(dbc)$ at $B=0$ gives
$$
 \sum_{j<i}(\,1_{i-v\ {\rm odd}} l_j^d-d_{m_j}
             +(-1)^{i-v}d_i\,)l_j^b\Delta c_j.
$$
This is the old first-letter expression when $i\equiv v$, and the negative of its version with source $v$ otherwise. This also proves the needed exchange for arbitrary increments, extending double loop (16).

The remaining order $abdc$ follows by the same four-term shuffle as in double loop §8.2, using its middle order result. For repeated letters the direct calculation for $adbb$ uses $B=0$ and the same formula, since it is linear in the chosen incoming prefix. For $abdb$ use the overlap calculation of double loop §9. Thus the pointwise rule for a dual pair in §1 is compatible with **all** the previously treated two-loop positions. It does not impose that rule at a nondual pair.

## 6. Tests and obstruction to using the old second-layer space

[DATA] [Checker](check_leading_loop.py) verifies the unit minor in §2 and 3,520 integer instances of the prefix cancellations and defect formula in §§3–4. In these tests the second-layer $ab$ values were free away from the row pin, with their sum adjusted at the column. The [binary probe](single_loop_probe.py) on the first three through seven edges of the tile found no inconsistency in 450 sampled systems with one chosen first-layer direction per ordinary face. There were also 108 consistent tests at lengths four through six with independent formal vertex coordinates. These are local tests on distinct letters, with no global closure. In particular at the stronger option for dual pairs the probe left reversals free in degree three.

The earlier $217$-edge space of second-layer motions fails even the **averaged sufficient test** (4). Here is a specific obstruction. Take $e=(1,2),g=(6,7)$ in the first reference tile, and $a,b$ the respective first and second local bit directions. Use a primitive $Z_i^0=\sum_{j=1}^{i-1}(a_{p_1(j)}-a_1)\Delta b_j$ and write $z_i=X_i(ab)-Z_i^0$. Then $H_i=G_i(cab)=\sum_{j<i}l_j^c\Delta z_j$. For these opposite roles $G(cba)=-H$. In the old space $z_7=z_0$. The two column pins require
$$
               z_7-z_2=\sum_{j=2}^{6}(a_{p_0(j)}-a_2)\Delta b_j .
$$
The sign here uses $Y_i(ab)=G_i(ab)-X_i(ab)$. For the row pin $z_1=0$. Forcing the moments of $X(cab)$ at both sources as in (4), its row value at 1 is zero and its column value at 2 is $H_2$. Therefore, modulo two,
$$
        K_1^d H_1+K_2^d H_2
               \ \in\ {\rm span}(K_3^d,K_4^d,K_5^d)
$$
as a functional of $d$, for every $c$. The $K_i$ for $i=1,\ldots,5$ are $e_1,e_3,-e_1,-e_2,e_1$ on this tile, so $H_2$ must be zero. The first two $l_j$ are independent modulo two. Hence $z_2=z_1=z_0$, forcing the column displacement to be zero. The displacement is $1$ on the given directions by (6) of parity circuit. This rules out the simultaneous **separate** moment tests with the old parameter space, not the sum in (3).

[Rank probe](pair_prefix_probe.py) uses the interval criterion derived in the next note. Modulo two it found 43,604 surjective tests, 2,312 rank-deficient tests with all required displacements attainable, and 524 failed tests on ordered disjoint edges with opposite row parity. This counts the open path and treats the two ends of the seam as separate representatives for purposes of that diagnostic.

