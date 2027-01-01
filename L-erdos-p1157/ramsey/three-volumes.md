# The mean of the three opposite-cell operators

[Provisional hand proof, independent review requested.] We obtain a positive lower bound at one quarter for the mean of the three two-point correlations, uniform over finite groups. For the physical consequence we need [crossed name mixing (1)](crossed-name-mixing.md) on the actual mark. The three-vertex representation convention also occurs in [group colours §2](../group-colours.md) of the parallel session. There the degree-three volume terms arise in a different half-density comparison involving square powers of the group elements.

**Update.** Section 8 improves the denominator to $1296$ and the physical quarter coefficient to $1/221184$ with a separate rational certificate. Sections 1–6 give a proof of the qualitative quarter result without that certificate.

## 1. Statement

Write group cells as $xyz=1$. Put the same mark $p\in[0,1]$ of mean $\delta$ on these cells in all three readings. At the $z$ pivot compare the mark at $(x,y)$ with the mark at $(xs,sy)$, with the third coordinate determined afresh and $s$ uniform independent. Take the other two comparisons by cyclic permutation. Write $q$ for the **mean** of the three product expectations. We claim
$$
       \boxed{\quad q\ \ge\
           \delta(4\delta-1)/3+\delta(1-\delta)(1-2\delta)/145200.\quad}  \tag{1}
$$
In particular at $\delta\ge1/4$ this gives $q\ge1/1548800$. At $\delta\ge0.249999$ we still have $q\ge3/10^7$.

To lift this to three independent variables put
$$
               x=ab^{-1},\qquad y=bc^{-1},\qquad z=ca^{-1}.
$$
Each cell has exactly $|G|$ preimages. For a pair of the coordinates $a,b,c$, let $T_i$ be the average of right translation by $(u,u^{-1})$ in that pair, for uniform $u$. Use $i=1,2,3$ to index the three pairs in any fixed order. The pair $(a,c)$ gives the $z$ pivot since $s=bub^{-1}$ is uniform even given the starting triple. Cyclic rotation gives both others. Thus $q=\langle p,Rp\rangle$ on the lifted space for
$$
         R=(T_1+T_2+T_3)/3,\qquad
         B=\tfrac16\sum_{i\ne j}T_i T_j.
$$
We will prove (1) for **arbitrary** marks on $G^3$ with this definition of $q$.

## 2. The joint spectrum

Decompose each coordinate into complex irreducible matrix coefficients. By Schur orthogonality the action on the right indices of a selected pair is zero for inequivalent types and the flip divided by $d$ for identical types of degree $d$, using the same basis on each copy. Therefore the following cases exhaust the possibilities.

* If the three types are not all identical at most one $T_i$ is nonzero and $B=0$. Each negative eigenvalue of $R$ here is at least $-1/6$ since degree one has no alternating pair.
* On three identical types of degree $d$, $R$ is $1/d$ times the difference of the symmetric and the alternating projections in the three right indices. Indeed subtract the two signed permutation sums divided by six. In this block $B$ averages the two three-cycles divided by $d^2$. It acts by $1/d^2$ on the symmetric and alternating subspaces.

In particular $R,B$ commute and are self-adjoint. The only possible eigenvalue below $-1/4$ is $-1/3$. Its space consists of volume tensors in the three right indices of a degree-three irreducible. Let $P$ denote its orthogonal projection, allowing the zero projection. Its range is spanned by
$$
          (a,b,c)\longmapsto
          \ell\big((\pi(a)\otimes\pi(b)\otimes\pi(c))e\big),
               \qquad e\in\wedge^3 V_\pi,\quad \dim V_\pi=3.    \tag{2}
$$
For marks lifted from $xyz=1$, invariance under common right translation would further require the determinant character to be trivial. We will not need that condition.


## 3. Multiplicity three

We first check the only exceptional multiplicity needed below. Suppose $\pi,\rho,\tau$ are irreducible of degree three and $\pi\otimes\rho$ is three copies of $\tau$. Then $\rho$ is a character twist of $\pi$.

Indeed with characters $\chi_\pi,\chi_\rho$,
$$
  9=\mathbb E|\chi_\pi|^2|\chi_\rho|^2
       \le(\mathbb E|\chi_\pi|^4\mathbb E|\chi_\rho|^4)^{1/2}
       \le9 .
$$
Equality uses $|\chi_\pi|,|\chi_\rho|\le3$ and their square means one. Thus the absolute characters coincide, taking only values zero and three. The common support $H$ is the scalar preimage in both unitary representations. It has index nine. The same scalar preimage holds for $\tau$ by the character identity. The quotient $G/H$ is noncyclic since otherwise each image would be abelian. It is the elementary abelian group of order nine.

