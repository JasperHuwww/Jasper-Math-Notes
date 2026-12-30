# Changing one projected matching at a time in Latin lifts

[PROOF, provisional hand proof] We give a sufficient condition for cubic counts with arbitrary marks in a full Latin lift. It applies to the large internal tables of [circle stars](circle-stars.md), where it removes the entire $q^2$ loss in (12). The new input is compatibility of the internal Latin tables as one varies one projected coordinate. The proof uses the elementary four-test comparison also used for groups in [product steps §2](ramsey/product-steps.md).

## 1. Definitions

In a full Latin table with parts $X,Y,Z$ of order $n$, at the $Z$ pivot draw a uniform label and two independent uniform rows, taking the two matched columns. In a mark $F\subset X\times Y$ let $p(F)$ be the probability that **all four** positions are in $F$, including repeated pairs. Write (D) for the property of a family that
$$
          |F|/n^2\ge\delta>0\quad\Longrightarrow\quad
                    p(F)\ge c(\delta)>0
$$
uniformly in the family. We use nondecreasing lower bounds. For four unrelated tests $F_{00},F_{01},F_{10},F_{11}$, the probability of passing them in the specified positions is at least $c(\delta)$ whenever their intersection has density at least $\delta$. Just use that intersection as the common mark. If the tests depend on other data and the **mean** density of their intersection is at least $\delta$, then by conditioning the mean probability of passing is at least
$$
               \Phi_c(\delta)=(\delta/2)c(\delta/2).             \tag{1}
$$
This holds if the tables also vary, with uniform (D).

Take a base $B=\prod_{i=1}^k B_i$ of a bounded number $k$ of full Latin factors. Use lower case $x,y,z$ for base rows, columns and labels. Above each of their points use a set of size $b$. A lift with product base has table
$$
             ((x,u),(y,v))\longmapsto
                           (B(x,y),L_{xy}(u,v))                  \tag{2}
$$
for arbitrary Latin tables $L_{xy}$ of order $b$. Identify each internal alphabet with $[b]$ by any fixed bijection depending on its own base point. All assertions below refer to the displayed pivot.

Suppose that, for each $i$, fixing all base row and column coordinates except $i$ gives an array of the form
$$
              L_{xy}(u,v)=C(\alpha_{x_i}(u),\beta_{y_i}(v)).
                                                                    \tag{3}
$$
Here $C$ is an arbitrary Latin table and the maps are permutations. Everything on the right may depend on **all the frozen coordinates**, including both the row and the column. In particular different slices need not use the same maps or table. The output alphabet is fixed in (3). One can also choose output identifications once for each full base label before requiring (3).

**Claim.** If the factors and the internal tables $L_{xy}$ have uniform (D), so do the lifts. If the respective bounds are $c_i,c_0$, take $\Phi_{c_k}\circ\cdots\circ\Phi_{c_1}\circ\Phi_{c_0}$. It suffices that a fixed positive proportion of cells of each marked table have both the required internal bound and a fixed positive marked density, in which case the corresponding mean internal success can replace $\Phi_{c_0}$.

## 2. Proof

Start with uniform base label $z$. In each coordinate draw a uniform row and complete the match. In a subset $J$ of the coordinates draw a second independent row at the same projected label and its matched column. Elsewhere repeat the first row and column. This specifies two base cells $(x,y),(x',y')$ with common base label. For the internal coordinates always draw a uniform common internal label and two independent uniform internal rows, then use their respective internal tables to complete the columns. Test the four positions of the resulting rectangle in $F$. Denote the probability by $p_J$.

For $J=\varnothing$, the base cell is uniform and the test inside it is an ordinary internal matched square. Thus $p_\varnothing\ge\Phi_{c_0}(\delta)$. For all coordinates in $J$ the test is precisely the uniform one upstairs. We show for $i\notin J$ that
$$
                     p_{J\cup\{i\}}\ge\Phi_{c_i}(p_J).           \tag{4}
$$
Freeze the base data outside $i$. Use (3) on the first and second matched slices separately, writing the two tables as $C_0,C_1$ with their respective permutations. Draw the common internal label $w$ uniformly, draw independent uniform transformed rows $U_0,U_1$, and determine $V_0,V_1$ by
$$
                         C_a(U_a,V_a)=w,\quad a=0,1 .
$$
Freeze all these draws too. They are independent of the $i$th base experiment. If the required coordinate rows and columns are $r_a,s_a$, the internal endpoints are
$$
          u_a=\alpha_{a,r_a}^{-1}(U_a),\qquad
          v_a=\beta_{a,s_a}^{-1}(V_a).
$$
This is the actual law in (2) in either experiment. In particular one permutation for the first endpoint and a different permutation for the second are allowed even when the $i$th base coordinate repeats.

