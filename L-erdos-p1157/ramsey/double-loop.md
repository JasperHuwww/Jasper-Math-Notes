# Two middle letters from the loop at weight four

[PROOF of a restricted coefficient statement, provisional] Use [parity circuit §§4–7](parity-circuit.md) with $n=217$. This note resolves the top comparison in the order $abcd$ when $b,c$ are first-layer loop letters and $a,d$ are on two ordinary faces with a common comparison vertex. We choose the relevant weight-three motions simultaneously, including the compatibility of the two ends of the word. Other orders remain to be tested. No class-four density assertion is made.

## 1. Data

Use $a_i,b_i,c_i,d_i$ for the four evaluations of the row $r_i$, $\Delta z_i=z_{i+1}-z_i,\ l_i^z=z_i+z_{i+1}$ and $K_i^z=l_i^z-l_{i-1}^z$. For parity $h\in\{0,1\}$ write $z_{p_h(i)}$ for the evaluation at the endpoint of edge $i$ with that parity. Put
$$
 J_i^s(a,b)=1_{i-s\ {\rm odd}}\sum_{j<i}l_j^a\Delta b_j
                          -(a_s-(-1)^{i-s}a_i)b_i .             \tag{1}
$$
This is the row coefficient $[ab]X_i$ from [third circuit review (1)](../third-circuit-review.md) when $a$ is at an ordinary face with row $s$ and $b$ is on the loop. Each sequence in (1) is a quadratic mask sequence of [parity circuit §5](parity-circuit.md). For consecutive $s,t$ we have
$$
 J_i^s(a,b)+J_i^t(a,b)=\sum_{j<i}(l_j^a-a_s-a_t)\Delta b_j .
$$
Let $B_i=[bc]X_i$, any fixed quadratic mask sequence arising in the construction. In particular choose the raw singleton loop coefficient with no extra motion. The coefficient $[cb]X_i$ when the letters are distinct is then $b_i c_i-B_i$. A repeated letter uses its actual square coefficient, not half a shuffle.

Fix a common nonzero vertex $v$. Let $e=(v,t)$ carry $a$ and $f=(s,v)$ carry $d$, using consecutive representatives as before. Define
$$
 \begin{split}
  A_i^v&=[abc]X_i,\quad W_i^s=(d_i-d_s)B_i-[bcd]X_i,\\
  P_v&=\sum_{0<i<v}K_i^d A_i^v,\qquad
  Q_s=\sum_{0<i<s}K_i^a W_i^s .
 \end{split}                                                     \tag{2}
$$
We will make the first two lists depend only on the indicated source and the letters they use. For instance $A_i^v$ uses $a,b,c$, independently of $d$. Temporarily they may depend on the neighbouring endpoint as well. Choose zero start terms involving the loop throughout. Both lists vanish at zero and at their source. Their values at the neighbouring column are prescribed by omission.

## 2. Reduction of the fourth coefficient

Write $G_i(w)=[w](X_i+Y_i)$ and $U_i(w)=[w](1-Y_i X_{i+1}^{-1})$. All products are truncated noncommuting series with each formal letter evaluated at one plus that letter. In a split of a word into nonempty pieces use their displayed order. The exact identities
$$
 \begin{split}
    \Delta G_i(w)&=\sum_{w=uv}U_i(u)\Delta[v]X_i,\\
    U_i(w)&=[w](X_i+X_{i+1})-G_i(w)-\sum_{w=uv}U_i(u)[v]X_{i+1}
 \end{split}                                                     \tag{3}
$$
come from the matched edge and multiplication on the right by $X_{i+1}$. We use $\Delta[v]X_i=[v]X_{i+1}-[v]X_i$.

Set $U=a_v+a_t$, $L^z=z_s+z_v$. From (1),(3),
$$
 \begin{split}
 U_i(a)&=l_i^a-U,\qquad U_i(ab)=(a_t-a_{p_{t\bmod2}(i)})l_i^b,\\
 \Delta G_i(abc)&=(l_i^a-U)\Delta B_i+U_i(ab)\Delta c_i .
 \end{split}                                                     \tag{4}
$$
For the second identity subtract $G_i(ab)+(l_i^a-U)b_{i+1}$ from $J_i^v+J_{i+1}^v$ and distinguish the two parities. The other end of the word uses
$$
     [cd]X_i=(d_i-d_s)c_i-J_i^s(d,c).
