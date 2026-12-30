# Common centre classes and equality on directed supports

[Proof modulo finite vector Ramsey, provisional, priority independent review]

## 1. Statement

On the projective lifts of [heavy transversals](heavy-transversals.md) fix any partition of each fibre into $q$ classes of equal size, where $q$ is a fixed integer. Call the class of an actual point its state. Take $B,h,C,X_p,N_p$ as in that note, with a uniform actual block above the base line $B$ and external point $h$. Write $H_w$ for class $w$ over $h$.

**Four colours.** There is $\theta_q>0$ such that at every sufficiently large base size
$$
      \Pr\{\exists w:\ \min_{p\in B}|N_p\cap H_w|\ge\theta_q b/q\}
                   \ \ge\theta_q.                                      \tag{1}
$$
This allows arbitrary tables, partitions and colourings. The first row of (2) suffices for three colours. For four colours the final comparison in §7 uses equal states on two inputs, with no restriction on the third state. The case $q=1$ also follows from heavy transversals. None of the events in (1) requires a common actual centre.

## 2. Supports and lists

Suppose (1) fails with at most four colours. Use the selection procedure of [heavy transversals §2](heavy-transversals.md) with the following records. At a point in role $i$ and state $u$ on an ordered line, let $U_{ij}^c(u,w)$ denote the indicator that at least a fraction $\theta$ of the partners of state $w$ in role $j$ give colour $c$. Use the actual cutoff of the counterexample. Record the joint laws of **all** such indicators at a point conditional on each source state, across all its lines in each fixed subspace. Also record the joint law of colour and states of a uniform actual block on each line. These records have bounded cardinality at fixed dimension and mesh. Use homogeneous subspaces with every individual $B,h$ test probability tending uniformly to zero. On any designated transversal use $P_i$ for its actual state in role $i$. The colour is $C$. On $C=c$ the support towards each actual partner state on the transversal is 1 almost surely in the limit. The error before taking limits is at most $\theta$ per direction and colour by independent inputs.

Take selected dimensions $2m$ growing to infinity, and let
$$
 T_j=e_1+\cdots+e_j,\qquad P=T_m+e_1,\qquad B=(e_1,P,T_m).
$$
Use three lists of external centres **at this same transversal**. The two-digit entries are the source and target roles on the spoke, in order of the three hits of $B$.
$$
\begin{array}{c|c|c|ccc}
 & h &\text{indices}&1&2&3\\ \hline
 a & e_1+e_j &m<j\le2m&13&21&31\\
 b & T_j &2\le j<m&13&23&31\\
 d & P+e_j &m<j\le2m&12&13&32
\end{array}                                                            \tag{2}
$$
For each list and position write $A_i^a(w),A_i^b(w),A_i^d(w)$ for the empirical averages of the indicated supports in colour $c$ towards state $w$, using the actual hit of state $P_i$. In particular $w$ can be chosen the same for all three positions. Work in a joint limiting law of all these scalars, all transversal supports and the states and colour.

For all entries except the middle one in the last row the source role on the spoke agrees with that on $B$. Each such list, enlarged by the corresponding support on $B$ with the same two directed roles and states, has the product moment property of [heavy transversals §2](heavy-transversals.md) conditional on the source state. Here are the coordinate checks.

* For row $a$, use the reduced embedding with first rows $e_1,P$ and remaining rows $e_j$ for $j>m$. This is precisely the list there.
* For row $d$ use the same embedding. At position 1 the partners are $P$ and $P+e_j$. For any sublist choose $t_*=0$ if $P$ is present and otherwise the last selected $e_j$. The reduced rows are $e_1,P+t_*$ and $t+t_*$ in increasing order for the other selected perturbations $t$. At position 3 the lines are the same as for row $a$, changing just the target role. At position 2, the external lines through $P$ have other generator $e_j$. In this case only use the external list. Its marked sublists coincide in type with those at position 1 of row $a$ without the transversal.
* For row $b$ the partner vectors at position 1 are $T_j$ including $T_m$ for the added line. Subtract $e_1$ from all partners, then take disjoint successive nonempty intervals starting at coordinate 2. Together with $e_1$ these are reduced rows, and the original partners are the corresponding prefix sums including $e_1$. At position 3 take the partners $T_j$ including **$T_1$** for the added line. The final hit $T_m$ together with the partners is a nested chain of prefixes, so the disjoint successive intervals give the reduced basis. At position 2 take partners $T_j$ including $T_m$ for the added line. If the selected indices are $j_1<\cdots<j_s$, put $R=T_m+T_{j_s}$. Reduced rows are
$$
             e_1+R,\qquad T_{j_1}+e_1+R,\qquad
             T_{j_i}+T_{j_{i-1}}\quad(2\le i\le s).
