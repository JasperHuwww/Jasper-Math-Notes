# A3–A4. Quantitative half bounds and the thin regime

Independent hand audit of the December 29 drafts. **Correction in [thin deficit, text after (2)](../../thin-deficit.md)**. The expression in (2) has leading term $a^3/72$, not $a^3/216$. The displayed lower bound itself survives. The remainder of this review explains the checks, including where changing the scale changes the conclusion. No files belonging to either active research session were edited.

## 1. Two shadows

For [paired refinement](../../paired-refinement.md) fix the old part and one matching. Set $a=E[(u)_+]$, $b=E[(-u)_+]$ on its image and $p=\Pr(u>0)$. The positive-positive pairs contribute $2pa$. Adding the mixed pairs changes this by $2((1-p)a-pb)$, so the two totals are $2pa$ and $2(a-pb)$. Their maximum is at least $2a^2/(a+b)$ by minimizing over $p$. Empty rows and $a+b=0$ contribute zero.

For clarity, the second total above is $2(a-pb)$, since the negative values are integrated with their full unconditional mass. In both orientations combined, $\sum E\lambda a\ge M/2$ and $\sum E(a+b)\le 2(M+B)$. Cauchy yields $J\ge M^2/[4(M+B)]$, hence $J\ge M/16$ when $M\ge\delta$ and $B=M+1-2d\le3M$.

The padded first hit is uniform over the padded set conditional on a hit. It is the same coefficient for both orders of a pair. Conditioning on the actual number of genuine column hits instead would bias this step. Each test is constant on the new row classes including after the other axis is refined. The inequality $1-i-j\ge-ij$ pays for the both-present pairs. With $r/n\ge\delta/(256m)$, multiplication by the old class mass changes $Q_Z(R)/(nr^2)$ into $Q_Z(R)/(n^2r)$. The ordered pairs charged to different parts are disjoint. The total price inside the parentheses is at most $256m q/\delta$. Small parts have total weight at most $\delta/256$, and both $J$ terms together are at most two per part. The lower bound on $L$ is therefore at least $(3/8)(M/16-\delta/128)-\delta/256\ge M/64$.

The derivative of the even potential is continuous at zero and the second derivative is $1/(|t|+\delta)$. The sum of both Taylor denominators before the outer factor two is at most $2\delta+2(M+B)+L$. Substitution gives at least $2^{-17}M$. The potential is at most $(1+4\log(1+1/(2\delta)))M$. At each step $M$ is nondecreasing. The logarithm of the resulting growth factor is at least $2^{-18}/C$, and the extra step in the stated recursion makes the contradiction strict. For the rectangle consequence bound a negative discrepancy by the total deficit and the positive discrepancy on the complement, splitting its two row parts together in (2). The bound on the two-cross sign error follows by applying this to each matching rectangle.

## 2. One shadow

In [one shadow](../../one-shadow-splits.md) the shifted tangent at $1/2+z-t$ has slope $2(z-t)$. If $z=0$, then $t=0$ and the tangent inequality still holds. In the two orders the minimum $t$ is identical. The bound $t(v_y+v_d-t)=v_yv_d$ pays for rounding without a per-column second-order error. The charge per both-present pair is at most $1/2$. For the original aggregate,
$$
 E(p_y v_y)\ge H/2+V-1/h .
$$
Large classes retain at least $V+3\delta/8$ after losing $\delta^2/64$. The total negative term is bounded by $q_Z/(2\theta)\le\delta^2/128$. Therefore $v=V+\delta/4$ increases by at least $v^2/4$, so $1/v$ decreases by at least $1/(4+v)>1/5$. The stated step count is sufficient. With unequal sizes the denominator for a restricted part is $br^2$, and the Cauchy gain has factor $b/c$ because its sum is over $c$ pivots. The hit probability uses $r/c$. This recovers the rectangular recurrence. The number of stages does not bound the number of row classes when $a$ shrinks.

## 3. Sharp thin tables

In [thin tables](../../thin-tables.md) each crossing indicator at a fixed pivot is counted once from the appropriate incident port. Summing the intersection cardinalities over the edges gives
$$
 \sum_{yz\in E}|C_y\cap S_z|=\sum_y d_y^2+\sum_z d_z^2-a|E|+U.
