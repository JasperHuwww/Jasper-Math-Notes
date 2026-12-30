# Tests between different additive blocks

[UPDATE] In the interior saturation application [typed centres §§3–4](typed-centres.md) excludes $\chi(0)=1$ and improves the counts in §§5–9. [Tournament cuts §5](tournament-cuts.md) gives a further explicit gain. The earlier conditional calculation for the other binary table in §9 is retained for comparison.

[JOINT PROOF, provisional hand proof] We apply the two outer comparisons from [two heads §3](two-heads.md) on a prescribed row class. The angular term tested by the second comparison may be in a different type rectangle from the sign tested by the first. Keeping both indices gives restrictions after arbitrary occurrence deletions, including a lower bound for the fraction at large multiplicity in the hypothetical interior equality case of [saturation blocks](saturation-blocks.md).

## 1. Hypotheses and result

Use the half setting, $N=o(n^3)$ and $K_\sigma^Y=o(1)$ for either one sign in [centre split §1](../centre-split.md). Write
$$
     (a,s,t),(i,b,t),(i,s,c),\qquad
                  F(a,b)=G(a,c)=H(b,c)=0                         \tag{1}
$$
for the original triangles. Their count is $M_0=(1/8+o(1))n^3$. For an arbitrary sublist of distinct triangles let $m$ count the occurrences of each tip $(a,b,c)$ in that sublist. All exceptions below have size $o(n^3)$ in **original units**, uniformly over the sublist. The choice precedes the fresh test row.

Consider a fixed elementary abelian group of order $q\ge2$ and three asymptotically uniform type maps on $X,Y,Z$ into this group. Write $[x]$ for a type. Assume $[x]+[y]+[z]=0$ on all but $o(n^2)$ edges. Let $\chi$ be a nonconstant zero-one function on the group with trivial translation stabilizer. Use ranks $r,L$ with $r\sqrt n=O(L)$. We require the following only on the indicated type rectangles, in full denominators.

* On $X_u\times Y_v$ with $\chi(u+v)=1$, $f$ admits rank-$r$ approximation with vanishing normalized squared error. Likewise for $h$ on $Y_v\times Z_w$ with $\chi(v+w)=1$.
* On $X_u\times Z_w$ with $\chi(u+w)=0$ the zero-padded restriction of $g$ has $B(L)=o(1)$, where $B(L)$ sums the first $\lceil L\rceil$ squared singular values after division by $n$.

At any fixed $C,\eta>0$ and any $\epsilon_n\downarrow0$ the following implications hold off the exceptional sets, where $Q_\omega=(2/n)\sum_{p\in A_b}g(p,c)g(a,P_b p)$:
$$
 \begin{split}
  m\le C L/r &\quad\Longrightarrow\quad [i]=[b]=0,\\
  \eta rn/L\le m,\quad Q_\omega\le\epsilon_n
                    &\quad\Longrightarrow\quad [a]=[b]=0 .
 \end{split}                                                       \tag{2}
$$
The second conclusion also holds on $\eta rn/L\le m\le CL$ without a score cutoff if $[s]=[b]$. For different label types see §4.

Thus the original fractions in each event on the left of (2) are at most $q^{-2}+o(1)$. Their intersection has at most $q^{-3}+o(1)$ of the original law. Taking $\eta$ sufficiently small relative to $C$ so that $\eta rn/L\le CL/r$, we obtain
$$
    \boxed{\quad M_0^{-1}\#\{\text{survivors with }m>CL/r,\ Q_\omega>\epsilon_n\}
          \ \ge\ 1-\delta-2/q^2+1/q^3-o(1).\quad}               \tag{3}
$$
after any deletion of at most $\delta M_0$ occurrences. For $q=2$ and quarter deletion this gives at least $3/8$ in lower limit above every fixed multiple of $L/r$ with score above a decreasing threshold. Equivalently, for any strictly smaller fraction a sufficiently small fixed positive score threshold suffices by diagonal extraction. This is conditional on the specified type and spectral hypotheses.

## 2. Probe types and the law on a strip

