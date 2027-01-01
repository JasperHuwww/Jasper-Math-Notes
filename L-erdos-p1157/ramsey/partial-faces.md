# Partial monochromatic boundaries in a fixed palette

[PROOF, provisional hand deduction] This gives a finite multicolour obstruction at the projection threshold. It uses no cut limits, regularity of degrees, hypergraph removal or assumptions on the distribution of a design. The two component inputs are the elementary counting and classification in [old points §2](old-points.md) and [full angle §§2–3](full-angle.md). All densities are on the ambient sets, including the holes.

## 1. Propagating a disagreement

Fix $h\ge2$ and $j=2h-2$. Give the $j$-sets one of $q\ge2$ colours or leave them blank. On a uniform $(j+1)$-set call a *violation* the event that all faces are coloured and some colour occurs between $h$ and $j$ times inclusive. Write $b$ for its probability, $\eta$ for the blank fraction, and $D$ for the probability of two **different nonblank** colours on a uniform pair of adjacent $j$-sets. There is a finite $s=s(h,q)$ for which
$$
      D\le \binom{s}{j+1}b+\binom{s}{j}\eta,\qquad n\ge s.           \tag{1}
$$
In particular on a sufficiently large complete ground set, zero violations force a constant colouring.

Here are explicit parameters. Take $Y$ of size $j+1$, two adjacent $j$-sets $Y_1,Y_2$ in $Y$, and let $\mathcal A$ consist of the $(h-1)$-sets in either one. Thus
$$
    m=|\mathcal A|=2\binom{j}{h-1}-\binom{j-1}{h-1}.
$$
Join sets differing by one element and fix a spanning tree on $\mathcal A$, orienting each tree edge once. Such a tree exists by the exchange paths within each $Y_i$ and their nonempty overlap. Use
$$
    s=j+1+R^{(h-1)}_{(m-1)q(q-1)}(h)
$$
where $R^{(a)}_c(k)$ is any sufficient finite Ramsey order for a monochromatic $k$-set on $c$-coloured $a$-sets. For finiteness one may first obtain the infinite assertion by induction on $a$, choosing one point then thinning the remaining infinite set for its link and finally taking a constant-colour subsequence of the selected points. If arbitrarily large finite counterexamples existed, recursively choosing a one-point extension with arbitrarily large counterexamples above it gives an infinite counterexample by finite branching.

Assume $Y_1,Y_2$ have different colours and on the $s$ vertices there are no blanks or violations. For every $(h-1)$-set $X$ off $Y$, the colours of $A\cup X$ over $A\in\mathcal A$ are nonconstant. Indeed if all equal $c$, descend from $h-1$ external points to zero. At a step from $l$ to $l-1$, extend any $(j-l+1)$-subset of either $Y_i$ by $l$ points of $X$. Deleting an internal point gives $j-l+1\ge h$ faces of colour $c$, so all faces have colour $c$. This proves the descent for every choice of $l-1$ external points, contradicting the original disagreement.

Record at $X$ a disagreeing oriented tree edge $AB$ and the two colours in order. Take $h$ external points $Z$ homogeneous for this record. On $A\cup Z$, the $h$ deletions of external points give $h$ faces in the first colour, forcing it on the entire boundary. The same holds for $B\cup Z$ in the second colour. Their common face $(A\cap B)\cup Z$ gives a contradiction. This proves the finite obstruction. Sample a uniform $s$-set with the two adjacent faces distinguished in uniformly random roles. The union bound on its violations and blanks gives (1).

One may apply (1) to $t$-sets, $t\ge j$, by fixing a uniform $(t-j)$-set and averaging its links. The left side is again the disagreement probability for uniform adjacent $t$-sets. On the right $b$ is now measured on a uniform $(t+1)$-set with **just $j+1$ uniformly selected faces**. The selected faces correspond to the deletions outside the common anchor. The blank fraction is unchanged. The ambient size requirement becomes $n-t+j\ge s$.

## 2. A smaller test at four

For $h=3$ there is another bound. In the four-uniform problem put $N=n-4$, $L=q(q-1)$, $R=R^{(2)}_{2q(q-2)}(3)$, using $R=3$ for $q=2$. Then for $N\ge R$,
$$
  \frac{(D-L(R-1)/N)_+^3}{L^2\binom R3}\le 11b+19\eta.              \tag{2}
$$
For $c\ge1$ colours a sufficient triangle bound is $r_1=3$, $r_c=c(r_{c-1}-1)+2$ by taking a largest star and looking among its leaves. The graph colour count here is $2q(q-2)$ versus $8q(q-1)$ in §1.

