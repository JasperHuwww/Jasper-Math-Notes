# Finite partitions from separated bands

[PROOF, provisional hand proof] We strengthen the finite-law conclusion of [pair walk spectrum §§4–8](pair-walk-spectrum.md) when the selected relation is symmetric. We get a finite block description on the entire shadow and a density increment on an induced partial Latin square. This reduces two exceptional-pair questions to the case of one multiplicative spectral scale. No exclusion at that scale or resolution of BES is claimed.

## 1. Inputs

Use the half regime, the notation and the normalized matrix conventions of [pair walk spectrum](pair-walk-spectrum.md). The two applications are as follows.

* **Pairs.** A symmetric label graph $I$ of ordered density at least $\alpha-o(1)>0$ has (1) of that note in both directions. In particular take near-extreme pairs of [link matchings §7](link-matchings.md).
* **Triangles.** A permutation-closed family of ordered triples of density at least $\alpha-o(1)>0$ satisfies (7) of that note with negligible total error. In particular take all ordered triangles of the graph from [triangle overlays §1](triangle-overlays.md). To retain the original graph condition after restriction we will use $N=O(n^2)$ and vanishing unsigned count on that graph in §6.

In the second case take $I$ to consist of the pairs having at least $\gamma_n n$ witnesses with $\gamma_n\downarrow0$ sufficiently slowly as in pair walk spectrum §4. This is symmetric. All three pairs of a selected triple belong to $I$ with $o(n^3)$ exceptions.

Fix a finite sequence of common separated singular cutoffs including zero and the full rank. On a subsequence take limiting energies and the common list of atoms given by §§6–7 of that note. Let $A_i(x)$ and $B_i(t)$ here denote the **atom marks**, that is, the nearest atoms to the respective vectors there. Use $P_i$ on its actual domain only and $T_i=P_i^{-1}$. These marks satisfy the following properties in the full denominators.

1. For $(i,k)\in I$ and $(x,i,t)\in E$,
   $A_k(x)=B_k(t)$ except for $o(n^3)$ records by the band transfer with the actual signs.
2. On two edges $(x,i,t),(y,k,t)$ we have $A_k(x)=A_i(y)$ with $o(n^3)$ errors. On $(x,i,t),(x,k,v)$ we have $B_k(t)=B_i(v)$ with $o(n^3)$ errors. These are the two transposition invariances.
3. For each value $a$ the matrices $f(x,k)1_{A_k(x)=a}$ and $h(k,t)1_{B_k(t)=a}$ have vanishing cut norm. Indeed encode the fixed finite marks by distinct circle values. Their invariances make them compatible, so [compact colours §8](compact-colours.md) applies using continuous functions taking the required indicator values on this finite list.

In particular the argument below needs no pointwise estimate on unbounded singular projections. The passage to atom marks uses the squared-distance convergence already established in pair walk spectrum §7.

## 2. Symmetry gives whole-column agreement

We have
$$
 \mathbb E_{i,k} I(i,k)
    \left(\Pr_x[A_i(x)\ne A_k(x)]+\Pr_t[B_i(t)\ne B_k(t)]\right)=o(1).
                                                                    \tag{1}
$$
First keep $F(x,i)F(x,k)$ in the row assertion. At such a common row, using symmetry twice,
$$
        A_k(x)=B_k(P_i x)=B_i(P_k x)=A_i(x)
$$
outside the stated errors. At fixed $i$ and fixed two distinct marks replace $F(x,k)$ by $1/2$ using property 3. The row test is $F(x,i)$ times a mark indicator at $i$, and the column test is $I(i,k)$. Next at fixed $k$ replace $F(x,i)$ by $1/2$ by the same argument. Sum over the finite ordered pairs of marks. The symbol assertion starts with
$B_k(t)=A_k(T_i t)=A_i(T_k t)=B_i(t)$ on common symbols. This proves (1).