$$
This gives (3), including the asymmetry $2\Delta_Y+\Delta_Z$. The minimum square sum at fixed mean is the linear interpolation of integer squares. On $[k,k+1]$ its slope is $2k+1$, giving the stated last root, also at $a=1,2$. A four-edge configuration on at most seven vertices has no triple meeting at one vertex by linearity and the three part names. Thus each part has at least two vertices and at least two parts have exactly two. Projection to these gives the full rectangle, with a repeated third coordinate on a diagonal.

For zero crossings the missing sets at every state form a tournament. In the order classes $3h,3h+1,3h+2$ the required active sizes are respectively $\{2h,2h+1\},\{2h+1\},\{2h+1,2h+2\}$. In the first case $h$ large requests per small state balance $2h+1$ small requests per large state. In the last case $2h+1$ large requests per small state balance $h+1$ small requests per large state. The ratios in the draft follow. In each size pair the feasible port types and their reversals have equal cardinality and uniform multiplicity, so totals suffice. At $a=2$ the singleton has exactly one large request, and the large state one of each. The two sides of the bipartite graph are distinct, including for self-dual port types.

The lift shifts $b_i=i+2ai^2$ have all ordinary pair sums below $8a^3+1$. Reducing equality modulo $2a$ recovers ordinary equality of the two label sums. Then the sums of squares agree, hence so do the unordered pairs. On a four-cycle this forces adjacent equal labels. Parallel edges also separate. This proves the claimed lift and preserves every endpoint test. Above the last zero, $a-s\le\lfloor(s-1)/2\rfloor$ permits the trimmed tournaments. Interpolation by disjoint copies needs the two large parts disjoint across copies. A fixed pivot in the small part cannot introduce both crosses between copies since those would require a mixed pair of large vertices.

The recursive tournament construction uses only one-vertex marginals. For odd half-size $j$, the classes respectively win $\lceil j/2\rceil$ or $\lfloor j/2\rfloor$ cross games, compensated by the game against the distinguished vertex. For even $j$, deleting the extra vertex leaves exactly half the vertices high. Conditional on the high/low status of a given vertex, its remaining out-set is uniform at the required size by the marginal before deletion. Correlating the two lists by one index preserves that marginal, while the two high sets must be chosen independently to give the distinguished vertex a uniform out-set after randomizing the split. The recurrence for log length is bounded by $O(j)+\log T_{j+1_{\{j\text{ even}\}}}$ with the singleton as base. This yields the claimed exponential bound. For fixed $a$, isolated padding at the last incomplete copy costs at most $a n_a$. For $a\le c\log n$ with sufficiently small $c$, this is $o(n)$.

## 4. Ternary shortcut

In [ternary matchings](../../ternary-matchings.md) the cross test for two active labels at $y$ reduces, after dividing, to $1+u$ and $1-u$ for $u\in\{1,-1\}$. Apply the inverse transvections at the other end. For a four-cycle with one repeated label, cyclically order the shifts as $i,j,i,l$. The equation in the draft forces $l=j$ and would require the other active cross, impossible. With four distinct labels the signed column relation restricts to a skew $4$ by $4$ matrix whose row sums vanish after switching both coordinates by the coefficient signs. Each off-diagonal row of three signs must be constant in characteristic three. Three rows already contradict skew symmetry. This gives the stronger four-cycle exclusion.

The rank of the full power matrix is $2^d$ by distinct base-three exponents and full column ranks of the two evaluation matrices. Taking a principal submatrix never increases rank. Consecutive odd exponents differ by two, hence $r\le4a^{\log_3 2}$ and under (3) the side length is at most $\sqrt n$. The lower bound on rank of the entrywise square follows from the symmetric square of a rank factorization, even when $3$ divides $a-1$. The cut discrepancy estimate follows from pairwise independence of coordinate functionals on the full column space, then removal of zero and padding. No proportional-size square is produced.

## 5. Cubic obstruction and correction