In each representation commutators are now scalar, with scalar a cube root of unity by the determinant. This gives a well-defined alternating bicharacter on $G/H$ by centrality, nontrivial since the representation is irreducible of degree greater than one. The bicharacter of $\tau$ is the product of those of $\pi,\rho$. There are just two nontrivial alternating bicharacters, inverses of each other, determined by the value on a basis pair. Hence those of $\pi$ and $\rho$ agree. The action on $\operatorname{Hom}(V_\pi,V_\rho)$ given by $A\mapsto\rho(s)A\pi(s)^{-1}$ has trivial commutators. A character line in this action gives a nonzero intertwiner from a twist of $\pi$ to $\rho$, proving the assertion.

## 4. A product identity for volume tensors

For $W_1,W_2$ in the range of $P$,
$$
              RB(W_1W_2)
                    \ \in\ \bigoplus_{d=1}^9 \ker(R-I/d).         \tag{3}
$$
In particular $\mathbb E W_1 W_2 W_3=0$ for any three such functions, since $RB$ has nonzero multiplier at $-1/3$ and the space is closed under conjugation.

For a proof take generators (2) with representation spaces $U,V$. Regroup the right vector as an element of $D^{\otimes3}$ with $D=U\otimes V$ of dimension nine. This vector is **symmetric** in the three copies of $D$, since it comes from two volume tensors. Decompose the unitary representation on $D$ into isotypic summands $A\otimes M$, with $A$ irreducible and $M$ the multiplicity space. By §2, $RB$ kills all terms except those with a common type in the three copies. There it kills everything except the symmetric and alternating sectors on the three copies of $A$.

A nonzero alternating sector in $A^{\otimes3}$ would require a simultaneous alternating sector in $M^{\otimes3}$ by symmetry of the full right vector. More explicitly the projected vector is fixed by the simultaneous permutations of the $A$ and $M$ factors, so on its alternating $A$ part the permutations of $M$ alone act by the sign. Thus $\dim A,\dim M\ge3$. Both must be three, and $D$ would be three copies of $A$.

Use §3 to identify $V$ with $U$ up to a character twist. The factor interchange $S$ in $D$ under this identification commutes with the group action, so it acts as $I_A\otimes S_M$. Its negative space is the alternating square of a three-dimensional space, of dimension three. Hence $S_M$ has exactly one negative eigenvalue with multiplicity one, and has determinant $-1$. On the other hand $S^{\otimes3}$ fixes the original right vector, since it exchanges two proportional volume tensors. Its action on $\wedge^3 A\otimes\wedge^3 M$ is $-1$. This excludes that component as well. The remaining symmetric components have eigenvalue $1/d$ with $d=\dim A\le9$. This proves (3). It also explains why symmetry of the full right vector alone would not have sufficed in a tensor product with multiplicities.

## 5. A bounded operator and the scalar gap

Put
$$
      J=-27RB\prod_{d=1}^9\frac{I-dR}{1+d/3},
         \qquad H=I-J .
$$
This self-adjoint operator $J$ kills constants, fixes the $-1/3$ space and kills $W^2$ whenever $PW=W$, by (3). We have
$$
       \|J\|_{\infty\to\infty}
            \le27\prod_{d=1}^9\frac{1+d}{1+d/3}
            =531441/22,\qquad
       \|H\|_{2\to2}\le2.
$$
The first bound uses that $R,B$ are Markov operators. For the second, on matched alternating sectors of dimension parameter $r\ge3$ the multiplier of $J$ is
$(3/r)^3\prod_{d=1}^9(1+d/r)/(1+d/3)\in[0,1]$.
On a matched symmetric sector it vanishes for $r\le9$ and is bounded in absolute value by $(3/r)^3$ for $r>9$. All other sectors are killed by $RB$.

Take a Boolean mark, $f=p-\delta$, $W=Pp$, $Z=f-W$, $V=Jp=f-HZ$. Then
$$
     \|Z\|_2^2/12\le q-\delta(4\delta-1)/3
$$
by §2. Since $J1=0$ we have $\|V\|_\infty\le531441/44$ by applying $J$ to $p-1/2$. Exactly as in [two-arm wedge (8)](two-arm-wedge.md), expand $\mathbb E W^2V=0$ using $f^2=(1-2\delta)f+\delta(1-\delta)$. This gives
$$
 \begin{split}
 \delta(1-\delta)(1-2\delta)
     &=2(1-2\delta)\|Z\|_2^2+\mathbb E(1-2p)Z\,HZ-\mathbb E VZ^2\\
     &\le(2(1-2\delta)+2+531441/44)\|Z\|_2^2
       \le12100\|Z\|_2^2 .
 \end{split}