Consequently for some sets $K\subseteq Y$ of density at least $\alpha-o(1)$ there are functions $a(x),b(t)$ with
$$
 \mathbb E_{k\in K}\left(\Pr_x[A_k(x)\ne a(x)]+\Pr_t[B_k(t)\ne b(t)]\right)=o(1).
                                                                    \tag{2}
$$
Choose a vertex of degree at least $(\alpha-o(1))n$ outside the $o(n)$ vertices with large total error in (1), and take its neighbourhood. Its own columns give the functions. The word “degree” here is for $I$, not the Latin matching.

## 3. Finitely many row types even outside the selected labels

Let $R(x,t)$ be the shadow of the edges with labels in $K$ on $X\times Z$. If $R(x,t)H(i,t)=1$, transposition gives
$$
                         A_i(x)=a(T_i t)                           \tag{3}
$$
with $o(n^3)$ errors. Indeed the unique label $k\in K$ at $(x,t)$ gives $A_i(x)=A_k(T_i t)$. An exceptional entry $(k,y)$ of (2) permits at most $n$ choices, since $t$ determines $i$ through $P_i y=t$ and then $x=T_k t$.

Put $C(x,y)=\mathbb E_t R(x,t)R(y,t)$ and let $d(x,y)$ be the normalized Hamming distance between the mark rows $(A_i(x))_i$ and $(A_i(y))_i$. Then
$$
                           \mathbb E_{x,y} C(x,y)d(x,y)=o(1).      \tag{4}
$$
In fact two uses of (3) give this with $H(i,t)$ inserted before averaging over $i,t$. At fixed $x,y$ remove it by cut, since the mark disagreement is a function only of $i$ and the common-neighbour test only of $t$.

Write $\rho=|K|/n$, taking a subsequence with limit $\rho_0\ge\alpha$. Almost all rows have $R$-degree $(\rho/2+o(1))n$ by cut of $F$. For $m=\lfloor2/\rho_0\rfloor+1$ and any fixed $\delta>0$, almost every $m$-tuple of rows has two at distance at most $\delta$. Otherwise sample such tuples independently and use (4) to ensure that every pair has $C=o(1)$ and that all degrees are typical. The union of the $m$ neighbourhoods would have size greater than $n$. Therefore at most $m-1$ balls of radius $\delta$ cover all but $o(n)$ rows. If not, each independent choice could avoid the previous balls with probability bounded below, contradicting the tuple assertion. Take $\delta\downarrow0$ slowly.

Replace rows by their ball centres, changing $o(n^2)$ entries. This gives boundedly many rows and hence boundedly many columns since the alphabet is finite. On a further subsequence fix the resulting table, discard types of vanishing proportions and merge identical rows and columns. We get finite sets $\mathcal R,\mathcal U$ of row and label types of strictly positive limiting proportions, and an array $a_{ru}$ with distinct rows and distinct columns, such that
$$
                        A_i(x)=a_{r(x),u(i)}
                          \quad\text{off }o(n^2)\text{ entries}.   \tag{5}
$$
All discarded points may be reassigned arbitrarily. The same proof gives a symbol and label table for $B$, possibly with a different partition of the labels. Formula (1) implies that almost every selected pair lies in a single label type of each table, since different columns now have distances bounded below.

## 4. Balanced square tables and block restrictions

For a typical symbol $t$, each row type and each label type has a linear number of representatives in its matching, asymptotically half its full size by the cuts of $G,H$. Define its unnormalized joint frequency table
$$
      W_t(r,u)=n^{-1}\#\{(x,i,t)\in E:r(x)=r,\ u(i)=u\}.
$$
By property 2 and (5), except on $o(n)$ symbols the total weight of pairs of entries $(r,u),(r',u')$ of $W_t$ with $a_{ru'}\ne a_{r'u}$ is $o(1)$. Here each changed position in (5) costs at most $n$ choices of the pivot, since the two incident edges are then fixed.