$$
Indeed the pivot columns are $1,2,j_1+1,\ldots,j_{s-1}+1$ and the tail $R$ misses them. The hit $P$ is the sum of all but the first row, and the partners are prefix sums of the rows starting with the first two. Thus these coordinates depend only on $s$.

## 3. Limiting constraints

For an enlarged list in row $f$, let $U$ be the corresponding added transversal support at source $i$ towards a fixed state $w$. By the moment proof of heavy transversals (2),
$$
                 \mathbb E[U\mid A_i^f(w),P_i]=A_i^f(w).                  \tag{3}
$$
In particular on $C=c$, if $w$ is the actual state in that target role of $B$, then $A_i^f(w)>0$ almost surely. All uses with random state indices can be made by splitting into the finitely many fixed states, without adding conditioning to (3).

For any row, the full vectors of single-hit data at two distinct positions are independent before conditioning on the colour, also given just their two states. Hence the paired empirical estimate of heavy transversals (3) holds for each row and pair, including the middle entry of row $d$. For every fixed $w$, on $C=c$ for every permutation $(i,l,r)$,
$$
                     A_i^f(w)(A_l^f(w)+A_r^f(w)-1)\le0.                  \tag{4}
$$
This follows exactly as for heavy transversals (4), using the failure of (1). When all entries are positive any two sum to at most one.

Here is a useful convention in the next argument. If on $C=c$ at a fixed pair of states the two corresponding averages towards the actual partner states are at most $1/2$, the conditional mass of $c$ is at most $1/4$. Indeed both added supports must be 1 there. Drop the colour event and require the two supports and the two upper bounds. By independence and (3) the probability is the product of the two conditional expectations of $A 1_{\{A\le1/2\}}$ at the respective source states. Each is at most $1/2$. This works with the two averages taken from **different rows**. If the colour mass is $1/4$, both averages must equal $1/2$ almost surely at those source states. With a joint upper bound $A+A'\le1$ instead use heavy transversals (5), which gives the same equality conclusion.

## 4. Propagation

1. On $P_1=P_3=u$ and $C=c$, use row $a$ with $w=u$. All three entries are positive by (3), since the respective target roles are $3,1,1$. Thus the two outside averages sum to at most one. The conditional mass of each colour at this state pair is at most $1/4$. This already proves (1) through three colours. With four colours, summing forces equality for every colour. Repeat with row $b$, where the target roles are $3,3,1$. For both rows the two outside averages towards the source's own state equal $1/2$ almost surely at that state.
2. On $P_1=u,P_3=v,C=c$ use row $a$ with $w=u$. Its first entry is $1/2$. Its other two entries are positive by (3), so $A_3^a(u),A_2^a(u)\le1/2$. Use row $b$ with $w=v$. Its third entry is $1/2$ and the others are positive, so $A_1^b(v),A_2^b(v)\le1/2$. Combine $A_1^b(v)$ and $A_3^a(u)$ by the different-row estimate of §3. Summing over colours gives equality and half sizes for those averages for all states, as well as mass $1/4$ at every outside state pair.
3. At position 2 in row $d$ the average equals $1/2$ almost surely for each source state and each target state. Indeed its first two moments are those of $A_1^a(w)$ at the same source state by §2. To justify the latter half value at **off-diagonal** states, observe that $A_1^a(w)$ has first moment the corresponding role-13 support size, hence $1/2$ by step 2 and (3) for $A_1^b(w)$. By step 2 the signs $F=2U-1$ of direction 13 on the pair of lines at point 1 of type $(1;D_0,D_2)$ in [heavy transversals §4](heavy-transversals.md) have limiting inner product zero, by expanding the second moment of $A_1^b(w)$. For any other incident pair keep one line fixed and replace the second generator of the other line by that generator plus $e_j$, for arbitrarily many fresh indices $j$. Each comparison with the fixed line preserves the original type by the identity first columns argument of that section. Any two replicas at this role have type $(1;D_0,D_2)$, because both partners have the same second pivot and differ later. Cauchy applied to the mean of the signs on the replicas proves that their limiting correlation with the fixed sign is zero. This supplies the missing second moment in row $a$, hence in row $d$.
4. By step 3, on $P_2=y,C=c$ take row $d$ with $w=y$. The outside entries are positive by (3), so both are at most $1/2$ by (4). Combine $A_1^d(y)$ with $A_2^a(P_1)$ and $A_3^d(y)$ with $A_2^b(P_3)$, using step 2. Summing over colours proves the quarter masses and half sizes for both remaining pairs of roles and all states.

