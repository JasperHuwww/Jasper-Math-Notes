# Repeated outside private values and the middle role

[Proof modulo finite vector Ramsey, provisional, priority independent review]

## 1. Statement

Use the binary projective bases, selected Latin tables and external sum rule of [slot palettes §1](slot-palettes.md). Every point has a private alphabet of size $q$ and an independent uniform slot in a finite abelian group $G$ at every other base point. Assume $q$ bounded. The group may grow without restriction. The colour is an arbitrary function on each selected table, with access to all private data in the selected profile. No invariance under changes of private input is assumed.

* **Three colours force $\Omega_q(M^3b^3)$ monochromatic sails.**
* For four-block sets on at most seven actual points the following sufficient condition holds. Label the private alphabets and take the reduced row order on each base line. Suppose that when the two outside roles 1 and 3 have a chosen common private value, there are at most $r$ possible private outputs at role 2. The common value can vary by line. Define
$$
      B_r=\max_{0\le m\le 1/2}
                  \min\{m^2,\ r m(1-m)^2/3\}.                  \tag{1}
$$
Then $l$ colours force $\Omega_{q,l}(M^3b^3)$ such sets whenever $1/l>B_r$.

The bound applies with $r=q$ in general. With $r=1$ it gives **20 colours**, including the idempotent-free private rule $P_1+P_2+P_3=1$ in $\mathbb F_3$. With $r=2,3,4,5$ it gives respectively 10, 6, 5 and 4 colours. The binary private alphabet alone has stronger results by a separate argument in [one bit](one-bit-slots.md). For $r\ge6$ (1) gives just three. To evaluate (1), the increasing and decreasing branches meet at the smaller root of $r(1-m)^2=3m$ when $2\le r\le6$. For $r=1$ the optimum is $m=1/3$ giving $4/81$. The same proof works when the output restriction is only required on the mass of a supported family of at most $r$ outputs with probability at least $\kappa$, replacing $1/l$ by $\kappa/l$.

This concerns bounded private data, not bounded total fibre size. The functionals in [Steiner stars §7](steiner-stars.md) have an alphabet growing with the base, and the proof below fixes three free private inputs at cost $q^{-3}$.

## 2. Profiles on an ordered line

Work by contradiction along a sequence with subcubic count for the witness being tested. Pass to constant $q$. On each line choose the indicated common outside value $u$ and the family of allowed middle values. Give the two outside inputs private values $u,u$ and sample their four selected slots uniformly. Choose a colour $c$ of mass at least $1/l$ on the resulting table, or at least $\kappa/l$ jointly with the allowed event in the last version of §1. Restrict successes to the allowed outputs. Write
$$
   E_y=\{\text{ordered private values }(u,y,u),\text{ colour }c\},
       \qquad p_y=\Pr(E_y\mid P_1=P_3=u), \qquad p=\sum_y p_y .
$$
For sails one uses all middle outputs without restriction.

For any of the three input pairs, fix the two private inputs from $(u,y,u)$ and give the four slot inputs their uniform law. The event that the selected profile satisfies $E_y$ has the **same unnormalized measure on profiles** in all three laws. Indeed a uniform block gives every specified private pair probability $q^{-2}$, by the Latin property. Restricting to $E_y$ and multiplying by $q^2$ gives the assertion. This does not assume that the private triple has positive probability from every slot choice.

Use a cutoff $\theta\downarrow0$. At each ordered pair take the directed support for $Y_x(h)$ under $E_y$, using the two private inputs in that pair, declaring a value heavy at conditional success probability at least $\theta$. Similarly take the difference support of $Y_x(h)-Y_z(h)$ on the pair $x,z$ with third position $h$. In each test a nonheavy value in a success costs at most $\theta$ in the full denominator. This remains true under any of the three input laws by the preceding observation, even if the given slot is on the output in the law being used. For the directed supports from role 1 to 3 and from role 3 to 1 take the **union over the allowed $y$**. On these two input positions both private inputs are $u$ independently of $y$.

Record the chosen values, colour, allowed family and rounded individual and union support measures and masses. Also record for each $y$ and target role 1 or 3 the rounded probability that two independent uniform letters towards that target are in their respective directed supports (using the union at the outside source), and have their difference in the prescribed difference support for $E_y$. Use the order middle minus outside for these differences.