In [thin deficit](../../thin-deficit.md), summing both ordered identities gives the stated expression $3D+4U+B_Y+B_Z$. At each row pair, inclusion-exclusion gives $C_{ij}+2S_{ij}=d_i+d_j-L_{ij}-L_{ji}-b_Y+q_Y$. Combining with the transposed equality leaves a net coefficient $-1$ on each missing term in $3S_{ij}$. The diagonal bound $an/12$ uses $\sum b_i^2\le a/4$. Thus $V(I)/(\xi a^2n)$ is at most $2(1/12+10/3)+8/3=19/2<10$. Centering before applying this bound is valid for each choice of $I$, including $I=X\setminus S_z$.

For the lower rectangle estimate, each unordered pair not giving both occupied crosses contributes at least one missing row at the corresponding output. Expanding at $b_y=h$ leaves a nonnegative quadratic remainder. The five losses quoted in (7) sum to less than two. In (8) at a hole, specifying its output and the order determines the two members, with at most $h$ outputs at that column. The third term uses ordered pairs on distinct columns. Each column pair belongs to at most $a$ rectangles. Thus Cauchy gives the coefficient $\sqrt{30}$. Since $n\ge a$ and $2+\sqrt{30}<8$, the weaker $1/648$ follows. The asymptotic consequences require $1/a=o(\sqrt{a/n})$, exactly the displayed size condition.

In the equality case $a=3h+1$, put $k=2h+1$. Regularity and the two pair equations give $d_i=kn/a$. The diagonal and off-diagonal of the centered row Gram are $4n/9-d_i/3$ and $-2n/(9a)$, so $V(I)=nh(4h+3)/(9a)$. Each symbol occurs at most once in the full rectangle. Hence
$$
 [kh(h-3)/6]^2\le kh\cdot nh(4h+3)/(9a)\quad(h>3),
 \qquad n\ge \frac{ak(h-3)^2}{4(4h+3)} .
$$
Substituting $h=(a-1)/3$ gives the exact right side
$$
 \frac{a(2a+1)(a-10)^2}{36(4a+5)}
   =\frac{a^3}{72}+O(a^2).
$$
Thus the sentence after (2) understates the leading coefficient by a factor of three. The bound for $h\le3$ uses the positive part. This correction concerns only the stated first residue at exact equality.

## 6. Reproducible checks

[round4-finite.py](round4-finite.py) enumerated all 12,763 labelled partial tables for $1\le a,n\le3$, checked 25,526 loss identities, and tested the equivalence between a four-edge witness and a positive ordered count in some orientation. There were 7,013 free tables. It also checked the lifted edges and absence of four-cycles for all 1,098 skew sign matrices for sizes two through five. These checks complement the preceding arguments and do not certify every large-order construction.

## 7. Later addition on comparable unequal sides

[Paired refinement §6](../../paired-refinement.md) is consistent with the earlier estimates. In the first orientation a matching-image average of the positive deviations times the relative matching size has mean $(b/c)E_y p_y(u_y)_+$. The other orientation swaps the ratio. This gives the stated $M/10$ lower bound when all sizes lie in $[n/5,n]$. When $r>c$, pad with empty labels up to $r$. The probability of each genuine first hit is $\rho_R/r$, so the comparison with the definition of $J_F$ still has factor $c/(2b)$, not $\max(c,r)/(2b)$. After discarding the small parts the charge is at most a constant times $m(n^2+N)/(\epsilon n^3)$, as required.

The recursion for $m/\epsilon^2$ increases its iterated logarithm by a bounded amount at each split stage. The initial iterated logarithm is $O(1+\log^*(1/\epsilon))$ at fixed $C_1$. Thus the stated growth assumption leaves a diverging difference of iterated logarithms compared with $v$. In particular $m/(\epsilon^2 v)\to0$ uniformly through the steps. The row-model argument is valid with at most $2^{\lceil\epsilon^{-4}\rceil}$ final classes. Truncation pays exactly the corresponding mean positive excess. For the other shadow use $ac$ in place of $ab$ in the cut threshold. The conclusion is a one-sided model estimate, without pointwise control of the original shadow.