Every limit of such typical tables is supported on the graph of a bijection from label types to row types. Indeed if $(r,u),(s,u)$ both have positive weight, then for every $v$ take an entry $(p,v)$ of positive weight. We get $a_{rv}=a_{pu}=a_{sv}$. Distinct rows imply $r=s$. Use distinct columns for the converse and the strictly positive margins for surjectivity. Thus $|\mathcal R|=|\mathcal U|=:d$ and for each $t$ one can choose a bijection $\pi_t$ with
$$
   r(x)=\pi_t(u(i))\quad\text{for all but }o(n^2)\text{ edges},\qquad
   a_{\pi_t(u),v}=a_{\pi_t(v),u}.                                 \tag{6}
$$
This follows by finite-dimensional compactness, assigning a fixed feasible bijection at exceptional symbols. At any paired types the limiting row and label proportions are equal by their margins. Every pairing occurs on a positive proportion of symbols by cut of $F$ on that type rectangle. Thus all type sizes are $n/d+o(n)$. Counting edges in the rectangle once more gives
$$
      Z_{ru}=\{t:\pi_t(u)=r\},\qquad |Z_{ru}|=n/d+o(n).
$$

For each $r,u$ restrict the original host to the three sets
$$
                         X_r,\quad Y_u,\quad Z_{ru}.                \tag{7}
$$
Each of the three shadows agrees with the corresponding restriction of the original shadow up to $o(n^2)$ entries. For $XY$ use (6), for $YZ$ use the same implication with $\pi_t(u)$ prescribed, and for $XZ$ use bijectivity. Pad the parts by isolated points to the maximum of the three lengths. These new squares are again in the half regime, since the density follows by cut of $F$ and $N$ cannot increase. A quadratic bound for $N$ is preserved with a changed constant. For the $B$ table use the same statements with $X$ and $Z$ interchanged.

## 5. Each block has exactly one band

Use the original projections on $f$ for the moment. For any one band let $D$ be its projected matrix on the original scale, with no sign factor. For any block $X_r\times Y_u$,
$$
          \mathbb E_{x,i}1_{X_r}(x)1_{Y_u}(i)(D^2-D f)=o(1).      \tag{8}
$$
This is the rank versus operator estimate of pair walk spectrum §5, using two separated endpoints. On this block $D$ is $o(1)$ in normalized $L^2$ from $v_b f$, where $v=a_{ru}$ is its vector of marks and $b$ the band index. Indeed the vector approximation holds on the whole array and changing the bounded marks in (5) costs $o(1)$ in squared mean. Thus $v_b^2=v_b$ by (8). Since its coordinates sum to one, $v$ is a coordinate unit vector. The same applies to the $B$ table.

In particular **every positive limiting band energy is rational** with denominator dividing $d$. In each row of the mark table and each column, precisely $d\mu_b$ entries have colour $b$, by §7.1 of pair walk spectrum and the equal class sizes. The energy of a band is exactly the limiting mass of its colour. The second table gives a second denominator for the same energies.

If the endpoints of band $b$ are $l_0,l_1$, the sign in a block of this colour, padded as in (7), is within $o(1)$ in normalized $L^2$ of a rank at most $l_1$ matrix of normalized operator norm at most
$(d+o(1))\sigma_{l_0+1}(f/n)$.
Restrict $D$ and pad its approximation by zero, counting changes of shadow and added cells in the $L^2$ error. In particular if this band lies at a single scale $s_n$ in the sense of §7 below, so does the new sign. This assertion uses the tail bounds in §7 and does not require $l_1=O(s_n)$.

## 6. Density increment

If there are at least two positive bands, $d\ge2$. The pairs or triples being counted are confined, up to negligible loss, to the union of the $d$ diagonal powers of the label classes in (5). For pairs this follows from (1), and for triples apply it to all three pairs, with at most $n$ extensions of any pair. Thus one $Y_u$ has internal density at least
$$
             d\alpha-o(1)\quad\text{or}\quad d^2\alpha-o(1)       \tag{9}
$$
in the pair and triple cases respectively. Use this same $u$ for **any** of the row types $r$ in (7). In particular we may choose any specified positive band by §5.