$$
At the pinned column of $f$, (3) and summation by parts give
$$
       W_v^s=\sum_{i<v}(l_i^d-L^d)\Delta B_i
                           -\sum_{i<v} l_i^b\Delta J_i^v(d,c).    \tag{5}
$$
Indeed expand $G_v(bcd)$ using $U_i(bc)=B_i+B_{i+1}-G_i(bc)-l_i^b c_{i+1}$ and $[bcd]Y_v=0$. The $G_i(bc)$ term is summed by parts using $\Delta G_i(bc)=l_i^b\Delta c_i$. The two occurrences of $J$ combine by (1).

In the expansion of $G_v(abcd)$ the terms with $B_{i+1}\Delta d_i$ and $c_{i+1}\Delta d_i$ cancel, leaving
$$
 \sum_{i<v}\left((d_i-d_s)\Delta G_i(abc)
    -(l_i^a-U)\Delta W_i^s-U_i(ab)\Delta J_i^s(d,c)
      +(A_i^v+A_{i+1}^v-G_i(abc))\Delta d_i\right).
$$
The $A$ terms sum to $P_v$. The $W$ terms sum to $Q_s-(L^a-U)W_v^s$, using $W_s^s=0$ for either neighbouring choice. The two terms in $G(abc)$ combine to $(l_i^d-L^d)\Delta G_i(abc)$ in the sum. Insert (4),(5) and use (1) once more. This yields
$$
                    G_v(abcd)=P_v+Q_s+R_{v,s},                   \tag{6}
$$
where, writing $m=\min(v,s)$,
$$
 R_{v,s}=\sum_{i<m}\left[
    (l_i^a-L^a)(l_i^d-L^d)\Delta B_i
          +(a_s-a_{p_{s\bmod2}(i)})l_i^b\Delta J_i^v(d,c)
                   \right].                                    \tag{7}
$$
Both terms vanish on edge $m$, so the limit of summation can equally be $v$. In particular the expression no longer depends on the choice of $t$. All quantities in (6) concern a coefficient at a vertex where each reading already omits at least one of the letters through degree three.

## 3. The two recurrences close

Define targets from zero by
$$
       P_{i+1}=-Q_i-R_{i+1,i},\qquad Q_{i+1}=-P_i-R_{i,i+1}.     \tag{8}
$$
Then $P_n=Q_n=0$. We prove this with the ordered tiles of parity circuit. In either terminal sum the contributions from the first term of (7) vanish by [parity circuit (5)](parity-circuit.md) with increment $\Delta B$ in place of $\Delta b$. The mask degree is at most four, with the sign reversed on the reversed copies.

For the second term, either terminal value is an alternating sum over the edge $j$, with coefficient $\epsilon_j=(-1)^{n-j}$. The endpoint $s$ of that edge has the **same parity** $h$ in every summand, even for $P_n$ and odd for $Q_n$. Write
$$
 x_j=a_{p_h(j)},\qquad y_j=d_{p_{1-h}(j)},\qquad
 H_i=1_{i-(1-h)\ {\rm odd}}\sum_{k<i}l_k^d\Delta c_k
                                      +(-1)^{i-(1-h)}d_i c_i .
$$
Thus $J_i^v(d,c)=H_i-y_j c_i$ on that choice of edge. The sequence $H$ is a quadratic mask sequence vanishing at all joins. Interchanging the order of summation gives the terminal contribution
$$
 \sum_i l_i^b
  \left(\Delta H_i\sum_{j>i}\epsilon_j(x_j-x_i)
       -\Delta c_i\sum_{j>i}\epsilon_j(x_j-x_i)y_j\right).       \tag{9}
$$
The first inner sum is zero for $h=0$ and $x_i$ for $h=1$. Indeed the endpoint values occur in consecutive equal pairs with an unpaired zero at the beginning or end. In the second inner sum every complete tile contributes zero. The $\epsilon_j y_j$ sum vanishes by the same pairing, and $\sum\epsilon_j x_j y_j=0$ on a tile by the matrix identity for (6) of parity circuit, transposed if necessary. Thus only the suffix of the current tile is needed. Under reversal, the suffix is exchanged with a prefix and the alternating sign changes. The value is unchanged at corresponding reference edges since the full tile sum is zero and the edge $j=i$ contributes zero. Both inner sums therefore read as fixed mask polynomials of degree at most one and two respectively at each reference edge. The outer factors $\Delta H_i,\Delta c_i$ change sign on reversal while $l_i^b$ does not. This makes (9) a signed mask sum of degree at most four with zero constant term. It vanishes.

