# Why a bounded number of extra readings in the four-lift table does not replace the sail test

[Proof modulo the finite vector-space Ramsey theorem, provisional, priority independent review]

## 1. Statement

Use only the $A$ coordinates of [Steiner stars §8](steiner-stars.md) at the binary projective base of order $M=2^k-1$, with the two-bit sum $t$ in (1). Drop all $L,g$ coordinates, the sail test and padding. It suffices to work on the transversal triples. The fibre size is $b=4^{M-1}$. Write
$$
                 Y_p(s)=A_p(p+s),\qquad s\ne0,p .
$$
For each base line $B$ and external nonzero $s\notin B$ the equation is
$$
                    \sum_{p\in B}Y_p(s)=b_B(s)\in\mathbb F_2^2 .
\tag{1}
$$
The four labels on the lifts modulo $s$ are all distinct. On $s\in B$ the two available entries at that index sum to $t$. The construction is an index-one transversal table by the same coordinate proof.

Fix positive integers $K,c$. In each line allow any $c$-colouring determined by the selected entries inside the line plus the entries of all three points at a list of at most $K$ external indices chosen for that line. The lists and functions may vary arbitrarily with the line. This also covers a bounded-depth adaptive decision tree, by including every possible index it could read. Then there are
$$
                         \Omega_{K,c}(M^3 b^3)
$$
monochromatic sails. Thus a bounded number of external lookups in this specific lift does not suffice. The proof does not treat arbitrary colourings or different underlying tests.

## 2. Homogeneity and coordinates

Put an ordered basis on each ambient binary space. On every subspace take the unique row-reduced basis with leading positions increasing and all pivot columns the corresponding unit columns. On a two-space with basis $X,Y$ call the nonzero vectors $X,Y,X+Y$ roles $1,2,3$ in that order. Inclusions in these bases compose, since the leading columns of a reduced matrix remain leading unit columns when the matrix is substituted into a reduced basis. In particular a three-space with a reduced basis $x,y,z$ has the same line roles as the abstract three-space with basis $e_1,e_2,e_3$.

Remove repeated indices and use a fixed list order on each line. Write $f_i(L)$ for its $i$th external index. Record on a line its list length, the ordered list of $b_L(f_i(L))$, and the complete colouring function on the finite data of §1, in role order. On a three-space record all coincidences of list indices between its seven lines, in the reduced coordinates. These are bounded colour sets.

