# Gluing the punctured binary coordinates at the nonsail endpoint

[PROOF, provisional, independent review requested.] This addresses the question after [binary lift thresholds §8](binary-lift-thresholds.md). The single-Pasch lemma and the passage to one chart per base point are deterministic. The application to randomly relabelled Latin fillings uses the earlier bounded-fibre comparison. The first proof of the case $m=3$ in §3 is an exact finite verification. For $m\ge7$ the argument does not require enumeration.

## 1. The endpoint and its possible forms

Let $V=\mathbb F_2^d$, $n=|V|-1\to\infty$, $G=\mathbb F_2^k$, $q=|G|$, $m=q-1$ with $k\ge2$ fixed. The $n$ nonzero base points carry sets $A_x$ of $m$ physical tags each. A line is $\{x,y,x+y\}$ for distinct nonzero $x,y$. Put a subset of the tag triples on every line, with the three roles given by its three points. Assume

1. Except on $o(n^2)$ lines its tag table is a restriction of binary addition with one nonzero vector deleted from each copy as in binary lift thresholds §8. Equivalently, on each such line $L$ one may separately identify each tag set with $G^*=G\setminus\{0\}$ by bijections $a_{L,x}$, with the table given by
$$
                        \sum_{x\in L}a_{L,x}(t_x)=c_L\ne0.         \tag{1}
$$
Indeed translating the omitted vector to zero in all three roles gives this description, and translation back reverses it.
2. On all but $o(n^3)$ base Pasches, no assignment of permitted triples agrees at five of the six intersections and disagrees at the sixth. We call such a disagreement a split.

Then there are injections $\ell_x:A_x\to G$, one per point, such that outside $o(n^2)$ lines the tables are **exactly**
$$
                        \sum_{x\in L}\ell_x(t_x)=0.               \tag{2}
$$
The omitted values $g(x)\in G\setminus\ell_x(A_x)$ satisfy
$$
                       g(x)+g(y)+g(x+y)\ne0                       \tag{3}
$$
on all but $o(n^2)$ lines. Conversely every such family of injections gives no splits under (2) and the maximum table size on all lines satisfying (3). There are many choices of the missing function. A constant nonzero value is one possibility. Taking values in a fixed affine hyperplane avoiding zero also works. A common fixed omission is not part of the conclusion.

## 2. A single Pasch with one puncture at each incidence

Number the four blocks $1,2,3,4$ so the six points are indexed by edges of $K_4$. For each edge $ij$ let $\phi_{ij}$ send the chart at line $i$ to that at line $j$ on the same point. Extend by $\phi_{ij}(0)=0$. Thus $\phi_{ji}=\phi_{ij}^{-1}$, and the constants in (1) are written $c_i$.

**Local lemma.** Suppose no split exists and all four tables have (1). Every $\phi_{ij}$ is linear and
$$
                   \phi_{rj}\phi_{ir}=\phi_{ij}                  \tag{4}
$$
for distinct $i,j,r$ (composition acts right to left). Identify the four copies of $G$ by these maps. The four transported constants sum to zero. Conversely these conclusions preclude any split by summing the four equations.

First suppose $q\ge8$. Choose distinct indices $i,j,r,s$ and allow the split at $ij$. At the point $rs$ use $c_r$ in chart $r$. Write $x$ for the value on $ir$ in chart $i$, and $y$ for that on $is$ in the same chart. Thus the value supplied on $rj$ in chart $j$ is
$$
                       f(x)=\phi_{rj}\phi_{ir}(x).
$$
The value on $sj$ in chart $s$ must be $c_s+\phi_{rs}(c_r)+\phi_{is}(y)$. Put $z=c_i+y$, $p=\phi_{ij}$ and
$$
           H(z)=c_j+\phi_{sj}\big(c_s+\phi_{rs}(c_r)
                                            +\phi_{is}(z+c_i)\big).
$$
The maps $p,f$ are permutations fixing zero and $H$ is a permutation. There is a set $Z$ of size at least $q-2$ where $y\ne0$ and the supplied value on $sj$ is nonzero. The no-split hypothesis then says
$$
  p(x+z)=f(x)+H(z)
   \qquad(z\in Z,\ x\ne 0,\ x\ne z,\ f(x)\ne H(z)).                \tag{5}
