# Entropy cost of addressing on two different axes

[PROOF, provisional hand proof] The [shared vector construction](ramsey/shared-vectors.md) of the parallel Ramsey thread gets within an iterated logarithm of the general lower bound in [letter pages](letter-pages.md). It is tempting to replace its long lists of field tags by one scalar with a coefficient depending on the base vertex. There is a sharp order obstruction to this whole approach, even allowing **arbitrary Latin tables** for the tags. The two axes in the obstruction are essential.

## 1. Statement

Use an additive finite abelian base of order $m$ with the three indices adding to zero. A family assigns the roles $B,P,W$ to the three parts. In the family, each part has a tag on a finite alphabet of the same size $N$. Use any Latin rules
$$
                      s=\Sigma_i(r,t)
$$
for the respective tags of $B,P,W$. Only the base index $i$ of $B$ enters the rule. Put $R_{i,s}(t)=r$ for the solution. Let $g_i$ on the $B$ tag alphabet take values in a common finite set. The test on the $P$ tag alphabet at query $(h,t)$ is
$$
                      C_{h,t}(r)=g_h(\Sigma_h(r,t)).
$$
The query law is independent uniform $h,t$.

In the full tag table, sample two pages on the same axis by a uniform three-letter key and two independent uniform starts. A page is the rectangle of four entries with its three consecutive outputs fixed to the key. It has a unique closing output given a start. Define
* $a$ as the probability of equal $g_h$ on the two $B$ outputs, which have the same base index $h$.
* $p$ as the probability of different $C_{h,t}$ on the two $P$ outputs, with a fresh query.

All choices in these two definitions use the full uncoloured laws. The following conclusion is for $a,p$ sufficiently small. Suppose an actual joint subprobability $\pi$ on two endpoints on part $P$ has mass at least $c>0$, its first marginal is dominated by uniform and its joint tag projection is dominated by the full two-page law on $P$. The physical part has size $n$ and uniform tag marginal. Then
$$
         \log\left(2+n^2\sum_{x,x'}\pi(x,x')^2\right)
                   \gg_c \frac{\log(1/a)}{p}.                    \tag{1}
$$
In particular the tag space itself satisfies $\log N\gg\log(1/a)/p$. We will give finite parameters for (1) including the case $p=0$.

For the three-family tables defined in §4, with balanced readings in a common alphabet of size $q\ge4096$, put $S=\max(S_0(B),S_0(P))$ for either colour. Then
$$
      \boxed{\quad S\gg \frac{\log(2+\log(2+K))}{\log(2+K)} .\quad}  \tag{2}
$$
Here $K$ is the ordinary ordered cube count of the **colour** divided by $n^4$. Thus the order in shared vectors is optimal in this model already on two specified axes, choosing the family with the desired roles. The direct proof below uses the designated index assumption. Section 7 removes it using the general partial-table inequality. The result is specific to the address model.

## 2. Interchanging the two page samplings

Write the indices of a $B$ rectangle, with $P$ as the rows and $W$ as the columns, as
$$
                   \begin{pmatrix} i & h\\ j & k\end{pmatrix},
      \qquad j=i+d,\qquad k=h+d.
$$
Here $i,d,h$ are independent uniform base elements. Independently sample uniform key tags $s_1,s_2,s_3$ at $i,j,k$, and two independent uniform first $W$ tags $u,u'$. Define
$$
 \begin{array}{lll}
 r_1=R_{i,s_1}(u),& r_2=R_{j,s_2}(u),& v=R_{k,s_3}^{-1}(r_2),\\
 r'_1=R_{i,s_1}(u'),& r'_2=R_{j,s_2}(u'),& v'=R_{k,s_3}^{-1}(r'_2).
 \end{array}