Use the [Graham–Leeb–Rothschild theorem](https://doi.org/10.1073/pnas.69.1.119) for dimensions two and three successively. On a sufficiently large space there is a subspace of a prescribed constant dimension $d$ homogeneous for both records. Take $d$ large enough for the finite coordinates below, say 100. Inside this space every comparison of indices on two distinct lines depends only on the line pair in the reduced basis of their joint three-space. Write $b_i$ for the common entry of the recorded label list.

We also require all listed indices on the lines of the working space to lie outside that space. To arrange this first take a uniformly random $D$-dimensional subspace of the full space, with $D$ the fixed Ramsey input dimension. Conditional on containing a line, each of its fixed external indices lies inside with probability $(2^D-4)/(2^k-4)$. A union bound in expectation over the bounded number of its lines gives failure probability $o(1)$. Now take the homogeneous subspace within it. In particular any conclusion producing one marked three-space inside every successful $D$-space holds for $\Omega_{K,c}(M^3)$ three-spaces by double counting. Indeed the inclusion probability of any fixed three-space in a random $D$-space is $O_D(M^{-3})$.

## 3. A particular Fano plane

In the homogeneous space choose a reduced three-space $W$ with first three pivots at positions $4,5,6$. Append four full runs of all eight binary columns after these positions in its three-row matrix, with position $d$ and all other entries zero. Denote the reduced basis by $x,y,h$. In particular any two distinct nonzero vectors in $W$ show all four pairs of bits in each run, and the same vector twice shows both equal pairs.

The three spokes are the lines through $h$ in $W$. Their common point has role 2 in all three. Among the four lines avoiding $h$, there is exactly one with $b_B(h)=0$ by the four-lift rule. Its basis has the form
$$
                      x+\delta h,\quad y+\epsilon h
\tag{2}
$$
for two bits $\delta,\epsilon$. Fix these two bits. The spokes hit the first, second and third roles of $B$ in the planes spanned by $x,h$, by $y,h$, and by $x+y,h$, respectively. Call these $E_1,E_2,E_3$. These four lines will be our sail. At a spoke its hit is in role 1 or 3. The other noncentral point is private.

Call an index $i$ constant if $f_i$ is the same on all seven lines of $W$. It can only coincide on these lines with the same index, by distinctness within a list. Any coincidence between two spokes is at the same list position. To prove this, in a four-space with reduced basis $a,b,c,z$, consider three lines generated by $z$ and the following three earlier vectors in the indicated order. The three choices of list give the three possible ordered types of spoke pairs.
$$
  (a,b,c),\qquad(a,a+b,a+b+c),\qquad(a+b+c,b+c,c).
$$
Within each list all three earlier-later pairs give the same type in their own reduced three-space, respectively $(E_1,E_2)$, $(E_1,E_3)$, $(E_3,E_2)$. Equality at indices $i,j$ for all three pairs forces $i=j$ on the middle line. A coincidence on just two spokes need not extend to the third.

Call an index shared at the centre when its value is the same on **all three** spokes. Homogeneity then gives the same value at that index on $\langle u,v\rangle$ and $\langle u',v\rangle$ whenever $u,u',v$ are a reduced basis in this order.

For every $i$ mark a role if at $B$ or one of its spokes, position $i$ coincides with any position on the other side of a **transversal-spoke** intersection at this role. Additionally mark role 2 for centre-shared indices. Pairwise spoke coincidences need no marking as they have identical positions and roles. Our two required facts are as follows.

* A nonconstant index shared at the centre can be marked only at role 2.
* Any other nonconstant index has an unmarked role.

Here are the details. They are included to handle coincidences across different list positions.

## 4. Proof of the two facts

Call $i$ relevant if it is shared at the centre or if it occurs at $B$ in a coincidence with $E_2$. These are the only ways for role 2 to be marked. For any reduced triple $X,Y,Z$ the latter coincidence, with a fixed position $j$, implies
$$
 f_i(\langle X+\delta Z,Y+\epsilon Z\rangle)
             = f_j(\langle Y,Z\rangle).                           \tag{3}
$$
This is homogeneity of the ordered line pair. Thus for reduced pairs $U,V$ and $U',V$, if there is a coordinate $s$ later than both leading positions with
$$
                     U_s=U'_s=\delta,\qquad V_s=\epsilon ,
\tag{4}
$$
their $i$th indices agree. Use (3) with $Z$ the coordinate vector at $s$, $X=U+\delta Z$, $Y=V+\epsilon Z$ and then with $U'$. These triples are reduced. In the case shared at the centre we have the same invariance without (4) whenever the leading positions of $U,U'$ are at least 2 and that of $V$ is later. Compare each line with $\langle e_1,V\rangle$ using the final observation in §3. Here $e_j$ denotes the coordinate vector in the homogeneous space.

Let $L,L'$ be arbitrary lines of $W$ with reduced bases $U,V$ and $U',V'$. We show that for a relevant index the following two events each force $f_i(L)=f_i(L')$.

