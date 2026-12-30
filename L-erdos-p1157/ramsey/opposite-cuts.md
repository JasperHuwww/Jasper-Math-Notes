# Nearly perfect scores on a directed cut

[JOINT PROOF, provisional hand proof] Use the full half regime of [centre split §1](../centre-split.md) with $N=o(n^3)$ and no spectral assumption. We use the occurrence law of [cycle bias §1](cycle-bias.md) without a restriction on the labels. Here a cut is made on the actual cells of each matching, with arbitrary different sides in different matchings. The proof uses a single orientation of the cycles, and a single one of the opposite tests of [tip costs §7](tip-costs.md). Its location in the **reverse** cycle is important.

## 1. Statements

A full occurrence has the cells
$$
      (a,s,t),\quad (r,b,t),\quad (r,s,c),
      \qquad F(a,b)=G(a,c)=H(b,c)=0 .
$$
Let $M_0=(1/8+o(1))n^3$ count these occurrences. At a row $r$ the occurrence gives the arc from $(r,b,t)$ to $(r,s,c)$, with labels $b\to s$, in the transposed convention of [cycle bias §2](cycle-bias.md). This is the $Z$ orientation. The defining condition for the arc on the two displayed row cells is $H(s,t)=1$, up to negligible angle failures. As usual the discarded arcs have total mass $o(1)$ and each costs at most $O(n)$ cycles. Use
$$
     Q_\tau=\frac2n\sum_{p\in A_b}g(a,P_b p)g(p,c),\qquad
     l_\tau=\frac4n\#\{p\in A_b:g(a,P_b p)g(p,c)=-1\}.
$$
Thus $l_\tau=2|A_b|/n-Q_\tau=1-Q_\tau+o_{L^1(\tau)}(1)$ by degree concentration and the bounded label load. We keep the nonnegative loss $l$ until the last step.

On a uniform ordered directed cycle in the $Z$ orientation let $I$ be the indicator that the three signs of cycle bias §2, transposed, are all equal. Put $\pi_Z=\mathbb E I$. Define $\pi_X$ by exchanging the two input parts. The three arc agreement indicators sum to $1+2I$ pointwise. Write $q_Z$ for the conditional probability of the designated agreement given the arc, in the original cycle law. It is defined even without a reversal hypothesis.

* For any cell mark $S\subset E$ let $C$ be the arcs from $S$ to $E\setminus S$ in the $Z$ orientation and $C^-$ the reverse cut. For each fixed $\delta>0$, whenever $\Pr(C)\ge\delta$,
$$
      \liminf\left(\mathbb E_\tau 1_C l_\tau+
                        \mathbb E_\tau 1_{C^-}q_Z\right)>0.        \tag{1}
$$
In particular $\liminf(\mathbb E1_C l+\pi_Z)>0$. Both assertions hold also with $X$ in place of $Z$.
* For any occurrence weights $0\le D\le1$ with $e=\mathbb E D$, we have
$$
       \boxed{\quad \liminf\big((1/4-e)_++\mathbb E D l+
                                                \pi_Z\big)>0.\quad} \tag{2}
$$
These statements require no assumption on $K_+$ or $K_-$. The gaps are uniform in the subsequence sense, without an effective constant here.
* If $K_+=o(1)$, $\mathbb E Q=1/3+o(1)$ and $e\to1/4$, then $\limsup\mathbb E DQ<1/4$. Equivalently a highest quarter, even with fractional ties, must have mean bounded away from one. The argument does **not** make that mean less than $1/3$, nor does it settle the polynomial multiplicity tail after arbitrary quarter deletion.

## 2. A single mixed test in the reverse orientation

Let $\mathcal A,\mathcal B$ be arbitrary lists of occurrences. At ordered labels $b,s$ let $A_{bs}$ count those of $\mathcal A$ and $B_{sb}$ those of $\mathcal B$ with reversed labels. Pair
$$
 \tau=((a,s,t),(r,b,t),(r,s,c))\in\mathcal A,\qquad
 \rho=((k,b,u),(i,s,u),(i,b,w))\in\mathcal B.
