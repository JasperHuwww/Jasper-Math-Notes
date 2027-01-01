# Sharing the binary vectors across all cells

[PROOF, provisional, 2027-01-01 UTC] The individual-axis construction of [letter field](../letter-field.md) attains logarithmic order on one direction and has positive successes on the other two. Here we give a different tradeoff. We use the three named positions of [slot transport](slot-transport.md) but only a scalar tag at each position. The address and the binary array are separated. The sparse vector changes used in letter field can now be paid for just once per family.

## 1. Statement

There are full Latin tables of order $n$ with two half-regular colours and $K=o(n)$ such that for **both colours simultaneously and every ordering of the parts**
$$
 \begin{split}
   &\log r_X\sim\log K\sim\log n,\qquad
                   I_X\sim\log_2 n,\\
   &S_0(X)\asymp H_B\asymp H_*
         \asymp\eta\asymp\frac{\log\log K}{\log K}.
 \end{split}                                                     \tag{1}
$$
Here $S_0(X)$ means the raw, untransported page test at that axis in [letter pages](../letter-pages.md), and $H_B,H_*$ are the weighted actual hit and its restriction to the support of the same-key draw in [shared pin](shared-pin.md). These estimates also hold excluding repeated endpoints. We can make $K(\log n)^b=o(n)$ for any prescribed fixed $b$. There are $\Omega(n^3)$ genuine seven-vertex hits per orientation. The first matching transport already gives a positive one-shift success in the scalar construction. The plane version in §8 keeps (1) while allowing long sequences of matching transports. We use cyclically ordered roles as in §10.

Thus for the maximum over the three raw axes in the regular case the upper example is within a factor $O(\log\log K)$ of the lower estimate of [letter pages §2](../letter-pages.md). In particular no power $(\log K)^{-1+\epsilon}$ for fixed $\epsilon>0$ is possible as a universal lower bound. We do not obtain the optimal constant or settle the remaining iterated logarithm.

## 2. Three shared vectors

Use $q=2^k\ge4$, $E=\mathbb F_q$, and odd $m$ with $q\le m\le 2q$. Choose $\alpha\in E\setminus\{0,1\}$. On each part take a base index in $\mathbb Z/m$, one clock in $E$, a tag in $E$ at each of the $3m$ positions $(U,j)$ with $U=X,Y,Z$, and **three** binary vectors in $\mathbb F_2^E$, one per family. The order is
$$
                       n_0=m q^{3m+1}2^{3q}.
$$
The base indices in a cell add to zero and the three clocks add to zero. Write $h_V$ for the clock of the letter in role $V$. At each position not named by one of the three base vertices the three tags add to zero. At the position named by $U$, call the own role $B$ and order the remaining two roles $P,W$ in a fixed way. Write their three tags in order $B,P,W$ as $s,r,t$, and their three shared vectors from family $U$ as $c,v,w$. Require
$$
        t=s+\alpha r,\qquad i=s+h_P,\qquad
        w=v+c+e_i,\qquad b_U=v_i .                               \tag{2}
$$
The colour is the sum of the three $b_U$ modulo two. The tag equations solve first, then the binary equations, proving Latin uniqueness. The readings of $b_U$ for the pairs $BP,BW,PW$ are respectively
$$
       v_i,\qquad 1+w_i+c_i,\qquad v_i,                           \tag{3}
$$
where the address $i$ is computed from the two given tags and clocks. In particular $BW$ reads $i=s+h_W+h_B$ and $PW$ reads $i=t+\alpha r+h_P$. The separate clock makes the two readings involving a new $B$ agree on its address when its clock is unchanged. Any fixed vertex in a fixed base cell has a fair colour on a fresh second vertex, even with all tags and clocks fixed. Use the independent binary coordinate in the family of the fixed vertex. Every colour is therefore regular of density half.

## 3. Raw pairs

Use the full table before restrictions on colour, with uniform key and independent uniform starting letters for the two closures. In each family the output vectors are the sum of the three key vectors plus four coordinate vectors by (2). Thus the two outputs differ in at most eight bits per family. As in [raw logarithm §3](raw-logarithm.md), they have the same clock by addition, the same base index $J$ and differ at at most four tags in each family, since elsewhere the rule is additive.