The near-extreme pair identity persists on restriction. A full-system sign error is simply retained or deleted. Changing $o(n^2)$ entries of the restricted $F,H$ costs $o(n^3)$ comparisons since a changed entry and the other label fix the matching test. The same reasoning with one more free label proves inheritance of (7) of pair walk spectrum on the selected triples. In the application to a graph with $N=O(n^2)$ and vanishing unsigned count, restrict the graph to $Y_u$. Its ordered triangles have the density in (9). The unsigned count [pair centres §1](ramsey/pair-centres.md) is a positive configuration count requiring four real arms and two occupied crosses, hence nonincreasing before normalization. The normalized vanishing persists since $d$ is fixed. This last argument does not claim inheritance of arbitrary high first loads as such.

Repeated selection therefore takes only boundedly many steps to reach a system with no nontrivial separated split, if one is needed. The next section gives a direct one-step version.

## 7. A single scale in one step

Call a sign $u$ on parts of size $m_n$ concentrated at scale $s_n$ if
$$
 \lim_{C\to\infty}\limsup_n
        \sum_{j\notin[s_n/C,Cs_n]}\sigma_j(u/m_n)^2=0.            \tag{10}
$$
This means tightness of the energy-weighted rank on a multiplicative scale. Equivalently for every $j_n=o(s_n)$ the energy in the first $j_n$ positions vanishes, and for $s_n=o(j_n)$ the energy beyond rank $j_n$ vanishes. This sequential version allows further subsequences throughout.

After passing to a subsequence take the largest possible number $q$ of consecutive bands with strictly positive limiting energies, using common separated cutoffs from zero to $n$ and allowing all further subsequences in this maximization. It exists by (14) of pair walk spectrum and $q\ge1$. On each such band the combined squared singular masses of $f/n,h/n$ are tight about the same scale $s_n$, for example their median rank within the band. If not, on a further subsequence a positive mass is separated from that median by a diverging rank ratio, either to the left or to the right. Between it and the median choose another common separated cutoff by the dyadic argument, with positive mass on both sides inside the band. Equality of energies at separated ranks splits both signs and contradicts maximality. The cuts force every positive scale to tend to infinity.

If $q=1$ the original signs satisfy (10). Otherwise construct (7) for this maximizing list. Choose $u$ by (9) and the desired band by $r$. Its $f$ sign is within $o(1)$ in normalized $L^2$ of the restricted band matrix. For the upper tail approximate that band by the terms of ranks up to $Cs_n$ and restrict. The normalized squared error is at most $(d+o(1))^2$ times the original omitted energy, up to the vanishing approximation errors. For the lower tail the square root of the energy in the first $j$ positions is a norm, the maximum normalized Frobenius norm after orthogonal projection to a $j$-dimensional output space. Restricting the two parts cannot increase this norm before changing normalization, by singular-value monotonicity under contractions. Thus $j=o(s_n)$ gives vanishing lower tail. This proves (10) for the restricted sign.

The restricted $h$ has the same scale. In the new system equality (6) of pair walk spectrum holds at any common separated rank by the inherited comparisons in §6. If $h$ had positive mass at ranks up to $j=o(s_n)$, choose a common separated cutoff between $\max(1,j)$ and $s_n$ still $o(s_n)$ by leaving the upper half of the logarithmic gap unused. The $f$ head there vanishes. For positive $h$ mass beyond $j\gg s_n$, choose the cutoff between $s_n$ and $j$ still much larger than $s_n$ and use the vanishing $f$ tail. This proves both estimates.

We conclude that either type of example in §1, if it exists, has an example with the same or greater limiting selected density and both adjacent signs concentrated at one common scale. This reduction applies to the near-extreme pair question at subcubic count and to dense triangles on a graph of vanishing unsigned count at quadratic count. It does not impose (10) at the third sign or identify the scale from the density alone.

## 8. Many simultaneous partners at this scale

The parallel [crossed spectrum §4](ramsey/crossed-spectrum.md) now gives $s=s_n=o(n)$ for the reduced examples in the two applications, since otherwise on a subsequence (10) would give vanishing head energy at every sublinear rank. For triangles one can also fix an auxiliary label $j$ as below and use the one-letter operator with row and column signs. In (1) of crossed spectrum a fixed change of row and column signs merely conjugates the product on each side.