$$
We will use
$$
 \mathbb E 1_{\mathcal A}l+\mathbb E1_{\mathcal B}q_Z=o(1)
       \quad\Longrightarrow\quad
                    n^{-4}\sum_{bs}A_{bs}B_{sb}=o(1).             \tag{3}
$$
Indeed, the test of $\tau$ at $k$ has the same product as the test of $\rho$ at $r$,
$$
        g(k,c)g(a,u)=g(k,c)g(r,w).
$$
The flips at $s$ and $b$ both give $g(a,u)=g(r,w)=-g(i,t)$ except on $o(n^4)$ pairs. Each failed angle allows at most $n$ choices of the other label. At given $\tau$ the row $k$ recovers $\rho$ by the Latin keys, and at given $\rho$ the row $r$ recovers $\tau$. Hence the product is positive outside $o(n^4)$ pairs by the first premise.

On $\rho$ the test at $r$ has $F(r,b)=1$ and $H(b,c)=0$. Whenever $g(r,u)=-1$ this is a nonbaseline test in the $Z$ orientation up to the usual angle errors. Indeed the flip at $s$ gives $G(i,c)=1$. At row $i$ the three vertices are
$$
            u\longrightarrow w\longrightarrow c\longrightarrow u
                 \qquad\text{with labels }s,b,M_c i .
$$
The first arc uses $H(b,u)=1$, the second follows by the row flip from $H(b,c)=0$, and the third uses $H(s,c)=1$. The row flip failure on $w,c$ at $i$ has at most $n$ extensions by choosing $s$. The two signs for the designated agreement on $u\to w$ are $g(k,c)$ and $g(r,w)$, since $T_b u=k$ and $T_s c=r$. The cycle with its distinguished arc recovers both occurrences. Hence the second premise permits only $o(n^4)$ such pairs, by the total variation comparison of arc laws in cycle bias §2. At each $b,s$ the two coordinates $r,u$ range injectively over the two independent lists. The cut of $g$ shows that half the pairs have $g(r,u)=-1$ up to $o(n^4)$ total error, proving (3).


## 3. Activating reverse pairs inside the same two marked classes

We claim that the label-pair mass on the right of (3) has positive lower limit for $\mathcal A=C,\mathcal B=C^-$ whenever $\Pr(C)\ge\delta$. This uses the half-regime switching of one bit on a moving set from [moving glue §1](moving-glue.md), based on partite removal.

Choose a fixed small $\lambda>0$ depending on $\delta$ and mark the ordered pairs
$P=\{(b,s):A_{bs}\ge\lambda n\}$. The sum of $A_{bs}$ over $P$ is $\Omega(n^3)$, since the total is at least $\delta M_0$ and the discarded sum at most $\lambda n^3$. Take the positions $(r,b)\mapsto t=P_b r$ of the actual partial Latin table with $(r,b,t)\in S$. The independent test point is $s$, with masks
$$
      1_{\{(r,s,P_s r)\in E\setminus S\}},
      \qquad 1_{\{(b,s)\in P\}} .
$$
Here and below the first mask is zero on undefined cells. The tested bit is $H(s,t)$. Positive bit mass is bounded below by the retained forward arcs in $P$. The moving glue implication gives $\Omega(n^3)$ choices with the bit zero. It applies to these masks since one sees only $r,s$ and one sees only $b,s$, even though $P$ was chosen from the forward counts. The bad-angle count for $H$ is subcubic by the half-regime assumptions.

The latter choices give precisely reverse arcs up to $o(n^3)$ errors. On the row $r$ the cross $H(b,P_s r)$ is positive by the angular flip. This determines a reversed occurrence and the other outer holes hold except on the already discarded arcs. Thus $\sum_{(b,s)\in P} B_{sb}=\Omega(n^3)$, proving the claim by the threshold on $P$. Together with (3) it proves (1).

A cycle containing a reverse-cut arc has exactly one forward-cut arc. If the reverse one agrees then either the forward one fails or all three signs agree. Also for any weights $0\le D\le1$,
$$
        \mathbb E_\tau D(1-q_Z)\le 2\mathbb E_\tau D l+o(1).       \tag{4}