For a key on $U$, with probability at least $1-3/m$ its output index $J$ differs from the three key indices. At $(U,J)$ all three path steps are then additive. Thus at closure $r+t$ is fixed, $r$ is uniform and
$$
                     s=(r+t)+(1+\alpha)r
$$
is uniform too. In particular the two own tags are independent uniform conditionally on a generic key. In either colour the raw mass of equal own tags is at most $1/q+3/m$ by domination. The trace divided by order is at most this much. The single-output marginal of every raw pair measure is bounded by the uniform law, as follows also by dropping all colour requirements and solving the rectangle from the two opposite vertices and one more vertex.

The number of possible partners of any one letter is at most
$$
       D=(1+3m q)^{12}(1+q)^{24}.
$$
Consequently the squared Frobenius parameter of each raw transition is at least $2^{-16}n_0/D$, and the endpoint mutual information is at least $\log_2(n_0/256)-\log_2 D$ by the same Cauchy and support bounds as in raw logarithm §3. These estimates give the first line of (1).

## 4. One shift and the independent four-corner test

Take a raw pair on $U$ and a fresh independent physical pivot on another part. Complete the first endpoint in the full table. For this paragraph a failure means that the two pair colours at the second endpoint are inconsistent with the following rule.

* For different own tags the two new colours are opposite.
* For equal own tags both new colours equal the first actual colour.

For **each fixed endpoint pair in the support**, the failure probability is at most
$$
                            8/m+24/q .                             \tag{4}