Also, the sum defining $R_{v,s}$ extended to the full circuit is zero for each fixed edge. Indeed both summands on the right of (7) are signed mask polynomials of degree at most four with zero constant term, with $s,v$ held fixed. Since the summand at the edge itself is zero, the reversed $R$ at corresponding vertices agrees with the original. Here (1) has the same value after reversing both the vertex index and source, by the zero total of $l^d\Delta c$. Consequently the reversed targets from (8) are precisely $P_{n-i},Q_{n-i}$.


## 4. Realizing the prefix and column pins

In (8), for fixed $a,b,c,B$ and source $v$, regard the $d_i$ for $1\le i\le v$ as independent variables, with $d_0=0$. The target $P_v$ is an integral linear form in just these variables. It vanishes on the alternating vertex sequence $d_i=1_{i\ {\rm odd}}$. In fact $l_i^d$ is constant there and every $J_i^s(d,c)$ is zero by (1), even for an arbitrary sequence $c$ starting at zero. Thus
$$
                  P_v=\sum_{0<i<v}(d_{i+1}-d_{i-1})A_i^v
$$
for unique integer coefficients. Eliminate the highest variable first by the rightmost difference and continue down to $d_2$. The remaining coefficient of $d_1$ is zero by the alternating test. This also covers $v=1$. At $v=0$ the prefix is empty. Similarly $Q_s$ as a linear form in $a_1,\ldots,a_s$ vanishes for alternating $a_i$, since the endpoint difference $a_s-a_{p_{s\bmod2}(i)}$ then vanishes along with $l_i^a-L^a$. This gives the prefix of $W^s$ over the integers.

The last coefficient in the first expansion, at $i=v-1\ge1$, is the coefficient of $d_v$ in $-R_{v,v-1}$, by (8). It equals
$$
       \sum_{j<v-1}\left((l_j^a-a_v-a_{v-1})\Delta B_j
                   +(a_{v-1}-a_{p_{(v-1)\bmod 2}(j)})l_j^b\Delta c_j\right).
$$
This is exactly $G_{v-1}(abc)$ for $e=(v,v-1)$ by (4). The column pin therefore holds. Likewise the coefficient of $a_s$ in $-R_{s-1,s}$ is exactly (5) at $v=s-1$. Pins at zero agree directly. Set $A_v^v=W_s^s=0$ at their respective sources. Use the same construction in reverse for both suffixes, with zero at the terminal endpoint. Section 3 guarantees that the prefix and reverse-prefix targets agree at the corresponding source. The reversed differences negate the original ones, so the complete lists have zero total pairing against all $K^d,K^a$ respectively. This also gives the other neighbouring column pins. In the reverse calculation the total of (4) and the totals for (5) vanish by the signed mask sum. The two representatives of zero are used according to the actual edge.

## 5. The same word cannot be assigned twice

For one ordinary letter $a$ and two distinct loop letters $b,c$, first impose just $A_i^v$ in the two orders $abc,acb$ by the construction of §4. These are independent Lie coordinates in degree three. For a repeated loop letter use the one coordinate $abb$, detected with coefficient one on $[[a,b],b]$. The motions belong to the allowed kernel, since the raw row coefficients in degree three have zero pairing with $K$. Indeed before the weight-three motions these are polynomials of degree at most three in the tile masks minus a possible constant start value, with the same formula at corresponding reference vertices. Terms involving the loop vanish at zero. A signed sum against the first-layer neighbour difference suffices. The column comparison at the ordinary face holds in both independent coordinates by the pins in §4. The through-degree-two readings there already omit its variable. Thus this realizes actual group words through degree three with the required omissions in this support. Keep the remaining lower corrections of [parity circuit §6](parity-circuit.md).

This also determines the *actual* value $\widetilde W_i^s$ in (2), which need not be prescribed anew. It has zero total pairing with $K^a$: the term $(d_i-d_s)B_i$ is of mask degree at most three, and the actual $[bcd]$ term has the same pairing property by the allowed third-layer motions. Its pins hold by the degree-three omissions. Put
$$
      E_s(a,b,c,d)=\sum_{0<i<s}K_i^a\widetilde W_i^s-Q_s .