Here is a further restriction. Use normalized column inner products
$$
     a(k,l)=\langle f_k,f_l\rangle,\qquad
     b(k,l)=\langle h_k,h_l\rangle .
$$
Let $K$ be any set of probes retaining a fixed positive mass of the selected pairs or triples with $k$ in the probe position. Then for some $c>0$ depending on this mass and the tightness in (10),
$$
       \#\{(k,l)\in K^2:\min(a(k,l),b(k,l))\ge c\}
                          \ \ge\ c n^2/s .                         \tag{11}
$$
In the pair case one may also demand that there are at least $cn$ common labels $i$ with $(i,k),(i,l)$ selected with the same prescribed sign. In particular these partner counts need not come from boundedly many exact repetitions. The diagonal costs only $n=o(n^2/s)$. For any fixed correlation threshold, after deleting an arbitrarily small fixed fraction of probes there are at most $O(n/s)$ partners per remaining probe, even using just one correlation in absolute value.

### 8.1. A compressed test

Take $u_k=f_k$, $v_k=h_k$ on $K$ and zero elsewhere. For pairs put $Q_i=M_i$. For triples fix a $j$ so that a positive mass of selected $(i,j,k)$ survives and the sign errors at this $j$ are $o(n^3)$, possible by averaging. Put
$$
        Q_i=-\operatorname{diag}(f_j) M_i\operatorname{diag}(h_j).
$$
In both cases $P=\mathbb E_{i,k}\langle u_k,Q_i v_k\rangle^2$ is bounded below since the absolute inner product on selected pairs tends to $1/2$ in mean there. For each of the full two sign matrices truncate to ranks in $[s/C,Cs]$ for a large fixed $C$, and zero the columns outside $K$ afterwards, giving $u'_k,v'_k$. Their norms are at most one. By (10), Cauchy and contraction the corresponding $P'$ is still bounded below. We can discard a small fixed fraction of additional probes with large norm error in this truncation. Hereafter take the error on each retained probe below a fixed small tolerance, with both truncated probes zero on discarded ones. Neither the truncation tolerance nor $C$ will be changed after finding the bound below.

Write $\Pi$ for the orthogonal projection onto the span of the $u'_k$. For $L=\mathbb E_i Q_i^{\otimes 2}$,
$$
 \|(\Pi\otimes 1)L\|_{\rm HS}^2
  =n^{-2}\sum_{i,j}
      \operatorname{tr}(\Pi Q_iQ_j^*)\operatorname{tr}(Q_iQ_j^*)
  \le \operatorname{rank}\Pi \le Cs.                              \tag{12}