Apply finite vector Ramsey to find homogeneous three-spaces for these records, as in [slot palettes §2](slot-palettes.md). Take arbitrarily small rounding meshes and cutoffs by diagonal selection. For each fixed stage, among the positive proportion of homogeneous spaces choose one where all prescribed sail tests have success probabilities $o(\theta^3)$ along this selection. For the four-set assertion also require this of the angle tests. This is possible since every ordered test uses $b^3$ samples on a projected three-space determined by its witnesses, with bounded multiplicity. Fixing arbitrary private values on the three free inputs multiplies each upper bound by at most $q^3$. We can pass to limits for all recorded scalars. Below the notation for masses and support measures also denotes their limits. Keep all allowed values in the union even when some $p_y$ tend to zero. A heavy value in a union still gives success with probability at least $\theta$ for some allowed output.

## 3. Two usable centres of a Fano plane

Let $a,b_*,c_*$ denote the three reduced basis vectors of the homogeneous space. Use as centre $h$ either $a$ or $a+b_*+c_*$. Write $p_i$ for the three nonzero vectors of $\langle b_*,c_*\rangle$ in any order, and $q_i=p_i+h$. On every spoke the roles are as follows.
$$
\begin{array}{c|ccc}
 &1&2&3\\ \hline
 h=a &h&p_i&q_i\\
 h=a+b_*+c_* &q_i&p_i&h
\end{array}
$$
Indeed $h$ in the second row has a one at the pivot of every $p_i$, and its sum with that vector has a zero there. These are ambient reduced roles since reduction in a reduced basis composes. In each of the three lines
$$
                     B_i=\{p_i,q_j,q_k\},\qquad \{i,j,k\}=\{1,2,3\},
$$
the point $p_i$ has role 2, because both other points have first pivot. Thus the assignments $P_h=P_{q_i}=u$ and $P_{p_i}=y$ are compatible with the ordered private pattern on every spoke and each $B_i$. The all-unflipped line is not used.

Fix a middle value $y$ of positive limiting mass. Write $A_i$ for the union support on $q_i\to h$, $B_i'$ for the directed support for $E_y$ on $p_i\to h$, and $T_i$ for the difference support for $E_y$ on the leaves of the spoke. Let $\alpha$ be the limiting measure of each $A_i$, $s_y$ that of $B_i'$. In particular $\alpha,s_y$ are positive since $p_y>0$.