$$
For each choice of actual ordered letters this error is independent of the neighbouring column of the face at $s$. Indeed its two first-letter coordinates $[dbc],[dcb]$ are independent of that column and so are the lower row readings involving these letters. In the repeated case use $[dbb]$. Equivalently compare two choices with identical lower row data by taking their difference in the two independent Lie coordinates. All other letters may be erased.

By (6),(8) the mixed comparison at $v$ now equals $E_s(a,b,c,d)$. Specialize to a reversal, so $t=s$. The matched label makes the two comparison sums at $v,s$ agree in the **same** order of letters. In the equality $X_vY_s^{-1}=X_sY_v^{-1}$ all lower products on each side omit the letter of the corresponding face. The coefficient on the full support therefore reads as the linear difference of the two top errors on that side. At either vertex, reversing the word gives the negative of its mixed coefficient in the sum: each individual reading already omits one of $a,d$ in the lower degrees, so the mixed coefficient equals that of a weight-four Lie element, on which word reversal acts by $-1$. This last sign follows inductively on the brackets. It applies also with the repeated loop letter. We conclude that
$$
               E_s(a,b,c,d)=-E_v(d,c,b,a).
$$
This uses the actual loop coefficient in the reversed order too. Along consecutive reversed pairs the relation propagates zero from the first vertex. More explicitly $E_1=0$ from its empty prefix, then use both orders on every edge through $n-1$, with the terminal value zero by the total kernel and §3. Hence all these errors vanish. In this propagation one may choose the first-layer coordinate directions independently on the two ordinary faces of each edge, as the formula for $E_s$ uses only those directions and the fixed loop inputs. This proves compatibility without division or assuming independence of the two ends of the same Lie word.

The result concerns the two orders with the two loop occurrences together in the middle, including their word reversals. It does not impose the orders with one loop letter at an end, a single loop occurrence with three ordinary occurrences, or comparisons with four ordinary occurrences.

## 6. Tests

[DATA] [Checker](check_double_loop.py) uses three tuples of dense integer direction vectors with an independent quadratic mask sequence for $B$. It solves the two lists by probing formal unit vertex directions in both traversals, checks the terminal values, 1,308 complete kernel and prefix equations, 2,604 column pins, and 2,592 mixed comparisons by the original four-letter recurrence. The two lists have to be completed on **both** sides before testing the four-letter recurrence. The tests alone are coefficient calculations, not a simultaneous group construction.


## 7. A terminal loop letter

[PROOF, provisional, priority independent review] We now extend the result to all orders on the same multiset of faces. Specifically take two distinct ordinary faces carrying one letter each and two occurrences of inputs of the loop. The other weight-four supports are outside this result. We continue to use the conventions $e=(v,t),f=(s,v)$ with $a$ on $e$ and $d$ on $f$. Treat $b,c$ first as distinct loop letters. Of the six orders starting with $a$ the middle orders were treated above. We treat
$$
                          abdc,\qquad adbc                       \tag{10}
$$
with $c$ the terminal input, for each fixed $a,b,d$. This allows the other two orders by interchanging $b,c$. The six orders suffice because bracketing from the left with $a$ first spans the multilinear Lie component by antisymmetry and Jacobi, and each such bracket has just its specified word among the words starting with $a$. The same reasoning gives three orders when the loop inputs coincide, including the leading coefficient one.

Use the short traversal from zero to $v$ as in long circuit §6. When the faces are a reversal we only need one comparison by equality of the two label readings through lower degrees. If both zero and a nonzero vertex are covered by a reversal, there is nothing to prove. Write $u=abd$ or $adb$. We can move $[u]X_i$ by independent coefficients $q_i$ in layer three, vanishing on all prescribed vertices including zero and satisfying $\sum_{0<i<n} K_i q_i=0$. The two motions are independent by the same Lie coordinates as in §5. Their changes to $G_v(uc)$ are
$$
                \sum_{0<i<v} q_i K_i^c .                         \tag{11}
$$
Indeed in (3) they enter through $U_i(u)$ by adding $q_i+q_{i+1}$. The changes do not affect a middle order, since the affected three letters occur consecutively in every changed word. The only possible change to a word starting with $a$ uses these three letters at the start. In particular with $b$ fixed we must solve (11) **simultaneously for all $c$**.