Write $A=[a], B=[b], S=[s], D=[i]=A+B+S$. Then $[c]=A+B$, $[t]=A+S$. These equalities hold outside $o(n^3)$ triangles by the edge loads. Each triple $(A,B,S)$ has $(q^{-3}+o(1))M_0$ occurrences. Indeed the free inner coordinates are $(i,s,t)$, subject to $F(i,s)G(i,t)H(s,t)=1$. They determine (1) outside $o(n^3)$ exceptions from repetitions and angle failures. The three factors on $X_D\times Y_S\times Z_{A+S}$ have product mean $1/8+o(1)$ on that box by telescoping one cut at a time with the third coordinate fixed. The map between type triples is bijective. The events $D=B=0$ and $A=B=0$ thus each have mass $q^{-2}+o(1)$ and their union has mass $2/q^2-1/q^3+o(1)$. The use of the union for (3) does not subtract an overlap of deleted lists.

Take any positive-density selection at fixed $(A,B,S)$, after $m$ has been fixed. Restrict probes $p\in A_b$ to one row class $P$, and put $z=P_b p$. We can retain only $[z]=P+B$ since a failed probe edge has at most $n^2$ lifts. Write
$$
 I=F(p,s),\quad J=H(s,z),\quad f_s=2I-1,\quad h_s=2J-1,
 \quad X=\sigma g(p,t),\quad W=g(p,c)g(a,z).
$$
Use $\int$ for the sum on this selection and strip divided by $n^4$. On almost all probes with $I=1,X=1$ or $J=1,X=-1$ we have $W=1$ by [centre split (3)](../centre-split.md). Thus the sign
$$
          W_0=(f_s+h_s)/2+X(f_s-h_s)/2
$$
satisfies $W\ge W_0$ apart from $o(n^4)$ errors.

On every strip $\int W_0=o(1)$. Indeed at fixed $b,s$ the distinct $t$ in the selection and the probe rows give separate axes for the cut of $g$ against any bounded test of $p,b,s$. In particular half of every specified $I,J$ pattern has either value of $X$ up to vanishing full error. The $I$ marginal is balanced by the cut of $F$ at each $b$ over all $s$ on $A_b\cap X_P$. The $J$ marginal uses the cut of $H$ on its image by $P_b$. Each $b,s$ has at most $n$ lifts. This proves the integral assertion, including on arbitrary further selections. In particular every strip score is nonnegative in mean deficit with the original denominator.

Each of the four $I,J$ patterns has positive lower mass on the selection. This is the general mask argument of [outer residuals §2 (3)](outer-residuals.md) with the mask $1_{X_P}$, independent of the tested column. Explicitly apply [moving glue §§1,3](moving-glue.md) on $(p,b)\mapsto P_b p$ with the masks $[p]=P,\ F(p,s)=i_0$ and a positive level of the selected count at $b,s$ divided by $n$. The pretest mass is positive by the two cuts of $F$, and both outcomes of $H(s,P_b p)$ have positive mass. These assertions are uniform along any contrary positive-density subsequence.

Consequently, if $\int W=o(1)$ then $W=W_0$ off a negligible set in the strip. The same holds on every strip if the full selected score has vanishing mean positive part, by summing the nonnegative errors. In either case
$$
 \int f_sW,\quad \int h_sW,\quad
                   \int f_s XW,\quad -\int h_s XW                \tag{4}
$$
all have positive lower limits. The first two equal the mass of $I=J$ up to $o(1)$, and the last two the mass of $I\ne J$, by removing the linear terms in $X$ at fixed $b,s$.

## 3. Two ways to choose the strip

Put $u=P+S$. The status of the four rectangles used by the tests is
$$
 \begin{array}{c|c|c|c}
 f(p,s)& h(s,z)& g(p,c),g(a,z)& g(p,t)\\ \hline
 \chi(u)&\chi(u+B)&\chi(u+D)&\chi(u+A)
 \end{array}                                                       \tag{5}
$$
where one in the first two columns denotes availability of a rank approximation, and zero in the last two denotes vanishing leading energy. We only need a rank approximation on one of the first two columns at a time.