$$
The two closing tags are $s_4=\Sigma_h(r_1,v)$ and $s'_4=\Sigma_h(r'_1,v')$. This is precisely the $B$ experiment for $a$ after forgetting start indices. Now put
$$
                     X=R_{h,s_4}(v'),\qquad Y=r'_1.               \tag{3}
$$
Three features hold at once.

1. The pair $(X,Y)$ has the two-output tag law on $P$. The $P$ key has tags $r_1,r_2,r'_2$. To see this, condition on the base variables. The variables
$$
                 r_1,\ r_2,\ r'_2,\ u,\ v
$$
are independent uniform by a change of variables from $s_1,s_2,s_3,u,u'$. Indeed reconstruct $s_1,s_2$ from $u$, then $s_3$ from $v$, then $u'$ from $s_2,r'_2$. Start the two $P$ pages at $W$ tags $u,v$. The two pairs of $B$ indices along the paths are $(i,j)$ and $(h,k)$. Their first indices are independent uniform given the common difference $d$. This is exactly the law obtained by using independent uniform start indices in two $P$ pages. With the convention that the first two $P$ key indices are $b,b'$, $d=b-b'$. The third key index is resampled independently. It has no effect on the tags, since along each of these pages the two $B$ indices already specify all four tag rules. In particular we are asserting the joint law of the tags only.
2. The variable $X$ is uniform independent of $(h,v')$. Indeed $s_1$ is fresh given the other original variables, making $r_1$, then $s_4$, then $X$ uniform. Also $v'$ is uniform given all base indices.
3. At the query $(h,v')$ the answer on $X$ is $g_h(s_4)$. Freeze everything in the original experiment except $u$, including $u'$. This fixes $Y$ and the query. The mean collision probability of the conditional answer law on $X$ equals $a$, by resampling $u$ independently at the fixed $B$ key. In particular the concentration of this law against a list of size $b$ specified before $u$ is drawn is at most $\sqrt{ba}$ on average.

The third property preserves the full number of possible answers, which is lost on replacing the query by a single bit. The first property would fail in this proof if the third $P$ index were needed for the tag rules.

## 3. Small answer classes

Take a library of $l$ independent queries. After $j$ queries let $w$ be the word seen at a uniform tag. For a fresh query call its realized answer large if its frequency within that word class is greater than $\sqrt a$. The large-answer list has size at most $1/\sqrt a$.

Use (3) for the fresh query and take the previous queries independently. The probability of a large answer on $X$ is at most
$$
                             jp+a^{1/4}.                          \tag{4}
$$
Indeed the previous words at $X,Y$ differ with probability at most $jp$ by property 1. Use the list at $Y$ and apply property 3. Property 2 gives the required independent-query law for a uniform tag. Thus except on probability $lp+2a^{1/4}$, a uniform physical input belongs after $l$ queries to a class of relative size at most $a^{l/4}$. This follows by Markov on the number of large answers since every other answer reduces the current class by a factor at most $\sqrt a$.

In $\pi$ the first input has at most this exceptional mass after averaging over libraries. The cost of unequal words is at most $lp$. Some library therefore retains mass at least $(c-2lp-2a^{1/4})_+$ on equal words of frequency at most $a^{l/4}$. There are at most $n^2 a^{l/4}$ such ordered pairs. Cauchy gives
$$
     n^2\sum\pi^2\ \ge\ (c-2lp-2a^{1/4})_+^2\,a^{-l/4}.            \tag{5}
$$
Take $l=\lfloor c/(8p)\rfloor$ at small $a,p$, or arbitrary $l$ if $p=0$. The latter case is impossible for $2a^{1/4}<c$. Applying the word-class estimate to the uniform alphabet itself gives the size assertion since a nonempty class has frequency at least $1/N$.

## 4. The coloured tables

Use three independent tag coordinates as in §1, one family for each choice of $B$. Each family can have its own finite tag alphabet and arbitrary Latin rules. Give each $g_i$ a uniform output on the additive group $E=\mathbb F_2^k$ of order $q$ at a uniform input. Give each vertex one independent clock in $E$ and three independent binary vectors in $\mathbb F_2^E$, one per family. Clocks add to zero across an entry. In the family with roles $B,P,W$, write $c,v,w$ for the vectors and $h_P$ for the clock on $P$. The rule and the colour contribution are
$$
          I=g_i(s)+h_P,\qquad w=v+c+e_I,\qquad b_U=v_I .         \tag{6}
$$
The colour is the sum modulo two of the three contributions. The rules first solve all indices, clocks and tags, then each binary vector. The resulting table is Latin. Given one vertex the family in which it is $B$ gives a fair bit on completing with a uniform second vertex, even given the scalar data, so each colour is regular of density half. This contains the construction of [shared vectors §2](ramsey/shared-vectors.md) by taking a vector of tags on the $m$ positions of each family and $g_i$ its projection to position $i$.

Fix a shifted part $U$. In the full two-page experiment with key on $U$, let $A$ be equality of the own readings $g_i$ on the two outputs in the family with $B=U$. Make a fresh actual entry through the first output in the full table and test both crosses with the second output. For either family in which $U$ is passive, let $D$ indicate a change of the predicted reading $g_i$ when recomputing $B$ from the two passive vertices with $U$ changed. In particular at $U=P$ this is exactly the event for $p$ in §1. Indeed the index of the fresh $B$ and the tag of the fresh $W$ are uniform independent of each other and the old pages, by Latin uniqueness within each base cell. For either colour and either passive family we claim
$$
 S_0(U)\ge 2^{-18}\Pr(A),\qquad
 S_0(U)\ge 2^{-11}\big((1-28/q)\Pr(D)-48/q\big)_+ .             \tag{7}
$$
These are statements for the raw nine-slot test including repeats. Its mass is the probability that the eight page entries, the fresh actual entry and both crossed pairs all read the chosen colour. Pair colours here are given by completion in the full table.

## 5. Retaining colours

First expose all base indices, tags and clocks, calling these the scalar data. Conditional on them, every binary equation is vector addition with fixed translation. The two outputs on $U$ have the same base index and clock. Their vectors in each family differ only at the at most eight addresses used in its pages, by adding the four equations around each rectangle.

Call the data good if the eight old addresses in the own family are all distinct, and in each family the original and possibly changed fresh addresses avoid its eight old addresses. Equality between the two fresh addresses is allowed.

* In the own family each single page has four distinct addresses except on probability $6/q$. Indeed at fixed indices the tags at any two corners of a single uncoloured rectangle are independent uniform. To see this, one can take the four passive vertices independently with uniform tags by inverting the path from the three iid key tags and a uniform start tag. Any two corners share at most one passive vertex. The clock shifts are independent of tags. Between the two pages the probability of any address collision is at most $16/q$ even given the tags and key clocks, because the two uniform start clocks translate the two lists independently.
* In the own family each fresh address is uniform over the fresh passive clock given the old data and fresh indices. In a passive family with $U=W$ use the same fresh $P$ clock. With $U=P$ use the fresh uniform $W$ tag and balance of $g_i$ in that family. Thus failure of avoidance costs at most $48/q$ given the old data and fresh indices. Conditioning on $D$ could bias the fresh addresses, so the second bound in (7) pays an additive error.

Here is the good-event accounting. On $A$ the loss from the two single-page failures is at most $12/q$, but this alone need not be small compared with $\Pr(A)$. Condition on the key, bucket the two iid starts by the own reading and discard starts whose single page fails. By Cauchy the mass of equal readings on two remaining starts is at least $(1-6/q)^2/q$ after averaging. Use the maximum of this bound and $\Pr(A)-12/q$, which is at least $\Pr(A)/26$ for $q\ge4096$. Inter-page collisions and fresh avoidance cost at most $64\Pr(A)/q$ by the conditional bounds above, because $A$ involves only old tags and indices. This leaves at least $\Pr(A)/64$. On $D$ the own-family old distinctness bound is independent of the passive tags at fixed indices. Pay the full unconditional $48/q$ for fresh avoidance. This proves the claimed scalar masses for (7).

For good data, the eight old colours are independent fair bits. In the own family their addresses are distinct and each $v_I$ uses a nonconstant affine function of the free bits at that coordinate. The three key vectors and the two start vectors are independent uniform. The remaining vectors are solved by addition with translations, and the same independence of free bits across coordinates holds in every family. Consequently conditioning on all eight colours leaves every fresh address used here unexposed.

Compare the two new crosses to the actual colour. In the own family, if $A$ holds, both contributions equal the original. Otherwise the two crossed contributions are opposite, with either one a fresh fair bit independent of the original bit. Indeed at the second address $I'$ they are $v_{I'}$ and $1+w_{I'}+c'_{I'}$. Their sum is $1+1_{\{I=I'\}}$ because $c,c'$ agree there. The fresh actual contribution $v_I$ is fair by the free passive vector. In each passive family the cross retaining $B$ has the original bit, by equality of the vectors of the two outputs off old addresses. The other cross has the same bit if its address is unchanged. If changed, its difference from the original is an independent fair bit. For $U=P$ the two coordinates of $v$ here are independent fair bits of the first output, since its vector is the sum of the three independent key vectors and a fixed translation. For $U=W$ use the fresh vector on $P$. These differences are independent across families.

On $A$ or a passive change, both total cross differences can therefore be zero with probability at least $1/4$. For $A$ ask that all passive differences vanish. Otherwise a nonempty collection of fair one-coordinate toggles can cancel the uniformly oriented opposite pair with probability at least $1/4$. Requiring the actual colour also costs a factor two by its own fresh bit. Together with the eight old colours this gives (7).

## 6. Consequence

For the selected family $a\ge 1/q$ by Cauchy within each $B$ key. Hence (7) gives $a+p\ll S$ on the two specified parts, absorbing the additive $1/q$. Apply (5) with $\pi$ the actual raw endpoint pair law on $P$ for the chosen colour. Its mass is at least $2^{-8}$ by the rectangle lower bound and Cauchy. It is dominated by the full law, with uniform single marginals in that full law. We have $n^2\sum\pi^2=r_P\le K$ by [letter pages (7)](letter-pages.md). Consequently
$$
                   \log(2+r_P)\gg \frac{\log(1/S)}{S}
$$
for small $S$. To invert, write $L=\log(2+r_P)$. If $S\ge L^{-1/2}$ the claimed scale follows directly for large $L$. Otherwise $\log(1/S)\ge(\log L)/2$. This gives (2) even with $r_P$ in place of $K$ up to absolute constants. Ignored full factors do not alter the scalar calculation or the dominance used in (5).

For a scalar tag $N=q$ the alphabet conclusion of (1) precludes $a,p=O(1/q)$. With a single invertible field multiplier per index and $g_i$ the identity there is a direct identity. Take $\Sigma_i(r,t)=r+\alpha_i t$ in characteristic two. Put $T_i^d=\alpha_i/\alpha_{i+d}$. Then
$$
   a=1/q+(1-1/q)\Pr(T_i^d=T_h^d),\qquad
   p=(1-1/q)\Pr(T_i^d\ne T_h^d)=1-a.
$$
Indeed in the $B$ page the coefficient of $u$ in the closing tag is $\alpha_i+\alpha_h\alpha_j/\alpha_k$. In the $P$ reading the first closing tag is $r_1+T_i^d(r_2+r'_2)$ and the other uses $h$ in place of $i$. Cancellation at one fixed start index leaves the variation across the two start indices.

## 7. A single arbitrary Latin input, including dependent coordinates

The conclusion (2) also holds for the following more general construction. Start with **any full Latin table** on three parts. Give each part $U$ its own balanced reading $g_U$ in $E$. Use a single additive clock and the three vectors per vertex, with precisely (6) in family $U$ using $g_U$ on the actual $U$ input in place of $g_i(s)$. No clock or vector is included in this initial table. The other coordinates of the three letters can be dependent in any manner consistent with the Latin property. In particular this covers arbitrary full tag fillings varying across arbitrary base cells. Use $B,P,W$ to denote the three roles for a selected family.

For a shift on any $U$ let $a_U$ be the equal-reading probability on its two full page outputs. Let $p_{U,V}$, for $V\ne U$, be the probability that the $V$ reading changes upon completing the two $U$ outputs against the same independent uniform vertex of the third part in the initial table. Then
$$
      2^{-18} a_U\le S_0(U)\le a_U+\sum_{V\ne U}p_{U,V}+48/q,
 \qquad
      2^{11} S_0(U)\ge p_{U,V}-76/q.                              \tag{8}
$$
In particular all three initial probabilities together are comparable to $S_0(U)$ since $a_U\ge1/q$. To verify this, use the same proof as §§4–5 with the entire initial letter as the tag. A uniform pair of corners in a rectangle has independent outputs and the two starts remain independent given their key. A fresh vertex on one passive side gives a uniform letter on the named part at each fixed vertex on the other passive side. The two outputs have a common clock, sufficient for every comparison in (6). The equal-reading argument is unchanged. For a passive change simply pay both old and fresh failures unconditionally, at most $76/q$, since the families can now be dependent. The upper bound follows because outside fresh failures, with unequal own readings and no passive change, the two crosses have opposite colours.

Apply [the general list estimate (4)](letter-list.md) to the **colour subtable**, with $X=P,Y=B,Z=W$. On every pair including the holes let $C$ be the reading $g_B$ of its full $B$ completion, without the clock. Its fresh disagreement in (2) there is at most $p_{P,B}$ by domination. Its common-key collision there is at most $a_B$ by the last projection of letter list (1) and again dropping colour constraints. Thus if $S=\max(S_0(B),S_0(P))\to0$, then
$$
          \log(1/(C_0 S))\ll 1+ S\log(2+r_P)
$$
by (8) and $1/q\le a_B$, with an absolute $C_0$. This recovers (2) even with $r_P$ in place of $K$. In the uncoloured case one can also absorb every base index into its letter in §2 and use a one-element formal base.

The argument really uses (6). In particular it uses the unchanged vector readings outside a small list of addresses. Allowing an additional constant vector depending on all three colours or active bits at a cell can invalidate the passive-change bound. There is no lower bound of order $\log\log K/\log K$ asserted here for general Latin tables.