### 7.1. Deleting the pure loop coefficient

For the order $adbc$ the only lower entries involving $B=[bc]X$ that matter in (3) are $B$ and $[dbc]X$. On changing $B$ by a sequence $z$ with $z_0=0$, the prefix of $[dbc]X$ changes by $J^s(d,z)$. Indeed the first summand in (7) alone gives exactly the earlier symmetric recurrence for the loop letter with vertex values $z$, with prefix solution (1) by the interval expansion in [third circuit review (2)–(3)](../third-circuit-review.md). Only the prefix expansion is needed here, so no closure for an arbitrary formal $z$ is required. At $s+1$ use the pin in (4), which gives the same formula. The extra contribution to $G_v(adbc)$ is therefore the old three-letter expression $G_v(ad\beta)$ with loop values $z$ at $\beta$. It vanishes identically by [parity circuit §2](parity-circuit.md). For $abdc$ use
$$
 [bdc]X_i=b_i J_i^s(d,c)-[dbc]X_i-[dcb]X_i .                   \tag{12}
$$
The two last coefficients change by opposite quantities since $[cb]X_i=b_i c_i-B_i$. Thus this order is also unaffected. We may set $B=0$ in calculating the two errors, retaining $[cb]X_i=b_i c_i$.

### 7.2. The span needed

At $v$ each error is an integer linear form in $c_1,\ldots,c_v$. Here regard the loop direction formally as a list of indeterminates. For $s=v+1$ the prefix expressions for $[dbc]X,[dcb]X$ through $v$ use (7) with $i<m\le v$, so only the loop values through $v$ occur. For $s=v-1$ their last value uses the column pin at $v$. The other entries involving $c$ follow from (1),(12). We shall prove two tests.
1. If $v-1$ is a pin, the coefficient of $c_v$ is zero.
2. On $c_i=i\bmod 2$ through $v$ the errors vanish.

These suffice. If the first test applies use length $v-1$ in the following elimination, otherwise use $v$. Remove the last coordinate successively using $K_i^c=c_{i+1}-c_{i-1}$, stopping when only the first coordinate might remain. Test 2 kills it. This includes length zero. Take the negatives of the coefficients in this representation in (11). The unused columns in the last intact tiles restore the global kernel as in parity circuit §6. More explicitly when $v\le108$ there are fifteen complete tiles at the far end, with the two edges disjoint from their strict interiors. Their masks need to span integrally. We specify the order at the end of §9 to ensure this for either traversal.

For test 1 suppose the terminal loop direction is zero until vertex $v$. For $s=v-1$ every relevant $[dbc]X_i$ and $[dcb]X_i$ before $v$ is then zero. For $s=v+1$ in the recurrence for the first-letter coordinates at source $s$, only the last edge of (8) can contribute. In the second term of (7) only $i=v-1$ can contribute there, and the factor $a_v-a_{p_{v\bmod 2}(v-1)}$ in the generic notation of (7) vanishes. The first term, when the reversed loop coefficient is used, contains the factor $l_{v-1}^z-l_v^z=-K_v^z$ on the formal terminal probe $z$. Thus it can alter only the coefficient at index $v$, by uniqueness of the prefix expansion. In both cases all relevant lower entries containing $c$ before $v$ vanish. This refers to the suffixes of (10) used in (3).

If $t=v-1$, the label at the last edge omits $a$ through degree three, so each nonempty proper prefix in (3) has zero $U_{v-1}$ value there. If $s=v-1$, that label omits $d$ through degree three. For every proper suffix $kc$ of (10) containing $d$, the coefficient $[kc]X_v$ then vanishes by induction on its length. In fact $Y_v$ omits $d$, the earlier readings vanish for that suffix, and on the last edge every split in (3) either has $d$ in the first factor or leaves a shorter suffix containing $d$. Apply the same split to the whole word to finish test 1.


## 8. The alternating test

Set $\epsilon_i=(-1)^i,\ c_i=i\bmod 2$ through the cut. For $X_i(dbc)=[dbc]X_i$ at source $s$, with $B=0$, we have
$$
     X_i(dbc)=-\epsilon_s\,1_{i-s\ {\rm odd}}
                 \sum_{\substack{0<j<i\\ j\equiv s\ (2)}} b_j K_j^d
                                 \qquad(0\le i\le v).            \tag{13}
