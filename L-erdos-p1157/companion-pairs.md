# Companion pairs forced by a six-point completion

[PROOF, provisional hand proof for independent audit] Use [half records](half-records.md) notation. The three shadows are $F,G,H$ on $XY,XZ,YZ$, $N$ counts four-sets on at most seven vertices and $P$ counts intercalates. Put $R=1+N/n^2$ and let $\beta$ be the largest absolute rectangular discrepancy of the shadows from one half in normalized units. Assume density tending to $1/2$, $N=o(n^3)$ and
$$
                          \beta R=o(1).                            \tag{1}
$$
This rate is automatic at $N=O(n^2)$ by [half cap §7](half-cap.md). We study a pair of labels having near-identical neighbourhoods on both other axes. An intercalate on those labels must usually have a second pair with near-identical neighbourhoods on a specified single axis.

## 1. Statement

Take any law on ordered pairs of distinct symbols $z,z'$ whose two marginals have atoms $O(1/n)$. Assume that
$$
          |C_z\triangle C_{z'}|+|B_z\triangle B_{z'}|=o(n)
$$
in probability, where $C_z,B_z$ are the domain and image of $M_z$. Draw $x$ uniformly in $X$, retaining common rows, and set $y=M_zx,y'=M_{z'}x$. Retention has probability $1/2+o(1)$. Write $H_y=\{t:H(y,t)=1\}$, $G_x=\{t:G(x,t)=1\}$. Define
$$
        p=|H_y\triangle H_{y'}|/n,\qquad
        p_*=(6-\sqrt{11})/10=0.26833\ldots .
$$
For each fixed $\xi>0$ the mass with $\xi\le p\le p_*-\xi$ tends to zero. This statement does not require the fourth cell or even a six-point completion.

Apart from vanishing probability the starting angle has both crosses present on the $YZ$ shadow. If it gives a Pasch write $x'$ for the other row, so $(x',y',z),(x',y,z')$ are both actual. On this event put $q=|G_x\triangle G_{x'}|/n$. Then for every fixed $\xi>0$
$$
           \Pr\{\text{Pasch},\ p\ge\xi,\ q\ge\xi\}=o(1).           \tag{2}
$$
Thus the two rows agree on almost the entire symbol neighbourhood or the two columns do. The conclusion concerns **one** neighbourhood of that second pair. It need not give near equality on the two remaining shadows.

## 2. Passing from distance to small pair atoms

The following proof works after conditioning the experiment on any event of probability bounded away from zero where $p\ge\xi>0$. We can also symmetrize in $z,z'$ and correspondingly in $y,y'$. The laws of each of the two true cells have atoms $O(1/n^2)$, as do all their individual two-axis projections. Consequently all ordinary degree estimates, two-vertex common-neighbour estimates and mean flip tests (2) of half records hold outside vanishing mass. We can discard that mass so the errors are uniformly $o(n)$ in counts.