Fix ordered distinct $a,f,c,d$. Partition the outside points giving two distinct colours on $afcx,afdx$ according to their ordered pair $(u,v)$ of colours. Within one class consider $x,y$. Put $\alpha=\chi(afxy)$. If $\alpha\ne u$, look at $afcxy$, otherwise at $afdxy$. Write $w=c$ or $d$ accordingly and $e=u$ or $v$. The two faces using the triple $afw$ have colour $e\ne\alpha$. Provided there is no hole or violation, both colours on $awxy,fwxy$ avoid $e$ and at least one of them differs from $\alpha$. Choose one such colour $\beta$ and record $\alpha$, which of $a,f$ was used, and $\beta$. There are at most $2q(q-2)$ records since $w,e$ are determined. When $q=2$ even this one pair is impossible in the absence of holes or violations.

Three outside points $x,y,z$ with a constant record give two five-sets, one using $af$ and one using the indicated second pair, each augmented by $xyz$. Three faces in each force the whole boundary, giving conflicting colours on the common face. Thus every $R$-subset of a class contains a triple failing one of the following tests. Use the two fixed triples $afc,afd$ with each outside pair, and each of $af,ac,fc,ad,fd$ with the outside triple. These are eleven five-sets. Besides the six already prescribed faces the only possible holes use one of the five pairs with two outside points, or one of four fixed points with the outside triple, giving nineteen.

For a class of size $l\ge R$, at least $\binom l3/\binom R3$ triples fail by double counting. The ratio $\binom l3/\binom N3$ is at least $((l-R+1)_+/N)^3$, valid also for smaller classes. Sum over classes, use convexity with $L$ slots including empty ones, then average the ordered fixed points and use convexity again. The mean total class fraction is $D$. A union bound with the original unconditioned seven-point sample proves (2). In an anchored application replace $N$ by $n-t$. The same convexity works across anchors.

## 3. Application to actual blocks

Let $t\ge4$, $\ell=r-t\ge1$, $a=\ell+1$, $P=\binom r{t-1}$, $H=\binom{t+1}2$, $V=\binom n{t+1}$. On a $q$-coloured partial $S(t,r,n)$ colour each covered $t$-set by its unique owner. Let $p=1-\eta$ be coverage, $M$ the block count and $A$ the sum of the unordered angle counts within colours. Put
$$
      d_*=\frac{a}{P(\ell+1/t)},\qquad S=\Pr(\text{same nonblank colour on adjacent faces}).
$$
Two adjacent faces mean two distinct faces of a uniform $(t+1)$-set. Then
$$
 S=\frac{\ell p}{n-t}+\frac{a^2 A}{HV},\qquad
 S\ \ge\ \frac{(n-t+1)p^2/q-p}{n-t},\qquad D\ge p-\eta-S.             \tag{3}
$$
The first term counts internal sets. Every angle supplies $a^2$ choices from its two differences. For the lower bound average over the common $(t-1)$-set and use convexity on its $q$ extension counts, drawing distinct extensions. The last bound just excludes blanks at the other face.

Use one of these two lists of allowed components within each colour.

* For $h=3$, allow only entire components consisting of the full simplex with $t+1$ owners and all $H$ angles.
* For $h=4$ and $t\ge6$, allow those simplices and also the tight full pencil and transversal components with $t+1$ owners from [full angle §2](full-angle.md).

Write $B$ for the number of angles outside the chosen list, $U=a^2B/(HV)$ and $w=\binom h2/\binom{j+1}2$. Then
$$
      wb\le U,\qquad
      S\le \frac{\ell p}{n-t}+d_*p\frac{n-r}{n-t}+U.                \tag{4}
$$
Indeed in a violation at least $h$ selected faces have the same colour but some selected face has a different colour. Any pair among the former has distinct owners, since two faces in one block would make the whole boundary internal. Any three of these owners link at each root through its omitted point, and the points repeated in the three recover the whole $(t+1)$-set. Thus all their pair angles are in the same component. In a full simplex this forces the full boundary in that colour. In the pencil and transversal case at most three such faces are possible, by [full angle §3](full-angle.md). More explicitly three pencil members have only the common $(t-1)$-set repeated. Three of the observed owners therefore must include the unique transversal. This excludes four. Now choose a uniform pair of the selected faces to obtain the first bound of (4). For the second, each allowed component uses at least $(2\ell+2/t)$ distinct block and outside-point incidences per angle by [old points §2](old-points.md). Their incidences are disjoint, so $(2\ell+2/t)(A-B)\le(n-r)M$. Substitute in (3).

For every fixed palette these inequalities force $U$ bounded below on near-complete hosts. For example, let $C=\binom{s}{j+1}$ and $E=\binom{s}{j}$ with (1). Then
$$
       (1+C/w)U\ \ge\
       (1-d_*)p\,\frac{n-r}{n-t}-(1+E)\eta .                       \tag{5}