$$
Here $s=v\pm1$. To check the prefix through $s$, use a formal terminal probe $z$ in the definition of the target $P_s$ for initial letter $d$. In the alternating sum from (8) the endpoint of the inner $J$ at edge $j$ has parity $s$, and the other endpoint has parity $1-s$. Denote the probe at the former by $z_j^*$ and the value of $d$ at the latter by $D_j$. By (1),
$$
       \Delta J_i^{p_{s\bmod2}(j)}(z,c)
                   =\epsilon_i((s\bmod2)l_i^z-z_j^*).
$$
For each $i<s$ we have $\sum_{i<j<s}(-1)^{s-j}(D_j-D_i)=0$ by pairing equal endpoints. Thus the $l_i^z$ term disappears and
$$
      P_s=-\sum_{j<s}(-1)^{s-j} z_j^*
                           \sum_{i<j}(D_j-D_i)\epsilon_i l_i^b .
$$
For $0<k<s,\ k\equiv s\bmod2$, the two terms with $j=k-1,k$ give coefficient $\epsilon_s b_k K_k^d$ on $z_k$, since $\sum_{i<k}\epsilon_i l_i^b=-\epsilon_k b_k$. The coefficient on $z_s$ is the negative sum of these coefficients, by taking a constant probe on the parity of $s$ including zero. Its coefficient at zero is zero. Hence the prefix expansion in $K_i^z$ is (13). If $v=s+1$, the value at $s+1$ follows by summing (4) with $U_i(db)=(d_v-d_{p_{v\bmod2}(i)})l_i^b$ against $\epsilon_i$, using the same telescoping identity. If $v=s-1$, no value $c_s$ is needed.

### 8.1. Order $adbc$

Write
$$
 p_i=a_{p_{v\bmod2}(i)}-a_v,\quad
 q_i=a_{p_{s\bmod2}(i)}-a_t,\quad
 U_i=U_i(a)=p_i+q_i,\quad V_i=U_i(ad).
$$
Let $Z_i=[ad]X_i$ and $Z'_i=[ad]Y_i$. From the parity primitive and the shared vertex,
$$
  \Delta Z_i=p_i\Delta d_i,\quad \Delta Z'_i=q_i\Delta d_i,\quad
  Z_v=Z'_v=0,\quad
  V_i=Z_i-Z'_i-p_i(d_i-d_s)-q_i(d_{i+1}-d_s).                   \tag{14}
$$
Use the fact that $G(adb)$ vanishes at zero and $v$ by the already solved weight-three comparison. Also $[adb]X$ vanishes there. Thus in (3) the two adjacent $[adb]X$ terms against $\Delta c_i$ cancel in the alternating sum. Summing the $G_i(adb)$ term by parts gives
$$
 G_v(adbc)=\sum_{i<v}(U_i\,C_i(db)+V_i\,C_i(b)),\quad
 C_i(k)=\Delta[kc]X_i+c_i[k]X_{i+1}-c_{i+1}[k]X_i.
$$
Put $T_h=\sum_{0<j<h,\ j\equiv s\ (2)}b_j K_j^d$. By (13),
$$
  C_i(b)=-\epsilon_i b_{p_0(i)},\qquad
  C_i(db)=-\epsilon_i\left(T_{p_{v\bmod2}(i)}
                                     +J_{p_0(i)}^s(d,b)\right).
$$
We show the sum is zero by checking the coefficient of each $b_j$ after dropping the common minus sign. Use
$$
 \sum_{i=j}^{v-1}\epsilon_i U_i=
 \begin{cases}
  \epsilon_j(a_j-a_t)&j\equiv s\pmod2,\\
  \epsilon_j(a_j-a_v)&j\equiv v\pmod2
 \end{cases}
$$
by telescoping. For an interior even $j$ let $q_j$ be the value on edge $j$. From (14)
$$
 V_j-V_{j-1}=-q_j K_j^d-K_j^a
 \begin{cases}
  d_j-d_s &j\equiv s\pmod2,\\
  d_{j-1}-d_s &j\equiv v\pmod2 .
 \end{cases}                                                     \tag{15}
$$
For example when $j\equiv s$ the $q$ term does not change and the $p$ term changes by $K_j^a$. When $j\equiv v$ the roles of the constant and changing terms are reversed.