For $t\in G_x$ the two column indicators $H(y,t),H(y',t)$ agree with $o(n)$ exceptions in $t$. Indeed the predictions from the two flips at $x$ use $H(j,z),H(j,z')$ with $(x,j,t)$ actual, and these differ on only $o(n)$ columns. For fixed $y,y'$ the difference set in the definition of $p$ has size at least $\xi n$. The number of $x$ with at most $\xi n/4$ incidences there is at most $4\beta n/\xi$ by the cut of $G$. Hence
$$
                  \Pr\{y=u,y'=v\}\le O_\xi(\beta/n).              \tag{3}
$$
The constants may depend on the conditioning mass and the original atom bound. In particular for the *two* loads at the pair $y,y'$ we have
$$
              \mathbb E(e_X(y,y')+e_Z(y,y'))/n=o(1)              \tag{4}
$$
by [class records (2)](class-records.md) and (1). Here $e_X$ counts common inputs in $X$ for which both outputs at $Z$ belong to the common symbol set, and $e_Z$ is its transpose.

We will also need (4) for two independent draws $u,v$ of the partner given the same first column $y$, counting repetitions at cost one. To justify this, omit roots $y$ with marginal less than $\lambda/n$, costing at most $\lambda$. At the other roots the largest conditional atom is $O_\xi(\beta/\lambda)$. Thus the probability of a repetition is at most that bound and the joint weight on any pair $u,v$ from these roots is at most $O_\xi(\beta/(\lambda n))$ by the partner marginal. Sum the loads as before, then take $\lambda$ to zero. No conditional diffuseness is required on a rare root.

## 3. Removing a quarter before the second matching count

For fixed $y,y'$ put $I_y=\{i:F(i,y)=1\}$ and write $Q_y i=t$ for the matching at $y$. Let
$$
 \begin{split}
 v(y,y')&=|H_y\cap H_{y'}|/n,\\
 w(y,y')&=n^{-1}\#\{i\in I_y\cap I_{y'}:Q_{y'}i\in H_y\}.
 \end{split}
$$
Denote their means by $v,w$. Here is the additional restriction over the overlay argument in [overlay moments §5](ramsey/overlay-moments.md):
$$
                      2w\le v-1/4+o(1).                          \tag{5}
$$
To prove it, count $w(y,y')+w(y',y)$ on the common symbols $t\in H_y\cap H_{y'}$. The summands are the indicators that the corresponding preimages at $y'$ and $y$ are common rows. If both are common this costs one in $e_Z$. Therefore there is at most one hit per symbol apart from the error in (4).

In fact **neither** hit is possible on almost all of the intersection with $G_x$. Suppose, for example, that $Q_{y'}i=t$ with $i$ common, $t\in G_x$, and put $Q_y i=t_0$. The flips at $y'$ and $y$ from $(x,y',z')$ and $(x,y,z)$ give
$$
              G(x,t_0)=1-G(i,z)=1-G(i,z')=G(x,t)=1
$$
outside $o(n)$ exceptions. The middle equality uses closeness of $C_z,C_{z'}$. Therefore $t_0\in H_{y'}$ by §2. Both outputs at $i$ are common and this costs one in $e_X$. The opposite hit is identical with the labels exchanged. Each exception is charged only a bounded number of times since the maps are injective. Finally $|G_x\cap H_y|=n/4+o(n)$ by the cuts and the bounded $x,y$ law. Almost all of it lies in $H_{y'}$ by §2. This removes $n/4+o(n)$ from the available common symbols. Average using symmetry to obtain (5).

For completeness derive the relevant overlay inequality. At each root $y$ independently draw two partner matchings and restrict both to outputs in $H_y$. By Cauchy the expected common-input count in units $n$ is at least the sum of the squares of the two restricted input masses on $I_y$ and its complement divided respectively by their relative sizes. For an upper bound each common input needs one missing cross except for the negligible errors of §2 on the independent draws. For a missing cross to the second matching drop the requirement that the input be used in that matching. The expected cost at the root is at most $n^{-1}\sum_{t\in H_y} a_t(1-a_t)$, where $a_t$ is the probability that a partner has output $t$. This uses independence of the draws conditional on the root. Count both orders, use Cauchy on the $a_t$, and average the two bounds over roots with Jensen. Since the relative sizes on both axes are $1/2+o(1)$, this gives
$$
          2w^2+2(v-w)^2\le2v-4v^2+o(1).
$$
By (5) the left side is at least $v^2+1/16-o(1)$. Thus $5v^2-2v+1/16\le o(1)$ and $v\le(4+\sqrt{11})/20+o(1)$. Now $\mathbb E p=1-2v+o(1)$. This contradicts positive mass in the forbidden interval of §1 by choosing that interval as the conditioning event.

## 4. The simultaneous test on a Pasch

On any positive mass of Pasches the other two actual cells also have atoms $O(n^{-2})$. Given a fixed ordered $z,z'$ each $x'$ is obtained from at most one $x$. Interchanging $X,Y$ and starting at $y$ gives the same distance exclusion for $q$ on this event. At both rows apply §2 and at both columns apply its transpose, using the same two nearby symbols. Thus up to $o(n)$ errors
$$
      (H_y\triangle H_{y'})\cap(G_x\cup G_{x'})=\varnothing,\qquad
      (G_x\triangle G_{x'})\cap(H_y\cup H_{y'})=\varnothing.
$$
The intersection of the two unions therefore has size $n/4+o(n)$ by the common-neighbour estimate on $x,y$. The unions have relative sizes $1/2+p/2+o(1)$ and $1/2+q/2+o(1)$. Inclusion-exclusion gives $p+q\le1/2+o(1)$. Since $2p_*>1/2$, this proves (2). Both tests are necessary here.

## 5. A lower bound on the number on exactly seven vertices

For example take $N=O(n^2)$, and a collection of $m\ge c n$ disjoint pairs of symbols with the two neighbourhood differences uniformly $o(n)$. Suppose there are no close pairs in the one-sided distances of (2) on either part, outside $o(n)$ exceptional rows and columns. Precisely, after their deletion all distinct distances in question are bounded below by a fixed positive number. Then
$$
                         N-P\ge mn-o(n^2).                        \tag{6}
$$
Each symbol pair has $(1/2+o(1))n$ common rows and as many common columns, with the estimates averaged over pairs. Except for $o(n^2)$ choices these angles have both crosses by similarity, and (2) rules out all but $o(n^2)$ Pasch angles. Each remaining angle gives a distinct seven-point set by uniqueness of the starting angle, as in class records (2). The bound also holds for any bounded-degree graph of distinct unordered pairs by splitting into a bounded number of matchings or by the endpoint atom bound. At subquadratic seven-point count the contrapositive forces a positive fraction of vertices with one-sided near partners in at least one of the other two parts, after passing to a subsequence and taking the distance threshold down slowly.

Neither (2) nor (6) rules out a system built from repeated small classes on all three axes. The proof does not give a contradiction at arbitrary half density.

## 6. Eliminating the positive-distance alternative by resampling the original symbol

The following strengthens §§1–5. It does not need the quadratic inequality for $v$ and uses only the first matching count of §3. Write $B^-$ for the sum over all pivots of ordered angles between distinct cells for which **both** crosses are absent. In addition to (1) assume
$$
                             RB^-=o(n^3).                         \tag{7}
$$
This too is automatic at $N=O(n^2)$ by the half-regime angular flips. For **any** input law as in §1, on the experiment retained at a common row,
$$
                        \mathbb E p=o(1).                         \tag{8}
$$
There is an identical assertion on drawing a common column instead. Even without conditioning on a Pasch, the two aligned outputs must therefore be close on their symbol neighbourhoods. On the Pasch event both $p,q$ have vanishing total contribution.

Suppose to the contrary that $p\ge\xi$ on a positive proportion. Apply §§2–3 to the conditioned experiment. Almost all the $n/4+o(n)$ symbols $t\in G_x\cap H_y\cap H_{y'}$ have **neither** preimage in the common row set $I_y\cap I_{y'}$. In particular the angle at $t$ formed by its incident cells at $y,y'$ has both crosses absent. Thus up to vanishing probability the ordered pair $u=(y,y')$ belongs to a set $\mathcal B$ of size at most $5B^-/n=o(n^2/R)$, using threshold $n/5$ for this count.

On the other hand
$$
                        |(I_y\cap I_{y'})\setminus C_z|=o(n)       \tag{9}
$$
in mean. Indeed if $i$ is such a row outside both $C_z,C_{z'}$, the two actual outputs $t,t'$ there both lie in $G_x$ by the angle flips at $y,y'$ used in §3. By the agreement on $G_x$ both are common symbols, at cost $e_X(y,y')$. The remaining errors from (4), the flips and the difference of the two domains are $o(n)$ in mean.

Now resample the **first original symbol** $z$ independently twice conditional on $u$. Its marginal has atoms $O(1/n)$, and
$$
                          \Pr\{u,z\}\le C/n^2,                     \tag{10}
$$
since $y,z$ already specify $x$ and the law on that actual cell has this bound. Restrict to $u\in\mathcal B$, renormalizing after discarding vanishing mass. Choose $L_n\to\infty$ so slowly that $L_n R|\mathcal B|=o(n^2)$. Discard the further $u$ with marginal below $L_n R/n^2$. Then the maximum conditional atom of $z$ is at most $C/(L_n R)$. For the two draws the normalized double-positive load in expectation is $o(1)$, including a cost of one on repetitions. This follows by the marginal and conditional bounds and the total $O(n^2 R)$ load, as in §2.

For each $u$ restrict the two inverse matchings to outputs in the fixed set $I_y\cap I_{y'}$. By (9) almost the entire set is used on average. Thus for common inputs the expected normalized number with a missing cross is $o(1)$ by injectivity and the expected mass missed in the set. The remaining common inputs have just been bounded by the double-positive load. But the expected normalized common-input size is at least the square of the mean normalized retained size by Cauchy. It follows that
$$
                             \mathbb E |I_y\cap I_{y'}|/n=o(1).
$$
Since both degrees are near $n/2$, the two row neighbourhoods are almost complements in mean.

Finally use the budget $r_{y'}$ of half records (5) at level $K_n\gg R$, chosen with $K_n\beta\to0$. Its upper tail has vanishing mass by the marginal on $y'$. For any fixed typical $y$, only $O(K_n)$ partners of this budget can have $I_{y'}$ within $.01n$ of $X\setminus I_y$, by half records (6) on that fixed set. By (3) the total probability of these pairs is $O(K_n\beta)=o(1)$, a contradiction. This proves (8).

This use of the sparse set $\mathcal B$ is important. Bound (3) by itself is an upper bound on pair atoms, whereas the resampling in (10) needs that the pairs are concentrated on few keys. The two bounds play different roles.

## 7. A simultaneous multiplicity consequence

Suppose $N=O(n^2)$. Fix $k\ge2$ and assume there are at least $c n$ disjoint $k$-sets of symbols, each of diameter $o(n)$ uniformly in the two incident shadow distances. Then **all but $o(n)$ rows** have at least $k-1$ distinct other rows with symbol neighbourhood within $o(n)$ of their own. The same holds for columns. This is stronger than a conclusion on just a positive proportion. In particular (6) is then vacuous under its stated separation hypothesis, by this strengthening.

Indeed use all ordered pairs in each of the prescribed sets, uniformly, and take a common column. By (8) with parts exchanged, for all but $o(n^2)$ pairs consisting of a prescribed set and a column, either none of the labels occurs or they all occur there with mutually close row outputs. Here and below choose the tolerance tending to zero slowly after $k$ is fixed. Failures of simultaneous occurrence cost $o(n^2)$ by the hypothesis on neighbourhoods. The row outputs are distinct by the Latin property. Thus only $o(n^2)$ incidences in $G$ between rows failing the asserted multiplicity and the union of the prescribed sets are possible. The cut estimate forces the failing row set to have size $o(n)$. Interchange rows and columns for the second statement.

One can also arrange actual partitions by one-sided closeness as in class records §2. For this purpose we need a bound on total nearby pairs using only a single shadow. It follows from half records (6) **with care about degrees**, as detailed next.

## 8. Partitions and the reverse implication on a Pasch

For the rest assume $N=O(n^2)$. In any single shadow at distance at most $.01$ there are only $O(n)$ ordered pairs of distinct typical vertices of one part. Indeed for any typical vertex $v$, charge to it the partners with budget at most $r_v$. By half records (6) there are $O(r_v)$ of them, using the neighbourhood of $v$ as the common target and $a=.01,d=.48$. Sum the budgets. This works even if the second shadow differs arbitrarily. Therefore the empty interval and square sum construction in class records §2 works for any of the six one-sided distances. It can simultaneously accommodate any fixed number of scales that must be covered by choosing the starting scale above all of them.

Here is a converse to (8). Take any law on ordered Pasches
$$
     (x,y,z),\quad (x',y',z),\quad (x,y',s),\quad (x',y,s)
$$
in which each of these four actual cell marginals has atoms $O(1/n^2)$. If
$$
               |G_x\triangle G_{x'}|+|H_y\triangle H_{y'}|=o(n)
                                                                    \tag{11}
$$
in mean, then
$$
               |C_z\triangle C_s|+|B_z\triangle B_s|=o(n)         \tag{12}
$$
in mean. Under the same cell atom hypothesis (12) also implies (11). The latter direction on general Pasch laws requires a check of the conditional sampling in §6, which we give below.

For (11) implying (12) discard vanishing mass so that the ordinary degree, common-neighbour and flip estimates at all four actual cells hold to uniform vanishing error. The four flips and (11) give
$$
  |(C_z\triangle C_s)\cap(I_y\cup I_{y'})|
   +|(B_z\triangle B_s)\cap(J_x\cup J_{x'})|=o(n).                \tag{13}
$$
For example at $y$, with $(i,y,t)$ actual, the predictions for $G(i,z),G(i,s)$ are the negatives in sign of $g(x,t),g(x',t)$, which agree except for $o(n)$ inputs. Use both columns and both rows here.

On symbol pairs of load at least $n/200$ the cut argument of half records §6 proves (12), since there are $O(n)$ such pairs and the $x,y,z$ law is bounded. Consider the remaining pairs. For $i\in C_z\cap C_s$ outside $I_y$, the flips from $(x,y,z),(x',y,s)$ carry $i$ into $J_x,J_{x'}$ respectively except for $o(n)$ inputs. By (13) both images are common outside a further $o(n)$ errors. Hence the number of such $i$ is at most $e_X(z,s)+o(n)$. The same holds outside $I_{y'}$, and the transposed claim holds for the common columns outside either $J_x$ or $J_{x'}$. As in half records (9) this gives
$$
       g_z g_s\approx f_y,\ f_{y'},\qquad h_z h_s\approx f_x,\ f_{x'}
$$
where each approximation costs at most $.02n$ disagreements for large $n$, with the vectors taken along the tested coordinate. It follows that $d(z,s),d(s,z)<-.4$ by using one true cell at each of the two symbols in the flip calculation. Thus only $o(n^2)$ pairs are possible by half records (7). For each pair and each fixed budget bound $K$ only $O(K)$ possible $y$ of budget at most $K$ fit the first approximation, by the packing proof of half records §5. Now $y,z$ determine the first true cell, so these cases have vanishing probability. Larger budgets cost $O(1/K)$ and we can send $K$ up. This proves (12). There was no assumption that $(x,y,s)$ itself passed the third test.

For the other direction, the proof of (8) up to and including (10) uses only the atom bounds on $(x,y,z),(x,y',s)$ and their pair projections and closeness (12). In particular (10) uses the *marginal* on $y,z$, with the second column arbitrary. Symmetrizing the two cells still preserves the bounds. All error estimates after (10) also use only these marginals. Thus $H_y,H_{y'}$ are close. Use the other pair sharing $y$ for $G_x,G_{x'}$. In fact (8) works on every law of two distinct cells at a common row satisfying these two individual marginal bounds and (12).

Consequently, in a Pasch law with the four bounded marginals, two specified one-sided agreements as in (11) are equivalent to both agreements at the remaining part. There is no assertion of independence of the four sampled cells.