$$
The two last exclusions are precisely the missing outputs at the permitted split. There is no assumption on the relation between the two exceptional values of $z$.

### 2.1 Recovering the composition from its derivatives

Fix $h\ne0$. For every $z,z+h\in Z$ compare (5) at $(x,z)$ and $(x+h,z+h)$. On the $q-2$ choices $x\notin\{0,h\}$ this gives
$$
               f(x)+f(x+h)=H(z)+H(z+h)
$$
apart from at most three exceptions, namely $x=z$ and the two excluded output values. The left side is constant on pairs $\{x,x+h\}$. Among the $q/2-1$ pairs avoiding zero, at most **one whole pair** can lie in those three exceptions. Thus the right side is a strict majority value independent of $z$, even at $q=8$. Denote it by $B(h)$, with $B(0)=0$. For each $x\notin\{0,h\}$ at least one $z$ realizes the comparison, since at most four values are lost from $z,z+h\in Z$ and at most three more from the displayed exceptions. We have
$$
                 f(x)+f(x+h)=B(h)\quad(x,x+h\ne0).
$$
Choosing a start with $x,x+h,x+h+h'\ne0$ proves additivity of $B$ by telescoping. Its nonzero differences cannot vanish by injectivity of $f$. Consequently $B$ is invertible and $f$ agrees with $B$ plus a constant on $G^*$. Their images of $G^*$ both omit zero, forcing that constant to vanish. Hence $f=B$ everywhere. Also $H(z)=f(z)+b$ on $Z$ for some $b$.

Set $d=f^{-1}(b)$. For every $w\notin\{0,d\}$ take $z\in Z$ with $x=w+z\ne0$. All the conditions of (5) hold, so $p(w)=f(w+d)$. Since $p$ fixes zero and is bijective, the result is
$$
                 p=fT_d,\qquad
 T_d(w)=\begin{cases}w &w=0\text{ or }w=d,\\ w+d &\text{otherwise}.\end{cases}   \tag{6}
$$
Take $T_0=I$. For $d\ne0$ this permutation is an involution and is nonlinear, since the sum of two different nonzero arguments away from $d$ can also be chosen different from $d$. The decomposition in (6) is unique. If $fT_d=f'T_{d'}$, the two affine maps $f(w+d),f'(w+d')$ agree outside at most three points and hence on more than half the space. Distinct affine maps cannot do so. In particular $f$ in the path through $r$ does not depend on which third line was used.

### 2.2 Eliminating the apparent nonlinear alternative

The product around the triangle $i,r,j,i$ based at $i$ equals $p^{-1}f=T_d$. Reading the same triangle backwards gives its inverse, the same $T_d$, now calculated with the direct edge $ir$ in place of $ij$. Thus the direction is a common $d_i$ for all edges leaving $i$. Write $\phi_{ij}=L_{ij}T_{d_i}$ with $L_{ij}$ linear. Inversion and uniqueness in (6) give $d_j=L_{ij}d_i$ and $L_{ji}=L_{ij}^{-1}$. On one hand (5)–(6) give $\phi_{rj}\phi_{ir}=L_{ij}$. On the other hand $T_{d_r}L_{ir}=L_{ir}T_{d_i}$, so the same product is $L_{rj}L_{ir}$. The linear maps therefore compose consistently around every triangle.

Change coordinates linearly at each vertex to make all $L_{ij}$ the identity. All $d_i$ become a single $d$. Suppose $d\ne0$. Then all transitions are $T=T_d$, and (5)–(6) require $H(z)=z+d$ on $Z$, since now $f=I$. With $a=c_s+T(c_r)$ this says
$$
             T(T(y)+a)=y+c_i+c_j+d
             \qquad (y\ne0,\ T(y)\ne a).                          \tag{7}
$$
Take $y$ avoiding $0,d$ and the preimages of $a,a+d$ under $T$. Then $a=c_i+c_j+d$. If $a\notin\{0,d\}$, taking $y=d$ in (7) gives $a=d+a$, impossible. It follows for every pair $r,s$ that all four $c_i$ are in the same coset of $\{0,d\}$. If it is the zero coset they are all $d$, giving $a=0$ and $c_i+c_j+d=d$. Otherwise $a=c_s+c_r+d$ gives $\sum_i c_i=0$.