For $\chi(u+D)=0$, on $m\le CL$ we have $\int W=o(1)$. On $m\le CL/r$, also $\int f_s W=o(1)$ if $\chi(u)=1$, or $\int h_sW=o(1)$ if $\chi(u+B)=1$. To check these comparisons, fix $a,b$ and use the selected columns $s$. They determine $t,c$, with at most the specified multiplicity bound $U$ repetitions of $c$. Replace the multiplier $1,f_s$ or $h_s$ by a matrix of rank $k=1$ or $r$, respectively. For $h_s$ use the injection $p\mapsto P_b p$ on the retained rows. Each error entry has at most $n^2$ lifts by choosing $a,b$, so the integrated replacement error tends to zero. Multiply also by $g(a,P_b p)$ on the row axis. Test against the repeated columns of $g(p,c)$ on the prescribed rectangle. Its leading part through $L$ costs $o(1)$ in mean by Cauchy, since the key $b,s,c$ recovers the triangle and the multiplier has bounded normalized second moment. For the residual, at each $a,b$ the normalized operator norm is at most $\sqrt U\lambda_{L+1}$ with $\lambda$ for this restricted matrix. The rank estimate costs $O(\sqrt{kU}\lambda_{L+1})=o(1)$ as $kU=O(L)$, using a bounded average Frobenius norm. This is the two heads (7) comparison with the strip retained.

Thus on a positive sublist with $m\le CL/r$ no $u$ can have
$$
        \chi(u+D)=0,\qquad \max(\chi(u),\chi(u+B))=1.
$$
Otherwise we contradict the first two comparisons in (4). All translates have the same size, so the two supports on the right would both equal the support of $\chi(\cdot+D)$. The trivial stabilizer gives $D=B=0$.

For $\chi(u+A)=0$ and $m\ge\eta rn/L$, either available adjacent approximation gives
$$
               \int f_s XW=o(1)\quad\text{or}\quad
               \int h_s XW=o(1),                                  \tag{6}
$$
respectively. At fixed $a,b$ there are at most $L/(\eta r)$ different $c$, since the original sublist before this selection contains all $m$ columns for each tip at $a,b$. Thus the matrix $W$ times the approximating multiplier has rank at most $L/\eta$. Use the restricted $g(p,t)$ with $t=P_s a$ injective. The singular-value bound costs $o(1)$ after averaging. The argument also permits the constant multiplier one.

For $m\le CL$ we need $\int W=o(1)$ on this same strip to invoke (4). This requires **$\chi(u+D)=0$ as well**, unless the score is independently small. Accordingly the small-score implication in §1 follows at once from (4) and (6), by the same equal-support argument with $A$ in place of $D$. The interval implication requires the additional common zero condition below.

## 4. A common zero and a positive score on specified strips

With $Z_0=\{u:\chi(u)=0\}$, let $\mathcal B$ be the set of triples $(A,B,S)$ with
$$
  (Z_0+D)\cap(Z_0+A)
                   \not\subseteq Z_0\cap(Z_0+B),\qquad D=A+B+S. \tag{7}
$$
For such a triple there is one $u$ with both zero tags and at least one adjacent approximation. Thus (4) and (6) exclude a positive sublist in $[\eta rn/L,CL]$ of this type. In particular if $B=S$, then $D=A$ and (7) holds unless $A=B=0$, since the three translated zero sets are equicardinal with trivial stabilizer. Also
$$
              \mathcal B\subseteq\{(A,B,S):(D,B)\ne(0,0)\}.
$$
Indeed when $D=B=0$ the left intersection is already contained in $Z_0$. Thus the first line of (2) excludes all lower multiplicities through $CL/r$ on $\mathcal B$. Choosing $\eta$ as in §1 yields
$$
 \frac1{M_0}\#\{\text{survivors with }m>CL,\ Q_\omega>\epsilon_n\}
      \ge \frac{|\mathcal B|}{q^3}-\delta-o(1)
      \ge \frac1q-\frac1{q^3}-\delta-o(1).                       \tag{8}
$$
Here $A=B=0$ is also impossible in $\mathcal B$, so the score assertion follows from the second line of (2). For $q=2$ and quarter deletion (8) gives $1/8$ in lower limit at the larger scale. A singleton $Z_0$ makes (7) impossible when $B\ne S$. This shows exactly where the method of (8) loses a factor in the multiplicity threshold compared with (3), without furnishing any host example.

More precisely on $m\ge\eta rn/L$ with $\chi(u+A)=0$, one has on that strip, up to negligible probe mass,
$$
  \chi(u)=1,\ I=1\ \Longrightarrow\ W=1,\qquad
  \chi(u+B)=1,\ J=1\ \Longrightarrow\ W=1.                      \tag{9}
$$
Indeed in the first case (6) and its constant-multiplier version give $\int I X W=o(1)$. Since $\int I X=o(1)$ as well, the negative $W$ masses on $I=1$ are equal for the two values of $X$ up to vanishing errors. One is negligible by the vanishing sign. For the other implication use $J$ and the opposite value of $X$ in the baseline.