$$
Indeed the two other active tag positions avoid differences except on $8/m$ of pivot indices. At either of these families all three readings use the same address as the original entry. Changing one endpoint can affect (3) only if the address sees one of at most eight changed bits. The address is uniform given the endpoint pair and pivot index by (2)–(3) with the fresh pivot tag or clock. At family $U$ write $s',c'$ for the new own data. Since both endpoints have the same clock, the two readings use the same address $i'=s'+h_P$ at the second endpoint. Their sum modulo two is
$$
                   1+1_{\{s'=s\}}+(c+c')_{i'} .
$$
For equal tags both readings individually agree with the first colour contribution away from the support of $c+c'$. The fresh clock makes $i'$ uniform, including for a pivot in role $W$. This proves (4). In particular $S_0(U)\le 11/m+25/q$.

For $\eta$ take independent raw pairs of rows and columns. At $(X,i)$ require agreement of the column tags and at $(Y,j)$ of the row tags. At $(Z,-i-j)$ require agreement of both pairs of tags. This costs at most $16/m$ by independence and the uniform upper bounds on the base marginals. At $Z$ the address is constant and (3) cancels on the four corners. At $X$ each row gives one address. Unless one of those addresses sees a changed bit in the column vectors, each row gives the same bit on both columns. Conditional on the column pair, each individual row is dominated by uniform and its own tag makes the address uniform under that dominating law. The analogous argument on $Y$ gives
$$
                            \eta\le 16/m+32/q.                     \tag{5}
$$

## 5. Real weighted hits on the same support

Use the joint law $\Pi$ of [shared pin §1](shared-pin.md) with two columns $y,t$ from the same key and the same open path. The single-column mass $m_X$ is at least $2^{-8}$. Split this single-column law by the own tag of the column at its own index. Conditional on the original key and the open path the two draws remain independent subprobabilities, so by Cauchy the $\Pi$ mass on equal own tags is at least $m_X^2/q$. All records already have both owners.

The projection on $(z,y,t)$ is dominated by the raw pair law times a uniform pivot. By (4), for each of the two orders of the endpoints the failure on the equal-tag event costs at most
$$
                  (8/m+24/q)(1/q+3/m)
$$
Discard both bad sets at twice the displayed bound. In the reverse test start with the other column and complete in the full table. Both crosses are now present since both owners already have the prescribed colour. This proves
$$
 H_*\ge 2^{-16}/q-O(q^{-2})
$$
before removing repeats, by the projection inequality at the pivot. As $H_*\le H_B\le S_0(Y)$ this proves the required two-sided bounds in the principal table.

To make repeats negligible take a direct product of $d$ independent copies of the full table and read colour only on the first, with $d>\max(1,b)$ fixed. Then $n=n_0^d$, $\log n\asymp q\log q$. Every sampling step in the other copies is defined, and projections onto the first copy have exactly the original mass. In particular the preceding argument for $\Pi$ still works with the own tag in the first copy. The support bound becomes $D^d$ and $K/n\le(1/q+3/m)^d$ since the uncoloured equality estimate holds in every copy. Thus $K(\log n)^b=o(n)$ and repeats cost at most $K/n=o(1/q)$ by [shared pin (2)](shared-pin.md). This proves (1), including $\log\log K/\log K\asymp1/q$.

## 6. The cost of the next matching

In the principal table let the raw pair mass be $M_0\ge2^{-8}$. The mass $M_1$ after transporting both endpoints through one fresh matching is $M_0/4+O(1/q)$. Indeed equal own tags cost $O(1/q)$ and for different own tags the two colours are independent and fair, by two different bits of the same fresh binary vector in the family of the source. This remains true given all the tags, clocks and the other binary families of the fresh matching letter. In role $W$ use the second reading of (3).

At the new named position the input tags of the pair agree except with probability at most $4/m$, before restriction. Thus by (2) the new own tags agree at the output, outside this exception. The two new endpoints still have one clock, at most five tag differences per family and at most ten vector differences per family by (2). Therefore the equal-tag part of (4), with these new bounds, gives
$$
                     S_1=M_0/8+O(1/q)
$$
on every specified transport, also on the enlarged product. Thus this shorter construction has a different behaviour from [slot transport](slot-transport.md) already at one move.

## 7. Unrestricted ordered hits

Choose an independent uniform pivot and two independent uniform columns in the full table. Require distinct column base indices, at cost $1/m$. In the column family the four readings at the two matches and two crosses use the two own tags and the clocks of the two matched rows. Write $h$ for the pivot clock and $h_1,h_2$ for the column clocks. If $P$ is the row, the four addresses at row $a$, column $b$ are $s_b+h+h_a$. If $P$ is the pivot, they are $s_b+h+h_a+h_b$ by solving for its clock. At each column the two addresses differ unless $h_1=h_2$. Across columns, address equality costs $1/q$ per pair by independence of the two own tags. Thus except at cost $O(1/q)$ the four addresses are distinct.

Condition on all tags and clocks, the base indices and the other binary families. At each of the four addresses the relevant bit is a nonconstant affine function of the corresponding bits of the pivot and both columns. At a match it uses the pivot bit if $P$ is the pivot and the completed row bit otherwise. At a cross with $P$ the row it uses the completed row bit. When $P$ is the pivot the cross reads the completed row bit plus the new column bit plus one. Each row vector itself is the sum of the pivot and its original column vector plus a fixed unit vector. Distinct addresses make the four bits independent, so each prescribed colour occurs on all four with probability $1/16$ there. The two new labels have distinct indices different from the pivot since $m$ is odd. This gives $(1/16+O(1/q))n^3$ ordered genuine successes on seven vertices in each orientation, also in the product. The example concerns weighted criteria and cannot imply a lower limitation in the regime of few unrestricted witnesses.

## 8. Simultaneous small costs after any prescribed number of transports

[PROOF, provisional] The following variant keeps (1) and changes the behaviour in §6. Use $m=q+1$. The order of the principal table is now
$$
                  n_0=m q^{6m+1}2^{3q}.
$$
Each tag takes values in $W_0=E^2$ while the clock and the addresses still take values in $E$. Use the lines $C_U$ and maps $L_{UV}$ in [slot transport §2](slot-transport.md) at each base cell. Each of the $q+1$ lines occurs exactly once around each base vertex. Take a nonzero linear functional $\pi_U:W_0\to E$ with kernel $C_U$ at that cell. Replace the first two equations of (2) by
$$
          t_U=s_U+\alpha r_U+\sum_{V\ne U} L_{UV}s_V,\qquad
          i_U=\pi_U(s_U)+h_P .                                   \tag{6}
$$
The vector rule is unchanged. For a missing vertex solve its own tag first, using the other two known own tags. The two other active tags of the missing vertex follow. The $PW$ address at $U$ is $\pi_U(t_U+\alpha r_U)+h_P$, since all the extra terms vanish under $\pi_U$. The other two readings still use the same address since they know $s_U$. Thus the binary equations, inversion and balance all work as before.

Write $M_j$ for the mass surviving a prescribed sequence of $j$ simultaneous transports and $S_j$ for the success of the next one-shift test as in [slot transport §1](slot-transport.md). Use the same fixed product as in §5 to remove repeats. Uniformly over both colours, initial axes and all prescribed sequences,
$$
 \begin{split}
         2^{j+1} S_j&\ll 1/q \qquad (j\ge0),\\
         2^{j+1} S_j&\asymp_C 1/q\qquad (0\le j\le Cq),\\
         2^j M_j&\asymp_C 2^{-j}+1/q \qquad (0\le j\le Cq)
 \end{split}                                                     \tag{7}
$$
for each fixed $C>0$. Thus the first two lines give order $\log\log K/\log K$ with the cost of the **first** endpoint's survival removed. When both endpoints must have already survived the $j$ transports, the final conditional probability $2S_j/M_j$ has order $\min(2^j/q,1)$ for $j\le Cq$. Neither normalization changes the definition of the raw test.

### 8.1. Initial pairs and a collision on a specified projection

The vector and tag support bounds are unchanged, with $q^2$ possible values for each tag. At a generic key the closing position is inactive along the path. Conditional on the entire key and the initial letter outside this tag, $r_U+t_U$ is fixed, $r_U$ uniform, and the two other own tags at closure do not read this position. Hence $s_U$ is uniform on $W_0$ by (6) and $\alpha\ne1$. This holds even after fixing both initial base indices. The two full outputs give independent uniform own tags under this conditioning applied to the two draws. In particular any specified projection agrees on mass at most $1/q$ on generic keys, including with a fresh base pivot index prescribed. The marginal and information estimates continue to hold. The proof of (5) uses the uniform projection of a uniform tag. In §7 an address at row $a$, column $b$ uses $\pi_{ab}(s_b)$ in place of $s_b$. Across columns the tags are independent and across rows in one column the clock difference $h_1+h_2$ remains uniform given the tags. Thus the cubic unrestricted count persists.

For either the raw pair with a fresh pivot, or the joint law $\Pi$ of §5, retain only generic source keys and require
$$
                        \pi_U(s_U)=\pi_U(s'_U)
$$
at the physical pivot cell. The retained mass is $\gg1/q$. Indeed in the first experiment fix the key and the pivot index, in the second fix the key and the entire open path. The endpoint index is fixed by the key, so **the same** projection applies to both independent subprobabilities. The one-draw masses have means at least $1/16-3/m$ and $2^{-8}-3/m$ respectively. Apply Cauchy over the $q$ classes and then over the initial choices.

In these experiments additionally require both other active tag positions to avoid differences. The loss is $O(1/(mq))$. In the raw experiment drop colour restrictions and fix the base pattern including the pivot index. The potential difference sets are specified by this pattern. The offending patterns have probability at most $8/m$, and on each generic pattern the projection agreement has probability $1/q$. In $\Pi$ use the same domination with the **generic-key restriction still present**. At a fixed key the open path is injective into the pivot part, hence its pivot is dominated by uniform. This proves the claimed loss without any independence assertion after conditioning on the two actual owners.

All vector-bit exceptions in (4) now cost $O(q^{-2})$ on the retained pairs by the $1/q$ upper bound and the fresh clock or tags at a fixed pivot index, using the same domination for $\Pi$. With equal projections the two new readings agree with the first colour away from these exceptions. Apply also the reverse test as in §5. This proves $H_*\gg1/q$ and the lower estimate for $S_0$. The upper estimates of (1) also persist, by replacing equal own tags in §4 by equal projections and using the upper bound $1/q+3/m$. The product removes repeats as before.

### 8.2. Upper estimates under transport

Scale each step, including the final test, by two. This preserves substochasticity by half-regularity even at prescribed base indices. On the first $i$ moves keep only initial generic distinct own tags and steps for which both other active positions avoid tag differences and the projected own tags are different. After $i$ such steps there are at most $4+i$ tag differences and $8+2i$ vector-bit differences in each family. The clocks and base indices still agree. The current own tags still differ. Indeed if their difference was $d$ on $U$ before a move into $V$, the next difference is $L_{VU}d\ne0$ by (6) and the other two active tag agreements.

At each retained step the first and second matching colours are independent and fair, by two different addresses of the same fresh binary vector at the source family. Consequently the scaled mass still retained after $i$ moves is at most $2^{-i}$. At the next step the exceptional base indices cost at most $(9+2i)/m$ conditionally before survival, since $d$ lies in exactly one line at this vertex. The initial nongeneric or equal-tag loss is $O(1/q)$. All discarded paths can be restored at total scaled cost
$$
                     O(1/q)+\sum_{i\ge0}2^{-i}(9+2i)/m=O(1/q).
$$
At the final test on retained paths the two readings are opposite except on vector-bit errors of conditional probability at most $3(8+2j)/q$ by the same uniform-address proof as (4). Scaling by two and multiplying by $2^{-j}$ makes this $O(1/q)$ uniformly in $j$. This proves the upper bounds in (7).

### 8.3. Lower estimates under transport

For $j\ge1$ use the raw collision from §8.1 on the first fresh matching index. On these pairs both new colours agree with the primary one except on the charged errors. The primary colour is fair given the pair and index, so a scaled mass $\gg1/q$ survives the first transport. The own tags at its output now agree exactly by (6), since $L_{VU}$ kills the incoming difference. There are at most five tag differences and ten vector differences per family.

At each subsequent step require the other active tags to avoid all differences and all three addresses to avoid their vector differences. The additional scaled loss is at most $C_0/q$ times the incoming mass for an absolute $C_0$, by the same fresh-index and uniform-address bounds. On these steps the two colours agree and the final shift succeeds whenever the first entry has the chosen colour. During a transport, the tag difference sets and vector difference sets do not grow at all, since the active tags agree and the two unit vectors in (2) coincide. Thus the lower bound is multiplied by at least $(1-C_0/q)^j$, bounded below for $j\le Cq$ as $q\to\infty$. This proves both lower bounds of order $1/q$. Finally the two endpoints are independent subprobability draws given the common key and the $j$ matching letters. The mean surviving single mass is $2^{-j}\mathbb E b_D\ge2^{-j}/16$. Squaring before averaging gives $2^j M_j\ge2^{-j}/256$. Physically equal pairs can cost at most $K/n=o(1/q)$ in scaled mass at any length by substochasticity and injectivity. This completes the proof of (7).

## 9. A limitation on compressing the tag array

[PROOF, provisional] The factor $\log\log K$ has a specific obstruction for schemes retaining the following tag properties. They need no a priori independence of the tags.

Let $T_1,\ldots,T_m$ be functions of a vertex into an alphabet of size $Q$. For each $i$ suppose there is a coupling of $V$ uniform on the vertex set with $W_i$ such that
$$
 \max_t\Pr(T_i(V)=t\mid W_i)\le A/Q,\qquad
 \mathbb E\#\{l\ne i:T_l(V)\ne T_l(W_i)\}\le D.                    \tag{8}
$$
The first bound is almost sure. Different couplings may be used for different $i$. For **any** input $X$ dominated by $L$ times uniform,
$$
             H(T(X))\ \ge\
            m\left(\frac{\log_2 Q}{1+LD}-1-\log_2(AL)\right).     \tag{9}
$$
Indeed tilt each coupling by the density of $X$ at $V$. The mean number of other changes is at most $LD$. Conditional entropy of $T_i(V)$ given $W_i$ in the tilted law is at least $\log_2(Q/A)-\log_2 L$. To see this, cross-entropy against the original conditional law is at least $\log_2(Q/A)$, and the conditional divergence in bits is at most the full divergence by the chain rule, at most $\log_2 L$.

Fix an ordering and let $P_i$ be the set preceding $i$. In the tilted coupling let $E_i$ denote a change somewhere in $P_i$. Given $W_i$ and no change, the entire preceding word of $V$ is known. Thus, writing $H'$ for entropy in this coupling,
$$
 H'(T_i(V)\mid W_i)\le
       1+\Pr'(E_i)\log_2 Q+ H(T_i(X)\mid T_{P_i}(X)).
$$
The last term dominates the nonexceptional weighted conditional entropy by conditioning on the preceding word and then dropping the extra information. In a uniform ordering, conditional on the two vertices, no earlier change has probability $1/(1+d)$, where $d$ counts changes outside $i$. Jensen bounds the average below by $1/(1+LD)$. Sum by the entropy chain rule to prove (9).

If $(X,S)$ is the normalized raw pair at fixed positive density with at most $D'$ tag differences almost surely, then
$$
 \log_2(r_X/m_X^2)\ \ge\ I(X;S)\ \ge\
 H(T(X))-D'\log_2(1+mQ)
$$
for integer $D'$, by the raw information bound and the list of possible tag words given $S$. Here $m_X$ is the raw mass, so $L=1/m_X$ suffices. For bounded $A,D,D'$ and growing $Q,m$ this forces $\log K\gg m\log Q$. In particular reducing the order to $\exp(O(q))$ with $m\asymp q$, $Q\ge q$ is impossible while retaining these assumptions. If, in addition, a particular scheme has a success lower bound of order $1/q$ as in §5 or §8, it cannot have success $O(1/\log K)$ with these parameters. This leaves schemes without these tag hypotheses open.

### Checking (8) by a physical page

Both versions here allow (8) even with the two outputs taken from the **same uncoloured key**. On the output part $X$ use its tags for the passive family $Y$ in which $X=P$, $Z=W$ (choose the roles cyclically). Call the three key letters $x_1,x_2,x_3$ and the first output $x_*$. Take the first page with edges
$$
        (x_1,y_1,z_1),(x_2,y_2,z_1),(x_3,y_2,z_2),(x_*,y_1,z_2).
$$
Prescribe the index of $y_1$ to be $i$, and that of $y_2$ different from $i$. Take the second page on this key with its starting $Y$ index chosen so both its $Y$ indices avoid $i$. This is possible since the two $Y$ indices change by the same translation under a change of start. Draw the three key indices uniformly subject to the indicated difference and otherwise use independent uniform coordinates of the keys and starting letters. The second output $V$ is uniform. In fact given the index pattern the output in either page is uniform within its fibre by Latin inversion, and $J$ is uniform since the third key index is free. Let $W_i=x_*$.

Given the base indices, one may instead sample $x_*,y_1,y_2,z_1$ independently within their fibres, then solve the other entries of the first page. This is a bijection from the three keys and the first starting letter. At tag $(Y,i)$ write $a_1,a_2,a_3,a_*$ for the $X$ tags, and $t_1,t_2$ for the two $Z$ tags. The two additive middle slots give $a_2+a_3=t_1+t_2$. Therefore
$$
                   T_i(V)=a_1+a_2+a_3=a_1+t_1+t_2.
$$
Vary only $t_1$ in the independent coordinates just given. The tag $t_2$ is fixed, and $a_1$ changes by $\alpha^{-1}$ times the change of $t_1$ by the active rule. In (6) the other two own tags in the equation for $a_1$ do not read $t_1$. Indeed the missing $X$ own tag is solved first using the given own tags on $Y,Z$. Thus $T_i(V)$ is uniform even given the entire $x_*$. There are at most three other changed $Y$ tags by the support bound. This proves (8) with $A=1,D=3$ directly from the page mechanism.

## 10. The negative four-corner mass also has order $1/q$

[PROOF, provisional] In both constructions, using the cyclic choice of roles,
$$
                             \eta\gg 1/q .                         \tag{10}
$$
This strengthens (5) to a two-sided estimate. We give details because simply dropping the colour requirements on the sixteen slots would only give an upper bound.

For a shadow on any two parts, call them $X,Y$ in the order making $Y=P$ at family $X$. This is allowed since transposition with the two laws interchanged leaves $\eta$ unchanged. Draw an uncoloured raw pair on each of $X,Y$ independently. Call the two resulting outputs on each part its first and second output. Each experiment has eight slots, from two rectangles with one key. Given indices, clocks and all sampled tags, every address is fixed. For an experiment on $U$, in each binary family the difference of the output vectors is the sum of the eight unit vectors at the corresponding addresses. In particular it is then deterministic. On the other hand, if the eight addresses in **family $U$** of that experiment are distinct, the eight colours are independent and fair, even given the other binary families. Indeed at each such address the $P$ vector in the slot is a sum including the initial passive binary vector of its rectangle plus a fixed translation given the keys and scalar data. When starting from the other passive role the same assertion follows by (2). The distinct coordinates are independent. This argument may fix the binary **key** vectors since the starting vectors suffice.

Here are the address collision bounds before any colour constraints. In either experiment the eight addresses in the family of the key are distinct except with probability $O(1/q)$. First ensure generic base indices in the sense of §3. Within the six key slots, two different key positions have independent uniform own tags and the clocks are independent of all tags. Pairing the same key position across the two rectangles uses independent uniform passive clocks given the key clocks, since the two initial clocks are independent. For a closing slot its own tag is uniform even given the key and all clocks, independently between the rectangles, by §8.1 or §3. These facts give the stated bound by a union over pairs of slots.

In the $Y$ experiment we will also use the eight addresses of family $X$. They are distinct except with probability $O(1/q)$. Here $P=Y$ at $X$, so the four clocks used are the three key clocks and their sum. Comparisons at two different positions among these four have coincidence probability $1/q$ since the difference of those clocks is uniform independently of the tags. For the same position in two rectangles, the two $X$ vertices there are uniform within their fibres and independent given the key and base pattern. This follows by the partial path bijections, now in the full table. Hence their own tag projections agree with probability $1/q$. Denote the resulting eight-element difference support by $D$.

To arrange a negative product, reserve the own tag $s$ of the **first** $X$ output. For generic keys it can be exposed last by varying just the initial tag at its closing position in the first rectangle. In particular all other slots of that rectangle ignore this variation. The other families' addresses in the closing slot are determined by the two passive vertices via (3) and its projected version, or by their own tags and the clocks. They do not use $s$. In the plane version the variation may change other output tags at the active positions of this slot. The query will avoid all these positions outside the $X$ family.

Impose the following conditions before revealing $s$. Their joint probability tends to one.

* Both keys are generic. The query $X$ index misses the four possible $X$ differences of the $Y$ experiment and conversely. The query $Z$ index misses both sets of possible $Z$ differences. These are exclusions of the entire base position sets, at cost $O(1/m)$ by independent uniform output indices.
* The eight $Y$-family addresses of the $Y$ experiment are distinct, as are its eight $X$-family addresses. The other seven $X$-family addresses of the $X$ experiment excluding its first closure are distinct. These are the collision bounds above.
* At the query the $X$ address from the second $X$ output misses $D$. This costs at most $8/q$ by independence and the uniform projected own tag of the second output. At the two query $Y$ addresses require the two $X$ vectors of family $Y$ to agree. Their difference set has size at most eight, fixed independently of $s$. The two addresses use the two $Y$ own tags with uniform projections and clocks independent of those tags, so the loss is at most $16/q$. These probability charges can all be made separately before conditioning on the other exclusions.

The first $X$ query address now has to belong to $D$, while the first $X$ closing address must miss the other seven $X$ addresses in its own experiment. For scalar tags both addresses are translates of $s$, and at least one of the eight choices remains. In the plane version the two cells around the same base vertex are different since the query $Y$ index was excluded from the rectangle. Their projections have different kernels and hence are independent uniform on uniform $s$. In both cases the conditional probability of the two requirements is at least $1/q$ for large $q$.

On these scalar data the four-corner product is negative regardless of the binary input vectors. At family $X$ the pair reading is the $Y$ vector bit. Exactly one of the two tested coordinates sees a difference. Family $Y$ cancels by the imposed agreement, and family $Z$ cancels by its common address. The distinct-address property in the family of each key gives probability exactly $2^{-16}$ for the sixteen required colours by independence of the experiments. This proves (10) with the full raw denominators. The ignored product factors again cost nothing. The same lower order holds after excluding repeated endpoints, by their $o(1/q)$ mass.

## 11. Finite checks

[DATA] [Vector tests](check_shared_vectors.py) at $q=16,m=17$ in the two versions cover 1,200 pairs of pages, 12,000 inversions, 40 complete generic tag fibres, 3,823 clean steps of five-step paths and 240 independent two-bit tests. The 1,504 stationary-support checks include all tags and all binary differences. [Query tests](check_shared_queries.py) check 1,360 outputs of the conditional refresh experiment at $q=16$. At $q=32$ they vary a reserved tag along a line avoiding both kernels and check 1,280 choices on 40 eligible pairs of experiments. For each of the 40 they realize both colours by forcing all sixteen slots via the initial binary vectors and check the negative four-corner product after recompletion. The scripts use fixed seeds. These are finite checks of the local rules and of the selectors, without numerical extrapolation to the asymptotic claims.