In the latter case set the three edges not incident to vertex 1 to $d$ on both ends. Each of vertices $2,3,4$ then supplies its own $c_i$ on its edge towards 1. At 1 these arrive as $c_i+d$ and sum to $c_1+d$. Change just one arrival by $d$ at 1. It stays nonzero and now gives the required sum, creating a split. This contradiction proves $d=0$. Now (4) holds, and (5) with identity transitions and $b=0$ gives $\sum_i c_i=0$ in the common chart.

## 3. The four-letter case

At $q=4$ every permutation fixing zero is linear, since the sum of two distinct nonzero letters is the remaining nonzero one. Make all three transitions from vertex 1 the identity by independent linear changes of charts. The remaining three oriented maps have $6^3$ possibilities, and there are $3^4$ lists of nonzero constants. The following test is exhaustive. For each of the six choices $ij$ of split and each of $3^3$ choices of $v,x,y\ne0$ on $rs,ir,is$ in charts $r,i,i$, compute
$$
 \begin{aligned}
 A&=c_r+v+\phi_{ir}(x),&
 B&=c_s+\phi_{rs}(v)+\phi_{is}(y),\\
 Z&=c_i+x+y,& W&=c_j+\phi_{rj}(A)+\phi_{sj}(B).
 \end{aligned}
$$
A split occurs precisely when $A,B,Z,W$ are all nonzero and $\phi_{ij}(Z)\ne W$. The inputs and these four outputs cover every possible assignment with that permitted split by solving the two other lines first. In the [integer check](check_pasch_charts_gluing.py) precisely 21 of the 17,496 systems survive. They are exactly the identity remaining transitions with zero sum of constants. This proves the local lemma also at $q=4$ subject to the finite check. The same code tests (6) independently at $q=8$, with 151,200 normalized pairs of permutations. Eight pairs pass the incidence test for at least six arguments, including seven nonlinear exceptions. All $7^4$ constant lists in the normalized exceptional case admit splits. These latter computations are not required for the proof at $q\ge8$.

**Kernel check.** [PaschPuncture.lean](PaschPuncture.lean) independently checks the finite implication after additionally setting $c_1=1$ by a common linear change of coordinates. It numbers vertices from zero and uses only the splits at 01 and 02. Codes 0 through 5 are the lexicographically ordered permutations of the three letters. For transitions $a,b,c$ from 2 to 1, 3 to 1 and 3 to 2, the arguments for the two splits are respectively $(a,b,c^{-1})$ and $(a^{-1},c,b^{-1})$. The six kernel decisions cover all $6^3\,3^3=5832$ normalized inputs. Lean 4.36.0 verified Ramsey.PaschPuncture.normalized with only propext, Classical.choice and Quot.sound. This covers the finite Boolean implication, not the coordinatization or asymptotic transfer.

## 4. From incidence charts to vertex charts

Here is a quantitative version with absolute constants. Suppose $d\ge3$. Let $\beta$ be the fraction of base Pasches containing a line that fails (1) or admitting any split. A uniform line of a uniform Pasch is uniform among lines by linear symmetry. Thus the fraction of defective lines is at most $\beta$, and under §1 we have $\beta=o(1)$. Choose the charts on every good line, arbitrarily completing the choices by bijections on all others.

At a base point $x$, two incident lines give two bijections of $A_x$ to $G^*$. Call them equivalent if the transition is linear after fixing zero. This is an equivalence relation. A uniform ordered pair of distinct incident lines at a uniform point has the distribution obtained by choosing two different lines in a uniform Pasch. Indeed any such pair spans a Fano plane and the group acts transitively on the pairs, or one can use their common point and one more generator from each as an ordered basis. By §2–3 the mean failure probability is at most $\beta$. At each $x$ choose a representative $u_x$ of a largest class. The mean fraction of incidences outside the chosen class is at most $\beta$, since the collision probability of the class under two independent draws is at most the largest class mass, and equal draws never fail. Thus outside at most $4\beta$ of all lines, (1) holds with
$$
                     a_{L,x}=A_{L,x}u_x,\qquad A_{L,x}\in GL(G).