Put $d_{bs}^P=(2q/n)\sum_{p\in X_P\cap A_b} f_s h_s$ and $Q_\omega^P=(2q/n)\sum_{p\in X_P\cap A_b}W$. We deduce in mean positive deficit on the indicated range
$$
              Q_\omega^P\ \ge\
                \frac{\chi(u)+\chi(u+B)}4 (1-d_{bs}^P)-o(1).
                                                                    \tag{10}
$$
Indeed the $10$ and $01$ probe masses in these strip units each equal $(1-d_{bs}^P)/4+o(1)$ in mean by the marginal cuts. Each available implication in (9) pays for one of these two masses, since it forces $W-W_0=2$ on the half with the opposite value of $X$. All sums can be tested on a further sublist before the argument, giving the asserted mean deficit. On every positive sublist $1-d_{bs}^P$ has positive lower mean by moving glue. This gives another proof of the high-multiplicity, small-score implication and records the score obtained separately on each strip.

## 5. Application at equality

In [saturation blocks §§6–7](saturation-blocks.md) translate the row, label and symbol types by $u_0,v_0,w_0$ respectively. The types still sum to zero. Use $\chi(x)=a_*(x+v_0)$. Equations (10) and (12) of that note give the required masks. Use **the original prescribed rank** $r$ for the adjacent approximations, and put $L=J_*$ after its trimming. Indeed the adjacent projections at the working rank $k$ differ from those at $r$ in vanishing normalized squared norm since $k\ge r$ and $w_k-w_r=o(1)$. The restricted rank approximation follows from the binary rounding. At $J_*$ the outer head vanishes in squared mean on every zero rectangle, and $J_*\lambda_{J_*+1}^2=o(1)$ bounds the contribution of the tail to $B(L)$ there. Thus §1 applies, with $L/r\ge A_n\sqrt n$ for the diverging multiplier $A_n$ of that note.

The resulting inequalities apply to **new arbitrary deletions** in the same hosts. The witness to equality fixes the types and $L$ before those deletions, and the new multiplicities may be completely different. In particular after quarter deletion at least $3/8$ in lower limit of original occurrences have $m>C A_n\sqrt n$ and $Q_\omega>\epsilon_n$ for every fixed $C$ and every $\epsilon_n\downarrow0$, since (3) is weakest at $q=2$. This supplies a scored power bound in the interior saturation case only. The deletion itself need not preserve any small-score list. We have not excluded these hosts.


## 6. A numerical score from different adjacent blocks

Assume in addition that the restricted $f,h$ matrices on their zero rectangles have $B(r)=o(1)$. This holds in §5. The common separated rank $k\ge r$ there has negligible head on those rectangles and the tail contributes at most $r\lambda_{k+1}^2=o(1)$.

For fixed $B,S,P$, the following formulas hold in absolute pair mean over $b,s$ of the indicated types:
$$
 \begin{split}
 d_{bs}^P&=-d_{sb}^P+o(1)=d_{bs}^{P+B+S}+o(1),\\
 d_{bs}^P&=o(1)\quad\text{unless }\chi\text{ is constant on }
                      \{P,P+B,P+S,P+B+S\}.                        \tag{11}
 \end{split}
$$
In the first formula the two mixed masses on $A_b\cap X_P$ each have strip measure $(1-d_{bs}^P)/4+o(1)$, and the $11$ mass is $(1+d_{bs}^P)/4+o(1)$. At rows common to $b,s$ the angular flip at the row makes $H(s,P_b p)$ and $H(b,P_s p)$ complementary. Thus $11$ for $b,s$ has the mass of $10$ for $s,b$. For the other equality use the injection $p\mapsto T_b P_s p$ from $10$ to $01$ of [switched heads §2](switched-heads.md). Its inverse is $T_s P_b$ off a negligible set. Its target strip is $P+B+S$, with the edge exceptions costing $o(n^3)$ over $p,b,s$.

If $\chi(P+S)\ne\chi(P+B+S)$, fix $b$ and pair $f(p,s)$ with $h(s,P_b p)$ on the strip and $s\in Y_S$, allowing arbitrary column signs depending on $b,s$. Restrict to $[P_b p]=P+B$. One factor has a rank-$r$ approximation, the other has vanishing leading energy through $r$. Restriction, the partial permutation and the column signs preserve these estimates. This proves vanishing in absolute pair mean. Transposing the order, changing the strip and doing both give the other three sides of the square in (11). The proof includes repeated corners.