* For even $s$, $J_j^s(d,b)=(d_j-d_s)b_j$ at even $j$. The $T$ term for each positive even $j<v$ contributes $K_j^d(a_j-a_t)$ by the tail sum. The two adjacent edges contribute $K_j^a(d_j-d_s)+V_j-V_{j-1}$, cancelling it by (15). There are no odd-index terms.
* For odd $s$, put $j=p_0(i)$. In the parentheses in $C_i(db)$ one has
$$
             (d_{j-1}-d_s)b_j-
                         \sum_{0<k<j,\ k\ {\rm even}} b_k K_k^d .
$$
This follows by summing $l^d\Delta b$ by parts at $j$, with value zero at $j=0$. Thus at an interior even $j$ the tail after its two incident edges contributes $K_j^d(a_{j+1}-a_t)=K_j^d q_j$. The local terms cancel it by the second case of (15). At the final even $j=v$ there is no tail. The one edge contributes zero by $V_{v-1}=-U_{v-1}(d_{v-1}-d_s)$, obtained from (14) and $p_{v-1}=0$.

This proves test 2 for $adbc$.


### 8.2. Exchanging the row and column

Interchange $X,Y$. This preserves the matched equation by inversion and now $d$ is at the outgoing face of $v$. First-layer directions are negated. At order two the identity following (1) gives the correct exchanged $J$. The reversed order $da$ has the required primitive in the new row. Indeed
$$
     [da]Y_i=(d_i-d_v)(a_i-a_t)-[ad]Y_i
$$
and (14) gives the increment $(d_{p_{v\bmod2}(i)}-d_v)\Delta a_i$. These are exactly the required data after the two negations.

For the third-order entry on the new incoming face, (13) transforms correctly. Write $S_i=\sum_{j<i}l_j^b\Delta c_j=-\epsilon_i b_i$. The new loop pair value is $S_i$ since the old $B=0$. For any ordinary letter $z$ on a face with row $h$ and column $k=h\pm1$, denote by $A_i^h(z)$ the right side of (13) with $d$ replaced by $z$. For $i\le\min(h,k)$, and also at the other endpoint by the pins,
$$
 G_i(zbc)= A_i^h(z)-A_i^k(z)-J_i^k(z,S).                         \tag{16}
$$
In fact (4) gives $G_i(zbc)=\sum_{j<i}(z_k-z_{p_{k\bmod2}(j)})\Delta S_j$. Add $J_i^k(z,S)$ to this. For $i\equiv k$ summation by parts leaves $\sum_{0<j<i,\ j\equiv h\ (2)}K_j^z S_j$, and for $i\equiv h$ it leaves $-\sum_{0<j<i,\ j\equiv k\ (2)}K_j^z S_j$. These are precisely the two cases of (16). Therefore the new row term after subtracting the old row is $-A_i^k(z)-J_i^k(z,S)$, as required with the negated directions and the changed loop coefficient. Section 7.1 permits deleting that loop coefficient for testing this order. The cancellation in §8.1 now gives $G_v(dabc)=0$.

For clarity, the use of (6) on a formal prefix does not require the alternating $c$ to be an actual direction of the whole circuit. The prefixes in (8) and the extraction by differences in §4 work for arbitrary formal vertex values starting at zero. Use the prefix lists for the first-letter coordinates, the next entry by the column pin, and work in truncated words on the open path. The consistency argument of §5 still applies through any pair of consecutive vertices in the prefix. For a reversal at such an edge the lower omissions involving two ordinary letters are available locally: the primitive (2) of parity circuit uses only the segment to the comparison vertex, and its coefficient cancellation (4) there holds for arbitrary formal increments. For the opposite order at the other vertex use the shuffle to get the same primitive with the other endpoint parity. The middle coefficient vanishes by (1) and the prefix recurrence of third circuit review §3, which also uses no terminal identity. Thus the necessary lower omissions at the two ends are realized by picking the two third-layer row values there, with consistent column values by the matched label. One is free to do so without global kernel constraints on this open path. At the first edge the zero-vertex conditions and the equality of labels give the other end. This proves the prefix version of §5 by the same propagation from $E_1=0$. It proves $G_v(abcd)=0$ for the current formal test. At a nonreversal one uses the same $J,A,W$ through the source and its neighbour. The residual (6) does not depend on $t$.

At $v$, shuffling the single $d$ with $abc$ gives
$$
        G_v(dabc)+G_v(adbc)+G_v(abdc)+G_v(abcd)=0 .