For each of the three lifted lines choose the selected profile with law conditioned on $E_y$, independently between lines. Denote the offsets at $h$ by $\beta_i$. There is a common choice for which
$$
          \mathbb E_{v,w} 1_{A_j}(v)1_{A_k}(w)
                  1_{B_i'}(\beta_i-v-w)=o(1).                   \tag{2}
$$
Indeed sample a transversal on $B_i$ with the required private inputs and an independent centre of private value $u$. Its own success probability tends to $p_y$. At the three directed hits the other nine letters of the spokes are independent uniform after conditioning on the transversal profile and the three values at $h$, by [private slots §3](private-slots.md). The union on a flipped spoke is legitimate because it is the **middle output** which can vary freely on that spoke. Thus the expectation of the left side in (2) is at most the test probability divided by $\theta^3$ and the probability of the transversal event. One may average the three nonnegative errors. In particular two sets in (2) have total limiting measure at most one by translation and the positivity of the third. We have
$$
                       \alpha\le1/2,\qquad s_y\le1-\alpha.        \tag{3}
$$

Use $\alpha_1,\alpha_3$ for the two union measures, indexed by target role. Sampling the outside inputs gives
$$
                       p\le\alpha_1\alpha_3\le1/4 .              \tag{4}
$$
Indeed each success is in both union supports up to total loss at most $2q\theta$, and the two directed input letters towards each other are independent uniform. This proves the sail assertion.

## 4. A joint inequality for the angle and sail tests

For the four-set assertion the same three profiles can additionally be taken to satisfy
$$
          |(T_i-\beta_i)\cap(T_j-\beta_j)|_G=o(1)
                          \qquad(i\ne j).                        \tag{5}
$$
Sample the shared pivot over $q_k$ with private value $u$ and the other free inputs over $p_i,p_j$ with private value $y$. At the pivot the two generating slot pairs have disjoint addresses. Hence conditional on both successes the two selected profiles have exactly the independent laws used above. With those fixed profiles the raw-pair bound of [private slots §4](private-slots.md) applies to $E_y$ at the two crosses, since their two private inputs are $y,u$ in the specified order. It costs a factor $\theta^2$. The small test probabilities therefore imply vanishing expected errors in (5), permitting the joint choice with (2).

The following calculation avoids a separate small-index argument. Write $A_i,B_i'$ also for their indicators, let $a_i=|A_i|_G$, and use normalized convolution. Define
$$
 \begin{split}
      U_i &= T_i-\beta_i,\\
      D_i(z)&=\mathbb E_x A_i(x)B_i'(x+z+\beta_i),\\
      Q(z)&=(A_1*A_2*A_3)(-z),\\
      L_i(z)&=\mathbb E_x A_i(x) B_i'(x+z+\beta_i)
                                      (A_j*A_k)(-z-x).
 \end{split}
$$
The mean of $L_i$ is $o(1)$ by (2), after substituting $v=-z-x$ and integrating $x$. Here $\mathbb E Q=a_1a_2a_3$. By separating the contribution where $B_i'$ is zero,
$$
              Q(z)\le L_i(z)+\min(a_j,a_k)(a_i-D_i(z)).
$$
Therefore
$$
       \sum_i \mathbb E_z 1_{U_i}(z)D_i(z)
                             \le \alpha-\alpha^2+o(1).           \tag{6}
$$
For clarity, the common majorant is $\alpha-Q(z)/\alpha+o(1)$ up to $L_i(z)/\min(a_j,a_k)$. Its negative part is uniformly $o(1)$ since $Q(z)\le a_i\min(a_j,a_k)$. The excess over multiplicity one among the $U_i$ has mean $o(1)$ by (5). Integrating the common bound only once proves (6).

The three terms on the left are precisely the rounded joint probabilities of §2 on the three spokes, up to vanishing mesh error, with the change of variable absorbing $\beta_i$. They have a common limit. Thus for target $h$ the joint probability is at most $\alpha(1-\alpha)/3$ on **every** line in that role. The same choice of offsets in (2) and (5) is essential for the common convolution $Q$.

## 5. Using both target roles

Generate a success $E_y$ from the two positions other than target role 1. The raw input letters towards that target have the joint restriction in (6). The directed letter from role 2 to role 3 has support of limiting size at most $1-\alpha_3$ by the other centre in (3). These three input letters are independent uniform. The fourth letter may be discarded, and the total loss from nonheavy inputs is $o(1)$. Interchanging roles 1 and 3 gives both bounds
$$
 p_y \le \tfrac13(1-\alpha_1)(1-\alpha_3)
                                  \min(\alpha_1,\alpha_3).
$$
This holds trivially for a middle value of zero limiting mass. Summing over the supported $r$ middle values, use $m=\sqrt{\alpha_1\alpha_3}$. Then $\min(\alpha_1,\alpha_3)\le m$ and $(1-\alpha_1)(1-\alpha_3)\le(1-m)^2$. Combining with (4) proves (1).

This argument uses two centres whose spokes have the same ordering of the middle leaves. It supplies no analogous constraint with the middle position itself as the target. It does not bound the general private alphabet without a uniform bound on the cost of the selected private inputs.

## 6. A shorter proof of the raw-slot bounds

[Proof, provisional] The new joint inequality (6) also applies with no private data and **any** of the three target roles, choosing the linear section in [raw slot count §3](raw-slot-count.md). Here the unflipped leaf need not be the middle role. All private values are the same so the three mixed lifts work for any target. Write $a$ for the flipped leaf support density, $b'$ for the unflipped density, and $D$ for the joint probability in the other note. Both densities are at most $1/2$ by including the all-unflipped sail test as well. Then
$$
                  D\le a(1-a)/3\le 1/12.
$$
It follows that $a b'D\le1/48$ outright, and if $a+b'\le5/6$ then
$$
                      a b'D\le (5/12)^2/12 < 1/64 .              \tag{7}
$$
This already proves the through-47 result with only the elementary Fano tests and finite vector Ramsey.

For $a+b'>5/6$ an elementary overlap argument forces the common index-two alternative used in the other note. No arithmetic removal or Kneser theorem is needed. Put $z=\max(a,b')$ and $x=\min(a,b')$. Then $z>5/12$, $x>1/3$, and $3z/2+x>1$. Use either the all-unflipped test if $b'\ge a$ or the mixed tests otherwise. In each chosen test we have sets $Y,Z$ of limiting density $z$ and a third set $X$ of limiting density at least $x$ with only $o(|G|^2)$ solutions to $y+z'+x'=\beta$.

Trim from $Y$ the $o(|G|)$ exceptional values $y$ for which $y+Z$ meets $\beta-X$ in more than a vanishing fraction, and analogously trim $Z$. Use a square-root threshold on the original error. Denote the two trimmed sets by $Y',Z'$. For every $d\in Y'-Y'$ we have
$$
      |Z'\cap(Z'+d)|_G\ge 2z+x-1-o(1)> |Z'|_G/2,
