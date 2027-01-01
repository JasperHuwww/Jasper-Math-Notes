# Finite geometry for the horizontal graph

Round 7, 2027-01-01. The local targets are [independence](../../ramsey/horizontal-finite.md), [many perpendicular pairs](../../ramsey/horizontal-polar-pairs.md), [planar stability](../../ramsey/horizontal-percent.md) and [the small-prime defects](../../ramsey/horizontal-defects.md). All local statements remain provisional. This is a source review and a conditional reduction, without a review of the spectral calculations.

## 1. Citation corrections first

* [SOURCE] The anchor for Sticker in defects §3 and progress 1206 lands on printed p. 122, §5.4, about complete $(k,3)$-arcs. The required tables are [printed p. 120, PDF page 130](https://backoffice.biblio.ugent.be/download/4337100/8642807#page=130) and [printed p. 121, PDF page 131](https://backoffice.biblio.ugent.be/download/4337100/8642807#page=131). The reported class counts are correct. See §5.
* [SOURCE] The [Weil notes, §2.3, p. 5](https://www.math.toronto.edu/swastik/courses/rutgers/finitefields-F13/weil.pdf#page=5) suffice for the asymptotic global-gap note. They give only $O(d\sqrt q)$ there. For the explicit constants in [horizontal ovoids §4](../../ramsey/horizontal-ovoids.md) cite Kopparty, *The Weil bounds*, revision 16 February 2017, [§4.1.1, pp. 8–9](https://www.math.toronto.edu/swastik/courses/rutgers/finitefields-F13/weil.pdf#page=8) and [§4.1.3, p. 11](https://www.math.toronto.edu/swastik/courses/rutgers/finitefields-F13/weil.pdf#page=11). There the final estimate is $(k-1)\sqrt q$ for $k$ distinct geometric roots, using a nontrivial associated character. The nonsquare check for the specific polynomials appears in §4 below.
* [SOURCE] Anil Kumar–Prajapati's numbering refers to [arXiv:1601.04133v3, 8 November 2026, p. 27](https://arxiv.org/pdf/1601.04133v3#page=27). Question 10.3 asks about limiting density and a positive lower bound. Conjecture 10.4 asks for strictness of the classical upper bound. Only the latter and the related 10.5 are claimed settled by the [project](https://github.com/1337isnot1337/solved-conjectures/tree/46eb1ef251b0e21740e82571f1144ce4af647f86/results/tallini-partial-ovoids). Do not attribute this numbering to the original journal version.

## 2. Source and dependency table

Write $\mu(q)$ for the maximum number of pairwise nonorthogonal points in projective three-space over $\mathbb F_q$ for a fixed nondegenerate alternating form. Every point is isotropic. Two distinct points are perpendicular exactly when their joining projective line is totally isotropic. The point-line duality $W(3,q)^D\simeq Q(4,q)$ sends each selected point to a generator line on the parabolic quadric and a common isotropic line to an intersection point. Thus the dual problem is a partial **spread** of $Q(4,q)$. A partial ovoid of that quadric is a different problem. In the ambient three-space the polarity $L\mapsto L^\perp$ on ordinary projective lines is a separate operation. It fixes isotropic lines and pairs the others with skew partners.

| Source and inspection | Exact usable content | Consequence for the target |
|---|---|---|
| [SOURCE] [Anil Kumar–Prajapati v3, Thm. 4.9 and Remark 4.12, pp. 10–11](https://arxiv.org/pdf/1601.04133v3#page=10), statement, proof opening, duality and [ref. 22](https://arxiv.org/pdf/1601.04133v3#page=30) checked | $\mu(q)\le q^2-q+1$ for odd $q$. Ovoids of size $q^2+1$ exist in even order. The attribution is G. Tallini, *Mitt. Math. Sem. Giessen* 201 (1991), 141–147. | [UNVERIFIED] I did not obtain Tallini's original pages. The later paper gives a self-contained proof. |
| [SOURCE] [De Beule–Klein–Metsch–Storme, 2008, Thm. 15, printed p. 705](https://www.math.bas.bg/serdica/2008/2008-689-714.pdf#page=18), statement and start of proof | A maximal partial spread of $Q(4,q)$ is a spread or has at most $q^2-q+1$ lines. | Complete a given partial spread to a maximal one and exclude a full spread in odd order. Same bound. |
| [SOURCE] [Ceria–De Beule–Pavese–Smaldore v1, 9 March 2022, Table 1](https://arxiv.org/pdf/2203.04553v1#page=2) and [Thm. 3.3](https://arxiv.org/pdf/2203.04553v1#page=6), statements | The construction in $W(3,q)$ at odd square orders of characteristic greater than three has size $(q^{3/2}+3q-\sqrt q+3)/3$. | This is a lower bound. It gives no prime-field upper estimate. |
| [SOURCE] [Initial merge, 27 December 2026, 555fcde](https://github.com/1337isnot1337/solved-conjectures/tree/555fcde9793f54d4903abe708f7f5a0ebd2a428a/results/tallini-partial-ovoids), [linear gap](https://github.com/1337isnot1337/solved-conjectures/blob/555fcde9793f54d4903abe708f7f5a0ebd2a428a/results/tallini-partial-ovoids/linear-gap.md) and [global gap](https://github.com/1337isnot1337/solved-conjectures/blob/555fcde9793f54d4903abe708f7f5a0ebd2a428a/results/tallini-partial-ovoids/global-gap.md), statements and projection and pencil arguments | For odd prime powers, $q^2-q$ at $q\ge5$, $q^2-3(q-1)/2$ at $q\ge7$, then $q^2+1-cq^{5/4}$ for sufficiently large $q$. No numerical $c$ or threshold in this last statement. | The explicit $1/200$ at $q\ge10^4$ in [horizontal ovoids §1](../../ramsey/horizontal-ovoids.md) belongs to that local derivation. |
| [SOURCE] [Supplement, 27 December 2026, 46eb1ef, density](https://github.com/1337isnot1337/solved-conjectures/blob/46eb1ef251b0e21740e82571f1144ce4af647f86/results/tallini-partial-ovoids/density.md) and [simple points](https://github.com/1337isnot1337/solved-conjectures/blob/46eb1ef251b0e21740e82571f1144ce4af647f86/results/tallini-partial-ovoids/simple-points.md), full spatial argument and planar statement | $q^2+1-2q^{3/2}/9$ for every odd prime power $q\ge10^6$. The exact polar-pair identity below removes the ordinary-secant argument. | Usable identity. At $p=10^7$ the relative saving before the $+1$ is about $0.0000703$ and decreases thereafter. The required saving is $0.01$. |
| [SOURCE] [Blokhuis–Kovács–Nagy–Szőnyi v1, 25 May 2018, Thm. 1.1, p. 2](https://arxiv.org/pdf/1805.09984v1#page=2), Segre statement | In odd order a complete arc larger than $q-\sqrt q/4+7/4$ is a conic. Completing an arc of size at least $q+2-\sqrt q/8$ suffices. | This is the arc input after deletion in the earlier global-gap proof. It needs a genuine arc. |
| [SOURCE] [Ball–Lavrauw v4, 4 April 2018, Thms. 1 and 3, pp. 2 and 5](https://arxiv.org/pdf/1705.10940v4#page=2), §2 and Corollaries 8–9 checked | The prime-field conic threshold of Thm. 3 is $p-\sqrt p+7/2$. The two-curve criterion in Thm. 1 gives a better finite test in some small cases. | See §5 for exactly which deficits are covered. |
| [SOURCE] [Blokhuis–Mazzocca v1, 23 November 2009, Prop. 7, p. 4](https://arxiv.org/pdf/0911.4370v1#page=4), statement checked | Odd-order affine-plane Kakeya sets have at least $q(q+1)/2+(q-1)/2$ points. | Gives the weight bound at zero deficit, without any conic classification. |

**Revision and verification trail.** The [project history in issue 3100](https://github.com/1337isnot1337/solved-conjectures/issues/3100#issuecomment-8112621229) first reported a coefficient $1/1000$ in front of $q^{3/2}$. The [revision with polar pairs](https://github.com/1337isnot1337/solved-conjectures/issues/3100#issuecomment-8113107769) raises this to $2/9$. The published [first review](https://github.com/1337isnot1337/solved-conjectures/blob/555fcde9793f54d4903abe708f7f5a0ebd2a428a/results/tallini-partial-ovoids/audit.md) reports readings by sessions 04 and 08 of the global gap. The [supplement review](https://github.com/1337isnot1337/solved-conjectures/blob/46eb1ef251b0e21740e82571f1144ce4af647f86/results/tallini-partial-ovoids/density-audit.md) reports two separate Codex readers, 05 and 17, and finite scripts, including order-three polar pairs. One reader developed the earlier projection proof. These are internal checks. No independent publication or Lean verification of the full bounds was located. I did not run the scripts.

**[OBSTRUCTION] Neither numerical target follows from these published bounds.** The weaker one needs $\mu(p)\le .99p^2$ for all prime $p\ge10^7$. [The stronger one](../../ramsey/horizontal-polar-pairs.md) asks for $B>10^{-5}p^3$ unordered distinct perpendicular pairs at every size at least $.99p^2$. No external result located in the bounded search on partial spreads, symplectic partial ovoids, perpendicular pairs and near-arcs directly gave either. Even an independence bound gives by elementary edge deletion only $B\ge |A|-\mu(p)$. The usual spectral lower bound also stops too early. If $T$ records all orthogonalities including the diagonal on $v=(p+1)(p^2+1)$ points, then $T^2=p^2 I+(p+1)J$ by polar-plane intersections. Removing the diagonal gives least eigenvalue at least $-p-1$ and valency $p(p+1)$. For $n$ chosen points, separating off the constant vector gives
$$
 2B\ge (p+1)n\left(n/(p^2+1)-1\right).
$$
At $.99p^2$ this lower bound is negative. The same issue arises for a random independent-set extraction.


## 3. What is enough in the plane?

Let $p\ge10^7$ be prime, $|S|=p+2-t$ and $0\le t\le .011p$. Set $w(k)=0$ for $k<3$, $w(k)=\binom{k-1}{2}$ otherwise and $h=\sum_L w(|S\cap L|)\le .00008p^2$.

**[OBSTRUCTION] Simple points.** The [supplement's planar theorem](https://github.com/1337isnot1337/solved-conjectures/blob/46eb1ef251b0e21740e82571f1144ce4af647f86/results/tallini-partial-ovoids/simple-points.md) for odd prime powers $q\ge10^6$ requires at least $13q/25+8t^2$ points incident with no rich line. At $t=\lfloor .011p\rfloor$ that exceeds $|S|$. Bounding the nonsimple points by $3h$ suffices under $3h+8t^2+t\le12p/25$, much more restrictive than the current range. Indeed one can add a point outside a full conic. The result has $t=0$, $h\le(p+1)/2$ and at most two simple points, the possible tangencies. It cannot itself be an arc.

**[CONDITIONAL] Deletion.** [Ball–Lavrauw v4, p. 4](https://arxiv.org/pdf/1705.10940v4#page=4) cite Voloch's upper bound $44p/45+8/9$ on the second largest complete arc at prime order. [UNVERIFIED] I checked the quotation, not the original proof. With this bound, if one could delete at most $.011p$ points and leave a genuine arc, its size would be at least $.978p+2>44p/45+8/9$. Extend to a maximal arc, necessarily a conic by the bound and Segre's theorem. Simply removing $k_L-2$ points on each rich line guarantees a loss of at most $h$, which can exceed this budget. Seeking only a large conic subset requires less.

**[DEDUCTION] A sufficient intermediate statement.** A nonsingular rational conic $C$ containing just $.5002p$ or more points of the original set already gives the full conclusion of [percent §1](../../ramsey/horizontal-percent.md). Put $r=|S\cap C|/p$ and $x=|S\setminus C|/p$. Each point off $C$ has at least $(p-1)/2$ secants to its $p+1$ rational points, since the tangency points lie on the polar line and number at most two. Missing conic points destroy at most $p+1-rp$ such secants per outsider. A line with two retained conic points and $j$ outsiders pays $\binom{j+1}2\ge j$ toward $h$. Hence
$$
 x(r-1/2-3/(2p))\le h/p^2,\qquad r+x\ge .989.
$$
From $r\ge .5002$ we obtain $x<.401$, then $r>.588$, then $x<.00091$ and $r>.988$. Substituting once more gives $|S\setminus C|\le 2.06h/p$. This argument also handles the larger sets implicit in the brief, by obtaining the initial conic from a subset of size $p+2$ and then counting with the full set. The missing external step is to produce this initial conic. The local contact estimates aim at the stronger $.72p$ after pruning.

## 4. A short conditional route to independence alone

**[CONDITIONAL]** Use just the initial-conic assertion in §3, the exact counts from [density, 46eb1ef](https://github.com/1337isnot1337/solved-conjectures/blob/46eb1ef251b0e21740e82571f1144ce4af647f86/results/tallini-partial-ovoids/density.md) and the quadratic-character estimate in §1. This bypasses ordinary-secant counts, projection and positive-pair estimates.

If independence failed at the required threshold, take an independent subset $O$ of size $n=\lfloor .99p^2\rfloor+1$ and put $b=p^2+1-n=\lceil .01p^2\rceil$. Keeping the ceiling matters. For a nonisotropic polar pair only one side can meet $O$. Let $E$ count vacant pairs. Summing $1-k+\binom k2$ over pairs, with $k$ the total occupancy, gives
$$
 E+\sum_L w(|O\cap L|)=p^2(p^2+1)/2-np^2+\binom n2=\binom b2.
$$
Here each point is on $p^2$ nonisotropic lines and each pair of chosen points spans one. For each of the $p^3+p+b$ outside poles $z$, use $S_z=(O\cap z^\perp)\cup\{z\}$ and write $D_z=p+2-|S_z|$. All lines in the plane through $z$ are isotropic. Thus $D_z\ge0$, adjoining $z$ preserves the weight $h_z$, and every rich line is counted at all $p+1$ poles of its polar line. Counting section incidences with points and ordered pairs as in the supplement gives
$$
 \sum h_z\le(p+1)\binom b2,\qquad
 \sum D_z=(p+1)^2 b,\qquad \sum D_z^2=(p+1)b(2p+b).
$$
Consequently fewer than $.625001p^3$ sections violate the weight cutoff. Also
$$
 \sum (D_z-b/p)^2=2p(p+1)b-b^2(3+1/p-b/p^2)\le .020001p^4.
$$
Since $.011p-b/p\ge .001p-1/p$, fewer than $20002p^2\le .002001p^3$ violate the deficit cutoff. More than $.37p^3$ poles qualify.

For each qualifying pole choose the conic of §3 with more than $.988p$ points retained. It must contain $z$, since otherwise a secant through $z$ joins two chosen points by the same count. Record each line joining $z$ to another retained point. There are more than $.37p^3(.988p-1)>n(p+1)$ records. Some isotropic line $\ell$ therefore occurs for distinct poles $z,w$ and the same chosen point $a$. It cuts their conics in $\{z,a\}$ and $\{w,a\}$.

Pair the pencils centered at $w$ in $z^\perp$ and at $z$ in $w^\perp$ by orthogonality. The two vector quotients $z^\perp/\langle w\rangle$ and $w^\perp/\langle z\rangle$ pair perfectly, giving a projectivity by annihilators in dimension two. The common line $\ell$ matches itself. Take it as infinity. Each opposite center is off its conic. In coordinates centered there the conic has equation $a_0T^2+L(X,Y)T+Q(X,Y)=0$ with $a_0\ne0$. Completing the square shows that $L^2-4a_0Q$ is nondegenerate. Its value at infinity is a nonzero square since $\ell$ is secant. Thus after scaling the two discriminants are monic squarefree quadratics $f,g$ on common affine parameters.

Each quadratic character sum is $-1$ by counting solutions of $y^2=x^2-c$, $c\ne0$, through factorization. For $f\ne g$, $fg$ has a root of odd multiplicity even if one root is shared, so the character in §1 is nontrivial and the sum is at least $-3\sqrt p$. For $f=g$ the sum is nonnegative. Expanding $(1+\chi(f))(1+\chi(g))/4$ and discarding the at most four roots yields at least
$$
 (p-2-3\sqrt p)/4-4>.24p
$$
common finite secant parameters. Each missing conic point spoils at most one, and at most $2(.012p+1)$ points are missing in total. A surviving parameter gives distinct perpendicular chosen points off $\ell$ since the planes intersect exactly in $\ell$, a contradiction.

This proves the implication from the planar input to $\mu(p)\le .99p^2$. The support identity above uses independence twice, on fixed lines and on the two sides of every moving pair. For positive $B$, the error accounting of [polar pairs §1](../../ramsey/horizontal-polar-pairs.md) remains a separate requirement.


## 5. Scope of the finite classifications

**[SOURCE]** Heide Sticker, [*Classification of Arcs in Small Desarguesian Projective Planes*](https://biblio.ugent.be/publication/4337100), Ghent PhD thesis, June 2012, §5.3. I inspected the two table pages visually and checked the following rows. The entries count projective equivalence classes of **all** $k$-arcs, including extendable ones. At prime order the semilinear and linear projective equivalences agree.

| $p$ | Printed page | Preceding size and class count | Sizes in order | Class counts in order |
|---:|---|---|---|---|
| 17 | [120](https://backoffice.biblio.ugent.be/download/4337100/8642807#page=130) | 14 has 4 | 15, 16, 17, 18 | 1, 1, 1, 1 |
| 19 | [121](https://backoffice.biblio.ugent.be/download/4337100/8642807#page=131) | 16 has 4 | 17, 18, 19, 20 | 1, 1, 1, 1 |
| 23 | [121](https://backoffice.biblio.ugent.be/download/4337100/8642807#page=131) | 20 has 4 | 21, 22, 23, 24 | 1, 1, 1, 1 |

**[DEDUCTION]** A conic subset realizes every listed size. Projectivities preserve conics. Every arc in these ranges therefore extends on a nonsingular conic through size $p+1$, and only that last size is complete. There are many actual sets in each class. This relies on the reported enumeration using the Chapter 4 algorithms without the completeness requirement. I did not repeat the search or the separate pencil and cost computations in [defects §§3–4](../../ramsey/horizontal-defects.md).

**[DEDUCTION]** For a zero-weight enlarged section of size $p+2-D_z$ apply [Ball–Lavrauw v4, Theorem 1, p. 2](https://arxiv.org/pdf/1705.10940v4#page=2) with $t=D_z=1,2,3,4$. Since $p^{\lfloor\log_p t\rfloor}=1$, condition (1) is $t+2\le(t+2)(t+1)/2$. A nonconic arc off every degree-$t$ curve lies on two curves of degrees at most $t+1$ without shared component. If on a degree-$t$ curve, it has a second such curve of degree at most $t+1$ sharing no component with the first. Bézout gives bounds $(t+1)^2$ and $t(t+1)$ respectively. A singular conic contains at most four points of an arc by factoring over the algebraic closure.

| $D_z$ | Sizes at $17,19,23$ | Larger Bézout bound | Conic forced by this test |
|---:|---|---:|---|
| 1 | 18, 20, 24 | 4 | all |
| 2 | 17, 19, 23 | 9 | all |
| 3 | 16, 18, 22 | 16 | 19 and 23 |
| 4 | 15, 17, 21 | 25 | none |

Thus the $(p,b)=(23,56)$ row avoids computational arc classification. The $(17,38),(19,46),(23,61)$ rows still use it. At $(23,61)$ the size 21 excludes the degree-four branch alone, since $21>20$. The [same paper, Corollaries 8 and 9, pp. 7–8](https://arxiv.org/pdf/1705.10940v4#page=7) rules out complete arcs of sizes $p-1$ and $p-2$ at the three primes, but cites [14, Table 9.4] for $q\le23$. I did not inspect that older table. Using the corollaries wholesale would retain a classification dependency.

**[SOURCE] [DEDUCTION]** For $D_z=0$ the Kakeya input is exactly [Blokhuis–Mazzocca, Proposition 7](https://arxiv.org/pdf/0911.4370v1#page=4). Dualize with $z^*$ as the line at infinity. The other $p+1$ lines have distinct directions because each line through $z$ in the original plane carries exactly one chosen point. The affine union has cardinality
$$
 p(p+1)-\binom{p+1}2+h_z=p(p+1)/2+h_z
$$
by counting lines and pairs and adding the excess at each intersection. No rich join goes through $z$. The odd-order lower bound yields $h_z\ge(p-1)/2$, hence $8,9,11$ respectively. This step uses no arc table.

## 6. Handoff

The [global gap](https://itsdavis.com/solved-conjectures/results/tallini-partial-ovoids/global-gap/) is superseded for independence by the supplement's exact polar support count. The remaining useful search is a quantitative conic subset result for sets with positive weighted excess, particularly for sections with one specified simple point. A zero-triple theorem alone leaves the deletion problem in §3. Start and end checks both gave [Ramsey 1208](../../ramsey/progress.md) and [BES §12.836](../../attack-log.md), with [crossing profiles](../../crossing-profiles.md) ahead of the latter.