$$
Indeed in each reading separately the product on the other side of the shuffle vanishes by the lower omissions for $a,d$. For the alternating test only the lower term with one ordinary input and two loop inputs and the term with one ordinary input are used in that product. Both have the indicated pins by (4) and §4. Hence $G_v(abdc)=0$, which completes test 2 for distinct letters.

## 9. Coincident loop input and simultaneous scope

For a single original loop letter repeated twice take its actual first-layer list $b$, a binary vertex coordinate of the construction. Its raw square coefficient is zero, since an ordered product at a vertex uses this letter at most once and the starts omit it. In $adbb$ the substitution $c=b,\ B=0$ into the already derived formula for $adbc$ therefore gives the actual expression. In $abdb$ one must check (12). The correct one-letter overlap identity is
$$
              [bdb]X_i=b_i J_i^s(d,b)-2[dbb]X_i-J_i^s(d,b).
$$
For instance replace the letter by the product of two fresh letters, or use the coproduct taking $b$ to $b\otimes1+1\otimes b+b\otimes b$ in the series. In the product of the $b$ and $db$ coefficients, the overlap contributes the $db$ coefficient once. The distinct-letter formula on setting $c=b$ has $[cb]X_i=b_i^2=b_i$. By §7.1 the $[dcb]X_i$ term then equals $[dbb]X_i+J_i^s(d,b)$, so (12) gives exactly this overlap formula. Thus the same choices of the two motions in (11) work even when $c$ is the particular letter $b$. There is no need to divide a symmetric identity by two. With coincident letters the mixed Lie test at the comparison vertex is applied only after the actual lower omissions have been imposed, so no product of lower terms can contain the whole support there.

For the restoration in §7.2 use the following mask order for $d=5$:
$$
\begin{gathered}
 31,30,28,6,11,10,8,23,1,3,7,27,22,5,19,18,\\
 14,20,13,24,16,17,4,12,21,29,26,15,2,9,25 .
\end{gathered}
$$
The first and last five masks each give determinant of absolute value one. Their internal differences therefore span all fifteen coordinates on either side. The parity pattern is unchanged. For $v>n/2$ reverse orientation as in §§3–4. The list chosen in (2) of parity circuit retains its primitive under reversal since it selects the endpoint of the same parity as the comparison vertex. The two tested motions in (11) need to be chosen only once per ordinary pair and given loop input, including a reversed pair by the adjacent compatibility. The prescriptions then solve all six orders with distinct loop inputs and all three with repeated input.

**Scope.** These motions have made choices on triples with two ordinary inputs and one loop input. Further work on other supports must respect these choices or check joint solvability with them. Open cases include a single loop input with three ordinary occurrences, as well as four ordinary occurrences. Nothing here proves a simultaneous simplex with all top omissions.


## 10. Additional tests and a useful exact form

[DATA] [Outer-loop tests](outer_loop_probe.py) checked (13), (16), the coefficient extraction and the overlap in (12) on arbitrary integer prefixes of lengths up to 16, in 336 alternating tests, 672 prefix solves and 336 repeated-letter cases. The binary list for the repeated letter was used also as one of the inputs in the distinct-letter tests. Both [original tests](check_double_loop.py) and [parity tests](check_parity_circuit.py) passed again with the order in §9, including the two end determinants. These computations address only the named terms.

For future use, the summation by parts in §8.1 in fact gives, for an arbitrary terminal direction $c$ with $c_0=0$,
$$
  G_v(uc)=\sum_{0<i<v}K_i^c [u]X_i+
              \sum_{u=h k,\ h,k\ne\varnothing}\sum_{i<v}U_i(h) C_i(k) .
                                                                    \tag{17}
$$
This uses $[u]X_v=G_v(u)=0$ and zero initial terms for $u$, which contains a loop input. The prefix values of $[u]X_i$ at prescribed vertices other than $v$ also vanish when $i=v-1$ is pinned. For an incoming face starting there this is row omission. For the other case, $U_{v-1}$ omits $a$ and each prefix starts with $a$. Hence $\Delta G_{v-1}(u)=0$, and the column omission gives the assertion. Consequently the second sum in (17) by itself defines the desired **absolute** primitive for these two orders on the prefix by the elimination in §7.2. The code tests that version. This observation does not determine the unused portion on the opposite interval.