$$
In particular at strength four, block size five and seven colours a positive density of nonsimplex angles is forced **without degree regularity or a bound on witness counts**. Here (2) also applies. This is a joint conclusion, with no specified class required to contribute the defect.

## 4. Including equality in the palette test at $k=t+2$

**Claim.** If $t\ge4$ and either $t>\ell+2$ or $t\ge6$, every fixed integer palette
$$
                  q\le 1/d_*=\binom rt\frac{t\ell+1}{(\ell+1)^2}
$$
gives $\Omega_{t,r,q}(n^{t+1})$ monochromatic sets of $t+2$ distinct blocks on at most $\ell(t+2)+t+1$ points whenever the missing fraction is sufficiently small depending on the parameters. There is no common-point condition. This includes nine colours in $S(5,6,n)$ at seven blocks on at most thirteen points, sixteen colours in $S(7,8,n)$ at nine blocks on at most seventeen points, and 210 colours in $S(6,10,n)$ at eight blocks on at most thirty-nine points. One colour alone contributes a constant proportion by averaging. A single-colour host can use the two-colour statement with one class empty.

Take $h=3$ if $t>\ell+2$, otherwise $h=4$. Let $N_k$ count the monochromatic witnesses. By [old points §2](old-points.md) at most
$$
      X=\binom{k}{2}N_k+(k-2)M/2
$$
angles are discarded. The retained components have $m\le t+1$ blocks. Those with $m=t+1$ and all pairs present are on the allowed list by [full angle §2](full-angle.md), since pencils have at most $\ell+3$ blocks. For each other retained component of $A'$ angles, $2A'\le(t-2/(t+1))m$ by the missing pair or smaller order. Thus, with
$$
      z=2\ell+2/t,\qquad \lambda=\frac{2}{t-2/(t+1)}-\frac2t>0,
$$
the exact same incidence budget gives
$$
 z A+\lambda B\le(n-r)M+(z+\lambda)X,\qquad
 S+\frac{\lambda}{z}U\le
 \frac{\ell p}{n-t}+d_*p\frac{n-r}{n-t}+
 (1+\lambda/z)\frac{a^2X}{HV}.                                       \tag{6}
$$
These statements also hold if some discarded angles were allowed. Suppose the claim fails and take a sequence with $\eta\to0$, $n\to\infty$ and $N_k/V\to0$. Then $X/V\to0$. Equations (3) and (6) imply $1/q\le d_*+o(1)$ and at equality $U=o(1)$, contradicting (5). This proves the claim. For an explicit tolerance, set $u=(1-d_*)/[4(1+C/w)]$. Take
$$
      \eta\le\min\left(\frac{1-d_*}{4(2+E)},\
                               \frac{\lambda u}{4z}\right).
$$
For all sufficiently large $n$, (5) gives $U\ge u$. In (6) the shortage $d_*p-p^2/q$ is at most $\eta$, so $(1+\lambda/z)a^2X/(HV)\ge\lambda u/(2z)$. The contribution of $M/V$ vanishes. No useful numerical size for this tolerance is suggested.

For $t=4,5$ with $t\le\ell+2$ the same conclusion for $q<1/d_*$ follows already by the unweighted angle bound. At equality the two tests here need not suffice. The five-face test charges pencils and the seven-face test needs at least seven faces. In particular this argument has yet to resolve the integer endpoints $(t,\ell,q)=(4,2,15),(5,3,56),(5,5,182)$. For the residual cases see [pencil counts](pencil-counts.md). For $t=4,\ell=1$, $1/d_*=25/4$ is not integral, and (5) alone does not imply the seven-colour statement.

## 5. Sharp local prices for three and four faces in quintuple systems

Specialize to $t=4,r=5$. For a five-set count a mark of type $i=3,4$ if exactly $i$ faces have the same nonblank colour. The other faces may be blank. There is at most one mark. Write $F_i$ for the counts, $f_i=F_i/V$, so $b\le f_3+f_4$. There is an additional inequality
$$
     \frac52 A+\frac{F_3+3F_4}{10}
       \ \le\ (n-5)M+\frac{27}{10}(15N_6+2M).                        \tag{7}
$$
In the units of (3),
$$
 S+\frac{2}{125}(f_3+3f_4)
 \ \le\ \frac{p}{n-4}+\frac4{25}p\frac{n-5}{n-4}
      +\frac{54}{125}\frac{15N_6+2M}{V}.                             \tag{8}
$$