$$
Choose identity matrices for all incidences of exceptional lines. On ordered pairs of distinct nonzero points put $T_{xy}=A_{L,y}^{-1}A_{L,x}$ using their line, and $T_{xx}=I$.

A noncollinear triple $x,y,z$ determines three lines and the fourth $\{x+y,y+z,z+x\}$ of a Pasch. At each of the three shared points the chart transition is the product of the matrix of the receiving line with the inverse matrix of the sending line. Multiplying around the triangle and using (4) gives
$$
                       T_{yz}T_{xy}=T_{xz}.                       \tag{8}
$$
This holds whenever the Pasch and the three lines used are good. The displayed identity is automatic on a single line and with repetitions. For a uniform ordered triple of nonzero points, failure costs at most $\beta+3\cdot4\beta=13\beta$. Indeed conditioned on noncollinearity the induced Pasch is uniform by the transitive action on independent triples and on Pasches, and each of the three lines is uniform.

Fix one anchor $p$ such that at most a $13\beta$ fraction of ordered pairs $x\ne y$ fail (8) at $z=p$, using the same conditional estimate with the restriction $x\ne y$. Put $B_x=T_{xp}$. Then $B_yT_{xy}=B_x$ except on these pairs. At most $39\beta$ of all lines contain any pair failing this last identity, since failure is symmetric. Outside at most $43\beta$ of all lines in total the matrices $B_x A_{L,x}^{-1}$ are therefore one common matrix $D_L$ on that line. In terms of the single vertex bijection $v_x=B_xu_x$, we have
$$
                \sum_{x\in L}v_x(t_x)=b_L,\qquad b_L=D_Lc_L\ne0.   \tag{9}
$$
On exceptions prescribe $b_L$ arbitrarily. On any good Pasch all of whose lines satisfy this construction, the $D_L$ identify the charts exactly across the six points, so the four $b_L$ sum to zero. The exceptional Pasch fraction for this last test is at most $173\beta$.

## 5. Removing the line constants

Extend $b$ to a function $F$ on $V^2$ by $F(x,y)=b_{\{x,y,x+y\}}$ for independent $x,y$, and zero otherwise. Then $F(x,y)=F(x,x+y)=F(y,x)$ everywhere. The failure probability $e$ of
$$
                 F(x,y)+F(x+y,z)=F(y,z)+F(x,y+z)                 \tag{10}
$$
is at most $173\beta$. On an independent triple these four lines are a uniform Pasch. On a dependent triple (10) holds by the line symmetries, including any zero argument.

The proof of [signed stability §2](signed-stability.md) applies directly to the whole vector space $G$ as coefficient group. We give the details to avoid losses depending on $k$. On $V\times G$ let $T_x(t,u)=(x+t,u+F(x,t))$, and let $Q_b$ add $b$ to the second coordinate. The $T_x$ commute with all $Q_b$. In normalized Hamming distance put
$$
       d(x,y)=\operatorname{dist}(T_xT_y,Q_{F(x,y)}T_{x+y}),
             \qquad e_x=\mathbb E_y d(x,y).
$$
Then $\mathbb E e_x=e$. For each $x$ choose $a+b=x$ with $e_a+e_b\le6e$ minimizing $d(a,b)$ among such choices. At least two thirds of the decompositions qualify (all when $e=0$). Put $S_x=Q_{F(a,b)}T_aT_b$ with $S_0=I$ by taking both letters zero. Thus $\mathbb E_x\operatorname{dist}(S_x,T_x)\le3e/2$.

For a word of these $T$ letters with sum $w$ and arbitrary $Q$ shifts, the product on the right with $T_t$ at uniform $t$ differs from some $Q$ shift of $T_{w+t}$ by at most the sum of letter costs $e_a$ in mean distance. Indeed substitute from right to left, using that each intermediate argument is uniform and shifts commute. Apply to $S_xS_y$ and $S_{x+y}$ at the same $t$. By right invariance the distance of $S_xS_y$ to the nearest shift of $S_{x+y}$ is at most $18e$ for every $x,y$. For $e<1/72$ the nearest shift $C(x,y)$ is unique since distinct shifts have distance one. It is zero on the axes. Comparing the two bracketings on three letters gives (10) exactly for $C$ because $4\cdot18e<1$. If $C(x,y)\ne F(x,y)$ then $\operatorname{dist}(S_xS_y,Q_{F(x,y)}S_{x+y})\ge1-18e$. Its mean is at most $e+3(3e/2)$. Consequently $\Pr(C\ne F)\le(22/3)e$.