$$
by comparing the two translates of $Z'$ inside the complement of $\beta-X$. Thus the difference of any two such $d$ belongs to $Z'-Z'$, since the two intersections inside $Z'$ meet. Also $Z'-Z'$ has the reverse property. Both difference sets contain zero, so they coincide and are a subgroup $H$. Summing the strict half-overlap over $H$ gives $|H|_G<2|Z'|_G$. The overlap margin is bounded below, so $|H|_G$ stays bounded away from one even if $z=1/2$. Since $|H|_G\ge z-o(1)>1/3$, the index is two.

The two large supports therefore each lie up to $o(1)$ in a coset of $H$. A common support cannot be so concentrated for two different subgroups of index two, since the intersection would have measure $1/4$. Every pair of large supports occurs in the chosen tests, so $H$ is common. In a mixed test with two large supports from flipped leaves, their convolution is bounded below throughout the sum coset, forcing the unflipped support into one coset as well. If it is the unflipped supports that are large, take any mixed test with one large and two small supports. Were one small support to have positive limiting mass on both cosets along a subsequence, choose a typical element in each coset of that support. The other small support must then avoid up to $o(1)$ two disjoint translates of the reflected large support, forcing its density to be at most $1-2z<1/6$, a contradiction. Thus all supports concentrate on single cosets. Since all sizes exceed $1/3$, the threefold convolution is bounded below on the sum coset in every test. Each offset must lie in the opposite coset.

Now translate as in raw slot count §5 and restrict every adjusted difference support to $H$. The original $D$ can lose only $o(1)$ from ignoring the directed letters outside the prescribed cosets. For fixed difference, the conditional mass of the first letter in its coset is at most $1/2$. Thus **every** restricted support has measure at least $4D-o(1)$ with denominator $|H|$. In the equality case $a b'D=1/48$ this gives measures at least $1/3-o(1)$, and the triangle intersections force convergence to $1/3$. The fixed-phase proof in [four lift spectrum §§3–6](four-lift-spectrum.md) excludes this case. This proves the through-48 result. For bounded groups, record the exact original supports and use identical choices of representatives per role, so [raw slot count (5)](raw-slot-count.md) gives $4D\le1/4$. Under the bounded Fourier approximation condition use [shared frequencies (3)](shared-frequencies.md) inside $H$ to obtain the same inequality. Together with (7) this proves the through-63 results for these two cases. Only one common cutoff tending to zero is needed in this proof.

For the bounded-template condition up to translation, first align the difference supports on the spokes by translating the unflipped letters and corresponding offsets. The subgroup $H$ is unchanged. The two support cosets on each spoke have a difference coset in $G/H$ with two possible values. Take a monochromatic quotient line for this two-colouring of directions, possible already in a three-dimensional quotient. On its three spokes translate the letter cosets into $H$ with a common difference of representatives as in raw slot count §7. Now the aligned supports restricted to $H$ still agree up to vanishing errors. This gives the through-63 bound in the remaining case.

As before all estimates for a target use the common rounded joint probabilities, so multiplying the three bounds is legitimate. In the stages with a growing but fixed number of tests take the total error sufficiently small before enlarging the dimension.

## 7. A sail-only refinement

[Proof] When testing only sails, the estimate $D\le a s_y$ from the two independent incoming slots towards one target replaces (6). All other steps of §5 still apply. In the notation there the upper bound is now
$$
          p\le\max_{0\le m\le1/2}
                      \min\{m^2,r m(1-m)^2\}.