1. Its position on $B$ coincides at role 1 with any position on $E_1$. Choose a coordinate $s$ in the first appended run with $V_s=V'_s=\epsilon$. Choose a vector $P$ leading at 2 with zeros at the leading positions of $V,V'$ and $P_s=\delta$. We can impose at two further distinct positions in later runs $P_a=U_a=\delta,V_a=\epsilon$ and $P_b=U'_b=\delta,V'_b=\epsilon$ by the full runs. The invariance just proved allows the replacements $U,U'\mapsto P$. Now the hypothesized coincidence transfers each of the two resulting lines to the same position of $\langle P,e_s\rangle$. Indeed lift their reduced bases as in (3) at $s$ and use the first spoke instead of the second.
2. Its position on a spoke coincides with any position on $B$ at the hit. Choose two vectors $P,Q$ leading at 2 and 3, with unit pivot columns and with column $(\delta,\epsilon)$ at the leading positions of $V,V'$. With $Z=V$ and then $Z=V'$ the triples
$$
                 X=P+\delta Z,\qquad Y=Q+\epsilon Z,\qquad Z
$$
are reduced and the image of (2) is the same line $\langle P,Q\rangle$. The corresponding spoke has reduced basis $R,Z$ where $R$ is respectively $X,Y$ or $X+Y$ according to the given spoke. In the third case $X+Y$ has zero at the pivot of $Z$ as required for the two-row basis. Choose an appended coordinate $a$ with $U_a=\delta,V_a=\epsilon$, and there prescribe $P_a,Q_a$ to give $R_a=\delta$ for $Z=V$. This is one nontrivial linear equation in two bits. Do likewise at a different appended coordinate for $U',V'$. By (4) or the centre invariance, the indices on $L,L'$ agree with the corresponding spoke indices, and these agree via the same position on $\langle P,Q\rangle$.

In the centre-shared case only, a coincidence of position $i$ on $B$ with any position on $E_3$ also forces constancy. Choose a common appended coordinate $s$ with $V_s=V'_s=\epsilon$. Choose $P$ leading at 2 with ones at the leading positions of $V,V'$ and $P_s=0$. Set $Z=e_s$, $Y=V+\epsilon e_s$ or $V'+\epsilon e_s$, and $X=P+Y$. These triples are reduced, the third spoke is always $\langle P,e_s\rangle$, and the second basis vectors of (2) are $V,V'$. The coincidence gives equality on the two image lines of (2). Apply the centre invariance.

It follows that a nonconstant centre-shared position has only role 2 marked. A nonconstant relevant position which is not centre-shared has role 1 unmarked by events 1 and 2. Any nonrelevant position has role 2 unmarked. This proves both facts.


## 5. Consistent colour inputs

Require all selected entries on the four lines to be zero, hence also $t=0$. We will give each list position $i$ a common three-vector of readings $v_{i,1},v_{i,2},v_{i,3}$ in role order on all four lines. Their sum must be $b_i$. On a constant index use $b_i$ at all three roles. Call the centre-shared nonconstant indices special.

At a point $p$ of $W$, for any external index $s$ use the following rule to assign a value at a marked role of a nonconstant position. Look at the master line $\langle e_1,p\rangle$ where $e_1$ is the first ambient coordinate of the homogeneous space. If $s$ is in a special position $j$ on the master line use $b_j$, and otherwise use zero. This is well-defined by distinctness in a list. For a line $L$ of $W$ containing $p$ and $s=f_i(L)$, the result depends only on $i$ and the role of $p$ on $L$. Indeed $e_1$ followed by the reduced basis of $L$ is a reduced triple, so the recorded comparison with the master line depends only on the role. Thus it really is a common prescription for $v_{i,r}$ and it agrees across every transversal-spoke coincidence. Pairwise spoke coincidences are automatically consistent by §3 since the role is 2 on both.

For a special $i$, role 2 has value $b_i$ by the centre invariance applied to the master line. Let $s_i$ be its shared external index at the three spokes. Then $s_i$ is absent from the list of $B$, since the hit on any spoke has role 1 or 3, unmarked by §4. Set
$$
                       v_{i,1}=v_{i,3}=b_B(s_i).