$$
Indeed distinct labels have disjoint support, so only $i=j$ contributes. This is the ordinary matrix trace on both factors. Pair with the cross covariance of the tensor squares as in pair walk spectrum §2. We obtain
$$
  (P')^2\le Cs\,\mathbb E_{k,l}
      \langle u'_k,u'_l\rangle^2\langle v'_k,v'_l\rangle^2.         \tag{13}
$$
Each covariance has operator norm at most $C/s$, hence the mean square of either inner product is at most $C/s$. Consequently for a sufficiently small fixed $\lambda>0$ there are $\Omega(n^2/s)$ pairs with both truncated absolute correlations at least $\lambda$.

The initial truncation error need not be smaller than the $\lambda$ obtained afterwards. We now use a common refinement that also gives positive correlations.

### 8.2. Resolving the tolerance order and the signs

Keep $C$ and the threshold $\lambda$ just obtained. Use the high pairs of truncated vectors to form a graph of maximum degree at most $C n/(s\lambda^2)$ by Bessel. There are $\Omega(n)$ centres $k$ with at least $\Omega(n/s)$ neighbours, by the total count and the maximum. At each such centre retain one of the four sign patterns of the two truncated correlations with at least a quarter of its neighbours. Denote the resulting list by $L_k$.

The original vectors of this list have positive simultaneous projections (with the two fixed signs) on the two truncated vectors at $k$. Indeed
$\langle u'_k,u_l\rangle=\langle u'_k,u'_l\rangle$
and likewise for $v$, **exactly**, because the truncation is an orthogonal projection on the vector space of the columns, common to all retained probes. In particular every sublist has original mean vectors of norm at least $\lambda$ in both parts.

There is a sublist of size $\Omega_\lambda(|L_k|)$ on which at least half the ordered pairs have both original correlations at least $\lambda^2/2$. Here are details. Regard the uniform distribution on the list as a law of $(u_l,v_l)$ in a direct sum of two Hilbert spaces, of squared norm two. Refine into a bounded number of parts until the centred covariance of the direct sum has operator norm at most $\delta$ on parts of total mass at least $1/2$. Whenever a part has larger norm, split its projection on a witnessing unit vector into intervals of length $\sqrt{\delta/2}$. The conditional mean-square energy increases by at least $\delta/2$ times the mass of that part, by the scalar variance identity. Refining bad parts simultaneously thus terminates after boundedly many rounds, since the total energy is at most two and the projection lies in a fixed bounded interval. Choose a large good part. For two independent samples in it each inner product has mean at least $\lambda^2$ and variance at most $3\delta$ by expanding around the mean and using the covariance bound and trace at most one on each summand. Choose $\delta$ small compared with $\lambda^4$ and apply Chebyshev twice.

This yields $\Omega(n(n/s)^2)$ incidences of a centre and a pair. Each pair can be used by only $O(n/s)$ centres by the original truncated degree bound. This proves (11). The claimed upper partner count follows separately by truncating with error much smaller than the **given** threshold before applying the same Bessel bound.

For the additional pair assertion, apply (11) to probe sets cut out by one common selected label $i$ and one common prescribed sign. There are $\Omega(n)$ labels with a sign class containing a positive fraction of probes each of positive relative selected degree in $K$'s original incidence relation (discard small degrees first). The constants are uniform. To justify retaining linear multiplicity, use the same fixed global truncation for all these sets and delete a sufficiently small fixed fraction of probes before doing the argument. For the resulting threshold in (11), the count over all $K^2$ may still contain exceptional probes. In the proof just given the pairs may be chosen among the neighbours of bounded-degree centres in the truncated graph. Alternatively after fixing this threshold, use the upper partner count with a second finer truncation, discarding a sufficiently small further fixed fraction. Each deleted probe spoils only $O(n/s)$ centre lists per fixed $i$, and within each list only $O(n/s)$ pairs involving that probe, by the first bounded-degree graph. Hence this further deletion preserves a fixed proportion of the centre counts. The remaining eligible pairs number $O(n^2/s)$ in total, so summing over $i$ and discarding pairs with few witnesses proves the assertion.

[DATA] [check_codex_band_quotient.py](code/check_codex_band_quotient.py) checked 17,139 reduced tables with up to three row types, three column types and three marks. It enumerated 3,975 compatible supports with both margins positive. There were 57 tables admitting every pairing. It also checked the restriction on 4,400 cyclic blocks, 77,000 product-sign tests and 800 density comparisons. These finite checks concern §§3–6. They do not prove the limiting structure.

## 9. A polynomial lower cutoff even before reduction

[JOINT CONSEQUENCE, provisional] Put $R=1+N/n^2$ and $v=n/R$. Under either hypothesis of §1 at density at least $\alpha-o(1)$ there is **some $\beta=\beta(\alpha)>0$** such that in the **original** system
$$
      \sum_{j\le v^\beta}
           \left(\sigma_j(f/n)^2+\sigma_j(h/n)^2\right)=o(1).
                                                                    \tag{14}
$$
Here $v\to\infty$ by the subcubic assumption. The assertion includes the triple comparison hypothesis itself, so no high first-load assertion needs to be inherited. At quadratic count this excludes positive spectral mass up to a fixed polynomial rank in $n$. We use the parallel [sparse columns §§2–3](ramsey/sparse-columns.md), but not its angle extension to both full axes.

### 9.1. A fixed Hamming radius costs at least order $v$ centres

Consider any set of $cn$ sign columns of $f$ for fixed $c>0$, covered by $b$ balls of normalized Hamming radius $1/100$. Trim atypical columns so their original sizes in $F$ are at least $0.49n$. Form disjoint groups according to the balls. Any nonempty group has a representative in it whose occupied row set $J$ has density $d\ge0.49$. All its members have at least $(d-0.02)n$ occupied rows in $J$ by the triangle inequality. If the group has $m$ labels, restrict each of their matchings from symbols to rows to outputs in $J$. Two independent uniform labels from the group have at least $(d-0.02)^2 n$ common inputs in expectation by Cauchy. A missing opposite row in either direction costs at most $0.02 n$ per direction by injectivity. Thus the group supplies at least $0.18m^2 n$ ordered both-positive angles, allowing repeats. The total over disjoint groups is at most $12N+n^2$ by [fresh flip (3)](fresh-flip.md) with the parts permuted. By Cauchy $b\gg_c v$. The same holds for $h$ with columns indexed by the labels.

In a one-scale example (10), [sparse columns §§2–3](ramsey/sparse-columns.md) gives, on some set of $\Omega(n)$ probes, a cover of this radius by $O(s^{C})$ balls for a fixed finite $C$. Indeed take the squared error sufficiently small compared with the density of that set and the radius, discard the few columns of large error and round the bounded coefficients to a fixed fine mesh. There are a bounded number of coefficients per column, on a dictionary of $O(s)$ bounded vectors. Taking signs converts a squared error to a Hamming bound. For pairs take the transport at $w=i$ and for triples take $w=(i,j)$, with the whole-matching multiplier of §8.1. In either case the first label is uniform before selection, as required in the compressed test. Consequently
$$
                             v\ll s^C.                              \tag{15}
$$
At this stage the constants may depend on the tightness of the scale in this particular sequence.

### 9.2. Returning to the original system and fixing the quantifiers

First suppose a head at $v^{o(1)}$ contains positive mass on a subsequence. Take the maximizing finite list of §7 on that subsequence. Some positive band has a positive fraction of its energy in that head, so its scale is $v^{o(1)}$ by the median tightness proved there. Select the corresponding block by §§5–7, or retain the original system if the list has one band. In the block the new $v'$ is at least a constant multiple of $v$, since the order is a fixed positive fraction of $n$ and $N$ cannot increase. This contradicts (15) on the new system.

To see why a single exponent works, suppose otherwise for fixed $\alpha$. For every sufficiently large integer $j$, choose an admissible sequence on which the combined head at $v^{1/j}$ has positive limsup. Pass to a subsequence witnessing this, possibly with an arbitrarily small fixed mass depending on $j$. For this fixed $j$ insert a separated cutoff between $v^{1/j}$ and $v^{2/j}$ by the dyadic argument. The head has positive limiting energy after further extraction. By (14)–(15) of [pair walk spectrum](pair-walk-spectrum.md) and §5 above, a **positive** head at a separated rank has energy at least $\alpha$ in each sign. Indeed a positive coordinate is one on at least one atom and every atom has mass at least $\alpha$. This also covers a head of full limiting energy.

Now choose one system from each such sequence with $v\ge j$, order tending to infinity, all regime and comparison errors at most $1/j$, selected density at least $\alpha-1/j$ and head mass at $v^{2/j}$ at least $\alpha/2$. Fix the type of hypothesis by a subsequence. This is a single sequence with positive mass at $v^{o(1)}$, already excluded. The argument does not require the dictionary constants in (15) to be uniform across the sequences.

For instance the unrestricted crossed fourth trace $\tau_*$ of [crossed spectrum §6](ramsey/crossed-spectrum.md) must satisfy $\liminf(1+\tau_*)/v^\beta>0$ whenever its upper-tail conclusion holds: otherwise use (14) and the upper-tail estimate on the same rank along a subsequence. There is still a large range between this power and $o(n)$.