To see this assign each mark to the component of its owners' angles. For a retained component let $m,A',C'$ have their meanings in old points, and $b_i$ be its mark counts. In its angle graph on the $m$ blocks, each marked triple of owners gives a triangle and recovers the five-set by the repeated points. A type-four mark therefore uses four triangles disjoint as triangle records from all other marks. We claim
$$
             b_3+3b_4\le 5(2C'-A').                                  \tag{9}
$$
For $m\le4$ the right side is at least ten. There are at most four triangles. At $m=5$ with $A'\le8$ the right side is at least ten and there are at most ten triangles. At $A'=10$ the component is a full simplex and the left side vanishes.

In the remaining case $m=5,A'=9$ the graph is $K_5$ minus a pair. It is the union of two $K_4$'s meeting in a triangle. This middle triangle cannot have a common triple in its three blocks. Otherwise these blocks use nine points, the common three and three disjoint pairs. Each of the two remaining blocks meets each of these three in exactly three points. It cannot contain their common triple, since this would use two new points in a union of size ten. It must take two common points and one point from each pair, the only other possibility in size five. Then neither adds a point, contradicting the union size ten.

Thus the middle triple is a tight triangle of owners with a two-point core. Indeed their span is six plus the core size, and is at least eight by the hereditary bound. Each of the two complete fours is tight since a fourth block meeting all three in triples must contain at least four old points, and hereditary tightness gives the opposite inequality. Apply [full angle §2](full-angle.md) to those four blocks. Equivalently, writing the three as $K\cup (X\setminus\{i\})\cup\{v_i\}$ with $|K|=2, |X|=3$, the fourth takes either one point of $K$ and all $X$ or all $K$ and $\{i,v_i\}$. In the latter case one triangle has a common triple and cannot represent a mark. In the former all four triangles recover the same boundary, contributing at most three units of weight altogether.

For precise addition, give each type-three triangle weight one. For each type-four mark give three of its triangles weight one and the fourth weight zero, always retaining the middle triangle when present. Its four owners form one of the two complete fours. Each complete four has total weight at most three. The middle triangle has weight one since it recovers a boundary with at least three owners of this colour, and a fifth would force the full clique in this component. Thus the union has weight at most five, as needed for (9). This argument does not count triangles using angles from different components.

The component uses $2A'+C'$ incidences, giving the left side of (7) for its angles and marks by (9). On discarded components every angle has at most four boundary choices. Hence $3b_3+6b_4\le4A'$ there, giving $b_3+3b_4\le2A'$. Use the discarded-angle bound in old points and sum. Multiplication by $4/(25V)$ proves (8).

Both coefficients in (9) are jointly sharp for local accounting. With each digit denoting a point, the following are single tight nine-angle components. They have $C'=5$ and the displayed counts.

| Blocks | $b_3$ | $b_4$ |
|---|---:|---:|
| 01234, 01256, 12467, 12578, 12459 | 5 | 0 |
| 01234, 01256, 24567, 12468, 12459 | 2 | 1 |

A separate limitation is visible even in the asymptotic scalar test. At $p=1,S=1/7$ one necessarily has $f_3+3f_4\le 5S$ by counting same-colour adjacent pairs per boundary. Hence the left side of (8) is at most $27/175<4/25$ at these values. In particular (8) together with the lower bound on $b$ cannot by itself rule out uniform adjacent-pair statistics at seven colours. This comparison asserts no realization of those statistics with small $N_6$.

## 6. Checks and scope

[DATA] [check_partial_faces.py](check_partial_faces.py) checks 526 descent steps and 143 tree edges for $2\le h\le5$, all 889 admissible local pair records with the two reference colours fixed through $q=8$, and 2,691 scalar slack tests. From a standard first angle, adding exactly four old points and one new point at each step gives 65,101 connected orders up to five blocks. The mark checker uses only triangle records supported in the starting component. The two positive equality rows of (9) occur 288 and 888 times. On the displayed examples the mark counts were also recomputed directly on the entire five-set shadow. These tests are diagnostic. The proofs above are independent of exhaustive search.

[LITERATURE, limited scope check] In [Ge and Shangguan, Theorem 1.3](https://arxiv.org/pdf/1706.03306#page=4), the strength parameter in this notation is $t$ and the range ends at $t+1$ edges. Their Theorem 1.4 with the next slack parameter permits one extra point. The target in §4 is $t+2$ edges at the original span in a near-complete packing with bounded palette. [Bhat, Nešetřil, Reiher and Rödl](https://arxiv.org/abs/1607.02792) study Ramsey classes of systems and subobjects. Section 4 here quantifies over each sufficiently large host satisfying the coverage bound. This short comparison does not establish priority for the elementary propagation lemma or the packing application.