Call this square nonconstant when its four values are not all equal. Since $Q_\omega=q^{-1}\sum_P Q_\omega^P$, (10) gives, on $m\ge\eta rn/L$, in mean positive deficit,
$$
 Q_\omega\ \ge\ \frac{1}{4q}
      \sum_{\substack{P:\ \chi(P+S+A)=0\\
                       \text{square nonconstant}}}
          \big(\chi(P+S)+\chi(P+S+B)\big)-o(1).                   \tag{12}
$$
Every pair error has at most $n$ lifts. For $q=2$ and $B\ne0$, one strip contributes one to the sum, for every $A,S$. By (2) these types have $m>CL/r$ off negligible surviving mass. Hence after quarter deletion, for every fixed $\epsilon>0$ the lower limit in original units at
$$
                   m>CL/r,\qquad Q_\omega>1/8-\epsilon            \tag{13}
$$
is at least $1/4$. The $3/8$ from (3) uses a different threshold.

## 7. A child with both counts small

In the saturation setting of §5, suppose $\chi(0)=0$. For any $A$ with $\chi(A)=1$ consider $B=S=0$. The partite block on $X_A,Y_0,Z_A$ has the outer sign flat through $L$ and both adjacent signs approximable at rank $r$. Its unsigned reversal count is $o(1)$ by [head upgrade §1](head-upgrade.md), with the padding and error justification of [saturation blocks §§5,7](saturation-blocks.md). Thus by [centre split (1)](../centre-split.md) the **full child** triangle mean of its score is at least $1/3-o(1)$. The child score agrees with $Q_\omega^A$ in mean absolute error on these original triangles. Indeed apart from $o(n^3)$ exceptions the triangle lists coincide, and changing a shadow entry costs at most $n^2$ probes. The child normalization is $2/(n/q+o(n))$. Typical child scores are at most $1+o(1)$ in mean excess by the matching sizes.

Consequently at least $1/9-o(1)$ of this original type has child score above $1/4$, since $1/3=1/4+(1-1/4)/9$. The other strips contribute at worst vanishing mean deficit. For every fixed $\epsilon>0$ these occurrences have $Q_\omega>1/(4q)-\epsilon$ apart from negligible errors. Their surviving multiplicities exceed $CL$ off negligible surviving mass by (7) and the two exclusions leading to (8). This counts the score before deletion and checks the multiplicity after deletion.

In particular for $q=2$ and $\chi(0)=0$ the type $A=1,B=S=0$ contributes an extra $1/72$ before subtracting deletions, disjoint from the $B=1$ types in §6. The lower limit in (13) after arbitrary quarter deletion improves to $19/72$. Also the two types with $B=S=1$ already contribute $1/4$ at the larger scale before deletion, so the lower limit at $m>CL,\ Q_\omega>1/8-\epsilon$ is at least $1/72$. No proportionality of deletions across types or inside a tip is assumed.


## 8. Full agreement across two complementary blocks

At interior saturation, use the trimming of [saturation blocks §7](saturation-blocks.md) and pass to a subsequence with $rL=\Omega(n)$. Then (13) there forces $\chi$ to have its only zero at $0$. Fix any $v\ne0$. For $B=S=v$, $A\in\{0,v\}$ and $P=A+v$ we have
$$
      W=1\quad\text{off }o(n^4)\text{ probes},\qquad
                 Q_\omega\ge 1/q-o(1)                             \tag{14}
$$
in mean positive deficit. These assertions are on the full law, hence absolute errors pass to arbitrary sublists.

Indeed the small-score list witnessing saturation has at most $n^3/T$ distinct tips if $T$ is its minimum **surviving** multiplicity. For each of its tips count all the survivors at that tip, regardless of which were selected. As $L\ge A_n rn/T$ with $A_n\to\infty$, [central residuals (1)](central-residuals.md) supplies a simultaneous full approximation of $f,h$ at $j=\lceil\sqrt{A_n}\, n/T\rceil=o(L/r)$. This uses the witness only once.