For each pair $a,b'\in\{0,1\}$, membership of the actual position with row from $a$ and column from $b'$ is now a test of $(r_a,s_{b'})$ alone. The tests use the permutations of the **two matched slices**. They do not require any reparametrization of the crossed internal tables. In the $J$ experiment all four tests are applied at one common uniform cell of $B_i$. In the $J\cup\{i\}$ experiment they are applied at the four positions of a uniform matched square of $B_i$. Apply (1) to obtain (4). Iteration proves the claim.

The identical proof in reverse order gives an upper bound on concentration for a sequence with $p(F)\to0$. If all the base factors have uniform (D) and (3) holds, then the **average** internal success tends to zero, whether or not the internal tables have (D). More generally $p_J=o(1)$ for every subset $J$. No regularity is imposed on the distribution of marks in the fibres.

## 3. A convenient source of slices

For additive factors, use base labels $x+y$ in $G=\prod_i G_i$, and internal label
$$
                     u+v+\Omega(x,y)
$$
in a finite abelian group $T$. A sufficient condition for (3) is that $\Omega$ be a sum of arbitrary functions, each term depending on subsets of row and column coordinates with **disjoint index sets**. For fixed $i$ every term then becomes a function of $x_i$ alone, of $y_i$ alone, or a constant. These translations are absorbed in (3). There is no bound on the number, range or degree of the functions. For two factors, for example, both $\Omega_1(x_1,y_2)$ and $\Omega_2(x_2,y_1)$ are allowed simultaneously. The whole table has uniform (D) by §§1–2 and the abelian input of [abelian steps §1](abelian-steps.md).

In particular, this permits every full system
$$
     x+y+z=0,\qquad u+v+w=\Omega(x,y)
$$
after separate invertible changes in the three projected alphabets and the internal alphabets, provided the displayed separated-coordinate condition holds in the chosen reading. For a different pivot one checks the condition again.

## 4. Sharp order inside the cyclic examples

Fix just one outer base triple $(i,j,s)$ of [circle stars §3](circle-stars.md). Use (8) there to identify the projected internal rows and columns as
$$
          x=(a-c_0,a),\qquad y=(d_0,d_0-e)
                    \quad\text{in } A^2 .
$$
The projected label is $x+y$ and the reading is **$t=x_2+y_1$**. With bars denoting reduction to $U=W/A\mathbf 1$ and the $D$'s also denoting their induced automorphisms, use the three further coordinates
$$
 \begin{aligned}
        u&=(D_s\bar X_1,\ p_x,\ -\bar X_2),\\
        v&=(\bar Y_2,\ -D_i\bar Y_1,\ p_y),\\
        w&=(p_z,\ \bar Z_2,\ D_j\bar Z_1).
 \end{aligned}
$$
These are separate bijections together with the respective projected pairs. Indeed the selected evaluation and the quotient determine each incident word uniquely. Reducing the three defining equations gives
$$
         w=u+v+(-\overline{R_i(t)},\overline{R_j(t)},
                                              \overline{R_s(t)}).
                                                                    \tag{5}
$$
In (5) use the appropriate section on each of the three axes. The entire vector of shifts depends on $x_2,y_1$ only. Thus §3 applies with $k=2$ to every local table, at arbitrary reading order and with arbitrary nonlinear sections. The extra odd cyclic factor in the enlargement of circle stars can be included in the internal group with zero added twist. Both other pivots follow by rotation.

It follows that in an outer table with $M$ rows in the base and $n$ total, **every** mark of density at least $\delta$ has
$$
                      Q_Z\ge c_\delta n^3/M                     \tag{6}
$$
ordered successes including repetitions at any prescribed pivot. Indeed average the local bound over the $M^2$ outer cells, whose orders are $n/M$, using that at least a $\delta/2$ fraction have internal density at least $\delta/2$. When $n/M\to\infty$ the $O(n^2)$ repetitions are negligible. In the odd examples all the local witnesses are on exactly seven points.

After the specific prolongation to every order in circle stars §6 one first discards the $o(n^2)$ new entries, applies (6) on the old table marking the deleted entries zero, and keeps the resulting seven-point witnesses. Thus (6) up to constants strengthens (12) in that note, with **no** $q^2$ in the denominator. Whenever the marks in that construction have densities at least $\delta$, they attain this lower order for the same hosts by (10)–(11) there. The same applies to the near-half digit construction. A further thinning within these hosts to density bounded away from zero cannot remove every witness.

## 5. A version for subgroups and an ordered step product

Let the base be a finite group $G$ with label $xy^{-1}$. In (2) assume $L_{xy}$ have uniform (D). Let $H_1,\ldots,H_k$ be subgroups whose group tables have uniform (D), with $k$ bounded. Assume the distribution of $h_k\cdots h_1$ for independent uniform $h_i\in H_i$ is at most $D/|G|$ at each element for a fixed $D$. One can also use uniform integrability as in [product steps §2](ramsey/product-steps.md).

For $H=H_i$, and each possible previous product $d=h_{i-1}\cdots h_1$, impose the following on each pair of left cosets $x_0 H,y_0 H$. The arrays
$$
 L_{x_0p,y_0q},\qquad L_{x_0pd,y_0qd}\qquad (p,q\in H)
$$
each have form (3) in $p,q$, with possibly different internal tables and permutations. Thus it suffices to have (3) on cosets of each $H_i$ and its conjugates by the previous products. The lift then has uniform (D).

Indeed keep base matched pairs $(x,y),(xd,yd)$ and sample internal matches at a common uniform label. On the displayed cosets use the two reparametrizations as in §2. Replacing the pair of coincident $H$-cells $(p,q),(p,q)$ by $(p,q),(ph_i,qh_i)$ preserves the base matching, and the second full base cell becomes $(xh_i d,yh_i d)$. Conditioned on all other data the four tests are functions of their respective $H$ positions, so (1) applies again. Iterate from $d=1$ and use the density bound $D$ on the final law. With uniform integrability, truncate above a fixed bound so the removed probability is less than half the iterated lower estimate.

For an abelian base it suffices that $H_1+\cdots+H_k=G$ and (3) holds on each pair of their cosets. No direct splitting is required. In particular for an additive twist $\Omega(x,y)=F(Lx,My)$, with arbitrary group homomorphisms $L,M$ out of $G$ and arbitrary function $F$ into an abelian group, the condition
$$
                             \ker L+\ker M=G
$$
suffices. Use the two kernels and absorb the shift on the single varying side of each slice.

## 6. Accuracy and output changes

For each separate application of (4), a common output bijection depending on the varied **base label** is allowed on both matched tables. Undo it before drawing the common transformed internal label. This includes a different choice of output identifications at different stages, provided the two slices use the same identification at their shared base label.

For a fixed number of stages one can also tolerate $o(1)$ disagreement in uniformly random entries of the tables with the required slice representations. For clarity, in a product stage suppose the approximating tables are full Latin and differ on an average $o(1)$ fraction of internal pairs over a uniform base cell. Each of the two matched ends of either experiment has a uniform base cell. At a fixed base cell use the same uniform internal label and internal row in the true and approximating tables. The completed columns differ with probability exactly the fraction of different entries, by bijectivity in each row. Union over the two ends gives $o(1)$ and all four mark tests then agree, since they are defined on row-column pairs. The argument for §5 also works with a uniform mean error bound at each fixed $d$, or with mean error under the stated draws of $d$. Thus the implication from vanishing final probability to vanishing initial probability survives these errors.

## 7. A formulation by simultaneous sections

The essential requirement in a product stage is a comparison of two measures. Here is a sufficient condition permitting even partial tables in the internal cells, stated for a full lift with an arbitrary subset of surviving entries. Use (2) as the ambient model. Write $\lambda_J$ for the law on the two matched ends in §2. For each stage from $J$ to $J\cup\{i\}$, draw the outside base coordinates according to that stage. For each matched slice $a=0,1$ sample a map $U_a$ from the base rows of $B_i$ to internal rows and a map $V_a$ from its columns to internal columns. The maps may be coupled and may depend on the outside data, but are chosen before the $B_i$ experiment.

Suppose that, for every two positions $(r,s),(r',s')$ matched in $B_i$, the lifted ends with internal coordinates
$$
             (U_0(r),V_0(s)),\qquad (U_1(r'),V_1(s'))
$$
are matched in the full lift. This means that each of the two sections of the slice takes an internal label depending only on the projected label, and the two functions of that label coincide. Assume the law $\lambda'_0$ obtained on repeating the projected cell dominates $c_*\lambda_J$ and the law $\lambda'_1$ obtained on taking a uniform projected matched pair is at most $C_*\lambda_{J\cup\{i\}}$, with absolute positive constants. These are inequalities on the actual pair atoms, before looking at the marks. Then
$$
       p_{J\cup\{i\}}\ge C_*^{-1}\Phi_{c_i}(c_*p_J).              \tag{7}
$$
This follows by freezing the two sections in (1). The old test has probability at least $c_*p_J$ and the new one at most $C_*p_{J\cup\{i\}}$. The marker can thus require survival of every tested cell. If the two measure comparisons have additive errors on events, subtract those errors at the respective stages. This proof also works if only marked root events have the first comparison. For (3) the two maps from §2 give both constants one.

For a concrete sufficient finite count, fix the two outside slices and use a list of $m$ pairs of synchronized sections. For each common projected cell, require every internal matched pair there to occur on at least $c_*m/b^3$ list entries. For every projected matched pair require multiplicity at most $C_*m/b^3$ on each internal matched pair. The uniform list then suffices since a fixed projected matched pair has $b^3$ equally likely internal lifts. In particular no classification of the internal Latin squares is required by (7).

## 8. Checks

[DATA] [Checker](code/check_codex_slice_transfer.py) compared both frozen readings with actual rows and columns in 129024 draws over bases of order six, including 80640 nonidentity steps. It used the cyclic and noncommutative products of orders three and two with nonlinear shifts, and detected 16128 cases where the order of multiplication matters. On the formal data of circle stars it tested (5) and the quotient identifications in 1800 completions over all three orientations with arbitrary target functions. No formal certification is claimed.