$$
In fact the number of failed cyclic tests is at most the number of negative products, using the injection into the extra tests and paying the negligible angle errors. The ratio of cycle count to $M_0$ is $n/8+o(n)$ and $l$ counts with weight $4/n$. This gives the factor two. Consequently $\mathbb E1_{C^-}q_Z\le 2\mathbb E1_C l+\pi_Z+o(1)$ by rotation, proving the second assertion after (1).

## 4. Stability at a quarter and the implication for deletion

Suppose along a subsequence all three terms in (2) vanish. At a uniform ordered cycle let $f$ be the incoming arc and $a$ the outgoing arc at a distinguished vertex. Then
$$
     \mathbb E D_fD_a \le 2\mathbb E_\tau D(1-q_Z)+\pi_Z+o(1)=o(1).
$$
Indeed when the signs are not all equal at most one of the two arcs agrees. On a row matching of order $m$ put
$x_i=2\deg_D^+(i)/m$ and $y_i=2\deg_D^-(i)/m$ at its cells, using weighted degrees. As in [cycle transport §2](cycle-transport.md), replacing the closing arc by $1/2$ against the two incident masks gives $\mathbb E_i x_i y_i=o(1)$ in the full cell law. The matchings of atypical order or cut error cost $o(1)$ throughout. The uniform cell measure, the equal mixture of the good matching vertex laws and the cell marginal from cycles agree up to vanishing total variation error. This uses $m=n/2+o(n)$ on good matchings and the tournament cut estimate.

Take $S=\{i:x_i\ge y_i\}$. The omitted weight outside its forward cut is bounded in mean by
$$
     \mathbb E_i(x_i1_{S^c}+y_i1_S)+o(1)
      =\mathbb E_i\min(x_i,y_i)+o(1)
      \le(\mathbb E_i x_i y_i)^{1/2}+o(1)=o(1).
$$
The full arc mass of that cut is $\mathbb E_r s_r(1-s_r)+o(1)\le1/4+o(1)$ with $s_r$ the fraction of $S$ in the matching at $r$, by the same cut bound. Since $e\ge1/4-o(1)$ we get $\mathbb E|D-1_C|=o(1)$, including for fractional weights. This violates (1) with (4) and $\pi_Z=o(1)$. This proves (2). In particular, even a sequence of unbalanced complete forward cuts of density bounded below cannot carry scores tending to one with $\pi_Z=o(1)$.

For the last statement of §1, the occupied hypothesis gives $\mathbb E Q=1/3+(\pi_X+\pi_Z)/3+o(1)$ by [cycle bias §2](cycle-bias.md), so both monochrome probabilities vanish. This proves the claimed conclusion. More generally the full ordered denominators in [centre split (3)](../centre-split.md) give
$$
      \mathbb E Q=1/3+(\pi_X+\pi_Z)/3-64K_++o(1).
$$
Indeed a failed baseline test costs $4/(nM_0)$ and the two counts of such failures total $2n^4K_++o(n^4)$. On a discarded quarter the joint lower bound in (2) therefore also precludes simultaneous vanishing of the score loss, the mean excess and $K_+$.

The weights in (2) may in particular be the all-tip excess $(1-T/m)_+$ at integer cap $T$ of [tip costs §1](tip-costs.md). Under $K_+=o(1)$ and mean $1/3+o(1)$, if the excess has mean $1/4+o(1)$, then the retained score exceeds $1/12$ by a fixed positive amount in lower limit, in the original denominator. Neither the size of that gap nor a sufficiently small upper estimate of the retained score is given here.


## 5. Checks

[DATA] [Finite checks](check_opposite_cuts.py), seed 1157493, cover 1,600 sign and degree cases, 272 partial Latin boards with 16,694 arcs, 1,360 fractional masks and 39,174 marked strata. Of 4,250 opposite pairs, 1,874 had the specified negative bit. Among them 1,623 were removed at the three flip checks and a further 241 at the completion checks. Of the ten surviving examples three had reverse agreement and seven had negative forward product. These are checks on the direction, signs, injection and charging. The cut, removal and limiting steps are hand arguments.