The cocycle identity gives $C(x,x)=C(x,y)+C(x,x+y)$, so $\Pr_x(C(x,x)\ne0)\le (44/3)e<1/4$. The group on $V\times G$ defined by $C$ has central subgroup $G$ and elementary abelian quotient $V$. Its commutator is bilinear on the quotient, by centrality and independence from the choice of lifts. Therefore the square map $x\mapsto C(x,x)$ has affine derivatives. If $C(h,h)\ne0$, its derivative at $h$ is nonzero at zero, hence nonzero on at least half the space, contradicting the preceding support bound. The group has exponent two and is a binary vector space. Lifting a basis gives a linear section $x\mapsto(x,g(x))$, whence $C(x,y)=g(x)+g(y)+g(x+y)$.

On independent pairs the error is at most $(22/3)e$ divided by $(1-2^{-d})(1-2^{1-d})$, hence at most $12e$ for $d\ge3$. This is precisely the error fraction of lines since the corrected expression is invariant under reordering. Putting $\ell_x=v_x+g(x)$ proves (2) and (3) off at most $(43+12\cdot173)\beta=2119\beta$ of the lines when $173\beta<1/72$. At larger $\beta$ the trivial bound gives a uniform loss bound of $12456\beta$ for any $k\ge2$ in the deterministic chart assertion. Distinct shifts of $G$ have distance one even when $k$ grows. These constants do not remove the fixed-$m$ hypothesis from the earlier random model extraction.

## 6. Actual extremizers in the random extension

Take the setting of [binary lift thresholds](binary-lift-thresholds.md) with $m=2^k-1$ fixed and $N=nm$. With high probability every mark of density
$$
                    6|\mathcal A|/N^2\ge(m^2-m+1)/m^3-o(1)
$$
having $o(N^3)$ nonsail four-sets on exactly seven points differs by $o(N^2)$ actual blocks from (2) on transversal blocks, for some injections satisfying (3) on almost every line. Conversely every such rule at these densities has no nonsail seven-point sets among its marked transversal blocks. The density statement in this converse holds simultaneously for all the rules. For this bounded-size conclusion, independent relabellings with uniform single images suffice.

Indeed the support extraction and endpoint classification in binary lift thresholds §§4,5,8 give (1) outside $o(n^2)$ lines. A split costs at least one of the counted seven-tag assignments on a projected Pasch in that support. Hence the number of Pasches admitting a split is $o(n^3)$. By §§1–5, on almost every line the support is exactly (2) with (3). The probabilities differ from its indicator by $o(1)$ in mean absolute value, since mass off the support vanishes by construction and the density attains the upper bound. To pass to actual marks, include the tests on and off (2), for marked and unmarked entries, simultaneously for all families of injections. There are at most $4(q!)^n$ tests, allowed by binary lift thresholds §9. Thus the actual symmetric difference also has vanishing normalized size, including the negligible intrafibre part.

For the converse, at a line satisfying (3) exactly $m^2-m+1$ potential triples pass the sum test. Occupancy has probability $1/m$ separately at each triple. Independent bounded contributions across base blocks and a union bound over the same list give the density statement. The map $(x,t)\mapsto(x,\ell_x(t))$ is injective into a binary vector space and all selected transversal triples sum to zero there. Summing the four triples of a putative nonsail on seven points would identify the two distinct leaves. Finally any modification of $o(N^2)$ blocks affects at most $o(N^3)$ four-sets of this shape by the one-block degree bound. The assertion allows many sails.

The general study of full Latin squares maximizing intercalates includes [Intercalates everywhere](https://www.cambridge.org/core/books/abs/geometry-combinatorial-designs-and-related-structures/intercalates-everywhere/82F638DF079A1AEC43D22E520D092B6D). The argument here starts from tables with a missing letter at every incidence and tests compatibility of **different** charts on a Pasch. No external novelty claim is made.