$$
Their sum is zero, and this prescription imposes no further equalities. At all other nonconstant positions use one unmarked role to attain sum $b_i$ and put zero in the remaining unmarked roles. The four lists now give consistent readings with the same input to the colouring function. The special prescription matters even when the transversal never reads that index itself.

## 6. Filling the four lines and counting

For each $s$ outside $W$ consider separately the four equations (1) on the seven points. A queried line has all three values fixed with the correct sum. If $B$ has not queried $s$ and some spoke has not queried it, the tip of that spoke is free to fix the sum on $B$. If all spokes queried it while $B$ did not, it is some $s_i$ in §5 by the pairwise comparison of the indices. Its three tip readings sum to $3b_B(s_i)=b_B(s_i)$ as required. In all cases choose any unassigned centre value and finish each unqueried spoke at its private point.

For nonzero $s$ in $W$ only the selected readings have been prescribed. If $s=h$ these are zero at all points off the centre and (1) on $B$ holds by its choice. If $s$ is not in $B$ and is not $h$, exactly one spoke contains it, leaving the other two hits free for (1) on $B$. When $s\in B$ this latter equation is absent. Any spoke not containing $s$ can be finished at its private point as before. This completes the actual sail.

To quantify the count for a fixed base pattern, choose the actual centre freely and two points of the transversal freely, and complete that transversal, then the three spokes. This gives $b^3$ possibilities, with the three freely chosen points recoverable. All tests are linear up to translation, including the selected tests since the common $t$ is read by summation from two inputs. The prescribed entries on the four lines impose at most $4(6+3K)$ vector equations of two bits each. Consistency has just been proved, so at least $4^{-4(6+3K)}b^3$ choices work. Distinct projected three-spaces give distinct sails and the transversal and centre are intrinsic. Combining with §2 proves the lower bound.

In particular, this obstruction concerns a specific missing part of the four-lift argument. The extra functional and sail list used in [Steiner stars §7](steiner-stars.md) change the equations defining the host. A lower bound against bounded readings of the unmodified host cannot rule out that construction.


## 7. Adding boundedly many common linear measurements

[Proof, provisional] The same conclusion holds when every colour function may also read $m=O(1)$ binary linear measurements of each point, with one common linear map $\pi$ on the shifted vector $(Y_p(s))_{s\ne0}$ padded by zero at $s=p$. Its coefficients may vary with the system size. The map may be quite dense.

To see this, write $\pi_s$ for the image map of the two bits at $s$. Start with an empty set $S$. While one can remove at most $4K+7$ further indices to lower the dimension of
$$
                 U=\sum_{s\notin S}\operatorname{im}\pi_s ,
$$
add such a set to $S$. In at most $m$ steps this stops, leaving $|S|\le m(4K+7)$. Append the indices in $S$ to every list once, excluding indices internal to the line, and include the enlarged colouring function on the finite data in the line record. Also record $\pi((b_L(s))_s)$, with labels set to zero at indices of $L$. When choosing the initial random $D$-space avoid $S$ as well, at cost $o(1)$. Now every index in $S$ appears on all lines in the chosen space. If necessary order these indices first so that they are constant positions in the sense of §3.

After §6 the common target $\pi((b_L(s))_s)=v$ is the same for all four lines. Require every actual vertex to read $v$. The correction $d_p=v+\pi(Y_p)$ belongs to $U$ since the entries at $S$ already coincide with the corresponding labels of each incident line. It has zero sum on each of the four lines by (1), the zero selected data and characteristic two. Outside $S$, the union of the four original query lists and all seven points removes at most $4K+7$ indices. Thus the remaining free external coordinates still map onto $U$. Choose one linear right inverse supported there and apply it to $d_p$ at each vertex. Linearity preserves every sum, and no selected or queried entry changes. The common linear readings now agree. At most $7m$ additional binary equations were imposed in the count of §6.

This does not cover arbitrary unrelated linear maps at different vertices.