$$
This proves (1). For fractional marks on $G^3$ independently round on $(G\times C_N)^3$ with the prescribed probabilities pulled back from $G^3$. Each of the three edge averages has expectation within $1/(|G|N)$ of its target since distinct positions round independently. The random density tends to its target in square mean. Take expectations in (1) and pass to the limit. The rounded functions need not descend to group cells, the reason for using the full three-variable space in the proof.


## 6. Four colours with an ordinary count hypothesis

In [crossed name mixing §1](crossed-name-mixing.md) suppose a partial Latin table $E$ has density $\delta$ on sides of order $n=mh$ with balanced group names of order $m$. Invert the output names so that $xyz=1$. At each name cell put
$$
      p(x,y,z)=\#\{\text{actual triples in the indicated name cell}\}/h^2 .
$$
Each of the three two-coordinate shadows gives **exactly the same function** under this identification, since a pair determines the third name and no physical pair is repeated. Also the ordinary count $\mathcal N$ is unchanged by permuting axes. It counts assignments to the twelve edges of a three-dimensional cube with each edge direction assigned one part, requiring the three incident values at every corner to form an entry. Permuting cube coordinates gives the bijections including repetitions, as in [named lifts §1](named-lifts.md).

Write $Q_i$ for the three ordered physical occupied-square counts, including coincidences. Average [crossed name mixing (6)](crossed-name-mixing.md) to obtain
$$
     \frac{\sum_i Q_i}{3n^3}\ge\delta^2 q-b_* .
$$
At $\delta\ge1/4$ this gives
$$
           \max_i Q_i/n^3 \ \ge\ 1/24780800-b_* .               \tag{4}
$$
Therefore on any sequence of such lifts four-coloured on the full table, a largest colour gives $\Omega(n^3)$ distinct monochromatic four-sets on at most seven physical vertices if **that colour** has
$$
             \epsilon=(\mathcal N/n^4-m\delta^8)/k=o(1),
$$
where $k$ counts the conjugacy classes of the group. Indeed $b_*=o(1)$ by its second branch. A sufficiently small positive constant also suffices. Coincidences cost $O(n^2)$ and each set has only bounded multiplicity. For a fixed finite palette the density hypothesis alone also suffices for the two-point conclusion (1) on any colour of density at least one quarter, without any condition on $\mathcal N$.

This argument needs at least one successful orientation and does not specify which one. The prescribed-pivot alternative in [diagonal cost](diagonal-cost.md) has a higher density threshold. Neither result proves four-colour supersaturation on unrestricted group tables, arbitrary balanced lifts, or arbitrary Steiner systems.

## 7. Verification

[Scalar checks](ThreeVolumes.lean) cover five declarations on Lean 4.36.0, with only propext, Classical.choice and Quot.sound. These verify the norm constant, the scalar step from the two energy inequalities, monotonicity on $[1/5,1]$, the quarter bounds and the lower endpoint at $0.249999$. They do not formalize §§2–4 or the physical comparison.

[Integral checks](check_volume.py) use 16 finite group tables. On the cell space they verify 2,880 coordinate changes and test the $-1/3$ projector by polynomial elimination. In the five tables with nonzero bottom space they check 45 products including squares, testing the raw annihilator in §5 and zero cubic identities. These cases include the unitriangular group of order 27, where multiplicity three matters. The samples do not exhaust the coefficient spaces or check all groups.


## 8. A stronger bound by two approximations

[Provisional hand proof with a finite scalar certificate.] In (1) we may replace $145200$ by $1296$. Consequently
$$
   q\ge 2\cdot10^{-6}\quad(\delta\ge .24979),\qquad
   q\ge 1/13824\quad(\delta\ge1/4).
$$
In (4) this replaces $1/24780800$ by $1/221184$, with exactly the same error term and scope.

For a finite list $S$ write $F_S(t)=\prod_{i\in S}(1-it)/(1+i/3)$ and define
$$
        K=F_{1,2,3,-5,24}(R),\qquad
        M=-27 RB F_{1,2,3,-17/4}(R).
$$
Both operators kill constants and act as one on the volume space. Retain the **exact** $J$ from §5 in the product identity. We use $K,M$ only in estimating $\mathbb E VZ^2$.