Now work on the original triangles of the two indicated types. By (7) and the proof of (8) we may assume $m>L$ in their own full law up to negligible exceptions. In the indicated strip both outer tags are zero. Since $jn/L=o(n/r)=o(L)$, the high test (6) works with **both** multipliers at rank $j$. Thus $W=1$ on $I=1$ or $J=1$ up to negligible errors. At least one of the adjacent signs is flat through $r$, since their tags are $\chi(A),\chi(A+v)$. At fixed $a,b$, the matrix of $W$ on the tested rows and columns has rank at most $n/L=O(r)$. Pair it against the flat adjacent sign (pulled back by $P_b$ for $h$). This gives $\int f_sW=o(1)$ or $\int h_sW=o(1)$, respectively. The unweighted sign mean vanishes as well. Wherever $W=-1$ this adjacent sign is negative up to negligible errors, so subtraction gives twice the negative mass. This proves (14) using nonnegative mean deficits for all other strips.

For $A=0$ the two real edges at $b$ exchange $X_0$ with $Z_v$ and $X_v$ with $Z_0$. Thus the comparison in (14) involves $g$ on $X_v\times Z_v$ and $X_0\times Z_0$, even though the three edges of the triangle are internal to $X_0,Y_v,Z_v$. The opposite order is essential. No global permutation extension is asserted.


## 9. Both orders and the other binary table

There is a numerical improvement also in the case $q=2,\ \chi(0)=1$. Consider the original triangles of type $A=1,B=S=0$. Strip $P=0$ has both outer tags zero and both adjacent tags one. All but negligible original mass of this type has $m_{\rm full}>CL$ by (7) and the two exclusions leading to (8). Thus in original type mean positive deficit,
$$
                        Q_\omega\ge (1-d_{bs}^0)/4-o(1)            \tag{15}
$$
by (10). The relative density of the pair $b,s$ under this type, against uniform $Y_0^2$, is $1+d_{bs}^1+o_{L^1}(1)$. Indeed count the $11$ entries on the matching at $b$ with inner row $i\in X_1$, using the two marginals of §2. Each yields the triangle except for $o(n^3)$ total flip, type and repetition errors. The normalization is $n/(8q)$ per pair for this type.

Apply [prism errors (1)](prism-errors.md) to the child $X_1,Y_0,Z_1$ with its full label set. This uses only the subcubic count and gives $\mathbb E_{Y_0^2}|d^1_{bs}|\le6/7+o(1)$. Padding and the $o(n^2)$ shadow errors change this mean by $o(1)$. For each unordered pair keep the order of smaller $d^0$, which is nonpositive up to vanishing mean excess by (11). Its type mass relative to both uniform orders together is at least $(1-|d^1|)/2$ up to vanishing mean deficit. In total this retains at least $1/14-o(1)$ of this type with $Q_\omega\ge1/4-o(1)$ in mean deficit. The bias used for choosing the order and the bias used for its mass are on **different** blocks.

As in §7 the surviving multiplicity test holds for every new deletion, and these scores were counted before that deletion. Thus for **either** binary table, for all fixed $C,\epsilon>0$ the lower limits after quarter deletion, in original units, satisfy
$$
 \begin{split}
 \Pr_{\rm orig}(\text{survives},\ m>CL/r,\ Q_\omega>1/8-\epsilon)
                     &\ \ge\ 29/112-o(1),\\
 \Pr_{\rm orig}(\text{survives},\ m>CL,\ Q_\omega>1/8-\epsilon)
                     &\ \ge\ 1/112-o(1).
 \end{split}                                                       \tag{16}
$$
For $\chi(0)=0$ keep the stronger $19/72,1/72$ from §7. Here (16) is shorthand for the corresponding inequalities on the sequences with vanishing errors. The assumptions are those of §5, including the witness of interior saturation. [Opposite charts §3](opposite-charts.md) excludes the scale considered in §8 and strengthens the restrictions on such a witness.


## 10. Finite checks

[DATA] [Checks](check_typed_probes.py) verify 94,736 type triples and 5,450 ordered mixed choices on 194 reduced masks in groups of orders 2, 4 and 8. This includes the support implications, common-zero condition, four sides of (11) and the minimum in (8). There were 234 balanced sign tests, 1,089 ordered charges for §9, and 1,605 pairs of numerical rank inequalities on 114 boards, including 975 with repeated outer symbols. The finite calculations do not assert the existence of a half host with a vanishing centre count or the limiting bounds.