## 5. Conditional independence of a sign from one other entire line

For each directed role pair the support sign for fixed colour and target state has mean zero at each source state in the limiting records. It is also orthogonal to **every function of all the support indicators on any one other incident line**, conditional on the source state. The proof uses the following types of orthogonal replicas, obtained by taking the second moments of the half averages in §4. Use the line names of heavy transversals §4. In every type the two signs use the same direction, colour and target state.
$$
\begin{array}{c|c|c}
\text{direction}& \text{average}& (p;D_i,D_j)\\ \hline
 13&A_1^b&(1;D_0,D_2)\\
 12&A_1^d&(1;D_0,D_2)\\
 21&A_2^a&(2;D_0,D_5)\\
 23&A_2^b&(6;D_2,D_6)\\
 31&A_3^a&(3;D_0,D_6)\\
 32&A_3^d&(3;D_0,D_6)
\end{array}                                                            \tag{5}
$$
In each case hold the line of the arbitrary test fixed. In the reduced three-space of the pair take $p$ for the hit and $v$ for the first reduced generator of the sign line other than the hit, using the second generator for role 1 and the first for roles 2 and 3. Use a basis consisting of $p$, another generator of the fixed line, and $v$. Add arbitrary fresh columns after the first three to their images. This preserves the marked type of the original comparison as long as each basis vector retains its first three entries. At all directions except 23 use the tail 0 for the fixed line and use different single unit tails for $v$. The reduced coordinates of a pair of replicas have an extra final pivot at their first differing tail position. The hit has zero at this pivot, giving (5) for these directions. At direction 23 instead put all ones on the tail of $p$, a fixed zero tail on the other generator of the fixed line, and single unit tails on $v$. The hit has a one at the new pivot, giving position 6 and the two lines $D_2,D_6$. The images of the fixed line remain identical across replicas. Taking arbitrarily many replicas now proves the claim by Cauchy, with the original test fixed throughout.

## 6. Parity and a comparison of two centres

On each ordered line at every two prescribed input states the actual colour event differs by $o(1)$ in probability from the product of the two indicated supports, since both probabilities tend to $1/4$ and losses are at most $2\theta$. Thus, conditional on $C=c$ and any two input states, the two full indicator vectors on any one external line at each of the two inputs have their original independent conditional laws up to $o(1)$ in total variation. Indeed the rectangle restriction gives separate support restrictions at the two inputs, and §5 removes these restrictions. The two states themselves have independent uniform limiting law conditional on $C=c$.

For a fixed $B,h$ use the sign vector $F_p(w)$ on each spoke at its hit, with $w$ running over centre states in colour $c$. Conditional on $C=c$ the vectors, including their source states, are pairwise independent with their original marginal laws in the limit. The forbidden all-positive event and expansion give
$$
                       \prod_{p\in B} F_p(w)=-1
                     \quad\text{simultaneously for all }w.               \tag{6}
$$
At a single line the mean over target states of the sign in a fixed colour agrees for the two choices of target role at the same hit. Indeed integrating either rectangle over the partner gives the same actual colour degree up to vanishing mean error. This identifies the two sign averages in the limiting records.

For $B=(2,4,6)$ and $h=1$ all three signs use direction 21. Their common vector law after negating is uniform on a subgroup of $\{\pm1\}^q$. Indeed this law equals its convolution square by (6) and pairwise independence. Its finite support is closed under products, and the maximum atom is an average of atoms over the whole subgroup, forcing uniformity. In particular with $m$ denoting mean over the $q$ coordinates,
$$
                     \mathbb E[m(F_p)^2]\ge1/q.
