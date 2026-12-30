# Predicting a translation quotient from the two colours

[PROOF, provisional hand proof] The direction in [record translations §6](record-translations.md) has a second source of representations. An arbitrary prediction using the two colours, even allowing a different prediction at every pair, is inaccurate on almost every common column. This rules out metric pieces in groups of nilpotency class at most two at a fixed tolerance. No finiteness hypothesis on the model group is needed.

## 1. Statement

Use the four parts of size at most $M$ in [translation blocks §1](translation-blocks.md), and a list of records $(i,j,v,w)$. All pairs except possibly $(v,w)$ are keys. We have three binary tests $A(i,k),B(v,k),C(w,k)$, all one at $k=j$ on the record. Suppose
$$
  \sum_{(i,j,v,w)}\sum_k A(i,k)B(v,k)C(w,k)=o(M^3).               \tag{1}
$$
In a group with bi-invariant metric assume
$$
  Z_w\simeq_r Z_v D_i,\qquad Z_w\simeq_r E_j Z_v,
        \qquad r=1/128,                                          \tag{2}
$$
where $\simeq_r$ means distance at most $r$. The $Z_w$ are one-separated. The same list $Z_v$ is used in both tests. It need not be the $Z_w$ list.

For **any** group-valued array $P$ on pairs of colours the number of ordered pairs of records
$$
        (i,j,v,w),\quad (i',j',v,w'),\qquad
                   D_i^{-1}D_{i'}\simeq_{1/8}P(j,j')             \tag{3}
$$
is $o(M^3)$. This is uniform in the prediction and holds also for any bounded list per colour pair. If (1) also holds with the two roles interchanged and the corresponding tests, taking inverses in (2) gives the result for $E_j E_{j'}^{-1}$ predicted by $i,i'$. No symmetry of (1) is presumed. In particular there is no exception for the case where the two index roles are strongly correlated after fixing $v$.

We use the actual unweighted counts, without requiring the same output multiplicity at different keys. The point of the proof is to control the multiplicity throughout the use of (1).

## 2. A covering obstruction

For a restriction with at most $H$ records per $(v,w)$, let $L(i,v)=w$. For fixed $K$, the number of ordered pairs at a common $v$ for which $D_i^{-1}D_{i'}$ belongs to any $K M/H$ balls of radius $7/16$ is $o(M^3)$. This is [record translations (9)](record-translations.md) with a larger permissible radius.

Indeed the shift $w\mapsto w'$ across rows $i,i'$ on shared columns has
$$
             Z_{w'}\simeq_{2r} Z_w D_i^{-1}D_{i'} .
$$
Assign each of the indicated row pairs to one ball. Shifts in the same ball agree wherever both are defined since $2\cdot7/16+4r<1$. If these pairs have $\gg M^3$ arrows then their squared domain sizes sum to $\gg M^4$ by Cauchy. Count the row pairs by ball and by ordered pairs of domain points. A further Cauchy over $O(M^3/H)$ positions gives $\gg HM^5$ pairs of matching rectangles in $L$, contradicting [record projections (6)](record-projections.md) on this restriction. That bound uses (1) on the restriction, which is inherited by nonnegativity. The argument allows $H$ to depend on $M$.

## 3. Finding two scales with no logarithmic charge

Suppose (3) has at least $\delta M^3$ hits. Discard records of degree below $\delta M/8$ at either $i$ or $j$ in the original list. A record is in at most $2M$ ordered pairs at its column, so at least $\delta M^3/2$ hits remain.

Use the original list to bin rows $i$ by their output at a reference symbol $v_0$ and colours $j$ by their output at $v_1$, ignoring unassigned indices. Since the two neighbourhoods need not intersect, choose **two independent sets of references**, one for the left occurrence and one for the right occurrence in (3). Each set consists of two independent uniform padded symbols. Thus the four degree tests pass on at least $(\delta/8)^4$ of the hits in expectation. Fix such a choice and use the two lists of assigned records separately, taking all originally assigned records on each side. The two bin systems need not be compatible.

Here are the facts used separately on each side. Write $s(i)$ and $t(j)$ for the sizes of its two bins. Within an $i$-bin the $D_i$ have diameter at most $2r$, and between distinct bins the distance is at least $1-2r$. The same holds for $E_j$ in the $j$-bins. Consequently:

* At any $v$, within either bin the output is unique. At any $(v,w)$ all records of that side are in the same bin of each type.
* Let $h(v,w)$ be the multiplicity in that side. Records with $h<\xi s(i)$ or $h<\xi t(j)$ number at most $2\xi M^2$, by summing first over $v$ at a fixed bin. In all cases $h\le\min(s(i),t(j))$.

We may thus keep only hits in which both records have
$$
              \xi \max(s(i),t(j))\le h\le\min(s(i),t(j)),         \tag{4}
$$
for a sufficiently small fixed $\xi>0$. This discards $O(\xi M^3)$ hits. On each side the retained keys are kept whole when imposing (4).

Next ignore colours $j$ with fewer than $\xi' M$ indices $i$ satisfying
$$
                         \xi t(j)\le s(i)\le t(j)/\xi .
$$
This discards at most $\xi' M^2$ records of (4) per side, by the $(i,j)$ key. Again this decision is constant on each retained key. Choose a sufficiently small fixed $\xi'>0$. The dyadic intervals $[H,2H)$ containing the remaining $t(j)$ now number $O_{\xi,\xi'}(1)$. Indeed each such interval accounts for at least $\xi'M$ indices $i$ in $[\xi H,2H/\xi]$ for $s(i)$, and each $i$ is counted in boundedly many of these ranges.

Keep one such interval on each side, with $\gg M^3$ hits between them. Call their lower endpoints $H_1,H_2$, and put $H_*=\max(H_1,H_2)$. At every remaining key on side $u$ its multiplicity in that side is between $\xi H_u$ and $2H_u$. In the union of the two lists the multiplicity cap $H=\min(M,4H_*)$ suffices. We take an ordinary union even if some records lie on both sides.

## 4. Each prediction with many hits has many representations

Keep colour pairs $(j,j')$ having $\gg M$ hits in the two chosen lists, retaining $\gg M^3$ hits. For each such pair and each successful $v$ replace the first record by any record on side one with the same $(v,w)$, and the second independently on side two with the same $(v,w')$. The new indices $a,b$ satisfy
$$
             D_a^{-1}D_b\simeq_{1/8+4r} P(j,j') .                 \tag{5}
$$
Indeed shared outputs give the two distances at most $2r$ in (2). This yields $\gg M H_1 H_2$ choices of $(v,a,b)$ at the given prediction.

For fixed $a,b$ the number of possible $v$ is at most $2\min(H_1,H_2)$. On side one the replacement colour is in the bin of $j$, of size at most $2H_1$, and that colour with $a$ fixes $v$. The other side gives $2H_2$. Hence at least $\gg M H_*$ distinct ordered pairs $a,b$ satisfy (5).

Choose a maximal list of the popular prediction values at mutual distances greater than $2(1/8+4r)$. Their lists in (5) are disjoint, so there are $O(M/H_*)$ values in the list. Every hit at a popular prediction therefore has its original quotient within
$$
                     1/8+2(1/8+4r)=7/16
$$
of a listed value. Apply §2 to the union with its cap $H$. This is a contradiction, proving (3).

## 5. Conjugation of commutators

Use [chart corners §§1–3](chart-corners.md) on a dense metric piece at tolerance $\eta=1/256$ under $C_0+C_1=o(n^3)$. In the choice of classes take a maximal $5\eta$-separated family of row quotients instead of $1/16$. The only lower bound needed there is $5\eta>4\eta$. The classes are still $O(n)$ in number and their two matching rules still hold. Denote the class centre by $d$, and set
$$
  E_j=X_{p_j}^{-1} X_{x_j},\qquad D_i=Y_{l_i}^{-1}Y_i,\qquad
  U_j=X_{x_j}^{-1}d^{-1} X_{x_j},\qquad T_{jj'}=U_j^{-1} U_{j'} .
$$
Here $E_j\simeq_{5\eta} U_j$. The element $T_{jj'}$ is a conjugate of a commutator. For instance, writing $x=X_{x_j}, y=X_{x_{j'}}$, one has
$$
                  xT_{jj'}x^{-1}=d (xy^{-1}) d^{-1}(xy^{-1})^{-1}.
$$

Over all classes there are $\gg n^4$ ordered pairs of records at a common $v$ by Cauchy. In this count each ordered colour pair in a class has at most $n$ choices of $v$. The sum of the three-test charges in (1) is $o(n^4)$ by chart corners (4). Therefore the conclusion of (3) holds in total with error $o(n^4)$, by selecting a contrary class with many hits and charge $o(n^3)$ if it fails. The prediction may depend on $d$.

The two multiplication laws in (2) give
$$
      D_i^{-1} D_{i'}\simeq_{4r+10\eta} Z_v^{-1}T_{jj'} Z_v .
$$
Since $4r+10\eta+1/20<1/8$, we have proved
$$
 \#\{(d,j,j',v)\text{ in these pairs}:
      Z_v^{-1}T_{jj'} Z_v\simeq_{1/20} P_d(j,j')\}=o(n^4) .      \tag{6}
$$
In particular on $\gg n^3$ triples $(d,j,j')$ with linear common support, the conjugates require a diverging number of balls of radius $1/20$ even to cover half that support. This follows by taking a sufficiently slow diagonal in the fixed-list version. The conclusion persists on every positive-density restriction of the original piece.

**Consequence.** A positive-density piece cannot take values in a bi-invariant metric group of nilpotency class at most two, or even in a family in which every commutator has conjugacy orbit covered by boundedly many balls of radius $1/20$. In the class-two case take $P_d(j,j')=T_{jj'}$. The conclusion uses only the two subcubic equal-cross bounds in a single orientation. It does not impose a rate on them. By [half cap §7](half-cap.md) it applies in particular at half density with $N=o(n^3)$. It excludes such charts on **any** dense submark, without any graph of exceptional label pairs.

The argument does not prove that the metric pieces in the general inverse theorem have these properties. In particular, if the commutators need not be central, conjugation in (6) cannot simply be dropped.

## 6. Finite accounting

[DATA] [Checks](code/check_codex_quotient_predictions.py) on 96 classes of masked Heisenberg and symmetric group tables passed with 9,781 predictions, including 3,106 cases of unequal scales and 6,489,933 replacement triples. There were 214,949 exact checks of central commutators and 76,360 cases on the symmetric groups where dropping conjugation gave an incorrect prediction. The script also checks error radii and separated-axis perturbations in a central coordinate. It does not test the asymptotic removal implication (1) or supply a model with that hypothesis.