## 6. Separate cell marks and two specified orientations

The proof yields a useful transfer for the setting of [opposite products §4](../opposite-products.md). Allow arbitrary actual cell marks $U,V$, even overlapping, and an arbitrary relation $P(b,s)$ on ordered labels. Call a row pair admissible if $(r,b,t)\in U$, $(r,s,c)\in V$ and $P(b,s)=1$. On its two orientations retain the same marks on the same cells. Let $A_{bs}$ count forward occurrences and $B_{sb}$ reverse occurrences. Write $L_{bs}$ for the number of admissible rows. Up to negligible total angle errors $A_{bs}+B_{sb}=L_{bs}$, including all marks. If $n^{-3}\sum L_{bs}$ has positive lower limit, then
$$
                       \liminf n^{-4}\sum_{bs} A_{bs}B_{sb}>0.    \tag{5}
$$
In fact, for fixed $\delta>0$ the fraction of pairs with $L_{bs}\ge\delta n$ and $\min(A_{bs},B_{sb})\le\eta n$ tends to zero as first $n$ tends to infinity in upper limit and then $\eta\downarrow0$. Otherwise restrict $P$ to an offending sequence of pairs choosing the same small direction. The two masks of §3 with $U,V$ now work in either direction by [moving glue §§1,3](moving-glue.md). The contrapositive uses the other bit implication in §3 of that note. Thus one cannot have a positive limiting mass of the row selector and vanishing mass in one direction. This proves the tail assertion and (5). The same proof applies to two marks on the common symbol.

More precisely let $q_X$ be the other designated agreement probability. Under the hypothesis of (5),
$$
       \liminf \left(\mathbb E 1_{\mathcal A}(1-q_X)
                         +\mathbb E 1_{\mathcal B} q_Z\right)>0.  \tag{6}
$$
Here $\mathcal A,\mathcal B$ are the forward and reverse lists. Indeed for the negative bit $g(r,u)=-1$ used in §2 one also has $g(k,t)=1$ by the flip at $b$, and $F(k,s)=0$ by the reverse hole. Thus on $\tau$ the test at $k$ is a cyclic test in the $X$ orientation. Explicitly at $t$ one has $k\to r\to a\to k$, since $F(k,b)=F(r,s)=1$ and $F(k,s)=0$. Its paired signs are $g(k,c)$ and $g(a,u)$. The paired signs on $\rho$ are as in §2. Both maps into cycles with distinguished arc are injective. This proves (6) by the same cut bound. Similarly the reverse agreement on these particular tests costs a forward agreement. This argument uses no assertion of independence between the cell marks and the label-pair selector.

For instance in the setting of [p1157 §12.314](../attack-log.md) suppose $P$ lies in the symmetric exceptional graph there, and $U,V$ are two disjoint pieces from its finite cover. On any positive mass of these row pairs, both types of corner occur on positive mass. With the notation of §2 the first arm $(a,s,t)$ belongs outside $V$ almost always on the forward type, and $(k,b,u)$ belongs outside $U$ almost always on the reverse type, by [opposite products (4)](../opposite-products.md). If the two arms are marked by their pieces, first take the common-bit pairs $g(r,u)=-1$ and then pigeonhole the two additional marks, allowing an uncovered class. This obtains both restrictions on a positive mass of paired records. The same argument applies when $U=V$ is one piece. It does not identify label coordinates between distinct metric descriptions or allow an arbitrary restriction on the hidden first arms before the activation step.