$$
For example $\mathbb E m(F_p)^2=\mathbb E m(F_{p'}F_{p''})^2$ is the sum of the squares of all coordinate correlations divided by $q^2$. The diagonal gives the lower bound. This rules out explaining the missing centres by a uniformly balanced sign vector.

The comparison with $h=3$ shares hit 2, where the two means over targets agree. Thus
$$
                  m(F_4 F_6)=m(F'_4 F'_6)                                \tag{7}
$$
under the true colour condition. Section 5 does not give independence of the *pair* of external vectors at a single hit from the support on $B$. Three lines through a point in one Fano plane have no free third line after fixing two of them. The box assumption used in [local sails §11](local-sails.md) is absent here. The next step only uses the comparison on its actual support.

## 7. Equal input states and a common sign function

Fix a state $u$. On an ordered line, consider its outside positions 1 and 3 with both states $u$. At each input the active colours towards the opposite state $u$ form a two-element set almost surely in the limit. Indeed integrate the rectangle approximation over the other input and sum over colours, using the limiting half sizes. Under the product input law every two positive-mass patterns on opposite sides have intersection of size exactly one. Group the six two-element sets into three complementary pairs. The two sides use disjoint collections of complementary pairs, since within a pair intersection size is either zero or two. Both collections are nonempty, hence **at least one side uses a single complementary pair**. In sign notation the four signs on that side evaluated at target state $u$ have the form $\pm\alpha$ for one fixed balanced vector $\alpha\in\{\pm1\}^4$. On the opposite side the four signs cannot equal $\pm\alpha$ with positive probability. The two laws are common across all lines by homogeneity.

Use the following two tests according to which side uses a single pair. In each row the displayed direction holds at **both** nonshared hits for **both** centres. The first nonshared hit has the indicated single-pair side on $B$, and the second is on the opposite side.
$$
\begin{array}{c|c|c|c|c|c}
  \text{side} & B &(h,h')&\text{shared hit}&
       \text{other hits in order}&\text{direction}\\ \hline
 1 &(1,4,5)&(3,7)&4&(1,5)&13\\
 3 &(3,4,7)&(1,5)&4&(7,3)&31
\end{array}                                                              \tag{8}
$$
Call the two other hits $s,t$. For a fixed colour $c$ write $X_i^c,Y_i^c$ for the vectors of signs towards all centre states on the spokes for $h,h'$ at $i=s,t$. Let $G_i^c$ be the single support sign on $B$ towards the other nonshared hit with target state $u$. We always use the source state $u$ at both $s,t$. Take the limiting laws of the line records at these points. They include the joint data in all colours. Denote by $\mu_i$ the unconditional one-point law given only the source state $u$.

Under $C=c$ and these two input states the joint limiting law at $s,t$ is exactly
$$
          \mu_s(\,\cdot\mid G_s^c=1)\ \otimes\
          \mu_t(\,\cdot\mid G_t^c=1) .                                \tag{9}
$$
This is the rectangle approximation on $B$. Each conditioning event has positive limiting probability, and we have not fixed the state of the shared hit. The parity comparison of §6 applies in this law, giving
$$
        \langle X_s^c,X_t^c\rangle=\langle Y_s^c,Y_t^c\rangle .          \tag{10}
$$
Indeed at the shared hit the two spokes lie on the same line, and the two means over targets coincide there. Equations (6) for the two centres, averaged over the same list of $q$ states, give (10). The conclusion on the true colour condition survives restriction to the two states since they have conditional probability tending to $1/q^2$.

Now the law of $X_i^c$ is the **same at both hits**, even after the restrictions in (9), by (8), homogeneity and §5. For every vector $x$ of positive mass, condition on $X_s^c=X_t^c=x$. This has positive probability in (9), and the right side of (10) must be $q$, so $Y_s^c=Y_t^c$. They are still independent across hits after these individual restrictions. Hence they must be deterministic and equal. In particular there is one sign-valued function $f_c(x)$ for which $Y_i^c(u)=f_c(X_i^c)$ on $G_i^c=1$ at **either** hit.

Under each original one-point law $\mu_i$, both $G_i^c$ and $Y_i^c(u)$ separately are unbiased conditional on $X_i^c$, by §5 applied to their two respective lines against the first spoke. Thus on $G_i^c=-1$ the opposite value of $Y_i^c(u)$ is forced. We have proved
$$
                      Y_i^c(u)=G_i^c f_c(X_i^c)
                           \qquad \mu_i\text{-almost surely}.          \tag{11}
$$
The important point is that (11) now holds under the original one-point laws, so it holds simultaneously for all four colours there.

At $s$ both four-sign patterns $(G_s^c)_c$ and $(Y_s^c(u))_c$ belong to $\{\alpha,-\alpha\}$ by (8). Their coordinatewise product is a constant vector, possibly with random common sign. Consequently the four values $f_c(X_s^c)$ agree almost surely. Under $\mu_t$ the joint vector $(X_t^c)_c$ has the **same full law** as $(X_s^c)_c$ under $\mu_s$, using only the single-line records for the common direction and source state. The same agreement holds at $t$. But $(Y_t^c(u))_c$ is again in $\{\alpha,-\alpha\}$, so (11) puts $(G_t^c)_c$ there as well. This contradicts the opposite-side restriction.

This proves (1). The argument needs neither mutual independence of readings at a point nor any estimate for a joint law of three lines beyond the actual parity identities. The vector equality at (10) when both first vectors agree is sufficient. There is no need to identify an orthogonal transformation on their span.


## 8. Arbitrary bounded partitions

The class sizes may differ. More precisely, for each fixed $q$ there is $\eta_q>0$ such that for any partitions into at most $q$ classes, for all sufficiently large bases,
$$
      \Pr\{\exists w:\ \min_{p\in B}|N_p\cap H_w|\ge\eta_q b\}
                   \ \ge\eta_q .                                       \tag{12}
$$
This has the full fibre denominator even for the three sizes. Here are the changes in the proof.

Allow empty classes and in a putative countersequence take the size cutoff $\eta b$ with $\eta\downarrow0$. At an input define each directional indicator by requiring at least $\eta b$ partners of the specified state, not a prescribed fraction of that state. Add the class proportions as records on the one-dimensional spaces. Select homogeneity in dimension one as well. In the limit all points in the selected spaces have the same weight vector $\pi$. Retain only states with $\pi(u)>0$. The limiting laws use these states only, and the denominator for any fixed two input states has a positive limit. In particular the loss at the support cutoff conditional on any retained pair is at most $\eta$ divided by the partner class proportion. Vanishing classes have total mass $o(1)$ in every selected fibre.

The list proof and (3)–(5) are all conditional on a single source state or a pair with positive limiting weights, so apply unchanged on the retained indices. The rectangle approximation averaged over a partner now uses weights $\pi(w)$, because the partner is uniform in its whole fibre. Replace $m$ in (7) by the weighted mean and use the inner product with these same weights in (10). The two shared target fibres have the same limiting weights. The maximum possible inner product is 1 and equality forces equality at every retained coordinate. Independence in (9) holds exactly in the limit as before, and the state restriction on $s,t$ now costs $\pi(u)^2$ of the true colour condition. This proves (12).

## 9. A consequence for colour prediction and actual sails

Fix $q$. Suppose the actual points in a fibre are partitioned into at most $q$ classes. Give each point a reading for each incident line, with arbitrary finite alphabets and laws. Assume just this property of the readings. Within any nonempty class, on the three incident lines of a base Fano plane, any three sets of readings of respective conditional measures at least $\xi$ have simultaneous conditional probability at least $\lambda(\xi)>0$, uniformly for every fixed $\xi>0$. No pairwise independence is assumed. In fact only $\xi=\eta_q/2$ is needed.

Predict the colour from one endpoint's class and reading on the given line, together with the **entire** opposite input point. Use a predictor on each ordered pair of distinct fibres. Let $e$ be the average probability of a wrong prediction on uniform ordered distinct base points and independent actual points over them. Write $s$ for the monochromatic sail count divided by $M(M-1)(M-3)b^3/6$. Then with $\eta=\eta_q$ and $\lambda=\lambda(\eta/2)$,
$$
                  s+3e\ \ge\ \frac{\eta\lambda}{2}
                                      \left(\eta-\frac{6e}{\eta}\right)_+.
                                                                         \tag{13}
$$
In particular the sum of normalized sail count and mean error is bounded below by a positive constant. This strengthens [local sails §11](local-sails.md), and requires no prediction of output states.

Indeed use the predictor at the external centre with the true transversal hit as opposite point. For each of the three hits measure the fraction of all centres with a wrong prediction. The sum of the three fractions has expectation $3e$, by choosing a uniform hit on the base transversal and using the uniform ordered pair law of this hit and the centre. This is before any test of the actual colour. The probability of a fraction exceeding $\eta/2$ at some hit is at most $6e/\eta$. Otherwise on a success of (12) one class has predicted neighbourhoods of the actual colour each of full-fibre measure at least $\eta/2$. This class itself has measure at least $\eta/2$. The prediction events within it are sets of individual readings, so their intersection has full-fibre measure at least $\eta\lambda/2$. Recover the true count at a further cost at most $3e$ in the original denominator. This proves (13).

Alternatively suppose the box lower bound holds directly for the three actual monochromatic neighbourhoods within the chosen class, whenever their three conditional sizes are at least $\eta$. Then $s\ge\eta^2\lambda(\eta)$ directly by (12). In the absence of either hypothesis (12) still holds, while the actual intersection may always be empty.

## 10. Checks and scope

The [finite checker](check_grouped_transversals.py) passed 133 choices of centres and 25,337 nonempty sublists for (2), 1,344 fixed comparisons and 10,080 replica pairs for (5), both directions of (8), 1,364 tests of the maximum inner product, 4,288 conditional sign tables and 192 opposite-side conflicts. These checks cover components only. The limiting argument is a local hand proof. All constants are qualitative and the base projection is essential to the method.