Let $\eta=\|Z\|_2$, $Z_K=Kp-W$, $Z_M=Mp-W$ and $U=V-Kp$. We will use
$$
\begin{array}{lll}
 \|Kp\|_\infty\le47, & \|Mp\|_\infty\le609, & \|U\|_\infty\le12126,\\
 \|Z_K\|_2\le.216\eta, & \|Z_M\|_2\le.048\eta, &\|U\|_2\le.12\eta .
\end{array}                                                       \tag{5}
$$
In the first row expand the polynomials, retain the common Markov factor $RB$ where present, and subtract $1/2$ from $p$. Half the absolute coefficient sums for $K,M,J$ are $3693/80,121743/200,531441/44$, respectively.

For the second row, $Z_K=KZ$, $Z_M=MZ$, $U=(J-K)Z$. On matched symmetric or alternating sectors with $R=t$, use
$$
     k(t)=F_{1,2,3,-5,24}(t),\quad
     m(t)=-27t^3 F_{1,2,3,-17/4}(t),\quad
     j(t)=-27t^3 F_{1,\ldots,9}(t).
$$
The possible nonzero $t$ on $Z$ here are $1/d$ for $d\ge1$ and $-1/d$ for $d\ge4$. In the other sectors set $m=j=0$ and use $k$ unchanged, for $t=0,1/(3d)$ with $d\ge1$ or $-1/(3d)$ with $d\ge2$.

[The rational certificate](check_volume_cost.py) checks $|k|,|m|,|j-k|$ on all these nonzero arguments of magnitude above $.01$. It uses 260 cases with maxima
$$
     441/2048,\quad 91854/1953125,\quad 7541955/67108864,
$$
respectively. For $|t|\le.01$ sum the absolute values of the coefficients times $.01$ to their respective degrees, using the sum of the two bounds for the difference. These upper bounds also fit (5). This finite computation only needs scalar arithmetic and the spectral list of §2.

Now write
$$
    \mathbb E V Z^2=\mathbb E (Kp) Z^2+
       \mathbb E U(Z^2-Z_K^2)+\mathbb E U(Z_K^2-Z_M^2)+\mathbb E UZ_M^2 .
$$
For each difference of squares use the infinity norm for the difference of the two roots and Cauchy on the remaining factors. In particular $Z-Z_K=f-Kp$ and $Z_K-Z_M=Kp-Mp$ cost at most 48 and 656, respectively. The other two terms of the cubic identity in §5 cost at most $4\eta^2$. Thus the whole right side costs at most
$$
 \big[4+47+.12\cdot48(1+.216)+.12\cdot656(.216+.048)
                            +12126\cdot.048^2\big]\eta^2
       \le108\eta^2 .
$$
The energy loss is still 12. This proves the claimed denominator $1296$ and the rounding and transfer are unchanged. The five additional declarations in the Refined namespace of [ThreeVolumes.lean](ThreeVolumes.lean) check this budget and the resulting scalar estimates under their inputs. The spectral list and the 260 cases are not formalized there.

## 9. A single finite test for the sum over four colours

[Direct corollary.] On a full balanced lift four-coloured arbitrarily, let $E_c$ denote the individual colours. A sufficient condition for a largest colour to satisfy $\max_i Q_i(E_c)/n^3>1/442368$ is
$$
             \sum_{c=1}^4\mathcal N(E_c)/n^4
                         \le m/4^7+10^{-43}k.                      \tag{6}
$$
This is the count of monochromatic ordinary cubes, including repeated vertices, in the $n^4$ units. The constant here is deliberately conservative.

In fact let $d\ge1/4$ be the density of any largest colour and $r=1/13824$. By the support bound on each colour and convexity of the eighth power, the sum on the left minus $m/4^7$ is at least the excess $\Delta$ of this colour. If every pivot in this colour has $Q_i/n^3\le1/442368=r/32$, then by §8 and the averaged comparison, $b_*\ge d^2 r/2$. By the second branch of its definition with $e=\Delta/k$,
$$
       d^8r^4/16\le 3\big((d^4+\sqrt e)^2-d^8\big),\qquad
       e\ge d^8(\sqrt{1+r^4/48}-1)^2
            \ge \frac1{4^8\,144^2\,13824^8}>10^{-43}.
$$
The second lower bound uses $\sqrt{1+s}-1\ge s/3$ at $s=r^4/48$. This proves (6). In particular $m/4^7+o(k)$ as an upper bound suffices asymptotically. The argument does not require the colour densities as inputs.

For comparison, [balanced tag refinements](tag-refinement.md) with $\ell=4$ on a full host give a sum $(1+o(1))m/4^6$ under their asymptotic hypotheses. This is four times the leading benchmark and all four colours can still have cubic counts. Thus (6) is sufficient only. The much weaker statement about the **uncoloured** count does not imply (6).