[Source check] The external input to moving glue is [Tao, Corollary 1.14, p. 6](https://arxiv.org/pdf/math/0503572#page=6), checked in the partite version for four parts and three-element faces. The signed transfer and cut statements here are deductions in the partial Latin setting.


[DATA] The random boards of §5 supplied no example also passing the forward cycle checks. The script therefore includes two specified partial Latin boards of order seven, differing by one edge. They verify the two simultaneous cycles in (6), one with common agreement and one with common failure. The total including these two boards is 274 boards with 16,710 arcs and 4,254 opposite pairs. These examples verify local signs only.


## 7. A strict retained score after quarter deletion

[JOINT PROOF, provisional, stronger consequence] Keep **no** reversal assumption. Write $\bar q=(q_X+q_Z)/2$, $R=1-D$ and $e=\mathbb E D$. Then for some absolute $\eta>0$ in the asymptotic statement,
$$
  \boxed{\quad
     \mathbb E R\bar q+(e-1/4)_+\ge 1/12+\eta-o(1).
  \quad}                                                         \tag{7}
$$
In particular at the endpoint $e=1/4+o(1)$ the retained conditional average of $\bar q$ exceeds $1/9$ by a fixed amount. This applies to every fractional mask, in the unmarked list. The gain is over the retained **mean** from the union bound. It does not improve the quantile threshold of [cycle transport (2)](cycle-transport.md) without a comparison of constants.

Indeed, by rotation, the left side less $1/12$ equals
$$
      (1/4-e)_++\mathbb E D(1-\bar q)+(\pi_X+\pi_Z)/3+o(1).
$$
If this tends to zero then $e\ge1/4-o(1)$, both omitted agreement losses vanish and both monochrome probabilities vanish. Use the $Z$ orientation alone in §4 to see that $D$ is $o(1)$ away in mean from the complete directed cut $C$ of a cell mark. For any reverse-cut agreement in a row cycle, the forward arc fails or all signs agree. Thus $\mathbb E1_{C^-}q_Z=o(1)$, whereas $\mathbb E1_C(1-q_X)=o(1)$. Apply (6) to $U=S,V=E\setminus S$ and the unrestricted label relation. This is a contradiction. A diagonal selection gives one absolute $\eta$ since the argument rules out every sequence with vanishing errors in the half hypotheses and vanishing margin. This proof replaces the hypothesis of near-perfect forward **product** by the two designated agreements.

For the score transfer use the two original baseline tests with $X_0=g(p,t),X_1=g(r,P_b p)$ as in [centre split §2](../centre-split.md) and $W=g(p,c)g(a,P_b p)$. Define the retained failure count
$$
    B_R=\frac{4}{n M_0}\sum_{\tau}\sum_{p\in A_b}
        R_\tau 1_{\{W=-1\}}
           (F(p,s)1_{\{X_0=1\}}+H(s,P_b p)1_{\{X_1=1\}}).
$$
The baseline size and the disjoint cyclic identification in [cycle bias §2.1](cycle-bias.md) give
$$
          \mathbb E RQ +B_R=\mathbb E R\bar q+o(1),
                      \qquad 0\le B_R\le64K_++o(1).
$$
For the equality, in each active test subtract the sign which is $+1$ on the union of the baselines and $-1$ otherwise. Its mean is negligible in absolute triangle mean. Each successful nonbaseline gives $+2$ and each failed baseline $-2$, up to negligible overlap errors. Each class of cyclic completions has size $n/8+o(n)$ in absolute arc mean. The last bound is the unweighted application of centre split (3), with its two counts and $M_0/n^3\to1/8$.

Consequently, under $K_+=o(1)$, for **every** deletion of at most a quarter one has $\mathbb E RQ\ge1/12+\eta-o(1)$ without a hypothesis on the full mean. For the all-tip cap the same conclusion holds when its excess is at most $1/4+o(1)$. If only $B_R=o(1)$ is known, the same statement holds on that retained list. Without either assumption (7) still gives a joint bound on the retained score and its own failures.

As a second moment form let $M_R=n^{-3}\sum_\omega m_R(\omega)^2$ at the retained tips and take $D_4$ of the original sign matrix as in centre split (3a). Cauchy gives $\mathbb E RQ\le(16+o(1))\sqrt{D_4 M_R}$. Equivalently, multiplying the previous lower estimate by $M_0/n^3$ before using Cauchy, we obtain for $e\le1/4+o(1)$
$$
             8B_R+128\sqrt{D_4 M_R}\ge 2/3+8\eta-o(1).
$$
In particular $\liminf\sqrt{D_4 M_R}>1/192$ under vanishing retained failures. This remains a statement on the scale of $1/D_4$. No spectral rate or polynomial lower bound in $v_*$ is inferred from it.