$$
For $r=1$ the second term is at most $4/27<1/6$, giving cubic **sail** count through six colours. For $r\ge2$ the optimum is $1/4$. The supported-mass version of §1 again has lower input $\kappa/l$. This applies to every private rule deterministic from its two outside inputs, even if the operations on different lines are entirely unrelated.

## 8. Finite checks and scope of the search

The [checker](check_middle_private.py) verifies the two centre roles with the ternary private rule, the rational thresholds, 7,972 normalized cyclic support packings, 318,623 pointwise majorants and 45,600 perturbed convolution entries. It also checks 2,736 planted high-overlap pairs and 11 small cyclic or binary pairs in the index-two regime. The first calculation in [ternary masks](ternary_masks.py) generated the private compatibility constraints that suggested the outside-equal pattern. Its weights belong to a narrower search in which each colour fixes directed bits on every direction participating in a compatible private sail and the third reading is in a four-element alphabet, with crossed difference sets of disjoint translates. The numerical weights there are not used in the theorem.

## 9. Ternary states with unrestricted slot dependence

[Handoff audit and extension, provisional] Work over $\mathbb F_3$ and let $X,Y,Z$ be the private states in role order on a uniform actual block above one base line, **averaging over all slots**. Every pair is uniform. Write $S=X+Y+Z$ and $\lambda_s=\Pr(S=s)$. The following identity needs no hypothesis on triple equality:
$$
           \Pr(S=s\mid X-Z=t)=\lambda_s
                        \qquad(s,t\in\mathbb F_3).                     \tag{8}
$$
In fact for a nonzero coefficient $d$, each character at frequency $aS+d(X-Z)$ is on at most two coordinates, with coefficient vector $(a+d,a,a-d)$, a permutation of the three residues. Its mean is zero by pairwise uniformity. This gives (8) by Fourier inversion. The same proof works with $S'=-X+Y-Z$, replacing the end coefficients by $-a+d,-a-d$. In particular
$$
     \max_{u,y}\Pr(Y=y\mid X=Z=u)
             \ \ge\ \max_{W\in\{S,S'\},\,s\in\mathbb F_3}\Pr(W=s).     \tag{9}
$$
Indeed conditional on $X=Z$ the common value is uniform, and at each such value a specified sum fixes one output. This inequality is sharp for prescribed law of $S$ by mixing the three uniform sum planes. For every choice of sum law that mixture has the same output probabilities up to permutation at each outside pair.

Consequently any uniform lower bound $\kappa$ on the right of (9) over the base lines gives cubic four-block count for $l<81\kappa/4$ and cubic sail count for $l<27\kappa/4$ by §§1,7, by selecting one outside value and one output on each line. For example, with $d=\Pr(X=Y=Z)$ one has $\lambda_0=3d$ by (8), as $S=0$ under $X=Z$ is exactly triple equality. Thus $\kappa$ can be taken to be the infimum over lines of $\max(3d,(1-3d)/2)$. In particular $d$ bounded uniformly strictly below $1/243$ suffices for ten colours for the four-block count. This uses a strict uniform margin, not just pointwise strict inequalities along a sequence.

The round 6 handoff proposed the exact zero case. Here is a quantitative check. Write $p(v)$ for the point masses and $\Pi_s$ for the sum planes. On each coordinate line they sum to $1/9$. If $v\in\Pi_1$ and $w=v+e_i-e_j$, subtract the line equations through $v+e_i=w+e_j$ to see that $|p(v)-p(w)|\le\lambda_0$. The two remaining terms are on $\Pi_0$. The analogous statement holds on $\Pi_2$ with reversed steps. Every two points in one plane are at distance at most two in these generators, so for $s=1,2$,
$$
                        |p(v)-\lambda_s/9|\le2\lambda_0
                                      \qquad(v\in\Pi_s).
$$
For $d=0$ the law therefore is exactly $\lambda_1 U_1+\lambda_2 U_2$ with $U_i$ uniform on $\Pi_i$. If the private output is deterministic it uses a pure plane. This confirms the proposed description. Neither the plane weights nor the choices in (9) have to agree between lines. No such conclusion after fixing slots or the colour is justified without the pairwise uniformity under that conditioning.

